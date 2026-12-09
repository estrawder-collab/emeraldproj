"""reach.py LAYOUT_ID sx sy [z] — on-foot reachability with Gen 3 elevation rules (0 and 15 tiles connect to any level, a 0 tile resets the walker to 0,
1 = water is excluded). Imported by other tools: reachable(layout_id, starts) -> set of (x, y)."""
import json, struct, sys
from collections import deque

def load(layout_id):
    L = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}[layout_id]
    W, H = L['width'], L['height']
    a = struct.unpack('<%dH' % (W * H), open(L['blockdata_filepath'], 'rb').read()[:W * H * 2])
    return W, H, a

def reachable(layout_id, starts, blocked=()):
    W, H, a = load(layout_id)
    def tile(x, y):
        v = a[y * W + x]; return (v >> 10) & 3, v >> 12
    seen_xy, seen, q = set(), set(), deque()
    for x, y, *z in starts:
        s = (x, y, z[0] if z else tile(x, y)[1]); seen.add(s); q.append(s); seen_xy.add((x, y))
    while q:
        x, y, z = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H) or (nx, ny) in blocked: continue
            c, e = tile(nx, ny)
            if c != 0 or e == 1: continue
            if not (e in (0, 15) or z == 0 or e == z): continue
            nz = z if e == 15 else e  # stepping on elevation 0 drops the player to 0 (ObjectEventUpdateElevation)
            if (nx, ny, nz) not in seen:
                seen.add((nx, ny, nz)); seen_xy.add((nx, ny)); q.append((nx, ny, nz))
    return seen_xy

if __name__ == '__main__':
    lid, sx, sy = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    z = [int(sys.argv[4])] if len(sys.argv) > 4 else []
    r = reachable(lid, [(sx, sy, *z)])
    print(len(r), 'tiles reachable')
