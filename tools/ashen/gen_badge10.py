"""Ashen Requiem badge 10 chapter generator: the Core lift (two cable car stations: Halcyon Spire side and crater rim,
where Corin returns), and the Core itself (Mt Chimney layout): Halcyon cement crews, Covenant zealots, Maelis, and
Ilse Marrow at the old control housing (Wonder Room). Run once from repo root after gen_badge9.py."""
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



# ---------------- Halcyon Spire: Core lift door (the old move deleter's house, 36,6) ----------------
HS = 'HalcyonSpire_EventScript_'
p = 'data/maps/HalcyonSpire/map.json'; d = json.load(open(p))
d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_CORE_LIFT_SPIRE'] + [warp(36, 6, 'MAP_CORE_LIFT_SPIRE', 0)]
LIFT_WARP = len(d['warp_events']) - 1
d['bg_events'] = [b for b in d['bg_events'] if not (b['x'] == 36 and b['y'] == 6)]
for b in d['bg_events']:
    if b['x'] == 34 and b['y'] == 6: b['script'] = HS + 'CoreLiftSign'
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != HS + 'CoreLiftClosed'] + \
    [coord(36, 7, 'VAR_ASHEN_STORY', v, HS + 'CoreLiftClosed') for v in (31, 32, 33)]
wj(p, d)

# ---------------- Core lift stations (cable car station layout) ----------------
interior('MAP_CORE_LIFT_SPIRE', 'CoreLift_Spire', 'LAYOUT_CABLE_CAR_STATION', 'MUS_CABLE_CAR', 'MAPSEC_HALCYON_SPIRE',
         [obj('LOCALID_CORE_LIFT_CAR', 'OBJ_EVENT_GFX_CABLE_CAR', 6, 3, 'MOVEMENT_TYPE_FACE_DOWN', '0x0'),
          obj('LOCALID_CORE_LIFT_OPERATOR', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 6, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'CoreLift_Spire_EventScript_Operator'),
          obj('LOCALID_CORE_LIFT_CREW', 'OBJ_EVENT_GFX_BLACK_BELT', 10, 8, 'MOVEMENT_TYPE_FACE_LEFT', 'CoreLift_Spire_EventScript_Crew')],
         [warp(6, 11, 'MAP_HALCYON_SPIRE', LIFT_WARP), warp(7, 11, 'MAP_HALCYON_SPIRE', LIFT_WARP)])
