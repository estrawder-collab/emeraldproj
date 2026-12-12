"""Halcyon Bay, surface and seabed, redrawn together (postgame-area redesign). Run from repo root, after gen_postgame.py
(which still points both maps at Route 128). Re-runnable: drawn from scratch.

Old: Route 128 / Underwater Route 128 as-is (120x40). New (80x40, own LAYOUT_HALCYON_BAY / LAYOUT_HALCYON_BAY_UNDERWATER;
General + Mossdeep / General + Underwater): one class mask drives both maps, so the deep water you can DIVE in on the
surface is exactly the trench floor you can walk (and surface from) below:
  D deep water / trench floor, O open sea / seabed rock, S shoal (wadeable), R rock islets.
Both maps are painted by autotilers learned from the vanilla ocean routes (Route 124-129 and their underwater halves;
classes from collision + behaviour), interiors filled with each class's most common vanilla interior cell.
  The COOLANT CHANNEL runs from the Spillway (east) down to the INTAKE BASIN in the middle of the bay, whose north wall
  holds the door to the Sunken Intake (37-39,22-23 below; warp 38,23). A north pool (Protein) and a south-east trench
  (Pearl) are diveable too. Rock islets with shoals: the PP Max sits on the big north-west shoal (25,4).
Halcyon Spire is to the west (offset 0), the Spillway to the east (offset 0).
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend; check_maps, check_reach (rafting/diving can't be followed:
UNREACHED there is fine), check_edges.
"""
import json, math, os, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid
from autotile import Autotiler, vanilla_cells

W, H = 80, 40
NAMES = re.findall(r'^\s+(MB_\w+)', open('include/constants/metatile_behaviors.h').read(), re.M)
PRIM = open('data/tilesets/primary/general/metatile_attributes.bin', 'rb').read()
def behav(v, sec):
    m = v & 0x3FF
    a = PRIM if m < 0x200 else sec
    i = m if m < 0x200 else m - 0x200
    return NAMES[struct.unpack_from('<H', a, i * 2)[0] & 0xFF]
MOSS = open('data/tilesets/secondary/mossdeep/metatile_attributes.bin', 'rb').read()
UNDR = open('data/tilesets/secondary/underwater/metatile_attributes.bin', 'rb').read()
def surf_cls(v):
    if (v >> 10) & 3: return 'R'
    b = behav(v, MOSS)
    return {'MB_DEEP_WATER': 'D', 'MB_SHALLOW_WATER': 'S', 'MB_OCEAN_WATER': 'O'}.get(b, 'R')
def under_cls(v): return 'D' if not (v >> 10) & 3 else 'O'

# ---------------- the mask ----------------
mask = [['O'] * W for _ in range(H)]
def ell(cx, cy, rx, ry, c, only=None):
    for y in range(H):
        for x in range(W):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 and (only is None or mask[y][x] in only):
                mask[y][x] = c
def line(x0, y0, x1, y1, r, c):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) * 2
    for i in range(n + 1):
        t = i / n; ell(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, r, c)
line(78, 8, 44, 21, 2.3, 'D')          # the coolant channel
ell(38, 26, 7.5, 4.5, 'D')            # the intake basin
ell(16, 11, 5, 3.6, 'D')              # north pool
ell(60, 31, 6, 2.6, 'D')              # south-east trench
for (cx, cy, rx, ry) in ((25, 4, 6, 2.5), (10, 29, 5, 3.5), (54, 6, 4, 2.2), (69, 23, 5, 2.6), (24, 34, 4, 2.2)):
    ell(cx, cy, rx + 1.6, ry + 1.4, 'S', only='O')
for (cx, cy, rx, ry) in ((27, 3, 3, 1.4), (10, 29, 3, 2.2), (54, 6, 2.2, 1.2), (70, 23, 3, 1.4), (24, 34, 2.2, 1.2)):
    ell(cx, cy, rx, ry, 'R', only='OS')
for x in (0, W - 1):                  # both side edges stay open sea (the Spire and the Spillway are water there)
    for y in range(H):
        if mask[y][x] != 'D': mask[y][x] = 'O'
