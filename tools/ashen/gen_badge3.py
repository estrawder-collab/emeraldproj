"""Ashen Requiem badge 3 chapter generator: Withered Walk (Route 117 layout) + Gardenshade (Verdanturf layout).
Run once from repo root after gen_badge2.py. Overwrites the generated maps' map.json files."""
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

# ---------------- Withered Walk (Route 117) ----------------
van = json.load(open('data/maps/Route117/map.json'))
keep = [o for o in van['object_events'] if o['graphics_id'] in ('OBJ_EVENT_GFX_BERRY_TREE', 'OBJ_EVENT_GFX_CUTTABLE_TREE', 'OBJ_EVENT_GFX_ITEM_BALL')]
for i, o in enumerate(keep):
    o = keep[i] = copy.deepcopy(o)
    kind = {'OBJ_EVENT_GFX_BERRY_TREE': 'BERRY', 'OBJ_EVENT_GFX_CUTTABLE_TREE': 'CUT_TREE', 'OBJ_EVENT_GFX_ITEM_BALL': 'ITEM'}[o['graphics_id']]
    o['local_id'] = 'LOCALID_WITHERED_%s_%d' % (kind, i)
W = 'WitheredWalk_EventScript_'
m = header('MAP_WITHERED_WALK', 'WitheredWalk', 'LAYOUT_ROUTE117', 'MUS_ROUTE119', 'MAPSEC_WITHERED_WALK',
           'WEATHER_SHADE', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_GARDENSHADE', 'offset': 0, 'direction': 'left'},
                  {'map': 'MAP_RUSTLINE', 'offset': 0, 'direction': 'right'}])
m.update({'object_events': [
    obj('LOCALID_WITHERED_DEREK', 'OBJ_EVENT_GFX_SCIENTIST_1', 17, 12, 'MOVEMENT_TYPE_FACE_UP', W + 'Derek', trainer=True, sight=4),
    obj('LOCALID_WITHERED_BRANDI', 'OBJ_EVENT_GFX_PICNICKER', 15, 4, 'MOVEMENT_TYPE_FACE_DOWN', W + 'Brandi', trainer=True, sight=4),
    obj('LOCALID_WITHERED_MELINA', 'OBJ_EVENT_GFX_RUNNING_TRIATHLETE_F', 16, 4, 'MOVEMENT_TYPE_WALK_RIGHT_AND_LEFT', W + 'Melina', rx=1, trainer=True, sight=4),
    obj('LOCALID_WITHERED_AISHA', 'OBJ_EVENT_GFX_GIRL_3', 21, 4, 'MOVEMENT_TYPE_FACE_LEFT', W + 'Aisha', trainer=True, sight=4),
    obj('LOCALID_WITHERED_GARDENER', 'OBJ_EVENT_GFX_WOMAN_1', 13, 13, 'MOVEMENT_TYPE_FACE_DOWN', W + 'Gardener'),
    obj('LOCALID_WITHERED_OLD_MAN', 'OBJ_EVENT_GFX_OLD_MAN', 47, 4, 'MOVEMENT_TYPE_FACE_DOWN', W + 'OldMan'),
    obj('LOCALID_WITHERED_GIRL', 'OBJ_EVENT_GFX_GIRL_2', 48, 10, 'MOVEMENT_TYPE_WANDER_AROUND', W + 'Girl', rx=1, ry=1)] + keep,
    'warp_events': [], 'coord_events': [],
    'bg_events': [sign(16, 6, W + 'WestSign'), sign(49, 12, W + 'EastSign'), sign(49, 5, W + 'DayCareSign'),
                  sign(51, 5, W + 'DayCareDoor')] + [b for b in van['bg_events'] if b['type'] == 'hidden_item']})
wj('data/maps/WitheredWalk/map.json', m)

# ---------------- Gardenshade (Verdanturf) ----------------
G = 'Gardenshade_EventScript_'
m = header('MAP_GARDENSHADE', 'Gardenshade', 'LAYOUT_VERDANTURF_TOWN', 'MUS_FALLARBOR', 'MAPSEC_GARDENSHADE',
           'WEATHER_SHADE', 'MAP_TYPE_TOWN', cycling=True, show=True,
           conns=[{'map': 'MAP_WITHERED_WALK', 'offset': 0, 'direction': 'right'}])
