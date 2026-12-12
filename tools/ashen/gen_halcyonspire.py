"""The Halcyon Spire district, redrawn (city redesign tier 1). Run from repo root. Re-runnable: stamps come from the
Lilycove layout at REV; the new layout is LAYOUT_HALCYON_SPIRE (same 80x40 frame, gTileset_Lilycove).

Old: Lilycove's terraced plateaus. New: the city core (x 0-47, rows 0-26) is one flat, planned corporate grid; the
south harbor (rows 27+) and the east terraces/beach (x 48+) stay as they were (Relay door 12,32, Ilse's dock 62,34,
the bay edge). The Spire tower stands at the top of a paved plaza; the Museum of Renewal (west) and the Core Lift station
+ a locked office (east) flank it; a 3-wide boulevard (rows 15-17) runs from the Spire Road gate (west, rows 12-19) to
the terraces; south of it the clinic, the mart (old contest hall), the hotel, the club and a locked house face the
boulevard, with lanes down to the harbor. Seams to the kept parts are made consistent cell by cell.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges.
"""
import json, os, random, struct, subprocess, sys

REV = 'c2475938'
OW, OH = 80, 40
old = subprocess.run(['git', 'show', '%s:data/layouts/LilycoveCity/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * OW + x) * 2)[0]
W, H = 80, 40
CX, CY = 47, 26                      # the redrawn core is x 0-CX, rows 0-CY
rnd = random.Random(23)
def raw(m, c, e): return m | (c << 10) | (e << 12)
out = [[ov(x, y) for x in range(W)] for y in range(H)]
kind = {}
for y in range(CY + 1):
    for x in range(CX + 1):
        out[y][x] = raw(0x001, 0, 3); kind[(x, y)] = 'ground'
def put(x, y, m, c=0, e=3, k=None):
    out[y][x] = raw(m, c, e)
    if k: kind[(x, y)] = k

# ---------------- trees ----------------
TREE = set()
def trees(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): TREE.add((x, y))
trees(0, 0, 18, 1); trees(28, 0, CX, 1)            # along the top, around the Spire
trees(0, 2, 1, 11); trees(44, 2, CX, 8)              # west of the museum, east belt (the old plateau beyond is cut off)
trees(0, 20, 1, 21)
def draw_trees():
    for (x, y) in TREE:
        y0 = y
        while (x, y0 - 1) in TREE: y0 -= 1
        top = (y - y0) % 2 == 0
        if top: a, b = (0x1D4, 0x1D5) if (y == 0 or (x, y - 1) in TREE) else (0x1D6, 0x1D7)
        else: a, b = (0x1DC, 0x1DD) if (x, y + 1) in TREE else (0x1E6, 0x1E7)
        put(x, y, a if x % 2 == 0 else b, 1, 3, 'tree')

# ---------------- paving ----------------
PAVE = set()
def pave(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): PAVE.add((x, y))
pave(0, 12, 3, 19)          # the Spire Road gate
pave(0, 15, CX, 17)         # the boulevard
pave(13, 7, 33, 13)         # Spire plaza
pave(6, 9, 7, 14)           # museum steps down to the boulevard
pave(35, 7, 36, 14)         # Core Lift walk
pave(41, 13, 42, 14)        # house walk
pave(7, 18, 8, 26); pave(17, 18, 18, 26); pave(26, 18, 27, 26); pave(34, 18, 35, 26); pave(41, 18, 42, 26)   # lanes
pave(3, 26, 43, 26)         # harbor lane along the south edge
for (x, y) in [(4, 23), (4, 24), (4, 25), (20, 25), (31, 24), (31, 25), (37, 24), (37, 25)]: PAVE.add((x, y))   # door steps
def draw_pave():
    for (x, y) in PAVE:
        put(x, y, rnd.choice([0x22B] * 6 + [0x233, 0x23B]), 0, 3, 'pave')

draw_trees(); draw_pave()

# ---------------- buildings (stamped) ----------------
SECONDARY_ONLY = lambda v: (v & 0x3FF) >= 0x200
def stamp(ox, oy, w, h, nx, ny, keep=lambda v: True, flatten=True):
    for j in range(h):
        for i in range(w):
            v = ov(ox + i, oy + j)
            if not keep(v): continue
            if flatten and (v >> 10) & 3 == 0: v = (v & 0x0FFF) | (3 << 12)   # one level: walkable parts at 3
            out[ny + j][nx + i] = v; kind[(nx + i, ny + j)] = 'bldg'
stamp(23, 0, 9, 7, 19, 0)                       # the Spire (dept store), door (23,6)
stamp(6, 1, 12, 9, 1, 1, SECONDARY_ONLY)        # Museum of Renewal + its steps, doors (6,5)/(7,5)
stamp(35, 3, 4, 4, 34, 3)                       # Core Lift station (old move deleter's house), door (35,6)
stamp(41, 3, 4, 4, 39, 3)                       # Halcyon office (locked), door (40,6)
stamp(11, 11, 4, 4, 40, 9)                      # locked house, door (41,12)
stamp(23, 11, 4, 4, 3, 19)                      # clinic, door (4,22)
stamp(20, 18, 7, 7, 10, 19)                     # mart (old contest hall), door (13,25)
stamp(36, 20, 6, 5, 19, 20, SECONDARY_ONLY)     # hotel, door (20,24)
stamp(37, 11, 5, 4, 29, 20)                     # club, door (31,23)
stamp(10, 19, 4, 4, 36, 20)                     # locked house, door (37,23)

# flower beds and fences around the Spire plaza
for (x, y) in [(13, 8), (14, 8), (13, 9), (32, 8), (33, 8), (33, 9), (16, 12), (17, 12), (29, 12), (30, 12),
               (2, 12), (2, 13), (8, 11), (9, 11), (10, 11), (11, 11), (8, 13), (9, 13), (10, 13), (11, 13)]:
    if kind.get((x, y)) != 'bldg': put(x, y, 0x004, 0, 3, 'flower')

# keep the old west shore (cliff and sea where Spire Road's edge has water/cliff too)
for y in range(20, CY + 1):
    for x in range(0, 3): out[y][x] = ov(x, y); kind[(x, y)] = 'old'

# ---------------- seams with the kept parts ----------------
def walk3(v): return (v >> 10) & 3 == 0 and (v >> 12) in (0, 3, 15)
for y in range(CY + 1):                    # east seam: my x CX against old x CX+1
    o = ov(CX + 1, y); m = out[y][CX]
    if walk3(o) and not walk3(m): out[y][CX] = raw(0x001, 0, 3)
    elif not walk3(o) and (m >> 10) & 3 == 0: out[y][CX] = raw(0x251, 1, 3)
for x in range(CX + 1):                    # south seam: my row CY against old row CY+1
    o = ov(x, CY + 1); m = out[CY][x]
    if kind.get((x, CY)) in ('bldg', 'old'): continue
    if walk3(o) and not walk3(m): out[CY][x] = raw(0x001, 0, 3)
    elif not walk3(o) and (m >> 10) & 3 == 0: out[CY][x] = raw(0x251, 1, 3)

put(0, 14, 0x251, 1, 3, 'fence')    # Spire Road has a ledge on that row of its edge

SIGNS = {'HalcyonSpire_EventScript_CitySign': (3, 11), 'HalcyonSpire_EventScript_SpireSign': (25, 7),
         'HalcyonSpire_EventScript_MuseumSign': (9, 9), 'HalcyonSpire_EventScript_MartSign': (9, 25),
         'HalcyonSpire_EventScript_HotelSign': (25, 24), 'HalcyonSpire_EventScript_ClubSign': (28, 23),
         'HalcyonSpire_EventScript_CoreLiftSign': (33, 6)}
for (x, y) in SIGNS.values(): put(x, y, 0x003, 1, 3, 'sign')

open('data/layouts/HalcyonSpire/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row])) \
    if os.path.isdir('data/layouts/HalcyonSpire') else None
os.makedirs('data/layouts/HalcyonSpire', exist_ok=True)
open('data/layouts/HalcyonSpire/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
open('data/layouts/HalcyonSpire/border.bin', 'wb').write(
    subprocess.run(['git', 'show', '%s:data/layouts/LilycoveCity/border.bin' % REV], capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
ENTRY = {'id': 'LAYOUT_HALCYON_SPIRE', 'name': 'HalcyonSpire_Layout', 'width': W, 'height': H,
         'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Lilycove',
         'border_filepath': 'data/layouts/HalcyonSpire/border.bin',
         'blockdata_filepath': 'data/layouts/HalcyonSpire/map.bin', 'layout_version': 'emerald'}
ids = [l.get('id') for l in LJ['layouts']]
if 'LAYOUT_HALCYON_SPIRE' in ids: LJ['layouts'][ids.index('LAYOUT_HALCYON_SPIRE')] = ENTRY
else: LJ['layouts'].append(ENTRY)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---------------- events ----------------
p = 'data/maps/HalcyonSpire/map.json'; d = json.load(open(p))
d['layout'] = 'LAYOUT_HALCYON_SPIRE'
POS = {'LOCALID_SPIRE_WREN': (4, 16), 'LOCALID_SPIRE_CITY_GUARD_1': (22, 8), 'LOCALID_SPIRE_CITY_GUARD_2': (40, 16),
       'LOCALID_SPIRE_CITY_RICH_BOY': (29, 16), 'LOCALID_SPIRE_CITY_GIRL': (11, 16), 'LOCALID_SPIRE_CITY_JOGGER': (18, 10),
       'LOCALID_SPIRE_CITY_GENTLEMAN': (44, 14), 'LOCALID_SPIRE_CITY_KID': (24, 25), 'LOCALID_SPIRE_CITY_WORKER': (35, 22),
       'LOCALID_SPIRE_EPILOGUE_WREN': (5, 23)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
# warps in order: Spire 1F, clinic, mart, museum x2, Core Lift, Relay (harbor, unchanged)
WARPS = [(23, 6), (4, 22), (13, 25), (6, 5), (7, 5), (35, 6), (12, 32)]
for w, (x, y) in zip(d['warp_events'], WARPS): w['x'], w['y'] = x, y
def trig(x, y, var, val, s): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': val, 'script': s}
d['coord_events'] = [trig(1, y, 'VAR_ASHEN_STORY', '30', 'HalcyonSpire_EventScript_ArrivalScene') for y in range(12, 20)] + \
                    [trig(35, 7, 'VAR_ASHEN_STORY', v, 'HalcyonSpire_EventScript_CoreLiftClosed') for v in ('31', '32', '33')]
keep = [b for b in d['bg_events'] if (b['x'] > CX or b['y'] > CY)]      # harbor sign, Relay door, east door, hidden items
bg = []
def sign(x, y, s, face='BG_EVENT_PLAYER_FACING_ANY'):
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': face, 'script': s})
for s, (x, y) in SIGNS.items(): sign(x, y, s)
for x in (5, 6): sign(x, 22, 'Common_EventScript_ShowPokemonCenterSign', 'BG_EVENT_PLAYER_FACING_NORTH')
for (x, y) in [(40, 6), (41, 12), (20, 24), (31, 23), (37, 23)]:
    sign(x, y, 'HalcyonSpire_EventScript_LockedDoor', 'BG_EVENT_PLAYER_FACING_NORTH')
d['bg_events'] = bg + keep
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_HALCYON_SPIRE_CLINIC': h['x'], h['y'] = 4, 23
open('src/data/heal_locations.json', 'w').write(json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok')
