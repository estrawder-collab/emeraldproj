"""Ashen Requiem finale generator: the League (the vanilla Ever Grande League maps, re-cast: entered from the Core's
south path), four Elites, Champion Aurel Thane, the Hall of Fame (Ilse records you), the post-credits epilogue in the
Halcyon Spire and the Requiem choice with Maelis at the Core. Run once from repo root after gen_badge10.py."""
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




def setmap(name, fn):
    p = 'data/maps/%s/map.json' % name; d = json.load(open(p)); fn(d); wj(p, d)

LEAGUE = ['EverGrandeCity_PokemonLeague_1F', 'EverGrandeCity_Hall5', 'EverGrandeCity_SidneysRoom', 'EverGrandeCity_Hall1',
          'EverGrandeCity_PhoebesRoom', 'EverGrandeCity_Hall2', 'EverGrandeCity_GlaciasRoom', 'EverGrandeCity_Hall3',
          'EverGrandeCity_DrakesRoom', 'EverGrandeCity_Hall4', 'EverGrandeCity_ChampionsRoom', 'EverGrandeCity_HallOfFame']
for n in LEAGUE:
    setmap(n, lambda d: d.update({'region_map_section': 'MAPSEC_THE_CORE'}))

# The Core's south arrow path (vanilla Jagged Pass exit) -> League lobby, and back.
def core(d):
    d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F'] + \
        [warp(20, 41, 'MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F', 0), warp(21, 41, 'MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F', 1)]
    for o in d['object_events']:
        if o['local_id'] == 'LOCALID_CORE_ILSE': o['flag'] = 'FLAG_HIDE_CORE_ILSE'
    d['bg_events'] = [b for b in d['bg_events'] if b['script'] != 'TheCore_EventScript_LeagueSign'] + \
        [sign(23, 40, 'TheCore_EventScript_LeagueSign', 'BG_EVENT_PLAYER_FACING_ANY')]
setmap('TheCore', core)
def lobby(d):
    for w in d['warp_events'][:2]:
        w['dest_map'] = 'MAP_THE_CORE'; w['dest_warp_id'] = '2'
    d['warp_events'][1]['dest_warp_id'] = '3'
    d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_2F']
setmap('EverGrandeCity_PokemonLeague_1F', lobby)
def champ(d):
    for o in d['object_events']:
        if o['local_id'] == 'LOCALID_CHAMPIONS_ROOM_WALLACE': o['graphics_id'] = 'OBJ_EVENT_GFX_STEVEN'
        if o['local_id'] == 'LOCALID_CHAMPIONS_ROOM_RIVAL': o['graphics_id'] = 'OBJ_EVENT_GFX_EXPERT_F'
        if o['local_id'] == 'LOCALID_CHAMPIONS_ROOM_BIRCH': o['graphics_id'] = 'OBJ_EVENT_GFX_ANABEL'
setmap('EverGrandeCity_ChampionsRoom', champ)
def hof(d):
    for o in d['object_events']: o['graphics_id'] = 'OBJ_EVENT_GFX_EXPERT_F'
setmap('EverGrandeCity_HallOfFame', hof)

