"""The Director's monorail car, the three cable-car stations and the Core control room (Vesper's reading), redrawn
(interior redesign). Run from repo root. Re-runnable.

  SKYWAY CAR (20x7, InsideShip art; was the SS Tidal corridor): a long carriage, wood panelling with life rings,
     red carpet, three table sets with chairs along the north wall, the aisle on rows 4-5. You ride in at 2,4
     (Skyway_Station's warpsilent); Calloway (9,4) walks 6 left to you, his agents (12,5 / 13,4) 3 left; exit mat 18,5.
  CABLE STATION (17x12, Facility art; shared by Skyway_Station, CoreLift_Spire and CoreLift_Rim): the vanilla platform
     with the car bay and its gap (car 6,3, operator 6,6) stretched east, a wider lobby with a second bench row, the
     ticket machine on the east wall; door mat 8-9,11. The rides' warpsilent targets (6,8) stay valid.
  CORE CONTROL ROOM (20x10, Space Center art; CoreMemory): a bank of consoles along the window wall, two rows of
     control desks, the stairs down to the Core at 17,1. Your mom walks from 2,2 along row 2 to the stairs
     (CoreMemory_Movement_ParentToStairs: 15 right, 1 up); coworker 8,4, tech 14,4; you stand at 9,5 (so the camera shows the stairs row).
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
def save(name, W, H, g, prim, sec, border):
    lid = 'LAYOUT_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper()
    d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
    open(d + '/border.bin', 'wb').write(git_blob(border))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': prim, 'secondary_tileset': sec,
         'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
    return lid
def stamp(g, src, sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w): g[dy + j][dx + i] = raw(src[sy + j][sx + i])
def edit_map(name, lid, pos, warps):
    p = 'data/maps/%s/map.json' % name; m = json.load(open(p)); m['layout'] = lid
    for o in m['object_events']:
        if o['local_id'] in pos: o['x'], o['y'] = pos[o['local_id']]
    for w, (x, y) in zip(m['warp_events'], warps): w['x'], w['y'] = x, y
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---------------- the Director's car ----------------
SR = grid(git_blob('data/layouts/SSTidalRooms/map.bin'), 36, 18)
W, H = 20, 7
g = [[cell(0x238)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = raw(SR[9][3 if x % 4 else 4]); g[1][x] = raw(SR[10][3 if x % 4 else 4])   # panelling, a life ring every 4
    g[2][x] = cell(0x23B); g[H - 1][x] = cell(0x201, 1, 0)
for y in range(H - 1):
    g[y][0] = raw(SR[min(y, 7)][0]) if y else raw(SR[9][0]); g[y][W - 1] = raw(SR[min(y, 7)][35]) if y else raw(SR[9][35])
for y in range(3, H - 1): g[y][1] = cell(0x23D)
g[2][1] = cell(0x23A)
for tx in (4, 9, 14):                      # table sets: chair, table (2x2), chair
    stamp(g, SR, 5, 5, 2, 2, tx, 2)
    g[3][tx - 1] = cell(0x260); g[3][tx + 2] = cell(0x261)
g[5][18] = cell(0x264)                     # exit mat (south arrow warp)
lid = save('SkywayCar', W, H, g, 'gTileset_General', 'gTileset_InsideShip', 'data/layouts/SSTidalRooms/border.bin')
edit_map('Skyway_Car', lid, {'LOCALID_CAR_CALLOWAY': (9, 4), 'LOCALID_CAR_HALE': (12, 5), 'LOCALID_CAR_VANCE': (13, 4)},
         [(18, 5)])
p = 'data/maps/Skyway_Station/scripts.inc'; s = open(p).read()
open(p, 'w').write(re.sub(r'warpsilent MAP_SKYWAY_CAR, \d+, \d+', 'warpsilent MAP_SKYWAY_CAR, 2, 4', s))
p = 'data/maps/Skyway_Car/scripts.inc'; s = open(p).read()
open(p, 'w').write(s.replace("(SS Tidal corridor layout)", "(own layout, gen_rooms2.py)"))

# ---------------- the cable-car station ----------------
CS = grid(git_blob('data/layouts/CableCarStation/map.bin'), 13, 12)
W, H = 17, 12
g = [[cell(0x2F0)] * W for _ in range(H)]
for y in range(0, 8):
    for x in range(W):
        sx = x if x < 13 else 8 + (x - 13) % 4             # the platform runs on east
        g[y][x] = raw(CS[y][sx])
g[7][W - 1] = raw(CS[7][11]); g[7][12] = raw(CS[7][11])
for y in range(7, H): g[y][0] = raw(CS[y][0])              # benches on the west wall
for y in (9, 10): g[y][4] = raw(CS[8][0]); g[y][5] = raw(CS[8][0])  # a second bench row in the lobby
for y in range(7, 10): g[y][W - 1] = raw(CS[y][12])        # ticket machine, east wall
g[H - 1][8] = raw(CS[11][6]); g[H - 1][9] = raw(CS[11][7])   # door mat
lid = save('CableStation', W, H, g, 'gTileset_General', 'gTileset_Facility', 'data/layouts/CableCarStation/border.bin')
edit_map('Skyway_Station', lid, {'LOCALID_STATION_CALLOWAY': (10, 8), 'LOCALID_STATION_SWEEPER': (2, 9)}, [(8, 11), (9, 11)])
edit_map('CoreLift_Spire', lid, {'LOCALID_CORE_LIFT_CREW': (12, 9)}, [(8, 11), (9, 11)])
edit_map('CoreLift_Rim', lid, {'LOCALID_CORE_RIM_CORIN': (7, 10)}, [(8, 11), (9, 11)])

# ---------------- the Core control room ----------------
SC = grid(git_blob('data/layouts/MossdeepCity_SpaceCenter_1F/map.bin'), 16, 10)
W, H = 20, 10
g = [[cell(0x2F0)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = cell(0x2F8, 1, 0); g[1][x] = cell(0x300, 1, 0); g[2][x] = cell(0x377 if x == 0 else 0x366)
for y in range(3, H): g[y][0] = cell(0x2F1)
for x in range(1, 14):                     # the console bank
    g[0][x] = raw(SC[0][1 + x % 2]); g[1][x] = raw(SC[1][[0, 1, 2][x % 3]])
stamp(g, SC, 12, 0, 3, 3, 16, 0)           # the stairs down to the Core (warp-less: your mom, then your dad, leave by them)
g[1][17] = cell(0x2BC)
for x in (2, 6, 10, 14):                   # control desks (computer desks with stools)
    stamp(g, SC, 10, 4, 2, 2, x, 5); g[7][x] = cell(0x361)
stamp(g, SC, 2, 5, 2, 2, 16, 6)            # blueprint table
lid = save('CoreMemory', W, H, g, 'gTileset_General', 'gTileset_Facility', 'data/layouts/MossdeepCity_SpaceCenter_1F/border.bin')
edit_map('CoreMemory', lid, {'LOCALID_MEMORY_PARENT': (2, 2), 'LOCALID_MEMORY_COWORKER': (8, 4),
                             'LOCALID_MEMORY_TECH': (14, 4)}, [(7, 9)])
p = 'data/maps/CoreMemory/scripts.inc'; s = open(p).read()
s = re.sub(r'(CoreMemory_Movement_ParentToStairs:\n)((?:\twalk_fast_\w+\n)+)', r'\1' + '\twalk_fast_right\n' * 15 + '\twalk_fast_up\n', s)
s = s.replace('(Space Center 1F layout,', '(own layout, gen_rooms2.py;')
open(p, 'w').write(s)
p = 'data/maps/Lanternrow_Gym/scripts.inc'; s = open(p).read()
open(p, 'w').write(re.sub(r'warpsilent MAP_CORE_MEMORY, \d+, \d+', 'warpsilent MAP_CORE_MEMORY, 9, 5', s))
print('ok')
