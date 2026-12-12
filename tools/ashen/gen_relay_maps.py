"""The HALCYON RELAY's two maps on their own floor plans (city redesign: no map should look like Emerald's).
Run from repo root, after gen_postgame_relay.py (which made the maps, trainers, flags and text). Re-runnable.

Both maps use the New Mauville wall/floor art (General + BikeShop tilesets) drawn by an autotiler whose rules are read
from vanilla New Mauville itself: every cell is floor or solid, and each solid/floor cell takes the metatile vanilla uses
most for the same neighbourhood (8 neighbours plus the cells two above and two below, which decide wall caps and faces).
Unseen neighbourhoods fall back to the closest one seen. Doors in top walls, the generator and the switch pads are
stamped from vanilla.

RELAY_ENTRANCE (21x11): the Static's camp. Spire door in the camp's top wall; a corridor east is shut by a blue
maintenance barrier until WIRE opens it (VAR_RELAY_STATE 1); the second room's top-wall door leads inside.
RELAY_INSIDE (38x32), three bands of rooms:
  top:    entry hall (door to the camp) - west room with a BLUE switch - east corridor shut by a BLUE barrier - east room
          (BLUE switch too, so the way back always opens)
  middle: shaft down from the east room - east hall (GREEN switch, a trainer) - west corridor shut by a GREEN barrier -
          west hall (a trainer, an item)
  bottom: shaft down from the west hall - the generator hall (boss, legendary, generator).
Barrier state as vanilla: VAR_TEMP_1 (blue pressed) / VAR_TEMP_2 (green pressed); the layout starts with blue raised,
green lowered. Scripts between `@ >>> relay barriers` / `@ <<<` in Relay_Inside/scripts.inc are written here.
"""
import json, os, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

# ---------------- rules from vanilla New Mauville ----------------
V = grid(git_blob('data/layouts/NewMauville_Inside/map.bin'), 41, 41)
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
def key(solid, x, y):
    H, W = len(solid), len(solid[0]); k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < W and 0 <= yy < H) or solid[yy][xx]: k |= 1 << i
    return (solid[y][x], k)
vs = [[c[1] != 0 for c in row] for row in V]
RULES = defaultdict(Counter)
for y in range(41):
    for x in range(41):
        RULES[key(vs, x, y)][V[y][x]] += 1
PLAIN = {0x210, 0x237, 0x22F, 0x27D, 0x27E, 0x27F, 0x275, 0x279, 0x208, 0x21F, 0x227, 0x270, 0x272, 0x268, 0x26A,
         0x289, 0x28A, 0x28B, 0x28C, 0x293, 0x294, 0x295, 0x296, 0x278, 0x27A, 0x280, 0x282, 0x277, 0x2A5, 0x2A6, 0x28E,
         0x28D, 0x29D, 0x29E, 0x26F, 0x285, 0x299, 0x29A, 0x2A1, 0x2A2}
def pick(k):
    if k in RULES:
        c = RULES[k]
    else:
        best = min((kk for kk in RULES if kk[0] == k[0]),
                   key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk[1] ^ k[1]) >> i & 1))
        c = RULES[best]
    plain = [(v, n) for v, n in c.items() if v[0] in PLAIN]
    return max(plain or c.items(), key=lambda vn: vn[1])[0]

def draw(W, H, floors):
    solid = [[True] * W for _ in range(H)]
    for x0, y0, x1, y1 in floors:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                solid[y][x] = False
    out = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            m, col, el = pick(key(solid, x, y))
            out[y][x] = m | (col << 10) | (el << 12)
    return out, solid

def stamp(out, ox, oy, w, h, nx, ny):
    for j in range(h):
        for i in range(w):
            m, col, el = V[oy + j][ox + i]
            out[ny + j][nx + i] = m | (col << 10) | (el << 12)
def door(out, x, top):
    """A doorway in a room's top wall: the floor starts at row `top`; the warp is (x, top - 1)."""
    stamp(out, 31, 32, 3, 2, x - 1, top - 2)
def cell(out, x, y, mt, col=0, el=3): out[y][x] = mt | (col << 10) | (el << 12)

BLUE_UP = (0x2B7, 0x2BF, 0x2C7, 0x2CF)        # raised barrier, rows y-2 .. y+1 around corridor row y
GREEN_UP = (0x2B6, 0x2BE, 0x2C6, 0x2CE)
HIDDEN = ('METATILE_BikeShop_Barrier_Hidden_Top', 'METATILE_BikeShop_Barrier_Hidden_Bottom',
          'METATILE_BikeShop_Floor_Shadow_Top', 'METATILE_BikeShop_Wall_Edge_Top')
