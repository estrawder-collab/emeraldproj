"""walkpath.py MAP sx sy tx ty [adj] [surf] [x,y ...] -> 'walk ...' for ashen_test.lua (same rules as tools/ashen/path.py)."""
import json, os, sys
from collections import deque
D = {'R': (1, 0), 'L': (-1, 0), 'D': (0, 1), 'U': (0, -1)}
JD = {'E': 'R', 'W': 'L', 'N': 'U', 'S': 'D'}
args = sys.argv[1:]
adj = 'adj' in args; surf = 'surf' in args
args = [a for a in args if a not in ('adj', 'surf')]
name, sx, sy, tx, ty = args[0], *map(int, args[1:5])
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'walk.json')))[name]
W, H, C = M['W'], M['H'], M['cells']
occ = {(x, y) for x, y, g in M['objs'] if not any(p in g for p in ('ITEM_BALL', 'BERRY_TREE', 'CUTTABLE_TREE'))}
for a in args[5:]:
    if a.startswith('!'):
        x, y = map(int, a[1:].split(',')); occ.discard((x, y))   # an object that has moved away
    else:
        x, y = map(int, a.split(',')); occ.add((x, y))
if not adj: occ.discard((tx, ty))
warps = {tuple(w) for w in M['warps']}
def cell(x, y):
    c = C[y][x]; return int(c[0]), int(c[1], 16), c[2]
def water(x, y):
    col, e, k = cell(x, y); return k in '~DF' and (e == 1 or surf)
def step(x, y, z, d):
    dx, dy = D[d]; nx, ny = x + dx, y + dy
    if not (0 <= nx < W and 0 <= ny < H): return None
    col, e, k = cell(nx, ny)
    if surf:
        if (nx, ny) == (tx, ty) and not adj: return (nx, ny, z)
        if col or k not in '~D' or (nx, ny) in occ: return None
        return (nx, ny, z)
    if k in 'EWNS':
        if JD[k] != d: return None
        nx, ny = nx + dx, ny + dy
        if not (0 <= nx < W and 0 <= ny < H): return None
        col, e, k = cell(nx, ny)
        if col or water(nx, ny) or (nx, ny) in occ: return None
        return (nx, ny, z if e == 15 else e, 'J')
    if (nx, ny) == (tx, ty) and not adj: return (nx, ny, z if e in (0, 15) else e)
    if col or water(nx, ny) or (nx, ny) in occ: return None
    if not (e in (0, 15) or z == 0 or e == z): return None
    return (nx, ny, z if e == 15 else e)
start = (sx, sy, cell(sx, sy)[1])
prev = {start: None}; q = deque([start]); goal = None
while q:
    c = q.popleft()
    if (adj and abs(c[0] - tx) + abs(c[1] - ty) == 1) or (not adj and c[:2] == (tx, ty)):
        goal = c; break
    for d in D:
        n = step(*c[:3], d)
        if n:
            key = n[:3]
            if key not in prev: prev[key] = (c[:3], d, len(n) == 4); q.append(key)
if not goal: sys.exit('no path')
steps = []; c = goal[:3]
while prev[c]:
    p, d, j = prev[c]; steps.append(d)
    if j: steps.append(d)
    c = p
steps.reverse(); out = []
for s in steps:
    if out and out[-1][0] == s: out[-1][1] += 1
    else: out.append([s, 1])
face = ''
if adj: face = ' F' + {v: k for k, v in D.items()}[(tx - goal[0], ty - goal[1])]
print('walk ' + (','.join(f'{s}{n}' for s, n in out) or 'U0') + face)
