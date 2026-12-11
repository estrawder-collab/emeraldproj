#!/usr/bin/env python3
"""gen_rad_items.py: hide the radioactive items (Core Shard, Rad Stim, Rad Tonic, Ash Candy) around the burn zone.

Tier by distance to the Core: Dim on the outer maps (badges 1-3), Glowing in the middle of the burn zone (badges 4-7's
roads), Molten close to the Core (Old Quarter onward, the Core itself, the postgame intake/spillway). Each item is a
hidden_item bg event with its own flag (FLAG_HIDDEN_ITEM_ASHEN_RAD_01.., recycled FLAG_UNUSED_ slots from 0x27B).
Spots are picked deterministically (seeded per map) among cells check_reach.py can walk to: plain ground, not a door,
warp, ledge or water, no event on or next to it. Re-running replaces the previous placements (same flags).
Run from repo root.
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_reach as C

KINDS = ('CORE_SHARD', 'RAD_STIM', 'RAD_TONIC', 'ASH_CANDY')
S, T, N, A = KINDS
PLAN = {   # map -> [(tier, kind), ...]
    'SaltgateDocks': [('DIM', S)], 'OldRailBridge': [('DIM', T)], 'Rustline': [('DIM', N)],
    'WitheredWalk': [('DIM', A), ('DIM', T)], 'Gardenshade': [('DIM', N)],
    'Glassfields': [('GLOWING', S), ('GLOWING', A)], 'TheKiln': [('GLOWING', T)], 'FurnaceTunnels': [('GLOWING', N)],
    'OldHighway': [('GLOWING', A)], 'Lanternrow': [('GLOWING', S)], 'FloodgateRoad': [('GLOWING', T)],
    'Brineworks': [('GLOWING', N)], 'HollowRoad': [('GLOWING', A)],
    'OldQuarter': [('MOLTEN', S)], 'Catacombs_B1F': [('MOLTEN', T)], 'PylonWalk': [('MOLTEN', N)], 'Skyway': [('MOLTEN', A)],
    'SpireRoad': [('MOLTEN', A)], 'TheCore': [('MOLTEN', S), ('MOLTEN', T)], 'SunkenIntake': [('MOLTEN', N)],
    'Spillway': [('MOLTEN', A)],
}
FIRST_FLAG = 0x27B
# maps you only reach by raft: walk from where you land
LANDINGS = {'SunkenIntake': (10, 10), 'Spillway': (20, 55)}
BAD = ('DOOR', 'WARP', 'JUMP', 'WATER', 'LADDER', 'STAIRS', 'COUNTER', 'PC', 'TV', 'SHELF', 'HOLE', 'CRACK', 'ARROW',
       'WATERFALL', 'SECRET', 'BRIDGE', 'TRICK', 'ICE', 'MUDDY', 'CURRENT')


def flag_name(i): return 'FLAG_HIDDEN_ITEM_ASHEN_RAD_%02d' % i


def claim_flags(n):
    p = 'include/constants/flags.h'; s = open(p).read()
    for i in range(1, n + 1):
        k = FIRST_FLAG + i - 1; name = flag_name(i)
        if name in s: continue
        s, c = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                       '#define %s 0x%03X // Ashen Requiem: hidden radioactive item (gen_rad_items.py)' % (name, k), s)
        assert c == 1, hex(k)
    open(p, 'w').write(s)


def spots(m, count, seed):
    j = C.map_json(m); L, beh = C.layout(j['layout'])
    C.check(m)
    seen, good, ents, blocked = C.check.last
    reach = {(x, y) for (x, y, z) in good}
    if m in LANDINGS:
        import reach as R
        reach = {(p[0], p[1]) for p in R.reachable(j['layout'], [LANDINGS[m]], blocked)}
    busy = set()
    for o in j['object_events']: busy.add((o['x'], o['y']))
    for w in j.get('warp_events') or []: busy.add((w['x'], w['y']))
    for c in j.get('coord_events') or []: busy.add((c['x'], c['y']))
    for b in j.get('bg_events') or []:
        if not b.get('flag', '').startswith('FLAG_HIDDEN_ITEM_ASHEN_RAD'): busy.add((b['x'], b['y']))
    near = {(x + dx, y + dy) for (x, y) in busy for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    cand = []
    for (x, y) in sorted(reach):
        if (x, y) in near or (x, y) in ents or not (2 <= x < L.W - 2 and 2 <= y < L.H - 2): continue
        if any(b in beh[(x, y)] for b in BAD): continue
        # you face it from a walkable neighbour
        if not any((x + dx, y + dy) in reach for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): continue
        cand.append((x, y))
    rnd = random.Random(seed)
    rnd.shuffle(cand)
    out = []
    for c in cand:   # spread them out on maps with two
        if all(abs(c[0] - o[0]) + abs(c[1] - o[1]) >= 12 for o in out): out.append(c)
        if len(out) == count: break
    assert len(out) == count, (m, len(cand))
    return out, j


def main():
    total = sum(len(v) for v in PLAN.values())
    claim_flags(total)
    i = 0
    for m, items in PLAN.items():
        cells, j = spots(m, len(items), 'ashen-rad-' + m)
        j['bg_events'] = [b for b in j.get('bg_events') or [] if not b.get('flag', '').startswith('FLAG_HIDDEN_ITEM_ASHEN_RAD')]
        for (tier, kind), (x, y) in zip(items, cells):
            i += 1
            j['bg_events'].append({'type': 'hidden_item', 'x': x, 'y': y, 'elevation': 0,   # 0 = found from any height
                                   'item': 'ITEM_%s_%s' % (tier, kind), 'flag': flag_name(i)})
            print('%-16s %-28s at %d,%d  %s' % (m, 'ITEM_%s_%s' % (tier, kind), x, y, flag_name(i)))
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
