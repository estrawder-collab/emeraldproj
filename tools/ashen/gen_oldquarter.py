"""Old Quarter, redrawn (city redesign tier 1). Run from repo root. Re-runnable: the Petalburg tileset is reset from REV
first, stamps come from the Petalburg layout at REV, and the new layout is LAYOUT_OLD_QUARTER.

Old: Petalburg's plan (two ponds, gym in the middle). New (36x30): a cathedral precinct. Osric's cathedral (the gym)
heads a paved forecourt at the top; the Hollow Road comes in on the west (rows 12-13) and the road leaves for Pylon Walk
on the east (rows 16-17). West: the ossuary (old house) in its churchyard. South-west: the walled graveyard (new
gravestone metatiles drawn into gTileset_Petalburg: headstones, stone crosses, broken stones). North-east: a memorial
garden of crosses and flowers. East: clinic and mart by the east gate. South-east: two burnt houses on a lane above the
old baptismal pool. Burn-zone scars (charred trees, scorched grass and road) are sprinkled with the gen_scars pieces.
After it: gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach.
"""
import json, os, random, struct, subprocess, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REV = 'd51cbb9d'
TS_FILES = ['data/tilesets/secondary/petalburg/tiles.png', 'data/tilesets/secondary/petalburg/metatiles.bin',
            'data/tilesets/secondary/petalburg/metatile_attributes.bin']
subprocess.run(['git', 'checkout', REV, '--'] + TS_FILES, check=True)

from tsedit import TilesetEditor
from gen_ruins import ingame_layouts

