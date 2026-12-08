"""Ashen Requiem badge 5 chapter generator: Old Highway (Route 113 layout), Lanternrow (Fallarbor layout),
Vesper Lane's gym (Mossdeep gym layout) and the Core flashback (Space Center 1F layout).
Run once from repo root after gen_badge4.py. Overwrites the generated maps' map.json files."""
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

# ---------------- Glassfields: roadblock on the old highway ----------------
GF = 'Glassfields_EventScript_'
p = 'data/maps/Glassfields/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['map'] != 'MAP_OLD_HIGHWAY'] + [{'map': 'MAP_OLD_HIGHWAY', 'offset': 0, 'direction': 'left'}]
d['object_events'] = [o for o in d['object_events'] if not o['local_id'].startswith('LOCALID_GLASS_ROADBLOCK')] + [
    obj('LOCALID_GLASS_ROADBLOCK_1', 'OBJ_EVENT_GFX_HIKER', 2, 8, 'MOVEMENT_TYPE_FACE_RIGHT', GF + 'RoadblockWorker', 'FLAG_HIDE_GLASS_ROADBLOCK'),
    obj('LOCALID_GLASS_ROADBLOCK_2', 'OBJ_EVENT_GFX_HIKER', 2, 10, 'MOVEMENT_TYPE_FACE_RIGHT', GF + 'RoadblockWorker', 'FLAG_HIDE_GLASS_ROADBLOCK')]
d['coord_events'] = [c for c in d['coord_events'] if c['script'] != GF + 'Roadblock'] + \
    [coord(4, y, 'VAR_HIGHWAY_STATE', 0, GF + 'Roadblock') for y in (8, 9, 10)]
wj(p, d)

