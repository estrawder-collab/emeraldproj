#!/usr/bin/env python3
"""gen_edge_extend.py: map edges that used to lead somewhere.

Past a map edge with no connection the game draws the layout's 2x2 border block (water, trees...). Where we cut a
vanilla connection, the edge row is whatever the old neighbour joined to (a beach, a road, a river), so it ends in a
dead-straight line against the border: sand running into open sea at the docks, a river into a wall of trees.
For those sides the game instead draws a precomputed strip, DEPTH cells deep, that continues the edge: a cell whose
tile the original maps repeat in that direction (water, sand, a straight shore piece, a tree row with period 2) keeps
repeating; anything else (stairs, rocks, buildings, corners) becomes the plain ground of the cells around it. Purely
visual: collision past the edge stays blocked. Writes src/data/ashen_edge_extend.h, used by MapGridGetMetatileIdAt
(fieldmap.c).

A side is listed when: the map is outdoors, the side has no connection now, some edge cell's material (water / land)
differs from the border's, and either the original map using this layout had a connection on that side or we changed
that edge's cells.
Run from repo root after changing connections, layouts or borders.
"""
import json, os, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from mapedit import Layout
import fix_shores as F
from tsedit import layouts_json, TilesetEditor
from gen_boards import reachable_maps
import check_reach as C

BASE = '9c2c090d'
# our own layout copies -> the vanilla map they were cut from
SOURCE = {'LAYOUT_SALTGATE_DOCKS': 'SlateportCity', 'LAYOUT_RUSTLINE': 'MauvilleCity', 'LAYOUT_OLD_RAIL_BRIDGE': 'Route110',
          'LAYOUT_WITHERED_WALK': 'Route117', 'LAYOUT_GARDENSHADE': 'VerdanturfTown', 'LAYOUT_GLASSFIELDS': 'Route111',
          'LAYOUT_BRINEWORKS': 'RustboroCity', 'LAYOUT_HOLLOW_ROAD': 'Route104', 'LAYOUT_FLOODGATE_ROAD': 'Route121',
          'LAYOUT_OLD_HIGHWAY': 'Route113', 'LAYOUT_PYLON_WALK': 'Route102', 'LAYOUT_SPIRE_ROAD': 'Route120',
          'LAYOUT_THE_KILN': 'LavaridgeTown', 'LAYOUT_NORTH_REACH': 'Route115', 'LAYOUT_SPILLWAY': 'EverGrandeCity',
          'LAYOUT_HALCYON_BAY': 'Route128'}
SURF = ('POND_WATER', 'DEEP_WATER', 'OCEAN_WATER', 'NO_SURFACING', 'SEAWEED', 'CURRENT', 'WATERFALL', 'INTERIOR_DEEP')
SKIP = {'AshenFerryDeck'}   # a ship on open water: the water border is right
BITS = {'up': 1, 'down': 2, 'left': 4, 'right': 8}
NAME = {v: k for k, v in C.MB.items()}
DEPTH = 8
DIRS = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}


