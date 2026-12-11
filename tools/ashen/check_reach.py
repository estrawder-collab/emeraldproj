#!/usr/bin/env python3
"""check_reach.py: can the player get everywhere the story needs, and back out, on every map we use?

For each map reachable in Ashen Requiem it walks the collision grid the way Gen 3 does:
  - elevation rules as reach.py (0/15 connect any level; elevation 1 on a water tile = surf level, needs the Raft: not
    walkable here; elevation 1 on a floor tile is plain floor, as in the Dewford-layout gym),
  - ledges are one-way (you can jump down them, never climb them),
  - NPCs that stand still and have no hide flag block their tile; wanderers, item balls, cut trees (Machete) and
    smashable rocks (Sledgehammer) don't; Strength boulders do.
Entrances = warp tiles + border tiles facing walkable ground in the connected map. It reports
  UNREACHED  a warp / trigger / sign / scripted NPC you can't get next to from any entrance,
  TRAP       reachable tiles from which no entrance/exit can be reached again (stuck until you fly or reset).
Run from the repo root: python3 tools/ashen/check_reach.py [MAP ...]
"""
import json, os, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout
from tsedit import TilesetEditor, layouts_json
from gen_boards import reachable_maps, behaviors

MB = behaviors()
NAME = {v: k for k, v in MB.items()}
LJ = layouts_json()
DIRS = {'E': (1, 0), 'W': (-1, 0), 'N': (0, -1), 'S': (0, 1)}
JUMP = {'MB_JUMP_EAST': 'E', 'MB_JUMP_WEST': 'W', 'MB_JUMP_NORTH': 'N', 'MB_JUMP_SOUTH': 'S'}
SURF = ('POND_WATER', 'DEEP_WATER', 'OCEAN_WATER', 'NO_SURFACING', 'SEAWEED', 'CURRENT', 'WATERFALL', 'INTERIOR_DEEP')
PASS_OBJS = ('ITEM_BALL', 'CUTTABLE_TREE', 'BREAKABLE_ROCK', 'BERRY_TREE', 'TRICK_HOUSE_STATUE')  # statues: Mossdeep-style puzzle, they move

_maps = {}


def map_json(m):
    if m not in _maps:
        _maps[m] = json.load(open(f'data/maps/{m}/map.json'))
    return _maps[m]


def name_of_id():
    groups = json.load(open('data/maps/map_groups.json'))
    out = {}
    for g in groups['group_order']:
        for m in groups[g]:
            out[map_json(m)['id']] = m
    return out


NAME_OF = name_of_id()
_layouts = {}


def layout(lid):
    if lid not in _layouts:
        L = Layout(lid)
        ed = TilesetEditor(LJ[lid]['primary_tileset'], LJ[lid]['secondary_tileset'], ingame=[])
        beh = {}
        for y in range(L.H):
            for x in range(L.W):
                beh[(x, y)] = NAME.get(ed.attr(L.get(x, y)[0]) & 0xFF, '?')
        _layouts[lid] = (L, beh)
    return _layouts[lid]


