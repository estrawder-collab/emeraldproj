"""autotile.py — learn shore/edge pieces from vanilla layouts and paint new layouts from a class mask.

    from autotile import Autotiler, vanilla_cells
    at = Autotiler(classify)                    # classify(cell_value) -> class letter, e.g. 'W' water / 'L' land
    at.learn(*vanilla_cells('data/layouts/Route110/map.bin', 40, 100))
    v = at.pick(mask, x, y)                     # cell value (metatile | col<<10 | elev<<12) for mask[y][x], or None

The key of a cell is its own class plus the classes of its 8 neighbours (off-map = same as the cell). pick() returns the
most common vanilla cell for that key; an unseen key falls back to the closest seen key of the same centre class
(orthogonal mismatches cost 3, diagonal 1). Interior cells (all neighbours the same class) return None so the caller fills
them its own way."""
import struct, subprocess
from collections import Counter, defaultdict

DIRS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1]

def vanilla_cells(path, W, H, rev='d425e1a4~1'):
    b = subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, check=True).stdout
    a = struct.unpack('<%dH' % (W * H), b[:W * H * 2])
    return [[a[y * W + x] for x in range(W)] for y in range(H)], W, H

class Autotiler:
    def __init__(self, classify):
        self.classify = classify
        self.table = defaultdict(Counter)

    @staticmethod
    def key(mask, x, y):
        H, W = len(mask), len(mask[0]); c = mask[y][x]
        return (c,) + tuple(mask[y + dy][x + dx] if 0 <= x + dx < W and 0 <= y + dy < H else c for dx, dy in DIRS)

    def learn(self, cells, W, H, only=None, value_ok=None):
        mask = [[self.classify(cells[y][x]) for x in range(W)] for y in range(H)]
        for y in range(H):
            for x in range(W):
                if only and not only(x, y): continue
                if value_ok and not value_ok(cells[y][x]): continue
                k = self.key(mask, x, y)
                if all(n == k[0] for n in k[1:]): continue
                self.table[k][cells[y][x]] += 1
        return self

    def pick(self, mask, x, y):
        k = self.key(mask, x, y)
        if all(n == k[0] for n in k[1:]): return None
        if k in self.table: return self.table[k].most_common(1)[0][0]
        best, bd = None, 1e9
        for k2, cnt in self.table.items():
            if k2[0] != k[0]: continue
            d = sum(w for w, a, b in zip(WEIGHT, k[1:], k2[1:]) if a != b)
            if d < bd or (d == bd and sum(cnt.values()) > sum(self.table[best].values())): best, bd = k2, d
        return self.table[best].most_common(1)[0][0] if best else None
