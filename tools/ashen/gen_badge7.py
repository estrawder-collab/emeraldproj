"""Ashen Requiem badge 7 chapter generator: Hollow Road (Route 104 layout), Hollow Wood (Petalburg Woods), the Old Quarter
(Petalburg layout), the Catacombs (Mt Pyre 1F/2F) and Father Osric's cathedral gym (Dewford gym layout).
Run once from repo root after gen_badge6.py. Overwrites the generated maps' map.json files."""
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

# ---------------- Brineworks: south connection ----------------
p = 'data/maps/Brineworks/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'down'] + [{'map': 'MAP_HOLLOW_ROAD', 'offset': 0, 'direction': 'down'}]
wj(p, d)

# ---------------- Hollow Road (Route 104) ----------------
HR = 'HollowRoad_EventScript_'
van = json.load(open('data/maps/Route104/map.json'))
m = header('MAP_HOLLOW_ROAD', 'HollowRoad', 'LAYOUT_ROUTE104', 'MUS_ROUTE119', 'MAPSEC_HOLLOW_ROAD',
           'WEATHER_SHADE', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_BRINEWORKS', 'offset': 0, 'direction': 'up'},
                  {'map': 'MAP_OLD_QUARTER', 'offset': 50, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_HOLLOW_IVAN', 'OBJ_EVENT_GFX_FISHERMAN', 29, 8, 'MOVEMENT_TYPE_FACE_DOWN', HR + 'Ivan', trainer=True, sight=3),
    obj('LOCALID_HOLLOW_DARIAN', 'OBJ_EVENT_GFX_HEX_MANIAC', 15, 59, 'MOVEMENT_TYPE_FACE_LEFT', HR + 'Darian', trainer=True, sight=3),
    obj('LOCALID_HOLLOW_BILLY', 'OBJ_EVENT_GFX_YOUNGSTER', 18, 67, 'MOVEMENT_TYPE_WALK_SEQUENCE_DOWN_RIGHT_UP_LEFT', HR + 'Billy', trainer=True, sight=2),
    obj('LOCALID_HOLLOW_MOURNER', 'OBJ_EVENT_GFX_WOMAN_5', 8, 19, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', HR + 'Mourner', rx=1),
    obj('LOCALID_HOLLOW_GRAVEDIGGER', 'OBJ_EVENT_GFX_MAN_4', 5, 26, 'MOVEMENT_TYPE_LOOK_AROUND', HR + 'Gravedigger'),
    obj('LOCALID_HOLLOW_GIRL', 'OBJ_EVENT_GFX_GIRL_3', 28, 74, 'MOVEMENT_TYPE_FACE_UP', HR + 'Girl'),
    obj('LOCALID_HOLLOW_PILGRIM', 'OBJ_EVENT_GFX_WOMAN_2', 30, 50, 'MOVEMENT_TYPE_WANDER_AROUND', HR + 'Pilgrim', rx=1, ry=1),
] + keep_objs(van, ('BERRY_TREE', 'ITEM_BALL', 'CUTTABLE_TREE'), 'LOCALID_HOLLOW')
m['warp_events'] = [warp(10, 30, 'MAP_HOLLOW_WOOD', 0), warp(11, 30, 'MAP_HOLLOW_WOOD', 1),
                    warp(10, 38, 'MAP_HOLLOW_WOOD', 2), warp(11, 38, 'MAP_HOLLOW_WOOD', 3),
                    warp(32, 42, 'MAP_HOLLOW_WOOD', 4), warp(33, 42, 'MAP_HOLLOW_WOOD', 5)]
m['coord_events'] = []
m['bg_events'] = [sign(5, 18, HR + 'ShutShop'), sign(17, 50, HR + 'BoardedHouse'), sign(8, 29, HR + 'WoodSign'),
                  sign(26, 6, HR + 'NorthSign'), sign(32, 60, HR + 'SouthSign')] + \
                 [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/HollowRoad/map.json', m)

# ---------------- Hollow Wood (Petalburg Woods) ----------------
HW = 'HollowWood_EventScript_'
van = json.load(open('data/maps/PetalburgWoods/map.json'))
m = header('MAP_HOLLOW_WOOD', 'HollowWood', 'LAYOUT_PETALBURG_WOODS', 'MUS_PETALBURG_WOODS', 'MAPSEC_HOLLOW_ROAD',
           'WEATHER_SHADE', 'MAP_TYPE_ROUTE')
m['object_events'] = [
    obj('LOCALID_HOLLOW_WOOD_LYLE', 'OBJ_EVENT_GFX_BUG_CATCHER', 7, 32, 'MOVEMENT_TYPE_FACE_DOWN_LEFT_AND_RIGHT', HW + 'Lyle', trainer=True, sight=3),
    obj('LOCALID_HOLLOW_WOOD_SCOUT', 'OBJ_EVENT_GFX_HEX_MANIAC', 26, 17, 'MOVEMENT_TYPE_FACE_RIGHT', HW + 'Scout', trainer=True, sight=1),
    obj('LOCALID_HOLLOW_WOOD_HERMIT', 'OBJ_EVENT_GFX_OLD_MAN', 33, 5, 'MOVEMENT_TYPE_LOOK_AROUND', HW + 'Hermit'),
    obj('LOCALID_HOLLOW_WOOD_BOY', 'OBJ_EVENT_GFX_BOY_2', 15, 19, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', HW + 'Boy', ry=1),
] + keep_objs(van, ('ITEM_BALL', 'CUTTABLE_TREE'), 'LOCALID_HOLLOW_WOOD')
m['warp_events'] = [warp(14, 5, 'MAP_HOLLOW_ROAD', 0), warp(15, 5, 'MAP_HOLLOW_ROAD', 1),
                    warp(16, 38, 'MAP_HOLLOW_ROAD', 2), warp(17, 38, 'MAP_HOLLOW_ROAD', 3),
                    warp(36, 38, 'MAP_HOLLOW_ROAD', 4), warp(37, 38, 'MAP_HOLLOW_ROAD', 5)]
m['coord_events'] = []
m['bg_events'] = [sign(14, 32, HW + 'Sign1'), sign(11, 8, HW + 'Sign2')] + [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/HollowWood/map.json', m)

# ---------------- Old Quarter (Petalburg) ----------------
OQ = 'OldQuarter_EventScript_'
m = header('MAP_OLD_QUARTER', 'OldQuarter', 'LAYOUT_PETALBURG_CITY', 'MUS_MT_PYRE', 'MAPSEC_OLD_QUARTER',
           'WEATHER_SHADE', 'MAP_TYPE_CITY', cycling=True, show=True,
           conns=[{'map': 'MAP_HOLLOW_ROAD', 'offset': -50, 'direction': 'left'}])
m['object_events'] = [
    obj('LOCALID_OLDQ_OSRIC', 'OBJ_EVENT_GFX_GENTLEMAN', 4, 11, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_OLDQ_OSRIC'),
    obj('LOCALID_OLDQ_NUN', 'OBJ_EVENT_GFX_WOMAN_4', 16, 18, 'MOVEMENT_TYPE_WANDER_AROUND', OQ + 'Nun', rx=1, ry=1),
    obj('LOCALID_OLDQ_BOY', 'OBJ_EVENT_GFX_BOY_1', 8, 22, 'MOVEMENT_TYPE_FACE_DOWN', OQ + 'Boy'),
    obj('LOCALID_OLDQ_BELLRINGER', 'OBJ_EVENT_GFX_GENTLEMAN', 20, 10, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', OQ + 'Bellringer', ry=1),
    obj('LOCALID_OLDQ_ACOLYTE', 'OBJ_EVENT_GFX_HEX_MANIAC', 12, 15, 'MOVEMENT_TYPE_LOOK_AROUND', OQ + 'Acolyte'),
    obj('LOCALID_OLDQ_GUARD', 'OBJ_EVENT_GFX_MANIAC', 6, 6, 'MOVEMENT_TYPE_FACE_DOWN', OQ + 'OssuaryKeeper'),
    item('LOCALID_OLDQ_ITEM_MAX_REVIVE', 19, 2, 'ITEM_MAX_REVIVE', 'FLAG_ITEM_PETALBURG_CITY_MAX_REVIVE'),
    item('LOCALID_OLDQ_ITEM_ETHER', 3, 28, 'ITEM_ETHER', 'FLAG_ITEM_PETALBURG_CITY_ETHER')]
m['warp_events'] = [warp(15, 8, 'MAP_OLD_QUARTER_GYM', 0), warp(7, 5, 'MAP_CATACOMBS_B1F', 0),
                    warp(20, 16, 'MAP_OLD_QUARTER_CLINIC', 0), warp(25, 12, 'MAP_OLD_QUARTER_MART', 0)]
m['coord_events'] = [coord(1, y, 'VAR_ASHEN_STORY', 23, OQ + 'ArrivalScene') for y in (12, 13)]
m['bg_events'] = [sign(17, 10, OQ + 'GymSign'), sign(17, 16, OQ + 'CitySign'), sign(8, 9, OQ + 'OssuarySign'),
                  sign(10, 19, OQ + 'LockedDoor'), sign(20, 24, OQ + 'LockedDoor'),
                  sign(26, 12, 'Common_EventScript_ShowPokemartSign'), sign(27, 12, 'Common_EventScript_ShowPokemartSign'),
                  sign(21, 16, 'Common_EventScript_ShowPokemonCenterSign'), sign(22, 16, 'Common_EventScript_ShowPokemonCenterSign')] + \
                 [b for b in json.load(open('data/maps/PetalburgCity/map.json'))['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/OldQuarter/map.json', m)

interior('MAP_OLD_QUARTER_CLINIC', 'OldQuarter_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_OLD_QUARTER',
         [obj('LOCALID_OLDQ_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'OldQuarter_Clinic_EventScript_Nurse'),
          obj('LOCALID_OLDQ_CLINIC_WIDOW', 'OBJ_EVENT_GFX_OLD_WOMAN', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'OldQuarter_Clinic_EventScript_Widow')],
         [warp(7, 8, 'MAP_OLD_QUARTER', 2), warp(6, 8, 'MAP_OLD_QUARTER', 2)])
interior('MAP_OLD_QUARTER_MART', 'OldQuarter_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_OLD_QUARTER',
         [obj('LOCALID_OLDQ_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'OldQuarter_Mart_EventScript_Clerk'),
          obj('LOCALID_OLDQ_MART_SHOPPER', 'OBJ_EVENT_GFX_HEX_MANIAC', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'OldQuarter_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_OLD_QUARTER', 3), warp(4, 7, 'MAP_OLD_QUARTER', 3)])

# ---------------- Catacombs (Mt Pyre 1F / 2F) ----------------
CB = 'Catacombs_'
interior('MAP_CATACOMBS_B1F', 'Catacombs_B1F', 'LAYOUT_MT_PYRE_1F', 'MUS_MT_PYRE', 'MAPSEC_OLD_QUARTER',
         [obj('LOCALID_CATACOMB_KEEPER', 'OBJ_EVENT_GFX_OLD_WOMAN', 21, 2, 'MOVEMENT_TYPE_FACE_DOWN', CB + 'B1F_EventScript_Keeper'),
          obj('LOCALID_CATACOMB_MOURNER', 'OBJ_EVENT_GFX_POKEFAN_F', 17, 8, 'MOVEMENT_TYPE_FACE_UP', CB + 'B1F_EventScript_Mourner'),
          obj('LOCALID_CATACOMB_MARK', 'OBJ_EVENT_GFX_MANIAC', 16, 10, 'MOVEMENT_TYPE_FACE_LEFT', CB + 'B1F_EventScript_Mark', trainer=True, sight=2)],
         [warp(17, 18, 'MAP_OLD_QUARTER', 1), warp(3, 6, 'MAP_OLD_QUARTER', 1), warp(18, 18, 'MAP_OLD_QUARTER', 1),
          warp(4, 6, 'MAP_OLD_QUARTER', 1), warp(11, 1, 'MAP_CATACOMBS_B2F', 0), warp(20, 9, 'MAP_CATACOMBS_B2F', 4)])
interior('MAP_CATACOMBS_B2F', 'Catacombs_B2F', 'LAYOUT_MT_PYRE_2F', 'MUS_MT_PYRE', 'MAPSEC_OLD_QUARTER',
         [obj('LOCALID_CATACOMB_ZANDER', 'OBJ_EVENT_GFX_BLACK_BELT', 6, 9, 'MOVEMENT_TYPE_FACE_UP', CB + 'B2F_EventScript_Zander', trainer=True, sight=2),
          obj('LOCALID_CATACOMB_LEAH', 'OBJ_EVENT_GFX_HEX_MANIAC', 6, 6, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT', CB + 'B2F_EventScript_Leah', trainer=True, sight=2),
          obj('LOCALID_CATACOMB_MAELIS', 'OBJ_EVENT_GFX_HEX_MANIAC', 10, 2, 'MOVEMENT_TYPE_FACE_DOWN', CB + 'B2F_EventScript_Maelis', 'FLAG_HIDE_CATACOMB_MAELIS'),
          obj('LOCALID_CATACOMB_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 11, 2, 'MOVEMENT_TYPE_FACE_DOWN', CB + 'B2F_EventScript_Corin', 'FLAG_HIDE_CATACOMB_CORIN'),
          item('LOCALID_CATACOMB_ITEM_ULTRA_BALL', 0, 10, 'ITEM_ULTRA_BALL', 'FLAG_ITEM_MT_PYRE_2F_ULTRA_BALL')],
         [warp(2, 1, 'MAP_CATACOMBS_B1F', 4), warp(10, 1, 'MAP_CATACOMBS_B1F', 4), warp(10, 12, 'MAP_CATACOMBS_B1F', 4),
          warp(6, 12, 'MAP_CATACOMBS_B1F', 4), warp(11, 9, 'MAP_CATACOMBS_B1F', 5)])

# ---------------- Osric's cathedral (Dewford gym layout, darkness) ----------------
GY = 'OldQuarter_Gym_EventScript_'
interior('MAP_OLD_QUARTER_GYM', 'OldQuarter_Gym', 'LAYOUT_DEWFORD_TOWN_GYM', 'MUS_GYM', 'MAPSEC_OLD_QUARTER',
         [obj('LOCALID_OLDQ_GYM_OSRIC', 'OBJ_EVENT_GFX_GENTLEMAN', 4, 3, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Osric'),
          obj('LOCALID_OLDQ_GYM_TAKAO', 'OBJ_EVENT_GFX_MANIAC', 2, 18, 'MOVEMENT_TYPE_FACE_UP', GY + 'Takao', trainer=True, sight=3),
          obj('LOCALID_OLDQ_GYM_JOCELYN', 'OBJ_EVENT_GFX_HEX_MANIAC', 15, 3, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Jocelyn', trainer=True, sight=3),
          obj('LOCALID_OLDQ_GYM_LAURA', 'OBJ_EVENT_GFX_HEX_MANIAC', 12, 25, 'MOVEMENT_TYPE_FACE_UP', GY + 'Laura', trainer=True, sight=2),
          obj('LOCALID_OLDQ_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 5, 24, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Guide'),
          obj('LOCALID_OLDQ_GYM_CRISTIAN', 'OBJ_EVENT_GFX_MANIAC', 7, 8, 'MOVEMENT_TYPE_FACE_RIGHT', GY + 'Cristian', trainer=True, sight=3),
          obj('LOCALID_OLDQ_GYM_LILITH', 'OBJ_EVENT_GFX_HEX_MANIAC', 16, 9, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Lilith', trainer=True, sight=3),
          obj('LOCALID_OLDQ_GYM_BRENDEN', 'OBJ_EVENT_GFX_GENTLEMAN', 14, 12, 'MOVEMENT_TYPE_FACE_RIGHT', GY + 'Brenden', trainer=True, sight=2)],
         [warp(5, 27, 'MAP_OLD_QUARTER', 0), warp(6, 27, 'MAP_OLD_QUARTER', 0)],
         bgs=[sign(4, 23, GY + 'Statue'), sign(7, 23, GY + 'Statue'), sign(4, 24, GY + 'Statue'), sign(7, 24, GY + 'Statue')])

# ---------------- groups, includes, sections, heal ----------------
NEW = ['HollowRoad', 'HollowWood', 'OldQuarter', 'OldQuarter_Clinic', 'OldQuarter_Mart', 'OldQuarter_Gym',
       'Catacombs_B1F', 'Catacombs_B2F']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/PurificationTower_3F/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_HOLLOW_ROAD', 'HOLLOW ROAD'), ('MAPSEC_OLD_QUARTER', 'OLD QUARTER')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_OLD_QUARTER_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_OLD_QUARTER_CLINIC', 'map': 'MAP_OLD_QUARTER', 'x': 20, 'y': 17,
                                 'respawn_map': 'MAP_OLD_QUARTER_CLINIC', 'respawn_npc': 'LOCALID_OLDQ_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags ----------------
FLAGS = {0x0E9: ('FLAG_RECEIVED_TM_SHADOW_BALL_OSRIC', 'TM Shadow Ball from Father Osric'),
         0x1AA: ('FLAG_HIDE_OLDQ_OSRIC', 'Osric at the Old Quarter gate (arrival scene only)'),
         0x1AB: ('FLAG_HIDE_CATACOMB_MAELIS', 'Maelis in the catacombs (gone after showing the proof)'),
         0x1DA: ('FLAG_HIDE_CATACOMB_CORIN', 'Corin in the catacombs (gone after the proof scene)'),
         0x1DE: ('FLAG_DEFEATED_OLD_QUARTER_GYM', 'beat Father Osric')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s(\s+)%s(\s*)// Unused Flag' % ('0x%03X' % k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
fm = rd('src/fieldmap.c')
if 'case MAP_HOLLOW_ROAD:' not in fm:
    edit('src/fieldmap.c', '    case MAP_BRINEWORKS:\n', '    case MAP_BRINEWORKS:\n    case MAP_HOLLOW_ROAD:\n    case MAP_HOLLOW_WOOD:\n    case MAP_OLD_QUARTER:\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
GYM = lambda c, a, n, cls, pic, g, mons: T(c, a, 'Old Quarter cathedral', n, cls, pic, g, 'Suspicious', mons)
RECYCLE = [
 T('TRAINER_IVAN', 'TRAINER_HOLLOW_IVAN', 'Hollow Road', 'IVAN', 'Fisherman', 'Fisherman', 'Male', 'Hiker',
   [mon('Whiscash', 44), mon('Frillish', 44)]),
 T('TRAINER_DARIAN', 'TRAINER_HOLLOW_DARIAN', 'Hollow Road', 'DARIAN', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious',
   [mon('Banette', 45), mon('Mismagius', 45)]),
 T('TRAINER_BILLY', 'TRAINER_HOLLOW_BILLY', 'Hollow Road', 'BILLY', 'Youngster', 'Youngster', 'Male', 'Male',
   [mon('Noctowl', 44), mon('Ariados', 44), mon('Golbat', 45)]),
 T('TRAINER_LYLE', 'TRAINER_HOLLOW_WOOD_LYLE', 'Hollow Wood', 'LYLE', 'Bug Catcher', 'Bug Catcher', 'Male', 'Suspicious',
   [mon('Venomoth', 44), mon('Shiinotic', 45)]),
 T('TRAINER_SHELLY_WEATHER_INSTITUTE', 'TRAINER_HOLLOW_WOOD_SCOUT', 'Hollow Wood (Covenant scout)', 'ASHA', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious',
   [mon('Houndoom', 45), mon('Trevenant', 45)]),
 T('TRAINER_MARK', 'TRAINER_CATACOMB_MARK', 'Catacombs', 'MARK', 'Pokemaniac', 'Pokemaniac', 'Male', 'Suspicious',
   [mon('Dusclops', 46), mon('Houndoom', 46)]),
 T('TRAINER_ZANDER', 'TRAINER_CATACOMB_ZANDER', 'Catacombs', 'ZANDER', 'Black Belt', 'Black Belt', 'Male', 'Intense',
   [mon('Annihilape', 46), mon('Sableye', 45)]),
 T('TRAINER_LEAH', 'TRAINER_CATACOMB_LEAH', 'Catacombs', 'LEAH', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious',
   [mon('Chandelure', 46), mon('Mismagius', 46)]),
 GYM('TRAINER_TAKAO', 'TRAINER_OLDQ_GYM_TAKAO', 'TAKAO', 'Pokemaniac', 'Pokemaniac', 'Male', [mon('Dusclops', 45, 15), mon('Golett', 44, 15)]),
 GYM('TRAINER_JOCELYN', 'TRAINER_OLDQ_GYM_JOCELYN', 'JOCELYN', 'Hex Maniac', 'Hex Maniac', 'Female', [mon('Polteageist', 46, 15)]),
 GYM('TRAINER_LAURA', 'TRAINER_OLDQ_GYM_LAURA', 'LAURA', 'Hex Maniac', 'Hex Maniac', 'Female', [mon('Drifblim', 45, 15), mon('Froslass', 45, 15)]),
 GYM('TRAINER_CRISTIAN', 'TRAINER_OLDQ_GYM_CRISTIAN', 'CRISTIAN', 'Pokemaniac', 'Pokemaniac', 'Male', [mon('Sableye', 45, 15), mon('Gourgeist', 46, 15)]),
 GYM('TRAINER_LILITH', 'TRAINER_OLDQ_GYM_LILITH', 'LILITH', 'Hex Maniac', 'Hex Maniac', 'Female', [mon('Mimikyu', 46, 15)]),
 GYM('TRAINER_BRENDEN', 'TRAINER_OLDQ_GYM_BRENDEN', 'BRENDEN', 'Gentleman', 'Gentleman', 'Male', [mon('Houndstone', 46, 15), mon('Jellicent', 46, 15)]),
 T('TRAINER_ARCHIE', 'TRAINER_FATHER_OSRIC_1', 'Old Quarter gym leader', 'OSRIC', 'Leader', 'Gentleman', 'Male', 'Male',
   [mon('Spiritomb', 46, 25, 'Leftovers', ('Foul Play', 'Shadow Sneak', 'Will-O-Wisp', 'Pain Split'), ('Ability: Infiltrator', 'Nature: Sassy')),
    mon('Cofagrigus', 47, 25, 'Sitrus Berry', ('Shadow Ball', 'Will-O-Wisp', 'Trick Room', 'Nasty Plot'), ('Ability: Mummy', 'Nature: Quiet')),
    mon('Runerigus', 47, 25, 'Leftovers', ('Shadow Claw', 'Earthquake', 'Rock Slide', 'Protect'), ('Ability: Wandering Spirit', 'Nature: Brave')),
    mon('Trevenant', 48, 25, 'Sitrus Berry', ('Horn Leech', 'Phantom Force', 'Will-O-Wisp', 'Trick Room'), ('Ability: Frisk', 'Nature: Brave')),
    mon('Dusknoir', 48, 25, 'Life Orb', ('Shadow Punch', 'Ice Punch', 'Earthquake', 'Trick Room'), ('Ability: Frisk', 'Nature: Brave')),
    mon('Golurk', 50, 31, 'Life Orb', ('Poltergeist', 'High Horsepower', 'Ice Punch', 'Shadow Punch'),
        ('Ability: No Guard', 'Nature: Brave', 'EVs: 252 HP / 252 Atk / 6 Def', 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 0 Spe'))],
   ai='Smart Trainer', extra=('Starting Status: Trick Room',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_FATHER_OSRIC_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_JUNO_AND_TAL_1             TRAINER_MAXIE_MOSSDEEP\n',
         '#define TRAINER_JUNO_AND_TAL_1             TRAINER_MAXIE_MOSSDEEP\n' +
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE))
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
road = [wm(43, 44, 'HAUNTER'), wm(43, 44, 'NOCTOWL'), wm(43, 45, 'PHANTUMP'), wm(43, 45, 'PUMPKABOO'),
        wm(44, 45, 'BANETTE'), wm(44, 45, 'MURKROW'), wm(44, 46, 'ARIADOS'), wm(44, 46, 'VENOMOTH'),
        wm(45, 46, 'SHIINOTIC'), wm(45, 46, 'GOLBAT'), wm(46, 46, 'DRIFBLIM'), wm(46, 47, 'MISMAGIUS')]
cat = [wm(44, 45, 'DUSKULL'), wm(44, 45, 'SHUPPET'), wm(44, 46, 'HAUNTER'), wm(44, 46, 'GOLETT'),
       wm(45, 46, 'YAMASK'), wm(45, 46, 'SINISTEA'), wm(45, 47, 'GREAVARD'), wm(45, 47, 'GOLBAT'),
       wm(46, 47, 'DUSCLOPS'), wm(46, 47, 'LAMPENT'), wm(47, 47, 'SABLEYE'), wm(47, 48, 'SPIRITOMB')]
new = [{'map': 'MAP_HOLLOW_ROAD', 'base_label': 'gHollowRoad', 'land_mons': {'encounter_rate': 20, 'mons': road}},
       {'map': 'MAP_HOLLOW_WOOD', 'base_label': 'gHollowWood', 'land_mons': {'encounter_rate': 20, 'mons': road}},
       {'map': 'MAP_CATACOMBS_B1F', 'base_label': 'gCatacombsB1F', 'land_mons': {'encounter_rate': 10, 'mons': cat}},
       {'map': 'MAP_CATACOMBS_B2F', 'base_label': 'gCatacombsB2F', 'land_mons': {'encounter_rate': 10, 'mons': cat}}]
names = {e['map'] for e in new}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names] + new
wj('src/data/wild_encounters.json', we)
print('ok')