UPNAMES = {'BLUE': ('METATILE_BikeShop_Barrier_Blue_Top', 'METATILE_BikeShop_Barrier_Blue_TopMid',
                    'METATILE_BikeShop_Barrier_Blue_BottomMid', 'METATILE_BikeShop_Barrier_Blue_Bottom'),
           'GREEN': ('METATILE_BikeShop_Barrier_Green_Top', 'METATILE_BikeShop_Barrier_Green_TopMid',
                     'METATILE_BikeShop_Barrier_Green_BottomMid', 'METATILE_BikeShop_Barrier_Green_Bottom')}
def barrier(out, x, y0, up):
    """A barrier across a 2-row corridor: y0 = the wall cap row above it, y0+2 / y0+3 = the corridor's floor rows."""
    for i, m in enumerate(up): cell(out, x, y0 + i, m, 1, 0)
def lowered(out, x, y0):
    for i, m in enumerate((0x269, 0x271, 0x26D, 0x281)): cell(out, x, y0 + i, m, 1 if i < 2 else 0, 0 if i < 2 else 3)

def save_layout(name, out, W, H):
    d = 'data/layouts/%s' % name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
    open(d + '/border.bin', 'wb').write(git_blob('data/layouts/NewMauville_Inside/border.bin'))
    lid = 'LAYOUT_' + re.sub(r'(?<=[a-z])([A-Z])', r'_\1', name).upper()
    LJ = json.load(open('data/layouts/layouts.json'))
    LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != lid]
    LJ['layouts'].append({'id': lid, 'name': name + '_Layout', 'width': W, 'height': H,
                          'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_BikeShop',
                          'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'})
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
    return lid

# ---------------- RELAY_ENTRANCE ----------------
EW, EH = 21, 11
out, _ = draw(EW, EH, [(1, 3, 8, 8), (9, 6, 12, 7), (13, 3, 19, 8)])
door(out, 4, 3)            # to the Spire district (warp 4,2)
door(out, 16, 3)           # inside (warp 16,2)
barrier(out, 11, 4, BLUE_UP)        # the maintenance lock (Relay_Entrance scripts lower it)
ent_layout = save_layout('RelayEntrance', out, EW, EH)

# ---------------- RELAY_INSIDE ----------------
IW, IH = 38, 32
FLOORS = [(15, 3, 22, 8), (2, 3, 7, 9), (8, 6, 14, 7), (23, 6, 28, 7), (29, 3, 35, 9),      # top band
          (31, 10, 32, 13), (27, 14, 35, 19), (17, 17, 26, 18), (6, 14, 16, 19),           # middle band
          (10, 20, 11, 23), (4, 24, 33, 30)]                                                # bottom: generator hall
out, solid = draw(IW, IH, FLOORS)
door(out, 19, 3)                       # to the camp (warp 19,2)
BARRIERS = {'BLUE': [(25, 4)], 'GREEN': [(21, 15)]}     # (x, wall cap row); the layout starts blue up, green down
for x, y in BARRIERS['BLUE']: barrier(out, x, y, BLUE_UP)
for x, y in BARRIERS['GREEN']: lowered(out, x, y)
GEN = (24, 22)                          # the generator, stamped into the hall's top wall
stamp(out, 32, 0, 4, 5, GEN[0], GEN[1])
PADS = {'BLUE': [(3, 8), (34, 4)], 'GREEN': [(34, 18)]}
for x, y in PADS['BLUE']: cell(out, x, y, 0x236)
for x, y in PADS['GREEN']: cell(out, x, y, 0x22E)
in_layout = save_layout('RelayInside', out, IW, IH)

