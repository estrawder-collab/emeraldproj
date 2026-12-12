"""Pylon Walk, redrawn (route redesign, tier 2). Run from repo root. Re-runnable (the layout is drawn from scratch; the
pond is stamped from the old Route 102 layout at REV; the pylon art is (re)drawn into the map's own tileset copy).

Old: Route 102 as-is. New (50x20): the dead monorail line's steel pylons stride along the north meadow, wires strung between
them; one has toppled across the meadow and the wire hangs loose from its neighbour. The road comes in from the Old Quarter on
rows 6-7, drops at x 21-22 and runs east on rows 12-13 to the Skyway. South of it: a scorched meadow of tall grass with a pond,
burnt trees and two berry trees. Halcyon's men watch the east end.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from own_tileset import ensure_own_tileset
from gen_ruins import ingame_layouts

REV = 'da767010'
W, H = 50, 20
old = subprocess.run(['git', 'show', '%s:data/layouts/Route102/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(102)

layout_id, label = ensure_own_tileset('PylonWalk')
from tsedit import TilesetEditor
from mapedit import _ts_dir
d = _ts_dir(label)
# start the art from the Petalburg copy as it was at REV, so a re-run doesn't pile up pylons
for f in ('tiles.png', 'metatiles.bin', 'metatile_attributes.bin'):
    blob = subprocess.run(['git', 'show', '%s:data/tilesets/secondary/petalburg/%s' % (REV, f)], capture_output=True,
                          check=True).stdout
    open(os.path.join(d, f), 'wb').write(blob)

# ---------------- pylon art ----------------
# protect every metatile the old map used (the new map only uses those, plus the new art): start from its old blocks
open('data/layouts/PylonWalk/map.bin', 'wb').write(old)
ed = TilesetEditor('gTileset_General', label, set(ingame_layouts()) | {layout_id})
P = 3                                         # palette 3: white 1, greys 2-5, outline 8
OUT, LIGHT, MID, DARK = 8, 2, 4, 5
def pylon_image():
    """32x48 colour indices: a lattice tower with a crossarm."""
    img = [[0] * 32 for _ in range(48)]
    mask = {}
    def plot(x, y, c):
        if 0 <= x < 32 and 0 <= y < 48: mask[(x, y)] = c
    def line(x0, y0, x1, y1, c, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0)) or 1
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n); y = round(y0 + (y1 - y0) * i / n)
            for k in range(w): plot(x + k, y, c)
    line(4, 47, 13, 9, MID, 2); line(26, 47, 18, 9, MID, 2)            # legs
    line(13, 9, 15, 2, MID, 2); line(18, 9, 16, 2, MID, 2)             # peak
    for y0, y1 in ((12, 22), (22, 33), (33, 46)):                      # X bracing between the legs
        xl0 = 4 + (13 - 4) * (47 - y0) / 38; xr0 = 26 - (26 - 18) * (47 - y0) / 38
        xl1 = 4 + (13 - 4) * (47 - y1) / 38; xr1 = 26 - (26 - 18) * (47 - y1) / 38
        line(round(xl0) + 1, y0, round(xr1), y1, LIGHT); line(round(xr0), y0, round(xl1) + 1, y1, LIGHT)
        line(round(xl0) + 1, y0, round(xr0), y0, DARK)
    for y in (7, 8): line(1, y, 30, y, MID)                            # crossarm
    for x in (2, 29): plot(x, 9, DARK); plot(x, 10, DARK)              # insulators
    for (x, y), c in mask.items(): img[y][x] = c
    for (x, y) in list(mask):                                          # outline
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in mask and 0 <= x + dx < 32 and 0 <= y + dy < 48 and img[y + dy][x + dx] == 0:
                img[y + dy][x + dx] = OUT
    return img
PYL = pylon_image()
grass = ed.meta(0x001)[:4]
def cell_from(img, cx, cy):
    pix = [[img[cy * 16 + y][cx * 16 + x] for x in range(16)] for y in range(16)]
    return ed.new_metatile(list(grass) + ed.put_layer(pix, [P] * 4), 0x1000)      # COVERED: drawn over the player
PYLON = [[cell_from(PYL, cx, cy) for cx in range(2)] for cy in range(3)]
LYING = [[PYL[47 - x][y] for x in range(48)] for y in range(32)]                 # toppled: rotated, top to the right
FALLEN = [[cell_from(LYING, cx, cy) for cx in range(3)] for cy in range(2)]
def wire_pix(slack=0):
    pix = [[0] * 16 for _ in range(16)]
    for x in range(16):
        for y in (7 + slack, 10 + slack):
            pix[y][x] = OUT
    return pix
WIRE = ed.new_metatile(list(grass) + ed.put_layer(wire_pix(), [P] * 4), 0x1000)
def loose_pix():                                                                  # the broken end hanging down
    pix = [[0] * 16 for _ in range(16)]
    for x in range(16):
        y = 7 + x * 7 // 15
        pix[y][x] = OUT
        if x < 9: pix[10][x] = OUT
    return pix
LOOSE = ed.new_metatile(list(grass) + ed.put_layer(loose_pix(), [P] * 4), 0x1000)
ed.save()

# ---------------- layout ----------------
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
out = [[cell(0x001)] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k

tree = set()
def forest(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): tree.add((x, y))
forest(0, 0, W - 1, 1); forest(0, 18, W - 1, 19)
forest(0, 0, 1, 4); forest(0, 9, 1, 19); forest(W - 2, 0, W - 1, 8); forest(W - 2, 15, W - 1, 19)
forest(14, 14, 17, 17); forest(38, 2, 41, 3); forest(46, 14, 47, 17)
CHAR = {0x1D4: 0x22B, 0x1D5: 0x22D, 0x1DC: 0x22C, 0x1DD: 0x22E}
for (x, y) in tree:
    T = lambda dx, dy: (x + dx, y + dy) in tree or not (0 <= x + dx < W and 0 <= y + dy < H)
    m = ((0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)) if y % 2 == 0 else \
        ((0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7))
    m = m[x % 2]
    if m in CHAR and rnd.random() < 0.45: m = CHAR[m]
    put(x, y, cell(m, 1), 'tree')

road = set()
def R(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
R(0, 6, 22, 7); R(21, 6, 22, 13); R(21, 12, W - 1, 13)
for (x, y) in road:
    Rr = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
    row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
    put(x, y, cell(row[0] if not w else row[2] if not e else row[1]), 'road')

# pond, stamped from the old map
for j in range(6):
    for i in range(7):
        put(3 + i, 10 + j, ov(40 + i, 1 + j), 'pond')

# the pylon line
STAND = [3, 11, 27, 35, 43]
for px in STAND:
    for cy in range(3):
        for cx in range(2):
            put(px + cx, 2 + cy, cell(PYLON[cy][cx], 1), 'pylon')
for cy in range(2):
    for cx in range(3):
        put(18 + cx, 3 + cy, cell(FALLEN[cy][cx], 1), 'pylon')
for x0, x1 in ((1, 2), (5, 10), (29, 34), (37, 42), (45, W - 2)):
    for x in range(x0, x1 + 1):
        if (x, 2) not in kind: put(x, 2, cell(WIRE), 'wire')
for x in range(13, 16): put(x, 2, cell(WIRE), 'wire')
put(16, 2, cell(LOOSE), 'wire')
for x in range(24, 27): put(x, 2, cell(WIRE), 'wire')                # the far side of the fallen span
put(23, 2, cell(LOOSE), 'wire')

# ground cover: tall grass and scorch
def tall(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) not in kind: put(x, y, cell(0x00D), 'tall')
tall(5, 3, 10, 4); tall(28, 3, 34, 5); tall(11, 9, 19, 11); tall(24, 15, 36, 17); tall(37, 6, 47, 9); tall(1, 16, 8, 17)
SCORCH = [0x234, 0x236, 0x238, 0x23A, 0x240]
for y in range(H):
    for x in range(W):
        if (x, y) not in kind and rnd.random() < 0.10: put(x, y, cell(rnd.choice(SCORCH)), 'scorch')
for (x, y) in ((20, 15), (34, 9), (12, 14)):                         # lone burnt trees
    for (dx, dy, m) in ((0, 0, 0x22B), (1, 0, 0x22D), (0, 1, 0x22C), (1, 1, 0x22E)):
        put(x + dx, y + dy, cell(m, 1), 'tree')

put(23, 17, ov(24, 2), 'soil'); put(24, 17, ov(25, 2), 'soil')     # berry soil from the old map
SIGNS = {'PylonWalk_EventScript_WestSign': (3, 8), 'PylonWalk_EventScript_EastSign': (46, 11)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')
ld = 'data/layouts/PylonWalk/map.bin'
open(ld, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/PylonWalk/map.json'; dj = json.load(open(p))
POS = {'LOCALID_PYLON_PHIL': (12, 5, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_PYLON_MARIS': (31, 10, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_PYLON_DORAN': (44, 15, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_PYLON_JENNA': (36, 6, 'MOVEMENT_TYPE_FACE_DOWN_AND_RIGHT'),
       'LOCALID_PYLON_KID': (28, 6, 'MOVEMENT_TYPE_LOOK_AROUND'),
       'LOCALID_PYLON_SCAVENGER': (20, 8, 'MOVEMENT_TYPE_WANDER_AROUND'),
       'LOCALID_PYLON_ITEM_HYPER_POTION': (10, 16, None),
       'LOCALID_PYLON_BERRY_TREE_6': (23, 17, None), 'LOCALID_PYLON_BERRY_TREE_7': (24, 17, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = 16, 10; bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok', layout_id, label)
