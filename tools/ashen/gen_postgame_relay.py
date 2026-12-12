"""Ashen Requiem postgame: the HALCYON RELAY, the power plant under the Spire district that runs HALCYON NET, and the
STATIC's last job. Run from repo root. Re-runnable.

From story 39 the Spire district's harbor door (12,32) opens (HalcyonSpire OnLoad puts the door back; gen_boards keeps it
boarded otherwise) -> RELAY_ENTRANCE (New Mauville entrance layout): the Static's camp. Their operator WIRE opens the inner
door (VAR_RELAY_STATE 1) -> RELAY_INSIDE (New Mauville inside layout, its blue/green barrier switch puzzle as vanilla):
the drives at the main generator hold everything HALCYON NET logged.
  BURN: Covenant burners are in there to set the drives alight ("the lies burn with the city"). SISTER KINDLE, Maelis's
    second, stands at the generator (ancient paradox POKeMON). Beat her -> the overloaded generator arcs and RAIKOU appears.
  SEAL: HALCYON's chief network engineer ORIN HASK is wiping the drives before the inquiry can read them (future paradox
    POKeMON). Beat him -> the wipe stops; MAGEARNA, HALCYON's prototype, steps out of a server cabinet.
  Either way the Static gets the records. Back at the camp DEMON (the man from the player's flat, the Static's founder)
  is waiting and gives ROTOM, the ghost in Halcyon's network.
"""
import json, re, os, sys, subprocess

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- flags / var ----------------
FLAGS = {0x2A9: ('FLAG_HIDE_RELAY_BURN', 'Relay people only after the BURN'),
         0x2AA: ('FLAG_HIDE_RELAY_SEAL', 'Relay people only after the SEAL'),
         0x2AB: ('FLAG_HIDE_RELAY_KINDLE', 'Sister Kindle at the generator (BURN, until beaten)'),
         0x2AC: ('FLAG_HIDE_RELAY_HASK', 'Orin Hask at the generator (SEAL, until beaten)'),
         0x2AD: ('FLAG_HIDE_RELAY_RAIKOU', 'Raikou at the generator (BURN, after Kindle, until caught)'),
         0x2AE: ('FLAG_HIDE_RELAY_MAGEARNA', 'Magearna at the generator (SEAL, after Hask, until caught)'),
         0x2AF: ('FLAG_ASHEN_RELAY_BOSS_BEATEN', 'beat Kindle (BURN) or Hask (SEAL) in the Relay'),
         0x2B0: ('FLAG_ASHEN_RAIKOU_CAUGHT', 'caught Raikou in the Relay'),
         0x2B1: ('FLAG_ASHEN_MAGEARNA_CAUGHT', 'caught Magearna in the Relay'),
         0x2B2: ('FLAG_HIDE_RELAY_DEMON', 'Demon at the Static camp (after the boss)'),
         0x2B3: ('FLAG_ASHEN_RELAY_ROTOM', 'got Rotom from Demon')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
s = rd('include/constants/vars.h')
if 'VAR_RELAY_STATE' not in s:
    s, n = re.subn(r'#define VAR_UNUSED_0x40F7\s+0x40F7 // Unused Var',
                   '#define %-48s 0x40F7 // Ashen Requiem: 1 = the Static opened the Relay\'s inner door' % 'VAR_RELAY_STATE', s)
    assert n == 1
wr('include/constants/vars.h', s)

# ---------------- trainers (recycled vanilla Route 123 trainers) ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    out += IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
    return out
def block(name, cls, pic, gender, music, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\n\n' % (name, cls, pic, gender, music)
            + '\n'.join(mons))

TRAINERS = [
    ('TRAINER_BRAXTON', 'TRAINER_RELAY_CINDER', 'Halcyon Relay (BURN: Covenant burner)',
     block('CINDER', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Houndstone', 80, 24), mon('Torkoal', 80, 24, None, 'Drought'), mon('Armarouge', 81, 24, 'Glowing Rad Stim')])),
    ('TRAINER_DAVIS', 'TRAINER_RELAY_SOOTH', 'Halcyon Relay (BURN: Covenant burner)',
     block('SOOTH', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Mismagius', 80, 24), mon('Magmortar', 80, 24), mon('Ceruledge', 81, 24, 'Glowing Core Shard')])),
    ('TRAINER_JAZMYN', 'TRAINER_RELAY_ONEIL', 'Halcyon Relay (SEAL: Halcyon wipe crew)',
     block('ONEIL', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', 'Male', 'Suspicious', [
         mon('Magnezone', 80, 24), mon('Klinklang', 80, 24), mon('Porygon2', 81, 24, 'Eviolite')])),
    ('TRAINER_JONAS', 'TRAINER_RELAY_PRAKASH', 'Halcyon Relay (SEAL: Halcyon wipe crew)',
     block('PRAKASH', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Bronzong', 80, 24), mon('Eelektross', 80, 24), mon('Vikavolt', 81, 24, 'Life Orb')])),
    ('TRAINER_KAYLEY', 'TRAINER_RELAY_KINDLE', 'Halcyon Relay generator (BURN: Sister Kindle)',
     block('KINDLE', 'Channeler Frlg', 'Channeler Frlg', 'Female', 'Suspicious', [
         mon('Flutter Mane', 84, 31, 'Booster Energy', 'Protosynthesis', 'Timid', ('Moonblast', 'Shadow Ball', 'Mystical Fire', 'Calm Mind')),
         mon('Slither Wing', 84, 31, 'Heavy-Duty Boots', 'Protosynthesis', 'Adamant', ('First Impression', 'Close Combat', 'Flare Blitz', 'U-turn')),
         mon('Houndoom', 84, 31, 'Glowing Rad Stim', 'Flash Fire', 'Timid', ('Dark Pulse', 'Fire Blast', 'Sludge Bomb', 'Nasty Plot')),
         mon('Skeledirge', 85, 31, 'Leftovers', 'Unaware', 'Bold', ('Torch Song', 'Shadow Ball', 'Slack Off', 'Earth Power')),
         mon('Great Tusk', 85, 31, 'Booster Energy', 'Protosynthesis', 'Jolly', ('Headlong Rush', 'Close Combat', 'Ice Spinner', 'Rapid Spin')),
         mon('Roaring Moon', 86, 31, 'Molten Core Shard', 'Protosynthesis', 'Jolly', ('Dragon Dance', 'Knock Off', 'Acrobatics', 'Earthquake'))])),
    ('TRAINER_KINDRA', 'TRAINER_RELAY_HASK', 'Halcyon Relay generator (SEAL: Orin Hask, chief network engineer)',
     block('HASK', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Porygon-Z', 84, 31, 'Choice Specs', 'Adaptability', 'Modest', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Shadow Ball')),
         mon('Rotom-Wash', 84, 31, 'Leftovers', 'Levitate', 'Bold', ('Hydro Pump', 'Volt Switch', 'Will-O-Wisp', 'Pain Split')),
         mon('Iron Moth', 84, 31, 'Booster Energy', 'Quark Drive', 'Timid', ('Fiery Dance', 'Sludge Wave', 'Energy Ball', 'Psychic')),
         mon('Magnezone', 85, 31, 'Air Balloon', 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Body Press', 'Volt Switch')),
         mon('Iron Hands', 85, 31, 'Assault Vest', 'Quark Drive', 'Adamant', ('Drain Punch', 'Wild Charge', 'Ice Punch', 'Fake Out')),
         mon('Iron Valiant', 86, 31, 'Glowing Core Shard', 'Quark Drive', 'Timid', ('Moonblast', 'Close Combat', 'Shadow Ball', 'Calm Mind'))])),
]
tp = rd('src/data/trainers.party')
for const, alias, where, body in TRAINERS:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])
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

# ---------------- maps ----------------
def obj(lid, gfx, x, y, move, script, flag='0', elev=3, ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype, 'trainer_sight_or_berry_tree_id': sight,
            'script': script, 'flag': flag}
def item(lid, x, y, itm, flag):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': 3,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
B, S = 'FLAG_HIDE_RELAY_BURN', 'FLAG_HIDE_RELAY_SEAL'
T = lambda x, y, gfx, move, alias, script, flag, sight: obj(
    'LOCALID_' + alias[8:], gfx, x, y, move, script, flag, ttype='TRAINER_TYPE_NORMAL', sight=str(sight))
head = lambda mid, name, layout: {'id': mid, 'name': name, 'layout': layout, 'music': 'MUS_AQUA_MAGMA_HIDEOUT',
    'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_HALCYON_RELAY', 'requires_flash': False, 'weather': 'WEATHER_NONE',
    'map_type': 'MAP_TYPE_UNDERGROUND', 'allow_cycling': False, 'allow_escaping': True, 'allow_running': True,
    'show_map_name': True, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None}

h = head('MAP_RELAY_ENTRANCE', 'Relay_Entrance', 'LAYOUT_NEW_MAUVILLE_ENTRANCE')
h.update({'object_events': [
        obj('LOCALID_RELAY_WIRE', 'OBJ_EVENT_GFX_SCIENTIST_1', 2, 3, 'MOVEMENT_TYPE_FACE_RIGHT', 'Relay_Entrance_EventScript_Wire'),
        obj('LOCALID_RELAY_LOOKOUT', 'OBJ_EVENT_GFX_GIRL_3', 6, 4, 'MOVEMENT_TYPE_FACE_LEFT', 'Relay_Entrance_EventScript_Lookout'),
        obj('LOCALID_RELAY_DEMON', 'OBJ_EVENT_GFX_SCIENTIST_1', 6, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Relay_Entrance_EventScript_Demon',
            'FLAG_HIDE_RELAY_DEMON')],
    'warp_events': [{'x': 4, 'y': 6, 'elevation': 0, 'dest_map': 'MAP_HALCYON_SPIRE', 'dest_warp_id': 'WARP_ID_RELAY'},
                    {'x': 4, 'y': 1, 'elevation': 0, 'dest_map': 'MAP_RELAY_INSIDE', 'dest_warp_id': '0'}],
    'coord_events': [{'type': 'trigger', 'x': 4, 'y': 2, 'elevation': 0, 'var': 'VAR_RELAY_STATE', 'var_value': '0',
                      'script': 'Relay_Entrance_EventScript_Door'}],
    'bg_events': []})
wj('data/maps/Relay_Entrance/map.json', h)

v = json.load(open('data/maps/NewMauville_Inside/map.json'))
h = head('MAP_RELAY_INSIDE', 'Relay_Inside', 'LAYOUT_NEW_MAUVILLE_INSIDE')
h.update({'object_events': [
        item('LOCALID_RELAY_CELL_BATTERY', 32, 25, 'ITEM_CELL_BATTERY', 'FLAG_ITEM_NEW_MAUVILLE_ULTRA_BALL'),
        item('LOCALID_RELAY_MAGNET', 16, 22, 'ITEM_MAGNET', 'FLAG_ITEM_NEW_MAUVILLE_ESCAPE_ROPE'),
        item('LOCALID_RELAY_ASH_CANDY', 39, 4, 'ITEM_MOLTEN_ASH_CANDY', 'FLAG_ITEM_NEW_MAUVILLE_THUNDER_STONE'),
        item('LOCALID_RELAY_ELECTRIC_SEED', 17, 10, 'ITEM_ELECTRIC_SEED', 'FLAG_ITEM_NEW_MAUVILLE_FULL_HEAL'),
        item('LOCALID_RELAY_BOOSTER', 2, 11, 'ITEM_BOOSTER_ENERGY', 'FLAG_ITEM_NEW_MAUVILLE_PARALYZE_HEAL'),
        # BURN
        T(33, 23, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_RELAY_CINDER', 'Relay_Inside_EventScript_Cinder', B, 3),
        T(19, 19, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_RELAY_SOOTH', 'Relay_Inside_EventScript_Sooth', B, 3),
        obj('LOCALID_RELAY_KINDLE', 'OBJ_EVENT_GFX_HEX_MANIAC', 33, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'Relay_Inside_EventScript_Kindle',
            'FLAG_HIDE_RELAY_KINDLE'),
        obj('LOCALID_RELAY_RAIKOU', 'OBJ_EVENT_GFX_SPECIES(RAIKOU)', 33, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'Relay_Inside_EventScript_Raikou',
            'FLAG_HIDE_RELAY_RAIKOU'),
        # SEAL
        T(33, 23, 'OBJ_EVENT_GFX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_RELAY_ONEIL', 'Relay_Inside_EventScript_Oneil', S, 3),
        T(19, 19, 'OBJ_EVENT_GFX_SCIENTIST_1', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_RELAY_PRAKASH', 'Relay_Inside_EventScript_Prakash', S, 3),
        obj('LOCALID_RELAY_HASK', 'OBJ_EVENT_GFX_SCIENTIST_1', 33, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'Relay_Inside_EventScript_Hask',
            'FLAG_HIDE_RELAY_HASK'),
        obj('LOCALID_RELAY_MAGEARNA', 'OBJ_EVENT_GFX_SPECIES(MAGEARNA)', 33, 6, 'MOVEMENT_TYPE_FACE_DOWN',
            'Relay_Inside_EventScript_Magearna', 'FLAG_HIDE_RELAY_MAGEARNA')],
    'warp_events': [{'x': 32, 'y': 33, 'elevation': 0, 'dest_map': 'MAP_RELAY_ENTRANCE', 'dest_warp_id': '1'}],
    'coord_events': [dict(c, script=c['script'].replace('NewMauville_Inside', 'Relay_Inside'))
                     for c in v['coord_events'] if 'RedButton' not in c['script']],
    'bg_events': [dict(b, script='Relay_Inside_EventScript_Generator') for b in v['bg_events']]})
wj('data/maps/Relay_Inside/map.json', h)

# the Spire district's harbor door (12,32): a warp to the Relay, boarded until story 39
p = 'data/maps/HalcyonSpire/map.json'; d = json.load(open(p))
d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_RELAY_ENTRANCE'] + \
    [{'x': 12, 'y': 32, 'elevation': 0, 'dest_map': 'MAP_RELAY_ENTRANCE', 'dest_warp_id': '0'}]
wid = len(d['warp_events']) - 1
wj(p, d)
for m in ('Relay_Entrance',):
    q = 'data/maps/%s/map.json' % m; e = json.load(open(q))
    for w in e['warp_events']:
        if w['dest_map'] == 'MAP_HALCYON_SPIRE': w['dest_warp_id'] = str(wid)
    wj(q, e)

mg = json.load(open('data/maps/map_groups.json'))
for m in ('Relay_Entrance', 'Relay_Inside'):
    if m not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(m)
wj('data/maps/map_groups.json', mg)
anchor = '\t.include "data/maps/Mirewood_PumpHouse/scripts.inc"\n'
for m in ('Relay_Entrance', 'Relay_Inside'):
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % m
    if inc not in rd('data/event_scripts.s'):
        edit('data/event_scripts.s', anchor, anchor + inc)
    anchor = inc
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_HALCYON_RELAY' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_HALCYON_RELAY', 'name': 'HALCYON RELAY'})
wj('src/data/region_map/region_map_sections.json', rs)

# gen_boards: keep the harbor door boarded (the OnLoad script opens it)
p = 'tools/ashen/gen_boards.py'
s = rd(p)
if "LAYOUT_LILYCOVE_CITY" not in s:
    edit(p, "    warped.get('LAYOUT_GARDENSHADE', set()).discard((8, 1))\n",
         "    warped.get('LAYOUT_GARDENSHADE', set()).discard((8, 1))\n"
         "    warped.get('LAYOUT_LILYCOVE_CITY', set()).discard((12, 32))   # the Relay door, opened at story 39 the same way\n")

# ---------------- wild: the network's ghosts ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
t = {'map': 'MAP_RELAY_INSIDE', 'base_label': 'gRelay_Inside',
     'land_mons': {'encounter_rate': 20, 'mons': [wm(*m) for m in [
         (66, 68, 'MAGNETON'), (66, 68, 'ELECTRODE'), (66, 69, 'PORYGON2'), (66, 69, 'KLINKLANG'), (67, 69, 'ROTOM'), (67, 69, 'BRONZONG'),
         (67, 70, 'EELEKTROSS'), (67, 70, 'VIKAVOLT'), (68, 70, 'MAGNEZONE'), (68, 70, 'PAWMOT'), (70, 70, 'PORYGON_Z'), (70, 71, 'BELLIBOLT')]]},
     'hidden_mons': {'encounter_rate': 0, 'mons': [wm(66, 68, 'CHARJABUG'), wm(66, 68, 'TADBULB'), wm(66, 68, 'PORYGON')]}}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_RELAY_INSIDE'] + [t]
wj('src/data/wild_encounters.json', we)
print('ok, harbor warp id', wid)
