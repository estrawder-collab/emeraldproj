#!/usr/bin/env python3
"""raftgo.py MAP TX TY [adj] — like go.sh, but the route may cross water on the RAFT (device side, next to run.sh and
walk.json). Each round: read where the player is and which NPCs are loaded, plan a route mixing walking and rafting,
run its first leg (a walk, or boarding: face the water, A, YES, dismiss), and replan. Battles and scripts that interrupt
are cleared with advw; a tile that turns out blocked is avoided next round."""
import json, os, re, subprocess, sys
from collections import deque

H = os.path.dirname(os.path.abspath(__file__))
D = {'R': (1, 0), 'L': (-1, 0), 'D': (0, 1), 'U': (0, -1)}
KEY = {'U': 'Up', 'D': 'Down', 'L': 'Left', 'R': 'Right'}
JD = {'E': 'R', 'W': 'L', 'N': 'U', 'S': 'D'}

def run(cmds, wait=160):
    env = dict(os.environ, WAIT=str(wait))
    return subprocess.run([os.path.join(H, 'run.sh')], input='\n'.join(cmds) + '\n', capture_output=True, text=True,
                          env=env).stdout

args = sys.argv[1:]
adj = 'adj' in args; args = [a for a in args if a != 'adj']
name, tx, ty = args[0], int(args[1]), int(args[2])
M = json.load(open(os.path.join(H, 'walk.json')))[name]
W, Hh, C = M['W'], M['H'], M['cells']
def cell(x, y): c = C[y][x]; return int(c[0]), int(c[1], 16), c[2]
def water(x, y): col, e, k = cell(x, y); return k in '~D' and not col

def plan(sx, sy, occ):
    onwater = water(sx, sy)
    start = (sx, sy, 1 if onwater else cell(sx, sy)[1], onwater)
    prev = {start: None}; q = deque([start]); goal = None
    while q:
        c = q.popleft(); x, y, z, w = c
        if (adj and abs(x - tx) + abs(y - ty) == 1 and not w) or (not adj and (x, y) == (tx, ty)):
            goal = c; break
        for d, (dx, dy) in D.items():
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < Hh) or (nx, ny) in occ: continue
            col, e, k = cell(nx, ny)
            n = None; op = 'walk'
            if w:
                if water(nx, ny): n = (nx, ny, 1, True)
                elif not col and k not in 'EWNSF': n = (nx, ny, e, False)
            else:
                if water(nx, ny): n = (nx, ny, 1, True); op = 'board'
                elif k in 'EWNS':
                    if JD[k] != d: continue
                    jx, jy = nx + dx, ny + dy
                    if not (0 <= jx < W and 0 <= jy < Hh) or (jx, jy) in occ: continue
                    jc, je, jk = cell(jx, jy)
                    if jc or water(jx, jy): continue
                    n = (jx, jy, z if je == 15 else je, False); op = 'jump'
                elif not col and k != 'F' and (e in (0, 15) or z == 0 or e == z):
                    n = (nx, ny, z if e == 15 else e, False)
            if n and n not in prev:
                prev[n] = (c, d, op); q.append(n)
    if not goal: return None
    legs = []; c = goal
    while prev[c]:
        p, d, op = prev[c]; legs.append((d, op)); c = p
    legs.reverse()
    return legs, goal

blocked = set()
for rnd in range(60):
    wh = re.search(r'^where (\S+) (\d+) (\d+) (\w+) (\w+)', run(['where'], 20), re.M)
    if not wh: print('raftgo: no where'); sys.exit(5)
    cm, cx, cy, free, inb = wh.group(1), int(wh.group(2)), int(wh.group(3)), wh.group(4) == 'true', wh.group(5) == 'true'
    if inb or not free:
        out = run(['advw 1500']); print('advw:', ' '.join(l for l in out.splitlines() if l.startswith('adv'))); continue
    if cm != name: print('raftgo: on %s %d,%d (wanted %s)' % (cm, cx, cy, name)); sys.exit(2)
    objs = run(['objs'], 20)
    occ = {(int(a), int(b)) for loc, a, b in re.findall(r'local (\d+) cur (\d+),(\d+)', objs) if loc not in ('255', '254')}
    occ |= blocked
    occ.discard((tx, ty)) if not adj else None
    p = plan(cx, cy, occ)
    if not p: print('raftgo: no route from %d,%d' % (cx, cy)); sys.exit(3)
    legs, goal = p
    if not legs:
        if adj:
            f = [k for k, v in D.items() if v == (tx - cx, ty - cy)][0]
            run(['wait 16', 'press %s 3' % KEY[f], 'wait 16', 'press %s 3' % KEY[f], 'wait 8'])
            print('raftgo: there, facing', f)
        else:
            print('raftgo: there')
        sys.exit(0)
    d, op = legs[0]
    if op == 'board':
        out = run(['press %s 8' % KEY[d], 'wait 20', 'tap A 1', 'wait 50', 'tap A 1', 'wait 50', 'tap A 1', 'wait 90', 'where'])
        print('board', d, '->', ' '.join(l for l in out.splitlines() if l.startswith('where')))
        continue
    seg = []
    for dd, oo in legs:
        if oo == 'board': break
        n = 2 if oo == 'jump' else 1
        if seg and seg[-1][0] == dd: seg[-1][1] += n
        else: seg.append([dd, n])
    cmd = 'walk ' + ','.join('%s%d' % (a, b) for a, b in seg)
    out = run([cmd])
    r = next((l for l in out.splitlines() if l.startswith('walk')), '')
    print(cmd, '->', r)
    m = re.match(r'walk stopped at (\d+),(\d+) \(([UDLR])\d+\) blocked', r)
    if m:
        sx, sy, sd = int(m.group(1)), int(m.group(2)), m.group(3)
        blocked.add((sx + D[sd][0], sy + D[sd][1]))
    elif 'script' in r:
        out = run(['advw 1500']); print('advw:', ' '.join(l for l in out.splitlines() if l.startswith('adv')))
print('raftgo: gave up'); sys.exit(4)
