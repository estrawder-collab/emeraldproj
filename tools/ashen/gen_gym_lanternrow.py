"""Vesper's lantern gym (Lanternrow), redrawn (gym redesign). Run from repo root. Re-runnable.

Old: Mossdeep gym as-is. New: own LAYOUT_LANTERNROW_GYM 28x36 in the Mossdeep gym art, walls and floor shading by an
autotiler whose rules are read from vanilla Mossdeep gym (solid vs floor, 8 neighbours + 2 above/below). Vesper's dais
(vanilla x 21-25 rows 4-8, with the badge emblem) is stamped in place.

Rooms joined only by teleport pads (MB_MOSSDEEP_GYM_WARP warp pairs). Four statue loops (2x2 colour arrow loops, two
statues each, moved one step round the loop by that colour's floor switch; rotating_tile_puzzle.c) each guard a
one-wide passage that runs through one row/column of the loop, so a passage is open in one phase of four:
  hall -> pad -> west wing of the long hall: PURPLE switch (5,24) x2 opens the purple loop (8-9,22-23) -> middle ->
  pad -> library: YELLOW switch x1 opens the yellow loop on the long hall (17-18,22-23) -> back by pad -> east wing ->
  pad -> observatory south: GREEN switch x2 opens the green loop (22-23,15-16, passage down its west column) -> north:
  RED switch x3 opens the red loop in the library (11-12,13-14) -> back by pads to the library -> its east end -> pad
  -> Vesper. A second purple switch in the library lets you fix the purple loop from the far side.
Checked here by a search over (position, presses of each colour mod 4): Vesper reachable, no soft-lock state.
"""
import json, os, re, struct, sys
from collections import Counter, defaultdict, deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

W, H = 28, 36
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
VL = next(l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == 'LAYOUT_MOSSDEEP_CITY_GYM')
VW, VH = VL['width'], VL['height']
V = grid(open(VL['blockdata_filepath'], 'rb').read(), VW, VH)

# ---- floor plan
floor = set()
def rect(x0, y0, x1, y1, on=True):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            (floor.add if on else floor.discard)((x, y))
rect(9, 30, 18, 35)                       # entrance hall
rect(2, 22, 25, 25)                       # long hall
rect(8, 22, 9, 25, False); rect(17, 22, 18, 25, False)    # walls across it (purple / yellow loops in rows 22-23)
rect(2, 12, 17, 15)                       # library
rect(11, 12, 12, 15, False)                               # wall across it (the red loop goes in rows 13-14)
rect(19, 13, 26, 18)                      # observatory
rect(19, 15, 26, 16, False)                               # wall across it (the green loop goes in rows 15-16)
rect(19, 8, 26, 9)                        # Vesper's hall (dais stamped above)
STAMP = (21, 4, 25, 8)                    # vanilla dais block, same coords
for y in range(STAMP[1], STAMP[3] + 1):
    for x in range(STAMP[0], STAMP[2] + 1):
        if V[y][x][1] == 0: floor.add((x, y))
        else: floor.discard((x, y))
# loops: (x, y) top-left, colour row, passage ('h' = through the top row, 'v' = down the west column), start phase
COLOURS = {'yellow': 0x250, 'blue': 0x258, 'green': 0x260, 'purple': 0x268, 'red': 0x270}
LOOPS = [((8, 22), 'purple', 'h', 3), ((17, 22), 'yellow', 'h', 0), ((11, 13), 'red', 'h', 2), ((22, 15), 'green', 'v', 0)]
CYCLE = [(0, 0), (0, 1), (1, 1), (1, 0)]                  # TL -> BL -> BR -> TR (arrows down, right, up, left)
ARROW = {(0, 0): 1, (0, 1): 0, (1, 1): 3, (1, 0): 2}      # offset in the colour row: 0 R, 1 D, 2 L, 3 U
BLOCKS = []                               # one-cell orange blocks (vanilla 0x214) beside the loops
for (lx, ly), _, pas, _ in LOOPS:
    rect(lx, ly, lx + 1, ly + 1)
    # the passage meets the loop one wide: 'h' enters the top-left from the west and leaves the top-right to the east,
    # 'v' enters the top-left from the north and leaves the bottom-left to the south
    for bx, by in ((lx - 1, ly + 1), (lx + 2, ly + 1)) if pas == 'h' else ((lx + 1, ly - 1), (lx + 1, ly + 2)):
        rect(bx, by, bx, by, False); BLOCKS.append((bx, by))