def continuation_stats(lj):
    """Per tileset pair and direction: how often a metatile repeats 1 step / 2 steps further on, in the original maps."""
    ours = {json.load(open('data/maps/%s/map.json' % n))['layout'] for n in json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']}
    cont = defaultdict(lambda: defaultdict(Counter)); tot = defaultdict(Counter)
    for lid, l in lj.items():
        if lid in ours or 'blockdata_filepath' not in l: continue
        b = F.git_blob(l['blockdata_filepath'])
        if not b or len(b) < l['width'] * l['height'] * 2: continue
        g = F.grid(b, l['width'], l['height']); W, H = l['width'], l['height']; key = (l['primary_tileset'], l['secondary_tileset'])
        for y in range(H):
            for x in range(W):
                m = g[y][x][0]; tot[key][m] += 1
                for d, (dx, dy) in DIRS.items():
                    x1, y1, x2, y2 = x + dx, y + dy, x + 2 * dx, y + 2 * dy
                    if 0 <= x1 < W and 0 <= y1 < H and g[y1][x1][0] == m: cont[key][d][(m, 1)] += 1
                    if 0 <= x2 < W and 0 <= y2 < H and g[y2][x2][0] == m: cont[key][d][(m, 2)] += 1
    return cont, tot


def merged_cont(cont, tot, prim, sec):
    c = defaultdict(Counter); t = Counter()
    for (p, s2), dd in cont.items():
        if p != prim: continue
        same = s2 == sec
        for d, cc in dd.items():
            for (m, k), n in cc.items():
                if same or m < 512: c[d][(m, k)] += n
        for m, n in tot[(p, s2)].items():
            if same or m < 512: t[m] += n
    return c, t


def make_strip(L, side, c, t, matf):
    """strip[i][k]: metatile k+1 cells past edge cell i."""
    W, H = L.W, L.H
    if side in ('up', 'down'):
        n = W; edge = lambda i, k: L.get(i, (H - 1 - k) if side == 'down' else k)
    else:
        n = H; edge = lambda i, k: L.get((W - 1 - k) if side == 'right' else k, i)
    def repeats(m, step): return t[m] >= 5 and c[side][(m, step)] >= 0.25 * t[m]
    plain = {}
    for mm in ('W', 'L'):
        cnt = Counter(edge(i, k)[0] for i in range(n) for k in (0, 1)
                      if matf(edge(i, k)) == mm and t[edge(i, k)[0]] >= 20 and (repeats(edge(i, k)[0], 1) or repeats(edge(i, k)[0], 2)))
        plain[mm] = cnt.most_common(1)[0][0] if cnt else None
    out = []
    for i in range(n):
        e0, e1 = edge(i, 0), edge(i, 1); m0, m1 = e0[0], e1[0]
        if repeats(m0, 1): col = [m0] * DEPTH
        elif m1 != m0 and repeats(m0, 2) and repeats(m1, 2): col = [m1 if k % 2 == 0 else m0 for k in range(DEPTH)]
        else:
            near = Counter(matf(edge(j, 0)) for j in range(max(0, i - 3), min(n, i + 4)) if j != i)
            mm = near.most_common(1)[0][0] if near else matf(e0)
            col = [plain[mm] or plain[matf(e0)] or m0] * DEPTH
        out.append(col)
    return out


def vanilla_conns():
    out = {}
    names = subprocess.run(['git', 'ls-tree', '--name-only', '%s:data/maps' % BASE], capture_output=True, text=True).stdout.split()
    for n in names:
        r = subprocess.run(['git', 'show', '%s:data/maps/%s/map.json' % (BASE, n)], capture_output=True, text=True)
        if r.returncode: continue
        d = json.loads(r.stdout)
        out[n] = (d['layout'], {c['direction'] for c in (d.get('connections') or [])})
    return out


STRIPS = {}


def main():
    global CONT, TOT
    lj = layouts_json(); van = vanilla_conns()
    CONT, TOT = continuation_stats(lj)
    by_layout = {}
    for n, (lid, cs) in van.items(): by_layout.setdefault(lid, set()).update(cs)
    rows = []
    for m in sorted(reachable_maps()):
        if m in SKIP: continue
        mj = json.load(open('data/maps/%s/map.json' % m))
        if mj['map_type'] in ('MAP_TYPE_INDOOR', 'MAP_TYPE_UNDERGROUND', 'MAP_TYPE_SECRET_BASE', 'MAP_TYPE_UNDERWATER'): continue
        lid = mj['layout']; l = lj[lid]
        old = van[SOURCE[lid]][1] if lid in SOURCE else by_layout.get(lid, set())
        now = {c['direction'] for c in (mj.get('connections') or [])}
        ed = TilesetEditor(l['primary_tileset'], l['secondary_tileset'], ingame=[])
        def water(mid): return any(s in NAME.get(ed.attr(mid) & 0xFF, '') for s in SURF)
        border = [v & 0x3FF for v in struct.unpack('<4H', open(l['border_filepath'], 'rb').read()[:8])]
        bw = sum(water(b) for b in border) >= 2
        L = Layout(lid)
        sides = {'up': [(x, 0) for x in range(L.W)], 'down': [(x, L.H - 1) for x in range(L.W)],
                 'left': [(0, y) for y in range(L.H)], 'right': [(L.W - 1, y) for y in range(L.H)]}
        src = lj[lid]['blockdata_filepath'] if lid not in SOURCE else lj[json.loads(subprocess.run(
            ['git', 'show', '%s:data/maps/%s/map.json' % (BASE, SOURCE[lid])], capture_output=True, text=True).stdout)['layout']]['blockdata_filepath']
        ob = subprocess.run(['git', 'show', '%s:%s' % (BASE, src)], capture_output=True).stdout
        def orig(x, y):
            if len(ob) < L.W * L.H * 2: return None
            return struct.unpack_from('<H', ob, (y * L.W + x) * 2)[0]
        mask = 0
        cc, tt = merged_cont(CONT, TOT, l['primary_tileset'], l['secondary_tileset'])
        def matf(cell): return 'W' if cell[2] == 1 or water(cell[0]) else 'L'
        for s, cells in sides.items():
            if s in now: continue
            edited = any(orig(*c) is not None and orig(*c) != L.raw(*c) for c in cells)
            if s not in old and not edited: continue
            if any((L.get(*c)[2] == 1 or water(L.get(*c)[0])) != bw for c in cells):
                mask |= BITS[s]
                STRIPS[(lid, s)] = make_strip(L, s, cc, tt, matf)
        if mask: rows.append((lid, mask, m))
    seen = {}
    for lid, mask, m in rows: seen[lid] = seen.get(lid, 0) | mask
    out = ['// Generated by tools/ashen/gen_edge_extend.py: what to draw past map edges whose vanilla connection we cut',
           '// (instead of the border block). cells[i * ASHEN_EDGE_DEPTH + k] = metatile k+1 cells past edge cell i.',
           '#define ASHEN_EDGE_DEPTH %d' % DEPTH, '']
    entries = []
    for (lid, side), strip in sorted(STRIPS.items()):
        name = 'sAshenEdge_%s_%s' % (lid[len('LAYOUT_'):].title().replace('_', ''), side)
        flat = [v for col in strip for v in col]
        out.append('static const u16 %s[] = {' % name)
        for i in range(0, len(flat), 16):
            out.append('    ' + ', '.join(str(v) for v in flat[i:i + 16]) + ',')
        out.append('};')
        entries.append('    {%s, ASHEN_EDGE_%s, %d, %s},' % (lid, side.upper(), len(strip), name))
    out += ['', 'enum { ASHEN_EDGE_UP, ASHEN_EDGE_DOWN, ASHEN_EDGE_LEFT, ASHEN_EDGE_RIGHT };', '',
            'static const struct AshenEdgeStrip { u16 layoutId; u8 side; u16 length; const u16 *cells; } sAshenEdgeStrips[] = {']
    out += entries + ['};']
    open('src/data/ashen_edge_extend.h', 'w').write('\n'.join(out) + '\n')
    for lid in sorted(seen): print('%-34s %s  (%s)' % (lid, [s for s, b in BITS.items() if seen[lid] & b], ', '.join(m for l2, _, m in rows if l2 == lid)))


if __name__ == '__main__':
    main()
