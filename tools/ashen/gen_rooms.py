"""Fern's lab, Wren's workshop and the Wellness Office, redrawn (interior redesign). Run from repo root. Re-runnable.

Old: Birch's lab, the Mauville bike shop and the Lavaridge herb shop as-is. New: own layouts on the same tilesets, the
furniture blocks of the vanilla rooms re-arranged in new, larger rooms.
  GARDENSHADE LAB (15x11, Lab tileset): sample shelves, the PC desk and the notes desk on the north wall, a second
     shelf in the north-east; a row of sample shelves in the south-west; the soil analyser (the old starter machine,
     "counter" signs) on the east; two computer towers; boxes. Fern 7,3, her assistant 10,8; mat 7-8,10.
  RUSTLINE WORKSHOP (14x9, BikeShop tileset): the windowed wall in the west, the tool wall in the east, Wren's uncle
     behind the counter on the east side, salvaged frames on the east wall, the test stand in the west; mat 6-7,8.
  WELLNESS OFFICE (13x8, Shop tileset): the clerk's counter, a waiting row of planters, the leaflet stand; mat 6-7,7.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])

def save(name, W, H, g, prim, sec, border):
    lid = 'LAYOUT_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper()
    d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
    open(d + '/border.bin', 'wb').write(git_blob(border))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': prim, 'secondary_tileset': sec,
         'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
    return lid
def stamp(g, src, sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w): g[dy + j][dx + i] = raw(src[sy + j][sx + i])
def edit_map(name, lid, pos, warps, signs=None, script=None):
    p = 'data/maps/%s/map.json' % name; m = json.load(open(p)); m['layout'] = lid
    for o in m['object_events']:
        if o['local_id'] in pos: o['x'], o['y'] = pos[o['local_id']]
    for w, (x, y) in zip(m['warp_events'], warps): w['x'], w['y'] = x, y
    if signs is not None:
        for b, (x, y) in zip([b for b in m['bg_events'] if b['type'] == 'sign'], signs): b['x'], b['y'] = x, y
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---------------- Fern's lab ----------------
LB = grid(git_blob('data/layouts/LittlerootTown_ProfessorBirchsLab/map.bin'), 13, 13)
W, H = 15, 11
g = [[cell(0x202)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = raw(LB[0][5 + x % 2]); g[1][x] = raw(LB[1][5])          # plain wall (top, face)
    g[2][x] = raw(LB[3][1])                                          # floor under the wall
stamp(g, LB, 0, 0, 2, 3, 0, 0)            # sample shelf (sign 1,1)
stamp(g, LB, 2, 0, 3, 3, 3, 0)            # PC desk (signs 4,1 / 5,1)
stamp(g, LB, 7, 0, 2, 3, 8, 0)            # notes desk (signs 8,1 / 9,1)
stamp(g, LB, 0, 0, 2, 3, 12, 0)           # second shelf, north-east
stamp(g, LB, 0, 5, 4, 4, 1, 5)            # row of sample shelves (signs 1..4,7)
stamp(g, LB, 10, 6, 3, 3, 11, 4)          # the soil analyser (signs 11,5 / 12,5)
stamp(g, LB, 1, 9, 1, 3, 13, 8)           # computer tower (east)
stamp(g, LB, 11, 9, 1, 3, 6, 6)           # computer tower (middle)
stamp(g, LB, 9, 3, 2, 3, 8, 4)            # boxes
for y in range(3, H): g[y][0] = raw(LB[4][0])
g[H - 1][7] = raw(LB[12][6]); g[H - 1][8] = raw(LB[12][7])           # door mat
lid = save('GardenshadeLab', W, H, g, 'gTileset_Building', 'gTileset_Lab',
           'data/layouts/LittlerootTown_ProfessorBirchsLab/border.bin')
edit_map('Gardenshade_Lab', lid, {'LOCALID_LAB_FERN': (7, 3), 'LOCALID_LAB_ASSISTANT': (10, 8)}, [(7, 10), (8, 10)],
         signs=[(1, 1), (1, 7), (2, 7), (3, 7), (4, 7), (11, 5), (12, 5), (8, 1), (9, 1), (4, 1), (5, 1),
                (13, 8), (13, 9), (6, 6), (6, 7)])

# ---------------- Wren's workshop ----------------
BS = grid(git_blob('data/layouts/MauvilleCity_BikeShop/map.bin'), 12, 9)
W, H = 14, 9
g = [[raw(BS[6][2])] * W for _ in range(H)]                          # floor
stamp(g, BS, 6, 0, 6, 2, 0, 0)            # windows and notice board (west half of the north wall)
stamp(g, BS, 0, 0, 6, 2, 6, 0)            # the tool wall (east half)
stamp(g, BS, 10, 0, 2, 2, 12, 0)
stamp(g, BS, 2, 2, 4, 3, 8, 2)            # the counter, uncle behind it (9,2)
stamp(g, BS, 0, 2, 2, 7, 12, 2)           # salvaged frames along the east wall
stamp(g, BS, 10, 3, 2, 6, 0, 3)           # the test stand, west wall
stamp(g, BS, 6, 2, 1, 4, 5, 2)            # the pillar
for x in range(W): g[2][x] = g[2][x] if g[2][x] != raw(BS[6][2]) else raw(BS[2][7])
g[H - 1][6] = raw(BS[8][3]); g[H - 1][7] = raw(BS[8][4])            # door mat
lid = save('RustlineWorkshop', W, H, g, 'gTileset_General', 'gTileset_BikeShop', 'data/layouts/MauvilleCity_BikeShop/border.bin')
edit_map('Rustline_Workshop', lid, {'LOCALID_WORKSHOP_WREN': (4, 6), 'LOCALID_WORKSHOP_UNCLE': (10, 2)}, [(6, 8), (7, 8)])

# ---------------- the Wellness Office ----------------
HS = grid(git_blob('data/layouts/LavaridgeTown_HerbShop/map.bin'), 11, 8)
W, H = 13, 8
g = [[raw(HS[5][5])] * W for _ in range(H)]
for x in range(W):
    for y in (0, 1): g[y][x] = raw(HS[y][7 + x % 3])
stamp(g, HS, 2, 0, 4, 2, 4, 0)            # the poster and clock
stamp(g, HS, 0, 2, 6, 3, 0, 2)            # the counter (clerk 3,2)
for y in range(2, 5):                     # the leaflet stand on the east wall
    g[y][12] = raw(HS[y][10]) if y > 2 else raw(HS[2][10])
stamp(g, HS, 10, 3, 1, 3, 12, 2)
for x in (7, 9): stamp(g, HS, 0, 7, 2, 1, x, 5)                     # planters (waiting row)
stamp(g, HS, 9, 7, 2, 1, 11, 7)
stamp(g, HS, 0, 7, 2, 1, 0, 7)
for x in range(6, 12): g[2][x] = raw(HS[2][7])
g[H - 1][6] = raw(HS[7][3]); g[H - 1][7] = raw(HS[7][4])            # door mat
lid = save('TheKilnWellnessOffice', W, H, g, 'gTileset_Building', 'gTileset_Shop', 'data/layouts/LavaridgeTown_HerbShop/border.bin')
edit_map('TheKiln_WellnessOffice', lid, {'LOCALID_WELLNESS_CLERK': (3, 2), 'LOCALID_WELLNESS_SIGNED': (10, 4),
                                         'LOCALID_WELLNESS_UNSIGNED': (8, 6)}, [(6, 7), (7, 7)])
print('ok')
