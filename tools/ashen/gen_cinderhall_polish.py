"""Old Cinderhall polish (art). Run from repo root AFTER gen_postgame_ashfall.py, gen_oldhighway.py and gen_family_home.py.
Re-runnable: the houses are reset to the base house first, which frees the old variant slots for the editor.

gen_postgame_ashfall stamped six identical Fallarbor houses. Now only the family home (NW, 3,5) keeps the original colours;
the other five are the same house in other palettes of gTileset_OldHighway (new metatiles, same tiles, palette 7 -> P):
  (24,5) red-brown roof, glowing windows (pal 9)      (3,16) ash-grey (pal 11)
  (24,16) brown (pal 6)                                (6,24) ash-grey (pal 11)      (21,24) red-brown (pal 9)
and the memorial at the plaza (signs 15-16,8) gets a ring of flowers (General 0x004) and lanterns of cut stone
(the Old Highway's guard-rail posts are too modern; flowers only, left open below the signs so they can be read).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor
from mapedit import Layout

HOUSE = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
VARIANTS = {(24, 5): 9, (3, 16): 11, (24, 16): 6, (6, 24): 11, (21, 24): 9}

L = Layout('LAYOUT_OLD_CINDERHALL')
for (hx, hy) in VARIANTS:                     # back to the base house (frees the variant slots on a re-run)
    for dy in range(4):
        for dx in range(4):
            m, c, e = L.get(hx + dx, hy + dy); L.set(hx + dx, hy + dy, HOUSE[dy][dx], c, e)
L.save()

ed = TilesetEditor('gTileset_General', 'gTileset_OldHighway')
def recolour(mid, pal):
    ents = [((e & 0x0FFF) | (pal << 12)) if (e >> 12) == 7 else e for e in ed.meta(mid)]
    return ed.new_metatile(ents, ed.attr(mid))
VAR = {}
for pal in sorted(set(VARIANTS.values())):
    VAR[pal] = [[recolour(m, pal) for m in row] for row in HOUSE]
ed.save()

L = Layout('LAYOUT_OLD_CINDERHALL')
for (hx, hy), pal in VARIANTS.items():
    for dy in range(4):
        for dx in range(4):
            m, c, e = L.get(hx + dx, hy + dy)
            L.set(hx + dx, hy + dy, VAR[pal][dy][dx], c, e)
# the memorial: flowers round the two plaques (15,8 / 16,8); the cells below them stay open to read them
for (x, y) in ((13, 7), (14, 7), (15, 7), (16, 7), (17, 7), (18, 7), (13, 8), (14, 8), (17, 8), (18, 8), (13, 9), (14, 9),
               (17, 9), (18, 9)):
    m, c, e = L.get(x, y)
    if c == 0: L.set(x, y, 0x004, 0, 3)
L.save()
print('variants', {p: hex(v[0][0]) for p, v in VAR.items()})
