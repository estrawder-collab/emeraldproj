"""Ashen Requiem badge 2 chapter generator: Old Rail Bridge + Rustline. Run from repo root once.
Re-running is mostly idempotent for data files, but overwrites the generated maps' map.json files."""
import json, re, os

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

# ---------------- Old Rail Bridge (Route 110 layout, ground path only) ----------------
P = 'OldRailBridge_EventScript_'
m = header('MAP_OLD_RAIL_BRIDGE', 'OldRailBridge', 'LAYOUT_ROUTE110', 'MUS_ROUTE113', 'MAPSEC_OLD_RAIL_BRIDGE',
           'WEATHER_VOLCANIC_ASH', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_RUSTLINE', 'offset': 0, 'direction': 'up'},
                  {'map': 'MAP_SALTGATE_DOCKS', 'offset': 0, 'direction': 'down'}])
m.update({'object_events': [
    obj('LOCALID_RAILBRIDGE_KALEB', 'OBJ_EVENT_GFX_HIKER', 7, 76, 'MOVEMENT_TYPE_FACE_RIGHT', P + 'Kaleb', trainer=True, sight=2),
    obj('LOCALID_RAILBRIDGE_TIMMY', 'OBJ_EVENT_GFX_YOUNGSTER', 33, 69, 'MOVEMENT_TYPE_FACE_LEFT_AND_RIGHT', P + 'Timmy', trainer=True, sight=3),
    obj('LOCALID_RAILBRIDGE_JOSEPH', 'OBJ_EVENT_GFX_BLACK_BELT', 36, 40, 'MOVEMENT_TYPE_WALK_IN_PLACE_LEFT', P + 'Joseph', trainer=True, sight=3),
    obj('LOCALID_RAILBRIDGE_EDWARD', 'OBJ_EVENT_GFX_SCIENTIST_1', 3, 39, 'MOVEMENT_TYPE_FACE_RIGHT', P + 'Edward', trainer=True, sight=6),
    obj('LOCALID_RAILBRIDGE_DALE', 'OBJ_EVENT_GFX_FISHERMAN', 10, 19, 'MOVEMENT_TYPE_FACE_DOWN', P + 'Dale', trainer=True, sight=1),
    obj('LOCALID_RAILBRIDGE_OLD_WORKER', 'OBJ_EVENT_GFX_EXPERT_M', 17, 90, 'MOVEMENT_TYPE_FACE_DOWN', P + 'OldWorker'),
    obj('LOCALID_RAILBRIDGE_HIKER', 'OBJ_EVENT_GFX_MAN_3', 14, 69, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', P + 'Scavenger', ry=1),
    item('LOCALID_RAILBRIDGE_ITEM_1', 6, 38, 'ITEM_SUPER_POTION', 'FLAG_ITEM_ROUTE_110_ELIXIR'),
    item('LOCALID_RAILBRIDGE_ITEM_2', 30, 69, 'ITEM_GREAT_BALL', 'FLAG_ITEM_ROUTE_110_DIRE_HIT'),
    item('LOCALID_RAILBRIDGE_ITEM_3', 26, 47, 'ITEM_X_SPEED', 'FLAG_ITEM_ROUTE_110_RARE_CANDY')],
    'warp_events': [], 'coord_events': [],
    'bg_events': [
        sign(20, 94, P + 'SouthSign'), sign(3, 17, P + 'NorthSign'),
        sign(15, 16, P + 'GateClosed'), sign(18, 16, P + 'GateClosed'),
        sign(16, 88, P + 'GateClosed'), sign(19, 88, P + 'GateClosed'),
        sign(11, 66, P + 'SignalBox'), sign(35, 24, P + 'FloodedTunnel'),
        sign(15, 25, P + 'VandalizedSign')]})
wj('data/maps/OldRailBridge/map.json', m)

# ---------------- Rustline (Mauville layout) ----------------
R = 'Rustline_EventScript_'
m = header('MAP_RUSTLINE', 'Rustline', 'LAYOUT_MAUVILLE_CITY', 'MUS_RUSTBORO', 'MAPSEC_RUSTLINE', 'WEATHER_SHADE',
           'MAP_TYPE_CITY', cycling=True, show=True,
           conns=[{'map': 'MAP_OLD_RAIL_BRIDGE', 'offset': 0, 'direction': 'down'}])
m.update({'object_events': [
    obj('LOCALID_RUSTLINE_OFFICER', 'OBJ_EVENT_GFX_BLACK_BELT', 20, 15, 'MOVEMENT_TYPE_FACE_LEFT', R + 'Officer', 'FLAG_HIDE_RUST_OFFICER'),
    obj('LOCALID_RUSTLINE_RESIDENT', 'OBJ_EVENT_GFX_WOMAN_4', 19, 15, 'MOVEMENT_TYPE_FACE_RIGHT', R + 'Resident'),
    obj('LOCALID_RUSTLINE_WREN', 'OBJ_EVENT_GFX_BOY_2', 16, 16, 'MOVEMENT_TYPE_FACE_UP', '0x0', 'FLAG_HIDE_RUST_WREN'),
    obj('LOCALID_RUSTLINE_DEPOT_GUARD', 'OBJ_EVENT_GFX_BLACK_BELT', 10, 14, 'MOVEMENT_TYPE_FACE_LEFT', R + 'DepotGuard', trainer=True, sight=2),
    obj('LOCALID_RUSTLINE_GATE_1', 'OBJ_EVENT_GFX_BLACK_BELT', 15, 1, 'MOVEMENT_TYPE_FACE_DOWN', R + 'GateGuard'),
    obj('LOCALID_RUSTLINE_GATE_2', 'OBJ_EVENT_GFX_BLACK_BELT', 17, 1, 'MOVEMENT_TYPE_FACE_DOWN', R + 'GateGuard'),
    obj('LOCALID_RUSTLINE_GATE_3', 'OBJ_EVENT_GFX_BLACK_BELT', 6, 1, 'MOVEMENT_TYPE_FACE_DOWN', R + 'GateGuard'),
    obj('LOCALID_RUSTLINE_WORKER', 'OBJ_EVENT_GFX_MAN_3', 24, 10, 'MOVEMENT_TYPE_WANDER_AROUND', R + 'RailWorker', rx=2, ry=1),
    obj('LOCALID_RUSTLINE_OLD_WOMAN', 'OBJ_EVENT_GFX_OLD_WOMAN', 29, 16, 'MOVEMENT_TYPE_FACE_DOWN', R + 'OldWoman'),
    obj('LOCALID_RUSTLINE_KID', 'OBJ_EVENT_GFX_SCHOOL_KID_M', 13, 8, 'MOVEMENT_TYPE_WANDER_AROUND', R + 'Kid', rx=1, ry=1),
    item('LOCALID_RUSTLINE_ITEM', 28, 19, 'ITEM_REVIVE', 'FLAG_ITEM_MAUVILLE_CITY_X_SPEED')],
    'warp_events': [warp(8, 5, 'MAP_RUSTLINE_GYM', 0), warp(22, 5, 'MAP_RUSTLINE_CLINIC', 0),
                    warp(35, 5, 'MAP_RUSTLINE_WORKSHOP', 0), warp(23, 14, 'MAP_RUSTLINE_MART', 0),
                    warp(8, 13, 'MAP_RUSTLINE_RAILCAR', 0)],
    'coord_events': [coord(x, 17, 'VAR_ASHEN_STORY', 4, R + 'EvictionScene') for x in range(15, 19)],
    'bg_events': [sign(11, 6, R + 'GymSign'), sign(19, 7, R + 'TownSign'), sign(33, 6, R + 'WorkshopSign'),
                  sign(11, 15, R + 'DepotSign'), sign(32, 14, R + 'CondemnedDoor'),
                  sign(23, 5, 'Common_EventScript_ShowPokemonCenterSign'), sign(24, 5, 'Common_EventScript_ShowPokemonCenterSign'),
                  sign(24, 14, 'Common_EventScript_ShowPokemartSign'), sign(25, 14, 'Common_EventScript_ShowPokemartSign')]})
wj('data/maps/Rustline/map.json', m)

# ---------------- interiors ----------------
def interior(mid, name, layout, music, objs, warps, bgs=(), coords=(), mtype='MAP_TYPE_INDOOR'):
    h = header(mid, name, layout, music, 'MAPSEC_RUSTLINE', 'WEATHER_NONE', mtype)
    h.update({'object_events': objs, 'warp_events': warps, 'coord_events': list(coords), 'bg_events': list(bgs)})
    wj(f'data/maps/{name}/map.json', h)

interior('MAP_RUSTLINE_CLINIC', 'Rustline_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER',
         [obj('LOCALID_RUSTLINE_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Rustline_Clinic_EventScript_Nurse'),
          obj('LOCALID_RUSTLINE_CLINIC_MECHANIC', 'OBJ_EVENT_GFX_MAN_5', 10, 6, 'MOVEMENT_TYPE_FACE_LEFT', 'Rustline_Clinic_EventScript_Mechanic')],
         [warp(7, 8, 'MAP_RUSTLINE', 1), warp(6, 8, 'MAP_RUSTLINE', 1)])
interior('MAP_RUSTLINE_MART', 'Rustline_Mart', 'LAYOUT_MART', 'MUS_POKE_MART',
         [obj('LOCALID_RUSTLINE_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Rustline_Mart_EventScript_Clerk'),
          obj('LOCALID_RUSTLINE_MART_SHOPPER', 'OBJ_EVENT_GFX_MAN_2', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'Rustline_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_RUSTLINE', 3), warp(4, 7, 'MAP_RUSTLINE', 3)])
interior('MAP_RUSTLINE_WORKSHOP', 'Rustline_Workshop', 'LAYOUT_MAUVILLE_CITY_BIKE_SHOP', 'MUS_VERDANTURF',
         [obj('LOCALID_WORKSHOP_WREN', 'OBJ_EVENT_GFX_BOY_2', 5, 5, 'MOVEMENT_TYPE_FACE_DOWN', 'Rustline_Workshop_EventScript_Wren', 'FLAG_HIDE_WORKSHOP_WREN'),
          obj('LOCALID_WORKSHOP_UNCLE', 'OBJ_EVENT_GFX_POKEFAN_M', 9, 3, 'MOVEMENT_TYPE_FACE_DOWN', 'Rustline_Workshop_EventScript_Uncle')],
         [warp(3, 8, 'MAP_RUSTLINE', 2), warp(4, 8, 'MAP_RUSTLINE', 2)])
interior('MAP_RUSTLINE_RAILCAR', 'Rustline_RailCar', 'LAYOUT_ABANDONED_SHIP_ROOMS_B1F', 'MUS_ABANDONED_SHIP',
         [obj('LOCALID_RAILCAR_ASSESSOR', 'OBJ_EVENT_GFX_SCIENTIST_1', 4, 4, 'MOVEMENT_TYPE_FACE_UP', 'Rustline_RailCar_EventScript_Assessor', 'FLAG_HIDE_RAILCAR_ASSESSOR', trainer=True, sight=2),
          obj('LOCALID_RAILCAR_NADIA', 'OBJ_EVENT_GFX_WOMAN_2', 6, 5, 'MOVEMENT_TYPE_FACE_LEFT', 'Rustline_RailCar_EventScript_Nadia', 'FLAG_HIDE_RAILCAR_NADIA')],
         [warp(4, 1, 'MAP_RUSTLINE', 4)],
         bgs=[sign(1, 6, 'Rustline_RailCar_EventScript_Wreckage', 'BG_EVENT_PLAYER_FACING_ANY')])
G = 'Rustline_Gym_EventScript_'
interior('MAP_RUSTLINE_GYM', 'Rustline_Gym', 'LAYOUT_MAUVILLE_CITY_GYM', 'MUS_GYM',
         [obj('LOCALID_RUSTLINE_GYM_NADIA', 'OBJ_EVENT_GFX_WOMAN_2', 5, 2, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Nadia', 'FLAG_HIDE_RUST_GYM_NADIA'),
          obj('LOCALID_RUSTLINE_GYM_SHAWN', 'OBJ_EVENT_GFX_MAN_5', 7, 8, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Shawn', trainer=True, sight=1),
          obj('LOCALID_RUSTLINE_GYM_VIVIAN', 'OBJ_EVENT_GFX_GIRL_3', 1, 16, 'MOVEMENT_TYPE_FACE_UP', G + 'Vivian', trainer=True, sight=2),
          obj('LOCALID_RUSTLINE_GYM_BEN', 'OBJ_EVENT_GFX_YOUNGSTER', 5, 10, 'MOVEMENT_TYPE_FACE_LEFT', G + 'Ben', trainer=True, sight=2),
          obj('LOCALID_RUSTLINE_GYM_KIRK', 'OBJ_EVENT_GFX_MAN_5', 1, 13, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Kirk', trainer=True, sight=2),
          obj('LOCALID_RUSTLINE_GYM_GUIDE', 'OBJ_EVENT_GFX_MAN_2', 7, 20, 'MOVEMENT_TYPE_FACE_LEFT', G + 'Guide')],
         [warp(4, 20, 'MAP_RUSTLINE', 0), warp(5, 20, 'MAP_RUSTLINE', 0)],
         bgs=[sign(3, 18, G + 'Statue'), sign(6, 18, G + 'Statue')],
         coords=[coord(4, 12, 'VAR_TEMP_0', 0, G + 'Switch2'), coord(3, 9, 'VAR_TEMP_0', 0, G + 'Switch3'),
                 coord(0, 15, 'VAR_TEMP_0', 0, G + 'Switch1'), coord(8, 9, 'VAR_TEMP_0', 0, G + 'Switch4')])

# ---------------- Saltgate north connection ----------------
p = 'data/maps/SaltgateDocks/map.json'; d = json.load(open(p))
d['connections'] = [{'map': 'MAP_OLD_RAIL_BRIDGE', 'offset': 0, 'direction': 'up'}]
wj(p, d)

# ---------------- map group, script includes ----------------
NEW = ['OldRailBridge', 'Rustline', 'Rustline_Clinic', 'Rustline_Mart', 'Rustline_Workshop', 'Rustline_RailCar', 'Rustline_Gym']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/SaltgateDocks_Gym/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)

# ---------------- map sections, heal location ----------------
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_OLD_RAIL_BRIDGE', 'OLD RAIL BRIDGE'), ('MAPSEC_RUSTLINE', 'RUSTLINE')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_RUSTLINE_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_RUSTLINE_CLINIC', 'map': 'MAP_RUSTLINE', 'x': 22, 'y': 6,
                                 'respawn_map': 'MAP_RUSTLINE_CLINIC', 'respawn_npc': 'LOCALID_RUSTLINE_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags ----------------
FLAGS = {0x2F: ('FLAG_HIDE_RUST_WREN', 'Wren during the Rustline eviction scene'),
         0x30: ('FLAG_HIDE_RUST_OFFICER', 'Halcyon officer evicting the Rustline family'),
         0x31: ('FLAG_HIDE_RAILCAR_NADIA', 'Nadia in the wrecked rail car'),
         0x32: ('FLAG_HIDE_RAILCAR_ASSESSOR', 'Halcyon assessor in the wrecked rail car'),
         0x33: ('FLAG_HIDE_RUST_GYM_NADIA', 'Nadia in her gym (until the depot is cleared)'),
         0x34: ('FLAG_FOUND_PARENT_ID', "found the player's parent's engineer ID in the rail car"),
         0x35: ('FLAG_DEFEATED_RUSTLINE_GYM', 'beat Nadia Kurz'),
         0x36: ('FLAG_RECEIVED_TM_STEEL_WING_RUST', 'TM Steel Wing from Nadia'),
         0x37: ('FLAG_HIDE_WORKSHOP_WREN', 'Wren in the scrap workshop (until the eviction scene)'),
         0x38: ('FLAG_RECEIVED_WREN_GIFT', "Wren's salvaged Great Balls")}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X\s+%s // Unused Flag' % (k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
ng = rd('src/new_game.c')
if 'FLAG_HIDE_RUST_WREN' not in ng:
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_FERRY_GRUNTS);\n',
         '    FlagSet(FLAG_HIDE_FERRY_GRUNTS);\n    FlagSet(FLAG_HIDE_RUST_WREN);\n    FlagSet(FLAG_HIDE_RUST_GYM_NADIA);\n    FlagSet(FLAG_HIDE_WORKSHOP_WREN);\n')

# ---------------- recycled trainers ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv=12, item=None, moves=(), extra=()):
    head = sp + (' @ ' + item if item else '')
    return '\n'.join([head, 'Level: %d' % lv, *extra, IV(iv)] + ['- ' + mv for mv in moves]) + '\n'
def trainer(const, name, cls, pic, gender, music, mons, ai='Basic Trainer', extra=()):
    lines = ['=== %s ===' % const, 'Name: ' + name, 'Class: ' + cls, 'Pic: ' + pic, 'Gender: ' + gender,
             'Music: ' + music, 'Double Battle: No', 'AI: ' + ai, *extra, '']
    return '\n'.join(lines) + '\n' + '\n'.join(mons)

RECYCLE = [  # (vanilla constant, alias, block)
 ('TRAINER_KALEB', 'TRAINER_RAILBRIDGE_KALEB', trainer('TRAINER_KALEB', 'KALEB', 'Engineer Frlg', 'Engineer Frlg', 'Male', 'Hiker',
    [mon('Roggenrola', 13), mon('Timburr', 14)])),
 ('TRAINER_TIMMY', 'TRAINER_RAILBRIDGE_TIMMY', trainer('TRAINER_TIMMY', 'TIMMY', 'Youngster', 'Youngster', 'Male', 'Male',
    [mon('Joltik', 14), mon('Shinx', 14)])),
 ('TRAINER_JOSEPH', 'TRAINER_RAILBRIDGE_JOSEPH', trainer('TRAINER_JOSEPH', 'JOSEPH', 'Black Belt', 'Black Belt', 'Male', 'Intense',
    [mon('Machop', 15), mon('Mankey', 15)])),
 ('TRAINER_EDWARD', 'TRAINER_RAILBRIDGE_EDWARD', trainer('TRAINER_EDWARD', 'EDWARD', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
    [mon('Magnemite', 15), mon('Voltorb', 15)])),
 ('TRAINER_DALE', 'TRAINER_RAILBRIDGE_DALE', trainer('TRAINER_DALE', 'DALE', 'Fisherman', 'Fisherman', 'Male', 'Hiker',
    [mon('Barboach', 14), mon('Tentacool', 14), mon('Chinchou', 15)])),
 ('TRAINER_JACLYN', 'TRAINER_RUSTLINE_DEPOT_GUARD', trainer('TRAINER_JACLYN', 'BRANT', 'Black Belt', 'Black Belt', 'Male', 'Intense',
    [mon('Machop', 16), mon('Houndour', 16)])),
 ('TRAINER_ALYSSA', 'TRAINER_RUSTLINE_ASSESSOR', trainer('TRAINER_ALYSSA', 'VOSS', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious',
    [mon('Magnemite', 16), mon('Klink', 17)])),
 ('TRAINER_KIRK', 'TRAINER_RUSTLINE_GYM_KIRK', trainer('TRAINER_KIRK', 'KIRK', 'Engineer Frlg', 'Engineer Frlg', 'Male', 'Hiker',
    [mon('Klink', 16, 15), mon('Nosepass', 17, 15)])),
 ('TRAINER_SHAWN', 'TRAINER_RUSTLINE_GYM_SHAWN', trainer('TRAINER_SHAWN', 'SHAWN', 'Engineer Frlg', 'Engineer Frlg', 'Male', 'Hiker',
    [mon('Magnemite', 17, 15), mon('Aron', 17, 15)])),
 ('TRAINER_BEN', 'TRAINER_RUSTLINE_GYM_BEN', trainer('TRAINER_BEN', 'BEN', 'Engineer Frlg', 'Engineer Frlg', 'Male', 'Hiker',
    [mon('Pawniard', 18, 15)])),
 ('TRAINER_VIVIAN', 'TRAINER_RUSTLINE_GYM_VIVIAN', trainer('TRAINER_VIVIAN', 'VIVIAN', 'Engineer Frlg', 'Engineer Frlg', 'Female', 'Female',
    [mon('Bronzor', 17, 15), mon('Klink', 17, 15)])),
 ('TRAINER_ANGELO', 'TRAINER_NADIA_KURZ_1', trainer('TRAINER_ANGELO', 'NADIA', 'Leader', 'Leader Roxanne', 'Female', 'Female',
    [mon('Magnemite', 18, 25, 'Oran Berry', ('Thunder Shock', 'Thunder Wave', 'Metal Sound', 'Magnet Bomb'), ('Nature: Modest',)),
     mon('Bronzor', 18, 25, 'Sitrus Berry', ('Confusion', 'Hypnosis', 'Payback', 'Confuse Ray'), ('Nature: Calm',)),
     mon('Pawniard', 19, 25, 'Oran Berry', ('Metal Claw', 'Assurance', 'Fury Cutter', 'Scary Face'), ('Nature: Adamant',)),
     mon('Klang', 20, 31, 'Eviolite', ('Gear Grind', 'Charge Beam', 'Metal Sound', 'Bind'), ('Ability: Clear Body', 'Nature: Adamant', 'EVs: 252 Atk / 6 HP / 252 Spe'))],
    ai='Smart Trainer', extra=('Starting Status: Tailwind Opponent Temporary',))),
]
tp = rd('src/data/trainers.party')
for const, alias, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1)
    j = len(tp) if j == -1 else j + 1
    tp = tp[:i] + '/* Ashen Requiem: recycled as %s */\n' % alias + block + '\n' + tp[j:] if '/* Ashen Requiem: recycled as %s */' % alias not in tp else tp[:i] + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_NADIA_KURZ_1' not in op:
    aliases = '\n// Ashen Requiem: recycled vanilla trainer slots (see docs/ashen_requiem/trainer_slots.md)\n' + \
        ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _ in RECYCLE)
    edit('include/constants/opponents.h', '#define TRAINER_DOCKHAND_OTTO               863\n',
         '#define TRAINER_DOCKHAND_OTTO               863\n' + aliases)
