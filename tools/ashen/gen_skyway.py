"""The Skyway, redrawn (city redesign tier 1). Run from repo root. Re-runnable: stamps come from the Fortree layout at REV;
the new layout is LAYOUT_SKYWAY (gTileset_Fortree, no new tiles: that tileset has ~40 free).

Old: Fortree's two rows of treehouses with the gym in the middle. New (40x24): homes on the dead monorail's pylons,
rearranged around a long dirt road (rows 9-10, Pylon Walk in the west, Spire Road in the east):
  north-west  the STATION pylon + a house on its walkway (old Fortree top-left pair), ladder down to the road
  north       clinic and mart side by side
  north-east  two locked pylon homes on their walkway (old top-right pair), the lookout on the far platform
  south-west  the parked express (gym), Halcyon cordon in front of its door until Skye opens it
  south-east  the HANGAR pylon (Skye's), ladder down to the south lane
  between     big dead trees, a south lane (rows 20-21) from the gym to the hangar
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach.
"""
import json, os, random, struct, subprocess, sys
from collections import Counter, defaultdict

REV = 'aafa4a3b'
OW, OH = 40, 20
old = subprocess.run(['git', 'show', '%s:data/layouts/FortreeCity/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * OW + x) * 2)[0]
W, H = 40, 24
rnd = random.Random(7)
FOREST = (0x0C6, 0x0C7)
def raw(m, c, e): return m | (c << 10) | (e << 12)
out = [[raw(FOREST[(x * 7 + y * 3) % 5 == 0], 1, 0) for x in range(W)] for y in range(H)]
kind = [['forest'] * W for _ in range(H)]
def ground(x0, y0, x1, y1, m=0x001):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            out[y][x] = raw(m, 0, 3); kind[y][x] = 'ground'

BG = {0x0C6, 0x0C7, 0x289, 0x2A0, 0x001, 0x00E, 0x00F, 0x017, 0x261, 0x28B, 0x28C, 0x253, 0x258, 0x259, 0x25A, 0x25D,
      0x260, 0x262, 0x268, 0x26A, 0x2B2, 0x2B3, 0x2B4, 0x2B5, 0x2B6, 0x248, 0x249, 0x24A, 0x250, 0x251, 0x252, 0x2A1,
      0x2A2, 0x2A3, 0x2A4, 0x2A8, 0x2A9, 0x2AC, 0x273, 0x2A5, 0x220, 0x221, 0x229, 0x254}   # forest, ground, small trees
def stamp(ox, oy, w, h, nx, ny, keep_bg=True):
    """Copy a box; forest cells of the source stay as the target's own cell (so ground under a stamp shows through)."""
    for j in range(h):
        for i in range(w):
            v = ov(ox + i, oy + j)
            if (v & 0x3FF) in BG and keep_bg:
                continue
            out[ny + j][nx + i] = v; kind[ny + j][nx + i] = 'stamp'

# ---------------- open ground ----------------
ground(0, 6, 39, 12)           # the road band (entries: west rows 6-10, east rows 7-10)
ground(13, 12, 15, 21)         # south lane down
ground(6, 13, 34, 21)          # the southern clearing
ground(14, 3, 24, 8)           # clinic + mart yard
for x in range(W):             # the road itself
    for y in (9, 10):
        out[y][x] = raw(0x261, 0, 3); kind[y][x] = 'road'
for x in range(10, 31):
    for y in (20, 21):
        out[y][x] = raw(0x261, 0, 3); kind[y][x] = 'road'
for y in range(11, 20):
    for x in (13, 14):
        out[y][x] = raw(0x261, 0, 3); kind[y][x] = 'road'

# ---------------- stamps ----------------
stamp(8, 0, 12, 7, 2, 1)       # station + house on their walkway: station door (4,4), house door (11,4), ladder (4,6-7)
stamp(20, 0, 15, 7, 24, 1)     # the north-east pylon homes: doors (29,4) and (36,3), ladders (29,6-7) / (36,6-7)
stamp(4, 3, 4, 4, 15, 4)       # clinic, door (16,7)
stamp(3, 11, 4, 4, 20, 4)      # mart, door (21,7)
stamp(19, 7, 6, 5, 8, 14)      # the parked express (gym), door (11,18)
stamp(10, 11, 5, 6, 26, 13)    # the hangar pylon, door (28,15), ladder (28,17-18)
for x, y in [(4, 8), (29, 8), (36, 8), (11, 19), (28, 19), (16, 8), (21, 8)]:
    out[y][x] = raw(0x261, 0, 3); kind[y][x] = 'road'
# big dead trees (3x2 crown + trunk, from the tileset's big tree 230-232 / 240-242)
def bigtree(x, y):
    for i in range(3):
        out[y][x + i] = raw(0x230 + i, 1, 3); out[y + 1][x + i] = raw(0x240 + i, 1, 3)
        kind[y][x + i] = kind[y + 1][x + i] = 'stamp'
bigtree(18, 14); bigtree(22, 16); bigtree(33, 13)

# ---------------- scars ----------------
SCORCH = [0x2B3, 0x2B4, 0x2B5, 0x2B6, 0x2B2]
for y in range(H):
    for x in range(W):
        if kind[y][x] == 'ground' and (out[y][x] & 0x3FF) == 0x001 and rnd.random() < 0.10:
            out[y][x] = raw(rnd.choice(SCORCH), 0, 3)

CHAR = {0x0C6: 0x2A0, 0x0C7: 0x289}
for y in range(H):
    for x in range(W):
        if kind[y][x] == 'forest' and (out[y][x] & 0x3FF) in CHAR and rnd.random() < 0.18:
            out[y][x] = raw(CHAR[out[y][x] & 0x3FF], 1, 0)

SIGNS = {'Skyway_EventScript_CitySign': (7, 11), 'Skyway_EventScript_GymSign': (15, 18)}
for x, y in SIGNS.values(): out[y][x] = raw(0x003, 1, 3)

os.makedirs('data/layouts/Skyway', exist_ok=True)
open('data/layouts/Skyway/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open('data/layouts/Skyway/border.bin', 'wb').write(
    subprocess.run(['git', 'show', '%s:data/layouts/FortreeCity/border.bin' % REV], capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != 'LAYOUT_SKYWAY']
LJ['layouts'].append({'id': 'LAYOUT_SKYWAY', 'name': 'Skyway_Layout', 'width': W, 'height': H,
                      'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Fortree',
                      'border_filepath': 'data/layouts/Skyway/border.bin',
                      'blockdata_filepath': 'data/layouts/Skyway/map.bin', 'layout_version': 'emerald'})
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/Skyway/map.json'; d = json.load(open(p))
d['layout'] = 'LAYOUT_SKYWAY'
POS = {'LOCALID_SKYWAY_CALLOWAY': (5, 9), 'LOCALID_SKYWAY_CORDON': (11, 19), 'LOCALID_SKYWAY_LOOKOUT': (35, 4),
       'LOCALID_SKYWAY_GIRL': (22, 20), 'LOCALID_SKYWAY_WOMAN': (32, 11), 'LOCALID_SKYWAY_BOY': (25, 8),
       'LOCALID_SKYWAY_OLD_MAN': (9, 11), 'LOCALID_SKYWAY_KID': (17, 21)}
FACE = {'LOCALID_SKYWAY_CORDON': 'MOVEMENT_TYPE_FACE_DOWN', 'LOCALID_SKYWAY_GIRL': 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT'}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] in FACE: o['movement_type'] = FACE[o['local_id']]
WARPS = {'MAP_SKYWAY_CLINIC': (16, 7), 'MAP_SKYWAY_STATION': (4, 4), 'MAP_SKYWAY_GYM': (11, 18),
         'MAP_SKYWAY_MART': (21, 7), 'MAP_SKYWAY_HOUSE': (11, 4), 'MAP_SKYWAY_HANGAR': (28, 15)}
for w in d['warp_events']: w['x'], w['y'] = WARPS[w['dest_map']]
def trig(x, y, var, val, s): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': val, 'script': s}
east = sorted({(c['var'], c['var_value']) for c in d['coord_events'] if c['script'].endswith('EastRoadClosed')})
arr = sorted({(c['var'], c['var_value']) for c in d['coord_events'] if c['script'].endswith('ArrivalScene')})
d['coord_events'] = [trig(1, y, v, val, 'Skyway_EventScript_ArrivalScene') for (v, val) in arr for y in range(6, 11)] + \
                    [trig(39, y, v, val, 'Skyway_EventScript_EastRoadClosed') for (v, val) in east for y in range(7, 11)]
bg = []
def sign(x, y, s, face='BG_EVENT_PLAYER_FACING_ANY'):
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': face, 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
for x in (17, 18): sign(x, 7, 'Common_EventScript_ShowPokemonCenterSign', 'BG_EVENT_PLAYER_FACING_NORTH')
for x in (22, 23): sign(x, 7, 'Common_EventScript_ShowPokemartSign', 'BG_EVENT_PLAYER_FACING_NORTH')
sign(29, 4, 'Skyway_EventScript_LockedDoor', 'BG_EVENT_PLAYER_FACING_NORTH')
sign(36, 3, 'Skyway_EventScript_LockedDoor', 'BG_EVENT_PLAYER_FACING_NORTH')
for b in d['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = 37, 12; bg.append(b)
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_SKYWAY_CLINIC': h['x'], h['y'] = 16, 8
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok')
