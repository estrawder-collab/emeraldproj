#!/usr/bin/env python3
"""Ashen Requiem: GLASSFIELDS SAND UNDER EVERYTHING (round 20 playtest; re-runnable, then gen_seam_tiles /
gen_border_subst / gen_edge_extend).

The desert's scattered pieces (charred bushes, rocks, the rock walls' feet, the buildings' yards) were stamped from green
routes, so their bottom layer was General's grass: teal squares around every bush in the sand. Every Glassfields cell
whose metatile has grass quadrants gets a copy with Glassfields sand in those quadrants (same art on top, same behaviour);
plain grass cells become sand; the single-cell CHARRED TREE fragments (0x295, a piece of a tree on its own) become whole
charred bushes, the green oasis trees too, and sand cells with a teal rim become plain sand. Only metatile slots are used (the tileset has no tile slots left). Original cells are kept in
tools/ashen/desert_fix.json and put back first on a re-run.
"""
import json, os, sys
sys.path.insert(0, 'tools/ashen')
import mapedit
from tsedit import TilesetEditor

LAYOUT = 'LAYOUT_GLASSFIELDS'
SAND = 0x251
BUSH = 0x28B
FRAGMENTS = {0x295, 0x290, 0x16, 0x1E4, 0x1DC, 0x1D5}   # tree pieces / green oasis trees -> whole charred bushes
TO_SAND = {0x11A}   # sand with a teal rim
STATE = 'tools/ashen/desert_fix.json'


def isgrass(e):
    return (e & 0x3FF) in (2, 3) and (e >> 12) == 2


def main():
    L = mapedit.Layout(LAYOUT)
    if os.path.exists(STATE):
        for k, v in json.load(open(STATE)).items():
            x, y = map(int, k.split(','))
            L.set_raw(x, y, v)
        L.save()
        L = mapedit.Layout(LAYOUT)
    ed = TilesetEditor(L.meta['primary_tileset'], L.meta['secondary_tileset'])
    sand = ed.meta(SAND)[:4]
    made, orig, n = {}, {}, 0

    def sandy(m):
        if m in made:
            return made[m]
        e = list(ed.meta(m))
        g = [isgrass(q) for q in e[:4]]
        if not any(g):
            made[m] = m
            return m
        l1 = any(q & 0x3FF for q in e[4:])
        if not l1:              # grass, or a grass rim piece drawn in one layer: plain sand
            made[m] = SAND
            return SAND
        for q in range(4):
            if g[q]:
                e[q] = sand[q]
        made[m] = ed.new_metatile(e, ed.attr(m))
        return made[m]

    for y in range(L.H):
        for x in range(L.W):
            m, col, elev = L.get(x, y)
            new = sandy(BUSH) if m in FRAGMENTS else (SAND if m in TO_SAND else sandy(m))
            if new != m:
                orig['%d,%d' % (x, y)] = L.raw(x, y)
                L.set(x, y, new)
                n += 1
    ed.save()
    L.save()
    json.dump(orig, open(STATE, 'w'))
    print('glassfields: %d cells on sand, %d new metatiles' % (n, len(set(v for v in made.values() if v >= 512 and v not in (SAND, BUSH)))))


if __name__ == '__main__':
    main()
