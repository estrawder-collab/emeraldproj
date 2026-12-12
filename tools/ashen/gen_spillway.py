"""The Spillway, redrawn (postgame-area redesign). Run from repo root, after gen_postgame.py (which still points the map at
Ever Grande City). Re-runnable: drawn from scratch; the falls with their pool, the stair terrace below the head, the old
clinic and the tunnel mouth are stamped from vanilla Ever Grande City.

Old: Ever Grande City as-is (the League building, the flower terraces, the long falls). New (40x40, own LAYOUT_SPILLWAY,
General + EverGrande): where the Core's outflow drops into Halcyon Bay. Rock by the General mountain autotiler (rules from
vanilla mountain routes, as gen_glassfields).
  Rows 26-39 and a strip down the west edge (x 0-3): the bay (connection to Halcyon Bay at offset 0 both ways).
  The falls (x 14-25, rows 13-25; climb them with the GRAPPLE WINCH) -> the pool -> the landing and the stair terrace
  (rows 8-12, outflow sign 17,9) -> the spillway head (rows 1-7): the sealed tunnel mouth (12,0; made solid on load)
  with SUICUNE drinking in front of it (12,1), the Lantern Press medic in the old clinic's doorway (28,7), the Ability
  Patch (8,3).
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_rad_items is not needed (the hidden item is placed
here); check_maps, check_reach (the falls can't be followed: UNREACHED there is fine), check_edges.
"""
import json, os, random, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

W, H = 40, 40
LID = 'LAYOUT_SPILLWAY'
rnd = random.Random(128)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
EG = grid(git_blob('data/layouts/EverGrandeCity/map.bin'), 40, 80)
GRASS, WATER = cell(0x001), cell(0x170, 0, 1)

NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
WATERY = {0x0A0, 0x0A1, 0x0A2, 0x0A3, 0x0A8, 0x0A9, 0x0AA, 0x0AB, 0x0B0, 0x0B1, 0x0B2, 0x0B8, 0x0B9, 0x0BA}
def is_mtn(m): return 0x060 <= m <= 0x0BF and m not in WATERY
def mkey(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < len(M[0]) and 0 <= yy < len(M)) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
for name, w, h in (('Route111', 40, 140), ('Route112', 40, 60), ('Route114', 40, 80), ('Route115', 40, 80),
                   ('Route113', 100, 20)):
    V = grid(git_blob('data/layouts/%s/map.bin' % name), w, h)
    M = [[is_mtn(c[0]) for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if M[y][x]: RULES[mkey(M, x, y)][V[y][x][0]] += 1
def mpick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

# ---------------- plan ----------------
# 'M' rock, 'W' sea, 'L' land, 'S' stamped
cls = [['M'] * W for _ in range(H)]
def area(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): cls[y][x] = c
area(0, 26, W - 1, H - 1, 'W')            # the bay
area(0, 0, 3, 25, 'W')                    # the bay runs on up the west edge
area(6, 1, 33, 7, 'L')                    # the spillway head
area(6, 1, 8, 1, 'M'); area(31, 1, 33, 2, 'M')
area(14, 8, 25, 25, 'S')                  # stair terrace + landing (8-12), pool + falls (13-25)
for (x, y) in ((6, 26), (7, 26), (30, 26), (31, 26)):   # rocks at the foot of the cliff
    cls[y][x] = 'M'

out = [[GRASS] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
mtn = [[cls[y][x] in 'MS' and not (cls[y][x] == 'S') for x in range(W)] for y in range(H)]
for y in range(H):
    for x in range(W):
        if cls[y][x] == 'M': put(x, y, cell(mpick(mkey(mtn, x, y)), 1, 0), 'rock')
        elif cls[y][x] == 'W': put(x, y, WATER, 'sea')

def stamp(sx, sy, w, h, dx, dy, k, elev=None):
    for j in range(h):
        for i in range(w):
            m, c, e = EG[sy + j][sx + i]
            if elev is not None and e == 5: e = elev
            put(dx + i, dy + j, cell(m, c, e), k)
stamp(15, 56, 12, 13, 14, 13, 'falls')               # pool (13-16), falls (17-24), foot (25)
stamp(15, 51, 12, 5, 14, 8, 'terrace', elev=3)        # stairs (8 / 11), terrace with the outflow sign (17,9), landing (12)
stamp(26, 45, 4, 4, 27, 3, 'clinic', elev=3)          # the old clinic: door (28,6)
put(12, 0, cell(0x0A7, 0, 0), 'tunnel')               # the tunnel mouth in the cliff (made solid on load)
# sea rocks in the bay
for (x, y) in ((4, 30), (9, 33), (27, 31), (34, 29), (36, 35), (20, 36)):
    put(x, y, cell(0x158, 1, 0), 'searock'); put(x + 1, y, cell(0x159, 1, 0), 'searock')
    put(x, y + 1, cell(0x175, 1, 0), 'searock'); put(x + 1, y + 1, cell(0x176, 1, 0), 'searock')

# the head: flowers and a few trees on the grass
for (x, y) in ((9, 5), (10, 6), (16, 3), (17, 4), (22, 6), (25, 3), (32, 5), (33, 6), (7, 6)):
    if (x, y) not in kind: put(x, y, cell(0x004), 'flower')
put(14, 1, cell(0x003, 1), 'sign')                    # HeadSign beside the tunnel

d = 'data/layouts/Spillway'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/EverGrandeCity/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
entry = {'id': LID, 'name': 'Spillway_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_EverGrande', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = entry; break
else: LJ['layouts'].append(entry)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/Spillway/map.json'; dj = json.load(open(p)); dj['layout'] = LID
for c in dj['connections']:
    if c['map'] == 'MAP_HALCYON_BAY': c['offset'] = 0
POS = {'LOCALID_SPILLWAY_SUICUNE': (12, 1), 'LOCALID_SPILLWAY_MEDIC': (28, 7), 'LOCALID_SPILLWAY_ABILITY_PATCH': (8, 3)}
for o in dj['object_events']: o['x'], o['y'] = POS[o['local_id']]
for b in dj['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 24, 4
    elif b['script'] == 'Spillway_EventScript_HeadSign': b['x'], b['y'] = 14, 1
    elif b['script'] == 'Spillway_EventScript_OutflowSign': b['x'], b['y'] = 17, 9
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/HalcyonBay/map.json'; bj = json.load(open(p))
for c in bj['connections']:
    if c['map'] == 'MAP_SPILLWAY': c['offset'] = 0
open(p, 'w').write(json.dumps(bj, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/Spillway/scripts.inc'; s = open(p).read()
s = s.replace('the Spillway (Ever Grande City layout)', 'the Spillway (own layout, gen_spillway.py)')
s = s.replace('The tunnel (18,41) and the clinic door (27,48)', 'The tunnel (12,0) and the clinic door (28,6)')
s = s.replace('setmetatile 18, 41, 167, TRUE', 'setmetatile 12, 0, 167, TRUE')
open(p, 'w').write(s)
print('ok')
