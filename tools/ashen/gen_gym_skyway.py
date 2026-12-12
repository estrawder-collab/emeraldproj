"""Skye's parked-express gym (Skyway), redrawn (gym redesign). Run from repo root. Re-runnable.

Old: Petalburg gym as-is (nine-wide rooms stacked in one 9x112 column). New: own LAYOUT_SKYWAY_GYM 39x52 in the
Petalburg gym art: the cars stand in a yard, one row of cars per step of the climb (hall -> Tailwind / Crosswind ->
Updraft / Gale / Downdraft -> Jet Stream / Storm -> cockpit), each car 11 wide with its tatami (red, green or blue
set) placed differently and its doors where the next cars are. Same route graph and scripts as before; this script
moves every coordinate: car doors (bg events + their warps), arrival mats (2 cells, warps back to the door), the
door-unlock table for PetalburgGymSetDoorMetatiles (src/data/ashen_skyway_gym.h, read by field_specials.c on this
map), the scripts' setmetatile lines for the mats and the doors' warp targets. The hall and the cockpit are stamped
from the vanilla layout (rows 104-111 and 0-7).
"""
import json, os, re, struct, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

W, H = 39, 52
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
VLJ = next(l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == 'LAYOUT_PETALBURG_CITY_GYM')
V = grid(open(VLJ['blockdata_filepath'], 'rb').read(), 9, 112)
VOID = cell(0x208, 1, 0)
g = [[VOID] * W for _ in range(H)]

TATAMI = {'red': 0x241, 'green': 0x2A1, 'blue': 0x2C1}
RW = 11
# car: origin (x, y) of its 11x8 box, tatami colour and x offset, plaque x offset, doors {target: x offset},
# arrival mats {source: x offset of the mat's left cell}
CARS = {
    'tailwind':  dict(o=(7, 33), tat=('red', 2), plaque=4, doors={'updraft': 1, 'gale': 9}, mats={'hall': 8}),
    'crosswind': dict(o=(21, 33), tat=('blue', 3), plaque=4, doors={'gale': 1, 'downdraft': 8}, mats={'hall': 1}),
    'updraft':   dict(o=(1, 22), tat=('green', 1), plaque=6, doors={'jetstream': 9}, mats={'tailwind': 7}),
    'gale':      dict(o=(14, 22), tat=('red', 3), plaque=4, doors={'jetstream': 1, 'storm': 9}, mats={'tailwind': 1, 'crosswind': 8}),
    'downdraft': dict(o=(27, 22), tat=('blue', 2), plaque=2, doors={'storm': 1}, mats={'crosswind': 2}),
    'jetstream': dict(o=(7, 11), tat=('green', 3), plaque=1, doors={'cockpit': 9}, mats={'updraft': 1, 'gale': 8}),
    'storm':     dict(o=(21, 11), tat=('blue', 1), plaque=7, doors={'cockpit': 1}, mats={'gale': 1, 'downdraft': 8}),
}
HALL_O, COCKPIT_O = (15, 44), (15, 0)
# vanilla hall (rows 104-111) doors at x 1 / 7 (rows 104-105); cockpit (rows 0-7) arrival mats x 1-2 / 6-7 at row 7
HALL_DOORS = {'tailwind': 1, 'crosswind': 7}
COCKPIT_MATS = {'jetstream': 1, 'storm': 6}
# script names
DOOR_SCRIPT = {('hall', 'tailwind'): 'DoorTailwind', ('hall', 'crosswind'): 'DoorCrosswind',
               ('tailwind', 'updraft'): 'DoorUpdraft', ('tailwind', 'gale'): 'DoorGaleLeft',
               ('crosswind', 'gale'): 'DoorGaleRight', ('crosswind', 'downdraft'): 'DoorDowndraft',
               ('updraft', 'jetstream'): 'DoorJetStreamLeft', ('gale', 'jetstream'): 'DoorJetStreamRight',
               ('gale', 'storm'): 'DoorStormLeft', ('downdraft', 'storm'): 'DoorStormRight',
               ('jetstream', 'cockpit'): 'DoorCockpitLeft', ('storm', 'cockpit'): 'DoorCockpitRight'}