for y in (21, 22):                    # the wall that holds the Sunken Intake door (drawn below)
    for x in (37, 38, 39): mask[y][x] = 'O'
mask[23][38] = 'D'

# ---------------- autotilers ----------------
SURF = [('Route128', 120, 40), ('Route126', 80, 80), ('Route124', 80, 80), ('Route127', 80, 80), ('Route129', 80, 40),
        ('Route125', 80, 40)]
UNDER = [('Underwater_Route128', 120, 40), ('Underwater_Route126', 80, 80), ('Underwater_Route124', 80, 80),
         ('Underwater_Route127', 80, 80), ('Underwater_Route129', 80, 40), ('Underwater_Route125', 80, 40)]
def build(maps, classify):
    at = Autotiler(classify); inner = defaultdict(Counter)
    for name, w, h in maps:
        cells, w, h = vanilla_cells('data/layouts/%s/map.bin' % name, w, h)
        at.learn(cells, w, h)
        m = [[classify(cells[y][x]) for x in range(w)] for y in range(h)]
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if all(m[y + dy][x + dx] == m[y][x] for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                    inner[m[y][x]][cells[y][x]] += 1
    return at, {k: c.most_common(1)[0][0] for k, c in inner.items()}
sat, sfill = build(SURF, surf_cls)
uat, ufill = build(UNDER, under_cls)
umask = [['D' if mask[y][x] == 'D' else 'O' for x in range(W)] for y in range(H)]

surf = [[0] * W for _ in range(H)]
under = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        v = sat.pick(mask, x, y)
        surf[y][x] = v if v is not None else sfill[mask[y][x]]
        v = uat.pick(umask, x, y)
        under[y][x] = v if v is not None else ufill[umask[y][x]]
# the Sunken Intake door (vanilla Underwater Route 128, 37-39 x 25-26) in the basin's north wall
UV = vanilla_cells('data/layouts/Underwater_Route128/map.bin', 120, 40)[0]
for j in range(2):
    for i in range(3):
        under[21 + j][37 + i] = UV[25 + j][37 + i]
# the deep water over the door cell's wall stays plain ocean on the surface (the wall is under it)

def save(d, lid, name, sec, cells, border_src):
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in cells for v in row]))
    open(d + '/border.bin', 'wb').write(git_blob(border_src))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': sec, 'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
         'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
    open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
save('data/layouts/HalcyonBay', 'LAYOUT_HALCYON_BAY', 'HalcyonBay', 'gTileset_Mossdeep', surf,
     'data/layouts/Route128/border.bin')
save('data/layouts/HalcyonBayUnderwater', 'LAYOUT_HALCYON_BAY_UNDERWATER', 'HalcyonBayUnderwater', 'gTileset_Underwater',
     under, 'data/layouts/Underwater_Route128/border.bin')

# ---------------- events ----------------
p = 'data/maps/HalcyonBay/map.json'; m = json.load(open(p)); m['layout'] = 'LAYOUT_HALCYON_BAY'
for o in m['object_events']:
    if o['local_id'] == 'LOCALID_HALCYON_BAY_PP_MAX': o['x'], o['y'] = 22, 5
HS = {'FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_1': (52, 7), 'FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_2': (67, 25),
      'FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_3': (22, 35)}
for b in m['bg_events']:
    if b.get('flag') in HS: b['x'], b['y'] = HS[b['flag']]
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/HalcyonBay_Underwater/map.json'; m = json.load(open(p)); m['layout'] = 'LAYOUT_HALCYON_BAY_UNDERWATER'
m['warp_events'][0]['x'], m['warp_events'][0]['y'] = 38, 22
UH = {'FLAG_HIDDEN_ITEM_UNDERWATER_128_PROTEIN': (16, 11), 'FLAG_HIDDEN_ITEM_UNDERWATER_128_PEARL': (61, 31)}
for b in m['bg_events']:
    if b.get('flag') in UH: b['x'], b['y'] = UH[b['flag']]
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
for s in ('S', 'R', 'D'):   # sanity: every class got a fill
    assert s in sfill, s
print('ok', {k: hex(v & 0x3FF) for k, v in sfill.items()}, {k: hex(v & 0x3FF) for k, v in ufill.items()})