SWITCHES = [((5, 24), 'purple'), ((4, 13), 'purple'), ((7, 14), 'yellow'), ((20, 18), 'green'), ((25, 13), 'red')]
PADS = [((13, 30), (3, 24)), ((13, 24), (3, 14)), ((24, 24), (20, 17)), ((16, 13), (20, 9))]   # pairs
DOOR = [(13, 35), (14, 35)]
STATUES = [((10, 33), (10, 34)), ((17, 33), (17, 34))]  # (top, bottom: sign)
VESPER, APPRENTICE = (23, 7), (24, 7)
RETURN_PAD = (21, 6)                                     # WarpToEntrance trigger (the dais stamp's pad, as vanilla)
ENTRANCE = (13, 33)
TRAINERS = [  # (x, y, facing, sight) in map.json order of the trainer objects
    (11, 31, 'MOVEMENT_TYPE_FACE_RIGHT', 1), (4, 22, 'MOVEMENT_TYPE_FACE_DOWN', 1), (13, 22, 'MOVEMENT_TYPE_FACE_DOWN', 1),
    (21, 23, 'MOVEMENT_TYPE_FACE_LEFT', 2), (6, 12, 'MOVEMENT_TYPE_FACE_DOWN', 1), (9, 15, 'MOVEMENT_TYPE_FACE_UP', 1),
    (15, 15, 'MOVEMENT_TYPE_FACE_UP', 1), (25, 18, 'MOVEMENT_TYPE_FACE_LEFT', 2), (21, 13, 'MOVEMENT_TYPE_FACE_RIGHT', 2),
    (16, 31, 'MOVEMENT_TYPE_FACE_LEFT', 1), (24, 22, 'MOVEMENT_TYPE_FACE_DOWN', 1), (19, 8, 'MOVEMENT_TYPE_FACE_RIGHT', 1)]

# ---- autotiler from vanilla
SPECIAL = set(range(0x250, 0x278)) | {0x210, 0x211, 0x212, 0x213, 0x225, 0x204, 0x20C, 0x21C, 0x214, 0x006, 0x007} \
    | set(range(0x218, 0x224)) | {0x228, 0x229}
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 2]
def key(solid, w, h, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < w and 0 <= yy < h) or solid(xx, yy): k |= 1 << i
    return (solid(x, y), k)
vsolid = lambda x, y: V[y][x][1] != 0 and V[y][x][0] not in (0x204, 0x20C, 0x21C, 0x214)
RULES = defaultdict(Counter)
for y in range(VH):
    for x in range(VW):
        if V[y][x][0] in SPECIAL: continue
        RULES[key(vsolid, VW, VH, x, y)][V[y][x]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min((kk for kk in RULES if kk[0] == k[0]), key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk[1] ^ k[1]) >> i & 1))
    return RULES[best].most_common(1)[0][0]
nsolid = lambda x, y: (x, y) not in floor
g = [[raw(pick(key(nsolid, W, H, x, y))) for x in range(W)] for y in range(H)]
for y in range(STAMP[1], STAMP[3] + 1):
    for x in range(STAMP[0], STAMP[2] + 1): g[y][x] = raw(V[y][x])
PADMAP = {0x209: 0x210, 0x201: 0x212, 0x202: 0x213}
for a, b in PADS:
    for x, y in (a, b): g[y][x] = cell(PADMAP.get(g[y][x] & 0x3FF, 0x211))
for (lx, ly), col, _, _ in LOOPS:
    for (dx, dy), off in ARROW.items(): g[ly + dy][lx + dx] = cell(COLOURS[col] + off)
for (x, y), col in SWITCHES: g[y][x] = cell(COLOURS[col] + 4)
for x, y in DOOR: g[y][x] = cell(0x006 if x == DOOR[0][0] else 0x007)
for (tx, ty), (bx, by) in STATUES: g[ty][tx], g[by][bx] = cell(0x204, 0, 0), cell(0x20C, 1, 0)
for x, y in BLOCKS: g[y][x] = cell(0x214, 1, 0)

# ---- stone lanterns (polish): new art drawn into gTileset_MossdeepGym (reset from git first, so re-runs are clean), one
# metatile per floor piece they stand on. Corners and wall sides only; the search below re-checks the puzzle with them.
LANTERNS = [(9, 30), (18, 30), (2, 22), (2, 25), (10, 25), (16, 25), (25, 25), (2, 12), (17, 15), (19, 13), (26, 13),
            (26, 9), (19, 18)]
import subprocess
subprocess.run(['git', 'checkout', 'HEAD', '--', 'data/tilesets/secondary/mossdeep_gym'], check=True)
from tsedit import TilesetEditor
ART = ['.......kk.......',
       '......khhk......',
       '....kkhllhkk....',
       '..kkhhhhhhhhkk..',
       '.kllllllllllllk.',
       '..kdddddddddk...',
       '...kgkuyyukgk...',
       '...kgkyYYykgk...',
       '...kgkyYYykgk...',
       '...kgkuyyukgk...',
       '..kllllllllllk..',
       '...kkdggggdkk...',
       '.....kggggk.....',
       '.....kgllgk.....',
       '...kllllllllk...',
       '...kddddddddk...']