OPEN_SCRIPT = {'hall': ('OpenEntranceDoors', 1), 'tailwind': ('OpenTailwindCarDoors', 2), 'crosswind': ('OpenCrosswindCarDoors', 3),
               'updraft': ('OpenUpdraftCarDoors', 4), 'gale': ('OpenGaleCarDoors', 5), 'downdraft': ('OpenDowndraftCarDoors', 6),
               'jetstream': ('OpenJetStreamCarDoors', 7), 'storm': ('OpenStormCarDoors', 8)}
TRAINER = {'tailwind': 'RANDALL', 'crosswind': 'MARY', 'updraft': 'PARKER', 'gale': 'ALEXIA', 'downdraft': 'GEORGE',
           'jetstream': 'JODY', 'storm': 'BERKE'}

# ---- draw
for y in range(8):
    for x in range(9):
        g[COCKPIT_O[1] + y][COCKPIT_O[0] + x] = raw(V[y][x])
        g[HALL_O[1] + y][HALL_O[0] + x] = raw(V[104 + y][x])
doors = {}     # (source, target) -> (x, y) of the door's TOP cell
mats = {}      # (target, source) -> (x, y) of the mat's left cell
for t, dx in HALL_DOORS.items(): doors[('hall', t)] = (HALL_O[0] + dx, HALL_O[1])
for s, dx in COCKPIT_MATS.items(): mats[('cockpit', s)] = (COCKPIT_O[0] + dx, COCKPIT_O[1] + 7)
for name, c in CARS.items():
    ox, oy = c['o']
    for x in range(RW):
        L, R = x == 0, x == RW - 1
        g[oy][ox + x] = cell(0x202 if L else 0x204 if R else 0x203, 1, 0)
        g[oy + 1][ox + x] = cell(0x20A if L else 0x20C if R else 0x20B, 1, 0)
        g[oy + 2][ox + x] = cell(0x212 if L else 0x214 if R else 0x213)
        for y in range(3, 8): g[oy + y][ox + x] = cell(0x209 if L else 0x201)
    for k in range(3): g[oy][ox + c['plaque'] + k] = cell(0x21D + k, 1, 0)
    col, tx = c['tat']
    for r in range(4):
        for k in range(7): g[oy + 3 + r][ox + tx + k] = cell(TATAMI[col] + r * 8 + k, 0, 0)
    for t, dx in c['doors'].items():
        assert not c['plaque'] <= dx <= c['plaque'] + 2, (name, t)
        g[oy][ox + dx], g[oy + 1][ox + dx] = cell(0x218, 1, 0), cell(0x220, 1, 0)
        doors[(name, t)] = (ox + dx, oy)
    for s, dx in c['mats'].items(): mats[(name, s)] = (ox + dx, oy + 7)
# ---- passenger seats (polish): new art in gTileset_PetalburgGym (reset from git first, so re-runs are clean): red seats
# with gold frames down the side columns beside each car's tatami (rows 4-6). Row 3 and the mat row stay clear, and a
# search checks every car's mats still reach its doors.
import subprocess
subprocess.run(['git', 'checkout', 'HEAD', '--', 'data/tilesets/secondary/petalburg_gym'], check=True)
from tsedit import TilesetEditor
SEAT = ['..kkkkkkkkkkkk..',
        '.kuuuuuuuuuuuuk.',
        '.kuRRRRRRRRRRuk.',
        '.kuRrrrrrrrrRuk.',
        '.kuRrrrrrrrrRuk.',
        '.kuRrrrrrrrrRuk.',
        '.kuRrrrrrrrrRuk.',
        '.kuRRRRRRRRRRuk.',
        '.kuuuuuuuuuuuuk.',
        'kuuuuuuuuuuuuuuk',
        'kuRRRRRRRRRRRRuk',
        'kuRrrrrrrrrrrRuk',
        'kuRRRRRRRRRRRRuk',
        'kuuuuuuuuuuuuuuk',
        '.kk.k......k.kk.',
        '.kk.k......k.kk.']
