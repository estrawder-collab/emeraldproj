"""The Brineworks gym (the twins'), redrawn (gym redesign). Run from repo root. Re-runnable: the leader's stage (rows 0-3,
with the gym emblem) and the entrance hall with its statues (rows 18-21) are stamped from the gym's own (Rustboro gym)
layout; the maze between is new.

Old: Rustboro's gym maze as-is. New (11x22, own LAYOUT_BRINEWORKS_GYM, RustboroGym art): three raised bars (top edge,
body, face, shadow) make a switchback: up the middle gap (x 4-6, rows 14-16), west along row 13 (TOMMY 2,13 faces
right), up the west gap (rows 10-12), east along row 9 (MARC 9,9 faces left), up the east gap (rows 6-8) to the stage.
JOSH (8,17) watches the entrance hall. Door 5-6,21, statues (signs 2,20 / 8,20).
"""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid, git_blob

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
RG = grid(open('data/layouts/RustboroCity_Gym/map.bin', 'rb').read(), 11, 20)
W, H = 11, 22
g = [[cell(0x201)] * W for _ in range(H)]
for y in range(4):
    for x in range(W): g[y][x] = raw(RG[y][x])
for y in range(4, 18): g[y][0] = cell(0x216)
for y in range(4):
    for x in range(W): g[18 + y][x] = raw(RG[16 + y][x])
def bar(x0, x1, y0):
    for x in range(x0, x1 + 1):
        L, R = x == x0, x == x1
        g[y0][x] = cell(0x218 if L else 0x21A if R else 0x219)
        g[y0 + 1][x] = cell(0x220 if L else 0x222 if R else 0x221, 1)
        g[y0 + 2][x] = cell(0x228 if L else 0x22A if R else 0x229, 1)
        if y0 + 3 < H: g[y0 + 3][x] = cell(0x237 if L else 0x203)
    # Polish: the light comes from the top left, as in vanilla: a shadow strip down the right end (0x22F) and a
    # corner (0x204) where it meets the shadow row
    if x1 + 1 < W:
        g[y0 + 1][x1 + 1] = g[y0 + 2][x1 + 1] = cell(0x22F)
        if y0 + 3 < H: g[y0 + 3][x1 + 1] = cell(0x204)
bar(0, 6, 6)
bar(4, 10, 10)
bar(0, 3, 14); bar(7, 10, 14)
d = 'data/layouts/BrineworksGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/RustboroCity_Gym/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_BRINEWORKS_GYM', 'name': 'BrineworksGym_Layout', 'width': W, 'height': H,
     'primary_tileset': 'gTileset_Building', 'secondary_tileset': 'gTileset_RustboroGym', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
old = next(l for l in LJ['layouts'] if l.get('id') == 'LAYOUT_RUSTBORO_CITY_GYM')
e['primary_tileset'], e['secondary_tileset'] = old['primary_tileset'], old['secondary_tileset']
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/Brineworks_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
POS = {'LOCALID_BRINE_GYM_JOSH': (8, 17, 'MOVEMENT_TYPE_FACE_LEFT'), 'LOCALID_BRINE_GYM_TOMMY': (2, 13, 'MOVEMENT_TYPE_FACE_RIGHT'),
       'LOCALID_BRINE_GYM_MARC': (9, 9, 'MOVEMENT_TYPE_FACE_LEFT'), 'LOCALID_BRINE_GYM_GUIDE': (3, 20, None)}
for o in m['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
for w, (x, y) in zip(m['warp_events'], ((5, 21), (6, 21))): w['x'], w['y'] = x, y
for b, (x, y) in zip(m['bg_events'], ((2, 20), (8, 20))): b['x'], b['y'] = x, y
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
print('ok')
