"""Nadia's signal-yard gym (Rustline), redrawn (gym redesign). Run from repo root. Re-runnable.

Old: Mauville gym as-is (10x21). New: own LAYOUT_RUSTLINE_GYM 16x30 in the Mauville gym art. Nadia's dais (rows 0-5)
and the entrance hall (rows 26-29) are stamped from the vanilla gym; between them three signal lines cross the hall
(rows 11-12, 16-17, 21-22): a pole every third column, a two-wide beam gate between poles (green or red beam, or a
pair of dead poles), and pole fences (stacked poles) split the yards between the lines into lanes. Green beams block
while the barrier flag is clear, red ones while it is set; the four floor switches flip every beam (a switch does
nothing if it was the last one pressed), as in vanilla, so the puzzle has two phases. Nadia's gate (7-8,6-7) is green.

The C side (field_specials.c, MauvilleGymPressSwitch / SetDefaultBarriers / DeactivatePuzzle) reads the switch coords
and the map size from src/data/ashen_rustline_gym.h, written here, and scans the whole map. METATILE_MauvilleGym_
FloorTile (0x21A) must not appear as plain floor (the toggle turns it into a red vertical beam): floor is 0x20A.
The alternate-phase restore on load is `special MauvilleGymSetDefaultBarriers` (one flip of the default layout).
Checked by tools/ashen/check_nadia_gym.py (route, soft-locks, trainers).
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

W, H = 16, 30
POLES = [0, 3, 6, 9, 12, 15]; GATES = [1, 4, 7, 10, 13]
LINES = {'L1': 11, 'L2': 16, 'L3': 21}
COMP = {'A': (8, 11), 'B': (13, 16), 'C': (18, 21), 'D': (23, 25)}
# ---- the puzzle, found by an annealing search (longest route, no soft-lock state, trainers in place):
# hall -> west yard -> up the red gate (4-5,22) -> SWITCH 3 (1,18): red/green flip -> back down the green gate (1-2,22)
# -> up the middle lane (7-8) -> lower east -> down (10-11,22) -> SWITCH 2 (14,24) -> up (13-14,22) and (10-11,17) ->
# the long yard -> up the red gate (4-5,12) -> SWITCH 1 (14,10) -> Nadia's green gate. SWITCH 4 (0,19) sits beside 3.
# The west lanes of the top two yards are fenced off (scenery).
GATECFG = {'L1': 'XRXXX', 'L2': 'XXGRG', 'L3': 'GRGGR'}
COLS = [(3, 8, 12), (3, 13, 17), (6, 18, 22), (9, 18, 22), (9, 23, 25)]
SWITCHES = [(14, 10), (14, 24), (1, 18), (0, 19)]          # Switch1..4
TRAINERS = {'LOCALID_RUSTLINE_GYM_SHAWN': (11, 9, 'MOVEMENT_TYPE_FACE_DOWN', 1),
            'LOCALID_RUSTLINE_GYM_BEN': (9, 14, 'MOVEMENT_TYPE_FACE_DOWN', 2),
            'LOCALID_RUSTLINE_GYM_VIVIAN': (13, 20, 'MOVEMENT_TYPE_FACE_LEFT', 3),
            'LOCALID_RUSTLINE_GYM_KIRK': (6, 24, 'MOVEMENT_TYPE_FACE_LEFT', 2)}
NADIA, GUIDE = (8, 2), (10, 29)
DOOR = [(7, 29), (8, 29)]
STATUE_SIGNS = [(6, 27), (9, 27)]

def cell(m, col=0, elev=0): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
VL = next(l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == 'LAYOUT_MAUVILLE_CITY_GYM')
V = grid(open(VL['blockdata_filepath'], 'rb').read(), 10, 21)
VOID = cell(0x001, 1)
g = [[cell(0x20A)] * W for _ in range(H)]
# dais: vanilla x 2-7 rows 0-5 at x 5-10, void around
for y in range(6):
    for x in range(W): g[y][x] = VOID
    for x in range(6): g[y][5 + x] = raw(V[y][2 + x])
# top walls rows 6-7, Nadia's gate between poles at x 6 / 9
for x in range(5): g[6][x], g[7][x] = cell(0x213, 1), cell(0x20E, 1)
for x in range(11, W): g[6][x], g[7][x] = cell(0x213, 1), cell(0x20E, 1)
g[6][5], g[7][5] = cell(0x215, 1), cell(0x21D, 1)
g[6][10], g[7][10] = cell(0x217, 1), cell(0x21F, 1)
for y in (6, 7):
    for x in range(4): g[y][6 + x] = raw(V[y][3 + x])          # 246 220 221 247 / 246 228 229 247
g[8][6] = g[8][9] = cell(0x24E, 1)
for x in list(range(0, 6)) + list(range(10, W)): g[8][x] = cell(0x202)
g[8][5] = g[8][10] = cell(0x24F)
# signal lines
GT = {'G': ((0x220, 0x221), (0x228, 0x229), 1), 'R': ((0x232, 0x233), (0x23A, 0x23B), 0), 'X': ((0x210, 0x211), (0x218, 0x219), 1)}
for ln, y in LINES.items():
    for x in POLES: g[y][x], g[y + 1][x] = cell(0x210), cell(0x218, 1)
    for i, gx in enumerate(GATES):
        top, bot, imp = GT[GATECFG[ln][i]]
        for k in range(2): g[y][gx + k], g[y + 1][gx + k] = cell(top[k]), cell(bot[k], imp)
# pole fences (x, y0, y1): solid from y0 to y1, a stack of pole bodies on a base; the pole above (a line pole's base, or
# the gate pole's) becomes a body too, so the stack hangs from it and the line pole's head tops it
for x, y0, y1 in sorted(COLS, key=lambda c: c[1]):
    for y in range(y0, y1 + 1): g[y][x] = cell(0x246, 1)
    g[y1][x] = cell(0x24E, 1)
    if g[y0 - 1][x] & 0x3FF in (0x218, 0x24E): g[y0 - 1][x] = cell(0x246, 1)
for x, y in SWITCHES: g[y][x] = cell(0x205, 0, 3)
# hall: vanilla rows 17-20 at x 3-12
for y in range(4):
    for x in range(W): g[26 + y][x] = VOID if y else cell(0x244, 1)
    for x in range(10): g[26 + y][3 + x] = raw(V[17 + y][x])
for x in range(3, 13):
    if g[26][x] & 0x3FF == 0x001: g[26][x] = cell(0x244, 1)
g[25][10], g[26][10] = cell(0x236), cell(0x24E, 1)       # a post: the hall opens on the west yard only (x 5-9)
d = 'data/layouts/RustlineGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open('data/layouts/MauvilleCity_Gym/border.bin', 'rb').read())
assert all(v & 0x3FF != 0x21A for r in g for v in r)
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_RUSTLINE_GYM', 'name': 'RustlineGym_Layout', 'width': W, 'height': H,
     'primary_tileset': VL['primary_tileset'], 'secondary_tileset': VL['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
open('src/data/ashen_rustline_gym.h', 'w').write(
    '// Ashen Requiem: written by tools/ashen/gen_gym_rustline.py (Nadia\'s gym floor plan). Do not edit.\n'
    '#define ASHEN_RUSTLINE_GYM_WIDTH  %d\n#define ASHEN_RUSTLINE_GYM_HEIGHT %d\n'
    'static const struct UCoords8 sAshenRustlineGymSwitchCoords[] =\n{\n%s};\n'
    % (W, H, ''.join('    { %d + MAP_OFFSET, %d + MAP_OFFSET },\n' % p for p in SWITCHES)))
# ---- map
p = 'data/maps/Rustline_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
pos = {'LOCALID_RUSTLINE_GYM_NADIA': NADIA + ('MOVEMENT_TYPE_FACE_DOWN', None), 'LOCALID_RUSTLINE_GYM_GUIDE': GUIDE + ('MOVEMENT_TYPE_FACE_LEFT', None)}
pos.update(TRAINERS)
for o in m['object_events']:
    if o['local_id'] in pos:
        x, y, mv, sight = pos[o['local_id']]; o['x'], o['y'], o['movement_type'] = x, y, mv
        if sight is not None: o['trainer_sight_or_berry_tree_id'] = str(sight)
for w, (x, y) in zip(m['warp_events'], DOOR): w['x'], w['y'] = x, y
for b, (x, y) in zip(m['bg_events'], STATUE_SIGNS): b['x'], b['y'] = x, y
for i, c in enumerate(sorted(m['coord_events'], key=lambda c: int(c['script'][-1]))):
    c['x'], c['y'] = SWITCHES[i]
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
# alternate phase on load = one flip of the default layout
sp = 'data/maps/Rustline_Gym/scripts.inc'; s = open(sp).read()
s = re.sub(r'(Rustline_Gym_EventScript_SetAltBarriers::\n)(.*?)(\tend\n)',
           r'\1\tspecial MauvilleGymSetDefaultBarriers\n\3', s, count=1, flags=re.S)
s = s.replace('Mauville Gym layout; its barrier puzzle reads as rail switches.',
              'own signal-yard floor plan (tools/ashen/gen_gym_rustline.py); the Mauville barrier puzzle reads as rail switches.')
open(sp, 'w').write(s)
print('ok')
