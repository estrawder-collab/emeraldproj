"""check_routes.py [MAP...] — ledge-aware, one-way reachability between every pair of a map's entrances (warps + connection edges).
Reports pairs that worked before the art pass (git d425e1a4~1) but not now (LOST), and, for maps with new layouts, every pair
that fails. Expected leftovers: Brineworks edge_up (north fence, opens at 39), Relay_Entrance (barrier), HollowRoad (the
route runs through Hollow Wood; its south pieces are joined one-way by ledges)."""
import json, re, struct, subprocess, sys
from collections import deque
sys.path.insert(0, 'tools/ashen')
from mapedit import _ts_dir
from gen_ruins import ingame_layouts
src = open('include/constants/metatile_behaviors.h').read()
NAMES = re.findall(r'^\s*(MB_\w+),', src, re.M)
LJ = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
_attr = {}
def attrs(ts):
    if ts not in _attr:
        r = open(_ts_dir(ts) + '/metatile_attributes.bin', 'rb').read(); _attr[ts] = struct.unpack('<%dH' % (len(r) // 2), r)
    return _attr[ts]
JUMP = {'MB_JUMP_SOUTH': (0, 1), 'MB_JUMP_NORTH': (0, -1), 'MB_JUMP_EAST': (1, 0), 'MB_JUMP_WEST': (-1, 0)}
def grid(lid, rev=None):
    L = LJ[lid]; W, H = L['width'], L['height']
    if rev:
        r = subprocess.run(['git', 'show', '%s:%s' % (rev, L['blockdata_filepath'])], capture_output=True)
        if r.returncode: return None
        b = r.stdout
        if len(b) < W * H * 2: return None
    else:
        b = open(L['blockdata_filepath'], 'rb').read()
    a = struct.unpack('<%dH' % (W * H), b[:W * H * 2])
    pa, sa = attrs(L['primary_tileset']), attrs(L['secondary_tileset'])
    def cell(x, y):
        v = a[y * W + x]; m = v & 0x3FF
        at = (pa[m] if m < 512 else (sa[m - 512] if m - 512 < len(sa) else 0)) & 0xFF
        return (v >> 10) & 3, v >> 12, NAMES[at] if at < len(NAMES) else ''
    return W, H, cell
def reach(g, starts, blocked=frozenset()):
    W, H, cell = g
    seen = set(); q = deque()
    for (x, y) in starts:
        c, e, b = cell(x, y)
        s = (x, y, e); seen.add(s); q.append(s)
    while q:
        x, y, z = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H) or (nx, ny) in blocked: continue
            c, e, b = cell(nx, ny)
            if b in JUMP:
                if JUMP[b] == (dx, dy):
                    lx, ly = nx + dx, ny + dy
                    if 0 <= lx < W and 0 <= ly < H:
                        lc, le, lb = cell(lx, ly)
                        if lc == 0 and le != 1 and (lx, ly, le) not in seen:
                            seen.add((lx, ly, le)); q.append((lx, ly, le))
                continue
            if c != 0 or e == 1: continue
            if not (e in (0, 15) or z == 0 or e == z): continue
            nz = z if e == 15 else e
            if (nx, ny, nz) not in seen: seen.add((nx, ny, nz)); q.append((nx, ny, nz))
    return {(x, y) for x, y, _ in seen}
def entrances(m, g):
    W, H, cell = g
    j = json.load(open('data/maps/%s/map.json' % m))
    ents = {}
    for i, w in enumerate(j.get('warp_events') or []):
        x, y = w['x'], w['y']
        e = {(x, y)}
        if cell(x, y)[0] != 0:      # a door in a wall: you stand below (or beside) it
            e |= {(x + dx, y + dy) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1))
                  if 0 <= x + dx < W and 0 <= y + dy < H and cell(x + dx, y + dy)[0] == 0}
        ents['warp%d' % i] = e
    for c in j.get('connections') or []:
        d = c['direction']
        if d not in ('up', 'down', 'left', 'right'): continue
        cells = [(x, 0) for x in range(W)] if d == 'up' else [(x, H - 1) for x in range(W)] if d == 'down' else \
                [(0, y) for y in range(H)] if d == 'left' else [(W - 1, y) for y in range(H)]
        cells = {p for p in cells if cell(*p)[0] == 0 and cell(*p)[1] != 1}
        if cells: ents['edge_' + d] = cells
    return ents
def matrix(m, g):
    ents = entrances(m, g); out = {}
    for a, sa in ents.items():
        R = reach(g, sa)
        for b, sb in ents.items():
            if a != b: out[(a, b)] = bool(R & sb)
    return out
if __name__ == '__main__':
    groups = json.load(open('data/maps/map_groups.json'))
    maps = sys.argv[1:] or groups['gMapGroup_AshenRequiem']
    for m in maps:
        j = json.load(open('data/maps/%s/map.json' % m)); lid = j['layout']
        now = grid(lid)
        M = matrix(m, now)
        bad = [k for k, v in M.items() if not v]
        old = grid(lid, 'd425e1a4~1')
        if old is not None and old[0] == now[0] and old[1] == now[1]:
            O = matrix(m, old)
            lost = [k for k in bad if O.get(k)]
            if lost: print(m, 'LOST since art pass:', lost)
        elif bad:
            print(m, '(new layout) cannot go:', bad)