# Epilogue Wren outside the Spire clinic (hidden by FLAG_TEMP_2 except at story 37).
def spire(d):
    d['object_events'] = [o for o in d['object_events'] if o['local_id'] != 'LOCALID_SPIRE_EPILOGUE_WREN'] + \
        [obj('LOCALID_SPIRE_EPILOGUE_WREN', 'OBJ_EVENT_GFX_BOY_2', 25, 15, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_TEMP_2')]
setmap('HalcyonSpire', spire)

# After the credits, continue outside the Halcyon Spire clinic instead of Littleroot.
pb = rd('src/post_battle_event_funcs.c')
if 'HEAL_LOCATION_HALCYON_SPIRE_CLINIC' not in pb:
    edit('src/post_battle_event_funcs.c', """    if (gSaveBlock2Ptr->playerGender == MALE)
        SetContinueGameWarpToHealLocation(HEAL_LOCATION_LITTLEROOT_TOWN_BRENDANS_HOUSE_2F);
    else
        SetContinueGameWarpToHealLocation(HEAL_LOCATION_LITTLEROOT_TOWN_MAYS_HOUSE_2F);
""", """    // Ashen Requiem: the epilogue starts outside the Halcyon Spire clinic.
    SetContinueGameWarpToHealLocation(HEAL_LOCATION_HALCYON_SPIRE_CLINIC);
""")

FLAGS = {0x26B: ('FLAG_REQUIEM_BURN', 'Requiem choice: let Maelis burn the Core (new city, postgame wasteland)'),
         0x26C: ('FLAG_REQUIEM_SEAL', 'Requiem choice: seal the Core (city restored, postgame rebuilding)'),
         0x26D: ('FLAG_HIDE_CORE_ILSE', 'Ilse at the Core summit (gone to the League after badge 10)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k), '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- the Elites and the Champion ----------------
def T(const, alias, where, name, cls, pic, gender, music, mons, **kw):
    return (const, alias, where, trainer(const, name, cls, pic, gender, music, mons, **kw))
def E(m, lv, it, mv, ab, nat): return mon(m, lv, 28, it, mv, ('Ability: ' + ab, 'Nature: ' + nat))
RECYCLE = [
 T('TRAINER_SIDNEY', 'TRAINER_ELITE_SABLE', 'League Elite 1 (Dark)', 'SABLE', 'Elite Four', 'Elite Four Sidney', 'Male', 'Elite Four', [
   E('Umbreon', 70, 'Leftovers', ('Foul Play', 'Wish', 'Protect', 'Toxic'), 'Synchronize', 'Calm'),
   E('Krookodile', 70, 'Choice Scarf', ('Earthquake', 'Knock Off', 'Stone Edge', 'Close Combat'), 'Intimidate', 'Jolly'),
   E('Sharpedo', 70, 'Life Orb', ('Crunch', 'Waterfall', 'Protect', 'Psychic Fangs'), 'Speed Boost', 'Adamant'),
   E('Absol', 71, 'Scope Lens', ('Night Slash', 'Psycho Cut', 'Sucker Punch', 'Swords Dance'), 'Super Luck', 'Jolly'),
   E('Zoroark', 71, 'Life Orb', ('Night Daze', 'Flamethrower', 'Focus Blast', 'Nasty Plot'), 'Illusion', 'Timid')],
   ai='Smart Trainer', extra=('Mugshot: Purple',)),
 T('TRAINER_PHOEBE', 'TRAINER_ELITE_MOIRA', 'League Elite 2 (Ghost)', 'MOIRA', 'Elite Four', 'Elite Four Phoebe', 'Female', 'Elite Four', [
   E('Froslass', 71, 'Focus Sash', ('Poltergeist', 'Ice Beam', 'Spikes', 'Destiny Bond'), 'Cursed Body', 'Timid'),
   E('Gengar', 71, 'Life Orb', ('Shadow Ball', 'Sludge Bomb', 'Focus Blast', 'Thunderbolt'), 'Cursed Body', 'Timid'),
   E('Ceruledge', 71, 'Sitrus Berry', ('Bitter Blade', 'Poltergeist', 'Shadow Sneak', 'Swords Dance'), 'Weak Armor', 'Adamant'),
   E('Dragapult', 72, 'Choice Band', ('Dragon Darts', 'Phantom Force', 'U-turn', 'Sucker Punch'), 'Infiltrator', 'Jolly'),
   E('Dusknoir', 72, 'Leftovers', ('Poltergeist', 'Earthquake', 'Will-O-Wisp', 'Pain Split'), 'Frisk', 'Impish')],
   ai='Smart Trainer', extra=('Mugshot: Green',)),
 T('TRAINER_GLACIA', 'TRAINER_ELITE_VERA', 'League Elite 3 (Ice)', 'VERA', 'Elite Four', 'Elite Four Glacia', 'Female', 'Elite Four', [
   E('Abomasnow', 72, 'Light Clay', ('Aurora Veil', 'Blizzard', 'Giga Drain', 'Ice Shard'), 'Snow Warning', 'Quiet'),
   E('Cloyster', 72, 'Focus Sash', ('Shell Smash', 'Icicle Spear', 'Rock Blast', 'Ice Shard'), 'Skill Link', 'Adamant'),
   E('Lapras', 72, 'Leftovers', ('Freeze-Dry', 'Hydro Pump', 'Thunderbolt', 'Sparkling Aria'), 'Water Absorb', 'Modest'),
   E('Mamoswine', 72, 'Life Orb', ('Icicle Crash', 'Earthquake', 'Ice Shard', 'Stone Edge'), 'Thick Fat', 'Adamant'),
   E('Baxcalibur', 73, 'Sitrus Berry', ('Glaive Rush', 'Icicle Crash', 'Earthquake', 'Dragon Dance'), 'Thermal Exchange', 'Jolly')],
   ai='Smart Trainer', extra=('Mugshot: Pink',)),
 T('TRAINER_DRAKE', 'TRAINER_ELITE_VARRICK', 'League Elite 4 (Dragon)', 'VARRICK', 'Elite Four', 'Elite Four Drake', 'Male', 'Elite Four', [
   E('Haxorus', 73, 'Focus Sash', ('Outrage', 'Earthquake', 'Poison Jab', 'Dragon Dance'), 'Mold Breaker', 'Jolly'),
   E('Kommo-o', 73, 'Throat Spray', ('Clangorous Soul', 'Clanging Scales', 'Aura Sphere', 'Flamethrower'), 'Bulletproof', 'Timid'),
   E('Goodra', 73, 'Assault Vest', ('Draco Meteor', 'Fire Blast', 'Sludge Bomb', 'Thunderbolt'), 'Sap Sipper', 'Modest'),
   E('Dragonite', 73, 'Heavy-Duty Boots', ('Extreme Speed', 'Outrage', 'Earthquake', 'Dragon Dance'), 'Multiscale', 'Adamant'),
   E('Salamence', 74, 'Life Orb', ('Draco Meteor', 'Flamethrower', 'Hydro Pump', 'Roost'), 'Intimidate', 'Modest')],
   ai='Smart Trainer', extra=('Mugshot: Blue',)),
 T('TRAINER_WALLACE', 'TRAINER_CHAMPION_AUREL', 'League Champion', 'AUREL', 'Champion', 'Steven', 'Male', 'Male', [
   mon('Genesect', 73, 31, 'Choice Scarf', ('U-turn', 'Iron Head', 'Flamethrower', 'Thunderbolt'), ('Ability: Download', 'Nature: Naive')),
   mon('Kingambit', 74, 31, 'Leftovers', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance'), ('Ability: Supreme Overlord', 'Nature: Adamant')),
   mon('Archaludon', 74, 31, 'Assault Vest', ('Electro Shot', 'Draco Meteor', 'Flash Cannon', 'Body Press'), ('Ability: Stamina', 'Nature: Modest')),
   mon('Porygon-Z', 73, 31, 'Choice Specs', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Trick'), ('Ability: Adaptability', 'Nature: Modest')),
   mon('Metagross', 74, 31, 'Life Orb', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'), ('Ability: Clear Body', 'Nature: Adamant')),
   mon('Magnezone', 75, 31, 'Leftovers', ('Thunderbolt', 'Flash Cannon', 'Body Press', 'Iron Defense'),
       ('Ability: Sturdy', 'Nature: Modest', 'EVs: 252 HP / 252 SpA / 6 Def'))],
   ai='Smart Trainer', extra=('Mugshot: Yellow',)),
]
tp = rd('src/data/trainers.party')
for const, alias, _, block in RECYCLE:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    note = '/* Ashen Requiem: re-cast as %s */\n' % alias
    tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if 'TRAINER_CHAMPION_AUREL' not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ',
         ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in RECYCLE) + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in RECYCLE:
    if alias not in doc: doc += '| %s | %s | %s (same role, re-cast; vanilla room scripts) |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)
print('ok')
