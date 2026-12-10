#!/usr/bin/env python3
"""gen_gym_emblems.py: put each gym's own Ashen Requiem badge on the wall behind its leader.

The vanilla gyms have their badge emblem drawn on the TOP layer of a few wall metatiles above the leader (over a plain
wall bottom layer). This clears those emblem tiles and draws our badge (gen_badges.py art, 16x16) in their place,
on the top layer with its own palette (palette 11 of the gym's secondary tileset, unused by all of them).
New tiles/metatiles go in free slots (tsedit), and the layout cells point at the new metatiles, so nothing shared
changes. Run from the repo root after gen_badges.py; re-run only from a clean checkout of the files it touches
(the gym tilesets' tiles.png / metatiles.bin / metatile_attributes.bin / palettes/11.pal and the gym layouts).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from mapedit import Layout, _ts_dir
from tsedit import TilesetEditor, layouts_json
from gen_badges import build, PAL

BADGE_PAL = 11
# layout, badge number (1-10), emblem tiles to clear (tile coords = metatile * 2 + quadrant), badge's top-left tile
GYMS = [
    # (Saltgate's shipyard gym never had an emblem, and gTileset_Facility has no free tile slots for one)
    ('LAYOUT_MAUVILLE_CITY_GYM', 2, [(9, 1), (10, 1), (9, 2), (10, 2)], (9, 1)),
    ('LAYOUT_FORTREE_CITY_GYM', 3, [(30, 1), (31, 1), (30, 2), (31, 2), (30, 3), (31, 3)], (30, 1)),
    ('LAYOUT_LAVARIDGE_TOWN_GYM_1F', 4, [(26, 15), (27, 15), (26, 16), (27, 16)], (26, 15)),
    ('LAYOUT_MOSSDEEP_CITY_GYM', 5, [(47, 12), (48, 12), (47, 13), (48, 13)], (47, 12)),
    ('LAYOUT_RUSTBORO_CITY_GYM', 6, [(10, 1), (11, 1), (10, 2), (11, 2), (10, 3), (11, 3)], (10, 2)),
    ('LAYOUT_DEWFORD_TOWN_GYM', 7, [(7, 3), (8, 3), (7, 4), (8, 4), (7, 5), (8, 5)], (7, 4)),
    ('LAYOUT_PETALBURG_CITY_GYM', 8, [(8, 1), (8, 2), (9, 2), (8, 3), (9, 3)], (8, 2)),
]


def write_pal(sec):
    path = os.path.join(_ts_dir(sec), 'palettes', '%02d.pal' % BADGE_PAL)
    cols = list(PAL.values())
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for r, g, b in cols:
            f.write('%d %d %d\n' % (r, g, b))


def main():
    badges = build()
    bpx = badges.load()
    lj = layouts_json()
    only = sys.argv[1:]
    for lid, badge, clear, (bx, by) in GYMS:
        if only and lid not in only:
            continue
        sec = lj[lid]['secondary_tileset']
        ed = TilesetEditor(lj[lid]['primary_tileset'], sec)
        # only append: never reuse a metatile or tile slot, even one no layout places (the game sets some by script,
        # e.g. the Mauville gym's pressed switch)
        referenced = {(e & 0x3FF) - 512 for m in ed.smeta for e in m if (e & 0x3FF) >= 512}
        orig_tiles = (Image.open(os.path.join(_ts_dir(sec), 'tiles.png')).size[1] // 8) * 16
        ed.free_tiles = [t for t in ed.free_tiles if t >= orig_tiles and t not in referenced]
        ed.free_meta = list(range(len(ed.smeta), 512))
        L = Layout(lid)
        # new top-layer tile per tile coord: badge pixels, or blank where the old emblem was
        tops = {}
        for (tx, ty) in clear:
            tops[(tx, ty)] = 0
        for qy in range(2):
            for qx in range(2):
                pix = [[bpx[16 * (badge - 1) + qx * 8 + x, qy * 8 + y] for x in range(8)] for y in range(8)]
                tops[(bx + qx, by + qy)] = ed.put_tile(BADGE_PAL, pix)
        cells = {}
        for (tx, ty), entry in tops.items():
            cells.setdefault((tx // 2, ty // 2), {})[(ty % 2) * 2 + (tx % 2)] = entry
        for (mx, my), quads in sorted(cells.items()):
            mid, col, elev = L.get(mx, my)
            entries = list(ed.meta(mid))
            for q, e in quads.items():
                entries[4 + q] = e
            new = ed.new_metatile(entries, ed.attr(mid))
            L.set(mx, my, new)
            print('%s: (%d,%d) %d -> %d' % (lid, mx, my, mid, new))
        ed.save()
        L.save()
        write_pal(sec)


if __name__ == '__main__':
    main()
