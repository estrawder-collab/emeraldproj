"""Old Highway, redrawn (route redesign, tier 2). Run from repo root. Re-runnable (layout drawn from scratch; the glass
workshop is stamped from the old Route 113 layout at REV; new art is (re)drawn into the map's own tileset copy, reset to the
Fallarbor tileset at REV first).

Old: Route 113 as-is. New (100x20): the four-lane highway from Lanternrow to the Glassfields, abandoned since the blast.
Asphalt with a dashed centre line (rows 8-11) between steel guardrails (rows 7 and 12) that are broken open here and there;
wrecked cars stall in the lanes and ash has drifted over the tarmac in places (ash grass, wild POKeMON). Outside the rails:
ash shoulders, the old glass workshop, and ash-choked woods north and south.
After it: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static; check_maps, check_reach, check_edges, check_routes.
"""
import json, os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from own_tileset import ensure_own_tileset
from gen_ruins import ingame_layouts

REV = 'd9624964'
W, H = 100, 20
old = subprocess.run(['git', 'show', '%s:data/layouts/Route113/map.bin' % REV], capture_output=True, check=True).stdout
ov = lambda x, y: struct.unpack_from('<H', old, (y * W + x) * 2)[0]
rnd = random.Random(113)

layout_id, label = ensure_own_tileset('OldHighway')
from tsedit import TilesetEditor
from mapedit import _ts_dir
td = _ts_dir(label)
for f in ('tiles.png', 'metatiles.bin', 'metatile_attributes.bin'):
    blob = subprocess.run(['git', 'show', '%s:data/tilesets/secondary/fallarbor/%s' % (REV, f)], capture_output=True,
                          check=True).stdout
    open(os.path.join(td, f), 'wb').write(blob)

# ---------------- new art ----------------
# protect every metatile the old map used (the new map only uses those, plus the new art): start from its old blocks
open('data/layouts/OldHighway/map.bin', 'wb').write(old)
ed = TilesetEditor('gTileset_General', label, set(ingame_layouts()) | {layout_id})
G = 3                                   # palette 3: white 1, greys 2 (213) 3 (189) 4 (164) 5 (131), outline 8
C = 1                                   # palette 1: whites/blue-greys 1-8, reds 11-14
def blank(): return [[0] * 16 for _ in range(16)]
def asphalt(seed):
    r = random.Random(seed); pix = blank()
    for y in range(16):
        for x in range(16):
            v = r.random()
            pix[y][x] = 8 if v < 0.04 else 4 if v < 0.16 else 5
    return pix
ASPH = [asphalt(i) for i in range(3)]
def meta(bottom_pix, bottom_pal, top_pix=None, top_pal=G, attr=0):
    bot = ed.put_layer(bottom_pix, [bottom_pal] * 4)
    top = ed.put_layer(top_pix, [top_pal] * 4) if top_pix else [0, 0, 0, 0]
    return ed.new_metatile(bot + top, attr)
ASPHALT = [meta(a, G) for a in ASPH]
def with_dash(a, y0):
    pix = [row[:] for row in a]
    for y in (y0, y0 + 1):
        for x in range(3, 11): pix[y][x] = 1
    return pix
DASH = meta(with_dash(ASPH[0], 14), G)                 # bottom edge of row 9: the centre line
def cracked(a):
    pix = [row[:] for row in a]; x = 2
    for y in range(16):
        x = max(1, min(14, x + random.Random(y).choice((-1, 0, 1, 1))))
        pix[y][x] = 8
    return pix
CRACK = meta(cracked(ASPH[1]), G)
ash_floor = ed.meta(0x218)[:4]
def rail_pix(broken=False):
    pix = blank()
    for x in range(16):
        if broken and 6 <= x <= 10: continue
        for y, c in ((5, 8), (6, 2), (7, 3), (8, 3), (9, 8)):
            pix[y if not broken or x < 6 else y + (x - 10)][x] = c
    for px in (3, 11):
        if broken and px == 11: continue
        for y in range(5, 15): pix[y][px] = pix[y][px] if pix[y][px] in (2, 3) else 4
        for y in range(5, 15): pix[y][px + 1] = 8
    return pix
def top_meta(bottom4, top_pix, pal, attr):
    return ed.new_metatile(list(bottom4) + ed.put_layer(top_pix, [pal] * 4), attr)
