"""Ashen Requiem badge 1 chapter generator. Run from repo root after gen_opening_maps.py."""
import json, re, struct, shutil, os

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b, count=1):
    s = rd(p)
    assert s.count(a) == count, (p, a[:70], s.count(a))
    wr(p, s.replace(a, b))

# ---------------- full Saltgate layout (all of Slateport) + tall grass ----------------
W, H = 40, 60
blk = list(struct.unpack('<%dH' % (W * H), open('data/layouts/SlateportCity/map.bin', 'rb').read()))
TALL_GRASS = 0x00D
for y in range(9, 14):
    for x in range(4, 7):
        v = blk[y * W + x]
        assert v & 0x3FF == 0x001, (x, y, hex(v))
        blk[y * W + x] = TALL_GRASS | (3 << 12)
open('data/layouts/SaltgateDocks/map.bin', 'wb').write(struct.pack('<%dH' % len(blk), *blk))

lj = json.load(open('data/layouts/layouts.json'))
for l in lj['layouts']:
    if l.get('id') == 'LAYOUT_SALTGATE_DOCKS':
        l['width'], l['height'] = W, H
wj('data/layouts/layouts.json', lj)

def obj(lid, gfx, x, y, move, script, flag='0', rx=0, ry=0, trainer=False, sight=0):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3,
            'movement_type': move, 'movement_range_x': rx, 'movement_range_y': ry,
            'trainer_type': 'TRAINER_TYPE_NORMAL' if trainer else 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': str(sight), 'script': script, 'flag': flag}
def warp(x, y, dest, wid): return {'x': x, 'y': y, 'elevation': 0, 'dest_map': dest, 'dest_warp_id': str(wid)}
def sign(x, y, script, facing='BG_EVENT_PLAYER_FACING_NORTH'):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': facing, 'script': script}
def coord(x, y, var, val, script):
    return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 3, 'var': var, 'var_value': str(val), 'script': script}

