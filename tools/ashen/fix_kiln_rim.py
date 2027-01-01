"""The Kiln's rock rim, redrawn (playtest, Jan 2027: "the rock tiles around this whole city are messed up").
gen_kiln.py built the bowl's wall out of Lavaridge's boulder-mound pieces (0x268-0x27F), which only tile as a lone
mound: stacked into a wall they left ridged strips, floating corners and a jut on the north-west. This redraws every rim
cell with the General mountain pieces (the same autotiler gen_northreach / gen_glassfields learn from vanilla mountain
routes), so the Kiln's walls look like the Glassfields cliffs next door. The north-west jut (x 2-3, rows 3-6) becomes
ground. Re-runnable: the rock mask is read from the layout (mound pieces or mountain pieces). After it: gen_border_subst,
gen_edge_extend, check_maps, check_edges.
"""
import os, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

P = 'data/layouts/TheKiln/map.bin'; W, H = 30, 24
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
WATERY = {0x0A0, 0x0A1, 0x0A2, 0x0A3, 0x0A8, 0x0A9, 0x0AA, 0x0AB, 0x0B0, 0x0B1, 0x0B2, 0x0B8, 0x0B9, 0x0BA}
def is_mtn(m): return 0x060 <= m <= 0x0BF and m not in WATERY
def mkey(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < len(M[0]) and 0 <= yy < len(M)) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
for name, w, h in (('Route111', 40, 140), ('Route112', 40, 60), ('Route114', 40, 80), ('Route115', 40, 80),
                   ('Route113', 100, 20)):
    V = grid(git_blob('data/layouts/%s/map.bin' % name), w, h)
    M = [[is_mtn(c[0]) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x]: RULES[mkey(M, x, y)][V[y][x][0]] += 1
def mpick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

GRASSY = {0x080: 0x068, 0x081: 0x069, 0x082: 0x06A}   # Route 111's sand-backed foot pieces -> the grass-backed ones
a = list(struct.unpack('<%dH' % (W * H), open(P, 'rb').read()))
def rockish(v):
    m = v & 0x3FF
    return 0x268 <= m <= 0x27F or (is_mtn(m) and (v >> 10) & 3)
def rim(x, y): return x <= 3 or x >= 27 or y <= 2 or y >= 20   # buildings stamped from Lavaridge carry mound bits too
rock = [[rockish(a[y * W + x]) and rim(x, y) for x in range(W)] for y in range(H)]
for y in range(3, 7):                       # the north-west jut: ground now
    for x in (2, 3):
        rock[y][x] = False; a[y * W + x] = cell(0x001)
for y in range(H):
    for x in range(W):
        if rock[y][x]: a[y * W + x] = cell(GRASSY.get(m := mpick(mkey(rock, x, y)), m), 1, 0)
a[2 * W + 28] = cell(0x079, 1, 0)
# The clinic's and mart's top rows were Lavaridge roof pieces drawn over rock (the old town backed onto the cliff):
# the clinic's corner and the mart's whole top row showed rock. Use the General roof tops (ash clinic, teal mart, as
# in Oldale) with mirrored copies for the right ends (new metatiles in gTileset_Lavaridge; Oldale's right ends are
# Petalburg pieces).
from tsedit import TilesetEditor
te = TilesetEditor('gTileset_General', 'gTileset_Lavaridge')
def mirror(mid):
    e = te.meta(mid)
    f = lambda v: v ^ 0x400
    ne = [f(e[1]), f(e[0]), f(e[3]), f(e[2]), f(e[5]), f(e[4]), f(e[7]), f(e[6])]
    return te.new_metatile(ne, te.attr(mid))
ROOFS = {12: (0x048, 0x049, mirror(0x049), mirror(0x048)), 18: (0x028, 0x029, 0x029, mirror(0x028))}
te.save()
for x0, row in ROOFS.items():
    for i, m in enumerate(row):
        a[8 * W + x0 + i] = cell(m, 1, a[8 * W + x0 + i] >> 12)           # the autotiler left a plain top above the spring's sand corner
open(P, 'wb').write(struct.pack('<%dH' % (W * H), *a))
inner = mpick((1 << len(NB)) - 1)
open('data/layouts/TheKiln/border.bin', 'wb').write(struct.pack('<4H', *[cell(inner, 1, 0)] * 4))
print('rim redrawn, inner piece %03x' % inner)
