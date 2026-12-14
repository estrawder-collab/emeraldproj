"""Fern's hedge-maze gym (Gardenshade), redrawn (gym redesign). Run from repo root. Re-runnable.

Old: Fortree gym as-is (vanilla gate puzzle). New: own LAYOUT_GARDENSHADE_GYM 20x25 in the Fortree gym art: a garden of
2x2 hedge blocks with one-wide paths every third cell (columns 1, 4, 7, 10, 13, 16, 18; rows 4, 7, 10, 13, 16, 19),
some paths hedged off, hedges drawn by an autotiler whose rules are read from vanilla Fortree gym (8 neighbours + 2
above/below). Fern's stage (vanilla x 13-17 rows 0-3, with the badge emblem) is stamped at x 8-12 and the entrance hall
(vanilla x 13-18 rows 19-24) at x 7-12. Seven rotating gates (src/data/ashen_gardenshade_gates.h, read by
rotating_gate.c for this map) were placed by an annealing search with tools/ashen/rotgate.py: without them the stage
is 27 steps from the door; with them the way winds round the garden (85 steps, six turns of a gate). The gym trainers
wait at the dead ends (ASHEN_SPOTS=1 lists them).
The check at the end runs rotgate on the finished layout with the people in place: Fern reachable, no soft-lock.
"""
import json, os, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid
import rotgate

W, H = 20, 25
PX = [1, 4, 7, 10, 13, 16, 18]; PY = [4, 7, 10, 13, 16, 19]
# open path segments: H[(i, j)] joins column PX[i] to PX[i+1] along row PY[j]; V[(i, j)] joins PY[j] to PY[j+1] down PX[i]
HSEG = {(0, 1), (0, 2), (0, 3), (0, 5), (1, 2), (1, 4), (2, 0), (2, 1), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1),
        (4, 3), (4, 4), (5, 1), (5, 4), (5, 5)}
VSEG = {(0, 0), (0, 2), (0, 3), (0, 4), (1, 0), (1, 1), (1, 2), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (3, 1), (3, 4),
        (4, 1), (4, 3), (4, 4), (5, 1), (5, 3), (6, 1), (6, 2), (6, 3), (6, 4)}
GATES = [(1, 11, 'L3', 1), (7, 8, 'L3', 0), (8, 16, 'T2', 3), (11, 7, 'L2', 2), (13, 10, 'L1', 0), (16, 7, 'L2', 1),
         (16, 14, 'L1', 3)]
FERN, GUIDE = (10, 2), (7, 22)   # guide beside the left brazier, not in front of one
DOOR = [(9, 24), (10, 24)]
STATUE_SIGNS = [(8, 21), (11, 21)]
TRAINERS = {'LOCALID_GARDENSHADE_GYM_JARED': (4, 4, 'MOVEMENT_TYPE_FACE_DOWN', '3'),
            'LOCALID_GARDENSHADE_GYM_FLINT': (16, 10, 'MOVEMENT_TYPE_FACE_UP', '3'),
            'LOCALID_GARDENSHADE_GYM_ASHLEY': (16, 19, 'MOVEMENT_TYPE_FACE_RIGHT', '2'),
            'LOCALID_GARDENSHADE_GYM_ROSA': (1, 4, 'MOVEMENT_TYPE_FACE_DOWN', '3'),
            'LOCALID_GARDENSHADE_GYM_DARIUS': (13, 19, 'MOVEMENT_TYPE_FACE_UP', '3')}

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
VLJ = next(l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == 'LAYOUT_FORTREE_CITY_GYM')
VW, VH = VLJ['width'], VLJ['height']
V = grid(open(VLJ['blockdata_filepath'], 'rb').read(), VW, VH)

floor = set()
for i, j in HSEG:
    for x in range(PX[i], PX[i + 1] + 1): floor.add((x, PY[j]))
for i, j in VSEG:
    for y in range(PY[j], PY[j + 1] + 1): floor.add((PX[i], y))
for y in range(17, 19): floor.add((10, y))                 # down to the hall
STAGE = (13, 0, 17, 3, -5)                                  # vanilla box, x shift
HALL = (13, 20, 18, 24, -6)
stamped = {}
for x0, y0, x1, y1, dx in (STAGE, HALL):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            stamped[(x + dx, y)] = V[y][x]
            if V[y][x][1] == 0: floor.add((x + dx, y))
            else: floor.discard((x + dx, y))

NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 2]
def key(solid, w, h, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < w and 0 <= yy < h) or solid(xx, yy): k |= 1 << i
    return (solid(x, y), k)
vsolid = lambda x, y: V[y][x][1] != 0
RULES = defaultdict(Counter)
for y in range(2, VH):
    for x in range(VW):
        if (13 <= x <= 17 and y <= 3) or (13 <= x <= 18 and y >= 19): continue
        RULES[key(vsolid, VW, VH, x, y)][V[y][x]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min((kk for kk in RULES if kk[0] == k[0]), key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk[1] ^ k[1]) >> i & 1))
    return RULES[best].most_common(1)[0][0]
