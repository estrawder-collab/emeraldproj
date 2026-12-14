"""Saltgate Docks, redrawn (city redesign tier 1). Run from repo root. Re-runnable: it always starts from the layout as it
was before the redesign (git REV below) for its building stamps, and rewrites the whole layout.

The old map was Slateport's layout with our buildings on it. The new one (44x52) is laid out from scratch:
  - a forest band across the north with the gate road to the Old Rail Bridge (moved east: x 27-28),
  - the open sea down the whole west side and along the south, a harbor basin cut into the west quay,
  - a stone quay town: paving everywhere, lawns with rounded borders, the market square in cobble,
  - a pier south into the sea and an east-west jetty where the player washes up (pier scene row 49).
Coastline, lawn borders and forest edges are drawn by small rule tables taken from how Slateport's own pieces are used
(quay curb 245/25d/234/23c + corners, water shading 189/190/192/188/198/178/179, lawn rim 2de/34c/2dd/345/343/2d6/33c/2d5).
Buildings, the gate, the statue, market stalls and boats are stamped from the old layout (boards and ruin art included).
Also updates: events, both sides of the Old Rail Bridge connection, heal locations, the ferry's arrival point.
After it: gen_seam_tiles, gen_border_subst.py, gen_edge_extend.py, gen_rad_items.py, gen_static.py, check_maps / check_reach.
"""
import json, os, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REV = 'd818d2ae'        # last commit with the Slateport-shaped Saltgate
W, H = 44, 52
def rd(p): return open(p).read()
def wj(p, d): open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:60]); open(p, 'w').write(s.replace(a, b))

old = subprocess.run(['git', 'show', '%s:data/layouts/SaltgateDocks/map.bin' % REV], capture_output=True, check=True).stdout
OW = 40
oldv = list(struct.unpack('<%dH' % (40 * 60), old[:40 * 60 * 2]))
def ov(x, y): return oldv[y * OW + x]

