"""The flooded mouth of the Core's old cooling intake (SunkenIntake_Underwater), redrawn (interior redesign). Run from repo
root. Re-runnable.

Old: Seafloor Cavern's underwater room (with Team Aqua's sub dock, plugged by setmetatile on load). New (18x12, own
LAYOUT_SUNKEN_INTAKE_UNDERWATER, General + Underwater): the intake pipe as a trench that climbs from the door you come in
by (6,10; from Halcyon Bay's seabed) north and east into a round chamber under the grotto. Floor/wall pieces by an
autotiler learned from the vanilla underwater maps. Surfacing (B) anywhere on the floor comes up in the Sunken Intake's
pool (setdivewarp in the map script). The old OnLoad patching is no longer needed and is removed.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob
from autotile import Autotiler, vanilla_cells
from collections import Counter, defaultdict

W, H = 18, 12
def cls(v): return 'F' if not (v >> 10) & 3 else 'X'
at = Autotiler(cls); inner = defaultdict(Counter)
for name, w, h in (('Underwater_SeafloorCavern', 14, 9), ('Underwater_Route128', 120, 40), ('Underwater_Route126', 80, 80),
                   ('Underwater_Route124', 80, 80), ('Underwater_Route127', 80, 80)):
    cells, w, h = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
    at.learn(cells, w, h)
    m = [[cls(cells[y][x]) for x in range(w)] for y in range(h)]
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if all(m[y + dy][x + dx] == m[y][x] for dy in (-1, 0, 1) for dx in (-1, 0, 1)): inner[m[y][x]][cells[y][x]] += 1
fill = {k: c.most_common(1)[0][0] for k, c in inner.items()}
mask = [['X'] * W for _ in range(H)]
def rect(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): mask[y][x] = 'F'
def ell(cx, cy, rx, ry):
    for y in range(H):
        for x in range(W):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1: mask[y][x] = 'F'
rect(5, 6, 7, 10)          # up from the door
rect(5, 5, 11, 7)          # the bend east
ell(12.5, 4, 3.6, 2.6)     # the chamber under the grotto
g = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        v = at.pick(mask, x, y)
        g[y][x] = v if v is not None else fill[mask[y][x]]
g[10][6] = 0x224 | (0 << 10) | (3 << 12)     # the door from the bay (warp)
d = 'data/layouts/SunkenIntakeUnderwater'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/Underwater_SeafloorCavern/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_SUNKEN_INTAKE_UNDERWATER', 'name': 'SunkenIntakeUnderwater_Layout', 'width': W, 'height': H,
     'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Underwater', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/SunkenIntake_Underwater/map.json'; m = json.load(open(p)); m['layout'] = e['id']
m['warp_events'][0]['x'], m['warp_events'][0]['y'] = 6, 10
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/SunkenIntake_Underwater/scripts.inc'; s = open(p).read()
s = re.sub(r'@ No submarine here:.*?\nSunkenIntake_Underwater_OnLoad:\n(?:\tsetmetatile[^\n]*\n)+',
           'SunkenIntake_Underwater_OnLoad:\n', s, flags=re.S)
s = s.replace('(Underwater Seafloor Cavern layout)', '(own layout, gen_intake_underwater.py)')
open(p, 'w').write(s)
print('ok', {k: hex(v & 0x3FF) for k, v in fill.items()})
