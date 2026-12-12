"""Floodgate Road, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: drawn from scratch; the sluice house,
the pier and the berry soil are stamped from the old Route 121 layout at REV; canal shores by autotile.py (Route 110's stone
canal edges).

Old: Route 121 as-is (Safari Zone gatehouse, fenced fields, sea cliff). New (80x20, own LAYOUT_FLOODGATE_ROAD, still the
Lilycove tileset): the road from Lanternrow runs west along a levee (rows 8-10), drops at x 18-20 and reaches the Brineworks
on rows 12-13. South of the levee lies the walled CANAL (rows 13-16, x 23-74) that the old floodgates hold back: the
sluice house stands on the north bank, the old pier juts into the canal, and the canal's west end spills south off the map
towards the harbour. North: fields of tall grass, the berry rows, woods. Cut trees keep two pockets of items.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static, gen_door_lines; check_maps, check_reach,
check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autotile import Autotiler, vanilla_cells

REV = 'b4f3a625'
W, H = 80, 20
LID = 'LAYOUT_FLOODGATE_ROAD'
old = subprocess.run(['git', 'show', '%s:data/layouts/Route121/map.bin' % REV], capture_output=True, check=True).stdout
if len(old) < W * H * 2:
    old = subprocess.run(['git', 'show', 'HEAD:data/layouts/Route121/map.bin'], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(121)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL, WATER = cell(0x001), cell(0x00D), cell(0x170, 0, 1)

land = [[True] * W for _ in range(H)]
def water(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): land[y][x] = False
water(23, 13, 74, 16)        # the canal
water(23, 13, 28, H - 1)     # its outflow south, off the map

V, VW, VH = vanilla_cells('data/layouts/Route110/map.bin', 40, 100)
at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L').learn(V, VW, VH, only=lambda x, y: all(
    (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))
mask = [['L' if land[y][x] else 'W' for x in range(W)] for y in range(H)]
out = [[GRASS if land[y][x] else WATER for x in range(W)] for y in range(H)]
kind = {}
for y in range(H):
    for x in range(W):
        v = at.pick(mask, x, y)
        if v is not None:
            out[y][x] = v; kind[(x, y)] = 'shore'
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k

# woods
wood = set()
def forest(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind: wood.add((x, y))
forest(0, 0, W - 1, 1); forest(0, 2, 17, 3); forest(48, 2, 63, 3)
forest(0, 16, 21, 19); forest(30, 18, W - 1, 19); forest(76, 11, W - 1, 17); forest(0, 0, 1, 11)
for (x, y) in ((10, 2), (11, 2), (10, 3), (11, 3), (60, 2), (61, 2), (60, 3), (61, 3), (18, 16), (19, 16), (18, 17), (19, 17)):
    wood.discard((x, y))                                  # the three cut-tree pockets
for (x, y) in wood:
    T = lambda dx, dy: (x + dx, y + dy) in wood or not (0 <= x + dx < W and 0 <= y + dy < H)
    m = ((0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)) if y % 2 == 0 else ((0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7))
    put(x, y, cell(m[x % 2], 1), 'wood')

# the levee road
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(18, 8, W - 1, 10); R(18, 8, 20, 13); R(0, 12, 20, 13)
for (x, y) in road:
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# stamps from the old map
def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            put(nx + i, ny + j, ov(ox + i, oy + j), k)
stamp(35, 0, 6, 7, 32, 1)            # sluice house: door (34,6), sign post (36,7)
stamp(28, 13, 6, 5, 43, 12)          # the old pier, into the canal
stamp(14, 2, 4, 1, 12, 5)            # berry rows (north)
stamp(64, 14, 4, 1, 60, 11)          # berry rows (by the canal)

# the pocket mouths: a cut tree (object) beside a single canopy cell
for (x, y) in ((11, 4), (61, 4), (19, 15)):
    put(x, y, cell(0x0C6, 1), 'wood')
for (x, y) in ((10, 4), (60, 4), (18, 15)):
    kind[(x, y)] = 'mouth'
# tall grass and scorch
for (x0, y0, x1, y1) in ((3, 4, 11, 7), (22, 4, 30, 6), (40, 4, 47, 6), (62, 3, 74, 6), (2, 14, 14, 15),
                         (50, 11, 58, 12), (64, 11, 72, 12), (32, 17, 42, 17)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind: put(x, y, TALL, 'tall')

SIGNS = {'FloodgateRoad_EventScript_PierSign': (42, 11), 'FloodgateRoad_EventScript_SluiceSign': (36, 7)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')

# ---------------- save the layout ----------------
d = 'data/layouts/FloodgateRoad'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(subprocess.run(['git', 'show', 'HEAD:data/layouts/Route121/border.bin'],
                                                   capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'FloodgateRoad_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Lilycove', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/FloodgateRoad/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_FLOOD_CALE': (8, 8, 'MOVEMENT_TYPE_WALK_DOWN_AND_UP'),
       'LOCALID_FLOOD_TAMMY': (6, 15, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_FLOOD_PIPEFITTER': (24, 11, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_FLOOD_MYLES': (40, 7, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_FLOOD_PAT': (54, 11, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_FLOOD_VANESSA': (63, 6, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_FLOOD_MARCEL': (70, 7, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_FLOOD_BERRY_TREE_1': (12, 5, None), 'LOCALID_FLOOD_BERRY_TREE_2': (13, 5, None),
       'LOCALID_FLOOD_BERRY_TREE_3': (14, 5, None), 'LOCALID_FLOOD_BERRY_TREE_4': (15, 5, None),
       'LOCALID_FLOOD_BERRY_TREE_5': (60, 11, None), 'LOCALID_FLOOD_BERRY_TREE_6': (61, 11, None),
       'LOCALID_FLOOD_BERRY_TREE_7': (62, 11, None), 'LOCALID_FLOOD_BERRY_TREE_8': (63, 11, None),
       'LOCALID_FLOOD_CUTTABLE_TREE_14': (10, 4, None),       # north-west pocket (Carbos)
       'LOCALID_FLOOD_CUTTABLE_TREE_15': (60, 4, None),       # north-east pocket (Revive)
       'LOCALID_FLOOD_CUTTABLE_TREE_21': (18, 15, None),      # south-west pocket (Zinc)
       'LOCALID_FLOOD_ITEM_BALL_20': (10, 2, None), 'LOCALID_FLOOD_ITEM_BALL_27': (61, 2, None),
       'LOCALID_FLOOD_ITEM_BALL_28': (19, 17, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
    if o['local_id'] == 'LOCALID_FLOOD_MARCEL': o['trainer_sight_or_berry_tree_id'] = '3'
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
bg.append({'type': 'sign', 'x': 34, 'y': 6, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
           'script': 'FloodgateRoad_EventScript_SluiceDoor'})
HID = {'ITEM_HP_UP': (27, 5), 'ITEM_NUGGET': (47, 4), 'ITEM_FULL_HEAL': (73, 12), 'ITEM_MAX_REVIVE': (36, 17),
       'ITEM_GLOWING_RAD_STIM': (10, 14)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID[b['item']]; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