# ---------------- Old Highway (Route 113) ----------------
OH = 'OldHighway_EventScript_'
van = json.load(open('data/maps/Route113/map.json'))
m = header('MAP_OLD_HIGHWAY', 'OldHighway', 'LAYOUT_ROUTE113', 'MUS_ROUTE113', 'MAPSEC_OLD_HIGHWAY',
           'WEATHER_VOLCANIC_ASH', 'MAP_TYPE_ROUTE', cycling=True, show=True,
           conns=[{'map': 'MAP_LANTERNROW', 'offset': 0, 'direction': 'left'},
                  {'map': 'MAP_GLASSFIELDS', 'offset': 0, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_HIGHWAY_WYATT', 'OBJ_EVENT_GFX_MANIAC', 82, 7, 'MOVEMENT_TYPE_FACE_DOWN', OH + 'Wyatt', trainer=True, sight=3),
    obj('LOCALID_HIGHWAY_LUNG', 'OBJ_EVENT_GFX_NINJA_BOY', 72, 11, 'MOVEMENT_TYPE_FACE_UP', OH + 'Lung', trainer=True, sight=2),
    obj('LOCALID_HIGHWAY_JAYLEN', 'OBJ_EVENT_GFX_YOUNGSTER', 62, 8, 'MOVEMENT_TYPE_FACE_DOWN', OH + 'Jaylen', trainer=True, sight=3),
    obj('LOCALID_HIGHWAY_DILLON', 'OBJ_EVENT_GFX_YOUNGSTER', 21, 11, 'MOVEMENT_TYPE_FACE_DOWN_AND_LEFT', OH + 'Dillon', trainer=True, sight=3),
    obj('LOCALID_HIGHWAY_SOPHIE', 'OBJ_EVENT_GFX_PICNICKER', 7, 6, 'MOVEMENT_TYPE_WALK_DOWN_AND_UP', OH + 'Sophie', ry=1, trainer=True, sight=6),
    obj('LOCALID_HIGHWAY_COBY', 'OBJ_EVENT_GFX_MAN_5', 7, 13, 'MOVEMENT_TYPE_WALK_UP_AND_DOWN', OH + 'Coby', ry=1, trainer=True, sight=6),
    obj('LOCALID_HIGHWAY_DRIFTER', 'OBJ_EVENT_GFX_GENTLEMAN', 36, 10, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', OH + 'Drifter', ry=1),
    obj('LOCALID_HIGHWAY_KID', 'OBJ_EVENT_GFX_NINJA_BOY', 66, 12, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', OH + 'Kid', rx=1),
] + [dict(o, x=83, y=5) if (o['x'], o['y']) == (79, 5) else o for o in keep_objs(van, ('ITEM_BALL',), 'LOCALID_HIGHWAY')]
m['warp_events'] = []
m['coord_events'] = []
m['bg_events'] = [sign(85, 6, OH + 'EastSign'), sign(12, 9, OH + 'WestSign'), sign(58, 4, OH + 'AshTip'),
                  sign(31, 5, OH + 'WorkshopSign'), sign(33, 5, OH + 'WorkshopDoor')] + \
                 [b for b in van['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/OldHighway/map.json', m)

# ---------------- Lanternrow (Fallarbor) ----------------
L = 'Lanternrow_EventScript_'
m = header('MAP_LANTERNROW', 'Lanternrow', 'LAYOUT_FALLARBOR_TOWN', 'MUS_FALLARBOR', 'MAPSEC_LANTERNROW',
           'WEATHER_NONE', 'MAP_TYPE_TOWN', cycling=True, show=True,
           conns=[{'map': 'MAP_OLD_HIGHWAY', 'offset': 0, 'direction': 'right'}])
m['object_events'] = [
    obj('LOCALID_LANTERN_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 15, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_LANTERN_CORIN'),
    obj('LOCALID_LANTERN_HERALD', 'OBJ_EVENT_GFX_HEX_MANIAC', 13, 10, 'MOVEMENT_TYPE_FACE_RIGHT', '0x0', 'FLAG_HIDE_LANTERN_HERALD'),
    obj('LOCALID_LANTERN_WREN', 'OBJ_EVENT_GFX_BOY_2', 12, 12, 'MOVEMENT_TYPE_FACE_DOWN', L + 'Wren', 'FLAG_HIDE_LANTERN_WREN'),
    obj('LOCALID_LANTERN_SELLER', 'OBJ_EVENT_GFX_GIRL_1', 8, 11, 'MOVEMENT_TYPE_FACE_DOWN', L + 'LanternSeller'),
    obj('LOCALID_LANTERN_TRADER', 'OBJ_EVENT_GFX_EXPERT_M', 11, 9, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', L + 'Trader', rx=1),
    obj('LOCALID_LANTERN_GENT', 'OBJ_EVENT_GFX_GENTLEMAN', 11, 15, 'MOVEMENT_TYPE_WANDER_UP_AND_DOWN', L + 'Gentleman', ry=1),
    obj('LOCALID_LANTERN_PREACHER', 'OBJ_EVENT_GFX_MANIAC', 3, 10, 'MOVEMENT_TYPE_FACE_RIGHT', L + 'Preacher')]
m['warp_events'] = [warp(8, 7, 'MAP_LANTERNROW_GYM', 0), warp(14, 7, 'MAP_LANTERNROW_CLINIC', 0),
                    warp(15, 15, 'MAP_LANTERNROW_MART', 0), warp(6, 17, 'MAP_LANTERNROW_PRESS', 0),
                    warp(1, 6, 'MAP_LANTERNROW_TUTOR', 0)]
m['coord_events'] = [coord(18, y, 'VAR_ASHEN_STORY', 15, L + 'CorinScene') for y in range(6, 15)]
m['bg_events'] = [sign(10, 11, L + 'TownSign'), sign(6, 8, L + 'GymSign'), sign(3, 7, L + 'TutorSign'),
                  sign(15, 7, 'Common_EventScript_ShowPokemonCenterSign'), sign(16, 7, 'Common_EventScript_ShowPokemonCenterSign'),
                  sign(16, 15, 'Common_EventScript_ShowPokemartSign'), sign(17, 15, 'Common_EventScript_ShowPokemartSign'),
                  ] + [b for b in json.load(open('data/maps/FallarborTown/map.json'))['bg_events'] if b['type'] == 'hidden_item']
wj('data/maps/Lanternrow/map.json', m)

interior('MAP_LANTERNROW_CLINIC', 'Lanternrow_Clinic', 'LAYOUT_POKEMON_CENTER_1F', 'MUS_POKE_CENTER', 'MAPSEC_LANTERNROW',
         [obj('LOCALID_LANTERN_NURSE', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Lanternrow_Clinic_EventScript_Nurse'),
          obj('LOCALID_LANTERN_CLINIC_PATRON', 'OBJ_EVENT_GFX_BEAUTY', 3, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Lanternrow_Clinic_EventScript_Patron')],
         [warp(7, 8, 'MAP_LANTERNROW', 1), warp(6, 8, 'MAP_LANTERNROW', 1)])
interior('MAP_LANTERNROW_MART', 'Lanternrow_Mart', 'LAYOUT_MART', 'MUS_POKE_MART', 'MAPSEC_LANTERNROW',
         [obj('LOCALID_LANTERN_MART_CLERK', 'OBJ_EVENT_GFX_MART_EMPLOYEE', 1, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Lanternrow_Mart_EventScript_Clerk'),
          obj('LOCALID_LANTERN_MART_SHOPPER', 'OBJ_EVENT_GFX_WOMAN_4', 5, 5, 'MOVEMENT_TYPE_WANDER_AROUND', 'Lanternrow_Mart_EventScript_Shopper', rx=1, ry=1)],
         [warp(3, 7, 'MAP_LANTERNROW', 2), warp(4, 7, 'MAP_LANTERNROW', 2)])
vp = json.load(open('data/maps/FallarborTown_CozmosHouse/map.json'))
interior('MAP_LANTERNROW_PRESS', 'Lanternrow_Press', vp['layout'], 'MUS_FALLARBOR', 'MAPSEC_LANTERNROW',
         [obj('LOCALID_PRESS_EDITOR', 'OBJ_EVENT_GFX_REPORTER_M', 2, 3, 'MOVEMENT_TYPE_FACE_DOWN', 'Lanternrow_Press_EventScript_Editor'),
          obj('LOCALID_PRESS_TYPESETTER', 'OBJ_EVENT_GFX_REPORTER_F', 6, 3, 'MOVEMENT_TYPE_FACE_LEFT', 'Lanternrow_Press_EventScript_Typesetter')],
         [dict(w, dest_map='MAP_LANTERNROW', dest_warp_id='3') for w in vp['warp_events']])
vt = json.load(open('data/maps/FallarborTown_MoveRelearnersHouse/map.json'))
interior('MAP_LANTERNROW_TUTOR', 'Lanternrow_Tutor', vt['layout'], 'MUS_FALLARBOR', 'MAPSEC_LANTERNROW',
         [obj('LOCALID_LANTERN_TUTOR', 'OBJ_EVENT_GFX_FAT_MAN', 4, 4, 'MOVEMENT_TYPE_FACE_DOWN', 'Lanternrow_Tutor_EventScript_Tutor')],
         [dict(w, dest_map='MAP_LANTERNROW', dest_warp_id='4') for w in vt['warp_events']])

# ---------------- Vesper's gym (Mossdeep gym layout, rotating statues) ----------------
GY = 'Lanternrow_Gym_EventScript_'
v = json.load(open('data/maps/MossdeepCity_Gym/map.json'))
objs = []
for o in v['object_events']:
    o = copy.deepcopy(o)
    s = o['script']
    if s == 'MossdeepCity_Gym_EventScript_TateAndLiza':
        if o['graphics_id'] == 'OBJ_EVENT_GFX_TATE':
            o.update(graphics_id='OBJ_EVENT_GFX_PHOEBE', script=GY + 'Vesper', local_id='LOCALID_LANTERN_GYM_VESPER')
        else:
            o.update(graphics_id='OBJ_EVENT_GFX_LASS', script=GY + 'Apprentice', local_id='LOCALID_LANTERN_GYM_APPRENTICE')
    elif s.startswith('MossdeepCity_Gym_EventScript_'):
        o['script'] = s.replace('MossdeepCity_Gym_', 'Lanternrow_Gym_')
    objs.append(o)
warps = []
for w in v['warp_events']:
    w = dict(w)
    if w['dest_map'] == 'MAP_MOSSDEEP_CITY': w.update(dest_map='MAP_LANTERNROW', dest_warp_id='0')
    else: w['dest_map'] = 'MAP_LANTERNROW_GYM'
    warps.append(w)
coords = [dict(c, script=c['script'].replace('MossdeepCity_Gym_', 'Lanternrow_Gym_')) for c in v['coord_events']]
bgs = [dict(b, script=GY + 'Statue') for b in v['bg_events']]
h = header('MAP_LANTERNROW_GYM', 'Lanternrow_Gym', 'LAYOUT_MOSSDEEP_CITY_GYM', 'MUS_GYM', 'MAPSEC_LANTERNROW', 'WEATHER_NONE', 'MAP_TYPE_INDOOR')
h.update({'object_events': objs, 'warp_events': warps, 'coord_events': coords, 'bg_events': bgs})
wj('data/maps/Lanternrow_Gym/map.json', h)

# ---------------- the Core flashback (Space Center 1F layout, sepia tint) ----------------
CM = 'CoreMemory_EventScript_'
interior('MAP_CORE_MEMORY', 'CoreMemory', 'LAYOUT_MOSSDEEP_CITY_SPACE_CENTER_1F', 'MUS_NONE', 'MAPSEC_THE_CORE',
         [obj('LOCALID_MEMORY_PARENT', 'OBJ_EVENT_GFX_SCIENTIST_1', 2, 2, 'MOVEMENT_TYPE_FACE_UP', '0x0'),
          obj('LOCALID_MEMORY_COWORKER', 'OBJ_EVENT_GFX_SCIENTIST_2', 8, 3, 'MOVEMENT_TYPE_FACE_LEFT', '0x0'),
          obj('LOCALID_MEMORY_TECH', 'OBJ_EVENT_GFX_SCIENTIST_1', 15, 2, 'MOVEMENT_TYPE_FACE_UP', '0x0')],
         [warp(7, 9, 'MAP_LANTERNROW_GYM', 0)])

# ---------------- groups, includes, sections, heal ----------------
NEW = ['OldHighway', 'Lanternrow', 'Lanternrow_Clinic', 'Lanternrow_Mart', 'Lanternrow_Press', 'Lanternrow_Tutor',
       'Lanternrow_Gym', 'CoreMemory']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheKiln_Gym_B1F/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_OLD_HIGHWAY', 'OLD HIGHWAY'), ('MAPSEC_LANTERNROW', 'LANTERNROW'), ('MAPSEC_THE_CORE', 'THE CORE')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_LANTERNROW_CLINIC' for h in hl['heal_locations']):
    hl['heal_locations'].append({'id': 'HEAL_LOCATION_LANTERNROW_CLINIC', 'map': 'MAP_LANTERNROW', 'x': 14, 'y': 8,
                                 'respawn_map': 'MAP_LANTERNROW_CLINIC', 'respawn_npc': 'LOCALID_LANTERN_NURSE'})
wj('src/data/heal_locations.json', hl)

# ---------------- flags / vars ----------------
FLAGS = {0x49: ('FLAG_HIDE_GLASS_ROADBLOCK', "Bram's crew clearing slag on the old highway (gone after badge 4)"),
         0x4A: ('FLAG_HIDE_LANTERN_CORIN', 'Corin in Lanternrow (only during the arrival scene)'),
         0x4B: ('FLAG_HIDE_LANTERN_HERALD', 'Covenant herald in Lanternrow (only during the arrival scene)'),
         0x4C: ('FLAG_HIDE_LANTERN_WREN', 'Wren in Lanternrow (appears after the Corin scene)'),
         0x4D: ('FLAG_DEFEATED_LANTERNROW_GYM', 'beat Vesper Lane')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    hx = '0x%X' % k
    s, n = re.subn(r'#define FLAG_UNUSED_%s\s+%s // Unused Flag' % ('0x%03X' % k, hx), '#define %s %s // Ashen Requiem: %s' % (name, hx, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_HIGHWAY_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x40A1(\s+)0x40A1 // Unused var', r'#define VAR_HIGHWAY_STATE\1 0x40A1 // Ashen Requiem: 0 old highway blocked, 1 open (badge 4)', s)
    assert n == 1
wr('include/constants/vars.h', s)
if 'FLAG_HIDE_LANTERN_CORIN' not in rd('src/new_game.c'):
    edit('src/new_game.c', '    FlagSet(FLAG_HIDE_KILN_GYM_BRAM);\n',
         '    FlagSet(FLAG_HIDE_KILN_GYM_BRAM);\n    FlagSet(FLAG_HIDE_LANTERN_CORIN);\n    FlagSet(FLAG_HIDE_LANTERN_HERALD);\n'
         '    FlagSet(FLAG_HIDE_LANTERN_WREN);\n')

# ---------------- recycled trainers ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
CORIN_COMMON = [mon('Murkrow', 33, 20, None, ('Wing Attack', 'Pursuit', 'Haze', 'Night Shade')),
                mon('Sneasel', 34, 20, None, ('Ice Shard', 'Feint Attack', 'Quick Attack', 'Metal Claw')),
                mon('Pupitar', 34, 20, 'Oran Berry', ('Rock Slide', 'Crunch', 'Iron Defense', 'Bulldoze'))]
GYM = lambda c, a, n, cls, pic, g, mons: T(c, a, 'Lanternrow gym', n, cls, pic, g, 'Intense', mons)
RECYCLE = [
 T('TRAINER_WYATT', 'TRAINER_HIGHWAY_WYATT', 'Old Highway', 'WYATT', 'Pokemaniac', 'Pokemaniac', 'Male', 'Suspicious',
   [mon('Lairon', 33), mon('Rhyhorn', 33)]),
 T('TRAINER_LUNG', 'TRAINER_HIGHWAY_LUNG', 'Old Highway', 'LUNG', 'Ninja Boy', 'Ninja Boy', 'Male', 'Hiker',
   [mon('Gligar', 32), mon('Ninjask', 33)]),
 T('TRAINER_JAYLEN', 'TRAINER_HIGHWAY_JAYLEN', 'Old Highway', 'JAYLEN', 'Youngster', 'Youngster', 'Male', 'Male',
   [mon('Skarmory', 33), mon('Spinda', 32)]),
 T('TRAINER_DILLON', 'TRAINER_HIGHWAY_DILLON', 'Old Highway', 'DILLON', 'Youngster', 'Youngster', 'Male', 'Male',
   [mon('Sandslash', 33), mon('Swellow', 33)]),
 T('TRAINER_SOPHIE', 'TRAINER_HIGHWAY_SOPHIE', 'Old Highway', 'SOPHIE', 'Picnicker', 'Picnicker', 'Female', 'Girl',
   [mon('Spinda', 32), mon('Grumpig', 33), mon('Cherrim', 33)]),
 T('TRAINER_COBY', 'TRAINER_HIGHWAY_COBY', 'Old Highway', 'COBY', 'Triathlete', 'Cycling Triathlete M', 'Male', 'Male',
   [mon('Skarmory', 33), mon('Pelipper', 34)]),
 T('TRAINER_BRENDAN_ROUTE_110_MUDKIP', 'TRAINER_CORIN_LANTERN_TINKATUFF', 'Lanternrow (player chose Litwick)', 'CORIN', 'Rival', 'Youngster', 'Male', 'Male',
   CORIN_COMMON + [mon('Tinkatuff', 35, 25, 'Sitrus Berry', ('Brutal Swing', 'Metal Claw', 'Fairy Wind', 'Rock Smash'))], ai='Smart Trainer'),
 T('TRAINER_BRENDAN_ROUTE_110_TREECKO', 'TRAINER_CORIN_LANTERN_LAMPENT', 'Lanternrow (player chose Shroodle or Tinkatink)', 'CORIN', 'Rival', 'Youngster', 'Male', 'Male',
   CORIN_COMMON + [mon('Lampent', 35, 25, 'Sitrus Berry', ('Flame Burst', 'Hex', 'Will-O-Wisp', 'Minimize'))], ai='Smart Trainer'),
 GYM('TRAINER_PRESTON', 'TRAINER_LANTERN_GYM_PRESTON', 'PRESTON', 'Psychic', 'Psychic M', 'Male', [mon('Kadabra', 34, 15), mon('Natu', 33, 15)]),
 GYM('TRAINER_BLAKE', 'TRAINER_LANTERN_GYM_BLAKE', 'BLAKE', 'Psychic', 'Psychic M', 'Male', [mon('Meditite', 34, 15), mon('Solosis', 34, 15)]),
 GYM('TRAINER_MAURA', 'TRAINER_LANTERN_GYM_MAURA', 'MAURA', 'Psychic', 'Psychic F', 'Female', [mon('Kirlia', 35, 15)]),
 GYM('TRAINER_SAMANTHA', 'TRAINER_LANTERN_GYM_SAMANTHA', 'SAMANTHA', 'Psychic', 'Psychic F', 'Female', [mon('Gothorita', 34, 15), mon('Chimecho', 34, 15)]),
 GYM('TRAINER_VIRGIL', 'TRAINER_LANTERN_GYM_VIRGIL', 'VIRGIL', 'Psychic', 'Psychic M', 'Male', [mon('Grumpig', 35, 15)]),
 GYM('TRAINER_HANNAH', 'TRAINER_LANTERN_GYM_HANNAH', 'HANNAH', 'Psychic', 'Psychic F', 'Female', [mon('Espurr', 34, 15), mon('Indeedee', 35, 15)]),
 GYM('TRAINER_NATE', 'TRAINER_LANTERN_GYM_NATE', 'NATE', 'Gentleman', 'Gentleman', 'Male', [mon('Slowpoke', 34, 15), mon('Hypno', 35, 15)]),
 GYM('TRAINER_SYLVIA', 'TRAINER_LANTERN_GYM_SYLVIA', 'SYLVIA', 'Hex Maniac', 'Hex Maniac', 'Female', [mon('Duskull', 34, 15), mon('Xatu', 35, 15)]),
 GYM('TRAINER_CLIFFORD', 'TRAINER_LANTERN_GYM_CLIFFORD', 'CLIFFORD', 'Gentleman', 'Gentleman', 'Male', [mon('Girafarig', 35, 15)]),
 GYM('TRAINER_MACEY', 'TRAINER_LANTERN_GYM_MACEY', 'MACEY', 'Psychic', 'Psychic F', 'Female', [mon('Swoobat', 35, 15)]),
 GYM('TRAINER_KATHLEEN', 'TRAINER_LANTERN_GYM_KATHLEEN', 'KATHLEEN', 'Hex Maniac', 'Hex Maniac', 'Female', [mon('Mime Jr.', 34, 15), mon('Beheeyem', 35, 15)]),
 GYM('TRAINER_NICHOLAS', 'TRAINER_LANTERN_GYM_NICHOLAS', 'NICHOLAS', 'Psychic', 'Psychic M', 'Male', [mon('Wobbuffet', 35, 15)]),
 T('TRAINER_MAXIE_MAGMA_HIDEOUT', 'TRAINER_VESPER_LANE_1', 'Lanternrow gym leader', 'VESPER', 'Leader', 'Leader Sabrina Frlg', 'Female', 'Female',
   [mon('Xatu', 35, 25, 'Sitrus Berry', ('Psychic', 'Air Slash', 'Confuse Ray', 'Future Sight'), ('Ability: Magic Bounce', 'Nature: Timid')),
    mon('Grumpig', 36, 25, 'Leftovers', ('Psychic', 'Power Gem', 'Calm Mind', 'Rest'), ('Ability: Thick Fat', 'Nature: Modest')),
    mon('Medicham', 36, 25, 'Black Belt', ('High Jump Kick', 'Zen Headbutt', 'Bullet Punch', 'Ice Punch'), ('Ability: Pure Power', 'Nature: Jolly')),
    mon('Farigiraf', 37, 25, 'Sitrus Berry', ('Twin Beam', 'Hyper Voice', 'Calm Mind', 'Thunderbolt'), ('Ability: Armor Tail', 'Nature: Modest')),
    mon('Espeon', 37, 25, 'Twisted Spoon', ('Psychic', 'Shadow Ball', 'Dazzling Gleam', 'Morning Sun'), ('Ability: Magic Bounce', 'Nature: Timid')),
    mon('Hatterene', 38, 31, 'Life Orb', ('Psychic', 'Dazzling Gleam', 'Mystical Fire', 'Calm Mind'),
        ('Ability: Magic Bounce', 'Nature: Modest', 'EVs: 252 HP / 252 SpA / 6 SpD'))],
   ai='Smart Trainer', extra=('Starting Status: Psychic Terrain',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_VESPER_LANE_1' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_BRAM_HOLLOWAY_1            TRAINER_MAXIE_MT_CHIMNEY\n',
         '#define TRAINER_BRAM_HOLLOWAY_1            TRAINER_MAXIE_MT_CHIMNEY\n' +
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE))
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- wild encounters ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
hw = {'map': 'MAP_OLD_HIGHWAY', 'base_label': 'gOldHighway',
      'land_mons': {'encounter_rate': 20, 'mons': [
          wm(31, 32, 'SPINDA'), wm(31, 32, 'SANDSHREW'), wm(31, 33, 'SKARMORY'), wm(31, 33, 'NATU'),
          wm(32, 33, 'GLIGAR'), wm(32, 33, 'SLUGMA'), wm(32, 34, 'NOCTOWL'), wm(32, 34, 'ESPURR'),
          wm(33, 34, 'CHINGLING'), wm(33, 34, 'MUNNA'), wm(34, 34, 'SIGILYPH'), wm(34, 35, 'GOTHITA')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_OLD_HIGHWAY'] + [hw]
wj('src/data/wild_encounters.json', we)
print('ok')
