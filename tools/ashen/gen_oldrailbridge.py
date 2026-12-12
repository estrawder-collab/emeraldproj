"""Old Rail Bridge, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: stamps come from the layout at REV.

Old: Route 110 (the cycling road's curves over the sea, a strip of land down the west side). New (40x100): a canal valley
crossed by the HIGH LINE, a dead-straight rail viaduct (closed, boarded gatehouses at both ends, one span collapsed into
the water). You walk the low road: down the west embankment, east under the viaduct to the long east island, back west
under it again to the signal-box island and onto the south bank to Saltgate. Shores are drawn by tools/ashen/autotile.py
from vanilla Route 110's stone canal edges.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autotile import Autotiler, vanilla_cells

REV = 'c2475938'
LAYOUT = 'data/layouts/OldRailBridge/map.bin'
W, H = 40, 100
old = subprocess.run(['git', 'show', '%s:%s' % (REV, LAYOUT)], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
V, VW, VH = vanilla_cells('data/layouts/Route110/map.bin', 40, 100)
rnd = random.Random(110)

def cell(m, col=0, elev=3):
    return m | (col << 10) | (elev << 12)
GRASS, TALL, WATER = cell(0x001), cell(0x00D), cell(0x170, 0, 1)

# ---------------- land / water mask ----------------
land = [[False] * W for _ in range(H)]
def L(x0, y0, x1, y1):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)): land[y][x] = True
L(0, 0, W - 1, 13)          # north bank
L(2, 14, 13, 45)            # west embankment
L(2, 39, 36, 43)            # first crossing under the viaduct (5 rows: curb, 3 ground, curb)
L(27, 30, 37, 61)           # east island
L(5, 55, 37, 59)            # second crossing
L(3, 55, 16, 85)            # signal-box island, joined to the south bank
L(0, 86, W - 1, H - 1)      # south bank
L(31, 70, 35, 75)           # islet (raft only)

# ---------------- shores: learned from Route 110 ----------------
cls = lambda v: 'W' if v >> 12 == 1 else 'L'
at = Autotiler(cls).learn(V, VW, VH, only=lambda x, y: all(
    (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1)
    if 0 <= x + dx < VW and 0 <= y + dy < VH))
mask = [['L' if land[y][x] else 'W' for x in range(W)] for y in range(H)]
out = [[GRASS if land[y][x] else WATER for x in range(W)] for y in range(H)]
kind = {}
for y in range(H):
    for x in range(W):
        v = at.pick(mask, x, y)
        if v is not None:
            out[y][x] = v
            kind[(x, y)] = 'shore'

def put(x, y, v, k):
    out[y][x] = v
    kind[(x, y)] = k

# ---------------- forest ----------------
def forest(x0, y0, x1, y1, keep=()):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind and (x, y) not in keep:
                put(x, y, cell(0x0C6 if (x * 3 + y) % 4 else 0x0C7, 1), 'forest')

# ---------------- road ----------------
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(14, 2, 17, 6); R(7, 5, 17, 7); R(7, 5, 9, 41); R(7, 40, 31, 42); R(29, 40, 31, 57); R(9, 56, 31, 58)
R(9, 56, 11, 95); R(9, 93, 18, 95); R(16, 93, 18, 99)

# ---------------- the HIGH LINE ----------------
VX = 20                          # left side column; deck 21-23; right side 24; shade 25
NH = (18, 6)                     # north gatehouse (6x5 stamp), its bottom row is 10
SH = (18, 88)                    # south gatehouse, its top row is 88
GAP = range(64, 70)              # the collapsed span
SIDE_L = [0x31C, 0x328, 0x330, 0x338, 0x340, 0x348]
SIDE_R = [0x329, 0x329, 0x331, 0x339, 0x341, 0x349]
def vcopy(sx, sy, w, h, dx, dy, k):
    for j in range(h):
        for i in range(w):
            put(dx + i, dy + j, V[sy + j][sx + i], k)
via = set()
for y in range(NH[1] + 5, SH[1]):
    for x in range(VX, VX + 6): via.add((x, y))
crossings = {39: 'band', 55: 'band'}     # first row of each 5-row crossing band
y = NH[1] + 5
while y < SH[1]:
    if y in crossings:
        vcopy(15, 68, 6, 5, VX, y, 'via')      # vanilla Route 110: the ground path running under the cycling road
        y += 5
        continue
    if land[y][VX + 1]:
        # over the banks: you can walk under it (deck elevation 15, sides are ground with the bridge's shadow)
        top = y + 1 < H and not land[y + 1][VX + 1]
        if top:
            vcopy(15, 72, 6, 1, VX, y, 'via')  # the bank's curb under the viaduct
        else:
            put(VX, y, V[69][15], 'via'); put(VX + 4, y, V[69][19], 'via'); put(VX + 5, y, V[69][20], 'via')
            for i in range(3):
                put(VX + 1 + i, y, V[69][16 + i], 'via')
        y += 1
        continue
    if y in GAP:
        for x in range(VX, VX + 6):
            put(x, y, WATER, 'gap')
        y += 1
        continue
    if y == GAP.start - 2:
        for i, m in enumerate((0x309, 0x30A, 0x30B)): put(VX + 1 + i, y, cell(m, 1, 4), 'via')
        put(VX, y, WATER, 'via'); put(VX + 4, y, WATER, 'via'); put(VX + 5, y, WATER, 'via')
    elif y == GAP.start - 1:
        for i, m in enumerate((0x311, 0x312, 0x313)): put(VX + 1 + i, y, cell(m, 1, 1), 'via')
        put(VX, y, WATER, 'via'); put(VX + 4, y, WATER, 'via'); put(VX + 5, y, WATER, 'via')
    elif y == GAP.stop:
        for i, m in enumerate((0x2F5, 0x2F6, 0x2F7)): put(VX + 1 + i, y, cell(m, 1, 4), 'via')
        put(VX, y, WATER, 'via'); put(VX + 4, y, WATER, 'via'); put(VX + 5, y, WATER, 'via')
    else:
        k = y % 6
        put(VX, y, cell(SIDE_L[k], 1, 1), 'via')
        for i, m in enumerate((0x2E5, 0x2FE, 0x2E6)): put(VX + 1 + i, y, cell(m, 1, 4), 'via')
        put(VX + 4, y, cell(SIDE_R[k], 1, 1), 'via')
        put(VX + 5, y, cell(0x171, 0, 1), 'via')
    y += 1
# the fallen span: a rock pile in the water
for (dx, dy, m) in ((0, 0, 0x150), (1, 0, 0x151), (0, 1, 0x158), (1, 1, 0x159)):
    put(VX + 2 + dx, GAP.start + 2 + dy, cell(m, 1, 1), 'gap')

# ---------------- stamps from the old layout ----------------
def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            put(nx + i, ny + j, ov(ox + i, oy + j), k)
stamp(14, 12, 6, 5, *NH)                 # north gatehouse: door (19,10)
stamp(15, 84, 6, 5, *SH)                 # south gatehouse: door (19,92)
stamp(9, 61, 5, 6, 4, 73)                # SIGNAL BOX 3: door (6,78)

# ---------------- ground cover ----------------
for (x, y) in road:
    if (x, y) in kind:
        continue
    Rr = lambda dx, dy: (x + dx, y + dy) in road and (x + dx, y + dy) not in kind or not (0 <= y + dy < H)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')
for (x, y) in [(x, y) for y in range(2) for x in range(12, 20)]:
    if (x, y) not in kind: put(x, y, GRASS, 'open')      # Rustline's south road arrives on open ground
forest(0, 0, 11, 13, keep={(x, y) for x in range(2, 12) for y in range(8, 13)})
forest(26, 0, W - 1, 13, keep={(x, y) for x in range(26, 32) for y in range(3, 13)})
forest(0, 86, 8, H - 1); forest(26, 93, W - 1, H - 1); forest(20, 96, 25, H - 1)
for x0, y0, x1, y1 in ((3, 16, 6, 30), (10, 24, 12, 36), (32, 32, 36, 46), (27, 48, 28, 53), (4, 60, 8, 70),
                       (12, 74, 15, 84), (27, 88, 35, 92), (3, 9, 10, 12), (12, 87, 17, 91)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if land[y][x] and (x, y) not in kind: put(x, y, TALL, 'tall')
# a few dead trees on the islands
for (x, y) in ((11, 16), (3, 33), (35, 54), (13, 64)):
    for (dx, dy, m) in ((0, 0, 0x1D6), (1, 0, 0x1D7), (0, 1, 0x1E6), (1, 1, 0x1E7)):
        put(x + dx, y + dy, cell(m, 1), 'tree')

SIGNS = {'OldRailBridge_EventScript_NorthSign': (13, 4), 'OldRailBridge_EventScript_SouthSign': (15, 96),
         'OldRailBridge_EventScript_GateClosedN': (17, 10), 'OldRailBridge_EventScript_GateClosedS': (17, 92),
         'OldRailBridge_EventScript_SignalBox': (3, 79), 'OldRailBridge_EventScript_CanalSign': (6, 58),
         'OldRailBridge_EventScript_HalcyonNotice': (13, 9), 'OldRailBridge_EventScript_HalcyonNotice2': (24, 94),
         'OldRailBridge_EventScript_TrainerTip': (28, 44), 'OldRailBridge_EventScript_VandalizedSign': (32, 44),
         'OldRailBridge_EventScript_FadedSign': (12, 38), 'OldRailBridge_EventScript_FadedSign2': (36, 50)}
for (x, y) in SIGNS.values():
    put(x, y, cell(0x003, 1), 'sign')
open(LAYOUT, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/OldRailBridge/map.json'; d = json.load(open(p))
POS = {'LOCALID_RAILBRIDGE_DALE': (10, 22, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_RAILBRIDGE_EDWARD': (4, 31, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_RAILBRIDGE_JOSEPH': (17, 40, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_RAILBRIDGE_TIMMY': (33, 48, 'MOVEMENT_TYPE_FACE_LEFT_AND_RIGHT'),
       'LOCALID_RAILBRIDGE_KALEB': (6, 66, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_RAILBRIDGE_HIKER': (15, 67, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN'),
       'LOCALID_RAILBRIDGE_OLD_WORKER': (21, 94, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_RAILBRIDGE_ITEM_1': (4, 37, None), 'LOCALID_RAILBRIDGE_ITEM_2': (36, 35, None),
       'LOCALID_RAILBRIDGE_ITEM_3': (33, 72, None)}
for o in d['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
    if o['local_id'] == 'LOCALID_RAILBRIDGE_JOSEPH':
        o['trainer_sight_or_berry_tree_id'] = '2'       # the band's curb is 3 below him
bg = []
def sign(x, y, s, face='BG_EVENT_PLAYER_FACING_ANY'):
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': face, 'script': s})
FIX = {'OldRailBridge_EventScript_GateClosedN': 'OldRailBridge_EventScript_GateClosed',
       'OldRailBridge_EventScript_GateClosedS': 'OldRailBridge_EventScript_GateClosed',
       'OldRailBridge_EventScript_HalcyonNotice2': 'OldRailBridge_EventScript_HalcyonNotice',
       'OldRailBridge_EventScript_FadedSign2': 'OldRailBridge_EventScript_FadedSign'}
for s, (x, y) in SIGNS.items(): sign(x, y, FIX.get(s, s))
for (x, y, s) in ((19, 10, 'OldRailBridge_EventScript_GateClosed'), (19, 92, 'OldRailBridge_EventScript_GateClosed'),
                  (6, 78, 'OldRailBridge_EventScript_SignalBox')):
    sign(x, y, s, 'BG_EVENT_PLAYER_FACING_NORTH')
hid = [b for b in d['bg_events'] if b['type'] == 'hidden_item']
for b, (x, y) in zip(hid, [(12, 97)]):
    b['x'], b['y'] = x, y; bg.append(b)
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print('ok')
