"""Brineworks, redrawn (city redesign tier 1). Run from repo root. Re-runnable: stamps come from the pre-redesign layout
(git REV); the layout is rewritten whole (same 40x50 frame minus 10 rows, so the three connections keep offset 0).

Old: Rustboro's plan. New (40x50): a waterworks district on a straight sea wall (west), the Purification Tower at the
top of the sea wall, a grid of 2-wide roads (N-S avenue x 20-21 from North Reach to Hollow Road; second avenue x 30-31;
cross roads rows 12-13 to Floodgate Road and rows 30-31), lamp posts, iron fences, tree blocks, and the old buildings
re-placed: gym 26,10, clinic 24,18, mart 27,18, plus the locked houses. The twins break up the gang fight on the east
road (center 33,12). Road pieces: horizontal 2f8-2fa / 308-30a, vertical 300 / 302, crossings 05e.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach.
"""
import json, os, struct, subprocess, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REV = 'f041b18a'
OW, OH = 40, 60
old = subprocess.run(['git', 'show', '%s:data/layouts/Brineworks/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * OW + x) * 2)[0]
CE = defaultdict(Counter)                     # usual collision/elevation of each metatile in the old layout
for y in range(OH):
    for x in range(OW):
        v = ov(x, y); CE[v & 0x3FF][v >> 10] += 1
def mt(m): return m | (CE[m].most_common(1)[0][0] << 10 if CE[m] else 3 << 12)
W, H = 40, 50
out = [[mt(0x2BB)] * W for _ in range(H)]
def put(x, y, m): out[y][x] = mt(m)

# ---------------- sea wall (west) ----------------
for y in range(H):
    for x in range(5): out[y][x] = 0x170 | (1 << 12)      # sea: elevation 1 (surf only)
    put(5, y, 0x17A); put(6, y, 0x001); put(7, y, 0x318)
for x0, y0 in [(1, 3), (0, 14), (2, 24), (1, 37), (3, 45)]:
    put(x0, y0, 0x150); put(x0 + 1, y0, 0x151); put(x0, y0 + 1, 0x158); put(x0 + 1, y0 + 1, 0x159)

# ---------------- trees ----------------
TREES = set()
def grove(x0, y0, x1, y1):                 # even heights: every tree gets its top and its trunk
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): TREES.add((x, y))
grove(8, 46, 17, 49); grove(24, 46, 39, 49); grove(38, 14, 39, 45)
grove(24, 0, 39, 3); grove(8, 0, 17, 1)
TOPS = {}
for (x, y) in TREES:                      # rows pair up from the top of each grove
    y0 = y
    while (x, y0 - 1) in TREES: y0 -= 1
    TOPS[(x, y)] = (y - y0) % 2 == 0
for (x, y) in sorted(TREES):
    left = (x % 2 == 0)
    if TOPS[(x, y)]:
        a, b = (0x1D4, 0x1D5) if (y == 0 or (x, y - 1) in TREES) else (0x1D6, 0x1D7)
    else:
        a, b = (0x1DC, 0x1DD) if (y == H - 1 or (x, y + 1) in TREES) else (0x1E6, 0x1E7)
    put(x, y, a if left else b)

# ---------------- roads ----------------
road = set()
def rect(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
rect(20, 0, 21, 49); rect(30, 12, 31, 44); rect(8, 12, 39, 13); rect(8, 30, 37, 31)
VERT = {(x, y) for (x, y) in road if ((x - 20) in (0, 1) or (x - 30) in (0, 1))}
for (x, y) in road:
    vert = x in (20, 21) or (x in (30, 31) and 12 <= y <= 44)
    horiz = (12 <= y <= 13) or (30 <= y <= 31 and x <= 37)
    if vert and horiz: put(x, y, 0x05E)
    elif horiz:
        top = y in (12, 30)
        left_end = (x, y) == (8, y) or (x - 1, y) not in road
        right_end = (x + 1, y) not in road
        put(x, y, (0x2F8 if left_end else 0x2FA if right_end else 0x2F9) if top else (0x308 if left_end else 0x30A if right_end else 0x309))
    else:
        put(x, y, 0x300 if x in (20, 30) else 0x302)
for x, y in [(19, 4), (22, 4), (19, 20), (22, 20), (19, 38), (22, 38), (29, 22), (32, 22), (29, 38), (32, 38), (11, 28), (16, 28)]:
    if (x, y) not in road and (x, y + 1) not in road:
        put(x, y, 0x212); put(x, y + 1, 0x21A)

# ---------------- buildings from the old layout ----------------
STAMPS = [
    ((7, 7, 10, 9), (8, 2)),       # the Purification Tower (doors old 11,15 / 12,15)
    ((24, 15, 6, 5), (23, 6)),     # gym (door old 27,19)
    ((31, 15, 5, 5), (32, 6)),     # locked house (old 33,19)
    ((15, 35, 4, 4), (22, 15)),    # clinic (door old 16,38)
    ((15, 42, 4, 4), (26, 15)),    # mart (door old 16,45)
    ((9, 25, 9, 6), (9, 15)),      # long locked building (old 13,30)
    ((28, 24, 5, 5), (33, 15)),    # locked house with beds (old 30,28)
    ((24, 30, 7, 5), (22, 23)),    # school (old 27,34)
    ((7, 34, 6, 5), (9, 23)),      # gang house (old 9,38)
    ((27, 38, 3, 3), (33, 24)),    # fountain
    ((24, 42, 6, 5), (22, 34)),    # locked building (old 26,46)
    ((3, 43, 7, 9), (9, 34)),      # the big tenement (old 5,51)
    ((31, 39, 4, 8), (33, 33)),    # tall block
]
for (ox, oy, w, h), (nx, ny) in STAMPS:
    for j in range(h):
        for i in range(w): out[ny + j][nx + i] = ov(ox + i, oy + j)

open('data/layouts/Brineworks/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
LJ = json.load(open('data/layouts/layouts.json'))
for l in LJ['layouts']:
    if l.get('id') == 'LAYOUT_BRINEWORKS': l['width'], l['height'] = W, H
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
def shift(ox, oy, stamp_old, stamp_new): return (ox - stamp_old[0] + stamp_new[0], oy - stamp_old[1] + stamp_new[1])
p = 'data/maps/Brineworks/map.json'; d = json.load(open(p))
POS = {'LOCALID_BRINE_TOUGH_RAT': (32, 12), 'LOCALID_BRINE_TOUGH_KING': (34, 12), 'LOCALID_BRINE_JUNO': (33, 11),
       'LOCALID_BRINE_TAL': (33, 13), 'LOCALID_BRINE_WREN': (35, 11), 'LOCALID_BRINE_RAT': (21, 27),
       'LOCALID_BRINE_KING': (32, 41), 'LOCALID_BRINE_WOMAN': (18, 32), 'LOCALID_BRINE_FAT_MAN': (18, 22),
       'LOCALID_BRINE_KID': (24, 44), 'LOCALID_BRINE_OLD_HAND': (28, 21), 'LOCALID_BRINE_PLANT_WORKER': (14, 14),
       'LOCALID_BRINE_BOY': (36, 28), 'LOCALID_BRINE_ITEM_X_DEFEND': (37, 44), 'LOCALID_BRINE_POST_JUNO': (11, 12),
       'LOCALID_BRINE_POST_TAL': (14, 12), 'LOCALID_BRINE_POST_CORIN': (9, 11)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] == 'LOCALID_BRINE_KING': o['movement_type'] = 'MOVEMENT_TYPE_FACE_LEFT'
    if o['local_id'] == 'LOCALID_BRINE_POST_CORIN': o['movement_type'] = 'MOVEMENT_TYPE_FACE_LEFT'
WARPS = [(26, 10), (12, 10), (13, 10), (23, 18), (27, 18)]   # gym, tower x2, clinic, mart (same order as before)
for w, (x, y) in zip(d['warp_events'], WARPS): w['x'], w['y'] = x, y
def trig(x, y, var, val, s): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': val, 'script': s}
d['coord_events'] = [trig(37, y, 'VAR_ASHEN_STORY', '20', 'Brineworks_EventScript_ArrivalScene') for y in range(8, 14)]
bg = []
def sign(x, y, s): bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
SIGNS = {'Brineworks_EventScript_GymSign': (22, 10), 'Brineworks_EventScript_TowerSign': (16, 11),
         'Brineworks_EventScript_CitySign': (19, 45), 'Brineworks_EventScript_RoadSign': (36, 14),
         'Brineworks_EventScript_SchoolSign': (29, 27), 'Brineworks_EventScript_GangSign': (15, 27)}
for s, (x, y) in SIGNS.items(): put(x, y, 0x003); sign(x, y, s)
for x in range(18, 24): sign(x, 2, 'Brineworks_EventScript_NorthFence')
for x in (24, 25): sign(x, 18, 'Common_EventScript_ShowPokemonCenterSign')
for x in (28, 29): sign(x, 18, 'Common_EventScript_ShowPokemartSign')
for old_door, (so, sn) in [((13, 30), ((9, 25), (9, 15))), ((27, 34), ((24, 30), (22, 23))), ((33, 19), ((31, 15), (32, 6))),
                           ((9, 38), ((7, 34), (9, 23))), ((30, 28), ((28, 24), (33, 15))), ((5, 51), ((3, 43), (9, 34))),
                           ((26, 46), ((24, 42), (22, 34)))]:
    x, y = shift(old_door[0], old_door[1], so, sn); sign(x, y, 'Brineworks_EventScript_LockedDoor')
for b in d['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 21, 17; bg.append(b)
d['bg_events'] = bg
signed = {(b['x'], b['y']) for b in bg if b['type'] == 'sign'}
# the chain-link fence across the north road (Rustboro's iron fence pieces); Brineworks_OnLoad takes it down at story 39
for x in range(18, 24):
    out[2][x] = (0x2BE if x == 18 else 0x352 if x == 23 else 0x2A7) | (1 << 10) | (3 << 12)
for y in range(H):                 # sign posts a stamp brought along without a sign event: plain ground
    for x in range(W):
        if (out[y][x] & 0x3FF) == 0x003 and (x, y) not in signed: put(x, y, 0x2BB)
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
open('data/layouts/Brineworks/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_BRINEWORKS_CLINIC': h['x'], h['y'] = 23, 19
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok')
