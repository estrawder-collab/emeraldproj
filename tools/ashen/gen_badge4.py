"""Ashen Requiem badge 4 chapter generator: Glassfields (Route 111 layout), The Kiln (Lavaridge layout),
Furnace Tunnels (Fiery Path layout), Bram Holloway's gym (Lavaridge gym 1F/B1F).
Run once from repo root after gen_badge3.py. Overwrites the generated maps' map.json files."""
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

# ---------------- Glassfields (Route 111) ----------------
GF = 'Glassfields_EventScript_'
van = json.load(open('data/maps/Route111/map.json'))
m = header('MAP_GLASSFIELDS', 'Glassfields', 'LAYOUT_ROUTE111', 'MUS_ROUTE113', 'MAPSEC_GLASSFIELDS',
           'WEATHER_VOLCANIC_ASH', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_RUSTLINE', 'offset': 0, 'direction': 'down'},
                  {'map': 'MAP_THE_KILN', 'offset': 57, 'direction': 'left'}])
m['object_events'] = [
    obj('LOCALID_GLASS_CELINA', 'OBJ_EVENT_GFX_WOMAN_2', 20, 132, 'MOVEMENT_TYPE_FACE_RIGHT', GF + 'Celina', trainer=True, sight=5),
    obj('LOCALID_GLASS_BEAU', 'OBJ_EVENT_GFX_CAMPER', 21, 47, 'MOVEMENT_TYPE_FACE_LEFT', GF + 'Beau', trainer=True, sight=4),
    obj('LOCALID_GLASS_HEIDI', 'OBJ_EVENT_GFX_PICNICKER', 28, 51, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT', GF + 'Heidi', trainer=True, sight=3),
    obj('LOCALID_GLASS_BECKY', 'OBJ_EVENT_GFX_PICNICKER', 32, 66, 'MOVEMENT_TYPE_ROTATE_CLOCKWISE', GF + 'Becky', trainer=True, sight=3),
    obj('LOCALID_GLASS_BRYAN', 'OBJ_EVENT_GFX_HIKER', 29, 77, 'MOVEMENT_TYPE_FACE_LEFT_AND_RIGHT', GF + 'Bryan', trainer=True, sight=7),
    obj('LOCALID_GLASS_BRANDEN', 'OBJ_EVENT_GFX_SCIENTIST_1', 37, 77, 'MOVEMENT_TYPE_FACE_LEFT', GF + 'Branden', trainer=True, sight=7),
    obj('LOCALID_GLASS_SCAVENGER', 'OBJ_EVENT_GFX_MAN_3', 8, 91, 'MOVEMENT_TYPE_WANDER_AROUND', GF + 'Scavenger', rx=1, ry=1),
    obj('LOCALID_GLASS_TRUCKER', 'OBJ_EVENT_GFX_MAN_4', 20, 114, 'MOVEMENT_TYPE_WANDER_AROUND', GF + 'Trucker', rx=1, ry=1),
    obj('LOCALID_GLASS_HIKER', 'OBJ_EVENT_GFX_HIKER', 14, 56, 'MOVEMENT_TYPE_FACE_UP_AND_RIGHT', GF + 'Hiker'),
    obj('LOCALID_GLASS_GIRL', 'OBJ_EVENT_GFX_GIRL_1', 23, 8, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', GF + 'Girl', rx=1),
] + keep_objs(van, ('BERRY_TREE', 'ITEM_BALL', 'CUTTABLE_TREE'), 'LOCALID_GLASS')
m['warp_events'] = []
m['coord_events'] = []
m['bg_events'] = [sign(24, 126, GF + 'SouthSign'), sign(7, 66, GF + 'KilnSign'), sign(13, 6, GF + 'NorthSign'),
                  sign(16, 114, GF + 'BoardedHouseSign'), sign(13, 113, GF + 'BoardedDoor'), sign(31, 113, GF + 'SurveyStation'),
                  sign(24, 116, GF + 'SurveyStationSign'), sign(29, 87, GF + 'SealedRuins'), sign(19, 58, GF + 'CoolingStack'),
                  sign(26, 18, GF + 'BoardedDoor'), sign(25, 19, GF + 'RestStopSign'), sign(7, 84, GF + 'GlassTip')] + \
                 [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/Glassfields/map.json', m)

# ---------------- The Kiln (Lavaridge) ----------------
K = 'TheKiln_EventScript_'
m = header('MAP_THE_KILN', 'TheKiln', 'LAYOUT_LAVARIDGE_TOWN', 'MUS_MT_CHIMNEY', 'MAPSEC_THE_KILN',
           'WEATHER_SUNNY', 'MAP_TYPE_TOWN', cycling=True, show=True,
           conns=[{'map': 'MAP_GLASSFIELDS', 'offset': -57, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_KILN_SOAKER_1', 'OBJ_EVENT_GFX_HOT_SPRINGS_OLD_WOMAN', 4, 4, 'MOVEMENT_TYPE_FACE_DOWN_AND_RIGHT', K + 'Soaker1'),
    obj('LOCALID_KILN_SOAKER_2', 'OBJ_EVENT_GFX_HOT_SPRINGS_OLD_WOMAN', 5, 4, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT', K + 'Soaker2'),
    obj('LOCALID_KILN_WORKER', 'OBJ_EVENT_GFX_MAN_3', 8, 7, 'MOVEMENT_TYPE_FACE_DOWN', K + 'Worker'),
    obj('LOCALID_KILN_OLD_MAN', 'OBJ_EVENT_GFX_OLD_MAN', 5, 8, 'MOVEMENT_TYPE_FACE_DOWN', K + 'OldMan'),
    obj('LOCALID_KILN_KID', 'OBJ_EVENT_GFX_TWIN', 10, 13, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', K + 'Kid', ry=1),
    obj('LOCALID_KILN_OFFICER', 'OBJ_EVENT_GFX_SCIENTIST_1', 13, 16, 'MOVEMENT_TYPE_FACE_LEFT', K + 'Officer'),
    obj('LOCALID_KILN_WREN', 'OBJ_EVENT_GFX_BOY_2', 13, 11, 'MOVEMENT_TYPE_FACE_LEFT', K + 'Wren', 'FLAG_HIDE_KILN_WREN')]
m['warp_events'] = [warp(5, 15, 'MAP_THE_KILN_GYM_1F', 0), warp(12, 15, 'MAP_THE_KILN_WELLNESS_OFFICE', 0),
                    warp(15, 5, 'MAP_THE_KILN_MART', 0), warp(9, 6, 'MAP_THE_KILN_CLINIC', 0),
                    warp(16, 15, 'MAP_FURNACE_TUNNELS', 0)]
m['coord_events'] = [coord(16, 16, 'VAR_KILN_STATE', 1, K + 'FurnaceDoorGuard')]
m['bg_events'] = [sign(13, 8, K + 'TownSign'), sign(7, 15, K + 'GymSign'), sign(14, 16, K + 'OfficeSign'),
                  sign(17, 16, K + 'FurnaceSign'),
                  sign(16, 5, 'Common_EventScript_ShowPokemartSign'), sign(17, 5, 'Common_EventScript_ShowPokemartSign'),
                  sign(10, 6, 'Common_EventScript_ShowPokemonCenterSign'), sign(11, 6, 'Common_EventScript_ShowPokemonCenterSign')]
wj('data/maps/TheKiln/map.json', m)

def interior(mid, name, layout, music, mapsec, objs, warps, bgs=(), coords=(), weather='WEATHER_NONE', mtype='MAP_TYPE_INDOOR'):
    h = header(mid, name, layout, music, mapsec, weather, mtype)
    h.update({'object_events': objs, 'warp_events': warps, 'coord_events': list(coords), 'bg_events': list(bgs)})
    wj(f'data/maps/{name}/map.json', h)

KC = 'TheKiln_Clinic_EventScript_'
interior('MAP_THE_KILN_CLINIC', 'TheKiln_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_THE_KILN',
         [obj('LOCALID_KILN_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', KC + 'Nurse'),
          obj('LOCALID_KILN_CLINIC_PATIENT', 'OBJ_EVENT_GFX_MAN_3', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', KC + 'Patient'),
          obj('LOCALID_KILN_CLINIC_BRAM', 'OBJ_EVENT_GFX_HIKER', 5, 4, 'MOVEMENT_TYPE_FACE_LEFT', KC + 'Bram', 'FLAG_HIDE_KILN_CLINIC_BRAM'),
          obj('LOCALID_KILN_CLINIC_OFFICER', 'OBJ_EVENT_GFX_SCIENTIST_1', 4, 5, 'MOVEMENT_TYPE_FACE_UP', '0x0', 'FLAG_HIDE_KILN_CLINIC_OFFICER'),
          obj('LOCALID_KILN_CLINIC_WORKER', 'OBJ_EVENT_GFX_WOMAN_5', 12, 5, 'MOVEMENT_TYPE_FACE_LEFT', KC + 'Worker')],
         [warp(7, 8, 'MAP_THE_KILN', 3), warp(6, 8, 'MAP_THE_KILN', 3)])
interior('MAP_THE_KILN_MART', 'TheKiln_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_THE_KILN',
         [obj('LOCALID_KILN_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'TheKiln_Mart_EventScript_Clerk'),
          obj('LOCALID_KILN_MART_SHOPPER', 'OBJ_EVENT_GFX_EXPERT_M', 4, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'TheKiln_Mart_EventScript_Shopper')],
         [warp(3, 7, 'MAP_THE_KILN', 2), warp(4, 7, 'MAP_THE_KILN', 2)])
KW = 'TheKiln_WellnessOffice_EventScript_'
interior('MAP_THE_KILN_WELLNESS_OFFICE', 'TheKiln_WellnessOffice', 'LAYOUT_LAVARIDGE_TOWN_HERB_SHOP', 'MUS_RG_SILPH', 'MAPSEC_THE_KILN',
         [obj('LOCALID_WELLNESS_CLERK', 'OBJ_EVENT_GFX_WOMAN_2', 3, 2, 'MOVEMENT_TYPE_FACE_DOWN', KW + 'Clerk'),
          obj('LOCALID_WELLNESS_SIGNED', 'OBJ_EVENT_GFX_OLD_MAN', 7, 5, 'MOVEMENT_TYPE_LOOK_AROUND', KW + 'Signed'),
          obj('LOCALID_WELLNESS_UNSIGNED', 'OBJ_EVENT_GFX_EXPERT_M', 9, 3, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', KW + 'Unsigned', rx=1)],
         [warp(3, 7, 'MAP_THE_KILN', 1), warp(4, 7, 'MAP_THE_KILN', 1)])

# ---------------- Furnace Tunnels (Fiery Path) ----------------
FT = 'FurnaceTunnels_EventScript_'
van = json.load(open('data/maps/FieryPath/map.json'))
objs = [
    obj('LOCALID_FURNACE_CREW_1', 'OBJ_EVENT_GFX_SCIENTIST_1', 26, 30, 'MOVEMENT_TYPE_FACE_RIGHT', FT + 'Crew1', trainer=True, sight=1),
    obj('LOCALID_FURNACE_CREW_2', 'OBJ_EVENT_GFX_SCIENTIST_1', 22, 22, 'MOVEMENT_TYPE_FACE_RIGHT', FT + 'Crew2', trainer=True, sight=3),
    obj('LOCALID_FURNACE_GUARD', 'OBJ_EVENT_GFX_BLACK_BELT', 19, 12, 'MOVEMENT_TYPE_FACE_RIGHT', FT + 'Guard', trainer=True, sight=1),
    obj('LOCALID_FURNACE_VOSS', 'OBJ_EVENT_GFX_SCIENTIST_1', 25, 3, 'MOVEMENT_TYPE_FACE_LEFT', FT + 'Voss', 'FLAG_HIDE_FURNACE_VOSS', trainer=True, sight=4),
    item('LOCALID_FURNACE_ITEM_FIRE_STONE', 20, 8, 'ITEM_FIRE_STONE', 'FLAG_ITEM_FIERY_PATH_FIRE_STONE'),
] + keep_objs(van, ('PUSHABLE_BOULDER',), 'LOCALID_FURNACE')
interior('MAP_FURNACE_TUNNELS', 'FurnaceTunnels', 'LAYOUT_FIERY_PATH', 'MUS_MT_CHIMNEY', 'MAPSEC_FURNACE_TUNNELS', objs,
         [warp(26, 36, 'MAP_THE_KILN', 4)], bgs=[sign(26, 3, FT + 'CollapsedShaft'), sign(29, 33, FT + 'WarningSign', 'BG_EVENT_PLAYER_FACING_ANY')],
         mtype='MAP_TYPE_UNDERGROUND')

# ---------------- Bram's gym (Lavaridge gym 1F / B1F) ----------------
GY = 'TheKiln_Gym_EventScript_'
def gym_floor(vname, name, mid, other, trainers, extra):
    v = json.load(open(f'data/maps/{vname}/map.json'))
    objs = []
    for o in v['object_events']:
        lid = o.get('local_id', '')
        key = lid.replace('LOCALID_', '')
        if key in trainers:
            o = copy.deepcopy(o); o['local_id'] = 'LOCALID_KILN_GYM_' + key; o['script'] = GY + key.title()
            objs.append(o)
    objs += extra
    warps = [dict(w, dest_map=('MAP_THE_KILN' if w['dest_map'] == 'MAP_LAVARIDGE_TOWN' else other)) for w in v['warp_events']]
    for w in warps:
        if w['dest_map'] == 'MAP_THE_KILN': w['dest_warp_id'] = '0'
    bgs = [dict(b, script=GY + 'Statue') for b in v['bg_events']]
    h = header(mid, name, v['layout'], 'MUS_GYM', 'MAPSEC_THE_KILN', 'WEATHER_DROUGHT', 'MAP_TYPE_INDOOR')
    h.update({'object_events': objs, 'warp_events': warps, 'coord_events': [], 'bg_events': bgs})
    wj(f'data/maps/{name}/map.json', h)
gym_floor('LavaridgeTown_Gym_1F', 'TheKiln_Gym_1F', 'MAP_THE_KILN_GYM_1F', 'MAP_THE_KILN_GYM_B1F', ('COLE', 'GERALD', 'AXLE', 'DANIELLE'),
          [obj('LOCALID_KILN_GYM_BRAM', 'OBJ_EVENT_GFX_HIKER', 13, 9, 'MOVEMENT_TYPE_FACE_DOWN', GY + 'Bram', 'FLAG_HIDE_KILN_GYM_BRAM'),
           obj('LOCALID_KILN_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 12, 16, 'MOVEMENT_TYPE_FACE_RIGHT', GY + 'Guide')])
gym_floor('LavaridgeTown_Gym_B1F', 'TheKiln_Gym_B1F', 'MAP_THE_KILN_GYM_B1F', 'MAP_THE_KILN_GYM_1F', ('JACE', 'KEEGAN', 'JEFF', 'ELI'), [])

# ---------------- Rustline: north connection + gate trigger ----------------
R = 'Rustline_EventScript_'
p = 'data/maps/Rustline/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'up'] + [{'map': 'MAP_GLASSFIELDS', 'offset': 0, 'direction': 'up'}]
d['object_events'] = [o for o in d['object_events'] if o['local_id'] != 'LOCALID_RUSTLINE_BRAM'] + [
    obj('LOCALID_RUSTLINE_BRAM', 'OBJ_EVENT_GFX_HIKER', 16, 0, 'MOVEMENT_TYPE_FACE_DOWN', '0x0', 'FLAG_HIDE_RUST_BRAM')]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != R + 'NorthGate'] + \
    [coord(x, 2, 'VAR_KILN_STATE', 0, R + 'NorthGate') for x in range(13, 20)]
wj(p, d)

# ---------------- groups, includes, sections, heal ----------------
NEW = ['Glassfields', 'TheKiln', 'TheKiln_Clinic', 'TheKiln_Mart', 'TheKiln_WellnessOffice', 'FurnaceTunnels',
       'TheKiln_Gym_1F', 'TheKiln_Gym_B1F']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/Gardenshade_Gym/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_GLASSFIELDS', 'GLASSFIELDS'), ('MAPSEC_THE_KILN', 'THE KILN'), ('MAPSEC_FURNACE_TUNNELS', 'FURNACE TUNNELS')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_THE_KILN_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_THE_KILN_CLINIC', 'map': 'MAP_THE_KILN', 'x': 9, 'y': 7,
                                 'respawn_map': 'MAP_THE_KILN_CLINIC', 'respawn_npc': 'LOCALID_KILN_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags / vars ----------------
FLAGS = {0x41: ('FLAG_HIDE_RUST_BRAM', 'Bram at the Rustline north gate (appears for the gate scene)'),
         0x42: ('FLAG_HIDE_KILN_WREN', 'Wren in The Kiln (appears once the north gate opens)'),
         0x43: ('FLAG_HIDE_KILN_CLINIC_BRAM', 'Bram in the Kiln clinic (leaves once the manifest is found)'),
         0x44: ('FLAG_HIDE_KILN_CLINIC_OFFICER', 'Halcyon wellness officer in the Kiln clinic scene'),
         0x45: ('FLAG_HIDE_KILN_GYM_BRAM', 'Bram in his gym (appears once the manifest is found)'),
         0x46: ('FLAG_RECEIVED_BURN_MANIFEST', "Voss's burn manifest from the Furnace Tunnels"),
         0x47: ('FLAG_DEFEATED_KILN_GYM', 'beat Bram Holloway'),
         0x48: ('FLAG_HIDE_FURNACE_VOSS', 'Voss in the Furnace Tunnels (flees after his defeat)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s\s+%s // Unused Flag' % ('0x%03X' % k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_KILN_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x409D(\s+)0x409D // Unused Var', r'#define VAR_KILN_STATE\1    0x409D // Ashen Requiem: 0 north gate shut, 1 gate open, 2 furnace door open', s)
    assert n == 1
wr('include/constants/vars.h', s)
if 'FLAG_HIDE_RUST_BRAM' not in rd('src/new_game.c'):
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_RUST_WREN_WEST);\n',
         '    FlagSet(FLAG_HIDE_RUST_WREN_WEST);\n    FlagSet(FLAG_HIDE_RUST_BRAM);\n    FlagSet(FLAG_HIDE_KILN_WREN);\n'
         '    FlagSet(FLAG_HIDE_KILN_GYM_BRAM);\n')

# ---------------- withered tint on the new outdoor maps ----------------
fm = rd('src/fieldmap.c')
if 'case MAP_GLASSFIELDS:' not in fm:
    edit('src/fieldmap.c', '    case MAP_GARDENSHADE:\n', '    case MAP_GARDENSHADE:\n    case MAP_GLASSFIELDS:\n    case MAP_THE_KILN:\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
RECYCLE = [
 T('TRAINER_CELINA', 'TRAINER_GLASS_CELINA', 'Glassfields', 'CELINA', 'Ruin Maniac', 'Ruin Maniac', 'Female', 'Hiker',
   [mon('Sandshrew', 26), mon('Nosepass', 27)]),
 T('TRAINER_BEAU', 'TRAINER_GLASS_BEAU', 'Glassfields', 'BEAU', 'Camper', 'Camper', 'Male', 'Male',
   [mon('Baltoy', 27), mon('Roggenrola', 27), mon('Drilbur', 28)]),
 T('TRAINER_HEIDI', 'TRAINER_GLASS_HEIDI', 'Glassfields', 'HEIDI', 'Picnicker', 'Picnicker', 'Female', 'Girl',
   [mon('Cacnea', 27), mon('Maractus', 28)]),
 T('TRAINER_BECKY', 'TRAINER_GLASS_BECKY', 'Glassfields', 'BECKY', 'Picnicker', 'Picnicker', 'Female', 'Girl',
   [mon('Trapinch', 27), mon('Hippopotas', 28)]),
 T('TRAINER_BRYAN', 'TRAINER_GLASS_BRYAN', 'Glassfields', 'BRYAN', 'Hiker', 'Hiker', 'Male', 'Hiker',
   [mon('Graveler', 28), mon('Onix', 28), mon('Sandile', 28)]),
 T('TRAINER_BRANDEN', 'TRAINER_GLASS_BRANDEN', 'Glassfields', 'BRANDEN', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
   [mon('Magnemite', 28), mon('Baltoy', 28), mon('Bronzor', 29)]),
 T('TRAINER_GRUNT_MT_CHIMNEY_1', 'TRAINER_FURNACE_CREW_1', 'Furnace Tunnels', 'CALLAN', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
   [mon('Koffing', 27), mon('Magnemite', 27), mon('Grimer', 28)]),
 T('TRAINER_GRUNT_JAGGED_PASS', 'TRAINER_FURNACE_CREW_2', 'Furnace Tunnels', 'MIREN', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
   [mon('Slugma', 27), mon('Electrike', 28), mon('Porygon', 28)]),
 T('TRAINER_GRUNT_MT_CHIMNEY_2', 'TRAINER_FURNACE_GUARD', 'Furnace Tunnels', 'HOLT', 'Black Belt', 'Black Belt', 'Male', 'Intense',
   [mon('Machoke', 28), mon('Pawniard', 28)]),
 T('TRAINER_TABITHA_MT_CHIMNEY', 'TRAINER_FURNACE_VOSS', 'Furnace Tunnels boss (Voss again)', 'VOSS', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
   [mon('Bronzor', 28, 20, 'Oran Berry', ('Confusion', 'Iron Defense', 'Hypnosis', 'Extrasensory')),
    mon('Magneton', 29, 20, 'Oran Berry', ('Spark', 'Flash Cannon', 'Thunder Wave', 'Supersonic')),
    mon('Metang', 30, 20, 'Sitrus Berry', ('Metal Claw', 'Zen Headbutt', 'Bullet Punch', 'Scary Face'))], ai='Smart Trainer'),
 T('TRAINER_COLE', 'TRAINER_KILN_GYM_COLE', 'Kiln gym', 'COLE', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Slugma', 28, 15), mon('Growlithe', 29, 15)]),
 T('TRAINER_GERALD', 'TRAINER_KILN_GYM_GERALD', 'Kiln gym', 'GERALD', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Numel', 29, 15), mon('Vulpix', 29, 15)]),
 T('TRAINER_AXLE', 'TRAINER_KILN_GYM_AXLE', 'Kiln gym', 'AXLE', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Ponyta', 29, 15), mon('Darumaka', 29, 15)]),
 T('TRAINER_DANIELLE', 'TRAINER_KILN_GYM_DANIELLE', 'Kiln gym', 'DANIELLE', 'Battle Girl', 'Battle Girl', 'Female', 'Intense',
   [mon('Litleo', 29, 15), mon('Fletchinder', 30, 15)]),
 T('TRAINER_JACE', 'TRAINER_KILN_GYM_JACE', 'Kiln gym', 'JACE', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Growlithe', 29, 15), mon('Salandit', 29, 15)]),
 T('TRAINER_KEEGAN', 'TRAINER_KILN_GYM_KEEGAN', 'Kiln gym', 'KEEGAN', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Magby', 29, 15), mon('Houndour', 29, 15)]),
 T('TRAINER_JEFF', 'TRAINER_KILN_GYM_JEFF', 'Kiln gym', 'JEFF', 'Kindler', 'Kindler', 'Male', 'Hiker',
   [mon('Slugma', 29, 15), mon('Numel', 30, 15)]),
 T('TRAINER_ELI', 'TRAINER_KILN_GYM_ELI', 'Kiln gym', 'ELI', 'Hiker', 'Hiker', 'Male', 'Hiker',
   [mon('Rolycoly', 29, 15), mon('Carkol', 30, 15)]),
 T('TRAINER_MAXIE_MT_CHIMNEY', 'TRAINER_BRAM_HOLLOWAY_1', 'Kiln gym leader', 'BRAM', 'Leader', 'Elite Four Bruno Frlg', 'Male', 'Male',
   [mon('Magcargo', 30, 25, 'Leftovers', ('Lava Plume', 'Ancient Power', 'Recover', 'Amnesia'), ('Ability: Flame Body', 'Nature: Bold')),
    mon('Carkol', 30, 25, 'Charcoal', ('Flame Charge', 'Ancient Power', 'Rapid Spin', 'Smokescreen'), ('Ability: Steam Engine', 'Nature: Adamant')),
    mon('Centiskorch', 31, 25, 'Quick Claw', ('Fire Lash', 'Bug Bite', 'Coil', 'Crunch'), ('Ability: Flash Fire', 'Nature: Adamant')),
    mon('Houndoom', 31, 25, 'Black Glasses', ('Flamethrower', 'Crunch', 'Will-O-Wisp', 'Roar'), ('Ability: Flash Fire', 'Nature: Timid')),
    mon('Turtonator', 31, 25, 'White Herb', ('Flamethrower', 'Dragon Pulse', 'Shell Smash', 'Protect'), ('Ability: Shell Armor', 'Nature: Modest')),
    mon('Torkoal', 32, 31, 'Charcoal', ('Lava Plume', 'Body Press', 'Yawn', 'Protect'),
        ('Ability: Drought', 'Nature: Bold', 'EVs: 252 HP / 252 Def / 6 SpA'))],
   ai='Smart Trainer'),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_BRAM_HOLLOWAY_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FERN_OKONKWO_1             TRAINER_HUMBERTO\n',
         '#define TRAINER_FERN_OKONKWO_1             TRAINER_HUMBERTO\n' +
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE))
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
glass = {'map': 'MAP_GLASSFIELDS', 'base_label': 'gGlassfields',
         'land_mons': {'encounter_rate': 20, 'mons': [
             wm(25, 26, 'SANDSHREW'), wm(25, 26, 'TRAPINCH'), wm(25, 27, 'BALTOY'), wm(25, 27, 'CACNEA'),
             wm(26, 27, 'ROGGENROLA'), wm(26, 27, 'DRILBUR'), wm(26, 28, 'SANDILE'), wm(26, 28, 'HIPPOPOTAS'),
             wm(27, 28, 'ROLYCOLY'), wm(27, 28, 'NOSEPASS'), wm(28, 29, 'SIZZLIPEDE'), wm(29, 29, 'LARVESTA')]},
         'rock_smash_mons': {'encounter_rate': 20, 'mons': [
             wm(25, 30, 'GEODUDE'), wm(25, 30, 'ROGGENROLA'), wm(25, 30, 'DWEBBLE'), wm(28, 30, 'GRAVELER'), wm(28, 30, 'BOLDORE')]}}
furnace = {'map': 'MAP_FURNACE_TUNNELS', 'base_label': 'gFurnaceTunnels',
           'land_mons': {'encounter_rate': 10, 'mons': [
               wm(26, 27, 'SLUGMA'), wm(26, 27, 'NUMEL'), wm(26, 28, 'KOFFING'), wm(26, 28, 'GRIMER'),
               wm(27, 28, 'MAGNEMITE'), wm(27, 28, 'TORKOAL'), wm(27, 29, 'HEATMOR'), wm(27, 29, 'DURANT'),
               wm(28, 29, 'MAGBY'), wm(28, 29, 'ROLYCOLY'), wm(29, 29, 'KLINK'), wm(29, 30, 'TRUBBISH')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in ('MAP_GLASSFIELDS', 'MAP_FURNACE_TUNNELS')] + [glass, furnace]
wj('src/data/wild_encounters.json', we)
print('ok')
