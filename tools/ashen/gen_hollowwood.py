"""Hollow Wood, redrawn (interior redesign). Run from repo root. Re-runnable: drawn from scratch (forest everywhere,
clearings carved on an even grid so the 2x2 trees stay whole); only the gate pieces are stamped from vanilla Petalburg
Woods.

Old: Petalburg Woods as-is. New (40x40, own LAYOUT_HOLLOW_WOOD, General + Rustboro, whose scar art gen_scars drew): the
wood burned from its heart outwards, so the trees are charred near the middle and green at the rim.
  North gate (warps 18-19,5) -> the north glade (sign) -> a short path down into THE HOLLOW, a round clearing around the
  dead giant (a block of four charred trees) where the hermit and the Covenant scout keep watch.
  West: the ash drift, a tall-grass meadow (LYLE), joined to the hollow and to the south-west clearing.
  East: the fallen line, a long aisle of downed logs (the boy), joined to the glade and the south-east clearing.
  South: two gates (warps 8-9,34 and 30-31,34) back to the Hollow Road.
  A cut-tree pocket above the glade holds the Great Ball.
No ledges: every gate reaches every other both ways.
After it: check_maps, check_reach, check_routes (no connections, so no seam/border/edge tools).
"""
import json, math, os, random, struct, subprocess, sys

W, H = 40, 40
LID = 'LAYOUT_HOLLOW_WOOD'
VAN = subprocess.run(['git', 'show', 'd425e1a4~1:data/layouts/PetalburgWoods/map.bin'],
                     capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', VAN, (y * 48 + x) * 2)[0]
rnd = random.Random(44)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL = cell(0x001), cell(0x00D)
CHAR = {0x1D4: 0x209, 0x1D5: 0x20B, 0x1DC: 0x20A, 0x1DD: 0x20C, 0x1E4: 0x20D, 0x1E5: 0x20E, 0x1E6: 0x212,
        0x1E7: 0x20F, 0x1D6: 0x211, 0x1D7: 0x210, 0x1F2: 0x213, 0x1F3: 0x214}
SCORCH = [0x215, 0x216, 0x217, 0x218, 0x219, 0x21A, 0x21B, 0x21C]
LOG = (0x0D5, 0x087, 0x0D6)          # fallen log: left end, middle, right end (solid)
CX, CY = 20, 22                      # the dead giant

open_ = [[False] * W for _ in range(H)]
def carve(x0, y0, x1, y1, v=True):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): open_[y][x] = v
carve(18, 0, 19, 7)                          # north gate path
carve(12, 6, 23, 11)                         # the north glade
carve(22, 2, 23, 5)                          # cut-tree pocket (cut trees at 22,5 / 23,5)
carve(18, 12, 19, 15)                        # the trail down into the hollow
carve(14, 16, 25, 27)                        # THE HOLLOW
carve(18, 20, 21, 23, False)                 #   the dead giant in its middle
carve(4, 8, 11, 9); carve(4, 10, 5, 13)      # the west trail from the glade
carve(2, 14, 11, 23)                         # the ash drift
carve(6, 18, 7, 19, False)                   #   one tree left standing in it
carve(12, 20, 13, 21)                        #   its gap into the hollow
carve(4, 24, 5, 27)                          #   and its trail down to the south-west clearing
carve(4, 28, 13, 33)                         # south-west clearing
carve(10, 30, 11, 31, False)
carve(8, 34, 9, H - 1)                       # south-west gate path
carve(24, 8, 29, 9)                          # the east trail from the glade
carve(30, 8, 35, 27)                         # the fallen line
carve(26, 22, 29, 23)                        #   its gap into the hollow
carve(34, 28, 35, 29)                        #   and down into the south-east clearing
carve(22, 28, 23, 29)                        # the hollow's south trail
carve(22, 30, 35, 33)                        # south-east clearing
carve(26, 30, 27, 31, False)
carve(30, 34, 31, H - 1)                     # south-east gate path

