"""Ashen Requiem badge 6 chapter generator: Floodgate Road (Route 121 layout), Brineworks (Rustboro layout),
the Purification Tower (Devon Corp 1F-3F) and the twins' gym (Rustboro gym layout).
Run once from repo root after gen_badge5.py. Overwrites the generated maps' map.json files."""
import json, re, os, copy

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

def obj(lid, gfx, x, y, move, script, flag='0', rx=0, ry=0, trainer=False, sight=0):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3,
            'movement_type': move, 'movement_range_x': rx, 'movement_range_y': ry,
            'trainer_type': 'TRAINER_TYPE_NORMAL' if trainer else 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': str(sight), 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': 3,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
def warp(x, y, dest, wid): return {'x': x, 'y': y, 'elevation': 0, 'dest_map': dest, 'dest_warp_id': str(wid)}
def sign(x, y, script, facing='BG_EVENT_PLAYER_FACING_NORTH'):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': facing, 'script': script}
def coord(x, y, var, val, script):
    return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': str(val), 'script': script}
def header(mid, name, layout, music, mapsec, weather, mtype, cycling=False, show=False, conns=None):
    return {'id': mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
            'region_map_section': mapsec, 'requires_flash': False, 'weather': weather, 'map_type': mtype,
            'allow_cycling': cycling, 'allow_escaping': False, 'allow_running': True, 'show_map_name': show,
            'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': conns}

IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv=12, item=None, moves=(), extra=()):
    head = sp + (' @ ' + item if item else '')
    return '\n'.join([head, 'Level: %d' % lv, *extra, IV(iv)] + ['- ' + mv for mv in moves]) + '\n'
def trainer(const, name, cls, pic, gender, music, mons, ai='Basic Trainer', extra=()):
    lines = ['=== %s ===' % const, 'Name: ' + name, 'Class: ' + cls, 'Pic: ' + pic, 'Gender: ' + gender,
             'Music: ' + music, 'Double Battle: No', 'AI: ' + ai, *extra, '']
    return '\n'.join(lines) + '\n' + '\n'.join(mons)

def keep_objs(vanilla, kinds, prefix):
    """Copy vanilla berry trees / item balls / cut trees / rocks / boulders, renaming local ids."""
    out = []
    for i, o in enumerate(vanilla['object_events']):
        k = o['graphics_id'].replace('OBJ_EVENT_GFX_', '')
        if k in kinds:
            o = copy.deepcopy(o); o['local_id'] = '%s_%s_%d' % (prefix, k, i); out.append(o)
    return out

def interior(mid, name, layout, music, mapsec, objs, warps, bgs=(), coords=(), weather='WEATHER_NONE', mtype='MAP_TYPE_INDOOR'):
    h = header(mid, name, layout, music, mapsec, weather, mtype)
    h.update({'object_events': objs, 'warp_events': warps, 'coord_events': list(coords), 'bg_events': list(bgs)})
    wj(f'data/maps/{name}/map.json', h)

# ---------------- Lanternrow: west gate + connection ----------------
L = 'Lanternrow_EventScript_'
p = 'data/maps/Lanternrow/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'left'] + [{'map': 'MAP_FLOODGATE_ROAD', 'offset': 0, 'direction': 'left'}]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != L + 'WestGate'] + \
    [coord(1, y, 'VAR_BRINE_ROAD_STATE', 0, L + 'WestGate') for y in range(7, 18)]
d['object_events'] = [o for o in d['object_events'] if o['local_id'] != 'LOCALID_LANTERN_WEST_GUARD'] + [
    obj('LOCALID_LANTERN_WEST_GUARD', 'OBJ_EVENT_GFX_EXPERT_M', 2, 7, 'MOVEMENT_TYPE_FACE_LEFT', L + 'WestGuard')]
wj(p, d)

# ---------------- Floodgate Road (Route 121) ----------------
FR = 'FloodgateRoad_EventScript_'
van = json.load(open('data/maps/Route121/map.json'))
m = header('MAP_FLOODGATE_ROAD', 'FloodgateRoad', 'LAYOUT_ROUTE121', 'MUS_ROUTE120', 'MAPSEC_FLOODGATE_ROAD',
           'WEATHER_RAIN', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_LANTERNROW', 'offset': 0, 'direction': 'right'},
                  {'map': 'MAP_BRINEWORKS', 'offset': 0, 'direction': 'left'}])
