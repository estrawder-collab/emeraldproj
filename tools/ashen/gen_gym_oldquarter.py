"""Osric's cathedral gym (Old Quarter), redrawn (gym redesign). Run from repo root. Re-runnable: the stage (top-left) and
the entrance hall with its statues are stamped from the gym's own (Dewford gym) layout; the maze is new, drawn by an
autotiler whose rules are read from vanilla Dewford gym (floor vs wall; 8 neighbours plus two above and below).

Old: Dewford's dark maze as-is. New (18x28, own LAYOUT_OLD_QUARTER_GYM): one-wide aisles in the dark. From the hall up
(5,19-21), east along row 19, up x 12, east along row 13, up the east aisle (x 16), west along row 4, down x 10, west
along row 9 and up x 3 into the stage (Osric 4,3). The acolytes wait in niches beside the aisles (each sees the aisle
cell in front of it, so every one of them is met), two more at the ends of side aisles. The lights still come up one
step per acolyte (setflashlevel in the scripts).
"""
import json, os, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
V = grid(open('data/layouts/DewfordTown_Gym/map.bin', 'rb').read(), 18, 28)
W, H = 18, 28
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
def key(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < W and 0 <= yy < H) or M[yy][xx]: k |= 1 << i
    return (M[y][x], k)
VM = [[V[y][x][1] != 0 for x in range(W)] for y in range(H)]
RULES = defaultdict(Counter)
for y in range(H):
    for x in range(W):
        if (x <= 7 and y <= 7) or y >= 21: continue       # the stage and the hall hold one-off pieces (mat, altar)
        RULES[key(VM, x, y)][V[y][x]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min((kk for kk in RULES if kk[0] == k[0]),
               key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk[1] ^ k[1]) >> i & 1))
    return RULES[best].most_common(1)[0][0]

solid = [[True] * W for _ in range(H)]
def path(*pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for x in range(min(x0, x1), max(x0, x1) + 1): solid[y][x] = False
STAGE = (0, 0, 7, 7)      # x, y, w, h stamped from vanilla
HALL = (1, 22, 8, 6)
for (sx, sy, w, h) in (STAGE, HALL):
    for y in range(sy, sy + h):
        for x in range(sx, sx + w): solid[y][x] = VM[y][x]
path((5, 21), (5, 19), (12, 19), (12, 13), (16, 13), (16, 4), (10, 4), (10, 9), (3, 9), (3, 6))
path((12, 16), (15, 16))                 # side aisle east (Laura at its end)
path((5, 19), (2, 19), (2, 13))          # side aisle west (Takao at its end)
path((7, 9), (7, 13))                    # side aisle down (Cristian at its end)
for (x, y) in ((15, 9), (13, 5), (11, 7)):   # niches beside the main aisles
    solid[y][x] = False
g = [[0] * W for _ in range(H)]
VOID = raw(V[9][7])
for y in range(H):
    for x in range(W):
        near = any(not solid[yy][xx] for yy in range(max(0, y - 1), min(H, y + 2)) for xx in range(max(0, x - 1), min(W, x + 2))) \
            or any(not solid[yy][xx] for yy in range(y + 1, min(H, y + 3)) for xx in range(max(0, x - 1), min(W, x + 2)))
        g[y][x] = raw(pick(key(solid, x, y))) if near or not solid[y][x] else VOID
# Polish: two vanilla pieces leave stray rim stubs in this plan. 0x204 (a lone rim end) becomes plain void; 0x228 (a
# double rim, for a one-wide wall between two aisles) becomes the single left rim 0x20F when there is no aisle on its
# right (the map's east edge keeps it: there it reads as the outer border).
for y in range(H):
    for x in range(W):
        m = g[y][x] & 0x3FF
        if m == 0x204: g[y][x] = VOID
        elif m == 0x228 and x + 1 < W and solid[y][x + 1]: g[y][x] = (g[y][x] & ~0x3FF) | 0x20F
for (sx, sy, w, h) in (STAGE, HALL):
    for y in range(sy, sy + h):
        for x in range(sx, sx + w):
            if 0 <= x < W: g[y][x] = raw(V[y][x])
d = 'data/layouts/OldQuarterGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open('data/layouts/DewfordTown_Gym/border.bin', 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
old = next(l for l in LJ['layouts'] if l.get('id') == 'LAYOUT_DEWFORD_TOWN_GYM')
e = {'id': 'LAYOUT_OLD_QUARTER_GYM', 'name': 'OldQuarterGym_Layout', 'width': W, 'height': H,
     'primary_tileset': old['primary_tileset'], 'secondary_tileset': old['secondary_tileset'], 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/OldQuarter_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
POS = {'LOCALID_OLDQ_GYM_TAKAO': (2, 13, 'MOVEMENT_TYPE_FACE_DOWN', '3'),
       'LOCALID_OLDQ_GYM_JOCELYN': (11, 7, 'MOVEMENT_TYPE_FACE_LEFT', '1'),
       'LOCALID_OLDQ_GYM_LAURA': (15, 16, 'MOVEMENT_TYPE_FACE_LEFT', '3'),
       'LOCALID_OLDQ_GYM_CRISTIAN': (7, 13, 'MOVEMENT_TYPE_FACE_UP', '3'),
       'LOCALID_OLDQ_GYM_LILITH': (13, 5, 'MOVEMENT_TYPE_FACE_UP', '1'),
       'LOCALID_OLDQ_GYM_BRENDEN': (15, 9, 'MOVEMENT_TYPE_FACE_RIGHT', '1')}
for o in m['object_events']:
    if o['local_id'] in POS:
        x, y, mv, s = POS[o['local_id']]; o['x'], o['y'], o['movement_type'], o['trainer_sight_or_berry_tree_id'] = x, y, mv, s
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
print('ok')
