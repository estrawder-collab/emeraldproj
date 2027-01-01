"""fix_roof_tops.py: clinic and mart roof tops that were another town's pieces (re-runnable).

Several towns stamped their clinic / mart from a vanilla city whose top row carries that city's own roof colours (a
brown or blue strip over the ash-grey clinic / teal mart body) or the cliff it backed onto. The top row is replaced
by the General roof tops (clinic 048 049 04a 04b, mart 028 029 029 02b) drawn over the town's own ground (the cell
beside the building), as new metatiles in the town's secondary tileset. Old Quarter's mart had no top row at all.
Run it after the town generators (they stamp the old rows back), then gen_seam_tiles / gen_border_subst.
"""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(__file__))
from tsedit import TilesetEditor
from mapedit import Layout

TOPS = {'clinic': (0x048, 0x049, 0x04A, 0x04B), 'mart': (0x028, 0x029, 0x029, 0x02B)}
BODY = {'clinic': [0x051, 0x052], 'mart': [0x031, 0x032]}   # the middle of the top body row (never repainted)
# (layout, kind): the town's ground piece to draw under the roof corners
PAVED = {'LAYOUT_LANTERNROW', 'LAYOUT_BRINEWORKS', 'LAYOUT_HALCYON_SPIRE', 'LAYOUT_SALTGATE_DOCKS'}
TOWNS = ['LAYOUT_LANTERNROW', 'LAYOUT_BRINEWORKS', 'LAYOUT_GARDENSHADE', 'LAYOUT_HALCYON_SPIRE', 'LAYOUT_OLD_QUARTER',
         'LAYOUT_SALTGATE_DOCKS']

def find(L):
    for y in range(1, L.H):
        for x in range(L.W - 3):
            row = [L.get(x + i, y)[0] for i in range(4)]
            for k, b in BODY.items():
                if row[1:3] == b:
                    yield k, x, y

for lid in TOWNS:
    L = Layout(lid)
    te = TilesetEditor(L.meta['primary_tileset'], L.meta['secondary_tileset'])
    n = 0
    last = None
    for kind, x, y in list(find(L)):
        w = 4
        for cx, cy in ((x - 1, y - 1), (x + w, y - 1), (x - 1, y), (x + w, y), (x - 1, y - 2)):
            g = L.get(cx, cy)[0]                    # plain ground beside the building (one layer, walkable)
            ge = te.meta(g)
            if not any(v & 0x3FF for v in ge[4:]) and L.get(cx, cy)[1] == 0:
                break
        else:
            if last is None:
                raise SystemExit('%s %d,%d: no ground found' % (lid, x, y))
            g, ge = last                            # the town's other building's ground
        last = (g, ge)
        for i, top in enumerate(TOPS[kind]):
            te_ = te.meta(top)
            ent = list(ge[:4]) + list(te_[4:])
            old = [512 + i for i, e in enumerate(te.smeta) if list(e) == ent and te.sattr[i] == te.attr(top)]
            m = old[0] if old else te.new_metatile(ent, te.attr(top))   # a re-run reuses its own copies
            _, c, e = L.get(x + i, y - 1)
            L.set(x + i, y - 1, m, collision=1, elevation=e)
            n += 1
        # the body rows' corners show General grass too: paint the town's ground there (quadrants only)
        if lid in PAVED:
            for yy in range(y, y + 3):
                for i in range(4):
                    mid, c, e = L.get(x + i, yy)
                    if mid >= 512:
                        continue
                    ent = list(te.meta(mid))
                    grass = [q for q in range(4) if (ent[q] & 0x3FF) in (2, 3) and ent[q] >> 12 == 2]
                    if not grass:
                        continue
                    for q in grass:
                        ent[q] = ge[q]
                    old = [512 + j for j, o in enumerate(te.smeta) if list(o) == ent and te.sattr[j] == te.attr(mid)]
                    L.set(x + i, yy, old[0] if old else te.new_metatile(ent, te.attr(mid)), collision=c, elevation=e)
                    n += 1
    te.save(); L.save()
    print(lid, n, 'cells')