# ---------------- Saltgate Docks map ----------------
d = json.load(open('data/maps/SaltgateDocks/map.json'))
P = 'SaltgateDocks_EventScript_'
d['object_events'] = [
    obj('LOCALID_DOCKS_ILSE', 'OBJ_EVENT_GFX_EXPERT_F', 29, 52, 'MOVEMENT_TYPE_FACE_LEFT', P + 'Ilse'),
    obj('LOCALID_DOCKS_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 22, 52, 'MOVEMENT_TYPE_FACE_RIGHT', '0x0', 'FLAG_HIDE_DOCKS_CORIN'),
    obj('LOCALID_DOCKS_DOCKWORKER', 'OBJ_EVENT_GFX_SAILOR', 28, 41, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', P + 'Dockworker', rx=2),
    obj('LOCALID_DOCKS_WATER_SELLER', 'OBJ_EVENT_GFX_MAN_4', 30, 45, 'MOVEMENT_TYPE_FACE_LEFT', P + 'WaterSeller'),
    obj('LOCALID_DOCKS_DEX', 'OBJ_EVENT_GFX_SAILOR', 26, 39, 'MOVEMENT_TYPE_FACE_DOWN', P + 'DexOutside', 'FLAG_HIDE_DEX_OUTSIDE'),
    obj('LOCALID_DOCKS_BOONE', 'OBJ_EVENT_GFX_HIKER', 23, 40, 'MOVEMENT_TYPE_FACE_RIGHT', P + 'Boone', trainer=True, sight=3),
    obj('LOCALID_DOCKS_RIKA', 'OBJ_EVENT_GFX_BEAUTY', 10, 44, 'MOVEMENT_TYPE_FACE_LEFT', P + 'Rika', trainer=True, sight=3),
    obj('LOCALID_DOCKS_TACK', 'OBJ_EVENT_GFX_FISHERMAN', 35, 53, 'MOVEMENT_TYPE_FACE_DOWN', P + 'Tack', trainer=True, sight=2),
    obj('LOCALID_DOCKS_OLD_FISHER', 'OBJ_EVENT_GFX_OLD_MAN', 36, 40, 'MOVEMENT_TYPE_FACE_RIGHT', P + 'OldFisher'),
    obj('LOCALID_DOCKS_BLACK_MARKET', 'OBJ_EVENT_GFX_MAN_5', 6, 48, 'MOVEMENT_TYPE_FACE_DOWN', P + 'BlackMarket'),
    obj('LOCALID_DOCKS_GUARD_1', 'OBJ_EVENT_GFX_POLICEMAN', 16, 3, 'MOVEMENT_TYPE_FACE_DOWN', P + 'GateGuard'),
    obj('LOCALID_DOCKS_GUARD_2', 'OBJ_EVENT_GFX_POLICEMAN', 20, 3, 'MOVEMENT_TYPE_FACE_DOWN', P + 'GateGuard'),
]
d['warp_events'] = [
    warp(21, 44, 'MAP_SALTGATE_DOCKS_PLAYER_FLAT', 0),
    warp(19, 19, 'MAP_SALTGATE_DOCKS_CLINIC', 0),
    warp(13, 26, 'MAP_SALTGATE_DOCKS_MART', 0),
    warp(26, 38, 'MAP_SALTGATE_DOCKS_GYM', 0),
]
d['coord_events'] = [coord(x, 5, 'VAR_SALTGATE_STATE', 0, P + 'GateBlocked') for x in range(16, 21)]
d['bg_events'] = [
    sign(10, 12, P + 'FightClubDoor'),
    sign(30, 26, P + 'ArchiveDoor'), sign(31, 26, P + 'ArchiveDoor'),
    sign(4, 26, P + 'BoardedDoor'), sign(5, 19, P + 'BoardedDoor'),
    sign(28, 12, P + 'HarborMasterDoor'),
]
wj('data/maps/SaltgateDocks/map.json', d)

# ---------------- interiors ----------------
def header(mid, name, layout, music, weather, mtype='MAP_TYPE_INDOOR'):
    return {'id': mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
            'region_map_section': 'MAPSEC_SALTGATE_DOCKS', 'requires_flash': False, 'weather': weather,
            'map_type': mtype, 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True,
            'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None}

clinic = header('MAP_SALTGATE_DOCKS_CLINIC', 'SaltgateDocks_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'WEATHER_NONE')
C = 'SaltgateDocks_Clinic_EventScript_'
clinic.update({'object_events': [
    obj('LOCALID_SALTGATE_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', C + 'Nurse'),
    obj('LOCALID_SALTGATE_CLINIC_PATIENT', 'OBJ_EVENT_GFX_MAN_3', 2, 3, 'MOVEMENT_TYPE_FACE_RIGHT', C + 'Patient'),
    obj('LOCALID_SALTGATE_CLINIC_MOTHER', 'OBJ_EVENT_GFX_WOMAN_5', 10, 7, 'MOVEMENT_TYPE_WANDER_AROUND', C + 'Mother', rx=1, ry=1)],
    'warp_events': [warp(7, 8, 'MAP_SALTGATE_DOCKS', 1), warp(6, 8, 'MAP_SALTGATE_DOCKS', 1)],
    'coord_events': [], 'bg_events': []})
wj('data/maps/SaltgateDocks_Clinic/map.json', clinic)

mart = header('MAP_SALTGATE_DOCKS_MART', 'SaltgateDocks_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'WEATHER_NONE')
M = 'SaltgateDocks_Mart_EventScript_'
mart.update({'object_events': [
    obj('LOCALID_SALTGATE_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', M + 'Clerk'),
    obj('LOCALID_SALTGATE_MART_SHOPPER', 'OBJ_EVENT_GFX_WOMAN_2', 4, 5, 'MOVEMENT_TYPE_WANDER_AROUND', M + 'Shopper', rx=1, ry=1)],
    'warp_events': [warp(3, 7, 'MAP_SALTGATE_DOCKS', 2), warp(4, 7, 'MAP_SALTGATE_DOCKS', 2)],
    'coord_events': [], 'bg_events': []})
wj('data/maps/SaltgateDocks_Mart/map.json', mart)

gym = header('MAP_SALTGATE_DOCKS_GYM', 'SaltgateDocks_Gym', 'LAYOUT_SLATEPORT_CITY_STERNS_SHIPYARD_1F', 'MUS_GYM', 'WEATHER_RAIN')
G = 'SaltgateDocks_Gym_EventScript_'
gym.update({'object_events': [
    obj('LOCALID_GYM_DEX', 'OBJ_EVENT_GFX_SAILOR', 14, 2, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Dex', 'FLAG_HIDE_DEX_IN_GYM'),
    obj('LOCALID_GYM_MAEVE', 'OBJ_EVENT_GFX_SWIMMER_F_LAND', 9, 10, 'MOVEMENT_TYPE_FACE_LEFT', G + 'Maeve', trainer=True, sight=3),
    obj('LOCALID_GYM_OTTO', 'OBJ_EVENT_GFX_SAILOR', 17, 6, 'MOVEMENT_TYPE_FACE_DOWN', G + 'Otto', trainer=True, sight=2)],
    'warp_events': [warp(2, 14, 'MAP_SALTGATE_DOCKS', 3), warp(3, 14, 'MAP_SALTGATE_DOCKS', 3)],
    'coord_events': [], 'bg_events': [sign(5, 1, G + 'Statue', 'BG_EVENT_PLAYER_FACING_ANY')]})
wj('data/maps/SaltgateDocks_Gym/map.json', gym)

mg = json.load(open('data/maps/map_groups.json'))
for n in ('SaltgateDocks_Clinic', 'SaltgateDocks_Mart', 'SaltgateDocks_Gym'):
    if n not in mg['gMapGroup_AshenRequiem']:
        mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)

es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/SaltgateDocks_PlayerFlat/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in ('SaltgateDocks_Clinic', 'SaltgateDocks_Mart', 'SaltgateDocks_Gym'))
if add not in es:
    edit('data/event_scripts.s', anchor, anchor + add)

# ---------------- heal locations ----------------
hl = json.load(open('src/data/heal_locations.json'))
for h in hl['heal_locations']:
    if h['id'] == 'HEAL_LOCATION_SALTGATE_DOCKS':
        h['x'], h['y'] = 21, 45
if not any(h['id'] == 'HEAL_LOCATION_SALTGATE_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_SALTGATE_CLINIC', 'map': 'MAP_SALTGATE_DOCKS', 'x': 19, 'y': 20,
                                 'respawn_map': 'MAP_SALTGATE_DOCKS_CLINIC', 'respawn_npc': 'LOCALID_SALTGATE_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags / vars ----------------
FLAGS = {'0x02A': ('FLAG_HIDE_DEX_OUTSIDE', 'hides Dex at the gym door once he goes inside'),
         '0x02B': ('FLAG_HIDE_DEX_IN_GYM', 'hides Dex inside the gym until the smugglers are cleared'),
         '0x02C': ('FLAG_RECEIVED_OLD_ROD_SALTGATE', 'Old Rod from the old fisher'),
         '0x02D': ('FLAG_RECEIVED_TM_WATER_PULSE', 'TM from Dex Harrow'),
         '0x02E': ('FLAG_DEFEATED_SALTGATE_GYM', 'beat Dex Harrow')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s:
        continue
    hx = '0x%X' % int(k, 16)
    s, n = re.subn(r'#define FLAG_UNUSED_%s\s+%s // Unused Flag' % (k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, k
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_SALTGATE_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x4091(\s+)0x4091 // Unused Var', r'#define VAR_SALTGATE_STATE\1      0x4091 // Ashen Requiem: 0 north gate shut, 1 open', s)
    assert n == 1
wr('include/constants/vars.h', s)

ng = rd('src/new_game.c')
if 'FLAG_HIDE_DEX_IN_GYM' not in ng:
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_DOCKS_CORIN);\n', '    FlagSet(FLAG_HIDE_DOCKS_CORIN);\n    FlagSet(FLAG_HIDE_DEX_IN_GYM);\n')

# ---------------- trainers ----------------
op = rd('include/constants/opponents.h')
if 'TRAINER_SMUGGLER_BOONE' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_DEX_HARROW_1                858\n',
         '#define TRAINER_DEX_HARROW_1                858\n'
         '#define TRAINER_SMUGGLER_BOONE              859\n'
         '#define TRAINER_SMUGGLER_RIKA               860\n'
         '#define TRAINER_SMUGGLER_TACK               861\n'
         '#define TRAINER_DOCKHAND_MAEVE              862\n'
         '#define TRAINER_DOCKHAND_OTTO               863\n')
    edit('include/constants/opponents.h', '#define TRAINERS_COUNT_EMERALD     859', '#define TRAINERS_COUNT_EMERALD     864')

PARTY = '''
/* Saltgate Docks smugglers (badge 1 gate). Cap 14, route trainers <= 12. */
=== TRAINER_SMUGGLER_BOONE ===
Name: BOONE
Class: Hiker
Pic: Hiker
Gender: Male
Music: Suspicious
Double Battle: No
AI: Basic Trainer

Poochyena
Level: 8
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

Nickit
Level: 9
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

=== TRAINER_SMUGGLER_RIKA ===
Name: RIKA
Class: Beauty
Pic: Beauty
Gender: Female
Music: Suspicious
Double Battle: No
AI: Basic Trainer

Purrloin
Level: 9
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

Trubbish
Level: 9
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

=== TRAINER_SMUGGLER_TACK ===
Name: TACK
Class: Fisherman
Pic: Fisherman
Gender: Male
Music: Suspicious
Double Battle: No
AI: Basic Trainer

Magikarp
Level: 8
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

Tentacool
Level: 10
IVs: 10 HP / 10 Atk / 10 Def / 10 SpA / 10 SpD / 10 Spe

/* Dex Harrow's gym trainers */
=== TRAINER_DOCKHAND_MAEVE ===
Name: MAEVE
Class: Swimmer F
Pic: Swimmer F
Gender: Female
Music: Swimmer
Double Battle: No
AI: Basic Trainer

Wooper
Level: 10
IVs: 15 HP / 15 Atk / 15 Def / 15 SpA / 15 SpD / 15 Spe

Wingull
Level: 11
IVs: 15 HP / 15 Atk / 15 Def / 15 SpA / 15 SpD / 15 Spe

=== TRAINER_DOCKHAND_OTTO ===
Name: OTTO
Class: Sailor
Pic: Sailor
Gender: Male
Music: Male
Double Battle: No
AI: Basic Trainer

Buizel
Level: 11
IVs: 15 HP / 15 Atk / 15 Def / 15 SpA / 15 SpD / 15 Spe

Clauncher
Level: 11
IVs: 15 HP / 15 Atk / 15 Def / 15 SpA / 15 SpD / 15 Spe
'''
tp = rd('src/data/trainers.party')
if 'TRAINER_SMUGGLER_BOONE' not in tp:
    wr('src/data/trainers.party', tp + PARTY)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json'))
grp = we['wild_encounter_groups'][0]
def mon(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
entry = {'map': 'MAP_SALTGATE_DOCKS', 'base_label': 'gSaltgateDocks',
         'land_mons': {'encounter_rate': 20, 'mons': [
             mon(4, 5, 'TRUBBISH'), mon(4, 5, 'POOCHYENA'), mon(5, 6, 'WINGULL'), mon(4, 6, 'SKWOVET'),
             mon(5, 6, 'TRUBBISH'), mon(5, 7, 'NICKIT'), mon(5, 7, 'GRIMER'), mon(6, 7, 'LITLEO'),
             mon(6, 7, 'POOCHYENA'), mon(6, 7, 'WINGULL'), mon(7, 8, 'SALANDIT'), mon(7, 8, 'LARVESTA')]},
         'water_mons': {'encounter_rate': 4, 'mons': [
             mon(10, 20, 'TENTACOOL'), mon(10, 20, 'WINGULL'), mon(15, 20, 'TENTACOOL'), mon(20, 25, 'PELIPPER'), mon(20, 25, 'GRIMER')]},
         'fishing_mons': {'encounter_rate': 30, 'mons': [
             mon(5, 10, 'MAGIKARP'), mon(5, 10, 'TENTACOOL'),
             mon(10, 20, 'MAGIKARP'), mon(10, 20, 'FINNEON'), mon(10, 20, 'CHEWTLE'),
             mon(20, 30, 'TENTACOOL'), mon(20, 30, 'FINNEON'), mon(20, 30, 'CHEWTLE'), mon(25, 30, 'GRIMER'), mon(25, 30, 'DHELMISE')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_SALTGATE_DOCKS'] + [entry]
wj('src/data/wild_encounters.json', we)
print('ok')
