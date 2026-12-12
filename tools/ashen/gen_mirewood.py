"""Mirewood, redrawn (art sweep). Run from repo root, AFTER gen_postgame_mire.py (which still builds LAYOUT_MIREWOOD from
vanilla Route 119 rows 86-139 and writes the map's events). Re-runnable: drawn from scratch.

Old: the bottom of Route 119 as-is (the river, the bridge, the Weather Institute's meadow). New (40x54, same
LAYOUT_MIREWOOD on General + gTileset_Mirewood, primary pieces only): the swamp where Halcyon drained the Core's coolant.
  Rows 2-21, THE BLACK POOL: a wide still pool under the north tree line; a raft-only islet in it (MAELIS / VOSS 12,18,
     ENTEI / PECHARUNT on the same tile, the Focus Sash 11,13). A reed bank runs round the north shore from the west
     bank (Ash Candy 4,10) to the east bank (Black Sludge 8,3, Toxic Orb 36,3, the lookout / sampler 35,6 facing the
     water, CASK / TOLLAN 30,14 watching the bank path).
  Rows 20-26, THE PUMP HOUSE: Fern's field station (General house, door 33,23) at the end of the east trail (rows
     24-25); the burner / volunteer 23,24 stands on the trail looking at the pool.
  Rows 22-53, THE MARSH: the trail from the tunnel (arrow warp 17-19,53) north through reeds and pools; TALLOW / MARSH
     19,27 faces down the trail; a west trail (rows 38-39) to BRACKEN / SEDGE 10,38 and the south-west pools (PP Max
     6,44); an east pocket of reeds (Assault Vest 37,30, hidden Big Nugget 26,34); the student 16,51 by the way out.
After it: gen_seam_tiles is not needed (no connections); check_maps, check_reach.
"""
import json, os, random, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autotile import Autotiler, vanilla_cells

W, H = 40, 54
rnd = random.Random(119)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL, SAND, WATER = cell(0x001), cell(0x00D), cell(0x124), cell(0x170, 0, 1)

# ---------------- water ----------------
land = [[True] * W for _ in range(H)]
def water(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): land[y][x] = False
def island(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): land[y][x] = True
water(8, 5, 28, 19)                                 # the black pool
water(2, 5, 7, 9)                                   # its west arm (the shelf below it is raft only)
# marsh pools
water(8, 44, 12, 48); water(24, 40, 28, 43); water(31, 45, 35, 48); water(30, 30, 33, 32); water(8, 28, 11, 30)

