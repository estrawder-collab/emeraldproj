"""Unused buildings look wrecked: holes in the roof, scorch, cracks (run from repo root; re-runnable
only from a clean checkout of the layouts/tilesets it touches, since it edits them in place).

For each building below (map, rect, door) every building-looking metatile (one that seldom appears elsewhere on the
map) gets a damaged copy: a damage mask is painted over the whole building so holes and scorch span tiles, each pixel
is remapped to a darker colour of its own palette. Doors are boarded afterwards by gen_boards.py. New tiles go into tile slots of the
secondary tileset that no in-game layout uses (animation slots stay reserved); new metatiles go into free metatile
slots. Heavier damage in the blast-hit (tinted) maps.

    python3 tools/ashen/gen_ruins.py [--preview DIR]
"""
import json, os, random, re, struct, sys
from collections import Counter, deque
from PIL import Image

sys.path.insert(0, 'tools/ashen')
from mapedit import Layout, _ts_dir
from own_tileset import ensure_own_tileset, callback_of

HEAVY = {'Gardenshade', 'Glassfields', 'OldHighway', 'FloodgateRoad', 'Brineworks', 'HollowRoad', 'OldQuarter',
         'Skyway', 'WitheredWalk'}
SEVERITY = {'Brineworks': 0.55, 'SaltgateDocks': 0.15, 'OldRailBridge': 0.4}   # others: 1.0 heavy, 0.4 light
# map, (x0, y0, x1, y1) inclusive, door (x, y) or None
BUILDINGS = [
    ('SaltgateDocks', (8, 7, 12, 12), (10, 12)),     # fight club dome
    ('SaltgateDocks', (25, 7, 31, 12), (28, 12)),    # harbor master
    ('SaltgateDocks', (4, 16, 7, 19), (5, 19)),      # boarded house
    ('SaltgateDocks', (2, 22, 6, 26), (4, 26)),      # boarded house
    ('SaltgateDocks', (28, 22, 33, 26), (30, 26)),   # archive
    ('OldRailBridge', (14, 12, 19, 16), (15, 16)),   # north gate house
    ('OldRailBridge', (15, 84, 20, 88), (16, 88)),   # south gate house
    ('WitheredWalk', (50, 2, 53, 5), (51, 5)),       # day care
    ('Gardenshade', (1, 2, 5, 7), (3, 6)),           # dome
    ('Gardenshade', (0, 11, 3, 14), (1, 14)),
    ('Gardenshade', (16, 12, 19, 15), (17, 15)),
    ('Glassfields', (25, 15, 28, 18), (26, 18)),
    ('Glassfields', (18, 53, 20, 58), (19, 58)),     # cooling stack
    ('Glassfields', (11, 109, 15, 113), (13, 113)),
    ('Glassfields', (29, 106, 33, 110), None),       # survey station tower
    ('Glassfields', (30, 112, 32, 113), (31, 113)),  # survey station booth
    ('OldHighway', (32, 2, 35, 5), (33, 5)),
    ('FloodgateRoad', (35, 0, 39, 5), (37, 5)),      # sluice house
    ('Brineworks', (31, 15, 35, 19), (33, 19)),
    ('Brineworks', (28, 24, 32, 28), (30, 28)),
    ('Brineworks', (9, 25, 17, 30), (13, 30)),
    ('Brineworks', (24, 30, 30, 34), (27, 34)),
    ('Brineworks', (7, 34, 11, 38), (9, 38)),
    ('Brineworks', (24, 42, 29, 46), (26, 46)),
    ('Brineworks', (3, 43, 9, 51), (5, 51)),         # tower
    ('HollowRoad', (3, 15, 8, 18), (5, 18)),         # shut shop
    ('HollowRoad', (15, 47, 19, 50), (17, 50)),      # boarded house
    ('OldQuarter', (9, 16, 12, 19), (10, 19)),
    ('OldQuarter', (19, 21, 22, 24), (20, 24)),
    ('Skyway', (30, 0, 34, 3), (32, 2)),
    ('Skyway', (23, 0, 27, 4), (25, 3)),
    ('Skyway', (35, 10, 39, 14), (37, 13)),
]
ANIM_RESERVED = {  # secondary tile slots written by tileset_anims.c, by the tileset's animation callback
    'InitTilesetAnim_Mauville': range(96, 160), 'InitTilesetAnim_Rustboro': list(range(128, 160)) + list(range(448, 456)),
    'InitTilesetAnim_Lavaridge': list(range(160, 164)) + list(range(288, 296)), 'InitTilesetAnim_Slateport': range(224, 228),
}
# field_door.c animates doors by copying frames into the last 16 tiles of BG VRAM (secondary slots 496-511), so those
# slots are never safe for map art in any tileset that has an animated door.
DOOR_RESERVED = range(496, 512)
# maps whose shared secondary tileset is too full: they get their own copy first (own_tileset.py)
OWN_TILESET = ['OldRailBridge', 'WitheredWalk', 'Gardenshade', 'Glassfields', 'Brineworks', 'HollowRoad']
COMMON_LIMIT = 6        # a metatile seen more often than this outside the buildings is ground, not building


