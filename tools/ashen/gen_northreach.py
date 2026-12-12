"""North Reach, redrawn (postgame-area redesign). Run from repo root, after gen_postgame_reach.py (which still points the
map at the vanilla Route 115 layout). Re-runnable: drawn from scratch.

Old: Route 115 as-is (the beach, the ash plateau, Meteor Falls). New (40x80, own LAYOUT_NORTH_REACH, General +
Fallarbor): the coast road north of the Brineworks. Sea on the west (shore pieces by an autotiler learned from vanilla
beaches, primary metatiles only), a rock wall on the east (the General mountain autotiler from gen_glassfields'
vanilla mountain routes), forest in between (2x2 trees on an even grid), and a walkable road the whole way up.
  The road winds: x 20-21 from the Brineworks, east on rows 70-71, north on x 24-25 through the woods, west on rows
  40-41, north on x 14-15 past the cliff and the meadow, east on rows 14-15, north on x 20-21 to the grove.
  Rows 60-79, THE HEARTH FIELD: the road in from the Brineworks, the hearth / sapling stone (sign 16,64), the
     elder or the volunteer, the ending trainers, berry trees.
  Rows 40-59, THE BURNT WOODS: the road through the trees; a west clearing (VESTA, hidden Heart Scale), an east clearing
     (MASON) and, behind a Rock Smash rock (26,51), the Full Restore pocket.
  Rows 28-39, THE CLIFF ROAD: open ground by the beach; the sealed cave mouth in the rock wall (sign 29,37). A raft-only
     islet off the beach (Leftovers).
  Rows 12-27, THE NORTH MEADOW: tall grass, GRIT and OKORO, the Ability Capsule.
  Rows 0-11, THE GROVE: CALLOWAY (13,7) and Ho-Oh / Celebi (13,6) in the clearing at the top; the Kelpsy trees beside it.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges.
"""
import json, math, os, random, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid
from autotile import Autotiler, vanilla_cells

W, H = 40, 80
LID = 'LAYOUT_NORTH_REACH'
rnd = random.Random(115)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL, SAND, WATER = cell(0x001), cell(0x00D), cell(0x124), cell(0x170, 0, 1)

# ---------------- classes ----------------
def coast(y):                      # first land column
    if y >= 72: return 5
    if y >= 40: return 9 + round(1.5 * math.sin(y / 5.0))
    return 7 + round(1.5 * math.sin(y / 6.0))
def mtn_x(y):                      # first rock column on the east
    if 34 <= y <= 41: return 29
    if y < 12: return 32
    return 33
cls = [['L'] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if x < coast(y): cls[y][x] = 'W'
        elif x >= mtn_x(y): cls[y][x] = 'M'
for y in range(28, 33):            # the raft-only islet
    for x in range(1, 4): cls[y][x] = 'L'

# forest everywhere on land, then the open ground carved out (even grid)
forest = [[cls[y][x] == 'L' for x in range(W)] for y in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)): forest[y][x] = False
carve(0, 60, 31, 79)               # the hearth field (and its beach)
carve(22, 40, 25, 59)              # the road through the burnt woods
carve(14, 40, 21, 41)              #   and its bend west
carve(10, 46, 17, 53)              # west clearing
carve(18, 48, 21, 49)              #   its way in
carve(26, 51, 27, 51)              # the Rock Smash gap (rock at 26,51)
carve(28, 48, 31, 57)              # the Full Restore pocket
carve(0, 28, 31, 39)               # the cliff road
carve(0, 12, 31, 27)               # the north meadow
carve(18, 0, 21, 11)               # the road into the grove
carve(8, 2, 17, 11)                # THE GROVE
carve(22, 6, 27, 11)               # the Kelpsy clearing
def clump(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): forest[y][x] = cls[y][x] == 'L'
clump(22, 16, 25, 19); clump(8, 24, 11, 27); clump(26, 24, 29, 27); clump(18, 30, 21, 33); clump(26, 32, 29, 35)
clump(10, 36, 13, 37); clump(28, 62, 31, 65); clump(8, 70, 11, 73)
for y in range(H):                 # the beach stays open
    for x in range(W):
        if cls[y][x] == 'L' and x < coast(y) + 2: forest[y][x] = False
for y in range(28, 33):
    for x in range(1, 4): forest[y][x] = False
for y in range(76, 80):            # the Brineworks' tree line carries on over the seam (its road is x 18-23)
    for x in list(range(8, 18)) + list(range(24, 32)): forest[y][x] = True

# ---------------- mountains (rules from vanilla mountain routes) ----------------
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

# ---------------- shores (learned from vanilla beaches) ----------------
at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
for name, w, h in (('Route115', 40, 80), ('Route104', 40, 80), ('Route109', 40, 63), ('Route103', 80, 22)):
    at.learn(*vanilla_cells('data/layouts/%s/map.bin' % name, w, h), value_ok=lambda v: (v & 0x3FF) < 0x200)
