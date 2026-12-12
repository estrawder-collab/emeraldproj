"""The Kiln, redrawn (city redesign). Run from repo root. Re-runnable: drawn from scratch; the buildings, the hot spring
and the big tree are stamped from the LavaridgeTown layout (which the Kiln used to share; nothing else edits it now).

Old: Lavaridge as-is. New (30x24, own LAYOUT_THE_KILN, General + Lavaridge): a foundry town in a crater bowl, walled by
rock (an autotiler whose rules are read from vanilla Lavaridge, Jagged Pass and Mt Chimney: 8 neighbours plus two above
and below) and open only to the east, where the road comes in from the Glassfields (rows 12-13; the edge is open on rows
9-15, which face the Glassfields' Kiln branch: connection offset 54).
  North row, doors facing the road: Bram's foundry (the gym, door 6,11), the clinic (door 13,11), the mart (door 19,11).
  The hot spring sits on the north-east terrace (soakers 24,5 / 25,5).
  South row, on a lane below the road: the Halcyon Wellness Office (door 13,19) and the furnace house (door 19,19; the
  crew-only trigger at 19,20 pushes you back down to 19,21). The slag yard (rubble, scorch) fills the south-west.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges.
"""
import json, os, random, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

W, H = 30, 24
LID = 'LAYOUT_THE_KILN'
rnd = random.Random(404)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
SRC = open('data/layouts/LavaridgeTown/map.bin', 'rb').read()
sv = lambda x, y: struct.unpack_from('<H', SRC, (y * 20 + x) * 2)[0]
GRASS, SAND = cell(0x001), cell(0x2A8)

