"""Spire Road, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: drawn from scratch (forest everywhere,
clearings carved on an even grid so the 2x2 trees stay whole); the sealed tomb, a pond and the berry soil are stamped from
the old Route 120 layout at REV.

Old: Route 120 as-is (bridges over ponds, the marsh, the long cliff). New (40x100, own LAYOUT_SPIRE_ROAD, Fortree tileset):
a forest road. From the Skyway (west edge, rows 6-11) it turns south at x 18-21 and runs down the middle of the wood; the
way to the Halcyon Spire leaves east on rows 52-59. Side clearings off the road: the pilgrims' rest (north-east), the
marsh (west), the long meadow with its berry trees (east), the hollow (west), and down the southern road the pond and the
sealed tomb. Cut trees close two item pockets.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys

REV = 'e6bec610'
W, H = 40, 100
LID = 'LAYOUT_SPIRE_ROAD'
old = subprocess.run(['git', 'show', '%s:data/layouts/Route120/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(120)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL = cell(0x001), cell(0x00D)

open_ = [[False] * W for _ in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): open_[y][x] = True
carve(0, 6, 21, 11)        # in from the Skyway
carve(18, 6, 21, 59)       # the road south
carve(18, 52, W - 1, 59)   # out to the Halcyon Spire
carve(18, 60, 21, 91)      # the southern road
carve(24, 2, 37, 15); carve(22, 8, 23, 9)      # A: pilgrims' rest
carve(2, 14, 15, 31); carve(16, 20, 17, 21)    # B: the marsh
carve(24, 20, 35, 45); carve(22, 30, 23, 31)   # C: the long meadow
carve(36, 40, 37, 41)                          #    its pocket (cut tree)
carve(4, 34, 15, 49); carve(16, 40, 17, 41)    # D: the hollow
carve(24, 64, 35, 79); carve(22, 66, 23, 67)   # F: the pond
carve(2, 82, 17, 97)                           # E: the sealed tomb
carve(10, 2, 11, 5)                            # north pocket (cut trees at 10,5 / 11,5)

out = [[GRASS] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if open_[y][x]: continue
        T = lambda dx, dy: not (0 <= x + dx < W and 0 <= y + dy < H) or not open_[y + dy][x + dx]
        if y % 2 == 0:
            m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
        else:
            m = (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
        put(x, y, cell(m[x % 2], 1), 'wood')

road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(0, 8, 20, 9); R(19, 8, 20, 91); R(19, 55, W - 1, 56); R(6, 90, 20, 91)
for (x, y) in road:
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            put(nx + i, ny + j, ov(ox + i, oy + j), k)
stamp(4, 52, 7, 4, 5, 84)             # the sealed tomb: door (8,87)
stamp(0, 80, 9, 8, 26, 70)            # the pond
stamp(4, 79, 4, 1, 26, 65)            # berry soil (pond clearing)
stamp(4, 79, 3, 1, 12, 86)            # berry soil (tomb clearing)
for (x, y) in ((6, 40), (10, 46), (28, 12), (8, 20), (12, 94)):     # small boulders
    stamp(3, 50, 2, 2, x, y)

# pocket mouths
put(35, 41, cell(0x0C6, 1), 'wood')                                 # beside the meadow pocket's cut tree (35,40)
kind[(35, 40)] = 'mouth'; kind[(10, 5)] = 'mouth'; kind[(11, 5)] = 'mouth'

for (x0, y0, x1, y1) in ((26, 3, 35, 6), (3, 15, 14, 19), (3, 25, 14, 30), (26, 22, 33, 28), (26, 34, 33, 39),
                         (5, 43, 14, 48), (28, 58, 37, 59), (3, 92, 16, 96), (29, 65, 34, 68)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if open_[y][x] and (x, y) not in kind: put(x, y, TALL, 'tall')

SIGNS = {'SpireRoad_EventScript_WestSign': (3, 10)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')

d = 'data/layouts/SpireRoad'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(subprocess.run(['git', 'show', 'HEAD:data/layouts/Route120/border.bin'],
                                                   capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'SpireRoad_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Fortree', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/SpireRoad/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_SPIRE_ROAD_KIRA': (26, 9, None), 'LOCALID_SPIRE_ROAD_PILGRIM': (34, 8, None),
       'LOCALID_SPIRE_ROAD_HAYATE': (14, 22, 'MOVEMENT_TYPE_TREE_DISGUISE'),
       'LOCALID_SPIRE_ROAD_BRANDT': (24, 36, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_SPIRE_ROAD_ELISE': (31, 43, 'MOVEMENT_TYPE_FACE_UP_AND_LEFT'),
       'LOCALID_SPIRE_ROAD_ROOK': (13, 40, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_SPIRE_ROAD_HOLM': (25, 66, 'MOVEMENT_TYPE_FACE_LEFT'),
       'LOCALID_SPIRE_ROAD_SURVEYOR': (10, 90, 'MOVEMENT_TYPE_WANDER_AROUND'),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_0': (26, 65, None), 'LOCALID_SPIRE_ROAD_BERRY_TREE_1': (27, 65, None),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_2': (28, 65, None), 'LOCALID_SPIRE_ROAD_BERRY_TREE_3': (29, 65, None),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_4': (12, 86, None), 'LOCALID_SPIRE_ROAD_BERRY_TREE_5': (13, 86, None),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_6': (14, 86, None),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_7': (12, 84, None), 'LOCALID_SPIRE_ROAD_BERRY_TREE_8': (13, 84, None),
       'LOCALID_SPIRE_ROAD_BERRY_TREE_9': (14, 84, None),
       'LOCALID_SPIRE_ROAD_CUTTABLE_TREE_20': (35, 40, None), 'LOCALID_SPIRE_ROAD_CUTTABLE_TREE_31': (10, 5, None),
       'LOCALID_SPIRE_ROAD_CUTTABLE_TREE_32': (11, 5, None),
       'LOCALID_SPIRE_ROAD_ITEM_BALL_21': (3, 96, None), 'LOCALID_SPIRE_ROAD_ITEM_BALL_27': (6, 15, None),
       'LOCALID_SPIRE_ROAD_ITEM_BALL_28': (34, 77, None), 'LOCALID_SPIRE_ROAD_ITEM_BALL_43': (37, 40, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
stamp(4, 79, 3, 1, 12, 84)            # soil for the second berry row
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
bg.append({'type': 'sign', 'x': 8, 'y': 87, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
           'script': 'SpireRoad_EventScript_SealedTomb'})
HID = {'FLAG_HIDDEN_ITEM_ROUTE_120_RARE_CANDY_1': (10, 2), 'FLAG_HIDDEN_ITEM_ROUTE_120_REVIVE': (32, 12),
       'FLAG_HIDDEN_ITEM_ROUTE_120_RARE_CANDY_2': (2, 90), 'FLAG_HIDDEN_ITEM_ROUTE_120_ZINC': (26, 44),
       'FLAG_HIDDEN_ITEM_ASHEN_RAD_20': (29, 10)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID[b['flag']]; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
