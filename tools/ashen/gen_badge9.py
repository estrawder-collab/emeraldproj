"""Ashen Requiem badge 9 chapter generator: Spire Road (Route 120 layout), the Halcyon Spire district (Lilycove layout),
the Spire itself (Lilycove Department Store 1F-5F + rooftop: the infiltration dungeon) and Mara Thane's rooftop battle.
Run once from repo root after gen_badge8.py. Overwrites the generated maps' map.json files."""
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


# ---------------- Skyway: east road (open from badge 8) ----------------
p = 'data/maps/Skyway/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['direction'] != 'right'] + [{'map': 'MAP_SPIRE_ROAD', 'offset': 0, 'direction': 'right'}]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != 'Skyway_EventScript_EastRoadClosed'] + \
    [coord(39, y, 'VAR_ASHEN_STORY', v, 'Skyway_EventScript_EastRoadClosed') for v in (27, 28, 29) for y in (7, 8, 9, 10)]
wj(p, d)

# ---------------- Spire Road (Route 120) ----------------
SR = 'SpireRoad_EventScript_'
van = json.load(open('data/maps/Route120/map.json'))
m = header('MAP_SPIRE_ROAD', 'SpireRoad', 'LAYOUT_ROUTE120', 'MUS_ROUTE120', 'MAPSEC_SPIRE_ROAD',
           'WEATHER_SHADE', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_SKYWAY', 'offset': 0, 'direction': 'left'},
                  {'map': 'MAP_HALCYON_SPIRE', 'offset': 40, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_SPIRE_ROAD_KIRA', 'OBJ_EVENT_GFX_BLACK_BELT', 16, 6, 'MOVEMENT_TYPE_ROTATE_COUNTERCLOCKWISE', SR + 'Kira', trainer=True, sight=4),
    obj('LOCALID_SPIRE_ROAD_ROOK', 'OBJ_EVENT_GFX_MAN_5', 32, 14, 'MOVEMENT_TYPE_FACE_RIGHT', SR + 'Rook', trainer=True, sight=3),
    obj('LOCALID_SPIRE_ROAD_HAYATE', 'OBJ_EVENT_GFX_NINJA_BOY', 19, 28, 'MOVEMENT_TYPE_TREE_DISGUISE', SR + 'Hayate', trainer=True, sight=3),
    obj('LOCALID_SPIRE_ROAD_ELISE', 'OBJ_EVENT_GFX_WOMAN_5', 31, 37, 'MOVEMENT_TYPE_FACE_UP_AND_LEFT', SR + 'Elise', trainer=True, sight=4),
    obj('LOCALID_SPIRE_ROAD_BRANDT', 'OBJ_EVENT_GFX_BLACK_BELT', 14, 34, 'MOVEMENT_TYPE_FACE_RIGHT', SR + 'Brandt', trainer=True, sight=3),
    obj('LOCALID_SPIRE_ROAD_HOLM', 'OBJ_EVENT_GFX_EXPERT_M', 27, 51, 'MOVEMENT_TYPE_FACE_LEFT', SR + 'Holm', trainer=True, sight=6),
    obj('LOCALID_SPIRE_ROAD_PILGRIM', 'OBJ_EVENT_GFX_OLD_WOMAN', 35, 6, 'MOVEMENT_TYPE_LOOK_AROUND', SR + 'Pilgrim'),
    obj('LOCALID_SPIRE_ROAD_SURVEYOR', 'OBJ_EVENT_GFX_SCIENTIST_1', 20, 55, 'MOVEMENT_TYPE_WANDER_AROUND', SR + 'Surveyor', rx=1, ry=1),
] + keep_objs(van, ('BERRY_TREE', 'ITEM_BALL', 'CUTTABLE_TREE'), 'LOCALID_SPIRE_ROAD')
m['object_events'] = [o for o in m['object_events'] if not (o['x'] == 20 and o['y'] == 55 and o['graphics_id'] == 'OBJ_EVENT_GFX_ITEM_BALL')]
m['warp_events'] = []
m['coord_events'] = []
m['bg_events'] = [sign(27, 3, SR + 'WestSign'), sign(7, 55, SR + 'SealedTomb')] + [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/SpireRoad/map.json', m)

# ---------------- Halcyon Spire district (Lilycove City) ----------------
HS = 'HalcyonSpire_EventScript_'
van = json.load(open('data/maps/LilycoveCity/map.json'))
m = header('MAP_HALCYON_SPIRE', 'HalcyonSpire', 'LAYOUT_LILYCOVE_CITY', 'MUS_LILYCOVE', 'MAPSEC_HALCYON_SPIRE',
           'WEATHER_SUNNY', 'MAP_TYPE_CITY', show=True,
           conns=[{'map': 'MAP_SPIRE_ROAD', 'offset': -40, 'direction': 'left'}])
m['object_events'] = [
    obj('LOCALID_SPIRE_WREN', 'OBJ_EVENT_GFX_BOY_2', 4, 16, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_SPIRE_WREN'),
    obj('LOCALID_SPIRE_CITY_GUARD_1', 'OBJ_EVENT_GFX_BLACK_BELT', 26, 8, 'MOVEMENT_TYPE_FACE_DOWN', HS + 'DoorGuard'),
    obj('LOCALID_SPIRE_CITY_GUARD_2', 'OBJ_EVENT_GFX_BLACK_BELT', 43, 18, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', HS + 'Patrol', rx=2),
    obj('LOCALID_SPIRE_CITY_RICH_BOY', 'OBJ_EVENT_GFX_RICH_BOY', 21, 15, 'MOVEMENT_TYPE_WANDER_AROUND', HS + 'RichBoy', rx=1, ry=1),
    obj('LOCALID_SPIRE_CITY_GIRL', 'OBJ_EVENT_GFX_GIRL_1', 15, 18, 'MOVEMENT_TYPE_WANDER_AROUND', HS + 'Girl', rx=1, ry=1),
    obj('LOCALID_SPIRE_CITY_MAN', 'OBJ_EVENT_GFX_MAN_1', 28, 28, 'MOVEMENT_TYPE_LOOK_AROUND', HS + 'Man'),
    elev(obj('LOCALID_SPIRE_CITY_JOGGER', 'OBJ_EVENT_GFX_MAN_2', 16, 9, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', HS + 'Jogger', rx=1), 5),
    obj('LOCALID_SPIRE_CITY_WOMAN', 'OBJ_EVENT_GFX_WOMAN_2', 35, 27, 'MOVEMENT_TYPE_WANDER_AROUND', HS + 'Woman', rx=1, ry=1),
    elev(obj('LOCALID_SPIRE_CITY_OLD_COUPLE_M', 'OBJ_EVENT_GFX_EXPERT_M', 35, 37, 'MOVEMENT_TYPE_FACE_DOWN', HS + 'OldCoupleM'), 5),
    elev(obj('LOCALID_SPIRE_CITY_OLD_COUPLE_F', 'OBJ_EVENT_GFX_EXPERT_F', 34, 37, 'MOVEMENT_TYPE_FACE_DOWN', HS + 'OldCoupleF'), 5),
    obj('LOCALID_SPIRE_CITY_PAINTER', 'OBJ_EVENT_GFX_EXPERT_M', 50, 21, 'MOVEMENT_TYPE_FACE_UP', HS + 'Painter'),
    elev(obj('LOCALID_SPIRE_CITY_GENTLEMAN', 'OBJ_EVENT_GFX_GENTLEMAN', 50, 7, 'MOVEMENT_TYPE_WANDER_AROUND', HS + 'Gentleman', rx=1, ry=1), 5),
    obj('LOCALID_SPIRE_CITY_KID', 'OBJ_EVENT_GFX_SCHOOL_KID_M', 16, 23, 'MOVEMENT_TYPE_FACE_RIGHT', HS + 'Kid'),
    obj('LOCALID_SPIRE_CITY_DOCKER', 'OBJ_EVENT_GFX_SAILOR', 16, 34, 'MOVEMENT_TYPE_FACE_DOWN', HS + 'Docker'),
    obj('LOCALID_SPIRE_CITY_WORKER', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 32, 20, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', HS + 'Worker', ry=1),
] + [dict(o, local_id='LOCALID_SPIRE_CITY_ITEM_%d' % i) for i, o in enumerate(van['object_events']) if o['graphics_id'] == 'OBJ_EVENT_GFX_ITEM_BALL']
m['warp_events'] = [warp(27, 6, 'MAP_HALCYON_SPIRE_1F', 0), warp(24, 14, 'MAP_HALCYON_SPIRE_CLINIC', 0),
                    warp(23, 24, 'MAP_HALCYON_SPIRE_MART', 0), warp(11, 5, 'MAP_HALCYON_SPIRE_MUSEUM', 0),
                    warp(12, 5, 'MAP_HALCYON_SPIRE_MUSEUM', 1)]
m['coord_events'] = [coord(1, y, 'VAR_ASHEN_STORY', 30, HS + 'ArrivalScene') for y in (15, 16, 17)]
LOCKED = HS + 'LockedDoor'
m['bg_events'] = [sign(6, 15, HS + 'CitySign', 'BG_EVENT_PLAYER_FACING_ANY'), sign(29, 7, HS + 'SpireSign', 'BG_EVENT_PLAYER_FACING_ANY'),
                  sign(19, 7, HS + 'MuseumSign', 'BG_EVENT_PLAYER_FACING_ANY'), sign(29, 24, HS + 'MartSign', 'BG_EVENT_PLAYER_FACING_ANY'),
                  sign(25, 14, 'Common_EventScript_ShowPokemonCenterSign'), sign(26, 14, 'Common_EventScript_ShowPokemonCenterSign'),
                  sign(35, 24, HS + 'HotelSign', 'BG_EVENT_PLAYER_FACING_ANY'), sign(6, 30, HS + 'HarborSign', 'BG_EVENT_PLAYER_FACING_ANY'),
                  sign(36, 14, HS + 'ClubSign', 'BG_EVENT_PLAYER_FACING_ANY'), sign(34, 6, HS + 'OfficeSign', 'BG_EVENT_PLAYER_FACING_ANY')] + \
                 [sign(x, y, LOCKED) for x, y in ((37, 24), (39, 14), (36, 6), (42, 6), (55, 15), (11, 22), (12, 14), (12, 32))] + \
                 [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/HalcyonSpire/map.json', m)

interior('MAP_HALCYON_SPIRE_CLINIC', 'HalcyonSpire_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'HalcyonSpire_Clinic_EventScript_Nurse'),
          obj('LOCALID_SPIRE_CLINIC_PATIENT', 'OBJ_EVENT_GFX_POKEFAN_M', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'HalcyonSpire_Clinic_EventScript_Patient'),
          obj('LOCALID_SPIRE_CLINIC_NURSE_AIDE', 'OBJ_EVENT_GFX_WOMAN_3', 10, 6, 'MOVEMENT_TYPE_WANDER_AROUND', 'HalcyonSpire_Clinic_EventScript_Aide', rx=1, ry=1)],
         [warp(7, 8, 'MAP_HALCYON_SPIRE', 1), warp(6, 8, 'MAP_HALCYON_SPIRE', 1)])
interior('MAP_HALCYON_SPIRE_MART', 'HalcyonSpire_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'HalcyonSpire_Mart_EventScript_Clerk'),
          obj('LOCALID_SPIRE_MART_SHOPPER', 'OBJ_EVENT_GFX_LASS', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'HalcyonSpire_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_HALCYON_SPIRE', 2), warp(4, 7, 'MAP_HALCYON_SPIRE', 2)])
MU = 'HalcyonSpire_Museum_EventScript_'
interior('MAP_HALCYON_SPIRE_MUSEUM', 'HalcyonSpire_Museum', 'LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_1F', 'MUS_LILYCOVE_MUSEUM', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_MUSEUM_GUIDE', 'OBJ_EVENT_GFX_BEAUTY', 5, 12, 'MOVEMENT_TYPE_FACE_RIGHT', MU + 'Guide'),
          obj('LOCALID_SPIRE_MUSEUM_CURATOR', 'OBJ_EVENT_GFX_GENTLEMAN', 16, 2, 'MOVEMENT_TYPE_FACE_DOWN', MU + 'Curator'),
          obj('LOCALID_SPIRE_MUSEUM_KID', 'OBJ_EVENT_GFX_SCHOOL_KID_M', 13, 7, 'MOVEMENT_TYPE_FACE_RIGHT', MU + 'Kid'),
          obj('LOCALID_SPIRE_MUSEUM_TEACHER', 'OBJ_EVENT_GFX_WOMAN_4', 3, 8, 'MOVEMENT_TYPE_FACE_UP', MU + 'Teacher'),
          obj('LOCALID_SPIRE_MUSEUM_SURVIVOR', 'OBJ_EVENT_GFX_OLD_MAN', 19, 3, 'MOVEMENT_TYPE_FACE_UP', MU + 'Survivor')],
         [warp(9, 13, 'MAP_HALCYON_SPIRE', 3), warp(10, 13, 'MAP_HALCYON_SPIRE', 4)],
         bgs=[sign(1, 1, MU + 'ExhibitFounding'), sign(2, 1, MU + 'ExhibitFounding'), sign(5, 1, MU + 'ExhibitCore'), sign(6, 1, MU + 'ExhibitCore'),
              sign(9, 1, MU + 'ExhibitNight'), sign(11, 1, MU + 'ExhibitNight'), sign(2, 6, MU + 'ExhibitRenewal'), sign(3, 6, MU + 'ExhibitRenewal'),
              sign(6, 6, MU + 'ExhibitGarden'), sign(16, 9, MU + 'Plaque'), sign(17, 9, MU + 'Plaque'), sign(18, 9, MU + 'Plaque'),
              sign(19, 1, MU + 'ExhibitDirector'), sign(20, 1, MU + 'ExhibitDirector'), sign(15, 12, MU + 'Statue'), sign(18, 11, MU + 'Model')])

# ---------------- The Spire (Department Store 1F-5F + rooftop) ----------------
def floor(n): return 'MAP_HALCYON_SPIRE_%s' % n
SP = 'HalcyonSpire_%s_EventScript_'
interior(floor('1F'), 'HalcyonSpire_1F', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_1F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_RECEPTIONIST', 'OBJ_EVENT_GFX_BEAUTY', 8, 2, 'MOVEMENT_TYPE_FACE_DOWN', SP % '1F' + 'Receptionist'),
          obj('LOCALID_SPIRE_LOBBY_GUARD', 'OBJ_EVENT_GFX_BLACK_BELT', 16, 2, 'MOVEMENT_TYPE_FACE_DOWN', SP % '1F' + 'Guard', 'FLAG_HIDE_SPIRE_LOBBY_GUARD'),
          obj('LOCALID_SPIRE_LOBBY_VISITOR', 'OBJ_EVENT_GFX_POKEFAN_F', 14, 5, 'MOVEMENT_TYPE_WANDER_AROUND', SP % '1F' + 'Visitor', rx=1, ry=1),
          obj('LOCALID_SPIRE_LOBBY_CLERK', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 3, 6, 'MOVEMENT_TYPE_LOOK_AROUND', SP % '1F' + 'Clerk')],
         [warp(8, 7, 'MAP_HALCYON_SPIRE', 0), warp(9, 7, 'MAP_HALCYON_SPIRE', 0), warp(16, 1, floor('2F'), 0)],
         bgs=[sign(2, 1, SP % '1F' + 'Elevator')])
interior(floor('2F'), 'HalcyonSpire_2F', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_2F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_2F_LENA', 'OBJ_EVENT_GFX_WOMAN_3', 13, 4, 'MOVEMENT_TYPE_FACE_UP', SP % '2F' + 'Lena', trainer=True, sight=2),
          obj('LOCALID_SPIRE_2F_ORSON', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 0, 3, 'MOVEMENT_TYPE_FACE_RIGHT', SP % '2F' + 'Orson', trainer=True, sight=4),
          obj('LOCALID_SPIRE_2F_INTERN', 'OBJ_EVENT_GFX_LASS', 9, 3, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', SP % '2F' + 'Intern', rx=1)],
         [warp(16, 1, floor('1F'), 2), warp(13, 1, floor('3F'), 0)], bgs=[sign(2, 1, SP % '1F' + 'Elevator')])
interior(floor('3F'), 'HalcyonSpire_3F', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_3F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_3F_IVES', 'OBJ_EVENT_GFX_SCIENTIST_1', 16, 4, 'MOVEMENT_TYPE_FACE_UP', SP % '3F' + 'Ives', trainer=True, sight=2),
          obj('LOCALID_SPIRE_3F_PRUITT', 'OBJ_EVENT_GFX_SCIENTIST_2', 5, 5, 'MOVEMENT_TYPE_FACE_RIGHT', SP % '3F' + 'Pruitt', trainer=True, sight=4),
          item('LOCALID_SPIRE_3F_ITEM', 0, 7, 'ITEM_FULL_RESTORE', 'FLAG_ITEM_MAGMA_HIDEOUT_2F_2R_MAX_ELIXIR')],
         [warp(13, 1, floor('2F'), 1), warp(16, 1, floor('4F'), 0)],
         bgs=[sign(2, 1, SP % '1F' + 'Elevator'), sign(8, 3, SP % '3F' + 'Archive'), sign(9, 3, SP % '3F' + 'Archive')])
interior(floor('4F'), 'HalcyonSpire_4F', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_4F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_4F_KAGE', 'OBJ_EVENT_GFX_BLACK_BELT', 14, 4, 'MOVEMENT_TYPE_FACE_UP', SP % '4F' + 'Kage', trainer=True, sight=2),
          obj('LOCALID_SPIRE_4F_SASHA', 'OBJ_EVENT_GFX_BLACK_BELT', 11, 7, 'MOVEMENT_TYPE_FACE_UP', SP % '4F' + 'Sasha', trainer=True, sight=3),
          item('LOCALID_SPIRE_4F_ITEM', 17, 7, 'ITEM_MAX_ELIXIR', 'FLAG_ITEM_AQUA_HIDEOUT_B1F_MAX_ELIXIR')],
         [warp(16, 1, floor('3F'), 1), warp(13, 1, floor('5F'), 0)],
         bgs=[sign(2, 1, SP % '1F' + 'Elevator'), sign(8, 5, SP % '4F' + 'Monitors')])
interior(floor('5F'), 'HalcyonSpire_5F', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_5F', 'MUS_AQUA_MAGMA_HIDEOUT', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_CALLOWAY', 'OBJ_EVENT_GFX_RICH_BOY', 16, 2, 'MOVEMENT_TYPE_FACE_UP', SP % '5F' + 'Calloway', 'FLAG_HIDE_SPIRE_CALLOWAY'),
          obj('LOCALID_SPIRE_5F_SECRETARY', 'OBJ_EVENT_GFX_WOMAN_2', 1, 6, 'MOVEMENT_TYPE_FACE_RIGHT', SP % '5F' + 'Secretary')],
         [warp(13, 1, floor('4F'), 1), warp(16, 1, floor('ROOF'), 0)],
         bgs=[sign(2, 1, SP % '1F' + 'Elevator'), sign(8, 3, SP % '5F' + 'Desk'), sign(7, 3, SP % '5F' + 'Desk'), sign(9, 3, SP % '5F' + 'Desk')])
interior(floor('ROOF'), 'HalcyonSpire_Roof', 'LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_ROOFTOP', 'MUS_LILYCOVE', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_SPIRE_MARA', 'OBJ_EVENT_GFX_ANABEL', 4, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'HalcyonSpire_Roof_EventScript_Mara')],
         [warp(13, 3, floor('5F'), 1)],
         bgs=[sign(9, 1, 'HalcyonSpire_Roof_EventScript_Planter'), sign(10, 1, 'HalcyonSpire_Roof_EventScript_Planter')],
         weather='WEATHER_SUNNY', mtype='MAP_TYPE_INDOOR')

# ---------------- groups, includes, sections, heal ----------------
NEW = ['SpireRoad', 'HalcyonSpire', 'HalcyonSpire_Clinic', 'HalcyonSpire_Mart', 'HalcyonSpire_Museum', 'HalcyonSpire_1F',
       'HalcyonSpire_2F', 'HalcyonSpire_3F', 'HalcyonSpire_4F', 'HalcyonSpire_5F', 'HalcyonSpire_Roof']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/Skyway_Gym/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_SPIRE_ROAD', 'SPIRE ROAD'), ('MAPSEC_HALCYON_SPIRE', 'HALCYON SPIRE')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_HALCYON_SPIRE_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_HALCYON_SPIRE_CLINIC', 'map': 'MAP_HALCYON_SPIRE', 'x': 24, 'y': 15,
                                 'respawn_map': 'MAP_HALCYON_SPIRE_CLINIC', 'respawn_npc': 'LOCALID_SPIRE_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags, tint, TM51 ----------------
FLAGS = {0x265: ('FLAG_HIDE_SPIRE_WREN', 'Wren at the Halcyon Spire west gate (arrival scene only)'),
         0x266: ('FLAG_HIDE_SPIRE_LOBBY_GUARD', 'Spire lobby guard on the escalator (leaves for Wren\'s fire)'),
         0x267: ('FLAG_HIDE_SPIRE_CALLOWAY', 'Calloway on the Spire 5F (flees after his battle)'),
         0x268: ('FLAG_RECEIVED_TM_DAZZLING_GLEAM_MARA', 'TM Dazzling Gleam from Mara Thane')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k), '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
fm = rd('src/fieldmap.c')
if 'case MAP_SPIRE_ROAD:' not in fm:
    edit('src/fieldmap.c', '    case MAP_SKYWAY:\n', '    case MAP_SKYWAY:\n    case MAP_SPIRE_ROAD:\n')
th = rd('include/constants/tms_hms.h')
if 'F(DAZZLING_GLEAM)' not in th:
    edit('include/constants/tms_hms.h', '    F(OVERHEAT)\n', '    F(OVERHEAT) \\\n    F(DAZZLING_GLEAM)\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
HAL = 'Team Rocket Frlg'
SPIRE = lambda c, a, n, pic, g, mons, cls=HAL: T(c, a, 'Halcyon Spire (infiltration)', n, cls, pic, g, 'Suspicious', mons, ai='Smart Trainer')
RECYCLE = [
 T('TRAINER_GRUNT_AQUA_HIDEOUT_1', 'TRAINER_SPIRE_ROAD_KIRA', 'Spire Road (Halcyon patrol)', 'KIRA', HAL, 'Rocket Grunt F Frlg', 'Female', 'Suspicious',
   [mon('Magnezone', 57), mon('Bronzong', 57)]),
 T('TRAINER_ALBERTO', 'TRAINER_SPIRE_ROAD_ROOK', 'Spire Road', 'ROOK', 'Bird Keeper', 'Bird Keeper', 'Male', 'Cool',
   [mon('Corviknight', 57), mon('Staraptor', 57)]),
 T('TRAINER_RILEY', 'TRAINER_SPIRE_ROAD_HAYATE', 'Spire Road', 'HAYATE', 'Ninja Boy', 'Ninja Boy', 'Male', 'Hiker',
   [mon('Greninja', 58), mon('Accelgor', 57)]),
 T('TRAINER_WENDY', 'TRAINER_SPIRE_ROAD_ELISE', 'Spire Road', 'ELISE', 'Cooltrainer', 'Cooltrainer F', 'Female', 'Cool',
   [mon('Gardevoir', 58), mon('Primarina', 58)]),
 T('TRAINER_GRUNT_AQUA_HIDEOUT_2', 'TRAINER_SPIRE_ROAD_BRANDT', 'Spire Road (Halcyon patrol)', 'BRANDT', HAL, 'Rocket Grunt M Frlg', 'Male', 'Suspicious',
   [mon('Porygon-Z', 58), mon('Klinklang', 58)]),
 T('TRAINER_FREDRICK', 'TRAINER_SPIRE_ROAD_HOLM', 'Spire Road', 'HOLM', 'Expert', 'Expert M', 'Male', 'Intense',
   [mon('Lucario', 59), mon('Machamp', 59), mon('Mienshao', 58)]),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_3', 'TRAINER_SPIRE_2F_LENA', 'LENA', 'Lady', 'Female', [mon('Gardevoir', 57, 15), mon('Klefki', 57, 15)]),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_4', 'TRAINER_SPIRE_2F_ORSON', 'ORSON', 'Gentleman Frlg', 'Male', [mon('Magnezone', 58, 15), mon('Bronzong', 57, 15)]),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_5', 'TRAINER_SPIRE_3F_IVES', 'IVES', 'Scientist Frlg', 'Male', [mon('Porygon-Z', 58, 15), mon('Magnezone', 58, 15)], 'Scientist Frlg'),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_6', 'TRAINER_SPIRE_3F_PRUITT', 'PRUITT', 'Scientist Frlg', 'Male', [mon('Reuniclus', 58, 15), mon('Klinklang', 58, 15)], 'Scientist Frlg'),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_7', 'TRAINER_SPIRE_4F_KAGE', 'KAGE', 'Rocket Grunt M Frlg', 'Male', [mon('Metagross', 59, 15), mon('Lucario', 59, 15)]),
 SPIRE('TRAINER_GRUNT_AQUA_HIDEOUT_8', 'TRAINER_SPIRE_4F_SASHA', 'SASHA', 'Rocket Grunt F Frlg', 'Female', [mon('Excadrill', 59, 15), mon('Electivire', 59, 15)]),
 T('TRAINER_MATT', 'TRAINER_SPIRE_CALLOWAY', 'Halcyon Spire 5F (Calloway)', 'CALLOWAY', HAL, 'Rich Boy', 'Male', 'Rich',
   [mon('Klefki', 59, 25, 'Light Clay', ('Reflect', 'Light Screen', 'Thunder Wave', 'Play Rough'), ('Ability: Prankster', 'Nature: Bold')),
    mon('Magnezone', 60, 25, 'Choice Specs', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Tri Attack'), ('Ability: Magnet Pull', 'Nature: Modest')),
    mon('Bronzong', 60, 25, 'Leftovers', ('Gyro Ball', 'Earthquake', 'Trick Room', 'Stealth Rock'), ('Ability: Levitate', 'Nature: Relaxed')),
    mon('Porygon-Z', 60, 25, 'Life Orb', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Nasty Plot'), ('Ability: Adaptability', 'Nature: Modest')),
    mon('Metagross', 61, 25, 'Sitrus Berry', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'), ('Ability: Clear Body', 'Nature: Adamant'))],
   ai='Smart Trainer'),
 T('TRAINER_TABITHA_MOSSDEEP', 'TRAINER_MARA_THANE_1', 'Halcyon Spire gym leader (rooftop)', 'MARA', 'Leader', 'Salon Maiden Anabel', 'Female', 'Female',
   [mon('Grimmsnarl', 59, 25, 'Light Clay', ('Spirit Break', 'Reflect', 'Light Screen', 'Thunder Wave'), ('Ability: Prankster', 'Nature: Careful')),
    mon('Azumarill', 60, 25, 'Sitrus Berry', ('Play Rough', 'Aqua Jet', 'Liquidation', 'Belly Drum'), ('Ability: Huge Power', 'Nature: Adamant')),
    mon('Sylveon', 60, 25, 'Choice Specs', ('Hyper Voice', 'Psyshock', 'Shadow Ball', 'Mystical Fire'), ('Ability: Pixilate', 'Nature: Modest')),
    mon('Togekiss', 61, 25, 'Leftovers', ('Air Slash', 'Dazzling Gleam', 'Thunder Wave', 'Roost'), ('Ability: Serene Grace', 'Nature: Timid')),
    mon('Clefable', 61, 25, 'Life Orb', ('Moonblast', 'Calm Mind', 'Flamethrower', 'Moonlight'), ('Ability: Magic Guard', 'Nature: Modest')),
    mon('Tinkaton', 62, 31, 'Leftovers', ('Gigaton Hammer', 'Play Rough', 'Knock Off', 'Swords Dance'),
        ('Ability: Mold Breaker', 'Nature: Adamant', 'EVs: 252 HP / 252 Atk / 6 SpD'))],
   ai='Smart Trainer', extra=('Starting Status: Misty Terrain',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_MARA_THANE_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ',
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE) + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
land = [wm(55, 56, 'KIRLIA'), wm(55, 56, 'FLOETTE'), wm(55, 57, 'MAGNETON'), wm(55, 57, 'BRONZOR'),
        wm(56, 57, 'SPRITZEE'), wm(56, 57, 'SWIRLIX'), wm(56, 58, 'MAWILE'), wm(56, 58, 'GRANBULL'),
        wm(57, 58, 'KLANG'), wm(57, 58, 'TOGETIC'), wm(58, 58, 'CLEFAIRY'), wm(58, 59, 'NOCTOWL')]
water = [wm(54, 56, 'MARILL'), wm(55, 57, 'AZUMARILL'), wm(55, 57, 'GOLDUCK'), wm(56, 58, 'SWANNA'), wm(57, 58, 'PELIPPER')]
fish = [wm(50, 54, 'MAGIKARP'), wm(50, 54, 'GOLDEEN'), wm(54, 56, 'MAGIKARP'), wm(54, 56, 'SEAKING'), wm(54, 57, 'BARBOACH'),
        wm(55, 57, 'WHISCASH'), wm(56, 58, 'SEAKING'), wm(55, 57, 'BASCULIN'), wm(57, 59, 'GYARADOS'), wm(58, 59, 'WHISCASH')]
new = [{'map': 'MAP_SPIRE_ROAD', 'base_label': 'gSpireRoad', 'land_mons': {'encounter_rate': 20, 'mons': land},
        'water_mons': {'encounter_rate': 4, 'mons': water}, 'fishing_mons': {'encounter_rate': 30, 'mons': fish}}]
names = {e['map'] for e in new}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names] + new
wj('src/data/wild_encounters.json', we)
print('ok')
