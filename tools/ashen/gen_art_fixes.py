"""Small art fixes found in playtests (run from repo root, after the generators of the maps they touch; re-runnable).

  SALTGATE north gate (after gen_saltgate.py): the gate's awning (Slateport market canopy 270-27a, 26-30 rows 7-8) had no
  legs: in Slateport the row under it holds 263 / 264 (a post drawn over grass). The legs here stand on the quay, so they
  are new metatiles in gTileset_Slateport: paving 202's bottom layer + the post's top layer, at (26,9) and (30,9), solid.
  INVISIBLE WALLS: walkable ground that ran off a map edge with no connection (Rustline east, the Meridian roof's sides,
  Halcyon Bay's seabed channel) is closed with forest / sky / rock. (Saltgate's west quay is fixed in gen_saltgate.py,
  Mirewood's south edge in gen_mirewood.py.) Run gen_edge_extend.py after this.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor
from mapedit import Layout

L = Layout('LAYOUT_SALTGATE_DOCKS')
LEGS = ((26, 9, 0x263), (30, 9, 0x264))
for x, y, _ in LEGS: L.set(x, y, 0x202, 0, 3)     # paving first, so a re-run frees the old leg slots
L.save()
ed = TilesetEditor('gTileset_General', 'gTileset_Slateport')
pave = ed.meta(0x202)[:4]
new = {m: ed.new_metatile(pave + ed.meta(m)[4:], ed.attr(m)) for _, _, m in LEGS}
ed.save()
L = Layout('LAYOUT_SALTGATE_DOCKS')
for x, y, m in LEGS: L.set(x, y, new[m], 1, 3)
L.save()
print('legs', {hex(k): hex(v) for k, v in new.items()})

# ---------------- invisible walls at map edges without a connection (walkable ground ran off the map) ----------------
# RUSTLINE east edge (rows 2-13): the yard's ground and both tracks ran off the edge; the east wood now closes it.
L = Layout('LAYOUT_RUSTLINE')
for y in range(2, 14):
    for x in (38, 39): L.set(x, y, 0x0C6, 1, 0)
L.save()
import json
from ashenlib import wj
d = json.load(open('data/maps/Rustline/map.json'))
for o in d['object_events']:
    if o['local_id'] == 'LOCALID_RUSTLINE_ITEM' and o['x'] >= 38: o['x'] = 37     # the item ball was at 38,6
wj('data/maps/Rustline/map.json', d)
# THE MERIDIAN roof: the roof floor ran off both sides; the sky (2c1) comes down to the edge columns instead.
L = Layout('LAYOUT_MERIDIAN_ROOF')
for y in list(range(3, 13)) + list(range(15, 18)):
    for x in (0, L.W - 1): L.set(x, y, 0x2C1, 1, 0)
L.save()
# HALCYON BAY seabed: a channel ran off the east edge (rows 6-10) where the bay has no underwater neighbour.
L = Layout('LAYOUT_HALCYON_BAY_UNDERWATER')
for y in range(6, 11): L.set(79, y, 0x213, 1, 0)
L.save()
print('edges closed')

# ---------------- GARDENSHADE (playtest, round 18) ----------------
# The lab's roof had a band of gen_ruins' dark "holes" metatiles (256-258) where the house's lattice row (390-392) belongs.
L = Layout('LAYOUT_GARDENSHADE')
for x, m in ((13, 0x390), (14, 0x391), (15, 0x391), (16, 0x391), (17, 0x391)):   # this tileset's 392 was redrawn
    if L.get(x, 16)[0] in (0x256, 0x257, 0x258): L.set(x, 16, m)
L.save()
# THE LAB inside: the shelves' yellow foot strips (220/221) and the wall-shadow column on the open left side are floor now.
L = Layout('LAYOUT_GARDENSHADE_LAB')
for x in (0, 1, 12, 13): L.set(x, 2, 0x202, 0, 3)
for y in range(3, 11):
    if L.get(0, y)[0] == 0x204: L.set(0, y, 0x202, 0, 3)
L.save()
# The dome gym (12-16, 3-8) stood on a square of rock: its top rows' bottom layer was rock (palette 3) and the sides' was
# the dark plain ground. Their bottom layer is Gardenshade's own ground (0x204) now; the top row is walkable ground.
import struct as _st
L = Layout('LAYOUT_GARDENSHADE')
_p = 'data/tilesets/secondary/gardenshade/metatiles.bin'; _m = bytearray(open(_p, 'rb').read())
_g = _st.unpack('<4H', _m[(0x204 - 0x200) * 16:(0x204 - 0x200) * 16 + 8])
for y in range(3, 9):
    for x in range(12, 17):
        _o = (L.get(x, y)[0] - 0x200) * 16
        _e = _st.unpack('<4H', _m[_o:_o + 8])
        if y <= 4 or all((t & 0x3FF) in (2, 3) and t >> 12 == 2 for t in _e) or _e == _g:
            _m[_o:_o + 8] = _st.pack('<4H', *_g)
open(_p, 'wb').write(_m)
for x in range(12, 17): L.set(x, 3, L.get(x, 3)[0], 0, L.get(x, 2)[2])
L.save()
# The three cottages' top roof row was walkable (vanilla Verdanturf's houses stand against cliffs, so nobody reached it);
# here open ground lies behind them, and people placed there showed only their heads over the roof. Solid now.
L = Layout('LAYOUT_GARDENSHADE')
for _y, _xs in ((14, range(3, 7)), (15, range(13, 18)), (16, range(22, 26))):
    for _x in _xs: L.set(_x, _y, L.get(_x, _y)[0], 1)
L.save()
# LANTERNROW's dome (15-19, 3-7) had the cliff's rock as its top row's bottom layer, so its top corners looked cut out of
# the rock wall; the Fallarbor dome row 34a-34e draws over Fallarbor's ground (0x279) now. Saltgate's dome was fine.
_p = 'data/tilesets/secondary/fallarbor/metatiles.bin'; _m = bytearray(open(_p, 'rb').read())
_g = _st.unpack_from('<4H', _m, (0x279 - 0x200) * 16)
for _mt in range(0x34A, 0x34F): _st.pack_into('<4H', _m, (_mt - 0x200) * 16, *_g)
open(_p, 'wb').write(_m)
# OLD QUARTER GYM: the acolytes' niche floors (DewfordGym 222/223) had their wall lip on the top layer, so the trainers in
# them showed only their heads; the lip now draws under sprites (layer type COVERED).
_p = 'data/tilesets/secondary/dewford_gym/metatile_attributes.bin'; _a = bytearray(open(_p, 'rb').read())
for _mt in (0x222, 0x223):
    _i = (_mt - 0x200) * 2; _st.pack_into('<H', _a, _i, (_st.unpack_from('<H', _a, _i)[0] & 0x0FFF) | 0x1000)
open(_p, 'wb').write(_a)
# GARDENSHADE's north cliff (playtest, round 28): rows 0-1 x 0-5 were a patchwork of rock tops (07c/07d), pale rock floor
# (071) and face edges (074/075) under the border trees, so the strip read as a block of rock pasted into the forest with a
# pale "path" that went nowhere. Now x 0-1 continue the west tree line and x 2-10 are one dark face (0a9 over 091)
# round the boarded tunnel (09f / 24e at x 8), all solid as before.
L = Layout('LAYOUT_GARDENSHADE')
for _y in (0, 1):
    for _x in (0, 1): L.set(_x, _y, 0x0C6, 1)
for _x in range(2, 11):
    if _x != 8:
        L.set(_x, 0, 0x0A9, 1); L.set(_x, 1, 0x091, 1)
L.save()
# OLD RAIL BRIDGE south gatehouse (round 30): its roof's back row (18-23,88, Route 110 pieces that stood in the canal) kept
# the old cells' collision 0 / elevation 1 and the metatiles are ocean water, so a POKeMON with SURF (or the RAFT) could
# sail onto the roof from the bank at 17,88. Solid now.
L = Layout('LAYOUT_OLD_RAIL_BRIDGE')
for _x in range(18, 24):
    L.set(_x, 88, L.get(_x, 88)[0], 1)
L.save()
# The signal box's roof (stamp at 4-8, 73-78) kept two cells of the old layout's water at its top corners (4,73 / 8,73):
# dark blue squares you could raft onto. Grass like the row above.
for _x in (4, 8):
    L.set(_x, 73, 0x001, 0, 3)
L.save()