interior('MAP_CORE_LIFT_RIM', 'CoreLift_Rim', 'LAYOUT_CABLE_CAR_STATION', 'MUS_CABLE_CAR', 'MAPSEC_THE_CORE',
         [obj('LOCALID_CORE_RIM_CAR', 'OBJ_EVENT_GFX_CABLE_CAR', 6, 3, 'MOVEMENT_TYPE_FACE_DOWN', '0x0'),
          obj('LOCALID_CORE_RIM_OPERATOR', 'OBJ_EVENT_GFX_DEVON_EMPLOYEE', 6, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'CoreLift_Rim_EventScript_Operator'),
          obj('LOCALID_CORE_RIM_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 7, 10, 'MOVEMENT_TYPE_FACE_UP', '0x0', 'FLAG_HIDE_CORE_CORIN')],
         [warp(6, 11, 'MAP_THE_CORE', 0), warp(7, 11, 'MAP_THE_CORE', 1)])

# ---------------- The Core (Mt Chimney) ----------------
TC = 'TheCore_EventScript_'
m = header('MAP_THE_CORE', 'TheCore', 'LAYOUT_MT_CHIMNEY', 'MUS_MT_CHIMNEY', 'MAPSEC_THE_CORE',
           'WEATHER_VOLCANIC_ASH', 'MAP_TYPE_ROUTE', show=True, conns=[])
m['object_events'] = [
    obj('LOCALID_CORE_ILSE', 'OBJ_EVENT_GFX_EXPERT_F', 13, 6, 'MOVEMENT_TYPE_FACE_RIGHT', TC + 'Ilse'),
    obj('LOCALID_CORE_MAELIS', 'OBJ_EVENT_GFX_HEX_MANIAC', 24, 19, 'MOVEMENT_TYPE_FACE_LEFT', TC + 'Maelis'),
    obj('LOCALID_CORE_DUFF', 'OBJ_EVENT_GFX_BLACK_BELT', 9, 16, 'MOVEMENT_TYPE_FACE_RIGHT', TC + 'Duff', trainer=True, sight=3),
    obj('LOCALID_CORE_EMBER', 'OBJ_EVENT_GFX_HEX_MANIAC', 13, 16, 'MOVEMENT_TYPE_FACE_LEFT', TC + 'Ember', trainer=True, sight=3),
    obj('LOCALID_CORE_GRADY', 'OBJ_EVENT_GFX_HIKER', 12, 11, 'MOVEMENT_TYPE_FACE_LEFT', TC + 'Grady', trainer=True, sight=2),
    obj('LOCALID_CORE_SOOT', 'OBJ_EVENT_GFX_HEX_MANIAC', 27, 17, 'MOVEMENT_TYPE_FACE_UP_AND_RIGHT', TC + 'Soot', trainer=True, sight=3),
    obj('LOCALID_CORE_PIA', 'OBJ_EVENT_GFX_BLACK_BELT', 29, 7, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT', TC + 'Pia', trainer=True, sight=3),
    obj('LOCALID_CORE_ASHE', 'OBJ_EVENT_GFX_HEX_MANIAC', 7, 7, 'MOVEMENT_TYPE_FACE_RIGHT', TC + 'Ashe', trainer=True, sight=5),
    obj('LOCALID_CORE_SURVIVOR', 'OBJ_EVENT_GFX_OLD_WOMAN', 19, 39, 'MOVEMENT_TYPE_FACE_RIGHT', TC + 'Survivor'),
    obj('LOCALID_CORE_SURVEYOR', 'OBJ_EVENT_GFX_SCIENTIST_1', 31, 12, 'MOVEMENT_TYPE_FACE_LEFT', TC + 'Surveyor'),
    obj('LOCALID_CORE_MIXER', 'OBJ_EVENT_GFX_MAN_4', 32, 5, 'MOVEMENT_TYPE_FACE_LEFT', TC + 'Mixer'),
]
m['warp_events'] = [warp(17, 36, 'MAP_CORE_LIFT_RIM', 0), warp(18, 36, 'MAP_CORE_LIFT_RIM', 1)]
m['coord_events'] = []
m['bg_events'] = [sign(14, 6, TC + 'ControlHousing', 'BG_EVENT_PLAYER_FACING_ANY'), sign(24, 37, TC + 'RimSign')]
wj('data/maps/TheCore/map.json', m)

# ---------------- groups, includes, sections ----------------
NEW = ['CoreLift_Spire', 'CoreLift_Rim', 'TheCore']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/HalcyonSpire_Roof/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_THE_CORE', 'THE CORE'),):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)

FLAGS = {0x269: ('FLAG_HIDE_CORE_CORIN', 'Corin waiting in the Core rim lift station (leaves after the final rival battle)'),
         0x26A: ('FLAG_RECEIVED_TM_EARTHQUAKE_ILSE', 'TM Earthquake from Ilse Marrow')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k), '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
fm = rd('src/fieldmap.c')
if 'case MAP_THE_CORE:' not in fm:
    edit('src/fieldmap.c', '    case MAP_SPIRE_ROAD:\n', '    case MAP_SPIRE_ROAD:\n    case MAP_THE_CORE:\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
HAL = 'Team Rocket Frlg'
def corin(const, alias, starter):
    return T(const, alias, 'Core rim lift (final rival battle)', 'CORIN', 'Rival', 'Youngster', 'Male', 'Male', [
        mon('Honchkrow', 63, 28, 'Sitrus Berry', ('Night Slash', 'Brave Bird', 'Sucker Punch', 'Heat Wave'), ('Ability: Super Luck', 'Nature: Adamant')),
        mon('Houndoom', 63, 28, 'Life Orb', ('Dark Pulse', 'Fire Blast', 'Sludge Bomb', 'Nasty Plot'), ('Ability: Flash Fire', 'Nature: Timid')),
        mon('Gengar', 64, 28, 'Focus Sash', ('Shadow Ball', 'Sludge Wave', 'Focus Blast', 'Destiny Bond'), ('Ability: Cursed Body', 'Nature: Timid')),
        mon('Hydreigon', 64, 28, 'Choice Specs', ('Dark Pulse', 'Draco Meteor', 'Flamethrower', 'Earth Power'), ('Ability: Levitate', 'Nature: Modest')),
        starter,
        mon('Tyranitar', 66, 31, 'Leftovers', ('Stone Edge', 'Crunch', 'Earthquake', 'Dragon Dance'),
            ('Ability: Sand Stream', 'Nature: Adamant', 'EVs: 252 HP / 252 Atk / 6 Spe'))],
        ai='Smart Trainer')
COV = lambda c, a, n, mons: T(c, a, 'The Core (Covenant zealot)', n, 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', mons, ai='Smart Trainer')
CREW = lambda c, a, n, pic, g, mons: T(c, a, 'The Core (Halcyon cement crew)', n, HAL, pic, g, 'Suspicious', mons, ai='Smart Trainer')
RECYCLE = [
 corin('TRAINER_BRENDAN_LILYCOVE_MUDKIP', 'TRAINER_CORIN_CORE_TINKATON',
       mon('Tinkaton', 65, 28, 'Life Orb', ('Gigaton Hammer', 'Play Rough', 'Knock Off', 'Swords Dance'), ('Ability: Mold Breaker', 'Nature: Jolly'))),
 corin('TRAINER_BRENDAN_LILYCOVE_TREECKO', 'TRAINER_CORIN_CORE_CHANDELURE',
       mon('Chandelure', 65, 28, 'Choice Scarf', ('Shadow Ball', 'Flamethrower', 'Energy Ball', 'Trick'), ('Ability: Flash Fire', 'Nature: Timid'))),
 CREW('TRAINER_GRUNT_SPACE_CENTER_1', 'TRAINER_CORE_DUFF', 'DUFF', 'Rocket Grunt M Frlg', 'Male', [mon('Golem', 63, 18), mon('Excadrill', 63, 18)]),
 COV('TRAINER_GRUNT_MT_PYRE_2', 'TRAINER_CORE_EMBER', 'EMBER', [mon('Chandelure', 64, 18), mon('Houndoom', 64, 18)]),
 CREW('TRAINER_GRUNT_SPACE_CENTER_2', 'TRAINER_CORE_GRADY', 'GRADY', 'Rocket Grunt M Frlg', 'Male', [mon('Rhyperior', 64, 18), mon('Magnezone', 64, 18), mon('Bronzong', 63, 18)]),
 COV('TRAINER_GRUNT_MT_PYRE_3', 'TRAINER_CORE_SOOT', 'SOOT', [mon('Banette', 64, 18), mon('Arcanine', 64, 18)]),
 CREW('TRAINER_GRUNT_SPACE_CENTER_3', 'TRAINER_CORE_PIA', 'PIA', 'Rocket Grunt F Frlg', 'Female', [mon('Metagross', 65, 18), mon('Porygon-Z', 64, 18)]),
 COV('TRAINER_GRUNT_MT_PYRE_4', 'TRAINER_CORE_ASHE', 'ASHE', [mon('Skeledirge', 65, 18), mon('Mismagius', 64, 18), mon('Golurk', 64, 18)]),
 T('TRAINER_SHELLY_SEAFLOOR_CAVERN', 'TRAINER_ILSE_MARROW_1', 'The Core (gym leader 10)', 'ILSE', 'Leader', 'Expert F', 'Female', 'Intense',
   [mon('Weavile', 65, 25, 'Focus Sash', ('Knock Off', 'Ice Shard', 'Triple Axel', 'Swords Dance'), ('Ability: Pressure', 'Nature: Jolly')),
    mon('Gyarados', 66, 25, 'Leftovers', ('Waterfall', 'Earthquake', 'Ice Fang', 'Dragon Dance'), ('Ability: Intimidate', 'Nature: Adamant')),
    mon('Lucario', 66, 25, 'Life Orb', ('Aura Sphere', 'Flash Cannon', 'Vacuum Wave', 'Nasty Plot'), ('Ability: Inner Focus', 'Nature: Modest')),
    mon('Milotic', 66, 25, 'Leftovers', ('Scald', 'Ice Beam', 'Recover', 'Haze'), ('Ability: Marvel Scale', 'Nature: Bold')),
    mon('Garchomp', 67, 25, 'Choice Scarf', ('Earthquake', 'Outrage', 'Stone Edge', 'Fire Fang'), ('Ability: Rough Skin', 'Nature: Jolly')),
    mon('Aegislash', 68, 31, 'Leftovers', ("King's Shield", 'Shadow Ball', 'Sacred Sword', 'Shadow Sneak'),
        ('Ability: Stance Change', 'Nature: Quiet', 'EVs: 252 HP / 252 SpA / 6 Atk'))],
   ai='Smart Trainer', extra=('Starting Status: Wonder Room',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_ILSE_MARROW_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ',
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE) + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)
print('ok')
