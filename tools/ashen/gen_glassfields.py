"""Glassfields, redrawn (route redesign, tier 2). Run from repo root. Re-runnable: drawn from scratch; the rest stop, the
cooling stack, the sealed ruins, the oasis house, the survey station and the berry soil are stamped from the old layout at
REV. Mountain edges come from an autotiler whose rules are read from vanilla mountain routes (Route 111/112/114/115/113:
8 neighbours plus two above and below, which decide cliff faces); every mountain cell is solid scenery.

Old: Route 111 (cliff maze, plateaus, the desert box). New (40x140, LAYOUT_GLASSFIELDS, its Mauville copy): one long
desert valley of sand the blast fused to glass, walled by rock. The road comes up from Rustline (x 13-19), runs north the
whole length and turns west to the Old Highway (rows 8-11, the slag roadblock at x 2-4); a branch west on rows 66-67 goes to
the Kiln. Off the road: the rest stop and berry trees (north-east), rock outcrops, the cooling stack (west), the sealed ruins
nook (east), and the oasis basin with the boarded house and the Halcyon survey station (south-east).
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static, gen_door_lines; check_maps, check_reach,
check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

REV = 'b0ff51c6'
W, H = 40, 140
LAYOUT = 'data/layouts/Glassfields/map.bin'
old = subprocess.run(['git', 'show', '%s:%s' % (REV, LAYOUT)], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(111)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
SAND, GRASS = cell(0x251), cell(0x001)

# ---------------- rules from vanilla mountains ----------------
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
WATERY = {0x0A0, 0x0A1, 0x0A2, 0x0A3, 0x0A8, 0x0A9, 0x0AA, 0x0AB, 0x0B0, 0x0B1, 0x0B2, 0x0B8, 0x0B9, 0x0BA}
def is_mtn(m): return 0x060 <= m <= 0x0BF and m not in WATERY
def key(M, x, y):
    Hh, Ww = len(M), len(M[0]); k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < Ww and 0 <= yy < Hh) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
for name, w, h in (('Route111', 40, 140), ('Route112', 40, 60), ('Route114', 40, 80), ('Route115', 40, 80),
                   ('Route113', 100, 20)):
    V = grid(git_blob('data/layouts/%s/map.bin' % name), w, h)
    M = [[is_mtn(c[0]) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x]:
                RULES[key(M, x, y)][V[y][x][0]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

# ---------------- the valley ----------------
mtn = [[True] * W for _ in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)): mtn[y][x] = False
def rock(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): mtn[y][x] = True
carve(0, 6, 27, 13)            # the junction: in from the Old Highway
carve(8, 4, 27, 139)           # the valley
carve(13, 132, 19, 139)        # down to Rustline
carve(22, 14, 35, 24)          # rest stop
carve(0, 63, 8, 69)            # the branch to the Kiln
carve(2, 46, 8, 60)            # the cooling stack's bay
carve(27, 80, 36, 92)          # the ruins nook
carve(26, 100, 37, 124)        # the oasis basin
rock(10, 28, 13, 31); rock(21, 40, 25, 43); rock(10, 76, 13, 79); rock(23, 94, 26, 97); rock(18, 116, 21, 119)
rock(24, 56, 26, 59); rock(19, 104, 21, 106)
for y in range(46, 61):          # the bay's mouth: rock, but for a gap at rows 52-53 (cut tree at 8,52)
    if y not in (52, 53): rock(8, y, 8, y)
rock(8, 53, 8, 53)
for x in range(W):             # the map's own edges stay rock (except the openings)
    for y in (0, 1, 2, 3):
        mtn[y][x] = True

out = [[SAND] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if mtn[y][x]:
            k = key(mtn, x, y)
            put(x, y, cell(pick(k), 1, 0), 'rock')

# ---------------- ground ----------------
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(15, 9, 16, 139); R(0, 9, 16, 10); R(0, 66, 16, 67)
for (x, y) in road:
    if kind.get((x, y)) == 'rock': continue
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W and 0 <= y + dy < H)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')
# glass: the fused sand (scattered slag and glass pieces, walkable)
for y in range(H):
    for x in range(W):
        if (x, y) not in kind and rnd.random() < 0.10:
            put(x, y, cell(rnd.choice((0x295, 0x28B, 0x250, 0x252))), 'glass')

def stamp(ox, oy, w, h, nx, ny, k='stamp'):
    for j in range(h):
        for i in range(w):
            put(nx + i, ny + j, ov(ox + i, oy + j), k)
from autotile import Autotiler, vanilla_cells
# the oasis pool in the basin
pool = [(x, y) for y in range(113, 122) for x in range(27, 31)]
at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
for name, w, h in (('Route104', 40, 80), ('Route120', 40, 100), ('Route102', 50, 20)):
    V, VW, VH = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
    at.learn(V, VW, VH, only=lambda x, y, V=V, VW=VW, VH=VH: all(
        (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))
wm = [['W' if (x, y) in pool else 'L' for x in range(W)] for y in range(H)]
for y in range(110, 125):
    for x in range(25, 33):
        if kind.get((x, y)) == 'rock': continue
        v = at.pick(wm, x, y)
        if (x, y) in pool: put(x, y, v if v is not None else cell(0x170, 0, 1), 'pool')
        elif v is not None: put(x, y, v, 'shore')

stamp(25, 15, 4, 5, 28, 15)          # rest stop: door (29,18), sign (28,19)
stamp(17, 5, 8, 1, 24, 22)           # berry soil
stamp(18, 53, 3, 6, 4, 49)           # the cooling stack: door (5,54)
stamp(26, 83, 7, 5, 28, 84)          # sealed ruins: door (31,88)
stamp(10, 108, 8, 7, 27, 101)        # boarded house: door (30,106), sign (33,107)
stamp(29, 106, 5, 8, 32, 112)        # survey station: door (34,119)
SIGNS = {'Glassfields_EventScript_NorthSign': (12, 7), 'Glassfields_EventScript_KilnSign': (5, 64),
         'Glassfields_EventScript_SouthSign': (12, 130), 'Glassfields_EventScript_GlassTip': (9, 84),
         'Glassfields_EventScript_SurveyStationSign': (31, 121)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')
open(LAYOUT, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

p = 'data/maps/Glassfields/map.json'; dj = json.load(open(p))
POS = {'LOCALID_GLASS_GIRL': (23, 8, None), 'LOCALID_GLASS_BEAU': (21, 47, None),
       'LOCALID_GLASS_HEIDI': (24, 51, None), 'LOCALID_GLASS_BECKY': (22, 70, None),
       'LOCALID_GLASS_BRYAN': (22, 82, None), 'LOCALID_GLASS_BRANDEN': (35, 90, None),
       'LOCALID_GLASS_CELINA': (12, 128, None), 'LOCALID_GLASS_SCAVENGER': (10, 90, None),
       'LOCALID_GLASS_TRUCKER': (22, 110, None), 'LOCALID_GLASS_HIKER': (12, 56, None),
       'LOCALID_GLASS_BERRY_TREE_5': (25, 22, None), 'LOCALID_GLASS_BERRY_TREE_6': (26, 22, None),
       'LOCALID_GLASS_BERRY_TREE_18': (29, 22, None), 'LOCALID_GLASS_BERRY_TREE_19': (30, 22, None),
       'LOCALID_GLASS_ITEM_BALL_17': (36, 102, None), 'LOCALID_GLASS_ITEM_BALL_24': (3, 48, None),
       'LOCALID_GLASS_ITEM_BALL_25': (36, 123, None), 'LOCALID_GLASS_ITEM_BALL_41': (23, 121, None),
       'LOCALID_GLASS_CUTTABLE_TREE_26': (8, 52, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
bg = []
def sign(x, y, sc, face='BG_EVENT_PLAYER_FACING_ANY'):
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': face, 'script': sc})
for sc, (x, y) in SIGNS.items(): sign(x, y, sc)
N = 'BG_EVENT_PLAYER_FACING_NORTH'
sign(29, 18, 'Glassfields_EventScript_DoorLine1', N); sign(28, 19, 'Glassfields_EventScript_RestStopSign')
sign(5, 54, 'Glassfields_EventScript_CoolingStack', N); sign(31, 88, 'Glassfields_EventScript_SealedRuins', N)
sign(30, 106, 'Glassfields_EventScript_DoorLine2', N); sign(33, 107, 'Glassfields_EventScript_BoardedHouseSign')
sign(34, 119, 'Glassfields_EventScript_SurveyStation', N)
HID = {'FLAG_HIDDEN_ITEM_ROUTE_111_STARDUST': (24, 70), 'FLAG_HIDDEN_ITEM_ROUTE_111_PROTEIN': (20, 55),
       'FLAG_HIDDEN_ITEM_ROUTE_111_RARE_CANDY': (33, 90), 'FLAG_HIDDEN_ITEM_ASHEN_RAD_07': (11, 26),
       'FLAG_HIDDEN_ITEM_ASHEN_RAD_08': (24, 108)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID[b['flag']]; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
