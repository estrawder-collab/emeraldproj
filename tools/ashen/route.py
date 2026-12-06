"""route.py MAP sx sy tx ty [extra blocked x,y ...] -> BizHawk press commands (walking, 16 frames/tile)"""
import json, struct, sys
from collections import deque
import os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
name, sx, sy, tx, ty = sys.argv[1], *map(int, sys.argv[2:6])
m = json.load(open(f'{REPO}/data/maps/{name}/map.json'))
L = {l['id']: l for l in json.load(open(f'{REPO}/data/layouts/layouts.json'))['layouts'] if 'id' in l}[m['layout']]
W, H = L['width'], L['height']
a = struct.unpack('<%dH' % (W * H), open(f"{REPO}/{L['blockdata_filepath']}", 'rb').read()[:W*H*2])
occ = {(o['x'], o['y']) for o in m['object_events']}
for s in sys.argv[6:]:
    x, y = map(int, s.split(',')); occ.add((x, y))
occ.discard((tx, ty))
ok = lambda x, y: 0 <= x < W and 0 <= y < H and (a[y*W+x] >> 10) & 3 == 0 and a[y*W+x] >> 12 == 3 and (x, y) not in occ
prev = {(sx, sy): None}; q = deque([(sx, sy)])
D = {(1,0):'Right', (-1,0):'Left', (0,1):'Down', (0,-1):'Up'}
while q:
    c = q.popleft()
    if c == (tx, ty): break
    for d in D:
        n = (c[0]+d[0], c[1]+d[1])
        if n not in prev and (ok(*n) or n == (tx, ty)):
            prev[n] = (c, d); q.append(n)
if (tx, ty) not in prev: sys.exit('no path')
steps = []; c = (tx, ty)
while prev[c]: c, d = prev[c][0], prev[c][1]; steps.append(D[d])
steps.reverse()
out = []
for s in steps:
    if out and out[-1][0] == s: out[-1][1] += 1
    else: out.append([s, 1])
for s, n in out: print(f'press {s} {n*16+2}')
