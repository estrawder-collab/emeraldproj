"""Board up every door you can't enter (run from repo root, after gen_ruins.py; edits tilesets IN PLACE, so re-run only
from a clean checkout of the files it touches, together with gen_ruins.py).

A door = a metatile with a door behavior (animated, non-animated, Petalburg gym) and no warp on that cell, on any map the
player can reach. Each one gets a copy of its metatile with three nailed wooden planks across it: the planks go in the
top layer (drawn in the palette of that map with the best wood browns), whatever was visible goes in the bottom layer,
the layer type becomes COVERED (everything under sprites), the behavior becomes normal and the cell becomes solid.

    python3 tools/ashen/gen_boards.py [--preview DIR]
"""
import json, os, re, struct, sys
from PIL import Image

sys.path.insert(0, 'tools/ashen')
from mapedit import Layout, _ts_dir
from gen_ruins import extra_metatiles, ANIM_RESERVED, DOOR_RESERVED, ingame_layouts, load_pals, nearest, lum, chroma
from own_tileset import callback_of

# 16x16 planks: L light edge, M body, D grain, O shadow/outline, N nail, . transparent
PLANKS = [
    "................",
    ".LLLLLLLLLLLLLL.",
    "LMNMMDDMMMMMMNML",
    "LMMMMMMMMMDDDMMO",
    ".OOOOOOOOOOOOOO.",
    "..LLLLLLL.......",
    ".LMMMMMMMLLLLLL.",
    ".LMNMMDDMMMMMMNL",
    ".OMMMMMMMMMDDMMO",
    "..OOOOOOOMMMMMMO",
    ".........OOOOOO.",
    ".LLLLLLLLLLLLLL.",
    "LMNMMMMDDDMMMNML",
    "LMMDDMMMMMMMMMMO",
    ".OOOOOOOOOOOOOO.",
    "................",
]
WOOD = {'L': (214, 164, 106), 'M': (172, 118, 70), 'D': (120, 80, 50), 'O': (70, 46, 34)}
WOOD['N'] = WOOD['O']
MB = None


def behaviors():
    src = open('include/constants/metatile_behaviors.h').read()
    names = re.findall(r'^\s+(MB_\w+)', src, re.M)
    return {n: i for i, n in enumerate(names)}


def wood_palette(pals, allowed):
    """(palette index, {symbol: colour index}) with the closest wood browns."""
    best = None
    for p in allowed:
        pal = pals[p]
        used, err, idx = set(), 0, {}
        for s in 'LMDO':
            ci = min((i for i in range(1, 16) if i not in used),
                     key=lambda i: sum((a - b) ** 2 for a, b in zip(pal[i], WOOD[s])))
            used.add(ci)
            idx[s] = ci
            err += sum((a - b) ** 2 for a, b in zip(pal[ci], WOOD[s])) ** 0.5
        # the four shades must go dark to light, or the planks read as noise
        if not (lum(pal[idx['O']]) < lum(pal[idx['D']]) < lum(pal[idx['M']]) < lum(pal[idx['L']])):
            err += 200
        if best is None or err < best[0]:
            best = (err, p, idx)
    best[2]['N'] = best[2]['O']
    return best[1], best[2], best[0]


def reachable_maps():
    """The Ashen maps and every map reachable from them by warps or connections."""
    groups = json.load(open('data/maps/map_groups.json'))
    name_of = {}
    for g in groups['group_order']:
        for m in groups[g]:
            name_of[json.load(open(f'data/maps/{m}/map.json'))['id']] = m
    todo, seen = list(groups['gMapGroup_AshenRequiem']), set()
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen.add(m)
        j = json.load(open(f'data/maps/{m}/map.json'))
        todo += [name_of[w['dest_map']] for w in j.get('warp_events') or [] if w['dest_map'] in name_of]
        todo += [name_of[c['map']] for c in j.get('connections') or [] if c['map'] in name_of]
    return seen