def check(m):
    j = map_json(m)
    L, beh = layout(j['layout'])
    W, H = L.W, L.H
    blocked = set()
    for o in j['object_events']:
        g = o['graphics_id']
        if any(p in g for p in PASS_OBJS):
            continue
        if 'WANDER' in o.get('movement_type', '') or 'WALK' in o.get('movement_type', ''):
            continue
        if o.get('flag') and o['flag'] != '0':
            continue   # can be hidden (story NPCs, gate guards): judged by the story audit instead
        blocked.add((o['x'], o['y']))
    warps = {(w['x'], w['y']) for w in j.get('warp_events') or []}

    def cell(x, y):
        return L.get(x, y)

    def water(x, y):
        # elevation 1 is surf level only on water tiles; indoor floors (Dewford-style gyms) use it as plain floor
        return cell(x, y)[2] == 1 and any(w in beh[(x, y)] for w in SURF)

    def step(x, y, z, d):
        dx, dy = DIRS[d]
        nx, ny = x + dx, y + dy
        if not (0 <= nx < W and 0 <= ny < H):
            return None
        b = beh[(nx, ny)]
        jumped = False
        if b in JUMP:
            if JUMP[b] != d:
                return None
            nx, ny = nx + dx, ny + dy
            if not (0 <= nx < W and 0 <= ny < H):
                return None
            jumped = True
        _, col, e = cell(nx, ny)
        if jumped:   # ShouldJumpLedge ignores elevation; the player takes the landing tile's level
            if col or water(nx, ny) or (nx, ny) in blocked:
                return None
            return (nx, ny, z if e == 15 else e)
        if (nx, ny) in warps:
            return (nx, ny, z if e in (0, 15) else e)   # doors are solid but enterable
        if col or water(nx, ny) or (nx, ny) in blocked:
            return None
        if not (e in (0, 15) or z == 0 or e == z):
            return None
        return (nx, ny, z if e == 15 else e)

    # entrances / exits
    ents = set()
    side = {}   # connection direction -> its entrance states
    for (x, y) in warps:
        if 0 <= x < W and 0 <= y < H:
            ents.add((x, y, cell(x, y)[2]))
    for c in j.get('connections') or []:
        n = NAME_OF.get(c['map'])
        if not n or c['direction'] not in DIRS_BY_CONN:
            continue
        N, _ = layout(map_json(n)['layout'])
        off, d = c['offset'], c['direction']
        for i in range(max(W, H)):
            if d in ('up', 'down'):
                x, nx = i, i - off
                if not (0 <= x < W and 0 <= nx < N.W):
                    continue
                y, ny = (0, N.H - 1) if d == 'up' else (H - 1, 0)
            else:
                y, ny = i, i - off
                if not (0 <= y < H and 0 <= ny < N.H):
                    continue
                x, nx = (0, N.W - 1) if d == 'left' else (W - 1, 0)
            if cell(x, y)[1] == 0 and N.get(nx, ny)[1] == 0 and not water(x, y):
                ents.add((x, y, cell(x, y)[2]))
                side.setdefault(d, set()).add((x, y, cell(x, y)[2]))
    # forward graph
    seen = set(ents)
    q = deque(ents)
    edges = {}
    while q:
        s = q.popleft()
        out = []
        if not ((s[0], s[1]) in warps and cell(s[0], s[1])[1]):   # standing in a door: you only step out
            pass
        for d in DIRS:
            t = step(*s, d)
            if t:
                out.append(t)
                if t not in seen:
                    seen.add(t)
                    q.append(t)
        edges[s] = out
    # reverse: which reached states can get back to an entrance/exit
    rev = {}
    for s, outs in edges.items():
        for t in outs:
            rev.setdefault(t, []).append(s)
    entxy = {(x, y) for (x, y, z) in ents}
    good = set(s for s in seen if (s[0], s[1]) in entxy)
    q = deque(good)
    while q:
        t = q.popleft()
        for s in rev.get(t, []):
            if s not in good:
                good.add(s)
                q.append(s)
    check.last = (seen, good, ents, blocked)
    trap = sorted({(x, y) for (x, y, z) in seen - good})
    reached = {(x, y) for (x, y, z) in seen}

    def near(x, y):
        if any((x + dx, y + dy) in reached for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))):
            return True
        # across a counter or desk: two tiles away in a straight line with a solid tile between
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            mx, my = x + dx // 2, y + dy // 2
            if (x + dx, y + dy) in reached and 0 <= mx < W and 0 <= my < H and 'COUNTER' in beh[(mx, my)]:
                return True
        return False

    unreached = []
    for w in j.get('warp_events') or []:
        pass   # warps are entrances themselves; a warp only reachable from itself shows up as an isolated region below
    for c in j.get('coord_events') or []:
        if c.get('type', 'trigger') == 'trigger' and (c['x'], c['y']) not in reached:
            unreached.append(('trigger', c['x'], c['y'], c.get('script')))
    for b in j.get('bg_events') or []:
        if b.get('script') and not near(b['x'], b['y']):
            unreached.append(('sign', b['x'], b['y'], b.get('script')))
    for o in j['object_events']:
        if o.get('script') and o['script'] not in ('0', 'NULL') and not near(o['x'], o['y']):
            unreached.append(('npc', o['x'], o['y'], o.get('local_id') or o['graphics_id']))
    # regions only reachable from a single warp (you walk out of a door into a closed pocket)
    pockets = []
    if j.get('connections'):
        main = set()
        conn_ents = {e for e in ents if (e[0], e[1]) not in warps}
        sq = deque(conn_ents)
        main = set(conn_ents)
        while sq:
            s = sq.popleft()
            for t in edges.get(s, []):
                if t not in main:
                    main.add(t)
                    sq.append(t)
        mainxy = {(x, y) for (x, y, z) in main}
        for (x, y) in warps:
            if 0 <= x < W and 0 <= y < H and (x, y) not in mainxy:
                pockets.append((x, y, [w['dest_map'] for w in j['warp_events'] if (w['x'], w['y']) == (x, y)][0]))
    # splits: every connection side should lead on foot to every other one (no water; one-way ledges count)
    splits = []
    for d, starts in side.items():
        got = set(starts)
        sq = deque(starts)
        while sq:
            s = sq.popleft()
            for t in edges.get(s, []):
                if t not in got:
                    got.add(t)
                    sq.append(t)
        gotxy = {(x, y) for (x, y, z) in got}
        for d2, ends in side.items():
            if d2 != d and not any((x, y) in gotxy for (x, y, z) in ends):
                splits.append((d, d2))
    check.splits = splits
    return trap, unreached, pockets


DIRS_BY_CONN = ('up', 'down', 'left', 'right')


def main():
    maps = sys.argv[1:] or sorted(reachable_maps())
    bad = 0
    for m in maps:
        try:
            trap, unreached, pockets = check(m)
        except Exception as e:   # noqa
            print(f'{m}: ERROR {e}')
            continue
        splits = check.splits
        if trap or unreached or pockets or splits:
            bad += 1
            print(f'== {m}')
            for a, b in splits:
                print(f'   SPLIT can\'t walk from the {a} edge to the {b} edge')
            if trap:
                print(f'   TRAP {len(trap)} tiles: {trap[:12]}')
            for u in unreached:
                print('   UNREACHED', u)
            for p in pockets:
                print('   POCKET warp', p, '(not reachable from the map edges)')
    print(f'{bad} map(s) with findings')


if __name__ == '__main__':
    main()