# ---------------- the plan ----------------
# '~' water  '.' paving  'g' lawn  ',' tall grass (a lawn cell)  'T' forest (a lawn cell for the rim rules)
P = [['.'] * W for _ in range(H)]
def fill(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            P[y][x] = c
fill(0, 0, 43, 7, 'T')                 # north forest
fill(0, 8, 24, 8, 'g'); fill(32, 8, 40, 8, 'g')
fill(41, 0, 43, 45, 'T'); fill(40, 8, 40, 45, 'g')      # east forest + its lawn margin
fill(0, 16, 9, 51, '~')                # the open sea down the west side
fill(0, 9, 1, 15, '~')                 # ... and up past the west quay (it used to run off the map edge: an invisible wall)
fill(0, 46, 43, 51, '~')               # and along the south
fill(10, 29, 20, 33, '~')              # the harbor basin
fill(30, 46, 33, 47, '.')              # the pier
fill(23, 48, 41, 50, '.')              # the jetty
fill(10, 8, 21, 14, 'g')               # the park around the old fight club
fill(10, 10, 11, 13, ','); fill(19, 10, 21, 13, ',')
fill(33, 40, 39, 44, 'g'); fill(35, 41, 38, 43, ',')    # a green by the flats
fill(22, 28, 27, 33, 'g'); fill(23, 29, 26, 31, 'T')     # a little grove east of the basin
fill(11, 9, 11, 13, ',')

LAND = lambda c: c != '~'
def at(x, y, default='~'):
    return P[y][x] if 0 <= x < W and 0 <= y < H else None

# ---------------- autotile ----------------
FOREST, TRUNK, GRASS, TALL, PAVE = 0x0C6, 0x016, 0x001, 0x00D, 0x202
LAWN_RIM = {'N': 0x34C, 'S': 0x33C, 'W': 0x345, 'E': 0x343, 'NW': 0x2DE, 'NE': 0x2DD, 'SW': 0x2D6, 'SE': 0x2D5}
CURB = {'N': 0x245, 'S': 0x25D, 'W': 0x234, 'E': 0x23C, 'NW': 0x255, 'NE': 0x24D, 'SW': 0x2FE, 'SE': 0x2FF}
out = [[0] * W for _ in range(H)]
def put(x, y, mt, col, elev): out[y][x] = mt | (col << 10) | (elev << 12)

def same(x, y, cls, dx, dy):
    c = at(x + dx, y + dy)
    return True if c is None else (c in cls)        # off-map counts as more of the same

for y in range(H):
    for x in range(W):
        c = P[y][x]
        if c == '~':
            n, s, w, e = (not same(x, y, '~', 0, -1)), (not same(x, y, '~', 0, 1)), (not same(x, y, '~', -1, 0)), (not same(x, y, '~', 1, 0))
            nw, ne = (not same(x, y, '~', -1, -1)), (not same(x, y, '~', 1, -1))
            if n: mt = 0x189
            elif w: mt = 0x190 if nw else 0x179
            elif e: mt = 0x192 if ne else 0x178
            elif nw: mt = 0x198
            elif ne: mt = 0x188
            else: mt = 0x170
            put(x, y, mt, 0, 1)
            continue
        # land next to water: the quay curb
        wn, ws, ww, we = [not same(x, y, '.g,T', dx, dy) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        if wn or ws or ww or we:
            k = ('N' if wn else 'S' if ws else '') + ('W' if ww else 'E' if we else '')
            put(x, y, CURB[k], 1, 0)
            continue
        if c == '.':
            put(x, y, PAVE, 0, 3)
            continue
        if c == 'T':
            below = at(x, y + 1)
            put(x, y, TRUNK if below not in ('T', None) else FOREST, 1, 0)
            continue
        # lawn: rim where it meets paving
        pn, ps, pw, pe = [at(x + dx, y + dy) == '.' for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        k = ('N' if pn else 'S' if ps else '') + ('W' if pw else 'E' if pe else '')
        if k: put(x, y, LAWN_RIM[k], 0, 3)
        else: put(x, y, TALL if c == ',' else GRASS, 0, 3)

# bollards along the straight quay curbs, crates and pots on the quays
for y in range(H):
    for x in range(W):
        if out[y][x] & 0x3FF in (CURB['N'], CURB['S']) and x % 6 == 3:
            put(x, y, 0x32D, 1, 0)
for x, y in [(20, 36), (21, 36), (20, 37), (21, 39), (23, 44), (24, 49), (37, 45 - 1), (11, 27), (12, 27), (38, 15)]:
    if P[y][x] == '.': put(x, y, 0x33F, 1, 0)
for x, y in [(23, 36), (34, 36), (31, 15), (20, 15)]:
    if P[y][x] == '.': put(x, y, 0x20C, 1, 0)

# ---------------- stamps from the old layout: (old x, old y, w, h) -> new (x, y) ----------------
STAMPS = [
    ((15, 0, 7, 9), (25, 0)),     # the north gate: fences, path, canopy
    ((7, 8, 7, 5), (12, 9)),      # the old fight club (dome) with its bushes
    ((25, 7, 7, 6), (32, 9)),     # the harbor master's office
    ((4, 16, 4, 4), (11, 16)),    # boarded purple house
    ((18, 16, 4, 4), (21, 16)),   # clinic
    ((12, 23, 4, 4), (26, 16)),   # mart
    ((2, 22, 5, 5), (11, 21)),    # boarded green house
    ((28, 22, 6, 6), (16, 21)),   # the archive
    ((30, 51, 6, 5), (22, 22)),   # the statue on its lawn
    ((2, 40, 12, 12), (28, 22)),  # the market square
    ((24, 32, 8, 7), (12, 35)),   # Dex's warehouse gym
    ((20, 42, 10, 3), (24, 37)),  # the flats (the player's has the red door)
    ((36, 37, 3, 2), (12, 30)), ((36, 37, 3, 2), (16, 31)), ((36, 37, 3, 2), (36, 46)),   # boats
]
for (ox, oy, w, h), (nx, ny) in STAMPS:
    for j in range(h):
        for i in range(w):
            out[ny + j][nx + i] = ov(ox + i, oy + j)
# boats out in open water need their hull's bottom row (Slateport 348-34a); moored ones hide it behind the quay
for (ox, oy, w, h), (nx, ny) in STAMPS:
    if (w, h) == (3, 2) and all(out[ny + 2][nx + i] & 0x3FF == 0x170 for i in range(3)):
        for i in range(3):
            out[ny + 2][nx + i] = (out[ny + 2][nx + i] & ~0x3FF) | (0x348 + i)

# ---------------- write the layout ----------------
open('data/layouts/SaltgateDocks/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))
LJ = json.load(open('data/layouts/layouts.json'))
for l in LJ['layouts']:
    if l.get('id') == 'LAYOUT_SALTGATE_DOCKS':
        l['width'], l['height'] = W, H
wj('data/layouts/layouts.json', LJ)

# ---------------- events ----------------
p = 'data/maps/SaltgateDocks/map.json'; d = json.load(open(p))
POS = {'LOCALID_DOCKS_ILSE': (39, 49), 'LOCALID_DOCKS_CORIN': (32, 49), 'LOCALID_DOCKS_DOCKWORKER': (22, 43),
       'LOCALID_DOCKS_WATER_SELLER': (30, 20), 'LOCALID_DOCKS_DEX': (14, 42), 'LOCALID_DOCKS_BOONE': (11, 44),
       'LOCALID_DOCKS_RIKA': (3, 12), 'LOCALID_DOCKS_TACK': (25, 49), 'LOCALID_DOCKS_OLD_FISHER': (26, 44),
       'LOCALID_DOCKS_BLACK_MARKET': (29, 35), 'LOCALID_DOCKS_GUARD_1': (26, 3), 'LOCALID_DOCKS_GUARD_2': (30, 3)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] == 'LOCALID_DOCKS_OLD_FISHER': o['movement_type'] = 'MOVEMENT_TYPE_FACE_DOWN'   # fishing off the quay
    if o['local_id'] == 'LOCALID_DOCKS_BOONE': o['movement_type'] = 'MOVEMENT_TYPE_FACE_UP'   # the warehouse's west corner
    if o['local_id'] == 'LOCALID_DOCKS_RIKA': o['movement_type'] = 'MOVEMENT_TYPE_FACE_RIGHT'   # the old west quay
    if o['local_id'] == 'LOCALID_DOCKS_TACK': o['movement_type'] = 'MOVEMENT_TYPE_FACE_RIGHT'   # the jetty's far end, off the path
d['warp_events'] = [{'x': 25, 'y': 39, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS_PLAYER_FLAT', 'dest_warp_id': '0'},
                    {'x': 22, 'y': 19, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS_CLINIC', 'dest_warp_id': '0'},
                    {'x': 27, 'y': 19, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS_MART', 'dest_warp_id': '0'},
                    {'x': 14, 'y': 41, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS_GYM', 'dest_warp_id': '0'}]
d['coord_events'] = [{'type': 'trigger', 'x': x, 'y': 5, 'elevation': 3, 'var': 'VAR_SALTGATE_STATE', 'var_value': '0',
                      'script': 'SaltgateDocks_EventScript_GateBlocked'} for x in range(26, 31)]   # the gate, under the guards
SIGNS = {'SaltgateDocks_EventScript_FightClubDoor': [(15, 13)], 'SaltgateDocks_EventScript_ArchiveDoor': [(18, 25), (19, 25)],
         'SaltgateDocks_EventScript_BoardedDoor': [(12, 19), (13, 25)], 'SaltgateDocks_EventScript_HarborMasterDoor': [(35, 14)]}
bg = [b for b in d['bg_events'] if b['type'] != 'sign']
for script, spots in SIGNS.items():
    for x, y in spots:
        bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                   'script': script})
d['bg_events'] = bg
for c in d['connections']:
    if c['map'] == 'MAP_OLD_RAIL_BRIDGE': c['offset'] = 10
wj(p, d)
p = 'data/maps/OldRailBridge/map.json'; d = json.load(open(p))
for c in d['connections']:
    if c['map'] == 'MAP_SALTGATE_DOCKS': c['offset'] = -10
wj(p, d)

hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_SALTGATE_DOCKS': h['x'], h['y'] = 25, 40
    if h['id'] == 'HEAL_LOCATION_SALTGATE_CLINIC': h['x'], h['y'] = 22, 20
wj('src/data/heal_locations.json', hl)
s = rd('data/maps/AshenFerryDeck/scripts.inc')
import re
s = re.sub(r'warpsilent MAP_SALTGATE_DOCKS, \d+, \d+', 'warpsilent MAP_SALTGATE_DOCKS, 38, 49', s)
open('data/maps/AshenFerryDeck/scripts.inc', 'w').write(s)
print('ok')