out = [[GRASS] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
def burnt(x, y):
    """Charred near the heart, green at the rim; decided per 2x2 tree so a tree is never half burnt."""
    tx, ty = x // 2 * 2, y // 2 * 2
    d = math.hypot(tx + 1 - CX, ty + 1 - CY)
    r = random.Random(tx * 97 + ty).random()
    return d < 11 + r * 6
for y in range(H):
    for x in range(W):
        if open_[y][x]: continue
        T = lambda dx, dy: not (0 <= x + dx < W and 0 <= y + dy < H) or not open_[y + dy][x + dx]
        if y % 2 == 0:
            m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
        else:
            m = (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
        m = m[x % 2]
        put(x, y, cell(CHAR[m] if burnt(x, y) else m, 1), 'wood')

# gates, stamped from vanilla (path 205, gate 203 north / 204 south, fence 149)
for j in range(6):
    for i in range(2):
        put(18 + i, j, ov(14 + i, j), 'gate')
for i in (0, 1, 4, 5):
    put(16 + i, 4, ov(12 + i, 4), 'gate'); put(16 + i, 5, ov(12 + i, 5), 'gate')
for gx in (6, 28):
    for i in range(6):
        put(gx + i, 34, ov(14 + i, 38), 'gate')
    for j in range(1, H - 34):
        for i in (2, 3):
            put(gx + i, 34 + j, ov(14 + i, 38 + min(j, 5)), 'gate')

# fallen logs down the fallen line (zigzag) and one in the south-west clearing
def log(x, y, n):
    for i in range(n):
        put(x + i, y, cell(LOG[0] if i == 0 else LOG[2] if i == n - 1 else LOG[1], 1), 'log')
log(30, 12, 4); log(32, 17, 4); log(30, 24, 4); log(6, 29, 3)

# tall grass: the ash drift, the fallen line's south end, the south-east clearing's east side
for (x0, y0, x1, y1) in ((2, 14, 11, 23), (30, 18, 35, 21), (32, 30, 35, 33), (4, 30, 7, 33)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if open_[y][x] and (x, y) not in kind: put(x, y, TALL, 'tall')
for (x, y) in ((4, 14), (5, 14), (9, 16), (3, 21), (10, 22), (11, 20), (11, 21)):     # a few bare patches in the drift
    put(x, y, GRASS, 'ground')

# scorched ground around the dead giant, thinning out with distance
for y in range(H):
    for x in range(W):
        if open_[y][x] and (x, y) not in kind:
            d = math.hypot(x + 0.5 - CX, y + 0.5 - CY)
            if rnd.random() < max(0.0, 0.85 - d / 9):
                put(x, y, cell(rnd.choice(SCORCH)), 'scorch')
# rubble against the giant's trunk and in the clearings (solid)
for (x, y, m) in ((17, 21, 0x200), (24, 26, 0x201), (15, 17, 0x200), (33, 10, 0x201), (12, 32, 0x200)):
    put(x, y, cell(m, 1), 'rubble')

# the cut-tree pocket's mouth: both cells hold cut-tree objects
kind[(22, 5)] = 'mouth'; kind[(23, 5)] = 'mouth'

SIGNS = {'HollowWood_EventScript_Sign2': (13, 7), 'HollowWood_EventScript_Sign1': (24, 31)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x01B, 1), 'sign')

d = 'data/layouts/HollowWood'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(subprocess.run(['git', 'show', 'd425e1a4~1:data/layouts/PetalburgWoods/border.bin'],
                                                   capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'HollowWood_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Rustboro', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/HollowWood/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_HOLLOW_WOOD_LYLE': (6, 15, 'MOVEMENT_TYPE_FACE_DOWN_LEFT_AND_RIGHT', '3'),
       'LOCALID_HOLLOW_WOOD_SCOUT': (23, 23, 'MOVEMENT_TYPE_FACE_LEFT', '1'),
       'LOCALID_HOLLOW_WOOD_HERMIT': (17, 24, 'MOVEMENT_TYPE_LOOK_AROUND', None),
       'LOCALID_HOLLOW_WOOD_BOY': (34, 14, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', None),
       'LOCALID_HOLLOW_WOOD_CUTTABLE_TREE_0': (22, 5, None, None),
       'LOCALID_HOLLOW_WOOD_CUTTABLE_TREE_1': (23, 5, None, None),
       'LOCALID_HOLLOW_WOOD_ITEM_BALL_4': (22, 2, None, None),        # Great Ball, in the cut-tree pocket
       'LOCALID_HOLLOW_WOOD_ITEM_BALL_5': (35, 26, None, None),       # X Attack, end of the fallen line
       'LOCALID_HOLLOW_WOOD_ITEM_BALL_6': (2, 23, None, None),        # Ether, top of the ash drift
       'LOCALID_HOLLOW_WOOD_ITEM_BALL_11': (4, 33, None, None)}       # Paralyze Heal, south-west clearing
for o in dj['object_events']:
    x, y, mv, sight = POS[o['local_id']]
    o['x'], o['y'] = x, y
    if mv: o['movement_type'] = mv
    if sight: o['trainer_sight_or_berry_tree_id'] = sight
dj['warp_events'] = [{'x': x, 'y': y, 'elevation': 3, 'dest_map': 'MAP_HOLLOW_ROAD', 'dest_warp_id': str(i)}
                     for i, (x, y) in enumerate(((18, 5), (19, 5), (8, 34), (9, 34), (30, 34), (31, 34)))]
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
HID = {'FLAG_HIDDEN_ITEM_PETALBURG_WOODS_POTION': (35, 33),
       'FLAG_HIDDEN_ITEM_PETALBURG_WOODS_TINY_MUSHROOM_1': (17, 19),
       'FLAG_HIDDEN_ITEM_PETALBURG_WOODS_TINY_MUSHROOM_2': (22, 24),
       'FLAG_HIDDEN_ITEM_PETALBURG_WOODS_POKE_BALL': (2, 14)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID[b['flag']]; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