doc = ['# Trainer slots used by Ashen Requiem', '',
       'Free slots ran out at 863. New trainers recycle unused vanilla Hoenn trainers: the vanilla constant',
       'keeps its number (vanilla scripts still compile), its party in `src/data/trainers.party` is replaced,',
       'and an alias in `include/constants/opponents.h` gives it a readable name. Never recycle a trainer that',
       'appears in `gRematchTable` (src/battle_setup.c) or a gym-leader slot.', '',
       '| Slot | Alias / name | Where |', '| --- | --- | --- |',
       '| 855-857 | TRAINER_CORIN_PIER_* | Saltgate pier |', '| 858 | TRAINER_DEX_HARROW_1 | Saltgate gym |',
       '| 859-861 | TRAINER_SMUGGLER_BOONE/RIKA/TACK | Saltgate Docks |', '| 862-863 | TRAINER_DOCKHAND_MAEVE/OTTO | Saltgate gym |']
where = {'RAILBRIDGE': 'Old Rail Bridge', 'DEPOT': 'Rustline depot door', 'ASSESSOR': 'Rustline rail car', 'GYM': 'Rustline gym', 'NADIA': 'Rustline gym leader'}
for const, alias, _ in RECYCLE:
    w = next(v for k, v in where.items() if k in alias)
    doc.append('| %s | %s | %s |' % (const, alias, w))
