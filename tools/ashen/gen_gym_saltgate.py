"""Dex Harrow's flooded dry dock (Saltgate gym), redrawn (gym redesign). Run from repo root. Re-runnable.

Old: Stern's shipyard 1F as-is. New: own LAYOUT_SALTGATE_GYM 22x17 (General + Facility): the shipyard wall along the
top (hooks, monitors, the parts bank), the flooded dry dock behind its railing (pieces from the harbor layout: rail top
34d/34e, left 347, bottom 268/356 with the gap 357/355), a yellow gangway (35b) from the gap out over the water where Dex
waits at its end (11,4), and the yard below: crate stacks (harbor wood crates 3d8-3df, shipyard red stacks), girders and
the welding bay. Door 3-4,16. The roof is gone, so it still rains inside (map weather unchanged).
"""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

W, H = 22, 17
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
S = lambda m: cell(m, 1, 0)                 # solid
g = [[cell(0x202)] * W for _ in range(H)]
# top wall (shipyard): row 0 cap, row 1 face with features
for x in range(W): g[0][x], g[1][x] = S(0x219), S(0x221)
for x in (5, 19): g[0][x], g[1][x] = S(0x21A), S(0x222)              # crane hooks
g[0][8], g[1][8] = S(0x21B), S(0x223)                                  # monitor
g[0][15], g[1][15] = S(0x21C), S(0x224)
for k, m in enumerate((0x230, 0x231, 0x232)): g[1][12 + k] = S(m)      # parts bank (lower half in row 2)
for k, m in enumerate((0x238, 0x239, 0x23A)): g[2][12 + k] = cell(m)
for x in range(W):
    if x not in (12, 13, 14): g[2][x] = cell(0x229)
# the dock: rail row 3, water rows 4-8 (x 7-21), bottom rail row 9 with the gangway gap at x 10-11
g[3][6] = S(0x34D)
for x in range(7, W): g[3][x] = S(0x34E)
for y in range(4, 9):
    g[y][6] = S(0x347)
    for x in range(7, W): g[y][x] = cell(0x171 if (y == 4 or x == 7) else 0x170, 1, 1)
g[9][6] = S(0x268)
for x in range(7, W): g[9][x] = S(0x356)
g[9][9], g[9][10], g[9][11], g[9][12] = S(0x357), cell(0x35B), cell(0x35B), S(0x355)
for y in range(4, 9):                        # the gangway out over the water
    g[y][10], g[y][11] = cell(0x35B), cell(0x35B)
# west yard (grate) x 0-5, rows 2-9
for y in range(2, 10):
    for x in range(0, 6): g[y][x] = cell(0x229)
# floor under the rail
for x in range(6, W): g[10][x] = cell(0x204)
# girders (shipyard red lattice, 1 wide, 3 tall: top 25e? use vanilla column x7 rows 10-12)
def stack(x, y, n, base=0x237):
    g[y][x] = S(0x21F)
    for k in range(1, n - 1): g[y + k][x] = S(0x227)
    g[y + n - 1][x] = S(base)
for x in (0, 1): stack(x, 3, 3, 0x22F if x == 0 else 0x237)
for x in (3, 4): stack(x, 6, 3)
# harbor wood crates (2x2 blocks: 3de 3df / 3d8 3d9, 3da 3db / 3dc 3dd)
def crate(x, y):
    for dy, row in enumerate(((0x3DA, 0x3DB), (0x3DC, 0x3DD))):
        for dx, m in enumerate(row): g[y + dy][x + dx] = S(m)
for x, y in ((14, 12), (16, 12), (18, 12), (14, 14), (20, 14), (7, 13)):
    crate(x, y)
# welding bay floor (grate) south-east
for y in range(11, 17):
    for x in range(16, W):
        if g[y][x] & 0x3FF == 0x202: g[y][x] = cell(0x229)
for x, y in ((6, 15), (9, 11), (2, 12)): g[y][x] = cell(0x225)      # stools
# door
g[16][3], g[16][4] = cell(0x206, 0, 0), cell(0x207, 0, 0)
DEX, MAEVE, OTTO = (11, 4), (13, 10, 'MOVEMENT_TYPE_FACE_LEFT', '3'), (5, 11, 'MOVEMENT_TYPE_FACE_RIGHT', '3')
DOOR = [(3, 16), (4, 16)]
STATUE = (8, 1)

# ---- check: door -> Dex's front on foot
from collections import deque
solid = lambda x, y: not (0 <= x < W and 0 <= y < H) or (g[y][x] >> 10 & 3) != 0
people = {DEX, MAEVE[:2], OTTO[:2]}
start = (3, 15); goal = (DEX[0], DEX[1] + 1)
seen = {start}; q = deque([start])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if not solid(*n) and n not in people and n not in seen: seen.add(n); q.append(n)
assert goal in seen, 'Dex unreachable'
for p in (MAEVE, OTTO):
    assert any((p[0] + dx, p[1] + dy) in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), p

d = 'data/layouts/SaltgateGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
LJ = json.load(open('data/layouts/layouts.json'))
old = next(l for l in LJ['layouts'] if l.get('id') == 'LAYOUT_SLATEPORT_CITY_STERNS_SHIPYARD_1F')
open(d + '/border.bin', 'wb').write(open(old['border_filepath'], 'rb').read())
e = {'id': 'LAYOUT_SALTGATE_GYM', 'name': 'SaltgateGym_Layout', 'width': W, 'height': H,
     'primary_tileset': old['primary_tileset'], 'secondary_tileset': old['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/SaltgateDocks_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
for o in m['object_events']:
    if o['local_id'] == 'LOCALID_GYM_DEX': o['x'], o['y'] = DEX
    elif o['local_id'] == 'LOCALID_GYM_MAEVE': o['x'], o['y'], o['movement_type'], o['trainer_sight_or_berry_tree_id'] = MAEVE
    elif o['local_id'] == 'LOCALID_GYM_OTTO': o['x'], o['y'], o['movement_type'], o['trainer_sight_or_berry_tree_id'] = OTTO
for w, (x, y) in zip(m['warp_events'], DOOR): w['x'], w['y'] = x, y
m['bg_events'][0]['x'], m['bg_events'][0]['y'] = STATUE
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
print('ok')
