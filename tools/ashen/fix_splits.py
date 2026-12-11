"""fix_splits.py MAP [REF] — reopen a route that blast scars (gen_scars.py) cut in two.
check_reach.py reports SPLIT when one connection edge can't be walked to from another. This finds the fewest
scar cells (solid now, walkable at REF, default d425e1a4~1 = before the art pass) on a route between the two
edges, and puts back the whole scar piece around each (its 4-connected cluster of such cells) as it was at REF."""
import json, struct, subprocess, sys
from collections import deque
sys.path.insert(0, 'tools/ashen')
import check_reach as cr

name = sys.argv[1]
ref = sys.argv[2] if len(sys.argv) > 2 else 'd425e1a4~1'
j = cr.map_json(name)
L = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}[j['layout']]
path, W, H = L['blockdata_filepath'], L['width'], L['height']
cur = list(struct.unpack('<%dH' % (W * H), open(path, 'rb').read()[:W * H * 2]))
old = struct.unpack('<%dH' % (W * H), subprocess.run(['git', 'show', f'{ref}:{path}'], capture_output=True, check=True).stdout[:W * H * 2])
cand = {(i % W, i // W) for i in range(W * H) if (cur[i] >> 10) & 3 and not (old[i] >> 10) & 3}
print(len(cand), 'scar cells that were walkable at', ref)

for it in range(10):
    cr._layouts.clear(); cr._maps.clear()
    trap, unreached, pockets = cr.check(name)
    if not cr.check.splits:
        print('no splits left'); break
    a, b = cr.check.splits[0]
    print('split', a, '->', b)
    # 0-1 BFS on xy: walkable cells cost 0, candidate scar cells cost 1 (elevation ignored: scars sit on flat ground)
    Lc, beh = cr.layout(j['layout'])
    def free(x, y): return not Lc.get(x, y)[1] and not (Lc.get(x, y)[2] == 1 and any(w in beh[(x, y)] for w in cr.SURF))
    edge = {'up': lambda x, y: y == 0, 'down': lambda x, y: y == H - 1, 'left': lambda x, y: x == 0, 'right': lambda x, y: x == W - 1}
    starts = [(x, y) for y in range(H) for x in range(W) if edge[a](x, y) and free(x, y)]
    dist = {s: 0 for s in starts}; prev = {s: None for s in starts}; dq = deque(starts); goal = None
    while dq:
        c = dq.popleft()
        if edge[b](*c) and free(*c): goal = c; break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + dx, c[1] + dy)
            if not (0 <= n[0] < W and 0 <= n[1] < H): continue
            w = 0 if free(*n) else (1 if n in cand else None)
            if w is None: continue
            if n not in dist or dist[c] + w < dist[n]:
                dist[n] = dist[c] + w; prev[n] = c
                (dq.appendleft if w == 0 else dq.append)(n)
    if not goal: sys.exit('no route even through scars')
    need = set(); c = goal
    while c:
        if c in cand: need.add(c)
        c = prev[c]
    if not need: sys.exit('split is not caused by scars (elevation/ledges?)')
    fix = set(); q = deque(need)
    while q:
        c = q.popleft()
        if c in fix: continue
        fix.add(c)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + dx, c[1] + dy)
            if n in cand and n not in fix: q.append(n)
    for (x, y) in sorted(fix):
        cur[y * W + x] = old[y * W + x]
    print('restored', sorted(fix))
    open(path, 'wb').write(struct.pack('<%dH' % len(cur), *cur))