SCI = {'.': 0, 'k': 1, 'u': 13, 'R': 11, 'r': 12}
SEAT = [[SCI[ch] for ch in r] for r in SEAT]
ed = TilesetEditor('gTileset_Building', 'gTileset_PetalburgGym')
seat_mt = {}
def seat_on(base):
    if base not in seat_mt:
        seat_mt[base] = ed.new_metatile(ed.meta(base)[:4] + ed.put_layer(SEAT, [7, 7, 7, 7]), 1 << 12)   # COVERED
    return seat_mt[base]
from collections import deque as _dq
for name, c in CARS.items():
    ox, oy = c['o']; col, tx = c['tat']
    side = [x for x in range(1, RW - 1) if not tx <= x <= tx + 6]
    seats = [(ox + x, oy + y) for x in side for y in (4, 5, 6)]
    def ok(seats):
        free = {(ox + x, oy + y) for x in range(1, RW - 1) for y in range(3, 8)} - set(seats) - {(ox + 5, oy + 3)}
        for t, dx in c['doors'].items():
            for s_, mx in c['mats'].items():
                q, seen = _dq([(ox + mx, oy + 7)]), {(ox + mx, oy + 7)}
                while q:
                    x, y = q.popleft()
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if (nx, ny) in free and (nx, ny) not in seen: seen.add((nx, ny)); q.append((nx, ny))
                if (ox + dx, oy + 3) not in seen: return False
        return True
    assert ok(seats), name
    for x, y in seats: g[y][x] = cell(seat_on(g[y][x] & 0x3FF), 1, 0)
ed.save()
assert set(doors) == set(DOOR_SCRIPT), set(doors) ^ set(DOOR_SCRIPT)
for (s, t), (x, y) in doors.items():
    assert (t, s) in mats, (s, t)
    assert g[y + 2][x] & 0x3FF in (0x212, 0x213, 0x214, 0x201, 0x209, 0x216), ('door blocked', s, t)