# ---------------- rock rules ----------------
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
for name, w, h in (('LavaridgeTown', 20, 20), ('JaggedPass', 30, 46), ('MtChimney', 40, 47)):
    V = grid(open('data/layouts/%s/map.bin' % name, 'rb').read(), w, h)
    M = [[is_rock(c) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x]:
                RULES[key(M, x, y)][V[y][x][0]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

# ---------------- the bowl ----------------
rock = [[True] * W for _ in range(H)]
def carve(x0, y0, x1, y1, v=False):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): rock[y][x] = v
carve(2, 3, 28, 21)
carve(29, 9, 29, 15)                      # the way out east
carve(2, 3, 3, 6, True); carve(27, 17, 28, 21, True); carve(2, 20, 3, 21, True)   # rounder corners
out = [[GRASS] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if rock[y][x]: put(x, y, cell(pick(key(rock, x, y)), 1, 0), 'rock')

# ---------------- roads ----------------
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(5, 12, 29, 13)                           # main road
R(16, 14, 17, 19)                          # down to the south lane
R(12, 20, 21, 21)                          # south lane
for (x, y) in road:
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# ---------------- buildings (stamped) ----------------
def stamp(sx, sy, w, h, dx, dy, k):
    for j in range(h):
        for i in range(w):
            put(dx + i, dy + j, sv(sx + i, sy + j), k)
stamp(2, 11, 6, 5, 3, 7, 'gym')            # Bram's foundry: door (6,11), its sign post (8,10)-(8,11)
stamp(8, 3, 4, 4, 12, 8, 'clinic')         # door (13,11), signs (14,11) / (15,11)
stamp(14, 2, 4, 4, 18, 8, 'mart')          # door (19,11), signs (20,11) / (21,11)
stamp(11, 12, 4, 4, 12, 16, 'office')      # Wellness Office: door (13,19)
stamp(15, 12, 4, 4, 18, 16, 'furnace')     # furnace house: door (19,19)
stamp(2, 2, 6, 6, 22, 3, 'spring')         # the hot spring on the north-east terrace
stamp(12, 5, 2, 2, 15, 4, 'tree')          # the old tree behind the clinic
for (x, y) in ((14, 4), (17, 5), (16, 6)):
    put(x, y, cell(0x004), 'flower')
# door aprons: the road pieces under each north door
for x in (6, 13, 19):
    put(x, 12, cell(0x121), 'road')

# ---------------- ground ----------------
# sand around the spring and the foundry yard, scorch and rubble in the slag yard (south-west)
for y in range(3, 12):
    for x in range(21, 29):
        if (x, y) not in kind and not rock[y][x]: put(x, y, SAND, 'sand')
for y in range(14, 22):
    for x in range(2, 12):
        if (x, y) in kind or rock[y][x] or (x, y) in ((6, 17), (4, 19)): continue
        r = rnd.random()
        if r < 0.10 and y < 20: put(x, y, cell(rnd.choice((0x200, 0x201)), 1, 3), 'rubble')
        elif r < 0.55: put(x, y, cell(rnd.choice((0x202, 0x203, 0x204, 0x205, 0x206, 0x207, 0x208))), 'scorch')
for (x, y) in ((22, 16), (23, 16), (24, 16), (25, 17), (22, 18), (24, 19)):
    if (x, y) not in kind: put(x, y, cell(0x004), 'flower')

SIGNS = {'TheKiln_EventScript_TownSign': (27, 11), 'TheKiln_EventScript_GymSign': (8, 11),
         'TheKiln_EventScript_OfficeSign': (15, 20), 'TheKiln_EventScript_FurnaceSign': (21, 20)}
for s, (x, y) in SIGNS.items():
    if s != 'TheKiln_EventScript_GymSign': put(x, y, cell(0x003, 1), 'sign')

d = 'data/layouts/TheKiln'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(open('data/layouts/LavaridgeTown/border.bin', 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'TheKiln_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Lavaridge', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/TheKiln/map.json'; dj = json.load(open(p)); dj['layout'] = LID
for c in dj['connections']:
    if c['map'] == 'MAP_GLASSFIELDS': c['offset'] = -54
POS = {'LOCALID_KILN_SOAKER_1': (24, 5, None), 'LOCALID_KILN_SOAKER_2': (25, 5, None),
       'LOCALID_KILN_WORKER': (9, 13, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_KILN_OLD_MAN': (24, 10, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_KILN_KID': (23, 18, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN'),
       'LOCALID_KILN_OFFICER': (14, 20, 'MOVEMENT_TYPE_FACE_LEFT'),
       'LOCALID_KILN_WREN': (16, 12, 'MOVEMENT_TYPE_FACE_LEFT'),
       'LOCALID_STATIC_THE_KILN': (6, 17, 'MOVEMENT_TYPE_LOOK_AROUND')}
for o in dj['object_events']:
    x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
    if mv: o['movement_type'] = mv
WARPS = {'MAP_THE_KILN_GYM_1F': (6, 11), 'MAP_THE_KILN_WELLNESS_OFFICE': (13, 19), 'MAP_THE_KILN_MART': (19, 11),
         'MAP_THE_KILN_CLINIC': (13, 11), 'MAP_FURNACE_TUNNELS': (19, 19)}
for w in dj['warp_events']:
    w['x'], w['y'] = WARPS[w['dest_map']]
for c in dj['coord_events']:
    c['x'], c['y'] = 19, 20
bgpos = dict(SIGNS)
mart_signs = [(20, 11), (21, 11)]; clinic_signs = [(14, 11), (15, 11)]
for b in dj['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 4, 19
    elif b['script'] in bgpos: b['x'], b['y'] = bgpos[b['script']]
    elif b['script'] == 'Common_EventScript_ShowPokemartSign': b['x'], b['y'] = mart_signs.pop(0)
    elif b['script'] == 'Common_EventScript_ShowPokemonCenterSign': b['x'], b['y'] = clinic_signs.pop(0)
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/Glassfields/map.json'; gj = json.load(open(p))
for c in gj['connections']:
    if c['map'] == 'MAP_THE_KILN': c['offset'] = 54
open(p, 'w').write(json.dumps(gj, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/TheKiln/scripts.inc'; s = open(p).read()
open(p, 'w').write(s.replace('@ Ashen Requiem: The Kiln (Lavaridge layout).', '@ Ashen Requiem: The Kiln (own layout, gen_kiln.py).'))
print('ok')
