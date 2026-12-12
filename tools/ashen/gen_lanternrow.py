"""Lanternrow, redrawn (city redesign tier 1). Run from repo root. Re-runnable (stamps come from the vanilla Fallarbor
layout Lanternrow used to share; the new layout is LAYOUT_LANTERNROW).

Old: Fallarbor's T-shaped town. New (40x21): a long town under a cliff, strung along one road (rows 8-10) from the
Floodgate Road gate in the west to the Old Highway in the east, with a back lane (rows 17-18) behind the south row.
North of the road: the black-market tutor's house, Vesper's dome, the clinic. South: the Lantern Press, the mart, an
old crater. Corin and the Covenant herald wait by the east entrance. Road pieces are drawn by neighbour rules (Fallarbor's
own path set). After it: gen_seam_tiles, gen_border_subst, gen_edge_extend; check_maps, check_reach.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

V = grid(git_blob('data/layouts/FallarborTown/map.bin'), 20, 20)
W, H = 40, 21
rnd = random.Random(5)
out = [[0] * W for _ in range(H)]
def put(x, y, mt, col=0, el=3): out[y][x] = mt | (col << 10) | (el << 12)
def raw(m, c, e): return m | (c << 10) | (e << 12)

DIRT, TUFT, POST = 0x279, 0x29F, 0x003
for y in range(H):
    for x in range(W):
        put(x, y, TUFT if rnd.random() < 0.08 else DIRT)
for x in range(W):                                   # the cliff along the north
    put(x, 0, 0x31E); put(x, 1, 0x269, 1, 0); put(x, 2, 0x269, 1, 0); put(x, 3, 0x271)

road = set()
def rect(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
rect(0, 8, 39, 10); rect(4, 17, 39, 18); rect(14, 11, 15, 16); rect(30, 11, 31, 16)
for (x, y) in road:
    R = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
    if not n: m = 0x2E8 if not w else 0x2EA if not e else 0x2E9
    elif not s: m = 0x2F8 if not w else 0x2FA if not e else 0x2F9
    else: m = 0x2F0 if not w else 0x2F2 if not e else 0x2F1
    put(x, y, m)

def stamp(ox, oy, w, h, nx, ny):
    for j in range(h):
        for i in range(w):
            out[ny + j][nx + i] = raw(*V[oy + j][ox + i])
stamp(0, 3, 4, 4, 3, 4)          # the tutor's house (door old 1,6)
stamp(6, 3, 5, 5, 15, 3)         # Vesper's dome (door old 8,7)
for x, y in [(14, 6), (14, 7), (20, 6), (20, 7)]: out[y][x] = raw(0x223, 1, 3)   # its boulders
stamp(13, 4, 4, 4, 27, 4)        # clinic (door old 14,7)
stamp(5, 13, 4, 5, 9, 12)        # the Lantern Press (door old 6,17)
stamp(14, 12, 4, 4, 24, 13)      # mart (door old 15,15)
stamp(1, 14, 3, 3, 33, 13)       # the crater
for x0 in range(0, W, 6):        # the woods along the south
    for j in range(2):
        for i in range(min(6, W - x0)):
            out[19 + j][x0 + i] = raw(*V[18 + j][14 + i])
for y in range(11, 19):          # woods on the west edge below the road: Floodgate Road has cliff and water there
    for x in range(4):
        m, c, e = V[18 + (y - 19) % 2][14 + x]
        out[y][x] = raw(m, 1, e)
SIGNS = {'Lanternrow_EventScript_TownSign': (23, 11), 'Lanternrow_EventScript_GymSign': (21, 7),
         'Lanternrow_EventScript_TutorSign': (7, 7)}
for x, y in SIGNS.values(): put(x, y, POST, 1, 0)

os.makedirs('data/layouts/Lanternrow', exist_ok=True)
open('data/layouts/Lanternrow/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open('data/layouts/Lanternrow/border.bin', 'wb').write(git_blob('data/layouts/FallarborTown/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != 'LAYOUT_LANTERNROW']
LJ['layouts'].append({'id': 'LAYOUT_LANTERNROW', 'name': 'Lanternrow_Layout', 'width': W, 'height': H,
                      'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Fallarbor',
                      'border_filepath': 'data/layouts/Lanternrow/border.bin',
                      'blockdata_filepath': 'data/layouts/Lanternrow/map.bin', 'layout_version': 'emerald'})
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/Lanternrow/map.json'; d = json.load(open(p))
d['layout'] = 'LAYOUT_LANTERNROW'
POS = {'LOCALID_LANTERN_CORIN': (34, 9), 'LOCALID_LANTERN_HERALD': (32, 9), 'LOCALID_LANTERN_WREN': (20, 11),
       'LOCALID_LANTERN_SELLER': (8, 11), 'LOCALID_LANTERN_TRADER': (22, 9), 'LOCALID_LANTERN_GENT': (17, 13),
       'LOCALID_LANTERN_PREACHER': (6, 11), 'LOCALID_LANTERN_WEST_GUARD': (2, 7)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
WARPS = {'MAP_LANTERNROW_GYM': (17, 7), 'MAP_LANTERNROW_CLINIC': (28, 7), 'MAP_LANTERNROW_MART': (25, 16),
         'MAP_LANTERNROW_PRESS': (10, 16), 'MAP_LANTERNROW_TUTOR': (4, 7)}
for w in d['warp_events']: w['x'], w['y'] = WARPS[w['dest_map']]
def trig(x, y, var, val, s): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': val, 'script': s}
d['coord_events'] = [trig(37, y, 'VAR_ASHEN_STORY', '15', 'Lanternrow_EventScript_CorinScene') for y in range(4, 19)] + \
                    [trig(1, y, 'VAR_BRINE_ROAD_STATE', '0', 'Lanternrow_EventScript_WestGate') for y in range(4, 11)]
bg = []
def sign(x, y, s): bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
for x in (29, 30): sign(x, 7, 'Common_EventScript_ShowPokemonCenterSign')
for x in (26, 27): sign(x, 16, 'Common_EventScript_ShowPokemartSign')
for b in d['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = (3, 13) if b['item'] == 'ITEM_NUGGET' else (35, 18)
        bg.append(b)
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_LANTERNROW_CLINIC': h['x'], h['y'] = 28, 8
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok')
