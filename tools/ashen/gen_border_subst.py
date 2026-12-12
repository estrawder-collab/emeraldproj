#!/usr/bin/env python3
"""gen_border_subst.py: make connected maps look right across the border.

Gen 3 draws the strip of a connected map (MAP_OFFSET = 7 cells deep) with the CURRENT map's tilesets.
Vanilla only joins maps whose border strips use shared metatiles; ours join maps with different secondary
tilesets, so the neighbour's secondary metatiles showed as garbage. For every such pair this writes a table
neighbour metatile -> closest-looking metatile of the current map's tilesets (same behaviour when possible),
which FillConnection (src/fieldmap.c) applies when it copies the strip. Collision/elevation bits are kept.

Run from the repo root after any change to the tilesets or the layouts near a connection:
    python3 tools/ashen/gen_border_subst.py      -> src/data/ashen_border_subst.h
"""
import json, os, re, struct, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from mapedit import Tilesets, Layout, _ts_dir
from gen_boards import reachable_maps, behaviors

DEPTH = 8          # MAP_OFFSET, +1 for the east strip (FillEastConnection copies MAP_OFFSET + 1 columns)
OUT = 'src/data/ashen_border_subst.h'
SHAPE = float(os.environ.get("BS_SHAPE", 25000))
CAP = float(os.environ.get('BS_CAP', 80))
FALLBACK = float(os.environ.get('BS_FALLBACK', 20000))  # match cost above which the edge's own ground is used
GOOD_SHAPE = 10000.0  # a match this close in shape (a burnt tree -> a tree) never falls back by contagion
FALLBACK_NEAR = float(os.environ.get('BS_NEAR', 12000))  # same, for metatiles next to one that fell back
SMALL = float(os.environ.get("BS_SMALL", 0.5))
# SHAPE: weight of the luminance-pattern match (a burnt tree should still become a tree)
SPARSE = 0.35      # top layer covering less than this = decoration (debris): match the ground under it