m.update({'object_events': [
    obj('LOCALID_GARDENSHADE_WREN', 'OBJ_EVENT_GFX_BOY_2', 15, 9, 'MOVEMENT_TYPE_FACE_LEFT', G + 'Wren', 'FLAG_HIDE_GARDEN_WREN'),
    obj('LOCALID_GARDENSHADE_CLARK', 'OBJ_EVENT_GFX_SCIENTIST_1', 12, 7, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Clark', trainer=True, sight=2),
    obj('LOCALID_GARDENSHADE_DAWSON', 'OBJ_EVENT_GFX_SCIENTIST_1', 6, 11, 'MOVEMENT_TYPE_FACE_UP', G + 'Dawson', trainer=True, sight=2),
    obj('LOCALID_GARDENSHADE_GARDENER', 'OBJ_EVENT_GFX_MAN_2', 4, 17, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', G + 'Gardener', rx=1),
    obj('LOCALID_GARDENSHADE_TWIN', 'OBJ_EVENT_GFX_TWIN', 9, 2, 'MOVEMENT_TYPE_FACE_LEFT', G + 'Twin'),
    obj('LOCALID_GARDENSHADE_OLD_WOMAN', 'OBJ_EVENT_GFX_OLD_WOMAN', 7, 6, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', G + 'OldWoman', rx=1)],
    'warp_events': [warp(3, 7, 'MAP_GARDENSHADE_GYM', 0), warp(12, 3, 'MAP_GARDENSHADE_MART', 0),
                    warp(16, 3, 'MAP_GARDENSHADE_CLINIC', 0), warp(10, 14, 'MAP_GARDENSHADE_LAB', 0)],
    'coord_events': [],
    'bg_events': [sign(14, 6, G + 'TownSign'), sign(7, 14, G + 'LabSign'), sign(1, 8, G + 'GymSign'),
                  sign(7, 3, G + 'TunnelSign'), sign(8, 1, G + 'TunnelBlocked'), sign(1, 14, G + 'BoardedDoor'),
                  sign(17, 15, G + 'BoardedDoor'),
                  sign(13, 3, 'Common_EventScript_ShowPokemartSign'), sign(14, 3, 'Common_EventScript_ShowPokemartSign'),
                  sign(17, 3, 'Common_EventScript_ShowPokemonCenterSign'), sign(18, 3, 'Common_EventScript_ShowPokemonCenterSign')]})
wj('data/maps/Gardenshade/map.json', m)

def interior(mid, name, layout, music, objs, warps, bgs=(), coords=()):
    h = header(mid, name, layout, music, 'MAPSEC_GARDENSHADE', 'WEATHER_NONE', 'MAP_TYPE_INDOOR')
    h.update({'object_events': objs, 'warp_events': warps, 'coord_events': list(coords), 'bg_events': list(bgs)})
    wj(f'data/maps/{name}/map.json', h)

interior('MAP_GARDENSHADE_CLINIC', 'Gardenshade_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER',
         [obj('LOCALID_GARDENSHADE_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Gardenshade_Clinic_EventScript_Nurse'),
          obj('LOCALID_GARDENSHADE_CLINIC_PATIENT', 'OBJ_EVENT_GFX_WOMAN_1', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Gardenshade_Clinic_EventScript_Patient')],
         [warp(7, 8, 'MAP_GARDENSHADE', 2), warp(6, 8, 'MAP_GARDENSHADE', 2)])
interior('MAP_GARDENSHADE_MART', 'Gardenshade_Mart', 'LAYOUT_MART', 'MUS_POKE_MART',
         [obj('LOCALID_GARDENSHADE_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Gardenshade_Mart_EventScript_Clerk'),
          obj('LOCALID_GARDENSHADE_MART_SHOPPER', 'OBJ_EVENT_GFX_POKEFAN_F', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'Gardenshade_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_GARDENSHADE', 1), warp(4, 7, 'MAP_GARDENSHADE', 1)])
interior('MAP_GARDENSHADE_LAB', 'Gardenshade_Lab', 'LAYOUT_VERDANTURF_TOWN_WANDAS_HOUSE', 'MUS_VERDANTURF',
         [obj('LOCALID_LAB_FERN', 'OBJ_EVENT_GFX_WOMAN_3', 7, 3, 'MOVEMENT_TYPE_FACE_DOWN', 'Gardenshade_Lab_EventScript_Fern', 'FLAG_HIDE_GARDEN_LAB_FERN'),
          obj('LOCALID_LAB_ASSISTANT', 'OBJ_EVENT_GFX_WOMAN_2', 2, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Gardenshade_Lab_EventScript_Assistant')],
         [warp(7, 7, 'MAP_GARDENSHADE', 3), warp(8, 7, 'MAP_GARDENSHADE', 3)],
         bgs=[sign(10, 1, 'Gardenshade_Lab_EventScript_SampleShelf'), sign(11, 1, 'Gardenshade_Lab_EventScript_SampleShelf')])
GY = 'Gardenshade_Gym_EventScript_'
interior('MAP_GARDENSHADE_GYM', 'Gardenshade_Gym', 'LAYOUT_FORTREE_CITY_GYM', 'MUS_GYM',
         [obj('LOCALID_GARDENSHADE_GYM_FERN', 'OBJ_EVENT_GFX_WOMAN_3', 15, 2, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Fern', 'FLAG_HIDE_GARDEN_GYM_FERN'),
          obj('LOCALID_GARDENSHADE_GYM_JARED', 'OBJ_EVENT_GFX_CAMPER', 4, 14, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Jared', trainer=True, sight=3),
          obj('LOCALID_GARDENSHADE_GYM_FLINT', 'OBJ_EVENT_GFX_CAMPER', 10, 10, 'MOVEMENT_TYPE_FACE_LEFT', GY + 'Flint', trainer=True, sight=2),
          obj('LOCALID_GARDENSHADE_GYM_ASHLEY', 'OBJ_EVENT_GFX_PICNICKER', 5, 17, 'MOVEMENT_TYPE_FACE_LEFT', GY + 'Ashley', trainer=True, sight=1),
          obj('LOCALID_GARDENSHADE_GYM_ROSA', 'OBJ_EVENT_GFX_LASS', 9, 8, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Rosa', trainer=True, sight=2),
          obj('LOCALID_GARDENSHADE_GYM_DARIUS', 'OBJ_EVENT_GFX_BUG_CATCHER', 1, 10, 'MOVEMENT_TYPE_FACE_UP', GY + 'Darius', trainer=True, sight=3),
          obj('LOCALID_GARDENSHADE_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 15, 21, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Guide')],
         [warp(15, 24, 'MAP_GARDENSHADE', 0), warp(16, 24, 'MAP_GARDENSHADE', 0)],
         bgs=[sign(14, 21, GY + 'Statue'), sign(17, 21, GY + 'Statue')])

# ---------------- Rustline: west checkpoint + connection ----------------
R = 'Rustline_EventScript_'
p = 'data/maps/Rustline/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'left'] + [{'map': 'MAP_WITHERED_WALK', 'offset': 0, 'direction': 'left'}]
d['object_events'] = [o for o in d['object_events'] if not o['local_id'].startswith(('LOCALID_RUSTLINE_WEST_', 'LOCALID_RUSTLINE_WREN_WEST'))] + [
    obj('LOCALID_RUSTLINE_WEST_GUARD_1', 'OBJ_EVENT_GFX_BLACK_BELT', 1, 7, 'MOVEMENT_TYPE_FACE_RIGHT', R + 'WestGuard', 'FLAG_HIDE_RUST_WEST_GUARDS'),
    obj('LOCALID_RUSTLINE_WEST_GUARD_2', 'OBJ_EVENT_GFX_BLACK_BELT', 1, 10, 'MOVEMENT_TYPE_FACE_RIGHT', R + 'WestGuard', 'FLAG_HIDE_RUST_WEST_GUARDS'),
    obj('LOCALID_RUSTLINE_WREN_WEST', 'OBJ_EVENT_GFX_BOY_2', 7, 8, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_RUST_WREN_WEST')]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != R + 'WestCheckpoint'] + \
    [coord(2, y, 'VAR_RUSTLINE_STATE', 0, R + 'WestCheckpoint') for y in (8, 9)]
wj(p, d)

# ---------------- groups, includes, sections, heal ----------------
NEW = ['WitheredWalk', 'Gardenshade', 'Gardenshade_Clinic', 'Gardenshade_Mart', 'Gardenshade_Lab', 'Gardenshade_Gym']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/Rustline_Gym/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_WITHERED_WALK', 'WITHERED WALK'), ('MAPSEC_GARDENSHADE', 'GARDENSHADE')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_GARDENSHADE_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_GARDENSHADE_CLINIC', 'map': 'MAP_GARDENSHADE', 'x': 16, 'y': 4,
                                 'respawn_map': 'MAP_GARDENSHADE_CLINIC', 'respawn_npc': 'LOCALID_GARDENSHADE_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags / vars ----------------
FLAGS = {0x39: ('FLAG_HIDE_RUST_WEST_GUARDS', 'Halcyon checkpoint on Rustline west road'),
         0x3A: ('FLAG_HIDE_GARDEN_WREN', 'Wren in Gardenshade (appears on arrival)'),
         0x3B: ('FLAG_HIDE_GARDEN_LAB_FERN', 'Fern in her lab (appears after badge 3)'),
         0x3C: ('FLAG_DEFEATED_GARDENSHADE_GYM', 'beat Fern Okonkwo'),
         0x3D: ('FLAG_RECEIVED_TM_BULLET_SEED_GARDEN', 'TM Bullet Seed from Fern'),
         0x3E: ('FLAG_RECEIVED_SOIL_REPORT', "Fern's soil report (radiation, not fire)"),
         0x3F: ('FLAG_HIDE_RUST_WREN_WEST', 'Wren for the Rustline checkpoint distraction'),
         0x40: ('FLAG_HIDE_GARDEN_GYM_FERN', 'Fern in her gym (leaves for the lab after the badge)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s\s+%s // Unused Flag' % ('0x%03X' % k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_RUSTLINE_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x409B(\s+)0x409B // Unused Var', r'#define VAR_RUSTLINE_STATE\1      0x409B // Ashen Requiem: 0 west checkpoint shut, 1 open', s)
    assert n == 1
wr('include/constants/vars.h', s)
ng = rd('src/new_game.c')
if 'FLAG_HIDE_GARDEN_WREN' not in ng:
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_WORKSHOP_WREN);\n',
         '    FlagSet(FLAG_HIDE_WORKSHOP_WREN);\n    FlagSet(FLAG_HIDE_GARDEN_WREN);\n    FlagSet(FLAG_HIDE_GARDEN_LAB_FERN);\n    FlagSet(FLAG_HIDE_RUST_WREN_WEST);\n')

# ---------------- rotating gates in Fern's gym ----------------
rg = rd('src/rotating_gate.c')
if 'MAP_GARDENSHADE_GYM' not in rg:
    edit('src/rotating_gate.c',
         '''    if (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_FORTREE_CITY_GYM) &&
        gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_FORTREE_CITY_GYM))
    {''',
         '''    if ((gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_FORTREE_CITY_GYM) &&
         gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_FORTREE_CITY_GYM))
     || (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_GARDENSHADE_GYM) && // Ashen Requiem: same layout
         gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_GARDENSHADE_GYM)))
    {''')

# ---------------- recycled trainers ----------------
RECYCLE = [
 ('TRAINER_DEREK', 'TRAINER_WITHERED_DEREK', 'Withered Walk', trainer('TRAINER_DEREK', 'DEREK', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
    [mon('Koffing', 20), mon('Grimer', 20), mon('Foongus', 21)])),
 ('TRAINER_BRANDI', 'TRAINER_WITHERED_BRANDI', 'Withered Walk', trainer('TRAINER_BRANDI', 'BRANDI', 'Picnicker', 'Picnicker', 'Female', 'Girl',
    [mon('Oddish', 19), mon('Budew', 20), mon('Skiploom', 20)])),
 ('TRAINER_MELINA', 'TRAINER_WITHERED_MELINA', 'Withered Walk', trainer('TRAINER_MELINA', 'MELINA', 'Triathlete', 'Running Triathlete F', 'Female', 'Girl',
    [mon('Ponyta', 21), mon('Doduo', 21)])),
 ('TRAINER_AISHA', 'TRAINER_WITHERED_AISHA', 'Withered Walk', trainer('TRAINER_AISHA', 'AISHA', 'Battle Girl', 'Battle Girl', 'Female', 'Intense',
    [mon('Makuhita', 20), mon('Mankey', 21)])),
 ('TRAINER_CLARK', 'TRAINER_GARDENSHADE_CLARK', 'Gardenshade', trainer('TRAINER_CLARK', 'CLARK', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
    [mon('Koffing', 21), mon('Trubbish', 21), mon('Magnemite', 22)])),
 ('TRAINER_DAWSON', 'TRAINER_GARDENSHADE_DAWSON', 'Gardenshade', trainer('TRAINER_DAWSON', 'DAWSON', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
    [mon('Grimer', 22), mon('Croagunk', 22)])),
 ('TRAINER_JARED', 'TRAINER_GARDENSHADE_GYM_JARED', 'Gardenshade gym', trainer('TRAINER_JARED', 'JARED', 'Camper', 'Camper', 'Male', 'Male',
    [mon('Nuzleaf', 23, 15), mon('Shroomish', 23, 15)])),
 ('TRAINER_FLINT', 'TRAINER_GARDENSHADE_GYM_FLINT', 'Gardenshade gym', trainer('TRAINER_FLINT', 'FLINT', 'Camper', 'Camper', 'Male', 'Male',
    [mon('Paras', 22, 15), mon('Seedot', 22, 15), mon('Cacnea', 23, 15)])),
 ('TRAINER_ASHLEY', 'TRAINER_GARDENSHADE_GYM_ASHLEY', 'Gardenshade gym', trainer('TRAINER_ASHLEY', 'ASHLEY', 'Picnicker', 'Picnicker', 'Female', 'Girl',
    [mon('Petilil', 23, 15), mon('Cottonee', 23, 15)])),
 ('TRAINER_EDWARDO', 'TRAINER_GARDENSHADE_GYM_ROSA', 'Gardenshade gym', trainer('TRAINER_EDWARDO', 'ROSA', 'Aroma Lady', 'Aroma Lady', 'Female', 'Female',
    [mon('Swadloon', 23, 15), mon('Ivysaur', 24, 15)])),
 ('TRAINER_DARIUS', 'TRAINER_GARDENSHADE_GYM_DARIUS', 'Gardenshade gym', trainer('TRAINER_DARIUS', 'DARIUS', 'Bug Maniac', 'Bug Maniac', 'Male', 'Suspicious',
    [mon('Paras', 23, 15), mon('Sewaddle', 22, 15), mon('Venonat', 24, 15)])),
 ('TRAINER_HUMBERTO', 'TRAINER_FERN_OKONKWO_1', 'Gardenshade gym leader', trainer('TRAINER_HUMBERTO', 'FERN', 'Leader', 'Leader Erika Frlg', 'Female', 'Female',
    [mon('Weepinbell', 24, 25, 'Oran Berry', ('Sleep Powder', 'Vine Whip', 'Acid', 'Wrap'), ('Nature: Adamant',)),
     mon('Gloom', 24, 25, 'Sitrus Berry', ('Mega Drain', 'Acid', 'Moonlight', 'Stun Spore'), ('Nature: Calm',)),
     mon('Ferroseed', 24, 25, 'Oran Berry', ('Pin Missile', 'Metal Claw', 'Leech Seed', 'Iron Defense'), ('Nature: Relaxed',)),
     mon('Breloom', 25, 25, 'Oran Berry', ('Mach Punch', 'Bullet Seed', 'Headbutt', 'Stun Spore'), ('Ability: Effect Spore', 'Nature: Jolly')),
     mon('Lilligant-Hisui', 26, 31, 'Miracle Seed', ('Magical Leaf', 'Double Kick', 'Sleep Powder', 'Mega Drain'),
         ('Ability: Leaf Guard', 'Nature: Jolly', 'EVs: 252 Atk / 6 HP / 252 Spe'))],
    ai='Smart Trainer', extra=('Starting Status: Grassy Terrain',))),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_FERN_OKONKWO_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_NADIA_KURZ_1               TRAINER_ANGELO\n',
         '#define TRAINER_NADIA_KURZ_1               TRAINER_ANGELO\n' +
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE))
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
entry = {'map': 'MAP_WITHERED_WALK', 'base_label': 'gWitheredWalk',
         'land_mons': {'encounter_rate': 20, 'mons': [
             wm(18, 19, 'ODDISH'), wm(18, 19, 'PARAS'), wm(18, 20, 'SEWADDLE'), wm(18, 20, 'SHROOMISH'),
             wm(19, 20, 'SEEDOT'), wm(19, 21, 'FOONGUS'), wm(19, 21, 'BUDEW'), wm(20, 21, 'COTTONEE'),
             wm(20, 21, 'VENONAT'), wm(20, 22, 'NINCADA'), wm(21, 22, 'PETILIL'), wm(22, 22, 'GLOOM')]},
         'water_mons': {'encounter_rate': 4, 'mons': [
             wm(15, 25, 'MARILL'), wm(15, 25, 'SURSKIT'), wm(20, 25, 'LOTAD'), wm(20, 25, 'LOMBRE'), wm(20, 25, 'AZUMARILL')]},
         'fishing_mons': {'encounter_rate': 30, 'mons': [
             wm(5, 10, 'MAGIKARP'), wm(5, 10, 'GOLDEEN'),
             wm(10, 20, 'GOLDEEN'), wm(10, 20, 'BARBOACH'), wm(10, 20, 'CORPHISH'),
             wm(20, 30, 'GOLDEEN'), wm(20, 30, 'CORPHISH'), wm(20, 30, 'BARBOACH'), wm(25, 30, 'SEAKING'), wm(25, 30, 'CRAWDAUNT')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_WITHERED_WALK'] + [entry]
wj('src/data/wild_encounters.json', we)
print('ok')
