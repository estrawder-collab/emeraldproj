"""Bram's foundry gym (The Kiln), redrawn on both floors (gym redesign). Run from repo root. Re-runnable.

Old: Lavaridge gym 1F/B1F as-is. New: own LAYOUT_THE_KILN_GYM_1F / _B1F, 19x24, in the Lavaridge gym art.
The casting floor (1F, yellow walls) runs in long east-west bays; the furnace basement (B1F, pink walls) in four
north-south flues, so every bay crosses every flue. A sand pit on 1F drops you into the basement at the same spot, and
the steam vent under it throws you back up (you pop out and jump one tile east, so the cell east of every pit is
clear floor on 1F), so every pit is a two-way link between one bay and one flue.

Route: hall -> pit (11,20) -> flue 3 -> pit (12,15) -> lower bay -> pit (16,14) -> flue 4 -> pit (16,10) -> middle
bay -> pit (7,10) -> flue 2 -> pit (6,5) -> Bram's chamber (stage 7-11,2-3, Bram 9,2). Side pits lead to dead ends with
a buried trainer: hall (2,20) -> west flue -> (1,15) the lower west bay (GERALD), hall (16,21) -> the SE flue (JACE),
flue 4 (16,4) -> the NE alcove (COLE 18,4). The others lie beside the route: ELI 11,17 (flue 3), AXLE 14,15 (lower bay),
KEEGAN 17,12 (flue 4), DANIELLE 11,10 (middle bay), JEFF 7,7 (flue 2). The west alcove and upper flues are closed off. From Bram, ledges at x 9 (rows 8, 13, 18) drop
straight back down to the hall. Buried trainers lie in pits with no warp (inert sand), so they never sit on a link.
Hall: door 9-10,23, statues 7,21-22 / 12,21-22 (signs on their lower cells), guide 11,21.
"""
import json, os, struct, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

W, H = 19, 24
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)

def blank(): return [['.'] * W for _ in range(H)]
F, B = blank(), blank()
def hw(G, x0, x1, y):
    for x in range(x0, x1 + 1): G[y][x] = G[y + 1][x] = 'H'
def vw(G, x, y0, y1):
    for y in range(y0, y1 + 1): G[y][x] = '|'
# 1F: top wall, Bram's chamber between x 4 and 14 (side alcoves), three bays, the hall
hw(F, 0, 18, 0); vw(F, 4, 2, 6); vw(F, 14, 2, 6)
hw(F, 0, 18, 7); vw(F, 6, 9, 11)
hw(F, 0, 18, 12); vw(F, 5, 14, 16)
hw(F, 0, 18, 17)
for y0 in (7, 12, 17): F[y0][9] = '.'; F[y0 + 1][9] = 'L'
STAGE = {(7 + i, 2): 0x218 + i for i in range(5)}; STAGE.update({(7 + i, 3): 0x220 + i for i in range(5)})
for p in STAGE: F[p[1]][p[0]] = 'S'
STATUES = [(7, 21), (12, 21)]
for x, y in STATUES: F[y][x] = F[y + 1][x] = 'T'
# B1F: top wall, four flues (walls x 4, 9, 14), three of them split
hw(B, 0, 18, 0)
for x in (4, 9, 14): vw(B, x, 2, H - 1)
hw(B, 0, 3, 12); hw(B, 10, 13, 12); hw(B, 15, 18, 15)

PITS = [(11, 20), (2, 20), (16, 21), (1, 15), (12, 15), (16, 14), (16, 4), (16, 10), (7, 10), (6, 5)]
T1F = {'LOCALID_KILN_GYM_COLE': (18, 4), 'LOCALID_KILN_GYM_GERALD': (3, 15), 'LOCALID_KILN_GYM_AXLE': (14, 15),
       'LOCALID_KILN_GYM_DANIELLE': (11, 10)}
TB1F = {'LOCALID_KILN_GYM_JACE': (16, 19), 'LOCALID_KILN_GYM_KEEGAN': (17, 12), 'LOCALID_KILN_GYM_JEFF': (7, 7),
        'LOCALID_KILN_GYM_ELI': (11, 17)}
