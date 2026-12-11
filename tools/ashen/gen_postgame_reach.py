"""Ashen Requiem postgame: NORTH REACH, the road north of Brineworks that the Requiem choice changes.
Run from repo root (after gen_postgame_rematch.py). Re-runnable: everything it writes is keyed and replaced.

North Reach = Route 115 layout, joined to Brineworks' top edge at offset 0 (the vanilla Rustboro <-> Route 115 seam).
A fence on Brineworks' north road (coord triggers, VAR_NORTH_REACH_STATE 0) turns you back until story 39.

  BURN ending: the fire ran north along the old coolant line. Grey ash tint (fieldmap.c) and falling ash; the COVENANT
    lays the first hearth of NEW CINDERHALL by the beach; Halcyon scavengers dig Core glass out of the burnt woods.
    CALLOWAY (fled the Spire) is in the grove at the top selling the glass. Beat him -> HO-OH lands in the ash.
  SEAL ending: clean, full colour. Lantern Press volunteers plant a sapling per name, a rebuild crew, Fern's students
    testing the soil. CALLOWAY is in the grove with a stack of HALCYON land deeds. Beat him -> CELEBI in the regrown grove.
  The wild table differs too: MAP_NORTH_REACH holds the BURN set; after the SEAL GetCurrentMapWildMonHeaderId
  (wild_encounter.c) reads the unused vanilla MAP_ROUTE115 entry, which this script fills with the regrown set.
"""
import json, re, os, struct

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

def obj(lid, gfx, x, y, move, script, flag='0', elev=3, rx=0, ry=0, ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev,
            'movement_type': move, 'movement_range_x': rx, 'movement_range_y': ry,
            'trainer_type': ttype, 'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag, elev=3):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': elev,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
def sign(x, y, script, elev=0):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': elev, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}

# ---------------- flags / var ----------------
FLAGS = {0x293: ('FLAG_HIDE_REACH_BURN', 'North Reach people only after the BURN (set/cleared on transition)'),
         0x294: ('FLAG_HIDE_REACH_SEAL', 'North Reach people only after the SEAL (set/cleared on transition)'),
         0x295: ('FLAG_HIDE_REACH_CALLOWAY_BURN', 'Calloway in the burnt grove (BURN, until beaten)'),
         0x296: ('FLAG_HIDE_REACH_CALLOWAY_SEAL', 'Calloway in the regrown grove (SEAL, until beaten)'),
         0x297: ('FLAG_HIDE_REACH_HO_OH', 'Ho-Oh in the grove (BURN, after Calloway, until caught)'),
         0x298: ('FLAG_HIDE_REACH_CELEBI', 'Celebi in the grove (SEAL, after Calloway, until caught)'),
         0x299: ('FLAG_ASHEN_REACH_CALLOWAY_BEATEN', 'beat Calloway in North Reach (either ending)'),
         0x29A: ('FLAG_ASHEN_HO_OH_CAUGHT', 'caught Ho-Oh in North Reach'),
         0x29B: ('FLAG_ASHEN_CELEBI_CAUGHT', 'caught Celebi in North Reach')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_NORTH_REACH_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x40B8\s+0x40B8 // Unused Var',
                   '#define VAR_NORTH_REACH_STATE                            0x40B8 // Ashen Requiem: 1 = Brineworks north fence open (story 39)', s)
    assert n == 1
wr('include/constants/vars.h', s)

# ---------------- trainers (recycled vanilla Route 114/115 trainers, none in gRematchTable) ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    out += IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
    return out
def block(name, cls, pic, gender, music, mons, ai='Smart Trainer'):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: %s\n\n' % (name, cls, pic, gender, music, ai)
            + '\n'.join(mons))