nsolid = lambda x, y: (x, y) not in floor
g = [[raw(pick(key(nsolid, W, H, x, y))) for x in range(W)] for y in range(H)]
for x in range(W): g[0][x], g[1][x] = cell(0x20F, 1, 0), cell(0x20E, 1, 0)
for (x, y), c in stamped.items(): g[y][x] = raw(c)

# ---- check on the finished layout
people = ({(t[0], t[1]) for t in TRAINERS.values()} if not os.environ.get('ASHEN_SPOTS') else set()) | {FERN, GUIDE}
def blocked(x, y): return not (0 <= x < W and 0 <= y < H) or (g[y][x] >> 10 & 3) != 0 or (x, y) in people
SH = {n: i for i, n in enumerate(rotgate.SHAPES)}
gates = [(x, y, SH[s], o) for x, y, s, o in GATES]
start, goals = (DOOR[0][0], DOOR[0][1] - 1), {(FERN[0], FERN[1] + 1)}
seen, bad = rotgate.softlocks(gates, blocked, start, goals)
par, hit = rotgate.solve(gates, blocked, start, goals)
assert hit and not bad, ('route', bool(hit), 'soft-locks', len(bad))
r = rotgate.route(par, hit)
par0, hit0 = rotgate.solve([], blocked, start, goals)
print('route %d steps (%d without gates), %d gate turns, %d states, no soft-locks'
      % (len(r) - 1, len(rotgate.route(par0, hit0)) - 1, sum(1 for a, b in zip(r, r[1:]) if a[2] != b[2]), len(seen)))
D = {(1, 0): 'R', (-1, 0): 'L', (0, 1): 'D', (0, -1): 'U'}
out = []
for a, b in zip(r, r[1:]):
    d = D[(b[0] - a[0], b[1] - a[1])]
    if out and out[-1][0] == d: out[-1][1] += 1
    else: out.append([d, 1])
print('walk ' + ','.join('%s%d' % (d, n) for d, n in out), 'from', start)
if os.environ.get('ASHEN_SPOTS'):        # dead ends whose line of sight (3) crosses the route: trainer spots
    rc = {(a[0], a[1]) for a in r}
    for y in range(H):
        for x in range(W):
            if blocked(x, y): continue
            nb = [(dx, dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not blocked(x + dx, y + dy)]
            if len(nb) == 1 and (x, y) not in rc:
                dx, dy = nb[0]
                hits = [k for k in range(1, 4) if (x + dx * k, y + dy * k) in rc]
                print('spot', (x, y), nb[0], hits)
xy = {(s[0], s[1]) for s in seen}
for nm, (x, y, mv, sight) in TRAINERS.items():
    assert any((x + dx, y + dy) in xy for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), nm

# ---- write
d = 'data/layouts/GardenshadeGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in g for v in row]))
open(d + '/border.bin', 'wb').write(open(VLJ['border_filepath'], 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_GARDENSHADE_GYM', 'name': 'GardenshadeGym_Layout', 'width': W, 'height': H,
     'primary_tileset': VLJ['primary_tileset'], 'secondary_tileset': VLJ['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
ORIENT = ['GATE_ORIENTATION_0', 'GATE_ORIENTATION_90', 'GATE_ORIENTATION_180', 'GATE_ORIENTATION_270']
open('src/data/ashen_gardenshade_gates.h', 'w').write(
    '// Ashen Requiem: written by tools/ashen/gen_gym_gardenshade.py (Fern\'s hedge maze). Do not edit.\n'
    'static const struct RotatingGatePuzzle sAshenGardenshadeGates[] =\n{\n%s};\n'
    % ''.join('    {%2d, %2d, GATE_SHAPE_%s, %s},\n' % (x, y, s, ORIENT[o]) for x, y, s, o in GATES))
p = 'data/maps/Gardenshade_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
pos = dict(TRAINERS)
pos['LOCALID_GARDENSHADE_GYM_FERN'] = FERN + ('MOVEMENT_TYPE_FACE_DOWN', None)
pos['LOCALID_GARDENSHADE_GYM_GUIDE'] = GUIDE + ('MOVEMENT_TYPE_FACE_RIGHT', None)
for o in m['object_events']:
    if o['local_id'] in pos:
        x, y, mv, sight = pos[o['local_id']]; o['x'], o['y'], o['movement_type'] = x, y, mv
        if sight: o['trainer_sight_or_berry_tree_id'] = sight
for w, (x, y) in zip(m['warp_events'], DOOR): w['x'], w['y'] = x, y
for b, (x, y) in zip(m['bg_events'], STATUE_SIGNS): b['x'], b['y'] = x, y
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
print('ok')