# ---------------- map events ----------------
def mj(m): return json.load(open('data/maps/%s/map.json' % m))
def wjm(m, d): open('data/maps/%s/map.json' % m, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

d = mj('Relay_Entrance'); d['layout'] = ent_layout
POS = {'LOCALID_RELAY_WIRE': (7, 5, 'MOVEMENT_TYPE_FACE_LEFT'), 'LOCALID_RELAY_LOOKOUT': (2, 6, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_RELAY_DEMON': (14, 5, 'MOVEMENT_TYPE_FACE_DOWN')}
for o in d['object_events']:
    o['x'], o['y'], o['movement_type'] = POS[o['local_id']]
for w in d['warp_events']:
    if w['dest_map'] == 'MAP_HALCYON_SPIRE': w['x'], w['y'] = 4, 2
    else: w['x'], w['y'] = 16, 2
d['coord_events'] = [{'type': 'trigger', 'x': 10, 'y': y, 'elevation': 3, 'var': 'VAR_RELAY_STATE', 'var_value': '0',
                      'script': 'Relay_Entrance_EventScript_Door'} for y in (6, 7)]
wjm('Relay_Entrance', d)

d = mj('Relay_Inside'); d['layout'] = in_layout
POS = {'LOCALID_RELAY_CELL_BATTERY': (2, 3), 'LOCALID_RELAY_MAGNET': (35, 9), 'LOCALID_RELAY_ASH_CANDY': (4, 30),
       'LOCALID_RELAY_ELECTRIC_SEED': (6, 19), 'LOCALID_RELAY_BOOSTER': (33, 30),
       'LOCALID_RELAY_CINDER': (28, 16, 'MOVEMENT_TYPE_FACE_RIGHT'), 'LOCALID_RELAY_ONEIL': (28, 16, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_RELAY_SOOTH': (12, 15, 'MOVEMENT_TYPE_FACE_DOWN'), 'LOCALID_RELAY_PRAKASH': (12, 15, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_RELAY_KINDLE': (18, 27, 'MOVEMENT_TYPE_FACE_DOWN'), 'LOCALID_RELAY_HASK': (18, 27, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_RELAY_RAIKOU': (18, 27, 'MOVEMENT_TYPE_FACE_DOWN'), 'LOCALID_RELAY_MAGEARNA': (18, 27, 'MOVEMENT_TYPE_FACE_DOWN')}
for o in d['object_events']:
    p = POS[o['local_id']]
    o['x'], o['y'] = p[0], p[1]
    if len(p) > 2: o['movement_type'] = p[2]
d['warp_events'] = [{'x': 19, 'y': 2, 'elevation': 0, 'dest_map': 'MAP_RELAY_ENTRANCE', 'dest_warp_id': '1'}]
coords = []
for col, spots in PADS.items():
    for x, y in spots:
        coords.append({'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': 'VAR_TEMP_0', 'var_value': '0',
                       'script': 'Relay_Inside_EventScript_%sButton' % col.title()})
d['coord_events'] = coords
d['bg_events'] = [{'type': 'sign', 'x': GEN[0] + i, 'y': GEN[1] + 4, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                   'script': 'Relay_Inside_EventScript_Generator'} for i in range(4)]
wjm('Relay_Inside', d)

# ---------------- barrier scripts ----------------
def setblock(col, state):
    lines = []
    for x, y in BARRIERS[col]:
        names = UPNAMES[col] if state == 'up' else HIDDEN
        for i, n in enumerate(names):
            lines.append('\tsetmetatile %d, %d, %s, %s\n' % (x, y + i, n, 'FALSE' if (state == 'down' and i in (2, 3)) else 'TRUE'))
    return ''.join(lines)
blk = ('@ >>> relay barriers (tools/ashen/gen_relay_maps.py)\n'
       'Relay_Inside_EventScript_BlueButton::\n\tlockall\n\tsetvar VAR_TEMP_1, 1\n\tsetvar VAR_TEMP_2, 0\n\tplayse SE_PIN\n'
       '\tcall Relay_Inside_EventScript_SetBarrierStateBlueButton\n\tspecial DrawWholeMapView\n\treleaseall\n\tend\n\n'
       'Relay_Inside_EventScript_GreenButton::\n\tlockall\n\tsetvar VAR_TEMP_1, 0\n\tsetvar VAR_TEMP_2, 1\n\tplayse SE_PIN\n'
       '\tcall Relay_Inside_EventScript_SetBarrierStateGreenButton\n\tspecial DrawWholeMapView\n\treleaseall\n\tend\n\n'
       '@ blue pressed: blue barriers down, green up\n'
       'Relay_Inside_EventScript_SetBarrierStateBlueButton::\n' + setblock('BLUE', 'down') + setblock('GREEN', 'up') + '\treturn\n\n'
       '@ green pressed: green barriers down, blue up (as the layout starts)\n'
       'Relay_Inside_EventScript_SetBarrierStateGreenButton::\n' + setblock('GREEN', 'down') + setblock('BLUE', 'up') + '\treturn\n\n'
       '@ <<< relay barriers\n')
p = 'data/maps/Relay_Inside/scripts.inc'; s = open(p).read()
if '@ >>> relay barriers' in s:
    s = re.sub(r'@ >>> relay barriers.*?@ <<< relay barriers\n', blk, s, flags=re.S)
else:
    # first run: drop the vanilla-copied button / barrier scripts
    for lab in ('BlueButton', 'GreenButton', 'SetBarrierStateBlueButton', 'SetBarrierStateGreenButton'):
        s = re.sub(r'Relay_Inside_EventScript_%s::\n.*?\n\n' % lab, '', s, flags=re.S)
    s = s.replace('Relay_Inside_EventScript_Generator::', blk + '\nRelay_Inside_EventScript_Generator::', 1)
open(p, 'w').write(s)
print('ok', ent_layout, in_layout)