def load_pals(ts_label):
    d = _ts_dir(ts_label)
    pals = []
    for i in range(16):
        p = os.path.join(d, 'palettes', '%02d.pal' % i)
        v = open(p).read().split()[3:] if os.path.exists(p) else ['0'] * 48
        pals.append([tuple(int(x) for x in v[j * 3:j * 3 + 3]) for j in range(16)])
    return pals


def extra_metatiles(lid):
    """Metatiles a layout shows that aren't in its block data: its 2x2 border and every value a script of a map using it
    puts down with setmetatile. Their tiles must never be reused (the museum's black border once became boards)."""
    lay = next(l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == lid)
    out = set()
    raw = open(lay['border_filepath'], 'rb').read()
    out.update(v & 0x3FF for v in struct.unpack('<%dH' % (len(raw) // 2), raw))
    groups = json.load(open('data/maps/map_groups.json'))
    for g in groups['group_order']:
        for m in groups[g]:
            j = json.load(open(f'data/maps/{m}/map.json'))
            p = f'data/maps/{m}/scripts.inc'
            if j['layout'] == lid and os.path.exists(p):
                for mm in re.finditer(r'setmetatile\s+\w+,\s*\w+,\s*(0x[0-9A-Fa-f]+|\d+)', open(p).read()):
                    out.add(int(mm.group(1), 0) & 0x3FF)
    # the neighbours' edge art that gen_seam_tiles.py copied into this tileset (shown in the border strip only)
    seam = 'tools/ashen/seam_tiles.json'
    if os.path.exists(seam):
        out.update(json.load(open(seam)).get(lay['secondary_tileset'], {}).get('metas', []))
    # the window metatiles gen_window_lights.py swapped out of the layout: its re-run puts them back, so their slots
    # (and tiles) must stay as they are (round 17 lost six of them to gen_seam_tiles)
    wl = 'tools/ashen/window_lights.json'
    if os.path.exists(wl):
        out.update(v & 0x3FF for v in json.load(open(wl)).get('cells', {}).get(lid, {}).values())
    return out


def ingame_layouts():
    """Layouts of the Ashen maps and everything reachable from them by warps or connections."""
    groups = json.load(open('data/maps/map_groups.json'))
    name_of = {}
    for g in groups['group_order']:
        for m in groups[g]:
            j = json.load(open(f'data/maps/{m}/map.json'))
            name_of[j['id']] = m
    todo = deque(groups['gMapGroup_AshenRequiem'])
    seen, layouts = set(), set()
    while todo:
        m = todo.popleft()
        if m in seen:
            continue
        seen.add(m)
        j = json.load(open(f'data/maps/{m}/map.json'))
        layouts.add(j['layout'])
        for w in j.get('warp_events') or []:
            if w['dest_map'] in name_of:
                todo.append(name_of[w['dest_map']])
        for c in j.get('connections') or []:
            if c['map'] in name_of:
                todo.append(name_of[c['map']])
    return layouts


def nearest(pal, rgb, avoid=()):
    best, bi = 1e9, 1
    for i in range(1, 16):
        if i in avoid:
            continue
        c = pal[i]
        d = sum((a - b) ** 2 for a, b in zip(c, rgb))
        if d < best:
            best, bi = d, i
    return bi


def lum(c):
    return c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11


def chroma(c):
    l = lum(c)
    return (c[0] - l, c[1] - l, c[2] - l)


def shade(pal, ci, f):
    """Index of a darker (f < 1) or lighter (f > 1) colour of the same family in this palette, or ci if none."""
    o = pal[ci]
    lo, co = lum(o), chroma(o)
    tl = lo * f
    best, bi = 1e9, ci
    for i in range(1, 16):
        li = lum(pal[i])
        if (f < 1 and li >= lo - 6) or (f > 1 and li <= lo + 6):
            continue
        ch = chroma(pal[i])
        sc = abs(li - tl) + 1.6 * sum((a - b) ** 2 for a, b in zip(ch, co)) ** 0.5
        if sc < best:
            best, bi = sc, i
    return bi if best < 90 else ci


def darkest(pal):
    return min(range(1, 16), key=lambda i: lum(pal[i]))


def main():
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    for m in OWN_TILESET:
        ensure_own_tileset(m)
    layouts_json = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
    ingame = ingame_layouts()

    jobs = {}   # secondary tileset -> list of (map, layout, rect, door)
    for m, rect, door in BUILDINGS:
        lid = json.load(open(f'data/maps/{m}/map.json'))['layout']
        jobs.setdefault(layouts_json[lid]['secondary_tileset'], []).append((m, lid, rect, door))

    for sec, blist in jobs.items():
        d = _ts_dir(sec)
        prim = layouts_json[blist[0][1]]['primary_tileset']
        ppals, spals = load_pals(prim), load_pals(sec)
        pals = ppals[:6] + spals[6:13] + ppals[13:]
        pd = _ts_dir(prim)
        ptiles_img = Image.open(os.path.join(pd, 'tiles.png'))
        stiles_img = Image.open(os.path.join(d, 'tiles.png'))
        if stiles_img.size != (128, 256):
            grown = Image.new('P', (128, 256), 0)
            grown.putpalette(stiles_img.getpalette())
            grown.paste(stiles_img, (0, 0))
            stiles_img = grown
        ppx, spx = ptiles_img.load(), stiles_img.load()

        def tile_pixels(idx):
            if idx < 512:
                img, px, t = ptiles_img, ppx, idx
            else:
                img, px, t = stiles_img, spx, idx - 512
            tw = img.size[0] // 8
            if t >= tw * (img.size[1] // 8):
                return [[0] * 8 for _ in range(8)]
            return [[px[(t % tw) * 8 + x, (t // tw) * 8 + y] & 15 for x in range(8)] for y in range(8)]

        smeta_raw = open(os.path.join(d, 'metatiles.bin'), 'rb').read()
        smeta = [list(struct.unpack_from('<8H', smeta_raw, i * 16)) for i in range(len(smeta_raw) // 16)]
        sattr = list(struct.unpack('<%dH' % len(smeta), open(os.path.join(d, 'metatile_attributes.bin'), 'rb').read()))
        pmeta_raw = open(os.path.join(pd, 'metatiles.bin'), 'rb').read()
        pmeta = [list(struct.unpack_from('<8H', pmeta_raw, i * 16)) for i in range(len(pmeta_raw) // 16)]
        pattr_raw = open(os.path.join(pd, 'metatile_attributes.bin'), 'rb').read()
        pattr = list(struct.unpack('<%dH' % (len(pattr_raw) // 2), pattr_raw))

        def meta_of(mid):
            return smeta[mid - 512] if mid >= 512 else pmeta[mid]

        def attr_of(mid):
            return sattr[mid - 512] if mid >= 512 else pattr[mid]

        # which cells get replaced
        L_by_id = {}
        replace = {}          # (layout, x, y) -> (map, building index)
        for bi, (m, lid, (x0, y0, x1, y1), door) in enumerate(blist):
            L = L_by_id.setdefault(lid, Layout(lid))
            inside = {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
            outside = Counter(L.get(x, y)[0] for y in range(L.H) for x in range(L.W) if (x, y) not in inside)
            for (x, y) in inside:
                mid, col, _ = L.get(x, y)
                # building = rare metatile that is solid (or the roof's top row, which is often walkable)
                if (outside[mid] <= COMMON_LIMIT and (col == 1 or y == y0)) or (x, y) == door:
                    replace[(lid, x, y)] = bi

        # in-game use of this secondary tileset, ignoring the cells we replace
        used_meta, used_tiles = set(), set(ANIM_RESERVED.get(callback_of(sec), ())) | set(DOOR_RESERVED)
        tile_meta = set()       # metatiles whose tiles must survive (replaced cells keep their undamaged tiles)
        for lid in ingame:
            if layouts_json[lid]['secondary_tileset'] != sec:
                continue
            L = L_by_id.get(lid) or Layout(lid)
            for y in range(L.H):
                for x in range(L.W):
                    mid = L.get(x, y)[0]
                    if mid >= 512:
                        tile_meta.add(mid - 512)
                        if (lid, x, y) not in replace:
                            used_meta.add(mid - 512)
            for mid in extra_metatiles(lid):
                if mid >= 512:
                    tile_meta.add(mid - 512)
                    used_meta.add(mid - 512)
        for mi in tile_meta:
            if mi < len(smeta):
                for e in smeta[mi]:
                    if (e & 0x3FF) >= 512:
                        used_tiles.add((e & 0x3FF) - 512)
        free_tiles = [t for t in range(1, 512) if t not in used_tiles]
        free_meta = [mi for mi in range(512) if mi not in tile_meta]   # never reuse a metatile still on a map

        new_tiles = {}        # (pal, pixels) -> slot
        made = 0
        for bi, (m, lid, (x0, y0, x1, y1), door) in enumerate(blist):
            L = L_by_id[lid]
            rnd = random.Random('%s%d%d' % (m, x0, y0))
            heavy = m in HEAVY
            sev = SEVERITY.get(m, 1.0 if heavy else 0.4)
            W, H = (x1 - x0 + 1) * 16, (y1 - y0 + 1) * 16
            cells = [(cx, cy) for (lid2, cx, cy), b2 in replace.items() if lid2 == lid and b2 == bi]
            # visible canvas of the building: canvas[y][x] = (cell, k, ty, tx) of the visible pixel
            outs, ents = {}, {}
            canvas = [[None] * W for _ in range(H)]
            for (cx, cy) in cells:
                mid = L.get(cx, cy)[0]
                entries = list(meta_of(mid))
                tiles = [tile_pixels(e & 0x3FF) for e in entries]
                out = []
                for k in range(8):
                    e = entries[k]
                    hf, vf = e >> 10 & 1, e >> 11 & 1
                    out.append([[tiles[k][7 - y if vf else y][7 - x if hf else x] for x in range(8)] for y in range(8)])
                outs[(cx, cy)], ents[(cx, cy)] = out, entries
                for yy in range(16):
                    for xx in range(16):
                        q = (yy // 8) * 2 + (xx // 8)
                        x, y = xx % 8, yy % 8
                        k = 4 + q if out[4 + q][y][x] else q
                        if out[k][y][x]:
                            canvas[(cy - y0) * 16 + yy][(cx - x0) * 16 + xx] = ((cx, cy), k, y, x)
            changed = {c: [False] * 8 for c in cells}

            def rgb(bx, by):
                ref = canvas[by][bx]
                (c, k, y, x) = ref
                return pals[ents[c][k] >> 12][outs[c][k][y][x]]

            def paint(bx, by, target, wood=False):
                if not (0 <= bx < W and 0 <= by < H):
                    return
                ref = canvas[by][bx]
                if ref is None:
                    return
                (c, k, y, x) = ref
                pal = pals[ents[c][k] >> 12]
                nc = nearest(pal, target)
                if wood and sum((a - b) ** 2 for a, b in zip(pal[nc], target)) > 70 ** 2:
                    nc = shade(pal, outs[c][k][y][x], 0.55)     # no brown in this palette: just a dark band
                if nc != outs[c][k][y][x]:
                    outs[c][k][y][x] = nc
                    changed[c][k] = True

            def scale(bx, by, f):
                if not (0 <= bx < W and 0 <= by < H) or canvas[by][bx] is None:
                    return
                (c, k, y, x) = canvas[by][bx]
                pal = pals[ents[c][k] >> 12]
                nc = shade(pal, outs[c][k][y][x], f)
                if nc != outs[c][k][y][x]:
                    outs[c][k][y][x] = nc
                    changed[c][k] = True

            def blacken(bx, by):
                if not (0 <= bx < W and 0 <= by < H) or canvas[by][bx] is None:
                    return
                (c, k, y, x) = canvas[by][bx]
                pal = pals[ents[c][k] >> 12]
                nc = darkest(pal)
                if lum(pal[nc]) < 90 and nc != outs[c][k][y][x]:
                    outs[c][k][y][x] = nc
                    changed[c][k] = True
                elif lum(pal[nc]) >= 90:
                    scale(bx, by, 0.4)

            roof_h = int(H * 0.5)
            # 1. broken windows (glass = clearly blue, bright-ish pixels)
            for cy_ in range(0, H, 16):
                for cx_ in range(0, W, 16):
                    if rnd.random() > sev:
                        continue
                    glass = []
                    for by in range(cy_, min(H, cy_ + 16)):
                        for bx in range(cx_, min(W, cx_ + 16)):
                            if canvas[by][bx] is None:
                                continue
                            r_, g_, b_ = rgb(bx, by)
                            if b_ >= r_ + 40 and b_ >= g_ + 15 and lum((r_, g_, b_)) >= 90:
                                glass.append((bx, by))
                    if 4 <= len(glass) <= 90:           # a window, not a pale blue wall
                        for (bx, by) in glass:
                            if rnd.random() >= 0.1:
                                blacken(bx, by)
            # 2. scorch
            for _ in range(max(1, round(6 * sev * max(1, W * H // 2500)))):
                cx_, cy_, r = rnd.randrange(W), rnd.randrange(H), rnd.randrange(6, 14)
                for by in range(cy_ - r, cy_ + r + 1):
                    for bx in range(cx_ - r, cx_ + r + 1):
                        dd = ((bx - cx_) ** 2 + (by - cy_) ** 2) / (r * r)
                        if dd <= 1 and rnd.random() < (1.1 - dd) * (0.4 + 0.55 * sev):
                            scale(bx, by, 0.5 + 0.3 * dd)
            # 3. cracks in the walls (2px zigzags)
            for _ in range(max(1, round(7 * sev * max(1, W // 40)))):
                x, y = rnd.randrange(W), rnd.randrange(roof_h, H - 2)
                for _ in range(rnd.randrange(8, 20)):
                    for ddx in (0, 1):
                        scale(x + ddx, y, 0.35)
                    x += rnd.choice((-1, 0, 1)); y += rnd.choice((1, 1, 0, -1))
            # 4. holes in the roof: dark interior, exposed beams, lit broken rim
            for _ in range(max(1, round(3 * sev * max(1, W // 40)))):
                hx, hy = rnd.randrange(8, W - 8), rnd.randrange(5, max(6, roof_h - 5))
                blobs = [(hx + rnd.randrange(-4, 5), hy + rnd.randrange(-2, 3), rnd.randrange(3, 7 if sev > 0.5 else 5),
                          rnd.randrange(2, 5)) for _ in range(rnd.randrange(2, 4))]
                inside = set()
                for (cx_, cy_, rx, ry) in blobs:
                    for by in range(cy_ - ry, cy_ + ry + 1):
                        for bx in range(cx_ - rx, cx_ + rx + 1):
                            if ((bx - cx_) / (rx + .5)) ** 2 + ((by - cy_) / (ry + .5)) ** 2 <= 1 and rnd.random() < 0.95:
                                inside.add((bx, by))
                inside = {p for p in inside if 0 <= p[0] < W and 0 <= p[1] < H and canvas[p[1]][p[0]] is not None}
                for (bx, by) in inside:
                    blacken(bx, by)
                if inside:
                    ys = [p[1] for p in inside]; xs = [p[0] for p in inside]
                    for k in range(rnd.randrange(1, 3)):            # beams across the hole
                        by = rnd.randrange(min(ys), max(ys) + 1)
                        slope = rnd.choice((0, 0, 1, -1)) * 0.4
                        for bx in range(min(xs), max(xs) + 1):
                            yb = int(by + (bx - min(xs)) * slope)
                            if (bx, yb) in inside:
                                paint(bx, yb, (130, 86, 48), wood=True)
                    for (bx, by) in inside:                          # rim
                        for (ddx, ddy, f) in ((0, -1, 1.25), (-1, 0, 1.2), (0, 1, 0.55), (1, 0, 0.6)):
                            p = (bx + ddx, by + ddy)
                            if p not in inside and 0 <= p[0] < W and 0 <= p[1] < H and canvas[p[1]][p[0]] is not None:
                                scale(p[0], p[1], f)
            # 5. the door is boarded by gen_boards.py (run after this)

            for (cx, cy) in cells:
                mid = L.get(cx, cy)[0]
                entries, out = ents[(cx, cy)], outs[(cx, cy)]
                changed_k = changed[(cx, cy)]
                new_entries = []
                for k in range(8):
                    if not changed_k[k]:
                        new_entries.append(entries[k])
                        continue
                    key = (entries[k] >> 12, tuple(tuple(r) for r in out[k]))
                    if key not in new_tiles:
                        if not free_tiles:
                            raise SystemExit('%s: out of tile slots' % sec)
                        slot = free_tiles.pop(0)
                        new_tiles[key] = slot
                        for y in range(8):
                            for x in range(8):
                                spx[(slot % 16) * 8 + x, (slot // 16) * 8 + y] = out[k][y][x]
                    new_entries.append((512 + new_tiles[key]) | (entries[k] & 0xF000))
                if new_entries == entries:
                    continue
                if not free_meta:
                    raise SystemExit('%s: out of metatile slots' % sec)
                mi = free_meta.pop(0)
                while mi >= len(smeta):
                    smeta.append([0] * 8); sattr.append(0)
                smeta[mi] = new_entries
                sattr[mi] = attr_of(mid)
                _, col, elev = L.get(cx, cy)
                L.set(cx, cy, 512 + mi, col, elev)
                made += 1
        stiles_img.save(os.path.join(d, 'tiles.png'))
        open(os.path.join(d, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *e) for e in smeta))
        open(os.path.join(d, 'metatile_attributes.bin'), 'wb').write(struct.pack('<%dH' % len(sattr), *sattr))
        for L in L_by_id.values():
            L.save()
        # make sure the build packs all 512 slots
        g = open('src/data/tilesets/graphics.h').read()
        rel = os.path.relpath(os.path.join(d, 'tiles.png'))
        g2 = re.sub(r'(INCGFX_U32\("%s", "[^"]+", "-num_tiles )\d+' % re.escape(rel), r'\g<1>512', g)
        open('src/data/tilesets/graphics.h', 'w').write(g2)
        print('%s: %d metatiles, %d new tiles, %d tile slots left, %d metatile slots left'
              % (sec, made, len(new_tiles), len(free_tiles), len(free_meta)))

    if preview:
        os.makedirs(preview, exist_ok=True)
        for m, (x0, y0, x1, y1), door in BUILDINGS:
            lid = json.load(open(f'data/maps/{m}/map.json'))['layout']
            Layout(lid).render(os.path.join(preview, '%s_%d_%d.png' % (m, x0, y0)),
                               box=(max(0, x0 - 2), max(0, y0 - 2), x1 + 3, y1 + 3), scale=2,
                               tint='withered' if m in HEAVY else None)


if __name__ == '__main__':
    main()