def attrs(label):
    b = open(os.path.join(_ts_dir(label), 'metatile_attributes.bin'), 'rb').read()
    return struct.unpack('<%dH' % (len(b) // 2), b)


_img_cache = {}


def images(prim, sec):
    """(N,16,16,3) float array of every metatile of prim+sec, and the behaviour of each."""
    key = (prim, sec)
    if key not in _img_cache:
        ts = Tilesets(prim, sec)
        n = len(ts.metas)
        img = Image.new('RGB', (16 * n, 16))
        for i in range(n):
            ts.draw(img, i, 16 * i, 0)
        a = np.asarray(img, dtype=np.float32).reshape(16, n, 16, 3).transpose(1, 0, 2, 3)
        pa, sa = attrs(prim), attrs(sec)
        beh = [(pa[i] if i < len(pa) else 0) & 0xFF for i in range(512)] + \
              [(sa[i - 512] if i - 512 < len(sa) else 0) & 0xFF for i in range(512, n)]
        empty = [not any(ts.metas[i]) for i in range(n)]
        # the bottom layer alone, and how much of the metatile the top layer covers
        top = ts.metas
        ts.metas = [m[:4] + (0,) * 4 for m in top]
        img = Image.new('RGB', (16 * n, 16))
        for i in range(n):
            ts.draw(img, i, 16 * i, 0)
        ground = np.asarray(img, dtype=np.float32).reshape(16, n, 16, 3).transpose(1, 0, 2, 3)
        cover = []
        for m in top:
            k = 0
            for e in m[4:]:
                t = e & 0x3FF
                if t < len(ts.tiles):
                    k += sum(1 for row in ts.tiles[t] for c in row if c)
            cover.append(k / 256)
        ts.metas = top
        _img_cache[key] = (a, beh, empty, ground, cover)
    return _img_cache[key]


def main():
    MB = behaviors()
    banned = {v for k, v in MB.items() if 'DOOR' in k or 'WARP' in k or 'LADDER' in k}
    normal = MB['MB_NORMAL']
    groups = json.load(open('data/maps/map_groups.json'))
    layouts = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
    name_of = {}
    for g in groups['group_order']:
        for m in groups[g]:
            name_of[json.load(open(f'data/maps/{m}/map.json'))['id']] = m

    ground = {}  # same key -> {current metatile: count} along the current map's edge
    strips = {}  # same key -> [(neighbour layout, strip cells)]
    used = {}   # (cur prim, cur sec, nbr prim, nbr sec) -> set of neighbour metatile ids in a border strip
    for m in sorted(reachable_maps()):
        j = json.load(open(f'data/maps/{m}/map.json'))
        a = layouts[j['layout']]
        for c in j.get('connections') or []:
            if c['map'] not in name_of or c['direction'] not in ('up', 'down', 'left', 'right'):
                continue
            nj = json.load(open(f'data/maps/{name_of[c["map"]]}/map.json'))
            b = layouts[nj['layout']]
            if a['primary_tileset'] != b['primary_tileset']:
                print('skip (primary differs):', m, c['map'])
                continue
            if a['secondary_tileset'] == b['secondary_tileset']:
                continue
            L = Layout(nj['layout'])
            d = min(DEPTH, L.H if c['direction'] in ('up', 'down') else L.W)
            if c['direction'] == 'up':
                cells = [(x, y) for y in range(L.H - d, L.H) for x in range(L.W)]
            elif c['direction'] == 'down':
                cells = [(x, y) for y in range(d) for x in range(L.W)]
            elif c['direction'] == 'left':
                cells = [(x, y) for y in range(L.H) for x in range(L.W - d, L.W)]
            else:
                cells = [(x, y) for y in range(L.H) for x in range(d)]
            ids = {L.get(x, y)[0] for x, y in cells} - set(range(512))
            key = (a['primary_tileset'], a['secondary_tileset'], b['primary_tileset'], b['secondary_tileset'])
            used.setdefault(key, set()).update(ids)
            strips.setdefault(key, []).append((L, set(cells)))
            # the current map's own ground along that edge: the fallback for things with no look-alike
            A = Layout(j['layout'])
            if c['direction'] == 'up':
                own = [(x, y) for y in range(min(DEPTH, A.H)) for x in range(A.W)]
            elif c['direction'] == 'down':
                own = [(x, y) for y in range(max(0, A.H - DEPTH), A.H) for x in range(A.W)]
            elif c['direction'] == 'left':
                own = [(x, y) for y in range(A.H) for x in range(min(DEPTH, A.W))]
            else:
                own = [(x, y) for y in range(A.H) for x in range(max(0, A.W - DEPTH), A.W)]
            cnt = ground.setdefault(key, {})
            for x, y in own:
                mid, col, _ = A.get(x, y)
                if col == 0:
                    cnt[mid] = cnt.get(mid, 0) + 1

    out = ['// Generated by tools/ashen/gen_border_subst.py: do not edit.',
           '// Neighbour secondary metatile -> current-tileset metatile, per (current, neighbour) secondary tileset.', '']
    table = []
    for key, ids in sorted(used.items()):
        cp, cs, np_, ns = key
        cur, cbeh, cempty, _, _ = images(cp, cs)
        nbr, nbeh, _, nground, ncover = images(np_, ns)
        cand_ok = np.array([not cempty[i] and cbeh[i] not in banned for i in range(len(cbeh))])
        cbeh_a = np.array(cbeh)
        csmall = cur.reshape(-1, 4, 4, 4, 4, 3).mean(axis=(2, 4))
        clum = cur.mean(axis=3)
        clum = (clum - clum.mean(axis=(1, 2), keepdims=True)) / (clum.std(axis=(1, 2), keepdims=True) + 8)
        res = {}
        exact = 0
        seam = {}
        if os.path.exists('tools/ashen/seam_tiles.json'):
            seam = json.load(open('tools/ashen/seam_tiles.json')).get(cs, {}).get('copies', {}).get(ns, {})
        for mid in sorted(ids):
            if mid >= len(nbeh):
                continue
            if str(mid) in seam:     # gen_seam_tiles.py copied it into this tileset
                res[mid] = (seam[str(mid)], 0.0, seam[str(mid)], True, 0.0)
                continue
            img = nground[mid] if ncover[mid] < SPARSE else nbr[mid]
            # per-pixel colour distance, capped: a few debris pixels on grass cost little, a sign costs a lot
            d = np.minimum(((cur - img) ** 2).sum(axis=3), CAP ** 2).sum(axis=(1, 2)) / 256
            small = img.reshape(4, 4, 4, 4, 3).mean(axis=(1, 3))
            d = d + SMALL * ((csmall - small) ** 2).sum(axis=(1, 2, 3)) / 16
            # shape: a burnt tree should still become a tree, not a dark rock
            lum = img.mean(axis=2)
            lum = (lum - lum.mean()) / (lum.std() + 8)
            shape = SHAPE * ((clum - lum) ** 2).sum(axis=(1, 2)) / 256
            d = d + shape
            same = cbeh_a == nbeh[mid]
            pen = np.where(same, 0.0, np.where(cbeh_a == normal, 3000.0, 1e12))
            cost = np.where(cand_ok, d + pen, 1e13)
            best = int(cost.argmin())
            # fallback: the closest-looking of the edge's commonest grounds or plain grass (a scorched-grass cell next
            # to a paved town should become grass, not a paving square)
            fb = [g for g in sorted(ground[key], key=lambda g: -ground[key][g])[:4] + [0x001]
                  if g < len(cbeh) and cand_ok[g] and cbeh[g] in (nbeh[mid], normal)]
            fb = min(fb, key=lambda g: d[g]) if fb else best
            res[mid] = (best, float(cost[best]), fb, d[best] == 0, float(shape[best]))
        # no look-alike (a rail car next to a road): show the edge's own ground instead, and grow that over the
        # rest of the same structure so no fragments are left
        drop = {mid for mid, (b, c, f, _, _) in res.items() if c > FALLBACK and f != b}
        grow = True
        while grow:
            grow = False
            for L, cells in strips[key]:
                for x, y in cells:
                    mid = L.get(x, y)[0]
                    if mid not in res or mid in drop:
                        continue
                    b, c, f, _, sh = res[mid]
                    if c <= FALLBACK_NEAR or f == b or sh < GOOD_SHAPE:
                        continue
                    if any((x + dx, y + dy) in cells and L.get(x + dx, y + dy)[0] in drop
                           for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                        drop.add(mid)
                        grow = True
        pairs = []
        for mid in sorted(res):
            b, c, f, ex, _ = res[mid]
            pairs.append((mid, f if mid in drop else b, int(min(c, 1e9))))
            exact += ex and mid not in drop
        if not pairs:
            continue
        name = 'sBorder_%s_%s' % (cs.replace('gTileset_', ''), ns.replace('gTileset_', ''))
        out.append('static const u16 %s[][2] = {' % name)
        out += ['    {%d, %d}, // %d' % p for p in pairs]
        out.append('};')
        table.append('    {&%s, &%s, %s, ARRAY_COUNT(%s)},' % (cs, ns, name, name))
        print('%-26s <- %-26s %3d metatiles, %3d exact' % (cs, ns, len(pairs), exact))
    names = sorted({t for line in table for t in re.findall(r'&(gTileset_\w+)', line)})
    out += [''] + ['extern const struct Tileset %s;' % t for t in names]
    out += ['', 'static const struct AshenBorderSubst sAshenBorderSubst[] = {'] + table + ['};', '']
    open(OUT, 'w').write('\n'.join(out))
    print('wrote', OUT)


if __name__ == '__main__':
    main()
