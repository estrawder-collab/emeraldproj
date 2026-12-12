"""Rustline, redrawn (city redesign tier 1). Run from repo root. Re-runnable: stamps come from the layout as it was
before the redesign (git REV), the track art is added to gTileset_Rustline once (deduplicated by tsedit).

The old town was Mauville's block plan with every building turned into a rail car. Now it is a rail yard: two tracks
cross the town east-west and the cars stand ON them (new metatiles: the car's top layer over a track bed), the north
gate to Glassfields, the west checkpoint to Withered Walk and the south road to the Old Rail Bridge stay where the
connections expect them (x 13-19 top, rows 7-10 left, x 12-19 bottom), and the eviction scene keeps its open ground
(rows 14-17). After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach.
"""
import json, os, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor

REV = '03cea33a'
# Re-run from a clean tileset (otherwise the previous run's car-on-track metatiles stay allocated):
#   git checkout data/tilesets/secondary/rustline src/data/tilesets/graphics.h
W, H = 40, 22
old = subprocess.run(['git', 'show', '%s:data/layouts/Rustline/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * 40 + x) * 2)[0]

ed = TilesetEditor('gTileset_General', 'gTileset_Rustline')

# ---------------- track bed (palette 6: 1 outline, 3/4/5 steel dark/mid/light, 6/7/8 rust dark/mid/light) ----------------
def track_pixels():
    px = [[7] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            if (x * 7 + y * 13) % 11 == 0: px[y][x] = 6       # dark gravel
            elif (x * 5 + y * 3) % 13 == 0: px[y][x] = 4     # grey stones
    for x0 in (1, 9):                                         # sleepers
        for y in range(2, 14):
            for x in range(x0, x0 + 4):
                px[y][x] = 6 if x in (x0, x0 + 3) or y in (2, 13) else 8
    for ry in (4, 10):                                        # rails
        for x in range(16):
            px[ry - 1][x] = 1; px[ry][x] = 5; px[ry + 1][x] = 4; px[ry + 2][x] = 3
    return px
TRACK_BOTTOM = ed.put_layer(track_pixels(), [6, 6, 6, 6])
TRACK = ed.new_metatile(TRACK_BOTTOM + [0, 0, 0, 0], 0x0000)

def on_track(raw):
    """The old car cell (grass under the car) as a new metatile with the track bed under it."""
    mid = raw & 0x3FF
    if mid < 512: return raw
    e = ed.meta(mid)
    if e[:4] == TRACK_BOTTOM: return raw
    new = ed.new_metatile(TRACK_BOTTOM + e[4:], ed.attr(mid))
    return (raw & ~0x3FF) | new

# ---------------- plan ----------------
GRASS, FLOWER, FOREST, TRUNK, SIGN = 0x001, 0x004, 0x0C6, 0x016, 0x003
out = [[GRASS | (3 << 12)] * W for _ in range(H)]
def put(x, y, mt, col=0, el=3): out[y][x] = mt | (col << 10) | (el << 12)
forest = set()
def trees(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): forest.add((x, y))
trees(0, 0, 12, 2); trees(20, 0, 39, 2)           # north woods; the gate road is x 13-19
trees(0, 0, 2, 5); trees(0, 11, 1, 12)
trees(0, 17, 6, 21); trees(34, 17, 39, 21); trees(37, 14, 39, 21); trees(20, 19, 26, 21)
for (x, y) in forest:
    below = (x, y + 1) in forest or y + 1 >= H
    put(x, y, FOREST if below else TRUNK, 1, 0)
TRACKS = (9, 13)
for ty in TRACKS:
    for x in range(W):
        if (x, ty) not in forest and not (ty == 9 and x < 3): put(x, ty, TRACK)
for x, y in [(4, 4), (5, 4), (6, 3), (24, 4), (25, 3), (7, 15), (8, 16), (28, 18), (29, 19), (13, 19), (12, 18), (33, 15)]:
    put(x, y, FLOWER)

# cars: (old x, old y, w, h) -> new (x, y); the bottom row (wheels) lands on a track row
CARS = [
    ((5, 1, 6, 5), (9, 5)),        # gym car (door old 8,5)
    ((21, 2, 4, 4), (18, 6)),      # clinic car (door old 22,5)
    ((22, 11, 4, 4), (25, 6)),     # mart car (door old 23,14)
    ((18, 11, 4, 4), (33, 6)),     # rusted car
    ((5, 11, 7, 3), (3, 11)),      # the wrecked Core Shuttle car (door old 8,13)
    ((34, 2, 5, 4), (30, 10)),     # Wren's workshop car (door old 35,5)
    ((31, 11, 5, 4), (14, 10)),    # the condemned car
    ((36, 11, 4, 5), (29, 5)),     # the red caboose
]
for (ox, oy, w, h), (nx, ny) in CARS:
    for j in range(h):
        for i in range(w):
            v = ov(ox + i, oy + j)
            out[ny + j][nx + i] = on_track(v) if ny + j in TRACKS else v
for (ox, oy, w, h), (nx, ny) in [((26, 3, 7, 2), (31, 3))]:       # the bike rack
    for j in range(h):
        for i in range(w): out[ny + j][nx + i] = ov(ox + i, oy + j)
SIGNS = {'Rustline_EventScript_GymSign': (16, 8), 'Rustline_EventScript_TownSign': (20, 18),
         'Rustline_EventScript_WorkshopSign': (29, 12), 'Rustline_EventScript_DepotSign': (11, 14)}
for x, y in SIGNS.values(): put(x, y, SIGN, 1, 0)
ed.save()

open('data/layouts/Rustline/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
LJ = json.load(open('data/layouts/layouts.json'))
for l in LJ['layouts']:
    if l.get('id') == 'LAYOUT_RUSTLINE': l['width'], l['height'] = W, H
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/Rustline/map.json'; d = json.load(open(p))
POS = {'LOCALID_RUSTLINE_DEPOT_GUARD': (8, 14), 'LOCALID_RUSTLINE_WORKER': (24, 11), 'LOCALID_RUSTLINE_OLD_WOMAN': (29, 16),
       'LOCALID_RUSTLINE_KID': (10, 18), 'LOCALID_RUSTLINE_ITEM': (38, 6)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
d['warp_events'] = [{'x': 12, 'y': 9, 'elevation': 0, 'dest_map': 'MAP_RUSTLINE_GYM', 'dest_warp_id': '0'},
                    {'x': 19, 'y': 9, 'elevation': 0, 'dest_map': 'MAP_RUSTLINE_CLINIC', 'dest_warp_id': '0'},
                    {'x': 31, 'y': 13, 'elevation': 0, 'dest_map': 'MAP_RUSTLINE_WORKSHOP', 'dest_warp_id': '0'},
                    {'x': 26, 'y': 9, 'elevation': 0, 'dest_map': 'MAP_RUSTLINE_MART', 'dest_warp_id': '0'},
                    {'x': 6, 'y': 13, 'elevation': 0, 'dest_map': 'MAP_RUSTLINE_RAILCAR', 'dest_warp_id': '0'}]
bg = [b for b in d['bg_events'] if b['type'] != 'sign']
def sign(x, y, s): bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
sign(15, 13, 'Rustline_EventScript_CondemnedDoor')
for x in (20, 21): sign(x, 9, 'Common_EventScript_ShowPokemonCenterSign')
for x in (27, 28): sign(x, 9, 'Common_EventScript_ShowPokemartSign')
d['bg_events'] = bg
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_RUSTLINE_CLINIC': h['x'], h['y'] = 19, 10
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok, track metatile', hex(TRACK))