m['object_events'] = [
    obj('LOCALID_FLOOD_VANESSA', 'OBJ_EVENT_GFX_POKEFAN_F', 63, 5, 'MOVEMENT_TYPE_FACE_LEFT', FR + 'Vanessa', trainer=True, sight=4),
    obj('LOCALID_FLOOD_MYLES', 'OBJ_EVENT_GFX_MAN_4', 59, 8, 'MOVEMENT_TYPE_FACE_DOWN', FR + 'Myles', trainer=True, sight=4),
    obj('LOCALID_FLOOD_PAT', 'OBJ_EVENT_GFX_WOMAN_2', 59, 13, 'MOVEMENT_TYPE_FACE_UP', FR + 'Pat', trainer=True, sight=4),
    obj('LOCALID_FLOOD_MARCEL', 'OBJ_EVENT_GFX_MAN_3', 65, 10, 'MOVEMENT_TYPE_FACE_DOWN_AND_RIGHT', FR + 'Marcel', trainer=True, sight=5),
    obj('LOCALID_FLOOD_CALE', 'OBJ_EVENT_GFX_MANIAC', 11, 6, 'MOVEMENT_TYPE_WALK_DOWN_AND_UP', FR + 'Cale', ry=1, trainer=True, sight=3),
    obj('LOCALID_FLOOD_TAMMY', 'OBJ_EVENT_GFX_HEX_MANIAC', 11, 11, 'MOVEMENT_TYPE_FACE_UP', FR + 'Tammy', trainer=True, sight=4),
    obj('LOCALID_FLOOD_PIPEFITTER', 'OBJ_EVENT_GFX_WOMAN_3', 29, 14, 'MOVEMENT_TYPE_FACE_RIGHT', FR + 'Pipefitter'),
] + keep_objs(van, ('BERRY_TREE', 'ITEM_BALL', 'CUTTABLE_TREE'), 'LOCALID_FLOOD')
m['warp_events'] = []
m['coord_events'] = []
m['bg_events'] = [sign(32, 14, FR + 'PierSign'), sign(39, 6, FR + 'SluiceSign'), sign(37, 5, FR + 'SluiceDoor')] + \
                 [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/FloodgateRoad/map.json', m)

# ---------------- Brineworks (Rustboro) ----------------
B = 'Brineworks_EventScript_'
m = header('MAP_BRINEWORKS', 'Brineworks', 'LAYOUT_RUSTBORO_CITY', 'MUS_RUSTBORO', 'MAPSEC_BRINEWORKS',
           'WEATHER_RAIN', 'MAP_TYPE_CITY', cycling=True, show=True,
           conns=[{'map': 'MAP_FLOODGATE_ROAD', 'offset': 0, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_BRINE_TOUGH_RAT', 'OBJ_EVENT_GFX_SAILOR', 31, 10, 'MOVEMENT_TYPE_FACE_RIGHT', '0x0', 'FLAG_HIDE_BRINE_TOWN_TWINS'),
    obj('LOCALID_BRINE_TOUGH_KING', 'OBJ_EVENT_GFX_BLACK_BELT', 33, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_BRINE_TOWN_TWINS'),
    obj('LOCALID_BRINE_JUNO', 'OBJ_EVENT_GFX_LIZA', 32, 9, 'MOVEMENT_TYPE_FACE_DOWN', '0x0', 'FLAG_HIDE_BRINE_TOWN_TWINS'),
    obj('LOCALID_BRINE_TAL', 'OBJ_EVENT_GFX_TATE', 32, 11, 'MOVEMENT_TYPE_FACE_UP', '0x0', 'FLAG_HIDE_BRINE_TOWN_TWINS'),
    obj('LOCALID_BRINE_WREN', 'OBJ_EVENT_GFX_BOY_2', 34, 9, 'MOVEMENT_TYPE_FACE_DOWN', B + 'Wren', 'FLAG_HIDE_BRINE_WREN'),
    obj('LOCALID_BRINE_RAT', 'OBJ_EVENT_GFX_SAILOR', 20, 30, 'MOVEMENT_TYPE_FACE_DOWN', B + 'TideRat', trainer=True, sight=3),
    obj('LOCALID_BRINE_KING', 'OBJ_EVENT_GFX_BLACK_BELT', 25, 41, 'MOVEMENT_TYPE_FACE_LEFT', B + 'PipeKing', trainer=True, sight=3),
    obj('LOCALID_BRINE_WOMAN', 'OBJ_EVENT_GFX_WOMAN_5', 22, 34, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', B + 'Woman', ry=1),
    obj('LOCALID_BRINE_FAT_MAN', 'OBJ_EVENT_GFX_FAT_MAN', 19, 13, 'MOVEMENT_TYPE_LOOK_AROUND', B + 'FatMan'),
    obj('LOCALID_BRINE_KID', 'OBJ_EVENT_GFX_TWIN', 21, 46, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', B + 'Kid', ry=1),
    obj('LOCALID_BRINE_OLD_HAND', 'OBJ_EVENT_GFX_MAN_3', 26, 23, 'MOVEMENT_TYPE_LOOK_AROUND', B + 'OldHand'),
    obj('LOCALID_BRINE_PLANT_WORKER', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 13, 34, 'MOVEMENT_TYPE_WANDER_AROUND', B + 'PlantWorker', rx=1, ry=1),
    obj('LOCALID_BRINE_BOY', 'OBJ_EVENT_GFX_BOY_1', 31, 36, 'MOVEMENT_TYPE_LOOK_AROUND', B + 'Boy'),
    item('LOCALID_BRINE_ITEM_X_DEFEND', 36, 51, 'ITEM_X_DEFEND', 'FLAG_ITEM_RUSTBORO_CITY_X_DEFEND')]
m['warp_events'] = [warp(27, 19, 'MAP_BRINEWORKS_GYM', 0), warp(11, 15, 'MAP_PURIFICATION_TOWER_1F', 0),
                    warp(12, 15, 'MAP_PURIFICATION_TOWER_1F', 1), warp(16, 38, 'MAP_BRINEWORKS_CLINIC', 0),
                    warp(16, 45, 'MAP_BRINEWORKS_MART', 0)]
m['coord_events'] = [coord(37, y, 'VAR_ASHEN_STORY', 20, B + 'ArrivalScene') for y in range(7, 13)]
m['bg_events'] = [sign(23, 19, B + 'GymSign'), sign(17, 20, B + 'TowerSign'), sign(19, 49, B + 'CitySign'),
                  sign(30, 8, B + 'RoadSign'), sign(25, 35, B + 'SchoolSign'), sign(12, 38, B + 'GangSign'),
                  sign(17, 45, 'Common_EventScript_ShowPokemartSign'), sign(18, 45, 'Common_EventScript_ShowPokemartSign'),
                  sign(17, 38, 'Common_EventScript_ShowPokemonCenterSign'), sign(18, 38, 'Common_EventScript_ShowPokemonCenterSign')] + \
                 [sign(x, y, B + 'LockedDoor') for x, y in ((13, 30), (27, 34), (33, 19), (9, 38), (30, 28), (5, 51), (26, 46))]
wj('data/maps/Brineworks/map.json', m)

interior('MAP_BRINEWORKS_CLINIC', 'Brineworks_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_BRINE_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Brineworks_Clinic_EventScript_Nurse'),
          obj('LOCALID_BRINE_CLINIC_PATIENT', 'OBJ_EVENT_GFX_LITTLE_GIRL', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Brineworks_Clinic_EventScript_Patient')],
         [warp(7, 8, 'MAP_BRINEWORKS', 3), warp(6, 8, 'MAP_BRINEWORKS', 3)])
interior('MAP_BRINEWORKS_MART', 'Brineworks_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_BRINE_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Brineworks_Mart_EventScript_Clerk'),
          obj('LOCALID_BRINE_MART_SHOPPER', 'OBJ_EVENT_GFX_SWIMMER_M', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'Brineworks_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_BRINEWORKS', 4), warp(4, 7, 'MAP_BRINEWORKS', 4)])

# ---------------- Purification Tower (Devon Corp 1F-3F) ----------------
PT = 'PurificationTower_'
interior('MAP_PURIFICATION_TOWER_1F', 'PurificationTower_1F', 'LAYOUT_RUSTBORO_CITY_DEVON_CORP_1F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_PURIFY_RECEPTIONIST', 'OBJ_EVENT_GFX_WOMAN_3', 5, 3, 'MOVEMENT_TYPE_FACE_DOWN', PT + '1F_EventScript_Receptionist'),
          obj('LOCALID_TOWER_GRUNT_1', 'OBJ_EVENT_GFX_MANIAC', 13, 5, 'MOVEMENT_TYPE_FACE_LEFT', PT + '1F_EventScript_Grunt', trainer=True, sight=4)],
         [warp(5, 8, 'MAP_BRINEWORKS', 1), warp(6, 8, 'MAP_BRINEWORKS', 2), warp(14, 1, 'MAP_PURIFICATION_TOWER_2F', 0)],
         bgs=[sign(3, 2, PT + '1F_EventScript_Display'), sign(8, 2, PT + '1F_EventScript_Display')])
interior('MAP_PURIFICATION_TOWER_2F', 'PurificationTower_2F', 'LAYOUT_RUSTBORO_CITY_DEVON_CORP_2F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_TOWER_GRUNT_2', 'OBJ_EVENT_GFX_HEX_MANIAC', 10, 3, 'MOVEMENT_TYPE_FACE_RIGHT', PT + '2F_EventScript_Grunt2', trainer=True, sight=3),
          obj('LOCALID_TOWER_GRUNT_3', 'OBJ_EVENT_GFX_MANIAC', 4, 6, 'MOVEMENT_TYPE_FACE_UP', PT + '2F_EventScript_Grunt3', trainer=True, sight=3),
          obj('LOCALID_TOWER_TECH', 'OBJ_EVENT_GFX_SCIENTIST_1', 14, 8, 'MOVEMENT_TYPE_FACE_UP', PT + '2F_EventScript_Tech')],
         [warp(14, 1, 'MAP_PURIFICATION_TOWER_1F', 2), warp(2, 1, 'MAP_PURIFICATION_TOWER_3F', 0)])
