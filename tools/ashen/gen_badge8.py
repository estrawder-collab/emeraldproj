"""Ashen Requiem badge 8 chapter generator: Pylon Walk (Route 102 layout), the Skyway (Fortree layout), the monorail
station, car and wreck scene, Skye Arden's hangar and her gym (Petalburg gym layout: the parked express cars).
Run once from repo root after gen_badge7.py. Overwrites the generated maps' map.json files."""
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
    ivs = [] if any(e.startswith('IVs:') for e in extra) else [IV(iv)]
    return '\n'.join([head, 'Level: %d' % lv, *extra, *ivs] + ['- ' + mv for mv in moves]) + '\n'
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

def elev(o, z):
    o['elevation'] = z; return o

# ---------------- Old Quarter: east road ----------------
p = 'data/maps/OldQuarter/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'right'] + [{'map': 'MAP_PYLON_WALK', 'offset': 10, 'direction': 'right'}]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != 'OldQuarter_EventScript_EastRoadClosed'] + \
    [coord(29, y, 'VAR_ASHEN_STORY', v, 'OldQuarter_EventScript_EastRoadClosed') for v in (24, 25) for y in (16, 17, 18, 19)]
wj(p, d)

# ---------------- Pylon Walk (Route 102) ----------------
PW = 'PylonWalk_EventScript_'
van = json.load(open('data/maps/Route102/map.json'))
m = header('MAP_PYLON_WALK', 'PylonWalk', 'LAYOUT_ROUTE102', 'MUS_ROUTE119', 'MAPSEC_PYLON_WALK',
           'WEATHER_SHADE', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_OLD_QUARTER', 'offset': -10, 'direction': 'left'},
                  {'map': 'MAP_SKYWAY', 'offset': 3, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_PYLON_PHIL', 'OBJ_EVENT_GFX_MAN_5', 33, 14, 'MOVEMENT_TYPE_FACE_DOWN', PW + 'Phil', trainer=True, sight=3),
    obj('LOCALID_PYLON_DORAN', 'OBJ_EVENT_GFX_BLACK_BELT', 25, 15, 'MOVEMENT_TYPE_FACE_UP', PW + 'Doran', trainer=True, sight=2),
    obj('LOCALID_PYLON_JENNA', 'OBJ_EVENT_GFX_PICNICKER', 8, 7, 'MOVEMENT_TYPE_FACE_DOWN_AND_RIGHT', PW + 'Jenna', trainer=True, sight=3),
    obj('LOCALID_PYLON_MARIS', 'OBJ_EVENT_GFX_BLACK_BELT', 19, 4, 'MOVEMENT_TYPE_FACE_DOWN', PW + 'Maris', trainer=True, sight=3),
    obj('LOCALID_PYLON_KID', 'OBJ_EVENT_GFX_LITTLE_BOY', 18, 11, 'MOVEMENT_TYPE_LOOK_AROUND', PW + 'Kid'),
    obj('LOCALID_PYLON_SCAVENGER', 'OBJ_EVENT_GFX_BOY_1', 37, 4, 'MOVEMENT_TYPE_WANDER_AROUND', PW + 'Scavenger', rx=1, ry=1),
    item('LOCALID_PYLON_ITEM_HYPER_POTION', 11, 15, 'ITEM_HYPER_POTION', 'FLAG_ITEM_ROUTE_102_POTION'),
] + keep_objs(van, ('BERRY_TREE',), 'LOCALID_PYLON')
m['warp_events'] = []
m['coord_events'] = []
m['bg_events'] = [sign(17, 2, PW + 'WestSign'), sign(40, 9, PW + 'EastSign')]
wj('data/maps/PylonWalk/map.json', m)

# ---------------- The Skyway (Fortree City) ----------------
SK = 'Skyway_EventScript_'
m = header('MAP_SKYWAY', 'Skyway', 'LAYOUT_FORTREE_CITY', 'MUS_FORTREE', 'MAPSEC_SKYWAY',
           'WEATHER_SUNNY_CLOUDS', 'MAP_TYPE_CITY', show=True,
           conns=[{'map': 'MAP_PYLON_WALK', 'offset': -3, 'direction': 'left'}])
m['object_events'] = [
    obj('LOCALID_SKYWAY_CALLOWAY', 'OBJ_EVENT_GFX_RICH_BOY', 4, 8, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_SKYWAY_CALLOWAY'),
    obj('LOCALID_SKYWAY_CORDON', 'OBJ_EVENT_GFX_BLACK_BELT', 25, 8, 'MOVEMENT_TYPE_FACE_LEFT', SK + 'Cordon', 'FLAG_HIDE_SKYWAY_CORDON'),
    elev(obj('LOCALID_SKYWAY_LOOKOUT', 'OBJ_EVENT_GFX_MAN_2', 31, 3, 'MOVEMENT_TYPE_LOOK_AROUND', SK + 'Lookout'), 4),
    obj('LOCALID_SKYWAY_GIRL', 'OBJ_EVENT_GFX_GIRL_1', 32, 16, 'MOVEMENT_TYPE_WANDER_AROUND', SK + 'Girl', rx=1, ry=1),
    obj('LOCALID_SKYWAY_WOMAN', 'OBJ_EVENT_GFX_WOMAN_5', 32, 10, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', SK + 'Woman', ry=1),
    elev(obj('LOCALID_SKYWAY_BOY', 'OBJ_EVENT_GFX_BOY_1', 11, 14, 'MOVEMENT_TYPE_LOOK_AROUND', SK + 'Boy'), 4),
    obj('LOCALID_SKYWAY_OLD_MAN', 'OBJ_EVENT_GFX_OLD_MAN', 8, 10, 'MOVEMENT_TYPE_LOOK_AROUND', SK + 'OldMan'),
    obj('LOCALID_SKYWAY_KID', 'OBJ_EVENT_GFX_GAMEBOY_KID', 9, 16, 'MOVEMENT_TYPE_FACE_DOWN', SK + 'Kid'),
]
m['warp_events'] = [warp(5, 6, 'MAP_SKYWAY_CLINIC', 0), warp(10, 3, 'MAP_SKYWAY_STATION', 0),
                    warp(22, 11, 'MAP_SKYWAY_GYM', 0), warp(4, 14, 'MAP_SKYWAY_MART', 0),
                    warp(17, 3, 'MAP_SKYWAY_HOUSE', 0), warp(12, 13, 'MAP_SKYWAY_HANGAR', 0)]
m['coord_events'] = [coord(1, y, 'VAR_ASHEN_STORY', 26, SK + 'ArrivalScene') for y in (6, 7, 8, 9, 10)]
m['bg_events'] = [sign(6, 9, SK + 'CitySign', 'BG_EVENT_PLAYER_FACING_ANY'), sign(26, 10, SK + 'GymSign', 'BG_EVENT_PLAYER_FACING_ANY'),
                  sign(6, 6, 'Common_EventScript_ShowPokemonCenterSign'), sign(7, 6, 'Common_EventScript_ShowPokemonCenterSign'),
                  sign(5, 14, 'Common_EventScript_ShowPokemartSign'), sign(6, 14, 'Common_EventScript_ShowPokemartSign'),
                  sign(25, 3, SK + 'LockedDoor'), sign(32, 2, SK + 'LockedDoor'), sign(37, 13, SK + 'LockedDoor')]
wj('data/maps/Skyway/map.json', m)

interior('MAP_SKYWAY_CLINIC', 'Skyway_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_SKYWAY',
         [obj('LOCALID_SKYWAY_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Skyway_Clinic_EventScript_Nurse'),
          obj('LOCALID_SKYWAY_CLINIC_PILOT', 'OBJ_EVENT_GFX_EXPERT_M', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Skyway_Clinic_EventScript_OldPilot'),
          obj('LOCALID_SKYWAY_CLINIC_GIRL', 'OBJ_EVENT_GFX_GIRL_3', 10, 6, 'MOVEMENT_TYPE_WANDER_AROUND', 'Skyway_Clinic_EventScript_Girl', rx=1, ry=1)],
         [warp(7, 8, 'MAP_SKYWAY', 0), warp(6, 8, 'MAP_SKYWAY', 0)])
interior('MAP_SKYWAY_MART', 'Skyway_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_SKYWAY',
         [obj('LOCALID_SKYWAY_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Skyway_Mart_EventScript_Clerk'),
          obj('LOCALID_SKYWAY_MART_SHOPPER', 'OBJ_EVENT_GFX_MAN_5', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'Skyway_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_SKYWAY', 3), warp(4, 7, 'MAP_SKYWAY', 3)])
interior('MAP_SKYWAY_STATION', 'Skyway_Station', 'LAYOUT_CABLE_CAR_STATION', 'MUS_CABLE_CAR', 'MAPSEC_SKYWAY',
         [obj('LOCALID_STATION_CAR', 'OBJ_EVENT_GFX_CABLE_CAR', 6, 3, 'MOVEMENT_TYPE_FACE_DOWN', '0x0', 'FLAG_TEMP_1'),
          obj('LOCALID_STATION_ATTENDANT', 'OBJ_EVENT_GFX_BEAUTY', 6, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'Skyway_Station_EventScript_Attendant'),
          obj('LOCALID_STATION_CALLOWAY', 'OBJ_EVENT_GFX_RICH_BOY', 8, 8, 'MOVEMENT_TYPE_FACE_LEFT', 'Skyway_Station_EventScript_Calloway', 'FLAG_HIDE_STATION_CALLOWAY'),
          obj('LOCALID_STATION_SWEEPER', 'OBJ_EVENT_GFX_OLD_WOMAN', 1, 9, 'MOVEMENT_TYPE_FACE_RIGHT', 'Skyway_Station_EventScript_Sweeper')],
         [warp(6, 11, 'MAP_SKYWAY', 1), warp(7, 11, 'MAP_SKYWAY', 1)])
interior('MAP_SKYWAY_CAR', 'Skyway_Car', 'LAYOUT_SS_TIDAL_CORRIDOR', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_SKYWAY',
         [obj('LOCALID_CAR_CALLOWAY', 'OBJ_EVENT_GFX_RICH_BOY', 9, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0'),
          obj('LOCALID_CAR_HALE', 'OBJ_EVENT_GFX_BLACK_BELT', 12, 11, 'MOVEMENT_TYPE_FACE_LEFT', '0x0'),
          obj('LOCALID_CAR_VANCE', 'OBJ_EVENT_GFX_BLACK_BELT', 13, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0')],
         [warp(16, 2, 'MAP_SKYWAY_STATION', 0)])
interior('MAP_SKYWAY_HANGAR', 'Skyway_Hangar', 'LAYOUT_FORTREE_CITY_HOUSE2', 'MUS_FORTREE', 'MAPSEC_SKYWAY',
         [obj('LOCALID_HANGAR_SKYE', 'OBJ_EVENT_GFX_WINONA', 6, 3, 'MOVEMENT_TYPE_FACE_LEFT', 'Skyway_Hangar_EventScript_Skye', 'FLAG_HIDE_HANGAR_SKYE')],
         [warp(3, 5, 'MAP_SKYWAY', 5), warp(4, 5, 'MAP_SKYWAY', 5)],
         bgs=[sign(1, 2, 'Skyway_Hangar_EventScript_Logbook'), sign(6, 1, 'Skyway_Hangar_EventScript_Radio')])
interior('MAP_SKYWAY_HOUSE', 'Skyway_House', 'LAYOUT_FORTREE_CITY_HOUSE1', 'MUS_FORTREE', 'MAPSEC_SKYWAY',
         [obj('LOCALID_SKYWAY_HOUSE_LINEMAN', 'OBJ_EVENT_GFX_OLD_MAN', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Skyway_House_EventScript_Lineman'),
          obj('LOCALID_SKYWAY_HOUSE_GRANDSON', 'OBJ_EVENT_GFX_BOY_2', 6, 3, 'MOVEMENT_TYPE_WANDER_AROUND', 'Skyway_House_EventScript_Grandson', rx=1, ry=1)],
         [warp(3, 5, 'MAP_SKYWAY', 4), warp(4, 5, 'MAP_SKYWAY', 4)])

# ---------------- Skye's gym (Petalburg gym layout: the parked express) ----------------
GY = 'Skyway_Gym_EventScript_'
van = json.load(open('data/maps/PetalburgCity_Gym/map.json'))
warps = []
for i, w in enumerate(van['warp_events']):
    w = copy.deepcopy(w)
    w['dest_map'] = 'MAP_SKYWAY' if i < 2 else 'MAP_SKYWAY_GYM'
    if i < 2: w['dest_warp_id'] = '2'
    warps.append(w)
DOORS = {'SpeedRoomDoor': 'DoorTailwind', 'AccuracyRoomDoor': 'DoorCrosswind', 'ConfusionRoomDoor': 'DoorUpdraft',
         'LeftDefenseRoomDoor': 'DoorGaleLeft', 'RightDefenseRoomDoor': 'DoorGaleRight', 'RecoveryRoomDoor': 'DoorDowndraft',
         'LeftStrengthRoomDoor': 'DoorJetStreamLeft', 'RightStrengthRoomDoor': 'DoorJetStreamRight',
         'LeftOHKORoomDoor': 'DoorStormLeft', 'RightOHKORoomDoor': 'DoorStormRight',
         'LeftGymLeadersRoomDoor': 'DoorCockpitLeft', 'RightGymLeadersRoomDoor': 'DoorCockpitRight',
         'LeftGymStatue': 'Statue', 'RightGymStatue': 'Statue'}
bgs = []
for b in van['bg_events']:
    b = copy.deepcopy(b); b['script'] = GY + DOORS[b['script'].replace('PetalburgCity_Gym_EventScript_', '')]; bgs.append(b)
def gt(lid, gfx, x, y, script):
    return obj(lid, gfx, x, y, 'MOVEMENT_TYPE_FACE_DOWN', GY + script, trainer=True, sight=0)
interior('MAP_SKYWAY_GYM', 'Skyway_Gym', 'LAYOUT_PETALBURG_CITY_GYM', 'MUS_GYM', 'MAPSEC_SKYWAY',
         [obj('LOCALID_SKY_GYM_SKYE', 'OBJ_EVENT_GFX_WINONA', 4, 2, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Skye'),
          gt('LOCALID_SKY_GYM_MARY', 'OBJ_EVENT_GFX_WOMAN_5', 4, 94, 'Mary'),
          gt('LOCALID_SKY_GYM_RANDALL', 'OBJ_EVENT_GFX_MAN_5', 4, 81, 'Randall'),
          gt('LOCALID_SKY_GYM_PARKER', 'OBJ_EVENT_GFX_MAN_5', 4, 42, 'Parker'),
          gt('LOCALID_SKY_GYM_ALEXIA', 'OBJ_EVENT_GFX_WOMAN_5', 4, 55, 'Alexia'),
          gt('LOCALID_SKY_GYM_GEORGE', 'OBJ_EVENT_GFX_MAN_3', 4, 68, 'George'),
          gt('LOCALID_SKY_GYM_JODY', 'OBJ_EVENT_GFX_WOMAN_5', 4, 16, 'Jody'),
          gt('LOCALID_SKY_GYM_BERKE', 'OBJ_EVENT_GFX_MAN_3', 4, 29, 'Berke'),
          obj('LOCALID_SKY_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 3, 109, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Guide')],
         warps, bgs=bgs)

# ---------------- groups, includes, sections, heal ----------------
NEW = ['PylonWalk', 'Skyway', 'Skyway_Clinic', 'Skyway_Mart', 'Skyway_Station', 'Skyway_Car', 'Skyway_Hangar',
       'Skyway_House', 'Skyway_Gym']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/Catacombs_B2F/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_PYLON_WALK', 'PYLON WALK'), ('MAPSEC_SKYWAY', 'SKYWAY')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_SKYWAY_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_SKYWAY_CLINIC', 'map': 'MAP_SKYWAY', 'x': 5, 'y': 7,
                                 'respawn_map': 'MAP_SKYWAY_CLINIC', 'respawn_npc': 'LOCALID_SKYWAY_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags ----------------
FLAGS = {0x1DF: ('FLAG_HIDE_SKYWAY_CALLOWAY', 'Calloway at the Skyway entrance (arrival scene only)'),
         0x1E0: ('FLAG_HIDE_STATION_CALLOWAY', 'Calloway waiting in the monorail station'),
         0x1E1: ('FLAG_HIDE_SKYWAY_CORDON', 'Halcyon cordon in front of the Skyway gym (gone after the collapse)'),
         0x1E2: ('FLAG_DEFEATED_SKYWAY_GYM', 'beat Skye Arden'),
         0x1E3: ('FLAG_RECEIVED_TM_AERIAL_ACE_SKYE', 'TM Aerial Ace from Skye Arden'),
         0x264: ('FLAG_HIDE_HANGAR_SKYE', 'Skye in her hangar (moves to the gym after the rescue scene)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s(\s+)%s(\s*)// Unused Flag' % ('0x%03X' % k, '0x%03X' % k if k >= 0x100 else hx), '#define %s %s // Ashen Requiem: %s' % (name, '0x%03X' % k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
fm = rd('src/fieldmap.c')
if 'case MAP_PYLON_WALK:' not in fm:
    edit('src/fieldmap.c', '    case MAP_OLD_QUARTER:\n', '    case MAP_OLD_QUARTER:\n    case MAP_PYLON_WALK:\n    case MAP_SKYWAY:\n')
bm = rd('src/battle_main.c')
if '_("HALCYON")' not in bm:
    edit('src/battle_main.c', '[TRAINER_CLASS_TEAM_ROCKET_FRLG] =     { _("TEAM ROCKET"), 8 },',
         '[TRAINER_CLASS_TEAM_ROCKET_FRLG] =     { _("HALCYON"), 8 }, /* Ashen Requiem: unused in Emerald, reused for Halcyon security */')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
GYM = lambda c, a, n, cls, pic, g, mons: T(c, a, 'Skyway gym (express cars)', n, cls, pic, g, 'Cool', mons)
HAL = 'Team Rocket Frlg'
RECYCLE = [
 T('TRAINER_PHIL', 'TRAINER_PYLON_PHIL', 'Pylon Walk', 'PHIL', 'Bird Keeper', 'Bird Keeper', 'Male', 'Cool',
   [mon('Staraptor', 51), mon('Noctowl', 50), mon('Swellow', 51)]),
 T('TRAINER_GRUNT_WEATHER_INST_3', 'TRAINER_PYLON_DORAN', 'Pylon Walk (Halcyon sentry)', 'DORAN', HAL, 'Rocket Grunt M Frlg', 'Male', 'Suspicious',
   [mon('Magnezone', 52), mon('Metang', 51)]),
 T('TRAINER_JENNA', 'TRAINER_PYLON_JENNA', 'Pylon Walk', 'JENNA', 'Pkmn Ranger', 'Pokemon Ranger F', 'Female', 'Cool',
   [mon('Braviary', 52), mon('Tropius', 51)]),
 T('TRAINER_GRUNT_WEATHER_INST_4', 'TRAINER_PYLON_MARIS', 'Pylon Walk (Halcyon sentry)', 'MARIS', HAL, 'Rocket Grunt F Frlg', 'Female', 'Suspicious',
   [mon('Bronzong', 52), mon('Porygon2', 51), mon('Klefki', 51)]),
 T('TRAINER_GRUNT_WEATHER_INST_5', 'TRAINER_SKYWAY_AGENT_HALE', 'Skyway monorail car (Halcyon agent)', 'HALE', HAL, 'Rocket Grunt M Frlg', 'Male', 'Intense',
   [mon('Magnezone', 53, 20, 'Sitrus Berry', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Mirror Coat')),
    mon('Porygon-Z', 53, 20, 'Life Orb', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Nasty Plot'))], ai='Smart Trainer'),
 T('TRAINER_GRUNT_MT_PYRE_1', 'TRAINER_SKYWAY_AGENT_VANCE', 'Skyway monorail car (Halcyon agent)', 'VANCE', HAL, 'Rocket Grunt M Frlg', 'Male', 'Intense',
   [mon('Klinklang', 53, 20, 'Sitrus Berry', ('Gear Grind', 'Wild Charge', 'Shift Gear', 'Rock Slide')),
    mon('Metagross', 54, 20, 'Leftovers', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'))], ai='Smart Trainer'),
 GYM('TRAINER_RANDALL', 'TRAINER_SKY_GYM_RANDALL', 'RANDALL', 'Bird Keeper', 'Bird Keeper', 'Male', [mon('Swellow', 52, 15), mon('Noctowl', 52, 15)]),
 GYM('TRAINER_MARY', 'TRAINER_SKY_GYM_MARY', 'MARY', 'Cooltrainer', 'Cooltrainer F', 'Female', [mon('Skarmory', 52, 15), mon('Xatu', 52, 15)]),
 GYM('TRAINER_PARKER', 'TRAINER_SKY_GYM_PARKER', 'PARKER', 'Bird Keeper', 'Bird Keeper', 'Male', [mon('Toucannon', 53, 15), mon('Pidgeot', 52, 15)]),
 GYM('TRAINER_ALEXIA', 'TRAINER_SKY_GYM_ALEXIA', 'ALEXIA', 'Cooltrainer', 'Cooltrainer F', 'Female', [mon('Mandibuzz', 53, 15), mon('Swanna', 52, 15)]),
 GYM('TRAINER_GEORGE', 'TRAINER_SKY_GYM_GEORGE', 'GEORGE', 'Cooltrainer', 'Cooltrainer M', 'Male', [mon('Crobat', 53, 15), mon('Gliscor', 53, 15)]),
 GYM('TRAINER_JODY', 'TRAINER_SKY_GYM_JODY', 'JODY', 'Cooltrainer', 'Cooltrainer F', 'Female', [mon('Altaria', 54, 15), mon('Oricorio', 53, 15)]),
 GYM('TRAINER_BERKE', 'TRAINER_SKY_GYM_BERKE', 'BERKE', 'Cooltrainer', 'Cooltrainer M', 'Male', [mon('Aerodactyl', 54, 15), mon('Honchkrow', 53, 15)]),
 T('TRAINER_TABITHA_MAGMA_HIDEOUT', 'TRAINER_SKYE_ARDEN_1', 'Skyway gym leader', 'SKYE', 'Leader', 'Leader Winona', 'Female', 'Female',
   [mon('Staraptor', 53, 25, 'Choice Band', ('Brave Bird', 'Close Combat', 'U-turn', 'Quick Attack'), ('Ability: Reckless', 'Nature: Jolly')),
    mon('Kilowattrel', 54, 25, 'Sitrus Berry', ('Thunderbolt', 'Hurricane', 'Tailwind', 'Roost'), ('Ability: Wind Power', 'Nature: Timid')),
    mon('Talonflame', 53, 25, 'Sharp Beak', ('Brave Bird', 'Flare Blitz', 'Swords Dance', 'Roost'), ('Ability: Gale Wings', 'Nature: Adamant')),
    mon('Hawlucha', 54, 25, 'Sitrus Berry', ('Acrobatics', 'Close Combat', 'Swords Dance', 'Poison Jab'), ('Ability: Unburden', 'Nature: Jolly')),
    mon('Noivern', 55, 25, 'Life Orb', ('Hurricane', 'Draco Meteor', 'Flamethrower', 'Tailwind'), ('Ability: Infiltrator', 'Nature: Timid')),
    mon('Corviknight', 56, 31, 'Leftovers', ('Brave Bird', 'Body Press', 'Iron Defense', 'Roost'),
        ('Ability: Mirror Armor', 'Nature: Impish', 'EVs: 252 HP / 6 Atk / 252 Def'))],
   ai='Smart Trainer', extra=('Starting Status: Tailwind Opponent Temporary',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_SKYE_ARDEN_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ',
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE) + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
land = [wm(49, 50, 'STARAVIA'), wm(49, 50, 'TRANQUILL'), wm(49, 51, 'NOCTOWL'), wm(49, 51, 'MURKROW'),
        wm(50, 51, 'SKARMORY'), wm(50, 51, 'SWABLU'), wm(50, 52, 'XATU'), wm(50, 52, 'FEAROW'),
        wm(51, 52, 'WATTREL'), wm(51, 52, 'VULLABY'), wm(52, 52, 'RUFFLET'), wm(52, 53, 'ALTARIA')]
water = [wm(48, 50, 'WINGULL'), wm(49, 51, 'PELIPPER'), wm(50, 52, 'SWANNA'), wm(50, 52, 'DUCKLETT'), wm(52, 53, 'PELIPPER')]
fish = [wm(45, 48, 'MAGIKARP'), wm(45, 48, 'GOLDEEN'), wm(48, 50, 'MAGIKARP'), wm(48, 50, 'SEAKING'), wm(48, 51, 'BARBOACH'),
        wm(49, 51, 'WHISCASH'), wm(50, 52, 'SEAKING'), wm(49, 51, 'BASCULIN'), wm(51, 53, 'GYARADOS'), wm(52, 53, 'WHISCASH')]
new = [{'map': 'MAP_PYLON_WALK', 'base_label': 'gPylonWalk', 'land_mons': {'encounter_rate': 20, 'mons': land},
        'water_mons': {'encounter_rate': 4, 'mons': water}, 'fishing_mons': {'encounter_rate': 30, 'mons': fish}}]
names = {e['map'] for e in new}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names] + new
wj('src/data/wild_encounters.json', we)
print('ok')