wm = [['W' if cls[y][x] == 'W' else 'L' for x in range(W)] for y in range(H)]

out = [[GRASS] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
mtn = [[cls[y][x] == 'M' for x in range(W)] for y in range(H)]
for y in range(H):
    for x in range(W):
        if cls[y][x] == 'M':
            put(x, y, cell(mpick(mkey(mtn, x, y)), 1, 0), 'rock')
        elif cls[y][x] == 'W':
            v = at.pick(wm, x, y)
            put(x, y, v if v is not None else WATER, 'sea')
        else:
            v = at.pick(wm, x, y)
            if v is not None: put(x, y, v, 'shore')
            elif x < coast(y) + 3 or (y in range(28, 33) and x < 4): put(x, y, SAND, 'sand')
for y in range(H):
    for x in range(W):
        if not forest[y][x] or (x, y) in kind: continue
        T = lambda dx, dy: not (0 <= x + dx < W and 0 <= y + dy < H) or forest[y + dy][x + dx]
        if y % 2 == 0: m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
        else: m = (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
        put(x, y, cell(m[x % 2], 1), 'wood')

# ---------------- the road ----------------
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(20, 70, 21, 79); R(20, 70, 25, 71); R(24, 40, 25, 71); R(14, 40, 25, 41); R(14, 14, 15, 41)
R(14, 14, 21, 15); R(20, 0, 21, 15)
for (x, y) in road:
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= y + dy < H)
    if forest[y][x]: forest[y][x] = False
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# ---------------- ground detail ----------------
for (x0, y0, x1, y1) in ((10, 46, 15, 52), (22, 54, 23, 57), (10, 13, 17, 20), (24, 14, 31, 22), (12, 30, 17, 36),
                         (24, 68, 29, 75), (8, 3, 11, 5)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) not in kind and not forest[y][x]: put(x, y, TALL, 'tall')
for (x, y) in ((14, 64), (15, 64), (17, 64), (16, 65)):          # the hearth / sapling ring around the stone
    put(x, y, cell(0x004), 'flower')
put(16, 64, cell(0x003, 1), 'sign')
# the canopy cells that close the Rock Smash gap above the rock
put(26, 50, cell(0x0C6, 1), 'wood'); put(27, 50, cell(0x0C6, 1), 'wood')
put(7, 78, cell(0x0C6, 1), 'wood'); put(7, 79, cell(0x0C6, 1), 'wood')   # the Brineworks' fence post (7,0) carries on

d = 'data/layouts/NorthReach'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/Route115/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'NorthReach_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Fallarbor', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/NorthReach/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_REACH_KELPSY_1': (23, 8), 'LOCALID_REACH_KELPSY_2': (24, 8), 'LOCALID_REACH_KELPSY_3': (25, 8),
       'LOCALID_REACH_BLUK_1': (27, 70), 'LOCALID_REACH_BLUK_2': (28, 70),
       'LOCALID_REACH_ROCK': (26, 51), 'LOCALID_REACH_MAX_REVIVE': (16, 52), 'LOCALID_REACH_BOOTS': (9, 9),
       'LOCALID_REACH_ABILITY_CAPSULE': (30, 13), 'LOCALID_REACH_FULL_RESTORE': (30, 56),
       'LOCALID_REACH_ASH_CANDY': (14, 74), 'LOCALID_REACH_LEFTOVERS': (2, 30),
       'LOCALID_REACH_FLINT': (23, 62), 'LOCALID_REACH_VESTA': (13, 48), 'LOCALID_REACH_GRIT': (18, 16),
       'LOCALID_REACH_ELDER': (16, 66), 'LOCALID_REACH_SETTLER': (13, 68), 'LOCALID_REACH_CALLOWAY_BURN': (13, 7),
       'LOCALID_REACH_HO_OH': (13, 6), 'LOCALID_REACH_PIPPA': (27, 62), 'LOCALID_REACH_MASON': (23, 53),
       'LOCALID_REACH_OKORO': (9, 22), 'LOCALID_REACH_VOLUNTEER': (16, 66), 'LOCALID_REACH_SOIL_TESTER': (13, 68),
       'LOCALID_REACH_CALLOWAY_SEAL': (13, 7), 'LOCALID_REACH_CELEBI': (13, 6)}
for o in dj['object_events']:
    o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] == 'LOCALID_REACH_OKORO': o['movement_type'] = 'MOVEMENT_TYPE_FACE_RIGHT'
    if o['local_id'] == 'LOCALID_REACH_MASON': o['movement_type'] = 'MOVEMENT_TYPE_FACE_UP_AND_LEFT'
for b in dj['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 11, 50
    elif b['script'] == 'NorthReach_EventScript_Sign': b['x'], b['y'] = 16, 64
    elif b['script'] == 'NorthReach_EventScript_CaveSign': b['x'], b['y'] = 29, 37
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