RAIL = top_meta(ash_floor, rail_pix(), G, 0)
RAIL_BROKEN = top_meta(ash_floor, rail_pix(True), G, 0)
def car_image(body, shade, roof, burnt=False):
    """32x16 top-down wreck, facing right."""
    img = [[0] * 32 for _ in range(16)]
    for y in range(2, 14):
        for x in range(1, 31):
            if (x in (1, 30) and y in (2, 13)): continue
            img[y][x] = body if y > 3 else shade
    for y in range(4, 12):
        for x in range(9, 23): img[y][x] = roof
    for y in range(4, 12):
        for x in (19, 20, 21): img[y][x] = 7          # windscreen
        for x in (10, 11): img[y][x] = 7              # rear window
    for x in (5, 6, 7, 23, 24, 25):
        img[1][x] = img[14][x] = 8                    # tyres
    if burnt:
        r = random.Random(7)
        for _ in range(40):
            img[r.randrange(2, 14)][r.randrange(1, 31)] = r.choice((8, 7, 12))
    for y in range(16):
        for x in range(32):
            if img[y][x] == 0 and any(0 <= y + dy < 16 and 0 <= x + dx < 32 and img[y + dy][x + dx] not in (0, 8)
                                      for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                img[y][x] = 8
    return img
def car_metas(img):
    out = []
    for cx in range(2):
        pix = [[img[y][cx * 16 + x] for x in range(16)] for y in range(16)]
        out.append(ed.new_metatile(list(ed.meta(ASPHALT[0])[:4]) + ed.put_layer(pix, [C] * 4), 0))
    return out
CARS = [car_metas(car_image(13, 14, 12)), car_metas(car_image(5, 6, 4)), car_metas(car_image(6, 7, 5, True))]
ed.save()

# ---------------- layout ----------------
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
ASH = cell(0x218)
out = [[ASH] * W for _ in range(H)]
kind = {}
def put(x, y, v, k):
    out[y][x] = v; kind[(x, y)] = k

# woods north and south (ash trees, some charred), with a few bites taken out of them
wood = set()
for x in range(W):
    for y in range(0, 4): wood.add((x, y))
    for y in range(16, 20): wood.add((x, y))
for x0, x1 in ((18, 23), (30, 37), (50, 55), (63, 68), (86, 91)):
    for x in range(x0, x1 + 1):
        for y in (2, 3): wood.discard((x, y))
for x0, x1 in ((12, 17), (26, 33), (44, 49), (70, 77), (84, 89)):
    for x in range(x0, x1 + 1):
        for y in (16, 17): wood.discard((x, y))
for y in range(4, 6): wood.update({(0, y), (1, y)})                     # Lanternrow's edge has woods above the road
for (x, y) in sorted(wood):
    above = (x, y - 1) in wood
    top_row = (y - min(yy for (xx, yy) in wood if xx == x and yy <= y and all((x, k) in wood for k in range(yy, y + 1)))) % 2 == 0
    pair = x // 2
    burnt = random.Random(pair * 131 + y // 2).random() < 0.35
    if top_row:
        m = (0x238, 0x23C) if burnt else ((0x26B, 0x26C) if above else (0x206, 0x207))
    else:
        m = (0x239, 0x23D) if burnt else (0x273, 0x274)
    put(x, y, cell(m[x % 2], 1), 'wood')

# the highway
for x in range(W):
    for y in range(8, 12):
        put(x, y, cell(ASPHALT[rnd.randrange(3)] if rnd.random() < 0.9 else CRACK), 'road')
    put(x, 9, cell(DASH), 'road')
GAPS_N = [(3, 5), (19, 21), (33, 35), (51, 53), (65, 67), (93, 95)]
GAPS_S = [(13, 15), (29, 31), (45, 46), (66, 67), (73, 75), (86, 88)]
for x in range(W):
    for y, gaps in ((7, GAPS_N), (12, GAPS_S)):
        if any(a <= x <= b for a, b in gaps):
            put(x, y, cell(ASPHALT[0]), 'road')
        elif any(x == a - 1 or x == b + 1 for a, b in gaps) and rnd.random() < 0.5:
            put(x, y, cell(RAIL_BROKEN, 1), 'rail')
        else:
            put(x, y, cell(RAIL, 1), 'rail')
# the ends of the map: open road (Lanternrow's road and the Glassfields' approach join here)
for y in (7, 12):
    for x in (0, 1, W - 2, W - 1): put(x, y, cell(ASPHALT[0]), 'road')
# wrecked cars in the lanes (always leaving a lane free)
for (x, y, k) in ((9, 10, 0), (16, 8, 1), (24, 11, 2), (38, 9, 0), (42, 10, 2), (57, 8, 1), (61, 11, 0), (78, 9, 2),
                  (80, 10, 1), (90, 11, 0)):
    a, b = CARS[k]
    put(x, y, cell(a, 1), 'car'); put(x + 1, y, cell(b, 1), 'car')
# ash drifts over the tarmac (encounters)
for (x0, x1, y0, y1) in ((26, 31, 8, 9), (47, 52, 10, 11), (68, 72, 8, 10), (83, 86, 10, 11)):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            if kind.get((x, y)) == 'road': put(x, y, cell(0x20A), 'drift')
# shoulders: ash grass patches, rocks
for (x0, x1, y0, y1) in ((6, 15, 4, 6), (22, 29, 4, 5), (40, 49, 4, 6), (56, 62, 4, 6), (74, 84, 4, 6),
                         (3, 11, 13, 15), (18, 27, 13, 14), (34, 43, 13, 15), (52, 64, 13, 15), (78, 85, 13, 14)):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            if (x, y) not in kind: put(x, y, cell(0x20A), 'grass')
for (x, y) in ((17, 5), (39, 14), (48, 5), (69, 14), (92, 14), (72, 5)):
    if (x, y) not in kind: put(x, y, cell(0x244, 1), 'rock')
# the glass workshop (old layout), sign 31,5 and door 33,5
for j in range(4):
    for i in range(6):
        put(31 + i, 2 + j, ov(31 + i, 2 + j), 'stamp')

SIGNS = {'OldHighway_EventScript_WestSign': (4, 6), 'OldHighway_EventScript_EastSign': (94, 6),
         'OldHighway_EventScript_AshTip': (58, 13)}
for (x, y) in SIGNS.values(): put(x, y, cell(0x003, 1), 'sign')
open('data/layouts/OldHighway/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for row in out for v in row]))

# ---------------- events ----------------
p = 'data/maps/OldHighway/map.json'; dj = json.load(open(p))
POS = {'LOCALID_HIGHWAY_DILLON': (12, 8, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_HIGHWAY_SOPHIE': (22, 4, 'MOVEMENT_TYPE_WALK_DOWN_AND_UP'),
       'LOCALID_HIGHWAY_COBY': (44, 13, 'MOVEMENT_TYPE_WALK_UP_AND_DOWN'),
       'LOCALID_HIGHWAY_DRIFTER': (35, 6, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN'),
       'LOCALID_HIGHWAY_JAYLEN': (60, 8, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_HIGHWAY_KID': (66, 14, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT'),
       'LOCALID_HIGHWAY_LUNG': (70, 11, 'MOVEMENT_TYPE_FACE_UP'),
       'LOCALID_HIGHWAY_WYATT': (85, 8, 'MOVEMENT_TYPE_FACE_DOWN'),
       'LOCALID_HIGHWAY_ITEM_BALL_5': (52, 4, None), 'LOCALID_HIGHWAY_ITEM_BALL_6': (88, 15, None),
       'LOCALID_HIGHWAY_ITEM_BALL_11': (14, 15, None)}
for o in dj['object_events']:
    if o['local_id'] in POS:
        x, y, mv = POS[o['local_id']]; o['x'], o['y'] = x, y
        if mv: o['movement_type'] = mv
    if o['local_id'] in ('LOCALID_HIGHWAY_SOPHIE', 'LOCALID_HIGHWAY_COBY'):
        o['trainer_sight_or_berry_tree_id'] = '2'
bg = []
for s, (x, y) in SIGNS.items():
    bg.append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': s})
bg.append({'type': 'sign', 'x': 31, 'y': 5, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
           'script': 'OldHighway_EventScript_WorkshopSign'})
bg.append({'type': 'sign', 'x': 33, 'y': 5, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
           'script': 'OldHighway_EventScript_WorkshopDoor'})
HID = {'ITEM_TM_DOUBLE_TEAM': (24, 5), 'ITEM_ETHER': (66, 4), 'ITEM_NUGGET': (75, 15)}
for b in dj['bg_events']:
    if b['type'] == 'hidden_item':
        b['x'], b['y'] = HID.get(b['item'], (30, 14)); bg.append(b)
dj['bg_events'] = bg
open(p, 'w').write(json.dumps(dj, indent=2, ensure_ascii=False) + '\n')
print('ok', layout_id, label)