DOOR = [(9, H - 1), (10, H - 1)]
BRAM, GUIDE = (9, 2), (11, 21)
for x, y in PITS:
    assert F[y][x] == '.' and B[y][x] == '.', (x, y)
    # rising from a vent you pop out and jump one tile EAST (LavaridgeGymB1FWarpExitEffect_PopOut): that cell must be
    # plain 1F floor with nobody on it
    assert x + 1 < W and F[y][x + 1] == '.' and (x + 1, y) not in PITS and (x + 1, y) not in T1F.values(), ('east', x, y)
for x, y in T1F.values(): assert F[y][x] == '.' and (x, y) not in PITS
for x, y in TB1F.values(): assert B[y][x] == '.' and (x, y) not in PITS

def solid(G, x, y): return 0 <= x < W and 0 <= y < H and G[y][x] in 'H|T'
def wallend(G, x, y): return 0 <= x < W and 0 <= y < H and (G[y][x] == 'T' or (G[y][x] == '|' and y + 1 < H and G[y + 1][x] not in 'H|'))

def tiles(G, yellow, holes):
    out = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            c = G[y][x]
            if c == 'H':
                cap = y == 0 or G[y - 1][x] != 'H'
                down = y + 2 < H and G[y + 2][x] == '|' if cap else y + 1 < H and G[y + 1][x] == '|'
                up = G[y - 1][x] == '|' if cap and y > 0 else False
                if yellow: m = (0x204 if down else 0x214 if up else 0x206) if cap else (0x20C if down else 0x20E)
                else: m = (0x229 if down else 0x22B) if cap else (0x231 if down else 0x233)
                out[y][x] = cell(m, 1, 0)
            elif c == '|':
                end = y + 1 < H and G[y + 1][x] not in 'H|'
                if yellow: m = 0x20B if end else 0x20C
                else:
                    end2 = y + 2 < H and G[y + 2][x] not in 'H|' and G[y + 1][x] == '|'
                    m = 0x230 if end else 0x228 if end2 else 0x231
                out[y][x] = cell(m, 1, 0)
            elif c == 'S': out[y][x] = cell(STAGE[(x, y)], 1 if STAGE[(x, y)] in (0x218, 0x21C, 0x220, 0x224) else 0, 0)
            elif c == 'T': out[y][x] = cell(0x215 if G[y - 1][x] != 'T' else 0x21F, 1, 0)
            elif c == 'L': out[y][x] = cell(0x225 if solid(G, x - 1, y) else 0x226, 0, 0)
            else:
                A = y > 0 and (solid(G, x, y - 1))
                L = x == 0 or solid(G, x - 1, y)
                under = y > 0 and wallend(G, x, y - 1)
                diag = not A and not L and x > 0 and y > 0 and wallend(G, x - 1, y - 1)
                if (x, y) in holes:
                    assert not diag
                    if yellow: m = 0x21D if A and L else 0x227 if A else 0x213 if L else 0x212
                    else: m = 0x23A if under else 0x23C if A and L else 0x23B if A else 0x239 if L else 0x238
                    if yellow: assert not under, (x, y)
                    out[y][x] = cell(m, 0, 0)
                else:
                    m = 0x210 if under else 0x201 if A and L else 0x202 if A else 0x209 if L else 0x20A if diag else 0x208
                    out[y][x] = cell(m, 0, 3)
    return out
f1 = tiles(F, True, set(PITS) | set(T1F.values()))
b1 = tiles(B, False, set(PITS) | set(TB1F.values()))
f1[DOOR[0][1]][DOOR[0][0]] = cell(0x006); f1[DOOR[1][1]][DOOR[1][0]] = cell(0x007)
f1[0][9] = cell(0x23D, 1, 0); f1[1][9] = cell(0x23E, 1, 0)

# ---- check: from the door, on foot + pits + ledges (trainers block), reach Bram's front (9,3); then every pit
def walk_ok(G, objs, x, y):
    if not (0 <= x < W and 0 <= y < H) or (x, y) in objs: return False
    if G[y][x] == 'S': return G is F and STAGE[(x, y)] not in (0x218, 0x21C, 0x220, 0x224)
    return G[y][x] in '.L'
