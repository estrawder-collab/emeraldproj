"""The Museum of Renewal, redrawn (interior redesign). Run from repo root, AFTER gen_postgame_meridian.py (which writes the
museum's map.json). Re-runnable: pieces are stamped from the museum layout file Lilycove's museum 1F used, which still
holds gen_boards' boarded stairs.

Old: Lilycove Museum 1F as-is. New (24x14, own LAYOUT_HALCYON_SPIRE_MUSEUM, same tilesets): the propaganda gallery.
  North wall: FOUNDING (signs 2-3,1), CORE (6-7,1), NIGHT (10,1 / 12,1), the closed stairs to the Meridian (17,1; boarded
  until story 39, when the OnLoad script puts the stairs back; the curator stands in front at 17,2 and steps aside to
  18,2), DIRECTOR (21-22,1).
  An island wall in the middle: RENEWAL (6-7,7) and GARDEN (10,7). The plaque table (signs 16-18,11), the big glass case
  in the south-west, the statue (21,12) and the model (21,9). Door mat 11-12,13.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
MU = grid(open('data/layouts/LilycoveCity_LilycoveMuseum_1F/map.bin', 'rb').read(), 21, 14)
W, H = 24, 14
g = [[cell(0x202)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = raw(MU[0][0]); g[1][x] = raw(MU[1][0]); g[2][x] = raw(MU[2][0])
for y in range(3, H): g[y][0] = raw(MU[3][0])
def stamp(sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w): g[dy + j][dx + i] = raw(MU[sy + j][sx + i])
stamp(1, 0, 2, 2, 2, 0)       # FOUNDING
stamp(5, 0, 2, 2, 6, 0)       # CORE
stamp(9, 0, 1, 2, 10, 0)      # NIGHT (two small frames)
stamp(11, 0, 1, 2, 12, 0)
stamp(15, 0, 3, 2, 16, 0)     # the boarded stairs (17,1)
stamp(19, 0, 2, 2, 21, 0)     # DIRECTOR
stamp(0, 4, 10, 3, 4, 5)      # the island wall: RENEWAL, GARDEN
g[5][4] = raw(MU[4][0]); g[6][4] = raw(MU[5][9]); g[7][4] = raw(MU[6][9])   # its west end gets a cap
stamp(15, 6, 5, 4, 15, 8)     # the plaque table
stamp(1, 9, 6, 5, 1, 9)       # the big glass case
stamp(15, 11, 1, 2, 21, 11)   # statue
stamp(18, 11, 1, 1, 21, 9)    # model
g[H - 1][11] = raw(MU[13][9]); g[H - 1][12] = raw(MU[13][10])     # door mat
lid = 'LAYOUT_HALCYON_SPIRE_MUSEUM'
d = 'data/layouts/HalcyonSpireMuseum'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open('data/layouts/LilycoveCity_LilycoveMuseum_1F/border.bin', 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
old = next(l for l in LJ['layouts'] if l.get('id') == 'LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_1F')
e = {'id': lid, 'name': 'HalcyonSpireMuseum_Layout', 'width': W, 'height': H, 'primary_tileset': old['primary_tileset'],
     'secondary_tileset': old['secondary_tileset'], 'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
     'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == lid: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

p = 'data/maps/HalcyonSpire_Museum/map.json'; m = json.load(open(p)); m['layout'] = lid
POS = {'LOCALID_SPIRE_MUSEUM_GUIDE': (8, 12), 'LOCALID_SPIRE_MUSEUM_CURATOR': (17, 2), 'LOCALID_SPIRE_MUSEUM_KID': (14, 9),
       'LOCALID_SPIRE_MUSEUM_TEACHER': (3, 8), 'LOCALID_SPIRE_MUSEUM_SURVIVOR': (21, 3)}
for o in m['object_events']: o['x'], o['y'] = POS[o['local_id']]
WP = {'MAP_HALCYON_SPIRE': [(11, 13), (12, 13)], 'MAP_MERIDIAN_1F': [(17, 1)]}
for w in m['warp_events']: w['x'], w['y'] = WP[w['dest_map']].pop(0)
SG = {'ExhibitFounding': [(2, 1), (3, 1)], 'ExhibitCore': [(6, 1), (7, 1)], 'ExhibitNight': [(10, 1), (12, 1)],
      'ExhibitRenewal': [(6, 7), (7, 7)], 'ExhibitGarden': [(10, 7)], 'Plaque': [(16, 11), (17, 11), (18, 11)],
      'ExhibitDirector': [(21, 1), (22, 1)], 'Statue': [(21, 12)], 'Model': [(21, 9)]}
for b in m['bg_events']:
    b['x'], b['y'] = SG[b['script'].split('_EventScript_')[1]].pop(0)
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
p = 'data/maps/HalcyonSpire_Museum/scripts.inc'; s = open(p).read()
s = s.replace('setmetatile 16, 1, 0x20E, FALSE', 'setmetatile 17, 1, 0x20E, FALSE')
s = s.replace('setobjectxyperm LOCALID_SPIRE_MUSEUM_CURATOR, 17, 2', 'setobjectxyperm LOCALID_SPIRE_MUSEUM_CURATOR, 18, 2')
open(p, 'w').write(s)
print('ok')