# ---- layout
d = 'data/layouts/SkywayGym'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open(VLJ['border_filepath'], 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': 'LAYOUT_SKYWAY_GYM', 'name': 'SkywayGym_Layout', 'width': W, 'height': H,
     'primary_tileset': VLJ['primary_tileset'], 'secondary_tileset': VLJ['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')

# ---- door table for PetalburgGymSetDoorMetatiles (room number = OPEN_SCRIPT number)
rows = []
for src, (_, n) in sorted(OPEN_SCRIPT.items(), key=lambda kv: kv[1][1]):
    ds = sorted(xy for (s, t), xy in doors.items() if s == src)
    rows.append('    [%d] = { %d, { %s } },\n' % (n, len(ds), ', '.join('{ %d, %d }' % xy for xy in ds)))
open('src/data/ashen_skyway_gym.h', 'w').write(
    '// Ashen Requiem: written by tools/ashen/gen_gym_skyway.py (Skye\'s car doors). Do not edit.\n'
    'struct AshenGymDoors { u8 count; struct UCoords8 xy[2]; };\n'
    'static const struct AshenGymDoors sAshenSkywayGymDoors[] =\n{\n%s};\n' % ''.join(rows))

# ---- map.json
p = 'data/maps/Skyway_Gym/map.json'; m = json.load(open(p)); m['layout'] = e['id']
old_warps = m['warp_events']
warps = [dict(old_warps[0], x=HALL_O[0] + 4, y=HALL_O[1] + 7), dict(old_warps[1], x=HALL_O[0] + 5, y=HALL_O[1] + 7)]
mat_warp = {}
for (s, t), (x, y) in sorted(doors.items()):
    di = len(warps); warps.append({'x': x, 'y': y + 1, 'elevation': 3, 'dest_map': 'MAP_SKYWAY_GYM', 'dest_warp_id': None})
    mx, my = mats[(t, s)]
    mi = len(warps)
    for k in range(2): warps.append({'x': mx + k, 'y': my, 'elevation': 3, 'dest_map': 'MAP_SKYWAY_GYM', 'dest_warp_id': str(di)})
    warps[di]['dest_warp_id'] = str(mi)
m['warp_events'] = warps
bgs = [b for b in m['bg_events'] if b['script'] != 'Skyway_Gym_EventScript_Statue']
statues = [b for b in m['bg_events'] if b['script'] == 'Skyway_Gym_EventScript_Statue']
for b in bgs:
    key = next(k for k, v in DOOR_SCRIPT.items() if 'Skyway_Gym_EventScript_' + v == b['script'])
    b['x'], b['y'] = doors[key][0], doors[key][1] + 1
for b, dx in zip(statues, (1, 7)): b['x'], b['y'] = HALL_O[0] + dx, HALL_O[1] + 6
m['bg_events'] = bgs + statues
for o in m['object_events']:
    lid = o['local_id']
    if lid == 'LOCALID_SKY_GYM_SKYE': o['x'], o['y'] = COCKPIT_O[0] + 4, COCKPIT_O[1] + 2
    elif lid == 'LOCALID_SKY_GYM_GUIDE': o['x'], o['y'] = HALL_O[0] + 3, HALL_O[1] + 5
    else:
        car = next(k for k, v in TRAINER.items() if lid == 'LOCALID_SKY_GYM_' + v)
        c = CARS[car]; ox, oy = c['o']
        o['x'], o['y'] = ox + 5, oy + 3          # middle of the car, facing down at whoever comes in
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---- scripts: mats set on unlock, door warp targets
sp = 'data/maps/Skyway_Gym/scripts.inc'; s = open(sp).read()
for src, (fn, n) in OPEN_SCRIPT.items():
    body = ''.join('\tsetmetatile %d, %d, METATILE_PetalburgGym_RoomEntrance_Left, FALSE\n'
                   '\tsetmetatile %d, %d, METATILE_PetalburgGym_RoomEntrance_Right, FALSE\n' % (mx, my, mx + 1, my)
                   for (t, s_), (mx, my) in sorted(mats.items()) if s_ == src)
    s = re.sub(r'(Skyway_Gym_EventScript_%s::\n\tsetvar VAR_0x8004, %d\n(?:\tcall_if_eq[^\n]*\n)*)(?:\tsetmetatile[^\n]*\n)*'
               % (fn, n), lambda mo: mo.group(1) + body, s, count=1)
for (src, t), name in DOOR_SCRIPT.items():
    mx, my = mats[(t, src)]
    s = re.sub(r'(Skyway_Gym_EventScript_%s::\n(?:[^\n]*\n)*?)\tsetvar VAR_0x8008, \d+\n\tsetvar VAR_0x8009, \d+\n' % name,
               lambda mo: mo.group(1) + '\tsetvar VAR_0x8008, %d\n\tsetvar VAR_0x8009, %d\n' % (mx, my), s, count=1)
s = s.replace('(Petalburg gym layout). Each car', '(own car-yard floor plan, tools/ashen/gen_gym_skyway.py). Each car')
s = s.replace('work on any map\n@ with this layout)', 'read this map\'s door table)')
open(sp, 'w').write(s)

# ---- check: from the hall door, all doors open, walk + doors reach Skye
solid = lambda x, y: not (0 <= x < W and 0 <= y < H) or (g[y][x] >> 10 & 3) != 0
people = {(o['x'], o['y']) for o in m['object_events']}
door_at = {(x, y + 1): mats[(t, src)] for (src, t), (x, y) in doors.items()}
start = (HALL_O[0] + 4, HALL_O[1] + 6); goal = (COCKPIT_O[0] + 4, COCKPIT_O[1] + 3)
seen = {start}; q = deque([start])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if (nx, ny) in door_at and dy == -1: t = door_at[(nx, ny)]
        elif solid(nx, ny) or (nx, ny) in people: continue
        else: t = (nx, ny)
        if t not in seen: seen.add(t); q.append(t)
assert goal in seen, 'Skye unreachable'
for o in m['object_events']:
    assert any((o['x'] + dx, o['y'] + dy) in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), o['local_id']
print('ok: %d cells reachable with every door open' % len(seen))
