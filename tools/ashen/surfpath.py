"""surfpath.py MAP sx sy tx ty -> 'walk' command over surfable water (for testing the Raft/Rebreather in ashen_test.lua)."""
import sys
from collections import deque
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
name, sx, sy, tx, ty = sys.argv[1], *map(int, sys.argv[2:6])
L, beh = cr.layout(cr.map_json(name)['layout'])
W, H = L.W, L.H
ok = lambda x, y: 0 <= x < W and 0 <= y < H and not L.get(x, y)[1] and any(w in beh[(x, y)] for w in cr.SURF)
D = {'R': (1, 0), 'L': (-1, 0), 'D': (0, 1), 'U': (0, -1)}
prev = {(sx, sy): None}; q = deque([(sx, sy)])
while q:
    c = q.popleft()
    if c == (tx, ty): break
    for d, (dx, dy) in D.items():
        n = (c[0] + dx, c[1] + dy)
        if n not in prev and ok(*n): prev[n] = (c, d); q.append(n)
if (tx, ty) not in prev: sys.exit('no path')
st = []; c = (tx, ty)
while prev[c]: c, d = prev[c]; st.append(d)
st.reverse(); out = []
for s in st:
    if out and out[-1][0] == s: out[-1][1] += 1
    else: out.append([s, 1])
print('walk ' + ','.join(f'{s}{n}' for s, n in out))
