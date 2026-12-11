#!/usr/bin/env python3
"""check_nadia_gym.py: trace the Rustline gym barrier puzzle (Mauville gym layout). Replicates MauvilleGymSetDefaultBarriers
(field_specials.c), which flips every beam/pole, and searches (x, y, barrier phase, last switch pressed): a switch only
flips the barriers when it is not the one already pressed. Reports whether Nadia is reachable from the door, the shortest
route, soft-lock states (in but no way to Nadia) and the trainers. Also checks the simulated flip against the
hand-written alternate-barrier list in Rustline_Gym/scripts.inc. Run from repo root."""
import sys, json, re
sys.path.insert(0, 'tools/ashen')
from collections import deque
from mapedit import Layout
lab = {k: int(v, 16) for k, v in re.findall(r'#define (METATILE_MauvilleGym_\w+)\s+(0x[0-9A-F]+)', open('include/constants/metatile_labels.h').read())}
M = lambda n: lab['METATILE_MauvilleGym_' + n]
j = json.load(open('data/maps/Rustline_Gym/map.json')); L = Layout(j['layout'])
W, H = L.W, L.H
g0 = [[L.get(x, y) for x in range(W)] for y in range(H)]   # (id, col, elev)
IMP = 'imp'
RULES = {  # MauvilleGymSetDefaultBarriers: id -> (new id, impassable?)
 'GreenBeamH1_On': ('GreenBeamH1_Off', 0), 'GreenBeamH2_On': ('GreenBeamH2_Off', 0), 'GreenBeamH3_On': ('GreenBeamH3_Off', 0),
 'GreenBeamH4_On': ('GreenBeamH4_Off', 0), 'GreenBeamH1_Off': ('GreenBeamH1_On', 0), 'GreenBeamH2_Off': ('GreenBeamH2_On', 0),
 'GreenBeamH3_Off': ('GreenBeamH3_On', 1), 'GreenBeamH4_Off': ('GreenBeamH4_On', 1),
 'RedBeamH1_On': ('RedBeamH1_Off', 0), 'RedBeamH2_On': ('RedBeamH2_Off', 0), 'RedBeamH3_On': ('RedBeamH3_Off', 0),
 'RedBeamH4_On': ('RedBeamH4_Off', 0), 'RedBeamH1_Off': ('RedBeamH1_On', 0), 'RedBeamH2_Off': ('RedBeamH2_On', 0),
 'RedBeamH3_Off': ('RedBeamH3_On', 1), 'RedBeamH4_Off': ('RedBeamH4_On', 1),
 'GreenBeamV1_On': ('PoleBottom_On', 1), 'GreenBeamV2_On': ('FloorTile', 0), 'RedBeamV1_On': ('PoleBottom_Off', 1),
 'RedBeamV2_On': ('FloorTile', 0), 'PoleBottom_On': ('GreenBeamV1_On', 1), 'PoleBottom_Off': ('RedBeamV1_On', 1),
 'PoleTop_Off': ('PoleTop_On', 1), 'PoleTop_On': ('PoleTop_Off', 0)}
RID = {M(k): (M(v[0]), v[1]) for k, v in RULES.items()}
def toggle(g):
    out = [row[:] for row in g]
    for y in range(5, 17):
        for x in range(0, 9):
            mid = g[y][x][0]
            if mid == M('FloorTile'):
                above = out[y - 1][x][0]   # C reads the already-updated cell above
                new = (M('GreenBeamV2_On') if above == M('GreenBeamV1_On') else M('RedBeamV2_On'), 1)
            elif mid in RID: new = RID[mid]
            else: continue
            out[y][x] = (new[0], new[1], 0)
    return out
g1 = toggle(g0)
grids = [g0, g1]
switches = {(0, 15): 1, (4, 12): 2, (3, 9): 3, (8, 9): 4}
blocked = {(o['x'], o['y']) for o in j['object_events']}
def passable(g, x, y): return 0 <= x < W and 0 <= y < H and g[y][x][1] == 0 and (x, y) not in blocked
start = (4, 19, 0, 0); goal = {(5, 3)}
def nexts(s):
    x, y, ph, last = s
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if not passable(grids[ph], nx, ny): continue
        nph, nlast = ph, last
        sw = switches.get((nx, ny))
        if sw and sw != last: nph, nlast = 1 - ph, sw
        yield (nx, ny, nph, nlast)
seen = {start}; q = deque([start]); par = {start: None}
while q:
    s = q.popleft()
    for t in nexts(s):
        if t not in seen: seen.add(t); par[t] = s; q.append(t)
hit = [s for s in seen if (s[0], s[1]) in goal]
print('states reachable:', len(seen), ' Nadia reachable:', bool(hit))
if hit:
    s = min(hit, key=lambda s: 0); path = []
    while s: path.append(s); s = par[s]
    path = path[::-1]
    print('shortest route', len(path) - 1, 'steps; switches pressed in order:',
          [switches[(p[0], p[1])] for a, p in zip(path, path[1:]) if a[3] != p[3]])
    D = {(1, 0): 'R', (-1, 0): 'L', (0, 1): 'D', (0, -1): 'U'}
    st = [D[(b[0] - a[0], b[1] - a[1])] for a, b in zip(path, path[1:])]
    out = []
    for d in st:
        if out and out[-1][0] == d: out[-1][1] += 1
        else: out.append([d, 1])
    print('ashen_test.lua: walk ' + ','.join(f'{d}{n}' for d, n in out), 'from', path[0][:2])
# soft-locks: reachable states that can no longer reach Nadia
rev = {}
for s in seen:
    for t in nexts(s): rev.setdefault(t, []).append(s)
good = set(hit); q = deque(hit)
while q:
    t = q.popleft()
    for s in rev.get(t, []):
        if s not in good: good.add(s); q.append(s)
bad = seen - good
print('soft-lock states:', len(bad), sorted(bad)[:10])
alt = re.findall(r'setmetatile (\d+), (\d+), METATILE_MauvilleGym_(\w+), (TRUE|FALSE)',
                 open('data/maps/Rustline_Gym/scripts.inc').read().split('Rustline_Gym_EventScript_SetAltBarriers::')[1].split('end')[0])
mism = [(x, y, n, imp, hex(g1[int(y)][int(x)][0]), g1[int(y)][int(x)][1]) for x, y, n, imp in alt
        if g1[int(y)][int(x)][0] != M(n) or g1[int(y)][int(x)][1] != (imp == 'TRUE')]
print('alt list entries:', len(alt), ' mismatches with the simulated toggle:', mism)
FACE = {'MOVEMENT_TYPE_FACE_UP': (0, -1), 'MOVEMENT_TYPE_FACE_DOWN': (0, 1), 'MOVEMENT_TYPE_FACE_LEFT': (-1, 0), 'MOVEMENT_TYPE_FACE_RIGHT': (1, 0)}
xy = {(s[0], s[1]) for s in seen}
for o in j['object_events']:
    if o['trainer_type'] != 'TRAINER_TYPE_NORMAL': continue
    adj = any((o['x'] + dx, o['y'] + dy) in xy for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    dx, dy = FACE[o['movement_type']]; r = int(o['trainer_sight_or_berry_tree_id'])
    sight = {(o['x'] + dx * k, o['y'] + dy * k) for k in range(1, r + 1)}
    print('%-28s reachable: %s   on the shortest route\'s sight line: %s' % (o['local_id'], adj, any((p[0], p[1]) in sight for p in path)))