CI = {'.': 0, 'k': 1, 'd': 5, 'g': 9, 'l': 10, 'w': 11, 'h': 12, 'u': 13, 'y': 14, 'Y': 15}
ART = [[CI[c] for c in r.ljust(16, '.')[:16]] for r in ART]
ed = TilesetEditor('gTileset_Building', 'gTileset_MossdeepGym')
lantern_mt = {}
for x, y in LANTERNS:
    base = g[y][x] & 0x3FF
    assert not (g[y][x] >> 10 & 3), ('lantern on a solid cell', x, y)
    if base not in lantern_mt:
        bottom = ed.meta(base)[:4]
        lantern_mt[base] = ed.new_metatile(bottom + ed.put_layer(ART, [6, 6, 6, 6]), 1 << 12)   # COVERED, no behaviour
    g[y][x] = cell(lantern_mt[base], 1, 0)
ed.save()

# ---- check: BFS over (x, y, presses of each colour mod 4)
COLS = sorted({c for _, c in SWITCHES})
def statues(ph):
    out = set()
    for (lx, ly), col, _, p0 in LOOPS:
        p = (p0 + ph[COLS.index(col)]) % 4
        for k in (p, p + 1): out.add((lx + CYCLE[k % 4][0], ly + CYCLE[k % 4][1]))
    return out
SOLIDMT = lambda x, y: g[y][x] >> 10 & 3
pairs = {}
for a, b in PADS: pairs[a] = b; pairs[b] = a
people = {(t[0], t[1]) for t in TRAINERS} | {VESPER, APPRENTICE}
sw = {p: c for p, c in SWITCHES}
def nexts(s):
    x, y, ph = s; st = statues(ph)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if not (0 <= nx < W and 0 <= ny < H) or SOLIDMT(nx, ny) or (nx, ny) in st or (nx, ny) in people: continue
        nph = ph
        if (nx, ny) in sw:
            i = COLS.index(sw[(nx, ny)]); nph = ph[:i] + ((ph[i] + 1) % 4,) + ph[i + 1:]
        yield (nx, ny, nph)
        if (nx, ny) in pairs: yield pairs[(nx, ny)] + (nph,)
start = (ENTRANCE[0], ENTRANCE[1], (0,) * len(COLS)); goal = (VESPER[0], VESPER[1] + 1)
seen = {start: None}; q = deque([start]); edges = {}
while q:
    s = q.popleft(); out = list(nexts(s)); edges[s] = out
    for t in out:
        if t not in seen: seen[t] = s; q.append(t)
hits = [s for s in seen if s[:2] == goal]
assert hits, 'Vesper unreachable'
rev = defaultdict(list)
for s, out in edges.items():
    for t in out: rev[t].append(s)
good = set(hits); q = deque(hits)
while q:
    t = q.popleft()
    for s in rev[t]:
        if s not in good: good.add(s); q.append(s)
bad = [s for s in seen if s not in good]
best = min(hits, key=lambda s: 0)
# shortest route length
dist = {start: 0}; par = {start: None}; q = deque([start]); end = None
while q:
    s = q.popleft()
    if s[:2] == goal: end = s; break
    for t in edges[s]:
        if t not in dist: dist[t] = dist[s] + 1; par[t] = s; q.append(t)
print('states %d, soft-locks %d, route %d steps, presses %s' % (len(seen), len(bad), dist[end], end[2]))
path = []; s = end
while s: path.append(s); s = par[s]
path.reverse()
legs = [[]]
for a_, b_ in zip(path, path[1:]):
    dx, dy = b_[0] - a_[0], b_[1] - a_[1]
    if abs(dx) + abs(dy) != 1: legs.append([]); continue      # a pad
    legs[-1].append({(1, 0): 'R', (-1, 0): 'L', (0, 1): 'D', (0, -1): 'U'}[(dx, dy)])
def rl(l):
    out = []
    for d in l:
        if out and out[-1][0] == d: out[-1][1] += 1
        else: out.append([d, 1])
    return ','.join('%s%d' % (d, n) for d, n in out)
print('route legs (pads between):', ' | '.join(rl(l) for l in legs))
if os.environ.get('ASHEN_ROUTE'):        # for the headless walk: the route with the pads it steps on
    json.dump({'path': [list(p_[:2]) for p_ in path], 'pairs': [[list(a_), list(b_)] for a_, b_ in PADS],
               'switches': [list(p_) for p_, _ in SWITCHES]}, open(os.environ['ASHEN_ROUTE'], 'w'))
