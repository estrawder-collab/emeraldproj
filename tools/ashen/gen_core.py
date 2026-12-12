"""The Core, redrawn (postgame-area redesign; it is also the badge 10 / finale map). Run from repo root. Re-runnable:
drawn from scratch; only the south rim (the Core Lift station with its fence and cable, and the path down to the
League) is stamped from vanilla Mt Chimney at the same place, so the warps and the rim signs keep their cells.

Old: Mt Chimney (terraces, the crater lake of lava, the meteorite machine). New (40x47, own LAYOUT_THE_CORE, General +
Lavaridge): the blast crater around the reactor. Rock walls by an autotiler whose rules are read from vanilla Mt Chimney
and Jagged Pass (8 neighbours plus two above and below); the ground is Mt Chimney's ash rock.
  The molten core fills the north middle (lava 15-24, rows 0-7, its rim on row 8); the old control housing stands in its
  west edge (14,5-6), where ILSE waits on the west platform. The bowl below holds the Halcyon cement crews and the
  Covenant zealots among blast outcrops; Halcyon's works (tanks, generators, drills) fill the east platform. MAELIS waits
  in the middle of the bowl; the memorial stone / pilgrim stand at 21,17. The bowl opens south (x 23-30) onto the rim.
After it: gen_seam_tiles (no connections: nothing to do), gen_static; check_maps, check_reach.
"""
import json, os, random, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid, git_blob

W, H = 40, 47
LID = 'LAYOUT_THE_CORE'
rnd = random.Random(312)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
VAN = grid(git_blob('data/layouts/MtChimney/map.bin'), 40, 47)
MH = grid(git_blob('data/layouts/MagmaHideout_4F/map.bin'), 59, 28)
GROUND = cell(0x271)

NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
def is_rock(c): return c[1] != 0 and 0x268 <= c[0] <= 0x27F
def key(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < len(M[0]) and 0 <= yy < len(M)) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
for name, w, h in (('MtChimney', 40, 47), ('JaggedPass', 30, 46)):
    V = grid(git_blob('data/layouts/%s/map.bin' % name), w, h)
    M = [[is_rock(c) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x]: RULES[key(M, x, y)][V[y][x][0]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

# ---------------- floor plan ----------------
rock = [[True] * W for _ in range(H)]
def carve(x0, y0, x1, y1, v=False):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): rock[y][x] = v
carve(6, 2, 13, 10)            # west platform (the control housing)
carve(25, 2, 35, 13)           # east platform (Halcyon's works)
carve(5, 9, 33, 29)            # the bowl
carve(23, 29, 30, 30)          # down to the rim
carve(15, 9, 24, 9, True)      # under the core's rim
carve(16, 11, 19, 13, True)    # blast outcrops
carve(5, 20, 8, 24, True)
carve(30, 21, 33, 26, True)
carve(18, 24, 20, 26, True)
carve(5, 9, 5, 12, True); carve(33, 14, 33, 17, True)
RIM = (13, 31, 18, 13)         # vanilla rim block (x, y, w, h), stamped in place
for y in range(RIM[1], RIM[1] + RIM[3]):
    for x in range(RIM[0], RIM[0] + RIM[2]): rock[y][x] = is_rock(VAN[y][x])

out = [[GROUND] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if rock[y][x]: put(x, y, cell(pick(key(rock, x, y)), 1, 0), 'rock')

# the rim (Core Lift station, fence, cable, the path down to the League), in place
for y in range(RIM[1], RIM[1] + RIM[3]):
    for x in range(RIM[0], RIM[0] + RIM[2]):
        c = VAN[y][x]
        if not is_rock(c): put(x, y, cell(*c), 'rim')

# the molten core: lava 15-24 x rows 0-7, rim row 8 (pieces from Mt Chimney's crater)
x0, x1, y1 = 15, 24, 7
for y in range(0, y1 + 1):
    for x in range(x0, x1 + 1):
        if x == x0: m = 0x215 if y == y1 else 0x31C
        elif x == x1: m = 0x213 if y == y1 else 0x289
        else: m = rnd.choice((0x2BD, 0x2BD, 0x2BD, 0x21C))
        put(x, y, cell(m, 1, 0), 'lava')
for x in range(x0, x1 + 1):
    put(x, y1 + 1, cell(0x3A3, 1, 0), 'lava')
put(14, 5, cell(0x355, 1, 0), 'housing'); put(14, 6, cell(0x304, 1, 3), 'housing')   # the old control housing

# Halcyon's works on the east platform (Magma Hideout 4F machines)
def mstamp(sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w):
            c = MH[sy + j][sx + i]; put(dx + i, dy + j, cell(*c), 'machine')
TANK = (3, 20, 2, 3); GEN = (5, 21, 2, 3); DRILL = (12, 2, 2, 2); DRILL_DOWN = (5, 7, 2, 2)
for (p, x, y) in ((TANK, 26, 2), (GEN, 28, 2), (TANK, 33, 2), (DRILL, 34, 8), (DRILL_DOWN, 26, 9), (GEN, 6, 2)):
    mstamp(p[0], p[1], p[2], p[3], x, y)

# ash patches and dead trees in the bowl
for y in range(9, 30):
    for x in range(5, 34):
        if (x, y) in kind or rock[y][x]: continue
        if rnd.random() < 0.03: put(x, y, cell(0x2C4), 'ash')
for (x, y) in ((7, 27), (11, 21), (26, 15), (31, 28), (14, 26)):
    if (x, y) not in kind and (x, y + 1) not in kind:
        put(x, y, cell(0x2CD, 1, 0), 'tree'); put(x, y + 1, cell(0x2CC, 1, 3), 'tree')

d = 'data/layouts/TheCore'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/MtChimney/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'TheCore_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Lavaridge', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/TheCore/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_CORE_ILSE': (13, 6), 'LOCALID_CORE_MAELIS': (24, 19), 'LOCALID_CORE_DUFF': (9, 16),
       'LOCALID_CORE_EMBER': (13, 16), 'LOCALID_CORE_GRADY': (12, 11), 'LOCALID_CORE_SOOT': (27, 17),
       'LOCALID_CORE_PIA': (29, 8), 'LOCALID_CORE_ASHE': (7, 7), 'LOCALID_CORE_SURVIVOR': (19, 39),
       'LOCALID_CORE_SURVEYOR': (31, 12), 'LOCALID_CORE_MIXER': (31, 6), 'LOCALID_CORE_MEMORIAL': (21, 17),
       'LOCALID_CORE_PILGRIM': (21, 17)}
for o in dj['object_events']:
    o['x'], o['y'] = POS[o['local_id']]
for b in dj['bg_events']:
    if b.get('flag') == 'FLAG_HIDDEN_ITEM_ASHEN_RAD_21': b['x'], b['y'] = 32, 28
    if b.get('flag') == 'FLAG_HIDDEN_ITEM_ASHEN_RAD_22': b['x'], b['y'] = 9, 4
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/TheCore/scripts.inc'; s = open(p).read()
open(p, 'w').write(s.replace('(Mt Chimney layout', '(own layout, gen_core.py'))
print('ok')
