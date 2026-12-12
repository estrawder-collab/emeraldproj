"""Withered Walk, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: stamps come from the layout at REV.

Old: Route 117 (two ponds, day care, flower beds along a straight road). New (60x20): a dead farm belt. The road comes in
from Gardenshade on rows 9-11 (west), bends up past an orchard of burnt fruit trees and runs east on rows 7-9 to Rustline.
North of it: a fenced plot of dead flowers, a cut-tree pocket (Revive), a big boulder, the shuttered farmhouse (old day care)
and a fenced meadow of tall grass. South: the charred orchard, a second plot, the irrigation pond, the dead grove with its
berry planter, and a wide tall-grass field. Trainers watch the road from the verges.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, random, struct, subprocess
from collections import Counter, defaultdict

REV = '77aa62b4'
LAYOUT = 'data/layouts/WitheredWalk/map.bin'
W, H = 60, 20
old = subprocess.run(['git', 'show', '%s:%s' % (REV, LAYOUT)], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
CE = defaultdict(Counter)
for y in range(H):
    for x in range(W):
        v = ov(x, y); CE[v & 0x3FF][v >> 10] += 1
def mt(m, col=None):
    if col is None:
        col = (CE[m].most_common(1)[0][0] & 3) if CE[m] else 0
    return m | (col << 10) | (3 << 12)
rnd = random.Random(31)
out = [[mt(0x001, 0)] * W for _ in range(H)]
kind = {}
def put(x, y, m, col=None, k=None):
    out[y][x] = mt(m, col)
    if k: kind[(x, y)] = k

# ---------------- forest + trees ----------------
FOREST = set()
for x in range(W):
    for y in (0, 18, 19): FOREST.add((x, y))
for y in range(0, 8): FOREST.add((0, y))
for y in range(13, 20): FOREST.add((0, y))
for y in range(0, 6): FOREST.add((W - 1, y))
for y in range(11, 20): FOREST.add((W - 1, y))
for (x, y) in FOREST: put(x, y, 0x0C6 if (x * 3 + y) % 4 else 0x0C7, 1, 'forest')
CHAR = {0x1D4: 0x22F, 0x1D5: 0x231, 0x1DC: 0x22E, 0x1DD: 0x232, 0x1D6: 0x22D, 0x1D7: 0x23B, 0x1E6: 0x230, 0x1E7: 0x233}
def tree(x, y, charred=True, top_open=True, bottom_open=True):
    a, b = (0x1D6, 0x1D7) if top_open else (0x1D4, 0x1D5)
    c, d = (0x1E6, 0x1E7) if bottom_open else (0x1DC, 0x1DD)
    for (cx, cy, m) in [(x, y, a), (x + 1, y, b), (x, y + 1, c), (x + 1, y + 1, d)]:
        put(cx, cy, CHAR[m] if charred else m, 1, 'tree')

# ---------------- road ----------------
road = set()
def rect(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
rect(0, 9, 14, 11); rect(12, 7, W - 1, 9)
for (x, y) in road:
    R = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, row[0] if not w else row[2] if not e else row[1], 0, 'road')

# ---------------- stamps from the old layout ----------------
def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            out[ny + j][nx + i] = ov(ox + i, oy + j); kind[(nx + i, ny + j)] = k
stamp(7, 3, 8, 5, 4, 1)          # fenced plot of dead flowers (north-west)
stamp(32, 1, 6, 4, 14, 1)        # the big boulder
stamp(49, 2, 5, 4, 36, 2)        # shuttered farmhouse (old day care): sign 36,5, door 38,5
stamp(8, 13, 9, 5, 14, 12)       # second plot (south)
stamp(20, 10, 8, 8, 26, 10)      # irrigation pond
stamp(38, 9, 8, 6, 36, 11)       # dead grove with the berry planter (berries 39-41,15)

# the cut-tree pocket (Revive at 2,2, cut tree at 2,6)
for y in range(1, 6):
    for x in (1, 3): put(x, y, 0x0C6, 1, 'forest')
put(2, 1, 0x0C7, 1, 'forest')

# charred orchard (south-west): two rows of burnt fruit trees with a walk between
for x in (1, 4, 7, 10):
    tree(x, 13); tree(x, 16, bottom_open=False)

# the farmyard fence and the meadow (north-east)
for x in range(42, W - 1):
    if x in (48, 49): continue                         # the meadow gate
    put(x, 5, 0x290 if x in (42, 50) else 0x291, 1, 'fence')
TALL = set()
def tall(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) not in kind and (x, y) not in road: TALL.add((x, y))
tall(43, 1, 57, 4); tall(46, 11, 57, 17); tall(23, 13, 25, 17); tall(33, 13, 35, 17); tall(2, 12, 12, 12)
for (x, y) in TALL: put(x, y, 0x00D, 0, 'tall')

# ---------------- scars ----------------
def walkable_share(m):
    c = CE[m]; t = sum(c.values()); return sum(v for k, v in c.items() if (k & 3) == 0) / t if t else 0
GRASS_SCORCH = [m for m in (0x207, 0x21F, 0x23D, 0x23F, 0x245, 0x24E, 0x252, 0x257) if walkable_share(m) > 0.9]
PATH_SCORCH = {0x119: [m for m in (0x220, 0x221, 0x241, 0x246, 0x24D, 0x253, 0x259) if walkable_share(m) > 0.9],
               0x121: [m for m in (0x21D, 0x23E, 0x242, 0x24A, 0x24C, 0x254, 0x258) if walkable_share(m) > 0.9],
               0x129: [m for m in (0x21E, 0x240, 0x247, 0x251) if walkable_share(m) > 0.9]}
for y in range(H):
    for x in range(W):
        m = out[y][x] & 0x3FF
        if (x, y) in kind and kind[(x, y)] not in ('road',): continue
        if m == 0x001 and GRASS_SCORCH and rnd.random() < 0.12: put(x, y, rnd.choice(GRASS_SCORCH), 0)
        elif m in PATH_SCORCH and PATH_SCORCH[m] and rnd.random() < 0.12: put(x, y, rnd.choice(PATH_SCORCH[m]), 0)
        elif m in (0x0C6, 0x0C7) and rnd.random() < 0.3: put(x, y, 0x229 if m == 0x0C6 else 0x22A, 1)

SIGNS = {'WitheredWalk_EventScript_WestSign': (3, 8), 'WitheredWalk_EventScript_EastSign': (56, 10)}
for (x, y) in SIGNS.values(): put(x, y, 0x003, 1, 'sign')
open(LAYOUT, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/WitheredWalk/map.json'; d = json.load(open(p))
POS = {'LOCALID_WITHERED_BRANDI': (13, 5, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_WITHERED_MELINA': (21, 4, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_WITHERED_AISHA': (34, 11, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_WITHERED_DEREK': (23, 11, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_WITHERED_GARDENER': (6, 15, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_WITHERED_OLD_MAN': (40, 6, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_WITHERED_GIRL': (52, 14, None),
       'LOCALID_WITHERED_BERRY_0': (39, 15, None), 'LOCALID_WITHERED_BERRY_1': (40, 15, None),
       'LOCALID_WITHERED_BERRY_2': (41, 15, None),
       'LOCALID_WITHERED_ITEM_3': (55, 16, None), 'LOCALID_WITHERED_ITEM_5': (2, 2, None),
       'LOCALID_WITHERED_CUT_TREE_4': (2, 6, None)}
for o in d['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
bg = []
def sign(x, y, s, face='BG_EVENT_PLAYER_FACING_ANY'):
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': face, 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
sign(36, 5, 'WitheredWalk_EventScript_DayCareSign')
sign(38, 5, 'WitheredWalk_EventScript_DayCareDoor', 'BG_EVENT_PLAYER_FACING_NORTH')
hid = [b for b in d['bg_events'] if b['type'] == 'hidden_item']
for b, (x, y) in zip(hid, [(5, 15), (31, 8), (56, 2)]):
    b['x'], b['y'] = x, y; bg.append(b)
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print('ok')
