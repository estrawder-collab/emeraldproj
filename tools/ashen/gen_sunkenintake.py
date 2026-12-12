"""The Sunken Intake, redrawn (postgame-area redesign). Run from repo root, after gen_postgame.py. Re-runnable.

Old: Seafloor Cavern's entrance as-is. New (22x20, own LAYOUT_SUNKEN_INTAKE, General + Cave, still DARK: the Storm
Lantern lights it): a sand grotto where the old intake pipe ends. Painted by an autotiler learned from vanilla Seafloor
Cavern and Shoal Cave rooms over five classes (R rock, L sand, S wadeable shallows, W water, D deep water to dive in).
  You surface in the deep water of the east pool (warp 15,16; diving anywhere deep goes back down, setdivewarp in the
  map script). The shallows lead onto the sand; the cemented HALCYON crate (5,2) stands in front of the dead pipe mouth
  (5,1) in the north-west alcove; a Gold Bottle Cap on the west beach.
After it: check_maps, check_reach (no connections).
"""
import json, math, os, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid
from autotile import Autotiler, vanilla_cells

W, H = 22, 20
NAMES = re.findall(r'^\s+(MB_\w+)', open('include/constants/metatile_behaviors.h').read(), re.M)
PRIM = open('data/tilesets/primary/general/metatile_attributes.bin', 'rb').read()
CAVE = open('data/tilesets/secondary/cave/metatile_attributes.bin', 'rb').read()
def behav(v):
    m = v & 0x3FF
    a, i = (PRIM, m) if m < 0x200 else (CAVE, m - 0x200)
    return NAMES[struct.unpack_from('<H', a, i * 2)[0] & 0xFF]
def cls(v):
    if (v >> 10) & 3: return 'R'
    b = behav(v)
    if b == 'MB_DEEP_WATER' or b == 'MB_NO_SURFACING': return 'D'
    if v >> 12 == 1: return 'W'
    if b == 'MB_SHALLOW_WATER': return 'S'
    return 'L'

SRC = [('SeafloorCavern_Entrance', 20, 20), ('SeafloorCavern_Room1', 20, 21), ('SeafloorCavern_Room2', 18, 12),
       ('SeafloorCavern_Room3', 16, 17), ('SeafloorCavern_Room4', 18, 19), ('SeafloorCavern_Room5', 20, 20),
       ('SeafloorCavern_Room8', 11, 14), ('SeafloorCavern_Room9', 27, 46), ('ShoalCave_LowTideEntranceRoom', 35, 35),
       ('ShoalCave_HighTideEntranceRoom', 35, 35), ('ShoalCave_HighTideInnerRoom', 46, 38)]
at = Autotiler(cls); inner = defaultdict(Counter)
for name, w, h in SRC:
    cells, w, h = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
    at.learn(cells, w, h)
    m = [[cls(cells[y][x]) for x in range(w)] for y in range(h)]
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if all(m[y + dy][x + dx] == m[y][x] for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                inner[m[y][x]][cells[y][x]] += 1
fill = {k: c.most_common(1)[0][0] for k, c in inner.items()}

mask = [['R'] * W for _ in range(H)]
def ell(cx, cy, rx, ry, c, only=None):
    for y in range(H):
        for x in range(W):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 and (only is None or mask[y][x] in only):
                mask[y][x] = c
ell(9, 9, 8, 6.5, 'L')                 # the grotto
ell(4.5, 3, 2.4, 2.2, 'L')             # the pipe alcove
ell(16, 13, 5.5, 5, 'S')               # the pool: shallows
ell(16, 14, 4.2, 3.8, 'W', only='S')   # open water
ell(15.5, 15.5, 2.6, 2.2, 'D', only='W')   # the deep water you surface in
for (x, y) in ((8, 6), (9, 6), (8, 7), (3, 13)):   # rock pillars
    mask[y][x] = 'R'
for y in range(H):
    for x in (0, W - 1): mask[y][x] = 'R'
for x in range(W):
    for y in (0, H - 1): mask[y][x] = 'R'

out = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        v = at.pick(mask, x, y)
        out[y][x] = v if v is not None else fill[mask[y][x]]
# the dead pipe mouth (vanilla Seafloor Cavern entrance 9-11 x 0-1) over the alcove
VE = vanilla_cells('data/layouts/SeafloorCavern_Entrance/map.bin', 20, 20)[0]
for j in range(2):
    for i in range(3):
        out[j][4 + i] = VE[j][9 + i]

d = 'data/layouts/SunkenIntake'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/SeafloorCavern_Entrance/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_SUNKEN_INTAKE', 'name': 'SunkenIntake_Layout', 'width': W, 'height': H,
     'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Cave', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/SunkenIntake/map.json'; m = json.load(open(p)); m['layout'] = 'LAYOUT_SUNKEN_INTAKE'
POS = {'LOCALID_SUNKEN_INTAKE_CRATE': (5, 2), 'LOCALID_SUNKEN_INTAKE_BOTTLE_CAP': (3, 10)}
for o in m['object_events']: o['x'], o['y'] = POS[o['local_id']]
m['warp_events'][0]['x'], m['warp_events'][0]['y'] = 15, 16
for b in m['bg_events']:
    if b['type'] == 'hidden_item': b['x'], b['y'] = 13, 5
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/SunkenIntake/scripts.inc'; s = open(p).read()
s = s.replace('(Seafloor Cavern entrance layout, dark', '(own layout, gen_sunkenintake.py; dark')
s = s.replace('at the old pipe (10,2)', 'at the old pipe (5,2)')
open(p, 'w').write(s)
p = 'data/maps/SunkenIntake_Underwater/scripts.inc'; s = open(p).read()
s = re.sub(r'setdivewarp MAP_SUNKEN_INTAKE, \d+, \d+', 'setdivewarp MAP_SUNKEN_INTAKE, 15, 16', s)
open(p, 'w').write(s)
print('ok', {k: hex(v & 0x3FF) for k, v in fill.items()})
