#!/usr/bin/env python3
"""gen_seam_tiles.py: copy each neighbour's edge art into the current map's tileset, so a map's border strip is drawn
exactly and nothing changes when you cross.

Gen 3 draws the strip of a connected map (7 cells, 8 on the east side) with the CURRENT map's tiles: the screen holds one
secondary tileset at a time. Vanilla only joined maps whose edges use shared tiles; ours join maps with different secondary
tilesets, so gen_border_subst.py swapped the neighbour's secondary metatiles for look-alikes (or plain ground), and the real
art popped in when you crossed. This adds a copy of every such neighbour metatile to the current map's secondary tileset
(tiles recoloured to the nearest of its 13 BG palettes, deduplicated), nearest the seam first, until the tileset is full.
gen_border_subst.py then finds the copies as exact matches.

The slots it uses are listed in tools/ashen/seam_tiles.json; gen_ruins.extra_metatiles() counts them as used so the other
art tools (tsedit) never draw over them, and a re-run clears them first.

Order: after any tool that edits tilesets (gen_ruins / gen_boards / gen_scars / gen_oldquarter / a layout generator that
adds metatiles), then gen_seam_tiles, gen_border_subst.py:
    python3 tools/ashen/gen_seam_tiles.py && python3 tools/ashen/gen_border_subst.py
"""
import json, os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout, _ts_dir
from gen_boards import reachable_maps
import tsedit
from tsedit import TilesetEditor, OutOfSlots
from gen_ruins import ANIM_RESERVED, DOOR_RESERVED
from own_tileset import callback_of

MANIFEST = 'tools/ashen/seam_tiles.json'
DEPTH = 8
VIEW_X, VIEW_Y = 8, 6   # how far from the player the screen (15x10 cells, plus the one scrolling in) reaches