def main():
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    MB = behaviors()
    DOORS = {MB['MB_NON_ANIMATED_DOOR'], MB['MB_ANIMATED_DOOR'], MB['MB_PETALBURG_GYM_DOOR']}
    groups = json.load(open('data/maps/map_groups.json'))
    layouts_json = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
    ingame = ingame_layouts()
    attr_cache = {}

    def attrs(label):
        if label not in attr_cache:
            b = open(os.path.join(_ts_dir(label), 'metatile_attributes.bin'), 'rb').read()
            attr_cache[label] = struct.unpack('<%dH' % (len(b) // 2), b)
        return attr_cache[label]

    # doors with no warp, by layout (a layout shared by several maps needs the door warp-less on every one of them)
    doors = {}   # layout -> {(x, y)}
    warped = {}  # layout -> {(x, y)} with a warp on some map
    maps_of = {}
    for m in sorted(reachable_maps()):
        j = json.load(open(f'data/maps/{m}/map.json'))
        lid = j['layout']
        maps_of.setdefault(lid, []).append(m)
        warped.setdefault(lid, set()).update((w['x'], w['y']) for w in j.get('warp_events') or [])
    # NB: a vanilla map that shares a layout but can't be reached doesn't count
    # Gardenshade's tunnel has a warp (to MIREWOOD) but stays boarded: its OnLoad script opens it at story 39
    warped.get('LAYOUT_GARDENSHADE', set()).discard((8, 1))
    warped.get('LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_1F', set()).discard((16, 1))   # the Meridian stairs, opened at story 39
    warped.get('LAYOUT_LILYCOVE_CITY', set()).discard((12, 32))   # the Relay door, opened at story 39 the same way
    for lid in maps_of:
        lay = layouts_json[lid]
        pa, sa = attrs(lay['primary_tileset']), attrs(lay['secondary_tileset'])
        L = Layout(lid)
        for y in range(L.H):
            for x in range(L.W):
                mid = L.get(x, y)[0]
                a = sa[mid - 512] if mid >= 512 else pa[mid]
                if (a & 0xFF) in DOORS and (x, y) not in warped[lid]:
                    doors.setdefault(lid, set()).add((x, y))

    by_sec = {}
    for lid in doors:
        by_sec.setdefault((layouts_json[lid]['primary_tileset'], layouts_json[lid]['secondary_tileset']), []).append(lid)
    secs = {}
    for (prim, sec), lids in by_sec.items():
        if sec in secs and secs[sec] != prim:
            raise SystemExit('%s is used with two primaries' % sec)
        secs[sec] = prim

    for (prim, sec), lids in sorted(by_sec.items()):
        d, pd = _ts_dir(sec), _ts_dir(prim)
        ppals, spals = load_pals(prim), load_pals(sec)
        pals = ppals[:6] + spals[6:13] + ppals[13:]
        ptiles_img = Image.open(os.path.join(pd, 'tiles.png'))
        stiles_img = Image.open(os.path.join(d, 'tiles.png'))
        if stiles_img.size != (128, 256):
            grown = Image.new('P', (128, 256), 0)
            grown.putpalette(stiles_img.getpalette())
            grown.paste(stiles_img, (0, 0))
            stiles_img = grown
        ppx, spx = ptiles_img.load(), stiles_img.load()

        def tile_pixels(e):
            idx = e & 0x3FF
            if idx < 512:
                img, px, t = ptiles_img, ppx, idx
            else:
                img, px, t = stiles_img, spx, idx - 512
            tw = img.size[0] // 8
            if t >= tw * (img.size[1] // 8):
                return [[0] * 8 for _ in range(8)]
            hf, vf = e >> 10 & 1, e >> 11 & 1
            return [[px[(t % tw) * 8 + (7 - x if hf else x), (t // tw) * 8 + (7 - y if vf else y)] & 15
                     for x in range(8)] for y in range(8)]

        smeta_raw = open(os.path.join(d, 'metatiles.bin'), 'rb').read()
        smeta = [list(struct.unpack_from('<8H', smeta_raw, i * 16)) for i in range(len(smeta_raw) // 16)]
        sattr = list(attrs(sec))
        pmeta_raw = open(os.path.join(pd, 'metatiles.bin'), 'rb').read()
        pmeta = [list(struct.unpack_from('<8H', pmeta_raw, i * 16)) for i in range(len(pmeta_raw) // 16)]
        pattr = attrs(prim)

        # free slots: never touch a tile or metatile still used by an in-game layout of this tileset
        used_tiles = set(ANIM_RESERVED.get(callback_of(sec), ())) | set(DOOR_RESERVED)
        tile_meta = set()
        for lid in ingame:
            if layouts_json[lid]['secondary_tileset'] != sec:
                continue
            L = Layout(lid)
            for y in range(L.H):
                for x in range(L.W):
                    mid = L.get(x, y)[0]
                    if mid >= 512:
                        tile_meta.add(mid - 512)
            tile_meta.update(m - 512 for m in extra_metatiles(lid) if m >= 512)
        for mi in tile_meta:
            if mi < len(smeta):
                for e in smeta[mi]:
                    if (e & 0x3FF) >= 512:
                        used_tiles.add((e & 0x3FF) - 512)
        free_tiles = [t for t in range(1, 512) if t not in used_tiles]
        free_meta = [mi for mi in range(512) if mi not in tile_meta]

        wp, widx, werr = wood_palette(pals, range(13))
        new_tiles = {}

        def put_tile(pal, pix):
            key = (pal, tuple(tuple(r) for r in pix))
            if key not in new_tiles:
                if not free_tiles:
                    raise SystemExit('%s: out of tile slots' % sec)
                slot = free_tiles.pop(0)
                new_tiles[key] = slot
                for y in range(8):
                    for x in range(8):
                        spx[(slot % 16) * 8 + x, (slot // 16) * 8 + y] = pix[y][x]
            return (512 + new_tiles[key]) | (pal << 12)

        plank_entries = []
        for q in range(4):
            ox, oy = (q % 2) * 8, (q // 2) * 8
            pix = [[widx[PLANKS[oy + y][ox + x]] if PLANKS[oy + y][ox + x] != '.' else 0 for x in range(8)]
                   for y in range(8)]
            plank_entries.append(put_tile(wp, pix))

        def flatten(eb, et):
            """One tile showing top-over-bottom, in whichever of the two palettes fits it better."""
            b, t = tile_pixels(eb), tile_pixels(et)
            best = None
            for pal_i in (eb >> 12, et >> 12):
                pal = pals[pal_i]
                pix, err = [], 0
                for y in range(8):
                    row = []
                    for x in range(8):
                        src_pal, ci = (et >> 12, t[y][x]) if t[y][x] else (eb >> 12, b[y][x])
                        if ci == 0:
                            row.append(0)
                            continue
                        rgb = pals[src_pal][ci]
                        if src_pal == pal_i:
                            row.append(ci)
                            continue
                        n = nearest(pal, rgb)
                        err += sum((a - c) ** 2 for a, c in zip(pal[n], rgb)) ** 0.5
                        row.append(n)
                    pix.append(row)
                if best is None or err < best[0]:
                    best = (err, pal_i, pix)
            return put_tile(best[1], best[2])

        boarded = {}   # original metatile -> new metatile
        count = 0
        for lid in sorted(lids):
            L = Layout(lid)
            for (x, y) in sorted(doors[lid]):
                mid, col, elev = L.get(x, y)
                if mid not in boarded:
                    e = smeta[mid - 512] if mid >= 512 else pmeta[mid]
                    a = sattr[mid - 512] if mid >= 512 else pattr[mid]
                    bottom = []
                    for q in range(4):
                        tpx = tile_pixels(e[4 + q])
                        n = sum(1 for r in tpx for v in r if v)
                        if n == 0:
                            bottom.append(e[q])
                        elif n == 64:
                            bottom.append(e[4 + q])
                        else:
                            bottom.append(flatten(e[q], e[4 + q]))
                    if not free_meta:
                        raise SystemExit('%s: out of metatile slots' % sec)
                    mi = free_meta.pop(0)
                    while mi >= len(smeta):
                        smeta.append([0] * 8)
                        sattr.append(0)
                    smeta[mi] = bottom + plank_entries
                    sattr[mi] = (1 << 12) | MB['MB_NORMAL']     # COVERED, normal behavior
                    boarded[mid] = 512 + mi
                L.set(x, y, boarded[mid], 1, elev)
                count += 1
            L.save()
        stiles_img.save(os.path.join(d, 'tiles.png'))
        open(os.path.join(d, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *e) for e in smeta))
        open(os.path.join(d, 'metatile_attributes.bin'), 'wb').write(struct.pack('<%dH' % len(sattr), *sattr))
        g = open('src/data/tilesets/graphics.h').read()
        rel = os.path.relpath(os.path.join(d, 'tiles.png'))
        g2 = re.sub(r'(INCGFX_U32\("%s", "[^"]+", "-num_tiles )\d+' % re.escape(rel), r'\g<1>512', g)
        open('src/data/tilesets/graphics.h', 'w').write(g2)
        print('%s: %d doors, %d metatiles, wood in palette %d (err %d), %d tile slots left, %d metatile slots left'
              % (sec, count, len(boarded), wp, werr, len(free_tiles), len(free_meta)))

    if preview:
        os.makedirs(preview, exist_ok=True)
        TINTED = {'Gardenshade', 'Glassfields', 'OldHighway', 'FloodgateRoad', 'Brineworks', 'HollowRoad', 'OldQuarter',
                  'Skyway', 'WitheredWalk', 'SpireRoad', 'Lanternrow'}
        for lid, pts in doors.items():
            L = Layout(lid)
            m = maps_of[lid][0]
            for (x, y) in sorted(pts):
                L.render(os.path.join(preview, '%s_%d_%d.png' % (m, x, y)),
                         box=(max(0, x - 3), max(0, y - 3), min(L.W, x + 4), min(L.H, y + 2)), scale=3,
                         tint='withered' if m in TINTED else None)


if __name__ == '__main__':
    main()
