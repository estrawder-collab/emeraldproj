"""check_maps.py — sanity checks for Ashen Requiem maps. Run from the repo root before building.
Flags overworld sprites that only exist in FRLG builds (they crash an Emerald build),
NPCs/warps/triggers off the map, and trainers whose sight line is blocked."""
import json, re, struct, sys
src = open('src/data/object_events/object_event_graphics_info_pointers.h').read().split('\n')
emer, inside = set(), False
for line in src:
    if line.startswith('#if IS_FRLG'): inside = True
    elif line.startswith('#endif') and inside: inside = False
    m = re.match(r'\s*\[(OBJ_EVENT_GFX_\w+)\]', line)
    if m and not inside: emer.add(m.group(1))
L = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
D = {'MOVEMENT_TYPE_FACE_LEFT': (-1, 0), 'MOVEMENT_TYPE_FACE_RIGHT': (1, 0), 'MOVEMENT_TYPE_FACE_UP': (0, -1), 'MOVEMENT_TYPE_FACE_DOWN': (0, 1)}
# People and props that stand on scenery on purpose: the cable cars sit on their station platforms, and Vesper and her
# apprentice stand on the raised dais (talked to from the floor in front of it).
ON_SCENERY = {'LOCALID_STATION_CAR', 'LOCALID_CORE_LIFT_CAR', 'LOCALID_CORE_RIM_CAR',
              'LOCALID_LANTERN_GYM_VESPER', 'LOCALID_LANTERN_GYM_APPRENTICE'}
problems = 0
for name in json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']:
    m = json.load(open(f'data/maps/{name}/map.json')); l = L[m['layout']]; W, H = l['width'], l['height']
    a = struct.unpack('<%dH' % (W * H), open(l['blockdata_filepath'], 'rb').read()[:W * H * 2])
    walk = lambda x, y: 0 <= x < W and 0 <= y < H and (a[y * W + x] >> 10) & 3 == 0
    occ = {(o['x'], o['y']) for o in m['object_events']}
    def bad(msg):
        global problems; problems += 1; print(f'{name}: {msg}')
    for o in m['object_events']:
        # OBJ_EVENT_GFX_SPECIES(X) = a POKeMON overworld sprite (OW_POKEMON_OBJECT_EVENTS), valid for any species
        # OBJ_EVENT_GFX_VAR_0-F = the sprite comes from VAR_OBJ_GFX_ID_0-F (set by the map's scripts)
        if o['graphics_id'] not in emer and not re.fullmatch(r'OBJ_EVENT_GFX_(SPECIES\(\w+\)|VAR_[0-9A-F])', o['graphics_id']): bad(f"{o.get('local_id') or 'obj@%d,%d' % (o['x'], o['y'])} uses {o['graphics_id']}, which is FRLG-only or unknown in Emerald")
        if not walk(o['x'], o['y']) and o.get('local_id') not in ON_SCENERY and o['graphics_id'] not in ('OBJ_EVENT_GFX_BERRY_TREE', 'OBJ_EVENT_GFX_ASHEN_CANDLE', 'OBJ_EVENT_GFX_ASHEN_FLAME'): bad(f"{o.get('local_id') or 'obj@%d,%d' % (o['x'], o['y'])} stands on a blocked tile {o['x']},{o['y']}")
        if o['trainer_type'] != 'TRAINER_TYPE_NONE' and o['movement_type'] in D:
            dx, dy = D[o['movement_type']]
            for i in range(1, int(o['trainer_sight_or_berry_tree_id']) + 1):
                x, y = o['x'] + dx * i, o['y'] + dy * i
                if not walk(x, y) or (x, y) in occ: bad(f"{o.get('local_id') or 'obj@%d,%d' % (o['x'], o['y'])} sight blocked at {x},{y}"); break
    for w in m['warp_events'] + (m.get('coord_events') or []) + (m.get('bg_events') or []):
        if not (0 <= w['x'] < W and 0 <= w['y'] < H): bad(f'event off map at {w["x"]},{w["y"]}')
print('OK' if not problems else f'{problems} problem(s)')
sys.exit(1 if problems else 0)
