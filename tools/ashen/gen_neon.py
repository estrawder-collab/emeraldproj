#!/usr/bin/env python3
"""Ashen Requiem: SPIRE NEON (round 22; re-runnable after any town/clinic/mart layout change).

HALCYON's mark on every clinic and mart roof glows as a teal neon tube in the evening and at night, and stutters now and
then (AshenNeonUpdate, src/ashen_field_embers.c). The SPIRE tower still carried the department store's POKe BALL on its
facade (Lilycove metatile at 23,4): a sprite of the mark covers it all day (brushed steel) and lights up at night.
Spots are found from the layouts: a clinic emblem is the mirrored roof tile pair 0xBA / 0xC5 (top and bottom quadrants of
one metatile row, gen_roof_colors' copy of the vanilla emblem), a mart emblem the pair 0x16A / 0x17A across two rows.
Writes src/data/ashen_neon.h: the sprite art (4 frames of 16x16) and {mapNum, px, py, kind} spots (world pixels of the
sprite's top-left; kind 0 roof, 1 the Spire's facade).
"""
import json, math, sys
sys.path.insert(0, 'tools/ashen')
from mapedit import Layout
from tsedit import TilesetEditor, layouts_json

ROOF = [".....RRR", "...RRLLL", "..RLLddd", ".RLddd11", "RLddd111", "RLdd1111", "RLd22222",
        "RLdddddd", "RLd222d2", "RLdddddd", ".RL222d2", "..RLLddd", "...RRLLL", ".....RRR"]
SPIRE = ('HalcyonSpire', 23, 4)


def roof_grid():
    g = [['.'] * 16 for _ in range(16)]
    for r, row in enumerate(ROOF):
        full = row + row[::-1]
        for x, ch in enumerate(full):
            g[r + 1][x] = ch
    return g


def disc_grid():
    g = [['.'] * 16 for _ in range(16)]
    c = 7.5
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - c, y - c)
            if 6.6 <= d < 7.9:
                g[y][x] = 'R'
            elif 5.7 <= d < 6.6:
                g[y][x] = 'L'
            elif d < 5.7:
                g[y][x] = 'd'
                if y < 8 and math.hypot(x - c, y - 8.4) < 4.0:
                    g[y][x] = '1'
                elif y == 8:
                    g[y][x] = '2'
                elif y in (10, 12) and (x + y // 2) % 4 != 0:
                    g[y][x] = '2'
    return g


# colour index for each part in each frame
FRAMES = {
    'roof_lit':   {'R': 1, 'L': 2, 'd': 0, '1': 3, '2': 1, '.': 0},
    'roof_dim':   {'R': 4, 'L': 0, 'd': 0, '1': 0, '2': 4, '.': 0},
    'spire_day':  {'R': 6, 'L': 7, 'd': 5, '1': 8, '2': 6, '.': 0},
    'spire_lit':  {'R': 1, 'L': 2, 'd': 5, '1': 3, '2': 1, '.': 0},
    'spire_dim':  {'R': 4, 'L': 6, 'd': 5, '1': 8, '2': 4, '.': 0},
}
ORDER = ['roof_lit', 'roof_dim', 'spire_day', 'spire_lit', 'spire_dim']


def tiles(grid, cmap):
    out = []
    for ty in range(2):
        for tx in range(2):
            rows = []
            for y in range(8):
                v = 0
                for x in range(8):
                    v |= cmap[grid[ty * 8 + y][tx * 8 + x]] << (4 * x)
                rows.append('0x%08X' % v)
            out.append(', '.join(rows))
    return out


def spots():
    lj = layouts_json()
    groups = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    eds, out = {}, []
    for m in groups:
        j = json.load(open('data/maps/%s/map.json' % m))
        if j['map_type'] in ('MAP_TYPE_INDOOR', 'MAP_TYPE_UNDERGROUND'):
            continue
        l = lj[j['layout']]
        key = (l['primary_tileset'], l['secondary_tileset'])
        if key not in eds:
            eds[key] = TilesetEditor(*key)
        ed, L = eds[key], Layout(j['layout'])
        mid = j['id']
        for y in range(L.H):
            for x in range(L.W - 1):
                a, b = ed.meta(L.get(x, y)[0]), ed.meta(L.get(x + 1, y)[0])
                if (a[1] & 0x3FF) == 0xBA and not (a[1] >> 10) & 1 and (b[0] & 0x3FF) == 0xBA and (b[0] >> 10) & 1:
                    out.append((mid, x * 16 + 8, y * 16, 0))                 # boundary between the two tiles = y*16+8
                if y + 1 < L.H and (a[3] & 0x3FF) == 0x16A and (b[2] & 0x3FF) == 0x16A and (b[2] >> 10) & 1:
                    out.append((mid, x * 16 + 8, (y + 1) * 16 - 8, 0))       # emblem centre on the row boundary
    m, x, y = SPIRE
    out.append((json.load(open('data/maps/%s/map.json' % m))['id'], x * 16, y * 16, 1))
    return out


def main():
    roof, disc = roof_grid(), disc_grid()
    rows = []
    for name in ORDER:
        grid = disc if name.startswith('spire') else roof
        rows += tiles(grid, FRAMES[name])
    sp = spots()
    h = ['// Ashen Requiem: SPIRE NEON (tools/ashen/gen_neon.py). Frames: roof lit, roof dim, spire day, spire lit, spire dim.',
         'static const u32 sNeonGfx[] = {']
    h += ['    %s,' % r for r in rows]
    h += ['};', 'struct AshenNeonSpot { u16 mapNum, px, py; u8 kind; };',
          'static const struct AshenNeonSpot sAshenNeonSpots[] = {']
    h += ['    {MAP_NUM(%s), %d, %d, %d},' % s for s in sp]
    h += ['};']
    open('src/data/ashen_neon.h', 'w').write('\n'.join(h) + '\n')
    print(len(sp), 'neon spots:', sp)


if __name__ == '__main__':
    main()