interior('MAP_PURIFICATION_TOWER_3F', 'PurificationTower_3F', 'LAYOUT_RUSTBORO_CITY_DEVON_CORP_3F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_TOWER_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 16, 3, 'MOVEMENT_TYPE_FACE_RIGHT', PT + '3F_EventScript_Corin', 'FLAG_HIDE_TOWER_CORIN'),
          obj('LOCALID_TOWER_MAELIS', 'OBJ_EVENT_GFX_HEX_MANIAC', 2, 2, 'MOVEMENT_TYPE_FACE_RIGHT', '0x0', 'FLAG_HIDE_TOWER_MAELIS')],
         [warp(2, 1, 'MAP_PURIFICATION_TOWER_2F', 1)],
         bgs=[sign(1, 5, PT + '3F_EventScript_Gauges'), sign(1, 7, PT + '3F_EventScript_Gauges')])

# ---------------- the twins' gym (Rustboro gym layout) ----------------
GY = 'Brineworks_Gym_EventScript_'
interior('MAP_BRINEWORKS_GYM', 'Brineworks_Gym', 'LAYOUT_RUSTBORO_CITY_GYM', 'MUS_GYM', 'MAPSEC_BRINEWORKS',
         [obj('LOCALID_BRINE_GYM_JUNO', 'OBJ_EVENT_GFX_LIZA', 5, 2, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Twins'),
          obj('LOCALID_BRINE_GYM_TAL', 'OBJ_EVENT_GFX_TATE', 6, 2, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Twins'),
          obj('LOCALID_BRINE_GYM_JOSH', 'OBJ_EVENT_GFX_YOUNGSTER', 5, 13, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Josh', trainer=True, sight=2),
          obj('LOCALID_BRINE_GYM_TOMMY', 'OBJ_EVENT_GFX_YOUNGSTER', 3, 9, 'MOVEMENT_TYPE_FACE_LEFT', GY + 'Tommy', trainer=True, sight=2),
          obj('LOCALID_BRINE_GYM_MARC', 'OBJ_EVENT_GFX_HIKER', 1, 6, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Marc', trainer=True, sight=3),
          obj('LOCALID_BRINE_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 3, 18, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Guide')],
         [warp(5, 19, 'MAP_BRINEWORKS', 0), warp(6, 19, 'MAP_BRINEWORKS', 0)],
         bgs=[sign(2, 18, GY + 'Statue'), sign(8, 18, GY + 'Statue')])

# ---------------- groups, includes, sections, heal ----------------
NEW = ['FloodgateRoad', 'Brineworks', 'Brineworks_Clinic', 'Brineworks_Mart', 'Brineworks_Gym',
       'PurificationTower_1F', 'PurificationTower_2F', 'PurificationTower_3F']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/CoreMemory/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_FLOODGATE_ROAD', 'FLOODGATE ROAD'), ('MAPSEC_BRINEWORKS', 'BRINEWORKS')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_BRINEWORKS_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_BRINEWORKS_CLINIC', 'map': 'MAP_BRINEWORKS', 'x': 16, 'y': 39,
                                 'respawn_map': 'MAP_BRINEWORKS_CLINIC', 'respawn_npc': 'LOCALID_BRINE_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags / vars ----------------
FLAGS = {0x4E: ('FLAG_HIDE_BRINE_TOWN_TWINS', 'twins + gang toughs in the Brineworks arrival scene (gone after it)'),
         0x4F: ('FLAG_HIDE_BRINE_WREN', 'Wren in Brineworks (appears after the arrival scene)'),
         0x54: ('FLAG_HIDE_TOWER_CORIN', 'Corin on Purification Tower 3F (leaves with Maelis)'),
         0x55: ('FLAG_HIDE_TOWER_MAELIS', 'Sister Maelis on Purification Tower 3F (only during the scene)'),
         0x68: ('FLAG_DEFEATED_BRINEWORKS_GYM', 'beat Juno and Tal')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s(\s+)%s(\s*)// Unused Flag' % ('0x%03X' % k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_BRINE_ROAD_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x40A8(\s+)0x40A8 // Unused Var', r'#define VAR_BRINE_ROAD_STATE\1 0x40A8 // Ashen Requiem: 0 Lanternrow west road shut, 1 open (after Vesper)', s)
    assert n == 1
wr('include/constants/vars.h', s)
if 'FLAG_HIDE_BRINE_WREN' not in rd('src/new_game.c'):
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_LANTERN_WREN);\n',
         '    FlagSet(FLAG_HIDE_LANTERN_WREN);\n    FlagSet(FLAG_HIDE_BRINE_WREN);\n    FlagSet(FLAG_HIDE_TOWER_MAELIS);\n')
fm = rd('src/fieldmap.c')
if 'case MAP_FLOODGATE_ROAD:' not in fm:
    edit('src/fieldmap.c', '    case MAP_LANTERNROW:\n', '    case MAP_LANTERNROW:\n    case MAP_FLOODGATE_ROAD:\n    case MAP_BRINEWORKS:\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
CORIN = [mon('Honchkrow', 40, 25, 'Sitrus Berry', ('Night Slash', 'Wing Attack', 'Haze', 'Sucker Punch')),
         mon('Houndoom', 40, 25, 'Charcoal', ('Flamethrower', 'Crunch', 'Will-O-Wisp', 'Protect')),
         mon('Weavile', 41, 25, 'Never-Melt Ice', ('Ice Shard', 'Night Slash', 'Fake Out', 'Icy Wind')),
         mon('Pupitar', 41, 25, 'Eviolite', ('Rock Slide', 'Crunch', 'Bulldoze', 'Protect'))]
COV = lambda c, a, n, pic, g, mons: T(c, a, 'Purification Tower', n, 'Hex Maniac' if g == 'Female' else 'Pokemaniac', pic, g, 'Suspicious', mons)
RECYCLE = [
 T('TRAINER_VANESSA', 'TRAINER_FLOOD_VANESSA', 'Floodgate Road', 'VANESSA', 'Pokefan', 'Pokefan F', 'Female', 'Twins',
   [mon('Azumarill', 37), mon('Pachirisu', 38)]),
 T('TRAINER_MYLES', 'TRAINER_FLOOD_MYLES', 'Floodgate Road', 'MYLES', 'Pkmn Breeder', 'Pokemon Breeder M', 'Male', 'Female',
   [mon('Quagsire', 38), mon('Luxio', 38)]),
 T('TRAINER_PAT', 'TRAINER_FLOOD_PAT', 'Floodgate Road', 'PAT', 'Pkmn Breeder', 'Pokemon Breeder F', 'Female', 'Female',
   [mon('Lanturn', 38), mon('Croagunk', 37)]),
 T('TRAINER_MARCEL', 'TRAINER_FLOOD_MARCEL', 'Floodgate Road', 'MARCEL', 'Cooltrainer', 'Cooltrainer M', 'Male', 'Cool',
   [mon('Manectric', 38), mon('Floatzel', 38), mon('Eelektrik', 39)]),
 T('TRAINER_CALE', 'TRAINER_FLOOD_CALE', 'Floodgate Road', 'CALE', 'Bug Maniac', 'Bug Maniac', 'Male', 'Suspicious',
   [mon('Galvantula', 38), mon('Masquerain', 37)]),
 T('TRAINER_TAMMY', 'TRAINER_FLOOD_TAMMY', 'Floodgate Road', 'TAMMY', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious',
   [mon('Misdreavus', 37), mon('Golbat', 38)]),
 T('TRAINER_GRUNT_WEATHER_INST_1', 'TRAINER_BRINE_TIDE_RAT', 'Brineworks street (gang)', 'SKIFF', 'Sailor', 'Sailor', 'Male', 'Swimmer',
   [mon('Pelipper', 38), mon('Sharpedo', 39)]),
 T('TRAINER_GRUNT_WEATHER_INST_2', 'TRAINER_BRINE_PIPE_KING', 'Brineworks street (gang)', 'GASKET', 'Black Belt', 'Black Belt', 'Male', 'Intense',
   [mon('Machoke', 38), mon('Toxicroak', 39)]),
 COV('TRAINER_GRUNT_RUSTURF_TUNNEL', 'TRAINER_TOWER_COVENANT_1', 'ASHBY', 'Pokemaniac', 'Male', [mon('Houndour', 38), mon('Sableye', 38)]),
 COV('TRAINER_GRUNT_PETALBURG_WOODS', 'TRAINER_TOWER_COVENANT_2', 'CINDRA', 'Hex Maniac', 'Female', [mon('Misdreavus', 38), mon('Murkrow', 38), mon('Litwick', 38)]),
 COV('TRAINER_GRUNT_MUSEUM_1', 'TRAINER_TOWER_COVENANT_3', 'EMBERT', 'Pokemaniac', 'Male', [mon('Houndoom', 39), mon('Dusclops', 39)]),
 T('TRAINER_BRENDAN_ROUTE_119_MUDKIP', 'TRAINER_CORIN_TOWER_TINKATON', 'Purification Tower (player chose Litwick)', 'CORIN', 'Rival', 'Youngster', 'Male', 'Male',
   CORIN + [mon('Tinkaton', 42, 25, 'Sitrus Berry', ('Gigaton Hammer', 'Play Rough', 'Fake Out', 'Protect'), ('Ability: Mold Breaker',))],
   ai='Smart Trainer', extra=()),
 T('TRAINER_BRENDAN_ROUTE_119_TREECKO', 'TRAINER_CORIN_TOWER_CHANDELURE', 'Purification Tower (player chose Shroodle or Tinkatink)', 'CORIN', 'Rival', 'Youngster', 'Male', 'Male',
   CORIN + [mon('Chandelure', 42, 25, 'Sitrus Berry', ('Heat Wave', 'Shadow Ball', 'Will-O-Wisp', 'Protect'), ('Ability: Flash Fire',))],
   ai='Smart Trainer'),
 T('TRAINER_JOSH', 'TRAINER_BRINE_GYM_JOSH', 'Brineworks gym', 'JOSH', 'Guitarist', 'Guitarist', 'Male', 'Intense',
   [mon('Electabuzz', 39, 15), mon('Raichu', 39, 15)]),
 T('TRAINER_TOMMY', 'TRAINER_BRINE_GYM_TOMMY', 'Brineworks gym', 'TOMMY', 'Guitarist', 'Guitarist', 'Male', 'Intense',
   [mon('Magneton', 39, 15), mon('Jolteon', 40, 15)]),
 T('TRAINER_MARC', 'TRAINER_BRINE_GYM_MARC', 'Brineworks gym', 'MARC', 'Hiker', 'Hiker', 'Male', 'Hiker',
   [mon('Stunfisk', 39, 15), mon('Ampharos', 40, 15)]),
 T('TRAINER_MAXIE_MOSSDEEP', 'TRAINER_JUNO_AND_TAL_1', 'Brineworks gym leaders (double battle)', 'JUNO & TAL', 'Leader', 'Leader Tate And Liza', 'Female', 'Female',
   [mon('Pachirisu', 40, 25, 'Sitrus Berry', ('Follow Me', 'Nuzzle', 'Super Fang', 'Protect'), ('Ability: Volt Absorb', 'Nature: Impish')),
    mon('Boltund', 41, 25, 'Choice Scarf', ('Psychic Fangs', 'Crunch', 'Play Rough', 'Spark'), ('Ability: Strong Jaw', 'Nature: Jolly')),
    mon('Ampharos', 42, 25, 'Leftovers', ('Discharge', 'Dragon Pulse', 'Thunder Wave', 'Protect'), ('Ability: Static', 'Nature: Modest')),
    mon('Vikavolt', 42, 25, 'Charcoal', ('Bug Buzz', 'Discharge', 'Air Slash', 'Protect'), ('Ability: Levitate', 'Nature: Modest')),
    mon('Rotom-Wash', 44, 31, 'Sitrus Berry', ('Hydro Pump', 'Thunderbolt', 'Will-O-Wisp', 'Protect'),
        ('Ability: Levitate', 'Nature: Modest', 'EVs: 252 HP / 252 SpA / 6 SpD')),
    mon('Toxtricity', 44, 31, 'Throat Spray', ('Overdrive', 'Sludge Bomb', 'Boomburst', 'Protect'),
        ('Ability: Punk Rock', 'Nature: Modest', 'EVs: 252 SpA / 252 Spe / 6 HP'))],
   ai='Smart Trainer', extra=('Starting Status: Electric Terrain',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
# double battles: Corin in the tower and the twins
for const in ('TRAINER_BRENDAN_ROUTE_119_MUDKIP', 'TRAINER_BRENDAN_ROUTE_119_TREECKO', 'TRAINER_MAXIE_MOSSDEEP'):
    i = tp.index('=== %s ===\n' % const); j = tp.index('Double Battle: No', i)
    tp = tp[:j] + 'Double Battle: Yes' + tp[j + len('Double Battle: No'):]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_JUNO_AND_TAL_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_VESPER_LANE_1              TRAINER_MAXIE_MAGMA_HIDEOUT\n',
         '#define TRAINER_VESPER_LANE_1              TRAINER_MAXIE_MAGMA_HIDEOUT\n' +
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE))
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
fr = {'map': 'MAP_FLOODGATE_ROAD', 'base_label': 'gFloodgateRoad',
      'land_mons': {'encounter_rate': 20, 'mons': [
          wm(37, 38, 'SHINX'), wm(37, 38, 'WOOPER'), wm(37, 39, 'CROAGUNK'), wm(37, 39, 'GRIMER'),
          wm(38, 39, 'TYNAMO'), wm(38, 39, 'STUNFISK'), wm(38, 40, 'LUXIO'), wm(38, 40, 'TOXEL'),
          wm(39, 40, 'EMOLGA'), wm(39, 40, 'SKRELP'), wm(40, 40, 'MAREEP'), wm(40, 41, 'ELECTABUZZ')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_FLOODGATE_ROAD'] + [fr]
wj('src/data/wild_encounters.json', we)
print('ok')