# ---------------- shores (beach rules from vanilla Route 115 / 104 / 109 / 103: mud flats) ----------------
at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
for name, w, h in (('Route102', 50, 20), ('Route120', 40, 100)):
    V, VW, VH = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
    at.learn(V, VW, VH, only=lambda x, y, V=V, VW=VW, VH=VH: all(
        (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))
mask = [['L' if land[y][x] else 'W' for x in range(W)] for y in range(H)]
out = [[GRASS if land[y][x] else WATER for x in range(W)] for y in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        v = at.pick(mask, x, y)
        if v is not None: put(x, y, v, 'shore')
for y in range(H):
    for x in range(W):
        if not land[y][x] and (x, y) not in kind: kind[(x, y)] = 'water'

# ---------------- open ground (everything else is forest) ----------------
openc = [[False] * W for _ in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)): openc[y][x] = True
carve(8, 2, 37, 22)            # the pool and its banks
carve(2, 4, 7, 17)             # the west arm and the shelf below it (raft only: the pool's west bank and trees close it)
carve(16, 22, 21, 53)          # the trail from the tunnel
carve(16, 22, 37, 27)          # the east trail and the pump house
carve(26, 26, 37, 36)          # the east reed pocket
carve(2, 36, 21, 51)           # the west trail and the south-west pools
carve(22, 36, 37, 51)          # the south-east marsh
carve(4, 26, 13, 33)           # a hollow in the west wood (pool)
carve(12, 32, 15, 35)          #   and its way out to the west trail
# trees: 2x2 blocks on an even grid, a block only where all four cells are forest
tree = set()
for by in range(0, H, 2):
    for bx in range(0, W, 2):
        cells = [(bx + dx, by + dy) for dy in (0, 1) for dx in (0, 1)]
        if all(0 <= x < W and 0 <= y < H and land[y][x] and not openc[y][x] and (x, y) not in kind for x, y in cells):
            tree |= set(cells)
for by in range(0, H, 2):          # the edge of the map is always wood (two trees deep), except the way out
    for bx in range(0, W, 2):
        if (bx in (0, W - 2) or by in (0, H - 2)) and not (by == H - 2 and 16 <= bx <= 20):
            for dy in (0, 1):
                for dx in (0, 1):
                    tree.add((bx + dx, by + dy)); kind.pop((bx + dx, by + dy), None)
for (x, y) in ((6, 18), (7, 18), (6, 19), (7, 19)):   # closes the shelf off from the south bank
    tree.add((x, y)); kind.pop((x, y), None)
for (x, y) in tree:
    T = lambda dx, dy: (x + dx, y + dy) in tree or not (0 <= x + dx < W and 0 <= y + dy < H)
    if y % 2 == 0: m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
    else: m = (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
    put(x, y, cell(m[x % 2], 1), 'wood')

# ---------------- trails ----------------
road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(17, 46, 19, 52); R(18, 22, 19, 46)           # from the tunnel north to the pool
R(18, 24, 34, 25)                               # east to the pump house
R(33, 23, 33, 23)
R(30, 2, 31, 23)                                # north along the east bank
R(4, 38, 17, 39)                                # the west trail
for (x, y) in road:
    if (x, y) in kind and kind[(x, y)] != 'grass': continue
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= y + dy < H)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# ---------------- the pump house (General primary house, door 33,23) ----------------
HOUSE = [[0x008, 0x009, 0x009, 0x00A], [0x010, 0x011, 0x011, 0x012], [0x018, 0x019, 0x00B, 0x01A],
         [0x020, 0x021, 0x013, 0x022]]
for dy, row in enumerate(HOUSE):
    for dx, m in enumerate(row):
        put(32 + dx, 20 + dy, cell(m, 1, 0), 'house')

# ---------------- ground: reeds, mud, the islet ----------------
for y in range(H):
    for x in range(W):
        if (x, y) in kind or not land[y][x]: continue
        if x <= 7 and 10 <= y <= 17:                    # the shelf: mud with a few reeds
            put(x, y, TALL if rnd.random() < 0.3 and (x, y) != (4, 12) else SAND, 'islet')
        elif any((x + dx, y + dy) in road for dx in (-1, 0, 1) for dy in (-1, 0, 1)) or (31 <= x <= 37 and 2 <= y <= 9):
            put(x, y, GRASS, 'grass')                  # trodden ground beside the trails, the lookout's bank
        else:
            put(x, y, TALL if rnd.random() < 0.85 else GRASS, 'reeds')
# the arrow warp back to the tunnel (pale trodden ground, Fortree 782/783)
for x, m in ((17, 782), (18, 783), (19, 783)):
    put(x, H - 1, cell(m, 0, 3), 'warp')

ev_free = [(16, 51), (8, 3), (36, 3), (2, 16), (6, 44), (4, 15), (37, 30), (19, 27), (30, 14), (10, 38), (23, 24),
           (35, 6), (4, 12), (26, 34), (33, 24)]
for (x, y) in ev_free:
    assert kind[(x, y)] in ('grass', 'reeds', 'islet', 'road', 'shore'), ((x, y), kind[(x, y)])
    if kind[(x, y)] == 'shore': assert out[y][x] >> 12 != 1, (x, y)

open('data/layouts/Mirewood/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/Mirewood/map.json'; dj = json.load(open(p))
POS = {'LOCALID_MIRE_BLACK_SLUDGE': (8, 3), 'LOCALID_MIRE_TOXIC_ORB': (36, 3), 'LOCALID_MIRE_FOCUS_SASH': (2, 16),
       'LOCALID_MIRE_PP_MAX': (6, 44), 'LOCALID_MIRE_ASH_CANDY': (4, 15), 'LOCALID_MIRE_ASSAULT_VEST': (37, 30),
       'LOCALID_MIRE_MAELIS': (4, 12), 'LOCALID_MIRE_ENTEI': (4, 12), 'LOCALID_MIRE_VOSS': (4, 12),
       'LOCALID_MIRE_PECHARUNT': (4, 12)}
for o in dj['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
for b in dj['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 26, 34
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok')
