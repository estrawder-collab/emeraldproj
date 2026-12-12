"""Gardenshade, redrawn (city redesign tier 1). Run from repo root. Re-runnable: stamps come from the pre-redesign layout
(git REV); the layout is rewritten whole.

The old town was Verdanturf's plan (20x20). Now 32x24: a wooded hollow under the NW cliff (the tunnel stays at 8,1, the
spot gen_postgame_mire.py and the OnLoad script expect), Fern's wrecked dome gym at the head of the main avenue, the avenue
(rows 9-12) running east to Withered Walk (right edge, rows 8-12 open, offset 0), clinic and mart by the east gate, the
lab and the burnt garden beds to the south, two boarded cottages. The arrival scene (Wren runs in from the west along
row 10 or 12) uses the avenue. After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REV = '4eb72a94'
OW = 20
old = subprocess.run(['git', 'show', '%s:data/layouts/Gardenshade/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * OW + x) * 2)[0]
W, H = 32, 24
rnd = random.Random(3)

GROUND, GROUND2, GRASS, FOREST, TRUNK, POST = 0x204, 0x205, 0x001, 0x0C6, 0x016, 0x003
out = [[0] * W for _ in range(H)]
def put(x, y, mt, col=0, el=3): out[y][x] = mt | (col << 10) | (el << 12)
for y in range(H):
    for x in range(W):
        put(x, y, GROUND2 if rnd.random() < 0.18 else GROUND)
STALKS, FENCE, HEDGE, SCORCH = (0x211, 0x212, 0x213, 0x214, 0x215, 0x216), 0x34D, (0x254, 0x255), (0x25C, 0x25F, 0x261, 0x262)
def plot(x0, y0, x1, y1, gap=None):
    """A dead garden bed: a log fence along the top, withered stalks inside."""
    for x in range(x0, x1 + 1):
        if x != gap: put(x, y0, FENCE, 1, 0)
        for y in range(y0 + 1, y1 + 1): put(x, y, rnd.choice(STALKS))
plot(3, 4, 7, 7); plot(19, 15, 21, 20, gap=None); plot(7, 15, 10, 19); plot(25, 7, 28, 7)
for x in list(range(2, 12)) + list(range(19, 30)):          # broken hedge along the avenue's south side
    if x not in (6, 7, 24) and rnd.random() < 0.8: put(x, 13, rnd.choice(HEDGE), 1, 0)
for _ in range(26):                                          # scorch marks
    x, y = rnd.randrange(2, 30), rnd.randrange(2, 22)
    if (out[y][x] & 0x3FF) in (GROUND, GROUND2): put(x, y, rnd.choice(SCORCH))

forest = set()
def trees(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): forest.add((x, y))
trees(11, 0, 31, 1); trees(0, 2, 1, 23); trees(30, 0, 31, 7); trees(30, 13, 31, 23)
trees(0, 22, 31, 23); trees(0, 19, 3, 23); trees(26, 20, 31, 23); trees(18, 3, 20, 5); trees(10, 20, 13, 21)
for (x, y) in forest:
    put(x, y, FOREST if ((x, y + 1) in forest or y + 1 >= H) else TRUNK, 1, 0)

STAMPS = [
    ((0, 0, 11, 2), (0, 0)),       # the cliff with the concreted tunnel at (8,1)
    ((1, 2, 5, 6), (12, 3)),       # Fern's gym: the wrecked dome (door old 3,7)
    ((11, 0, 4, 4), (22, 2)),      # mart (door old 12,3)
    ((15, 0, 4, 4), (26, 2)),      # clinic (door old 16,3)
    ((8, 11, 5, 4), (13, 15)),     # Okonkwo's lab (door old 10,14)
    ((0, 11, 4, 4), (3, 14)),      # boarded cottage (sign old 1,14)
    ((16, 12, 4, 4), (22, 16)),    # boarded cottage (sign old 17,15)
]
for (ox, oy, w, h), (nx, ny) in STAMPS:
    for j in range(h):
        for i in range(w): out[ny + j][nx + i] = ov(ox + i, oy + j)
SIGNS = {'Gardenshade_EventScript_TownSign': (28, 9), 'Gardenshade_EventScript_LabSign': (12, 18),
         'Gardenshade_EventScript_GymSign': (11, 8), 'Gardenshade_EventScript_TunnelSign': (10, 3)}
for x, y in SIGNS.values(): put(x, y, POST, 1, 0)

open('data/layouts/Gardenshade/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
LJ = json.load(open('data/layouts/layouts.json'))
for l in LJ['layouts']:
    if l.get('id') == 'LAYOUT_GARDENSHADE': l['width'], l['height'] = W, H
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/Gardenshade/map.json'; d = json.load(open(p))
POS = {'LOCALID_GARDENSHADE_WREN': (16, 10), 'LOCALID_GARDENSHADE_CLARK': (20, 8, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_GARDENSHADE_DAWSON': (8, 13, 'MOVEMENT_TYPE_FACE_UP'), 'LOCALID_GARDENSHADE_GARDENER': (11, 18),
       'LOCALID_GARDENSHADE_TWIN': (8, 5, 'MOVEMENT_TYPE_FACE_LEFT'), 'LOCALID_GARDENSHADE_OLD_WOMAN': (24, 12)}
for o in d['object_events']:
    if o['local_id'] in POS:
        p_ = POS[o['local_id']]; o['x'], o['y'] = p_[0], p_[1]
        if len(p_) > 2: o['movement_type'] = p_[2]
WARPS = {'MAP_GARDENSHADE_GYM': (14, 8), 'MAP_GARDENSHADE_MART': (23, 5), 'MAP_GARDENSHADE_CLINIC': (27, 5),
         'MAP_GARDENSHADE_LAB': (15, 18), 'MAP_MIREWOOD': (8, 1)}
for w in d['warp_events']: w['x'], w['y'] = WARPS[w['dest_map']]
bg = [b for b in d['bg_events'] if b['type'] == 'hidden_item']
for b in bg: b['x'], b['y'] = 6, 10
def sign(x, y, s): bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
sign(8, 1, 'Gardenshade_EventScript_TunnelBlocked')
sign(4, 17, 'Gardenshade_EventScript_BoardedDoor'); sign(23, 19, 'Gardenshade_EventScript_BoardedDoor')
for x in (24, 25): sign(x, 5, 'Common_EventScript_ShowPokemartSign')
for x in (28, 29): sign(x, 5, 'Common_EventScript_ShowPokemonCenterSign')
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_GARDENSHADE_CLINIC': h['x'], h['y'] = 27, 6
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')

# the arrival scene: Wren runs in along the avenue (row 10, or 12 if the player came in on its south half)
p = 'data/maps/Gardenshade/scripts.inc'; s = open(p).read()
import re
s = re.sub(r'goto_if_ge VAR_0x8005, \d+, Gardenshade_EventScript_WrenRunsInSouth\n\tsetobjectxyperm LOCALID_GARDENSHADE_WREN, \d+, \d+',
           'goto_if_ge VAR_0x8005, 11, Gardenshade_EventScript_WrenRunsInSouth\n\tsetobjectxyperm LOCALID_GARDENSHADE_WREN, 21, 10', s)
s = re.sub(r'(Gardenshade_EventScript_WrenRunsInSouth::\n\tsetobjectxyperm LOCALID_GARDENSHADE_WREN, )\d+, \d+', r'\g<1>21, 12', s)
open(p, 'w').write(s)
print('ok')
