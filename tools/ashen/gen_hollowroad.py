"""Hollow Road, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: drawn from scratch; the shut shop, the
boarded house, the Hollow Wood archways and berry soil are stamped from the old layout at REV; the lake and the sea shore
are drawn by autotile.py with rules from vanilla Route 104 / 102 / 120.

Old: Route 104 (pond with bridges, flower shop, Briney's beach). New (40x80, LAYOUT_HOLLOW_ROAD, its own Rustboro copy):
north of the wood, the sunken lane from the Brineworks (x 20-21) runs straight to Hollow Wood's north arch (20-21,29-31),
between the shut-up village (shop, berry rows, the gravedigger) on the west and the dead lake on the east (fisherman, an
item pocket behind a cut tree). The wood is a wall of trees across rows 28-43; its two south arches (10-11 / 30-31,
41-43) let out onto the coast: the grey sea on the west, the boarded house above the beach, the meadow, and the road east
to the Old Quarter on rows 62-63.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autotile import Autotiler, vanilla_cells

REV = '827bf9a5'
W, H = 40, 80
LAYOUT = 'data/layouts/HollowRoad/map.bin'
old = subprocess.run(['git', 'show', '%s:%s' % (REV, LAYOUT)], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(104)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL, WATER = cell(0x001), cell(0x00D), cell(0x170, 0, 1)

land = [[True] * W for _ in range(H)]
def water(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): land[y][x] = False
water(26, 8, 36, 20); water(28, 6, 34, 7)            # the dead lake
water(0, 46, 6, H - 1); water(7, 56, 7, H - 1)       # the sea

at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
for name, w, h in (('Route104', 40, 80), ('Route102', 50, 20), ('Route120', 40, 100)):
    V, VW, VH = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
    at.learn(V, VW, VH, only=lambda x, y, V=V, VW=VW, VH=VH: all(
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

# trees (2x2 on an even grid); a third of them charred
tree = set()
def forest(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind: tree.add((x, y))
forest(0, 0, 1, 45); forest(38, 0, 39, 61); forest(0, 28, 39, 43)          # edges and the wood
forest(2, 0, 17, 1); forest(24, 0, 37, 3); forest(2, 26, 17, 27); forest(24, 24, 37, 27)
forest(8, 44, 39, 45); forest(14, 66, 39, 79); forest(36, 46, 37, 61); forest(8, 76, 13, 79)
CHAR = {0x1D4: 0x22B, 0x1D5: 0x22D, 0x1DC: 0x22C, 0x1DD: 0x22E}
for (x, y) in tree:
    T = lambda dx, dy: (x + dx, y + dy) in tree or not (0 <= x + dx < W and 0 <= y + dy < H)
    m = ((0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)) if y % 2 == 0 else ((0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7))
    m = m[x % 2]
    pass
    put(x, y, cell(m, 1), 'tree')

# the wood's archways (old 10-11: north arch rows 29-31, south arch rows 37-39)
def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            put(nx + i, ny + j, ov(ox + i, oy + j), k)
stamp(10, 29, 2, 3, 20, 29)          # north arch: warp row 30
stamp(10, 37, 2, 3, 10, 41)          # south-west arch: warp row 42
stamp(10, 37, 2, 3, 30, 41)          # south-east arch: warp row 42
stamp(3, 15, 6, 4, 4, 6)             # the shut shop: door (6,9)
stamp(15, 47, 5, 4, 10, 49)          # the boarded house: door (12,52)
stamp(33, 6, 5, 1, 4, 12)            # berry soil (village)
stamp(33, 6, 5, 1, 27, 22)           # berry soil (lake shore)

road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(20, 0, 21, 28); R(7, 10, 21, 11)                     # the sunken lane, and the village street
R(10, 44, 11, 63); R(30, 44, 31, 63); R(10, 62, W - 1, 63)
for (x, y) in road:
    if (x, y) in kind and kind[(x, y)] != 'tree': continue
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W and 0 <= y + dy < H)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# the lake pocket (cut tree 36,23 opens 36-37,24-25)
for (x, y) in ((36, 24), (37, 24), (36, 25), (37, 25)):
    put(x, y, GRASS, 'pocket')
put(37, 23, cell(0x0C6, 1), 'tree')
kind[(36, 23)] = 'mouth'

for (x0, y0, x1, y1) in ((3, 2, 16, 5), (12, 14, 17, 24), (2, 18, 9, 24), (24, 4, 25, 20), (14, 46, 28, 54),
                         (16, 56, 28, 60), (32, 46, 35, 60), (14, 64, 37, 65), (8, 64, 12, 74)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind: put(x, y, TALL, 'tall')

SIGNS = {'HollowRoad_EventScript_NorthSign': (22, 3), 'HollowRoad_EventScript_WoodSign': (18, 27),
         'HollowRoad_EventScript_SouthSign': (34, 61)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')
open(LAYOUT, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

p = 'data/maps/HollowRoad/map.json'; dj = json.load(open(p))
WARPS = [(20, 30), (21, 30), (10, 42), (11, 42), (30, 42), (31, 42)]
for w, (x, y) in zip(dj['warp_events'], WARPS):
    w['x'], w['y'] = x, y
POS = {'LOCALID_HOLLOW_IVAN': (24, 12, 'MOVEMENT_TYPE_FACE_LEFT'),
       'LOCALID_HOLLOW_MOURNER': (10, 15, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT'),
       'LOCALID_HOLLOW_GRAVEDIGGER': (4, 16, 'MOVEMENT_TYPE_LOOK_AROUND'),
       'LOCALID_HOLLOW_DARIAN': (17, 62, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_HOLLOW_BILLY': (23, 57, 'MOVEMENT_TYPE_WALK_SEQUENCE_DOWN_RIGHT_UP_LEFT'),
       'LOCALID_HOLLOW_PILGRIM': (33, 50, 'MOVEMENT_TYPE_WANDER_AROUND'),
       'LOCALID_HOLLOW_GIRL': (9, 56, 'MOVEMENT_TYPE_FACE_LEFT'),
       'LOCALID_HOLLOW_BERRY_TREE_9': (5, 12, None), 'LOCALID_HOLLOW_BERRY_TREE_10': (6, 12, None),
       'LOCALID_HOLLOW_BERRY_TREE_11': (7, 12, None),
       'LOCALID_HOLLOW_BERRY_TREE_12': (28, 22, None), 'LOCALID_HOLLOW_BERRY_TREE_13': (29, 22, None),
       'LOCALID_HOLLOW_BERRY_TREE_14': (30, 22, None),
       'LOCALID_HOLLOW_BERRY_TREE_16': (5, 13, None), 'LOCALID_HOLLOW_BERRY_TREE_17': (6, 13, None),
       'LOCALID_HOLLOW_BERRY_TREE_18': (7, 13, None), 'LOCALID_HOLLOW_BERRY_TREE_19': (8, 13, None),
       'LOCALID_HOLLOW_CUTTABLE_TREE_29': (36, 23, None),
       'LOCALID_HOLLOW_ITEM_BALL_20': (37, 25, None), 'LOCALID_HOLLOW_ITEM_BALL_28': (36, 25, None),
       'LOCALID_HOLLOW_ITEM_BALL_26': (26, 47, None), 'LOCALID_HOLLOW_ITEM_BALL_30': (3, 3, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
stamp(33, 6, 5, 1, 4, 13)            # second village berry row
open(LAYOUT, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
bg.append({'type': 'sign', 'x': 6, 'y': 9, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
           'script': 'HollowRoad_EventScript_ShutShop'})
bg.append({'type': 'sign', 'x': 12, 'y': 52, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
           'script': 'HollowRoad_EventScript_BoardedHouse'})
HID = {'FLAG_HIDDEN_ITEM_ROUTE_104_SUPER_POTION': (15, 3), 'FLAG_HIDDEN_ITEM_ROUTE_104_POKE_BALL': (3, 22),
       'FLAG_HIDDEN_ITEM_ROUTE_104_POTION': (20, 50), 'FLAG_HIDDEN_ITEM_ROUTE_104_ANTIDOTE': (10, 72),
       'FLAG_HIDDEN_ITEM_ROUTE_104_HEART_SCALE': (8, 47), 'FLAG_HIDDEN_ITEM_ASHEN_RAD_15': (25, 59)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID[b['flag']]; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
