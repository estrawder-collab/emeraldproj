"""rotgate.py: the rotating-gate puzzle (src/rotating_gate.c) in Python, for checking gate mazes offline.

A gate (x, y, shape, orientation) pivots on the grid point at the top-left corner of cell (x, y); its arms lie on cell
edges. Walking across an edge that holds an arm pushes the gate round (clockwise or anticlockwise, as the tables say)
when the cells the arms sweep through have no map collision, otherwise the step is blocked. Orientation = clockwise
quarter turns. Shapes: L1-L4, T1-T4 (see the C enum). Only map collision stops a gate (not people).
"""
from collections import deque
N, E, S, Wd = 0, 1, 2, 3
SHAPES = ['L1', 'L2', 'L3', 'L4', 'T1', 'T2', 'T3', 'T4']
ARMS = [  # per shape: (N short, N long, E short, E long, S..., W...)
    (1, 0, 1, 0, 0, 0, 0, 0), (1, 1, 1, 0, 0, 0, 0, 0), (1, 0, 1, 1, 0, 0, 0, 0), (1, 1, 1, 1, 0, 0, 0, 0),
    (1, 0, 1, 0, 1, 0, 0, 0), (1, 1, 1, 0, 1, 0, 0, 0), (1, 0, 1, 1, 1, 0, 0, 0), (1, 0, 1, 0, 1, 1, 0, 0)]
CW, ACW, NONE = 2, 1, 0
def R(d, arm, long): return (d, arm, long)
_ = None
ROT = {
    N: [_, _, _, _, R(CW, Wd, 1), R(CW, Wd, 0), R(ACW, E, 0), R(ACW, E, 1), _, _, _, _, _, _, _, _],
    S: [_, _, _, _, _, _, _, _, R(ACW, Wd, 1), R(ACW, Wd, 0), R(CW, E, 0), R(CW, E, 1), _, _, _, _],
    Wd: [_, R(ACW, N, 1), _, _, _, R(ACW, N, 0), _, _, _, R(CW, S, 0), _, _, _, R(CW, S, 1), _, _],
    E: [_, _, R(CW, N, 1), _, _, _, R(CW, N, 0), _, _, _, R(ACW, S, 0), _, _, _, R(ACW, S, 1), _],
}
SWEEP = {CW: [(0, -1), (1, -2), (0, 0), (1, 0), (-1, 0), (-1, 1), (-1, -1), (-2, -1)],
         ACW: [(-1, -1), (-1, -2), (0, -1), (1, -1), (0, 0), (0, 1), (-1, 0), (-2, 0)]}
DIRS = {N: (0, -1), S: (0, 1), Wd: (-1, 0), E: (1, 0)}

def has_arm(shape, orient, arm, long):
    return ARMS[shape][((arm - orient) % 4) * 2 + long]

def can_rotate(gate, orient, rot, blocked):
    x, y, shape = gate[0], gate[1], gate[2]
    for i in range(4):
        for j in range(2):
            if ARMS[shape][2 * i + j]:
                dx, dy = SWEEP[rot][2 * ((orient + i) % 4) + j]
                if blocked(x + dx, y + dy): return False
    return True

def step(gates, orients, x, y, d, blocked):
    """Try to step from (x, y) in direction d. Returns (nx, ny, new_orients) or None if blocked."""
    nx, ny = x + DIRS[d][0], y + DIRS[d][1]
    if blocked(nx, ny): return None
    for i, g in enumerate(gates):
        gx, gy = g[0], g[1]
        if gx - 2 <= nx <= gx + 1 and gy - 2 <= ny <= gy + 1:
            info = ROT[d][(ny - gy + 2) * 4 + (nx - gx + 2)]
            if info is None: continue
            rot, arm, long = info
            if has_arm(g[2], orients[i], arm, long):
                if can_rotate(g, orients[i], rot, blocked):
                    o = list(orients); o[i] = (o[i] + (1 if rot == CW else -1)) % 4
                    return nx, ny, tuple(o)
                return None
    return nx, ny, orients

def solve(gates, blocked, start, goals, limit=3_000_000):
    """BFS over (x, y, orientations). blocked(x, y) = map collision or a person. Returns (seen, goal_state or None, par)."""
    s0 = (start[0], start[1], tuple(g[3] for g in gates))
    par = {s0: None}; q = deque([s0]); hit = None
    while q and len(par) < limit:
        s = q.popleft()
        if (s[0], s[1]) in goals: hit = s; break
        for d in (N, E, S, Wd):
            r = step(gates, s[2], s[0], s[1], d, blocked)
            if r and r not in par: par[r] = s; q.append(r)
    return par, hit

def softlocks(gates, blocked, start, goals, limit=3_000_000):
    """All reachable states, and those from which no goal can be reached."""
    s0 = (start[0], start[1], tuple(g[3] for g in gates))
    seen = {s0}; q = deque([s0]); edges = {}
    while q and len(seen) < limit:
        s = q.popleft(); out = []
        for d in (N, E, S, Wd):
            r = step(gates, s[2], s[0], s[1], d, blocked)
            if r: out.append(r)
            if r and r not in seen: seen.add(r); q.append(r)
        edges[s] = out
    rev = {}
    for s, out in edges.items():
        for t in out: rev.setdefault(t, []).append(s)
    good = {s for s in seen if (s[0], s[1]) in goals}; q = deque(good)
    while q:
        t = q.popleft()
        for s in rev.get(t, []):
            if s not in good: good.add(s); q.append(s)
    return seen, seen - good

def route(par, hit):
    p = []; s = hit
    while s: p.append(s); s = par[s]
    return p[::-1]
