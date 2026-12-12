"""The Catacombs under the Old Quarter on their own floor plans (they were Mt Pyre 1F/2F as-is: two exits to the surface,
stairs UP to go down, four warps on B2F that all led to the same place). Run from repo root. Re-runnable.

Mt Pyre's wall/floor art (General + Facility) drawn by an autotiler whose rules are read from vanilla Mt Pyre 1F-6F (8
neighbours plus two above and below, as gen_relay_maps.py). Gravestones are placed by hand; the stairs and the dark
passage are stamped from vanilla.

B1F (30x22), the ossuary: stairs up to the Old Quarter (5,2) into the vestibule -> corridor -> the GALLERY OF NAMES (the
keeper, a mourner, rows of graves) -> south corridor -> the lower crypt (Covenant trainer MARK) -> west corridor -> the
descent chamber, whose dark passage (3,13) leads down.
B2F (26x20), the Covenant's chapel: stairs up (4,2) -> antechamber -> corridor (LEAH) -> the hall of urns (Ultra Ball) ->
corridor down (ZANDER) -> the chapel, SISTER MAELIS and CORIN at its altar end.
"""
import json, os, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid
from reach import reachable

SIZES = {'1F': (22, 19), '2F': (13, 13), '3F': (13, 13), '4F': (13, 13), '5F': (13, 13), '6F': (13, 13)}
GRAVE = 0x2EE
SPECIAL = {0x206, 0x207, 0x2B3, 0x2B4, 0x2B5, 0x2BB, 0x2BC, 0x2BD, 0x2C3, 0x2C4, 0x2C5, 0x2CB, 0x2CC, 0x2CD, GRAVE}
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
def key(solid, x, y):
    H, W = len(solid), len(solid[0]); k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < W and 0 <= yy < H) or solid[yy][xx]: k |= 1 << i
    return (solid[y][x], k)
RULES = defaultdict(Counter)
VAN = {}
for f, (w, h) in SIZES.items():
    V = grid(git_blob('data/layouts/MtPyre_%s/map.bin' % f), w, h)
    VAN[f] = V
    # gravestones, mats, stairs and doorways stand on floor: they don't count as wall for the neighbourhood
    vs = [[c[1] != 0 and c[0] not in SPECIAL for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if V[y][x][0] not in SPECIAL:
                RULES[key(vs, x, y)][V[y][x]] += 1
def pick(k):
    if k in RULES:
        c = RULES[k]
    else:
        best = min((kk for kk in RULES if kk[0] == k[0]),
                   key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk[1] ^ k[1]) >> i & 1))
        c = RULES[best]
    return c.most_common(1)[0][0]

def draw(W, H, floors):
    """Mt Pyre's rules, written out: a two-row wall (pillar every third column) above every floor cell that has solid
    ground above it, a wall end cap where a wall meets floor on its right, the shadowed floor along a room's top and left
    edges, and black void everywhere else."""
    solid = [[True] * W for _ in range(H)]
    for x0, y0, x1, y1 in floors:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                solid[y][x] = False
    S = lambda x, y: not (0 <= x < W and 0 <= y < H) or solid[y][x]
    out = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if not solid[y][x]:
                m, col, el = (0x2E7 if S(x, y - 1) or S(x - 1, y) else 0x2E6), 0, 3
            elif not S(x, y + 1):
                m, col, el = (0x327 if not S(x + 1, y) else 0x2EC if x % 3 == 0 else 0x2F7), 1, 0
            elif not S(x, y + 2):
                m, col, el = (0x31F if not S(x + 1, y + 1) else 0x2E4 if x % 3 == 0 else 0x2EF), 1, 0
            else:
                m, col, el = 0x201, 1, 0
            out[y][x] = m | (col << 10) | (el << 12)
    return out, solid

def vstamp(out, f, ox, oy, w, h, nx, ny):
    for j in range(h):
        for i in range(w):
            m, col, el = VAN[f][oy + j][ox + i]
            out[ny + j][nx + i] = m | (col << 10) | (el << 12)
def stairs(out, x, top):       # stairs up in a room's top wall; floor starts at row `top`; warp (x, top - 1)
    vstamp(out, '1F', 10, 0, 3, 2, x - 1, top - 2)
def passage(out, x, top):      # the dark passage down, same place in the wall; warp (x, top - 1)
    vstamp(out, '2F', 1, 0, 3, 2, x - 1, top - 2)
def graves(out, cells):
    for (x, y) in cells:
        out[y][x] = GRAVE | (1 << 10) | (3 << 12)

def save_layout(name, lid, out, W, H):
    d = 'data/layouts/%s' % name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
    open(d + '/border.bin', 'wb').write(git_blob('data/layouts/MtPyre_1F/border.bin'))
    LJ = json.load(open('data/layouts/layouts.json'))
    entry = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H,
             'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Facility',
             'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid:
            LJ['layouts'][i] = entry
            break
    else:
        LJ['layouts'].append(entry)
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
    return lid

def pairs(xs, ys):
    return [(x, y) for x in xs for y in ys]