assert not bad, bad[:5]
reach = {s[:2] for s in seen}
FACE = {'MOVEMENT_TYPE_FACE_RIGHT': (1, 0), 'MOVEMENT_TYPE_FACE_LEFT': (-1, 0), 'MOVEMENT_TYPE_FACE_UP': (0, -1),
        'MOVEMENT_TYPE_FACE_DOWN': (0, 1)}
for tx, ty, mv, sight in TRAINERS:
    dx, dy = FACE[mv]
    for k in range(1, sight + 1): assert (tx + dx * k, ty + dy * k) not in LANTERNS, ('lantern blocks sight', tx, ty)
for t in TRAINERS:
    assert any((t[0] + dx, t[1] + dy) in reach for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), ('trainer', t)

# ---- write layout
d = 'data/layouts/LanternrowGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open(VL['border_filepath'], 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_LANTERNROW_GYM', 'name': 'LanternrowGym_Layout', 'width': W, 'height': H,
     'primary_tileset': VL['primary_tileset'], 'secondary_tileset': VL['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---- map.json
p = 'data/maps/Lanternrow_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
objs = m['object_events']
statue_tmpl = next(o for o in objs if o['graphics_id'] == 'OBJ_EVENT_GFX_TRICK_HOUSE_STATUE')
trainers = [o for o in objs if o['trainer_type'] == 'TRAINER_TYPE_NORMAL']
others = [o for o in objs if o['graphics_id'] != 'OBJ_EVENT_GFX_TRICK_HOUSE_STATUE' and o['trainer_type'] != 'TRAINER_TYPE_NORMAL']
assert len(trainers) == len(TRAINERS)
for o, (x, y, mv, sight) in zip(trainers, TRAINERS):
    o['x'], o['y'], o['movement_type'], o['trainer_sight_or_berry_tree_id'] = x, y, mv, str(sight)
for o in others:
    if o.get('local_id') == 'LOCALID_LANTERN_GYM_VESPER': o['x'], o['y'] = VESPER
    elif o.get('local_id') == 'LOCALID_LANTERN_GYM_APPRENTICE': o['x'], o['y'] = APPRENTICE
    elif o['graphics_id'] == 'OBJ_EVENT_GFX_MAN_2': o['x'], o['y'] = 15, 34          # the guide, by the door
statues_out = []
for (lx, ly), col, _, p0 in LOOPS:
    for k in (p0, p0 + 1):
        s = dict(statue_tmpl); s['x'], s['y'] = lx + CYCLE[k % 4][0], ly + CYCLE[k % 4][1]; statues_out.append(s)
m['object_events'] = others[:1] + trainers + others[1:] + statues_out
warps = [{'x': x, 'y': y, 'elevation': 3, 'dest_map': 'MAP_LANTERNROW', 'dest_warp_id': '0'} for x, y in DOOR]
for a, b in PADS:
    i = len(warps)
    warps.append({'x': a[0], 'y': a[1], 'elevation': 0, 'dest_map': 'MAP_LANTERNROW_GYM', 'dest_warp_id': str(i + 1)})
    warps.append({'x': b[0], 'y': b[1], 'elevation': 0, 'dest_map': 'MAP_LANTERNROW_GYM', 'dest_warp_id': str(i)})
m['warp_events'] = warps
for b, ((tx, ty), (bx, by)) in zip(m['bg_events'], STATUES): b['x'], b['y'] = bx, by
SCR = {c: 'Lanternrow_Gym_EventScript_%sFloorSwitch' % c.capitalize() for c in COLOURS}
tmpl = dict(m['coord_events'][0])
ce = []
for (x, y), col in SWITCHES:
    c = dict(tmpl); c['x'], c['y'], c['script'] = x, y, SCR[col]; ce.append(c)
c = dict(tmpl); c['x'], c['y'], c['script'] = RETURN_PAD[0], RETURN_PAD[1], 'Lanternrow_Gym_EventScript_WarpToEntrance'; ce.append(c)
m['coord_events'] = ce
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
sp = 'data/maps/Lanternrow_Gym/scripts.inc'; s = open(sp).read()
s = re.sub(r'warpmossdeepgym MAP_LANTERNROW_GYM, \d+, \d+', 'warpmossdeepgym MAP_LANTERNROW_GYM, %d, %d' % ENTRANCE, s)
s = s.replace('Mossdeep gym layout. Colored floor switches rotate the statues',
              'own floor plan (tools/ashen/gen_gym_lanternrow.py). Colored floor switches move the statues')
open(sp, 'w').write(s)
cp = 'data/maps/CoreMemory/scripts.inc'; c = open(cp).read()
c = re.sub(r'warpsilent MAP_LANTERNROW_GYM, \d+, \d+', 'warpsilent MAP_LANTERNROW_GYM, %d, %d' % (VESPER[0], VESPER[1] + 1), c)
open(cp, 'w').write(c)
print('ok')