def bfs():
    objs = {0: set(T1F.values()) | {GUIDE}, 1: set(TB1F.values())}
    start = (0, DOOR[0][0], DOOR[0][1] - 1)
    prev = {start: None}; q = deque([start])
    while q:
        s = q.popleft(); fl, x, y = s; G = F if fl == 0 else B
        nxt = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if not walk_ok(G, objs[fl], nx, ny): continue
            if G[ny][nx] == 'L':
                if dy != 1: continue
                ny += 1
                if not walk_ok(G, objs[fl], nx, ny): continue
            if G[y][x] == 'L': pass
            nxt.append((fl, nx, ny))
        if (x, y) in PITS: nxt.append((1, x, y) if fl == 0 else (0, x + 1, y))   # a vent throws you up and one tile east
        for n in nxt:
            if n not in prev: prev[n] = s; q.append(n)
    return prev
prev = bfs()
goal = (0, BRAM[0], BRAM[1] + 1)
assert goal in prev, 'Bram unreachable'
path = []; s = goal
while s: path.append(s); s = prev[s]
path.reverse()
hops = [(p[1], p[2]) for a, p in zip(path, path[1:]) if a[0] != p[0]]
print('route: %d steps, pits %s' % (len(path), hops))
for p in PITS:
    assert (0,) + p in prev and (1,) + p in prev, ('unreached pit', p)
for nm, (x, y) in list(T1F.items()) + list(TB1F.items()):
    fl = 0 if nm in T1F else 1
    assert any((fl, x + dx, y + dy) in prev for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), ('unreached', nm)

# ---- write layouts
LJ = json.load(open('data/layouts/layouts.json'))
def save(lid, name, d, rows, old):
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in rows for v in r]))
    o = next(l for l in LJ['layouts'] if l.get('id') == old)
    open(d + '/border.bin', 'wb').write(open(o['border_filepath'], 'rb').read())
    e = {'id': lid, 'name': name, 'width': W, 'height': H, 'primary_tileset': o['primary_tileset'],
         'secondary_tileset': o['secondary_tileset'], 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
save('LAYOUT_THE_KILN_GYM_1F', 'TheKilnGym1F_Layout', 'data/layouts/TheKilnGym1F', f1, 'LAYOUT_LAVARIDGE_TOWN_GYM_1F')
save('LAYOUT_THE_KILN_GYM_B1F', 'TheKilnGymB1F_Layout', 'data/layouts/TheKilnGymB1F', b1, 'LAYOUT_LAVARIDGE_TOWN_GYM_B1F')
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---- maps: warps (exit + one pair per pit), objects, statues
def warp(x, y, dm, di): return {'x': x, 'y': y, 'elevation': 3 if dm == 'MAP_THE_KILN' else 0, 'dest_map': dm, 'dest_warp_id': str(di)}
for mp, lid, other, objs, extra in (('TheKiln_Gym_1F', 'LAYOUT_THE_KILN_GYM_1F', 'MAP_THE_KILN_GYM_B1F', T1F, 2),
                                    ('TheKiln_Gym_B1F', 'LAYOUT_THE_KILN_GYM_B1F', 'MAP_THE_KILN_GYM_1F', TB1F, 0)):
    p = 'data/maps/%s/map.json' % mp; m = json.load(open(p)); m['layout'] = lid
    ws = []
    if extra:
        old = m['warp_events'][0]
        ws = [warp(x, y, old['dest_map'], old['dest_warp_id']) for x, y in DOOR]
    oextra = 2 if not extra else 0
    for i, (x, y) in enumerate(PITS): ws.append(warp(x, y, other, i + oextra))
    m['warp_events'] = ws
    pos = dict(objs); pos['LOCALID_KILN_GYM_BRAM'] = BRAM; pos['LOCALID_KILN_GYM_GUIDE'] = GUIDE
    for o in m['object_events']:
        if o.get('local_id') in pos: o['x'], o['y'] = pos[o['local_id']]
    if extra:
        for b, (x, y) in zip(m['bg_events'], STATUES): b['x'], b['y'] = x, y + 1
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
print('ok')