wr('docs/ashen_requiem/trainer_slots.md', '\n'.join(doc) + '\n')

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
entry = {'map': 'MAP_OLD_RAIL_BRIDGE', 'base_label': 'gOldRailBridge',
         'land_mons': {'encounter_rate': 20, 'mons': [
             wm(11, 12, 'MAGNEMITE'), wm(11, 12, 'KLINK'), wm(11, 13, 'SKWOVET'), wm(12, 13, 'ROOKIDEE'),
             wm(12, 13, 'VOLTORB'), wm(12, 14, 'ROGGENROLA'), wm(12, 14, 'GRIMER'), wm(13, 14, 'JOLTIK'),
             wm(13, 14, 'NOSEPASS'), wm(13, 14, 'ARON'), wm(14, 15, 'PAWNIARD'), wm(14, 15, 'ELEKID')]},
         'water_mons': {'encounter_rate': 4, 'mons': [
             wm(15, 25, 'TENTACOOL'), wm(15, 25, 'WINGULL'), wm(20, 25, 'CHINCHOU'), wm(20, 25, 'PELIPPER'), wm(20, 25, 'GRIMER')]},
         'fishing_mons': {'encounter_rate': 30, 'mons': [
             wm(5, 10, 'MAGIKARP'), wm(5, 10, 'BARBOACH'),
             wm(10, 20, 'MAGIKARP'), wm(10, 20, 'BARBOACH'), wm(10, 20, 'CHINCHOU'),
             wm(20, 30, 'BARBOACH'), wm(20, 30, 'CHINCHOU'), wm(20, 30, 'TENTACOOL'), wm(25, 30, 'WHISCASH'), wm(25, 30, 'LANTURN')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_OLD_RAIL_BRIDGE'] + [entry]
wj('src/data/wild_encounters.json', we)
print('ok')