# ---------------- B1F: the ossuary ----------------
W1, H1 = 30, 22
F1 = [(2, 3, 9, 8),        # vestibule
      (10, 5, 12, 6),      # corridor east
      (13, 3, 27, 10),     # gallery of names
      (19, 11, 20, 13),    # corridor south
      (10, 14, 27, 19),    # lower crypt
      (6, 16, 9, 17),      # west corridor
      (2, 14, 5, 19)]      # descent chamber
out1, solid1 = draw(W1, H1, F1)
stairs(out1, 5, 3)          # up to the Old Quarter ossuary: warp (5,2)
passage(out1, 3, 14)        # down to B2F: warp (3,13)
G1 = (pairs((15, 16, 23, 24), (5, 6, 8, 9)) + pairs((26, 27), (4, 5, 7, 8)) +
      pairs((12, 13, 16, 17, 23, 24), (16, 17)) + [(26, 15), (27, 15), (26, 18), (27, 18), (3, 6), (8, 6), (8, 4)])
graves(out1, G1)
lid1 = save_layout('CatacombsB1F', 'LAYOUT_CATACOMBS_B1F', out1, W1, H1)

# ---------------- B2F: the Covenant's chapel ----------------
W2, H2 = 26, 20
F2 = [(2, 3, 8, 7),        # antechamber
      (9, 5, 11, 6),       # corridor east
      (12, 3, 23, 9),      # hall of urns
      (21, 10, 22, 12),    # corridor down
      (4, 13, 23, 18)]     # the chapel
out2, solid2 = draw(W2, H2, F2)
stairs(out2, 4, 3)          # up to B1F: warp (4,2)
G2 = (pairs((14, 15, 19, 20), (5, 7)) + [(23, 4), (23, 8), (12, 3), (12, 9)] +
      pairs((9, 10, 12, 13, 15, 16, 18, 19), (14, 17)) + [(4, 13), (4, 18)])
graves(out2, G2)
lid2 = save_layout('CatacombsB2F', 'LAYOUT_CATACOMBS_B2F', out2, W2, H2)

# ---------------- events ----------------
def mj(m): return json.load(open('data/maps/%s/map.json' % m))
def wjm(m, d): open('data/maps/%s/map.json' % m, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def warp(x, y, dm, wid): return {'x': x, 'y': y, 'elevation': 0, 'dest_map': dm, 'dest_warp_id': str(wid)}

oq = mj('OldQuarter')
oq_warp = next(i for i, w in enumerate(oq['warp_events']) if w['dest_map'] == 'MAP_CATACOMBS_B1F')
oq['warp_events'][oq_warp]['dest_warp_id'] = '0'
wjm('OldQuarter', oq)

d = mj('Catacombs_B1F'); d['layout'] = lid1
d['warp_events'] = [warp(5, 2, 'MAP_OLD_QUARTER', oq_warp), warp(3, 13, 'MAP_CATACOMBS_B2F', 0)]
POS1 = {'LOCALID_CATACOMB_KEEPER': (14, 4, 'MOVEMENT_TYPE_FACE_DOWN'),
        'LOCALID_CATACOMB_MOURNER': (24, 7, 'MOVEMENT_TYPE_FACE_UP'),
        'LOCALID_CATACOMB_MARK': (15, 15, 'MOVEMENT_TYPE_FACE_LEFT')}
for o in d['object_events']:
    o['x'], o['y'], o['movement_type'] = POS1[o['local_id']]
    if o['local_id'] == 'LOCALID_CATACOMB_MARK':
        o['trainer_sight_or_berry_tree_id'] = '4'
for b in d['bg_events']:
    b['x'], b['y'] = 21, 18
wjm('Catacombs_B1F', d)

d = mj('Catacombs_B2F'); d['layout'] = lid2
d['warp_events'] = [warp(4, 2, 'MAP_CATACOMBS_B1F', 1)]
POS2 = {'LOCALID_CATACOMB_LEAH': (10, 5, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT'),
        'LOCALID_CATACOMB_ZANDER': (21, 11, 'MOVEMENT_TYPE_FACE_UP'),
        'LOCALID_CATACOMB_MAELIS': (6, 15, 'MOVEMENT_TYPE_FACE_RIGHT'),
        'LOCALID_CATACOMB_CORIN': (6, 17, 'MOVEMENT_TYPE_FACE_RIGHT'),
        'LOCALID_CATACOMB_ITEM_ULTRA_BALL': (23, 3, 'MOVEMENT_TYPE_LOOK_AROUND')}
for o in d['object_events']:
    o['x'], o['y'], o['movement_type'] = POS2[o['local_id']]
wjm('Catacombs_B2F', d)

# ---------------- check: every person, item and warp can be walked to ----------------
for lid, W, H, start, pts in ((lid1, W1, H1, (5, 3), [(14, 5), (25, 7), (14, 15), (3, 14), (21, 18)]),
                              (lid2, W2, H2, (4, 3), [(10, 6), (21, 10), (7, 15), (7, 17), (22, 3), (22, 12), (8, 16)])):
    r = reachable(lid, [start])
    bad = [p for p in pts if p not in r]
    print(lid, 'reachable', len(r), 'cells;', 'MISSING %s' % bad if bad else 'all reachable')