OW = 30
old = subprocess.run(['git', 'show', '%s:data/layouts/PetalburgCity/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * OW + x) * 2)[0]
CE = defaultdict(Counter)
for y in range(30):
    for x in range(OW):
        v = ov(x, y); CE[v & 0x3FF][v >> 10] += 1
SOLID = {0x1D4, 0x1D5, 0x1DC, 0x1DD, 0x1D6, 0x1D7, 0x1E4, 0x1E5, 0x1E6, 0x1E7, 0x23C, 0x23D, 0x23E, 0x23F, 0x24C,
         0x254, 0x22B, 0x22C, 0x22D, 0x22E, 0x231}
def mt(m, col=None):
    if col is None:
        col = 1 if m in SOLID else (CE[m].most_common(1)[0][0] & 3 if CE[m] else 0)
    return m | (col << 10) | (3 << 12)

W, H = 36, 30
rnd = random.Random(11)
GRASS = 0x001
out = [[mt(GRASS)] * W for _ in range(H)]
kind = [['grass'] * W for _ in range(H)]
def put(x, y, m, k=None, col=None):
    out[y][x] = mt(m, col)
    if k: kind[y][x] = k

# ---------------- gravestones (new metatiles) ----------------
ig = set(ingame_layouts()) - {'LAYOUT_OLD_QUARTER'} | {'LAYOUT_PETALBURG_CITY'}
ed = TilesetEditor('gTileset_General', 'gTileset_Petalburg', ig)
P = 3            # palette 3: greys 2-5, dark 8, greens 6/7/15
OUTL, HI, BASE, MID, SHD, DARKG = 8, 2, 3, 4, 5, 6
def headstone(broken=False):
    pix = [[0] * 16 for _ in range(16)]
    mask = set()
    for y in range(2, 14):
        x0, x1 = (6, 9) if y == 2 else (5, 10) if y == 3 else (4, 11)
        for x in range(x0, x1 + 1):
            if broken and y < 8 and x > 4 + (y - 2) * 1.2 + 3:
                continue
            mask.add((x, y))
    for (x, y) in mask:
        edge = any((x + dx, y + dy) not in mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        pix[y][x] = OUTL if edge else (HI if (x - 1, y) not in mask or (x - 2, y) not in mask else
                                         SHD if (x + 2, y) not in mask else MID if y >= 12 else BASE)
    if not broken:
        for y in range(5, 10): pix[y][7] = pix[y][8] = SHD
        for x in range(6, 10): pix[6][x] = SHD
    else:
        for (x, y) in [(12, 12), (13, 12), (12, 13), (13, 13), (11, 13)]: pix[y][x] = MID
        pix[11][13] = OUTL; pix[13][14] = OUTL
    for x in range(5, 13): pix[14][x] = pix[14][x] or DARKG
    for y in range(6, 14): pix[y][12] = pix[y][12] or DARKG
    return pix
def cross():
    pix = [[0] * 16 for _ in range(16)]
    mask = {(x, y) for y in range(1, 14) for x in (7, 8)} | {(x, y) for y in (4, 5) for x in range(4, 12)} | \
           {(x, 13) for x in range(5, 11)} | {(x, 12) for x in range(6, 10)}
    for (x, y) in mask:
        edge = any((x + dx, y + dy) not in mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        pix[y][x] = OUTL if edge else HI if (x - 1, y) not in mask else BASE
    for x in range(5, 13): pix[14][x] = pix[14][x] or DARKG
    for y in range(3, 14): pix[y][9] = pix[y][9] or DARKG
    return pix
grass_bottom = ed.meta(GRASS)[:4]
def grave_meta(pix):
    top = ed.put_layer(pix, [P] * 4)
    return ed.new_metatile(list(grass_bottom) + top, 0x1000)      # behavior 0, layer type COVERED
GRAVES = [grave_meta(headstone()), grave_meta(headstone()), grave_meta(cross()), grave_meta(headstone(True))]
ed.save()

# ---------------- forest frame ----------------
tree = [[False] * W for _ in range(H)]
def forest(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): tree[y][x] = True
forest(0, 0, W - 1, 1); forest(0, 28, W - 1, 29)
forest(0, 0, 1, 11); forest(0, 14, 1, 29); forest(34, 0, 35, 15); forest(34, 19, 35, 29)
forest(17, 19, 20, 27)                                   # grove between the graveyard and the lane
forest(2, 2, 3, 3); forest(30, 2, 33, 3)
def draw_trees():
    for y in range(H):
        for x in range(W):
            if not tree[y][x]: continue
            T = lambda dx, dy: not (0 <= x + dx < W and 0 <= y + dy < H) or tree[y + dy][x + dx]
            L = (x % 2 == 0)
            if y % 2 == 0:
                m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
            else:
                m = (0x1CE, 0x1CF) if not T(0, -1) else (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
            put(x, y, m[0] if L else m[1], 'tree', 0 if m[0] == 0x1CE else 1)

# ---------------- roads ----------------
road = set()
def rect(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): road.add((x, y))
rect(0, 12, 24, 13)          # Hollow Road in from the west
rect(23, 12, 24, 17)         # down to the east road
rect(23, 16, 35, 17)         # out to Pylon Walk
rect(13, 8, 23, 11)          # cathedral forecourt
rect(9, 14, 10, 26)          # graveyard aisle (through the gate)
rect(5, 7, 7, 11)            # ossuary walk
rect(26, 18, 27, 21); rect(22, 22, 31, 22)   # lane to the burnt houses
rect(26, 15, 26, 15); rect(30, 14, 30, 15)   # clinic / mart steps
def draw_roads():
    for (x, y) in road:
        R = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
        n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
        row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
        put(x, y, row[0] if not w else row[2] if not e else row[1], 'road', 0)

# ---------------- stamps ----------------
def stamp(ox, oy, w, h, nx, ny, k='bldg'):
    for j in range(h):
        for i in range(w):
            out[ny + j][nx + i] = ov(ox + i, oy + j); kind[ny + j][nx + i] = k

def hedge_ring(x0, y0, x1, y1, gates=()):
    """Top row of hedge with gate gaps, sides down to y1 ending in caps; open at the bottom."""
    for x in range(x0, x1 + 1):
        if x in gates: continue
        if x == x0 or (x - 1) in gates: m = 0x23C
        elif x == x1 or (x + 1) in gates: m = 0x23E
        else: m = 0x23D
        put(x, y0, m, 'hedge', 1)
    posts = [x0, x1] + [g - 1 for g in gates if g - 1 not in gates] + [g + 1 for g in gates if g + 1 not in gates]
    for x in set(posts):
        bottom = y1 if x in (x0, x1) else y0 + 1
        for y in range(y0 + 1, bottom + 1):
            put(x, y, 0x254 if y == bottom else 0x24C, 'hedge', 1)

draw_trees()
draw_roads()

# the cathedral (gym building), door (18,7)
stamp(12, 4, 6, 5, 15, 3)
for x in range(13, 24):
    if kind[8][x] == 'road' and x != 18: pass
# flower beds flanking the forecourt
for (x, y) in [(13, 9), (14, 9), (22, 9), (23, 9), (13, 10), (23, 10)]:
    put(x, y, 0x004, 'flower', 0)
# the ossuary (old Wally house), door (6,6), in its churchyard
stamp(5, 2, 5, 4, 4, 3)
for (x, y) in [(4, 7), (8, 7), (4, 8), (3, 9), (8, 9)]:
    put(x, y, 0x004, 'flower', 0)
churchyard = [(10, 3), (12, 3), (10, 5), (12, 5), (10, 7), (12, 7), (10, 9), (12, 9)]
# clinic (PC, door 26,14) and mart (door 30,13)
stamp(19, 13, 4, 4, 25, 11)
stamp(24, 10, 4, 3, 29, 11)
# the burnt houses on the lane, doors (23,21) and (29,21)
stamp(9, 16, 4, 4, 22, 18, 'ruin')
stamp(19, 21, 4, 4, 28, 18, 'ruin')
# the baptismal pool (rows 23-26), shore row 27
for x in range(21, 33):
    put(x, 23, 0x0B0 if x == 21 else 0x0B2 if x == 32 else 0x0B1, 'water', 0)
    for y in range(24, 27):
        put(x, y, 0x0B8 if x == 21 else 0x0BA if x == 32 else 0x0A1, 'water', 0 if x in (21, 32) else 1)
    put(x, 27, 0x002, 'grass', 0)
for x in range(21, 33):
    out[24][x] = out[24][x] & 0x3FF | ((1 if 21 < x < 32 else 0) << 10) | (1 << 12 if 21 < x < 32 else 3 << 12)
    for y in (25, 26):
        out[y][x] = out[y][x] & 0x3FF | ((1 if 21 < x < 32 else 0) << 10) | (1 << 12 if 21 < x < 32 else 3 << 12)

# the graveyard: hedge wall rows 15-27, gate x 9-10
hedge_ring(3, 15, 16, 27, gates=(9, 10))
for (x, y) in [(9, 15), (10, 15)]: put(x, y, 0x121, 'road', 0)
graves = []
for y in (17, 19, 21, 23, 25):
    for x in (5, 7, 12, 14):
        graves.append((x, y))
# memorial garden (NE): hedge ring rows 4-9, gate x 27-28
hedge_ring(24, 4, 32, 9, gates=(28,))
memorial = [(26, 6), (30, 6), (26, 8), (30, 8)]
for (x, y) in [(28, 6), (27, 7), (29, 7), (28, 8), (27, 5), (29, 5)]:
    put(x, y, 0x004, 'flower', 0)
for (x, y) in graves + churchyard:
    put(x, y, rnd.choice(GRAVES[:2] + [GRAVES[2], GRAVES[3]]), 'grave', 1)
for (x, y) in memorial:
    put(x, y, GRAVES[2], 'grave', 1)

# ---------------- scars ----------------
CHAR = {0x1D4: 0x22B, 0x1D5: 0x22D, 0x1DC: 0x22C, 0x1DD: 0x22E}
for y in range(0, H, 2):
    for x in range(0, W, 2):
        cells = [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
        if all(0 <= cx < W and 0 <= cy < H and (out[cy][cx] & 0x3FF) in CHAR for cx, cy in cells) and rnd.random() < 0.35:
            for cx, cy in cells: out[cy][cx] = mt(CHAR[out[cy][cx] & 0x3FF], 1)
GRASS_SCORCH = [0x234, 0x236, 0x238, 0x23A, 0x240]
PATH_SCORCH = {0x119: [0x23B, 0x242], 0x121: [0x241], 0x120: [0x237], 0x129: [0x235, 0x239]}
for y in range(H):
    for x in range(W):
        m = out[y][x] & 0x3FF
        if kind[y][x] == 'grass' and m == GRASS and rnd.random() < 0.10:
            put(x, y, rnd.choice(GRASS_SCORCH), None, 0)
        elif kind[y][x] == 'road' and m in PATH_SCORCH and rnd.random() < 0.10:
            put(x, y, rnd.choice(PATH_SCORCH[m]), None, 0)

# ---------------- signs ----------------
SIGNS = {'OldQuarter_EventScript_GymSign': (20, 8), 'OldQuarter_EventScript_CitySign': (3, 11),
         'OldQuarter_EventScript_OssuarySign': (8, 8)}
for x, y in SIGNS.values(): put(x, y, 0x003, 'sign', 1)

# ---------------- write layout ----------------
os.makedirs('data/layouts/OldQuarter', exist_ok=True)
open('data/layouts/OldQuarter/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open('data/layouts/OldQuarter/border.bin', 'wb').write(
    subprocess.run(['git', 'show', '%s:data/layouts/PetalburgCity/border.bin' % REV], capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != 'LAYOUT_OLD_QUARTER']
LJ['layouts'].append({'id': 'LAYOUT_OLD_QUARTER', 'name': 'OldQuarter_Layout', 'width': W, 'height': H,
                      'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Petalburg',
                      'border_filepath': 'data/layouts/OldQuarter/border.bin',
                      'blockdata_filepath': 'data/layouts/OldQuarter/map.bin', 'layout_version': 'emerald'})
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/OldQuarter/map.json'; d = json.load(open(p))
d['layout'] = 'LAYOUT_OLD_QUARTER'
POS = {'LOCALID_OLDQ_OSRIC': (4, 11), 'LOCALID_OLDQ_NUN': (11, 19), 'LOCALID_OLDQ_BOY': (24, 23),
       'LOCALID_OLDQ_BELLRINGER': (21, 10), 'LOCALID_OLDQ_ACOLYTE': (32, 15), 'LOCALID_OLDQ_GUARD': (5, 7),
       'LOCALID_OLDQ_ITEM_MAX_REVIVE': (28, 7), 'LOCALID_OLDQ_ITEM_ETHER': (4, 26)}
FACE = {'LOCALID_OLDQ_NUN': 'MOVEMENT_TYPE_FACE_LEFT', 'LOCALID_OLDQ_GUARD': 'MOVEMENT_TYPE_FACE_DOWN',
        'LOCALID_OLDQ_ACOLYTE': 'MOVEMENT_TYPE_FACE_DOWN', 'LOCALID_OLDQ_BOY': 'MOVEMENT_TYPE_FACE_DOWN'}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] in FACE: o['movement_type'] = FACE[o['local_id']]
WARPS = {'MAP_OLD_QUARTER_GYM': (18, 7), 'MAP_CATACOMBS_B1F': (6, 6), 'MAP_OLD_QUARTER_CLINIC': (26, 14),
         'MAP_OLD_QUARTER_MART': (30, 13)}
for w in d['warp_events']: w['x'], w['y'] = WARPS[w['dest_map']]
def trig(x, y, var, val, s): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': val, 'script': s}
east = [c for c in d['coord_events'] if c['script'].endswith('EastRoadClosed')]
vals = sorted({(c['var'], c['var_value']) for c in east})
d['coord_events'] = [trig(1, y, 'VAR_ASHEN_STORY', '23', 'OldQuarter_EventScript_ArrivalScene') for y in (12, 13)] + \
                    [trig(35, y, v, val, 'OldQuarter_EventScript_EastRoadClosed') for (v, val) in vals for y in (16, 17, 18)]
bg = []
def sign(x, y, s): bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
sign(23, 21, 'OldQuarter_EventScript_LockedDoor'); sign(29, 21, 'OldQuarter_EventScript_LockedDoor')
for x in (27, 28): sign(x, 14, 'Common_EventScript_ShowPokemonCenterSign')
for x in (31, 32): sign(x, 13, 'Common_EventScript_ShowPokemartSign')
hid = [b for b in d['bg_events'] if b['type'] == 'hidden_item']
for b, (x, y) in zip(hid, [(13, 26), (20, 15)]):
    b['x'], b['y'] = x, y; bg.append(b)
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_OLD_QUARTER_CLINIC': h['x'], h['y'] = 26, 15
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok graves', [hex(g) for g in GRAVES])