def clear_previous():
    if not os.path.exists(MANIFEST):
        return
    man = json.load(open(MANIFEST))
    for sec, ent in man.items():
        if not ent['tiles'] and not ent['metas']:
            continue
        d = _ts_dir(sec)
        img = Image.open(os.path.join(d, 'tiles.png'))
        px = img.load()
        for t in ent['tiles']:
            for y in range(8):
                for x in range(8):
                    if (t // 16) * 8 + y < img.size[1]:
                        px[(t % 16) * 8 + x, (t // 16) * 8 + y] = 0
        img.save(os.path.join(d, 'tiles.png'))
        raw = bytearray(open(os.path.join(d, 'metatiles.bin'), 'rb').read())
        att = bytearray(open(os.path.join(d, 'metatile_attributes.bin'), 'rb').read())
        for m in ent['metas']:
            i = m - 512
            if i * 16 + 16 <= len(raw):
                raw[i * 16:i * 16 + 16] = bytes(16)
            if i * 2 + 2 <= len(att):
                att[i * 2:i * 2 + 2] = bytes(2)
        open(os.path.join(d, 'metatiles.bin'), 'wb').write(bytes(raw))
        open(os.path.join(d, 'metatile_attributes.bin'), 'wb').write(bytes(att))
    json.dump({}, open(MANIFEST, 'w'))


def render(ed, mid):
    """16x16x3 what the player sees (bottom then top layer), from an editor's own tiles and palettes."""
    out = np.zeros((16, 16, 3), dtype=np.int32)
    e = ed.meta(mid)
    for layer in range(2):
        for q in range(4):
            ent = e[layer * 4 + q]
            t = ed.tile(ent)
            pal = ed.pals[ent >> 12]
            oy, ox = (q // 2) * 8, (q % 2) * 8
            for y in range(8):
                for x in range(8):
                    c = t[y][x]
                    if c or layer == 0:
                        out[oy + y, ox + x] = pal[c]
    return out


def remap_tile(pix, src_pal, cur_pals):
    """Best palette of the current tileset for an 8x8 tile and the tile's pixels in it."""
    used = sorted({c for row in pix for c in row if c})
    if not used:
        return 0, pix
    cnt = {c: sum(row.count(c) for row in pix) for c in used}
    best = None
    for q in range(13):
        pal = cur_pals[q]
        err, m = 0, {0: 0}
        for c in used:
            rgb = src_pal[c]
            d, i = min((sum((a - b) ** 2 for a, b in zip(pal[j], rgb)), j) for j in range(1, 16))
            err += d * cnt[c]
            m[c] = i
        if best is None or err < best[0]:
            best = (err, q, m)
    _, q, m = best
    return q, [[m[c] for c in row] for row in pix]


class Fuzzy:
    """Closest existing tile (any flip, any of the 13 BG palettes) to a tile of another tileset."""
    def __init__(self, ed, exist):
        codes = sorted(set(exist.values()) | {(512 + t) for t in ed.new_tiles.values()})
        pats = []
        for e in codes:
            pats.append(ed.tile(e))
        self.codes = np.array(codes)
        self.pats = np.array(pats, dtype=np.int32)                   # (M,8,8) colour indices
        self.pals = np.array(ed.pals[:13], dtype=np.float32)          # (13,16,3)
        self.rgb = self.pals[:, self.pats]                            # (13,M,8,8,3)
        self.clear = self.pats == 0                                   # (M,8,8)

    def best(self, pix, src_pal):
        pix = np.array(pix)
        want = np.array(src_pal, dtype=np.float32)[pix]               # (8,8,3)
        clear = pix == 0
        d = ((self.rgb - want) ** 2).sum(axis=4)                      # (13,M,8,8)
        d = np.where(clear[None, None] & self.clear[None], 0.0, d)
        d = d + np.where(clear[None, None] != self.clear[None], 1e5, 0.0)
        tot = d.sum(axis=(2, 3))
        q, m = np.unravel_index(int(tot.argmin()), tot.shape)
        return int(self.codes[m]) | (int(q) << 12)


def main():
    clear_previous()
    groups = json.load(open('data/maps/map_groups.json'))
    layouts = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
    name_of = {}
    for g in groups['group_order']:
        for m in groups[g]:
            name_of[json.load(open(f'data/maps/{m}/map.json'))['id']] = m

    # (cur prim, cur sec) -> {(nbr prim, nbr sec): {metatile: closest distance to the seam}}
    want = {}
    for m in sorted(reachable_maps()):
        j = json.load(open(f'data/maps/{m}/map.json'))
        a = layouts[j['layout']]
        for c in j.get('connections') or []:
            if c['map'] not in name_of or c['direction'] not in ('up', 'down', 'left', 'right'):
                continue
            b = layouts[json.load(open(f'data/maps/{name_of[c["map"]]}/map.json'))['layout']]
            if a['primary_tileset'] != b['primary_tileset'] or a['secondary_tileset'] == b['secondary_tileset']:
                continue
            L = Layout(b['id'])
            A = Layout(a['id'])
            # cells of the current map a player can stand on (walk or raft): the strip only matters within view of them
            ps = np.zeros((A.H + 1, A.W + 1), dtype=np.int32)
            for y in range(A.H):
                for x in range(A.W):
                    ps[y + 1, x + 1] = ps[y, x + 1] + ps[y + 1, x] - ps[y, x] + (A.get(x, y)[1] == 0)
            def seen(cx, cy):
                x0, x1 = max(0, cx - VIEW_X), min(A.W, cx + VIEW_X + 1)
                y0, y1 = max(0, cy - VIEW_Y), min(A.H, cy + VIEW_Y + 1)
                return x0 < x1 and y0 < y1 and ps[y1, x1] - ps[y0, x1] - ps[y1, x0] + ps[y0, x0] > 0
            o = c['offset']
            dist = {}
            for y in range(L.H):
                for x in range(L.W):
                    k = {'up': L.H - 1 - y, 'down': y, 'left': L.W - 1 - x, 'right': x}[c['direction']]
                    if k >= DEPTH:
                        continue
                    cx, cy = {'up': (x + o, y - L.H), 'down': (x + o, A.H + y), 'left': (x - L.W, y + o),
                              'right': (A.W + x, y + o)}[c['direction']]
                    if not seen(cx, cy):
                        continue
                    mid = L.get(x, y)[0]
                    if mid >= 512:
                        dist[mid] = min(dist.get(mid, 99), k)
            tgt = want.setdefault((a['primary_tileset'], a['secondary_tileset']), {})
            d2 = tgt.setdefault((b['primary_tileset'], b['secondary_tileset']), {})
            for mid, k in dist.items():
                d2[mid] = min(d2.get(mid, 99), k)

    manifest = {}
    nbr_eds = {}
    for (cp, cs), srcs in sorted(want.items()):
        ed = TilesetEditor(cp, cs)
        before_tiles, before_metas = set(ed.free_tiles), set(ed.free_meta)
        # what the current tileset can already show exactly
        have = {}
        for mid in list(range(len(ed.pmeta))) + [512 + i for i in range(len(ed.smeta)) if 512 + i - 512 not in before_metas]:
            have.setdefault((render(ed, mid).tobytes(), ed.attr(mid)), mid)
        todo = []
        for (np_, ns), mids in srcs.items():
            if (np_, ns) not in nbr_eds:
                nbr_eds[(np_, ns)] = TilesetEditor(np_, ns, ingame=set())
            for mid, k in mids.items():
                todo.append((k, (np_, ns), mid))
        todo.sort()
        # tiles already in VRAM (the primary's and the secondary's used ones), any flip: reuse instead of copying
        exist = {}
        anim = set(range(432, 462)) | set(range(464, 474)) | set(range(480, 490)) | set(range(496, 502)) | \
            set(range(508, 512)) | {512 + t for t in ANIM_RESERVED.get(callback_of(cs), ())} | \
            {512 + t for t in DOOR_RESERVED}      # animated slots: their picture changes at runtime
        for t in [t for t in list(range(512)) + [512 + t for t in range(512) if t not in before_tiles] if t not in anim]:
            pix = ed.tile(t)
            if not any(any(r) for r in pix):
                continue
            for fl, f in ((0, lambda p: p), (1 << 10, lambda p: [r[::-1] for r in p]),
                          (1 << 11, lambda p: p[::-1]), (3 << 10, lambda p: [r[::-1] for r in p[::-1]])):
                exist.setdefault(tuple(map(tuple, f(pix))), t | fl)
        added = skipped = full = approx = 0
        copies = {}   # neighbour secondary -> {neighbour metatile: metatile of this tileset that shows it}
        fuzzy = None
        for k, nkey, mid in todo:
            nb = nbr_eds[nkey]
            if mid - 512 >= len(nb.smeta):
                continue
            key = (render(nb, mid).tobytes(), nb.attr(mid))
            if key in have:
                skipped += 1
                copies.setdefault(nkey[1], {})[mid] = have[key]
                continue
            saved_tiles, saved_new = list(ed.free_tiles), dict(ed.new_tiles)
            try:
                entries = []
                for ent in nb.meta(mid):
                    idx, pal = ent & 0x3FF, ent >> 12
                    if idx < 512 and pal < 6:
                        entries.append(ent)          # primary tile, primary palette: shared as is
                        continue
                    q, pix = remap_tile(nb.tile(ent), nb.pals[pal], ed.pals)
                    hit = exist.get(tuple(map(tuple, pix)))
                    entries.append(hit | (q << 12) if hit is not None else ed.put_tile(q, pix))
                new = ed.new_metatile(entries, nb.attr(mid))
            except OutOfSlots:
                # no tile slots left: build it from the closest existing tiles instead (still far closer than a
                # whole-metatile look-alike)
                ed.free_tiles, ed.new_tiles = saved_tiles, saved_new
                if fuzzy is None:
                    fuzzy = Fuzzy(ed, exist)
                entries = []
                for ent in nb.meta(mid):
                    idx, pal = ent & 0x3FF, ent >> 12
                    if idx < 512 and pal < 6:
                        entries.append(ent)
                    else:
                        entries.append(fuzzy.best(nb.tile(ent), nb.pals[pal]))
                try:
                    new = ed.new_metatile(entries, nb.attr(mid))
                except OutOfSlots:
                    full += 1
                    continue
                approx += 1
                copies.setdefault(nkey[1], {})[mid] = new
            have[key] = new
            added += 1
            copies.setdefault(nkey[1], {})[mid] = new
        if added or approx:
            ed.save()
        manifest[cs] = {'tiles': sorted(before_tiles - set(ed.free_tiles)),
                        'metas': sorted(512 + m for m in before_metas - set(ed.free_meta)),
                        'copies': {n: {str(k): v for k, v in sorted(d.items())} for n, d in sorted(copies.items())}}
        print('%-28s +%3d metatiles (+%3d tiles), %3d already there, %3d from the closest tiles, %3d no room' %
              (cs, added, len(manifest[cs]['tiles']), skipped, approx, full))
    json.dump(manifest, open(MANIFEST, 'w'), indent=1, sort_keys=True)
    print('wrote', MANIFEST)


if __name__ == '__main__':
    main()
