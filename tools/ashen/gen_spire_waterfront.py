"""The Halcyon Spire waterfront, redrawn (art sweep). Run from repo root, AFTER gen_halcyonspire.py (which redrew the city
core but kept Lilycove's old cells for the harbor, the east terraces and the beach). Re-runnable: it rebuilds every cell
south of row 26 and east of x 47 from scratch on top of the current layout (the core is left alone).

New plan (General pieces + a few Lilycove ones, LAYOUT_HALCYON_SPIRE):
  THE EAST TERRACE (x 48-61, rows 0-26): the core's ground carries on east; a Halcyon villa (stamp of the core's house,
     locked door 52,6), the boarded house kept in place (door 55,15), flower beds, the boulevard (rows 15-17) runs on to
     the PROMENADE along the sea wall (x 59-61, rows 2-32).
  THE SOUTH QUAY (x 3-61, rows 27-32): lawns and paving between the core's lanes and the water; the RELAY building (old
     harbor house, door 12,32) on its forecourt (rows 33-34); a stone PIER south into the sea (x 21-24, rows 33-37: the
     docker 22,34, the Super Rod angler 23,37); the harbor sign 6,30.
  THE SEA: everything else, sea walls drawn by the autotiler learned from Route 110's stone canal edges (as Floodgate
     Road). ILSE'S JETTY runs east off the promenade (x 62-67, rows 29-31; Ilse 66,30). The UNDERTOW HEADLAND (Lilycove's
     sea-cave rock, x 63-79 rows 0-9, water door 70,5) is kept, standing in open water now instead of the old shallows.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autotile import Autotiler, vanilla_cells

W, H = 80, 40
CX, CY = 47, 26
LP = 'data/layouts/HalcyonSpire/map.bin'
REV = 'c2475938'
cur = list(struct.unpack('<%dH' % (W * H), open(LP, 'rb').read()))
van = struct.unpack('<%dH' % (W * H), subprocess.run(['git', 'show', '%s:data/layouts/LilycoveCity/map.bin' % REV],
                                                    capture_output=True, check=True).stdout)
rnd = random.Random(80)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, WATER = cell(0x001), cell(0x170, 0, 1)
def inR(x, y): return y > CY or x > CX

# ---------------- plan: land / water ----------------
land = [[True] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if inR(x, y):
            land[y][x] = not (y >= 33 or x >= 62 or x <= 2)
        else:
            land[y][x] = not ((cur[y * W + x] >> 12) == 1)
for y in range(33, 35):
    for x in range(6, 19): land[y][x] = True          # the Relay's forecourt
# the headland: Lilycove's sea-cave rock and the rock stacks beside it, everything else round it is sea
HEAD = {}
for y in range(0, 6):
    for x in range(66, 75):
        v = van[y * W + x]
        if (v >> 10) & 3 or (v & 0x3FF) in (0x2B1, 0x071):
            HEAD[(x, y)] = v

at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
V, VW, VH = vanilla_cells('data/layouts/Route110/map.bin', 40, 100)
at.learn(V, VW, VH, only=lambda x, y: all(
    (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))
mask = [['L' if land[y][x] and (x, y) not in HEAD else 'W' for x in range(W)] for y in range(H)]   # the rock has its own foot

out = [row[:] for row in [cur[y * W:(y + 1) * W] for y in range(H)]]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        if not inR(x, y): continue
        if (x, y) in HEAD: put(x, y, HEAD[(x, y)], 'head'); continue
        if land[y][x]:
            v = at.pick(mask, x, y)
            put(x, y, v if v is not None else GRASS, 'shore' if v is not None else 'ground')
        else:
            v = at.pick(mask, x, y)
            put(x, y, v if v is not None and (v >> 12) == 1 else WATER, 'water')

# ---------------- trees, paving, beds ----------------
def tree_block(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            top = (y - y0) % 2 == 0
            if top: m = (0x1D4, 0x1D5) if (y == 0 or y > y0) else (0x1D6, 0x1D7)
            else: m = (0x1DC, 0x1DD) if y < y1 else (0x1E6, 0x1E7)
            put(x, y, cell(m[x % 2], 1), 'tree')
tree_block(48, 0, 61, 1)                 # the top tree line carries on
tree_block(44, 2, 49, 9)                 # and the east belt (the core's, redrawn to even rows) down to the boulevard
tree_block(3, 27, 4, 32); tree_block(46, 27, 47, 28); tree_block(48, 24, 49, 25); tree_block(56, 24, 57, 25)
tree_block(52, 27, 53, 28)

PAVE = set()
def pave(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): PAVE.add((x, y))
pave(48, 15, 61, 17)                      # the boulevard runs on to the sea wall
pave(59, 2, 61, 32)                       # the promenade
pave(52, 7, 53, 14)                       # the villa's walk
pave(5, 31, 61, 32)                       # the south quay's promenade
for x0 in (7, 17, 26, 34, 41):            # the core's lanes come down to it
    pave(x0, 27, x0 + 1, 30)
pave(6, 33, 18, 34)                       # the Relay forecourt
for (x, y) in PAVE:
    if kind.get((x, y)) in ('ground', 'shore') and inR(x, y):
        put(x, y, cell(rnd.choice([0x22B] * 6 + [0x233, 0x23B])), 'pave')
for (x0, y0, x1, y1) in ((54, 3, 57, 4), (51, 10, 51, 13), (55, 9, 57, 9), (11, 27, 13, 27), (21, 28, 24, 29),
                         (29, 28, 32, 28), (37, 28, 39, 29), (44, 29, 47, 30), (53, 21, 57, 22)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if kind.get((x, y)) == 'ground': put(x, y, cell(0x004), 'flower')

# ---------------- stamps ----------------
def stamp_from(src, ox, oy, w, h, nx, ny, flatten=True):
    for j in range(h):
        for i in range(w):
            v = src(ox + i, oy + j)
            if flatten and (v >> 10) & 3 == 0: v = (v & 0x0FFF) | (3 << 12)
            put(nx + i, ny + j, v, 'bldg')
CUR = lambda x, y: cur[y * W + x]
VAN = lambda x, y: van[y * W + x]
stamp_from(VAN, 11, 11, 4, 4, 51, 3)      # the Halcyon villa (same house as the core's), door (52,6)
stamp_from(CUR, 54, 12, 4, 4, 54, 12)     # the boarded house, kept in place (door 55,15)
stamp_from(CUR, 9, 27, 7, 6, 9, 27)       # the Relay building (old harbor house), door (12,32)
put(6, 30, cell(0x003, 1), 'sign')        # harbor sign
put(54, 6, cell(0x003, 1), 'sign')        # villa sign (locked door line)

# piers: General's stone platform (055-057 top, 05d-05f middle, 065-067 tip)
def pier_v(x0, x1, y0, y1):               # running south from the quay
    for y in range(y0, y1 + 1):
        tip = y == y1
        for x in range(x0, x1 + 1):
            e = 0 if x == x0 else 2 if x == x1 else 1
            m = (0x065, 0x066, 0x067)[e] if tip else (0x05D, 0x05E, 0x05F)[e]
            put(x, y, cell(m, 0 if (e == 1 and not tip) else 1, 3), 'pier')
def pier_h(x0, x1, y0, y1):               # running east from the promenade
    for x in range(x0, x1 + 1):
        tip = x == x1
        for y in range(y0, y1 + 1):
            e = 0 if y == y0 else 2 if y == y1 else 1
            m = (0x057, 0x05F, 0x067)[e] if tip else (0x056, 0x05E, 0x066)[e]
            put(x, y, cell(m, 0 if (e == 1 and not tip) else 1, 3), 'pier')
pier_v(21, 24, 33, 38)
pier_h(62, 67, 29, 31)

# ---------------- seams with the core ----------------
def walk(v): return (v >> 10) & 3 == 0 and (v >> 12) in (0, 3, 15)
for y in range(CY + 1):
    v = out[y][CX]
    if (v & 0x3FF) == 0x251 and walk(out[y][CX + 1]): out[y][CX] = GRASS
for x in range(3, CX + 1):                # the core's south seam fences: the quay below is open now
    v = out[CY][x]
    if (v & 0x3FF) == 0x251: out[CY][x] = cell(0x22B) if (x, CY - 1) in PAVE or (out[CY - 1][x] & 0x3FF) in (0x22B, 0x233, 0x23B) else GRASS

open(LP, 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/HalcyonSpire/map.json'; d = json.load(open(p))
POS = {'LOCALID_SPIRE_CITY_DOCKER': (22, 34), 'LOCALID_SPIRE_CITY_ANGLER': (23, 37),
       'LOCALID_SPIRE_CITY_OLD_COUPLE_M': (34, 30), 'LOCALID_SPIRE_CITY_OLD_COUPLE_F': (33, 30),
       'LOCALID_SPIRE_CITY_ITEM_10': (61, 27), 'LOCALID_SPIRE_BEACH_ILSE': (66, 30),
       'LOCALID_SPIRE_CITY_PAINTER': (55, 20), 'LOCALID_SPIRE_CITY_MAN': (28, 29), 'LOCALID_SPIRE_CITY_WOMAN': (38, 31)}
for o in d['object_events']:
    if o['local_id'] in POS: o['x'], o['y'] = POS[o['local_id']]
    if o['local_id'] == 'LOCALID_SPIRE_CITY_ANGLER': o['movement_type'] = 'MOVEMENT_TYPE_FACE_DOWN'
    if o['local_id'] == 'LOCALID_SPIRE_BEACH_ILSE': o['movement_type'] = 'MOVEMENT_TYPE_FACE_LEFT'
HID = {'FLAG_HIDDEN_ITEM_LILYCOVE_CITY_HEART_SCALE': (36, 32), 'FLAG_HIDDEN_ITEM_LILYCOVE_CITY_PP_UP': (60, 7),
       'FLAG_HIDDEN_ITEM_LILYCOVE_CITY_POKE_BALL': (64, 30)}
d['bg_events'] = [b for b in d['bg_events'] if not (b.get('script') == 'HalcyonSpire_EventScript_LockedDoor' and (b['x'], b['y']) == (52, 6))]
for b in d['bg_events']:
    if b['type'] == 'hidden_item' and b['flag'] in HID: b['x'], b['y'] = HID[b['flag']]
d['bg_events'].append({'type': 'sign', 'x': 52, 'y': 6, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                       'script': 'HalcyonSpire_EventScript_LockedDoor'})
d['bg_events'] = [b for b in d['bg_events'] if not (b.get('script') == 'HalcyonSpire_EventScript_VillaSign')]
d['bg_events'].append({'type': 'sign', 'x': 54, 'y': 6, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
                       'script': 'HalcyonSpire_EventScript_VillaSign'})
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

sp = 'data/maps/HalcyonSpire/scripts.inc'; s = open(sp).read()
if 'HalcyonSpire_EventScript_VillaSign::' not in s:
    s += '''
@ >>> waterfront (tools/ashen/gen_spire_waterfront.py)
HalcyonSpire_EventScript_VillaSign::
	msgbox HalcyonSpire_Text_VillaSign, MSGBOX_SIGN
	end

HalcyonSpire_Text_VillaSign:
	.string "HALCYON EXECUTIVE RESIDENCE\\n"
	.string "Sea views. Staff by appointment.$"
@ <<< waterfront
'''
    open(sp, 'w').write(s)
print('ok')
