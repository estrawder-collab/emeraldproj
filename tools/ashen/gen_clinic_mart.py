"""One clinic and one mart layout for every town (interior redesign). Run from repo root. Re-runnable.

Old: every clinic used LAYOUT_POKEMON_CENTER_1F and every mart LAYOUT_MART as-is. New: LAYOUT_ASHEN_CLINIC (14x10) and
LAYOUT_ASHEN_MART (13x9), same tilesets, new rooms.
  CLINIC: the counter block (nurse 7,2, healing machine, PC 10,1, wall map) keeps its vanilla cells, because the heal
  animation is drawn at fixed screen offsets from the player standing at 7,4 and the whiteout respawn
  (DEFAULT_POKEMON_CENTER_X/Y) puts you there. The room around it is new and taller: no escalator, no floor emblem, a
  waiting bench of stools on the west wall, a table with stools in the east, the door mat at 6-7,9.
  MART: the clerk's counter (clerk 1,3) and the clock wall stay; the stock is new: a long wall of shelves, two floor
  units, a plant in the corner, the door mat at 5-6,8.
Every *_Clinic / *_Mart map of ours is pointed at the new layout and its door warps moved.
"""
import glob, json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])

# ---------------- clinic ----------------
PC = grid(git_blob('data/layouts/PokemonCenter_1F/map.bin'), 14, 9)
CW, CH = 14, 10
c = [[cell(0x202)] * CW for _ in range(CH)]
for y in range(0, 3):                       # the north wall with the counter, machine, PC and map (x 0-13)
    for x in range(14): c[y][x] = raw(PC[y][x])
for x in range(4, 10):                      # the counter's front rows
    c[3][x] = raw(PC[3][x]); c[4][x] = raw(PC[4][x])
for y in range(3, CH):                      # side walls (vanilla edge floor pieces)
    c[y][0] = raw(PC[3][0]); c[y][CW - 1] = raw(PC[3][13])
c[CH - 1][0] = raw(PC[8][0]); c[CH - 1][CW - 1] = raw(PC[8][13])
c[3][1] = raw(PC[3][1]); c[3][10] = raw(PC[3][10])   # the stools under the plant / beside the PC
c[4][10] = raw(PC[4][10])
for (x, y) in ((1, 5), (1, 6), (1, 7)): c[y][x] = raw(PC[7][10])        # waiting bench (stools)
for (x, y) in ((2, 5), (2, 6), (2, 7)): c[y][x] = raw(PC[6][10])
for j in range(2):                          # the table, its stools
    for i in range(2): c[5 + j][10 + i] = raw(PC[6 + j][11 + i])
c[5][9] = raw(PC[6][10]); c[6][9] = raw(PC[7][10]); c[7][10] = raw(PC[8][11]); c[7][11] = raw(PC[8][12])
c[5][12] = raw(PC[6][10]); c[6][12] = raw(PC[7][10])
c[CH - 1][6] = raw(PC[8][6]); c[CH - 1][7] = raw(PC[8][7])   # door mat
# ---------------- mart ----------------
MV = grid(git_blob('data/layouts/Mart/map.bin'), 11, 8)
MW, MH = 13, 9
m = [[cell(0x201)] * MW for _ in range(MH)]
for y in (0, 1):
    for x in range(6): m[y][x] = raw(MV[y][x])
    for x in range(6, 12): m[y][x] = raw(MV[y][6 + (x - 6) % 4])           # wall shelves all along
    m[y][12] = raw(MV[y][10])
m[2][12] = raw(MV[2][10]); m[3][12] = raw(MV[3][10])   # the plant in the corner (leaves + pot)
for y in range(2, 7):                       # the counter block, west wall
    for x in range(3): m[y][x] = raw(MV[y][x])
for x in range(3, 12): m[2][x] = raw(MV[2][3 if x == 3 else 4])          # shadow under the shelves
for y in range(3, 8): m[y][0] = raw(MV[min(y, 6)][0]) if y < 7 else raw(MV[6][0])
m[MH - 1][0] = raw(MV[7][0]); m[MH - 1][MW - 1] = raw(MV[7][10])
for (ox, oy) in ((6, 3), (9, 3)):           # floor units (2x3)
    for j in range(3):
        for i in range(2): m[oy + j][ox + i] = raw(MV[4 + j][6 + i])
for j in range(3): m[5 + j][12] = raw(MV[4 + j][10])                   # a narrow unit on the east wall
m[MH - 1][5] = raw(MV[7][3]); m[MH - 1][6] = raw(MV[7][4])            # door mat

def save(d, lid, name, W, H, cells, prim, sec, border):
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in cells for v in r]))
    open(d + '/border.bin', 'wb').write(git_blob(border))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': prim,
         'secondary_tileset': sec, 'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
         'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
save('data/layouts/AshenClinic', 'LAYOUT_ASHEN_CLINIC', 'AshenClinic', CW, CH, c, 'gTileset_Building',
     'gTileset_PokemonCenter', 'data/layouts/PokemonCenter_1F/border.bin')
save('data/layouts/AshenMart', 'LAYOUT_ASHEN_MART', 'AshenMart', MW, MH, m, 'gTileset_Building', 'gTileset_Shop',
     'data/layouts/Mart/border.bin')

# ---------------- maps ----------------
groups = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
MOVE_C = {(10, 6): (8, 7), (12, 5): (12, 4)}  # people standing where the new table is
MOVE_M = {}
for name in groups:
    p = 'data/maps/%s/map.json' % name
    j = json.load(open(p))
    if name.endswith('_Clinic') and j['layout'] in ('LAYOUT_POKEMON_CENTER_1F', 'LAYOUT_ASHEN_CLINIC'):
        j['layout'] = 'LAYOUT_ASHEN_CLINIC'
        for w in j['warp_events']:
            if w['y'] in (8, 9) and w['x'] in (6, 7): w['y'] = 9
        for o in j['object_events']:
            if (o['x'], o['y']) in MOVE_C: o['x'], o['y'] = MOVE_C[(o['x'], o['y'])]
    elif name.endswith('_Mart') and j['layout'] in ('LAYOUT_MART', 'LAYOUT_ASHEN_MART'):
        j['layout'] = 'LAYOUT_ASHEN_MART'
        for w in j['warp_events']:
            if (w['x'], w['y']) in ((3, 7), (4, 7)): w['x'], w['y'] = w['x'] + 2, 8
        for o in j['object_events']:
            if (o['x'], o['y']) in MOVE_M: o['x'], o['y'] = MOVE_M[(o['x'], o['y'])]
    else:
        continue
    open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    print(name, j['layout'])
