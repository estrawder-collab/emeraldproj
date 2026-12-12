"""The Furnace Tunnels, redrawn (interior redesign). Run from repo root. Re-runnable.

Old: Fiery Path as-is. New (36x38, own LAYOUT_FURNACE_TUNNELS, General + Lavaridge): the burn crew's workings under the
Kiln. Rock walls come from an autotiler whose rules are read from vanilla Fiery Path and Magma Hideout 1F (8 neighbours
plus two above and below); the floor is Fiery Path's. Machines (tanks, generators, drills) are stamped from Magma
Hideout 4F; the furnace channel is a lava trench drawn from Magma Hideout's lava pieces.

  Entrance (warp 18,36, from the Kiln) -> entry gallery (warning sign) -> a short shaft north -> the INCINERATOR HALL:
  the lava channel along its north wall, machines at both ends, the two crew trainers -> a passage up the east side
  (the guard) -> the BURN CHAMBER, where VOSS keeps the manifest beside the collapsed shaft.
  West of the gallery, a tunnel blocked by two Strength boulders leads to the old spoil pocket (Fire Stone).
After it: check_maps, check_reach (no connections).
"""
import json, os, random, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

W, H = 36, 38
LID = 'LAYOUT_FURNACE_TUNNELS'
rnd = random.Random(1313)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
FLOOR = 0x308

# ---------------- rock rules ----------------
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
def is_rock(c): return c[1] != 0 and (0x268 <= c[0] <= 0x27F or 0x306 <= c[0] <= 0x313)
def key(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < len(M[0]) and 0 <= yy < len(M)) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
for name, w, h in (('FieryPath', 35, 38), ('MagmaHideout_1F', 37, 38)):
    V = grid(git_blob('data/layouts/%s/map.bin' % name), w, h)
    # learn only where the neighbourhood is plain rock or plain floor (no machines, lava, ladders)
    plain = lambda c: is_rock(c) or c[0] in (0x308, 0x310, 0x311, 0x309)
    M = [[is_rock(c) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x] and all(plain(V[y + dy][x + dx]) for dx, dy in NB if 0 <= x + dx < w and 0 <= y + dy < h):
                RULES[key(M, x, y)][V[y][x][0]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

# ---------------- floor plan ----------------
rock = [[True] * W for _ in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): rock[y][x] = False
carve(17, 30, 19, 36)          # entrance shaft
carve(10, 25, 27, 30)          # entry gallery
carve(4, 28, 9, 29)            # west tunnel (boulders at 8,28 / 8,29)
carve(2, 21, 7, 34)            # the old spoil pocket
carve(16, 19, 19, 24)          # shaft north
carve(4, 10, 31, 18)           # INCINERATOR HALL
carve(32, 5, 33, 14)           # east passage
carve(16, 2, 33, 6)            # BURN CHAMBER

out = [[cell(FLOOR)] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if rock[y][x]:
            put(x, y, cell(pick(key(rock, x, y)), 1, 0), 'rock')
        elif rnd.random() < 0.06:
            put(x, y, cell(rnd.choice((0x310, 0x311))), 'pebbles')

# entrance mouth (vanilla Fiery Path 25-27,37) and its warp tile
FP = grid(git_blob('data/layouts/FieryPath/map.bin'), 35, 38)
for i in range(3):
    c = FP[37][25 + i]; put(17 + i, 37, cell(c[0], c[1], c[2]), 'mouth')
put(18, 36, cell(0x309), 'warp')

# machines (Magma Hideout 4F)
MH = grid(git_blob('data/layouts/MagmaHideout_4F/map.bin'), 59, 28)
def stamp(sx, sy, w, h, dx, dy, k='machine'):
    for j in range(h):
        for i in range(w):
            c = MH[sy + j][sx + i]; put(dx + i, dy + j, cell(c[0], c[1], c[2]), k)
TANK = (3, 20, 2, 3); GEN = (5, 21, 2, 3); DRILL = (12, 2, 2, 2); DRILL_DOWN = (5, 7, 2, 2)
def place(piece, x, y): stamp(piece[0], piece[1], piece[2], piece[3], x, y)
place(TANK, 4, 10); place(GEN, 6, 10)                    # west end of the hall
place(GEN, 28, 10); place(TANK, 30, 10)                  # east end
place(DRILL_DOWN, 12, 16); place(DRILL, 22, 16)          # idle drills on the hall floor
place(TANK, 30, 2)                                       # burn chamber: fuel tanks
place(TANK, 28, 2)
place(GEN, 12, 26)                                       # entry gallery: the crew's generator

# the furnace channel: lava along the hall's north wall
x0, x1, y0, y1 = 10, 25, 10, 12
for y in range(y0, y1 + 1):
    for x in range(x0, x1 + 1):
        if x == x0: m = 0x215 if y == y1 else 0x346
        elif x == x1: m = 0x213 if y == y1 else 0x289
        elif y == y0: m = 0x347
        else: m = rnd.choice((0x2BD, 0x2BD, 0x2BD, 0x333))
        put(x, y, cell(m, 1, 0), 'lava')
for x in range(x0, x1 + 1):
    put(x, y1 + 1, cell(0x3A3, 0, 3), 'rim')

SIGNS = {'FurnaceTunnels_EventScript_CollapsedShaft': (15, 4), 'FurnaceTunnels_EventScript_WarningSign': (21, 24)}

d = 'data/layouts/FurnaceTunnels'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/FieryPath/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'FurnaceTunnels_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Lavaridge', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/FurnaceTunnels/map.json'; dj = json.load(open(p)); dj['layout'] = LID
POS = {'LOCALID_FURNACE_CREW_1': (27, 17, 'MOVEMENT_TYPE_FACE_LEFT', '1'),
       'LOCALID_FURNACE_CREW_2': (8, 15, 'MOVEMENT_TYPE_FACE_RIGHT', '3'),
       'LOCALID_FURNACE_GUARD': (33, 8, 'MOVEMENT_TYPE_FACE_LEFT', '1'),
       'LOCALID_FURNACE_VOSS': (19, 4, 'MOVEMENT_TYPE_FACE_RIGHT', '4'),
       'LOCALID_FURNACE_ITEM_FIRE_STONE': (3, 22, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_1': (8, 28, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_2': (8, 29, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_3': (5, 24, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_4': (4, 31, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_5': (2, 27, None, None),
       'LOCALID_FURNACE_PUSHABLE_BOULDER_6': (6, 33, None, None)}
for o in dj['object_events']:
    x, y, mv, sight = POS[o['local_id']]
    o['x'], o['y'] = x, y
    if mv: o['movement_type'] = mv
    if sight: o['trainer_sight_or_berry_tree_id'] = sight
dj['warp_events'][0]['x'], dj['warp_events'][0]['y'] = 18, 36
bg = []
for b in dj['bg_events']:
    if b['type'] == 'sign':
        b['x'], b['y'] = SIGNS[b['script']]; b['player_facing_dir'] = 'BG_EVENT_PLAYER_FACING_ANY'
    elif b['type'] == 'hidden_item':
        b['x'], b['y'] = 5, 17
    bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
