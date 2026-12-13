"""path.py MAP sx sy tx ty [x,y blocked ...] [!x,y opened ...] [adj] -> 'walk' command for ashen_test.lua.
BFS with check_reach.py's rules (elevation, one-way ledges, doors, no water); object events count as blocked unless
they are the target. 'adj' as the last arg stops next to the target and faces it."""
import sys
from collections import deque
sys.path.insert(0, 'tools/ashen')
import check_reach as cr

args = sys.argv[1:]
adj = args[-1] == 'adj'
if adj: args = args[:-1]
name, sx, sy, tx, ty = args[0], *map(int, args[1:5])
j = cr.map_json(name)
L, beh = cr.layout(j['layout'])
W, H = L.W, L.H
occ = {(o['x'], o['y']) for o in j['object_events'] if not any(p in o['graphics_id'] for p in ('ITEM_BALL', 'BERRY_TREE', 'CUTTABLE_TREE'))}
opened = set()     # cells a script has opened (barriers, setmetatile): walkable at the walker's level
for s in args[5:]:
    if s.startswith('!'):
        c = tuple(map(int, s[1:].split(','))); opened.add(c); occ.discard(c)   # also: an object that isn't there
    else: x, y = map(int, s.split(',')); occ.add((x, y))
occ.discard((tx, ty)) if not adj else None
warps = {(w['x'], w['y']) for w in j.get('warp_events') or []}
D = {'R': (1, 0), 'L': (-1, 0), 'D': (0, 1), 'U': (0, -1)}

def water(x, y):
    return L.get(x, y)[2] == 1 and any(w in beh[(x, y)] for w in cr.SURF)

def step(x, y, z, d):
    dx, dy = D[d]
    nx, ny = x + dx, y + dy
    if not (0 <= nx < W and 0 <= ny < H): return None
    b = beh[(nx, ny)]
    jumped = False
    if b in cr.JUMP:
        if {'E': 'R', 'W': 'L', 'N': 'U', 'S': 'D'}[cr.JUMP[b]] != d: return None
        nx, ny = nx + dx, ny + dy
        if not (0 <= nx < W and 0 <= ny < H): return None
        jumped = True
    _, col, e = L.get(nx, ny)
    if (nx, ny) in opened: col, e = 0, 0
    if jumped:   # ShouldJumpLedge ignores elevation; the player takes the landing tile's level
        if col or water(nx, ny) or (nx, ny) in occ: return None
        return (nx, ny, z if e == 15 else e)
    if (nx, ny) == (tx, ty) and not adj: return (nx, ny, z if e in (0, 15) else e)
    if (nx, ny) in warps and (nx, ny) == (tx, ty): return (nx, ny, e)
    if col or water(nx, ny) or (nx, ny) in occ: return None
    if not (e in (0, 15) or z == 0 or e == z): return None
    return (nx, ny, z if e == 15 else e)

start = (sx, sy, L.get(sx, sy)[2])
prev = {start: None}; q = deque([start]); goal = None
while q:
    c = q.popleft()
    if (adj and abs(c[0] - tx) + abs(c[1] - ty) == 1) or (not adj and c[:2] == (tx, ty)):
        goal = c; break
    for d in D:
        n = step(*c, d)
        if n and n not in prev: prev[n] = (c, d); q.append(n)
if not goal: sys.exit('no path')
steps = []; c = goal
while prev[c]:
    p_, d = prev[c]
    steps.append(d)
    if abs(c[0] - p_[0]) + abs(c[1] - p_[1]) == 2: steps.append(d)   # a ledge jump moves the player two tiles
    c = p_
steps.reverse()
out = []
for s in steps:
    if out and out[-1][0] == s: out[-1][1] += 1
    else: out.append([s, 1])
face = ''
if adj:
    f = {v: k for k, v in D.items()}[(tx - goal[0], ty - goal[1])]
    face = ' F' + f
print('walk ' + ','.join(f'{s}{n}' for s, n in out) + face)