def calloway(items):
    return block('CALLOWAY', 'Team Rocket Frlg', 'Rich Boy', 'Male', 'Rich', [
        mon('Klefki', 83, 31, 'Light Clay', 'Prankster', 'Bold', ('Reflect', 'Light Screen', 'Thunder Wave', 'Play Rough')),
        mon('Magnezone', 84, 31, items[0], 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Tri Attack')),
        mon('Bronzong', 84, 31, items[1], 'Levitate', 'Relaxed', ('Gyro Ball', 'Earthquake', 'Trick Room', 'Stealth Rock')),
        mon('Porygon-Z', 84, 31, items[2], 'Adaptability', 'Modest', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Nasty Plot')),
        mon('Gholdengo', 85, 31, items[3], 'Good as Gold', 'Timid', ('Make It Rain', 'Shadow Ball', 'Thunderbolt', 'Nasty Plot')),
        mon('Metagross', 85, 31, 'Sitrus Berry', 'Clear Body', 'Adamant', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'))])

TRAINERS = [  # (vanilla slot, alias, where, party block)
    ('TRAINER_HECTOR', 'TRAINER_REACH_FLINT', 'North Reach (BURN: Halcyon scavenger)',
     block('FLINT', 'Ruin Maniac', 'Ruin Maniac', 'Male', 'Hiker', [
         mon('Excadrill', 78, 24, 'Glowing Core Shard'), mon('Glimmora', 77, 24), mon('Klawf', 78, 24)])),
    ('TRAINER_KYRA', 'TRAINER_REACH_VESTA', 'North Reach (BURN: Covenant settler)',
     block('VESTA', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Mismagius', 78, 24), mon('Houndstone', 78, 24), mon('Ceruledge', 79, 24, 'Glowing Rad Tonic')])),
    ('TRAINER_KOICHI', 'TRAINER_REACH_GRIT', 'North Reach (BURN: Halcyon scavenger)',
     block('GRIT', 'Hiker', 'Hiker', 'Male', 'Hiker', [
         mon('Coalossal', 79, 24, 'Glowing Rad Stim'), mon('Sandaconda', 79, 24), mon('Golurk', 80, 24)])),
    ('TRAINER_HELENE', 'TRAINER_REACH_PIPPA', 'North Reach (SEAL: Lantern Press volunteer)',
     block('PIPPA', 'Picnicker', 'Picnicker', 'Female', 'Girl', [
         mon('Lilligant', 78, 24), mon('Comfey', 78, 24), mon('Sawsbuck', 79, 24, 'Leftovers')])),
    ('TRAINER_ALIX', 'TRAINER_REACH_MASON', 'North Reach (SEAL: rebuild crew)',
     block('MASON', 'Hiker', 'Hiker', 'Male', 'Hiker', [
         mon('Conkeldurr', 79, 24, 'Flame Orb'), mon('Copperajah', 79, 24), mon('Garganacl', 80, 24)])),
    ('TRAINER_MARLENE', 'TRAINER_REACH_OKORO', 'North Reach (SEAL: Fern\'s student)',
     block('OKORO', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Intense', [
         mon('Florges', 79, 24), mon('Tsareena', 80, 24), mon('Breloom', 80, 24, 'Toxic Orb')])),
    ('TRAINER_JAIDEN', 'TRAINER_CALLOWAY_REACH_BURN', 'North Reach grove (BURN: Calloway, selling Core glass)',
     calloway(('Molten Core Shard', 'Molten Rad Tonic', 'Molten Rad Stim', 'Glowing Core Shard'))),
    ('TRAINER_LENNY', 'TRAINER_CALLOWAY_REACH_SEAL', 'North Reach grove (SEAL: Calloway, selling land deeds)',
     calloway(('Choice Specs', 'Leftovers', 'Life Orb', 'Choice Scarf'))),
]
tp = rd('src/data/trainers.party')
for const, alias, where, body in TRAINERS:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])   # the next block's note: keep it
    if tail: j -= len(tail.group(0))
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    pre = tp[:i]
    if pre.endswith(note): pre = pre[:-len(note)]
    tp = pre + note + '=== %s ===\n' % const + body.rstrip('\n') + '\n\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in TRAINERS if alias not in op)
if add: edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in TRAINERS:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- the layout: the Meteor Falls mouth (27,37) becomes cliff (no cave behind it) ----------------
L = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}['LAYOUT_ROUTE115']
W = L['width']; p = L['blockdata_filepath']; b = bytearray(open(p, 'rb').read())
struct.pack_into('<H', b, (37 * W + 27) * 2, 613 | (1 << 10))   # the cliff base beside it, solid, elevation 0
open(p, 'wb').write(b)

# ---------------- North Reach ----------------
T = lambda x, y, gfx, move, alias, script, flag, sight, rx=0, ry=0: obj(
    'LOCALID_' + alias[8:], gfx, x, y, move, script, flag, rx=rx, ry=ry, ttype='TRAINER_TYPE_NORMAL', sight=str(sight))
B, S = 'FLAG_HIDE_REACH_BURN', 'FLAG_HIDE_REACH_SEAL'
v = json.load(open('data/maps/Route115/map.json'))
berries = [o for o in v['object_events'] if 'BERRY_TREE' in o['graphics_id']]
for o in berries: o['local_id'] = 'LOCALID_REACH_' + o['trainer_sight_or_berry_tree_id'][len('BERRY_TREE_ROUTE_115_'):]
objs = berries + [
    obj('LOCALID_REACH_ROCK', 'OBJ_EVENT_GFX_BREAKABLE_ROCK', 29, 50, 'MOVEMENT_TYPE_LOOK_AROUND', 'EventScript_RockSmash',
        'FLAG_TEMP_11', rx=1, ry=1),
    item('LOCALID_REACH_MAX_REVIVE', 20, 60, 'ITEM_MAX_REVIVE', 'FLAG_ITEM_ROUTE_115_SUPER_POTION'),
    item('LOCALID_REACH_BOOTS', 18, 7, 'ITEM_HEAVY_DUTY_BOOTS', 'FLAG_ITEM_ROUTE_115_TM_FOCUS_PUNCH'),
    item('LOCALID_REACH_ABILITY_CAPSULE', 23, 29, 'ITEM_ABILITY_CAPSULE', 'FLAG_ITEM_ROUTE_115_IRON'),
    item('LOCALID_REACH_FULL_RESTORE', 31, 56, 'ITEM_FULL_RESTORE', 'FLAG_ITEM_ROUTE_115_GREAT_BALL'),
    item('LOCALID_REACH_ASH_CANDY', 26, 67, 'ITEM_GLOWING_ASH_CANDY', 'FLAG_ITEM_ROUTE_115_PP_UP'),
    item('LOCALID_REACH_LEFTOVERS', 12, 14, 'ITEM_LEFTOVERS', 'FLAG_ITEM_ROUTE_115_HEAL_POWDER'),
    # BURN
    T(24, 62, 'OBJ_EVENT_GFX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN_AND_RIGHT', 'TRAINER_REACH_FLINT', 'NorthReach_EventScript_Flint', B, 4),
    T(15, 50, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_WALK_IN_PLACE_DOWN', 'TRAINER_REACH_VESTA', 'NorthReach_EventScript_Vesta', B, 3),
    T(19, 15, 'OBJ_EVENT_GFX_HIKER', 'MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT', 'TRAINER_REACH_GRIT', 'NorthReach_EventScript_Grit', B, 2, rx=5),
    obj('LOCALID_REACH_ELDER', 'OBJ_EVENT_GFX_OLD_WOMAN', 18, 66, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_Elder', B),
    obj('LOCALID_REACH_SETTLER', 'OBJ_EVENT_GFX_HEX_MANIAC', 14, 62, 'MOVEMENT_TYPE_WANDER_AROUND', 'NorthReach_EventScript_Settler', B, rx=1, ry=1),
    obj('LOCALID_REACH_CALLOWAY_BURN', 'OBJ_EVENT_GFX_RICH_BOY', 13, 7, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_CallowayBurn',
        'FLAG_HIDE_REACH_CALLOWAY_BURN'),
    obj('LOCALID_REACH_HO_OH', 'OBJ_EVENT_GFX_SPECIES(HO_OH)', 13, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_HoOh',
        'FLAG_HIDE_REACH_HO_OH'),
    # SEAL
    T(28, 62, 'OBJ_EVENT_GFX_PICNICKER', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_REACH_PIPPA', 'NorthReach_EventScript_Pippa', S, 3),
    T(27, 53, 'OBJ_EVENT_GFX_HIKER', 'MOVEMENT_TYPE_FACE_UP_AND_LEFT', 'TRAINER_REACH_MASON', 'NorthReach_EventScript_Mason', S, 4),
    T(5, 15, 'OBJ_EVENT_GFX_SCIENTIST_1', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_REACH_OKORO', 'NorthReach_EventScript_Okoro', S, 6),
    obj('LOCALID_REACH_VOLUNTEER', 'OBJ_EVENT_GFX_WOMAN_2', 18, 66, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_Volunteer', S),
    obj('LOCALID_REACH_SOIL_TESTER', 'OBJ_EVENT_GFX_BOY_1', 14, 62, 'MOVEMENT_TYPE_WANDER_AROUND', 'NorthReach_EventScript_SoilTester', S, rx=1, ry=1),
    obj('LOCALID_REACH_CALLOWAY_SEAL', 'OBJ_EVENT_GFX_RICH_BOY', 13, 7, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_CallowaySeal',
        'FLAG_HIDE_REACH_CALLOWAY_SEAL'),
    obj('LOCALID_REACH_CELEBI', 'OBJ_EVENT_GFX_SPECIES(CELEBI)', 13, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'NorthReach_EventScript_Celebi',
        'FLAG_HIDE_REACH_CELEBI'),
]
bgs = [b for b in v['bg_events'] if b['type'] == 'hidden_item'] + [
    sign(16, 64, 'NorthReach_EventScript_Sign'), sign(25, 38, 'NorthReach_EventScript_CaveSign', elev=3)]
h = {'id': 'MAP_NORTH_REACH', 'name': 'NorthReach', 'layout': 'LAYOUT_ROUTE115', 'music': 'MUS_ROUTE120',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_NORTH_REACH', 'requires_flash': False, 'weather': 'WEATHER_SUNNY',
     'map_type': 'MAP_TYPE_ROUTE', 'allow_cycling': True, 'allow_escaping': False, 'allow_running': True, 'show_map_name': True,
     'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': [{'map': 'MAP_BRINEWORKS', 'offset': 0, 'direction': 'down'}],
     'object_events': objs, 'warp_events': [], 'coord_events': [], 'bg_events': bgs}
wj('data/maps/NorthReach/map.json', h)

# ---------------- Brineworks: north edge joins North Reach, fenced until story 39 ----------------
p = 'data/maps/Brineworks/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['map'] != 'MAP_NORTH_REACH'] + \
    [{'map': 'MAP_NORTH_REACH', 'offset': 0, 'direction': 'up'}]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != 'Brineworks_EventScript_NorthFence'] + \
    [{'type': 'trigger', 'x': x, 'y': 1, 'elevation': 3, 'var': 'VAR_NORTH_REACH_STATE', 'var_value': '0',
      'script': 'Brineworks_EventScript_NorthFence'} for x in (2, 3, 4, 7, 8, 9, 19, 20, 21, 22, 23)]
wj(p, d)

# ---------------- groups, includes, sections ----------------
mg = json.load(open('data/maps/map_groups.json'))
if 'NorthReach' not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append('NorthReach')
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
if 'data/maps/NorthReach/scripts.inc' not in es:
    edit('data/event_scripts.s', anchor, anchor + '\t.include "data/maps/NorthReach/scripts.inc"\n')
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_NORTH_REACH' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_NORTH_REACH', 'name': 'NORTH REACH'})
wj('src/data/region_map/region_map_sections.json', rs)

# ---------------- wild encounters: BURN on MAP_NORTH_REACH, SEAL on MAP_ROUTE115 ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
def table(land, water, fish, hidden):
    return {'land_mons': {'encounter_rate': 20, 'mons': [wm(*m) for m in land]},
            'water_mons': {'encounter_rate': 4, 'mons': [wm(*m) for m in water]},
            'fishing_mons': {'encounter_rate': 30, 'mons': [wm(*m) for m in fish]},
            'hidden_mons': {'encounter_rate': 0, 'mons': [wm(*m) for m in hidden]}}
burn = table(
    [(66, 68, 'HOUNDOOM'), (66, 68, 'SALAZZLE'), (66, 69, 'TORKOAL'), (66, 69, 'MAGCARGO'), (67, 69, 'MISMAGIUS'), (67, 69, 'DUSKNOIR'),
     (67, 70, 'COALOSSAL'), (67, 70, 'GOLURK'), (68, 70, 'MAGMORTAR'), (68, 70, 'CENTISKORCH'), (70, 70, 'VOLCARONA'), (70, 71, 'TURTONATOR')],
    [(64, 66, 'TENTACRUEL'), (64, 66, 'PELIPPER'), (65, 67, 'TOXAPEX'), (66, 68, 'DRAGALGE'), (67, 69, 'GYARADOS')],
    [(58, 62, 'MAGIKARP'), (60, 63, 'SKRELP'), (62, 65, 'QWILFISH'), (62, 65, 'TENTACRUEL'), (62, 65, 'MAREANIE'),
     (64, 67, 'TOXAPEX'), (64, 67, 'DRAGALGE'), (65, 68, 'QWILFISH'), (66, 69, 'GYARADOS'), (66, 69, 'DRAGALGE')],
    [(66, 68, 'CHARCADET'), (66, 68, 'SINISTEA'), (66, 68, 'LARVESTA')])
seal = table(
    [(66, 68, 'BELLOSSOM'), (66, 68, 'LILLIGANT'), (66, 69, 'LEAVANNY'), (66, 69, 'RIBOMBEE'), (67, 69, 'VIVILLON'), (67, 69, 'COMFEY'),
     (67, 70, 'SAWSBUCK'), (67, 70, 'TROPIUS'), (68, 70, 'BRELOOM'), (68, 70, 'FLORGES'), (70, 70, 'TSAREENA'), (70, 71, 'EEVEE')],
    [(64, 66, 'AZUMARILL'), (64, 66, 'LUDICOLO'), (65, 67, 'PELIPPER'), (66, 68, 'SWANNA'), (67, 69, 'LAPRAS')],
    [(58, 62, 'MAGIKARP'), (60, 63, 'GOLDEEN'), (62, 65, 'LOTAD'), (62, 65, 'SEAKING'), (62, 65, 'LUVDISC'),
     (64, 67, 'LUDICOLO'), (64, 67, 'ALOMOMOLA'), (65, 68, 'SEAKING'), (66, 69, 'GYARADOS'), (66, 69, 'MILOTIC')],
    [(66, 68, 'APPLIN'), (66, 68, 'SMOLIV'), (66, 68, 'BOUNSWEET')])
new = [dict({'map': 'MAP_NORTH_REACH', 'base_label': 'gNorthReach'}, **burn),
       dict({'map': 'MAP_ROUTE115', 'base_label': 'gRoute115'}, **seal)]
names = {e['map'] for e in new}
idx = next(i for i, e in enumerate(grp['encounters']) if e.get('map') == 'MAP_ROUTE115')
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names]
grp['encounters'][idx:idx] = [new[1]]
grp['encounters'].append(new[0])
wj('src/data/wild_encounters.json', we)
print('ok')
