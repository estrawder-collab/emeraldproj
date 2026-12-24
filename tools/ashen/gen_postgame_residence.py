#!/usr/bin/env python3
"""Ashen Requiem postgame: THE THANE RESIDENCE (Director Thane's house on the Spire's east terrace).

Run from the repo root, AFTER gen_spire_waterfront.py and gen_door_lines.py. Re-runnable: flags, trainers, the layout,
the map and every script block are keyed and replaced.

The villa on the east terrace (door 52,6, sign "HALCYON EXECUTIVE RESIDENCE") is shut until the Requiem. From story 39
HalcyonSpire_OnLoad puts the real door back and it opens on the Director's house (own 18x12 layout in GenericBuilding
house art: portraits, cabinets, the Director's desk with an unsent letter to MARA).
  BURN: the COVENANT has the house and is burning his papers. ASHA / BRAND / MARL, then THE HERALD (the preacher from
    LANTERNROW) at the desk -> Choice Scarf; MOLTRES lands in the villa garden outside (56,7).
  SEAL: HALCYON's liquidators are listing the house for auction. GRAVES / ELLIS / MORROW, then STEWARD HOLLIS (kept the
    house for thirty years, now burning the Director's private files himself) -> Weakness Policy; LUGIA comes down on
    the sea wall of the promenade (61,7).
Flags 0x903-0x90D (system range). Trainers recycle FELIX, MICHELLE, JULIE, DECLAN, DAISY, VIOLET, CHIP, FOSTER.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, claim_flags, replace_block
from fix_shores import git_blob, grid

# ---------------- flags ----------------
FL = {'FLAG_HIDE_RESIDENCE_BURN': 0x903, 'FLAG_HIDE_RESIDENCE_SEAL': 0x904, 'FLAG_HIDE_RESIDENCE_HERALD': 0x905,
      'FLAG_HIDE_RESIDENCE_HOLLIS': 0x906, 'FLAG_HIDE_SPIRE_MOLTRES': 0x907, 'FLAG_HIDE_SPIRE_LUGIA': 0x908,
      'FLAG_ASHEN_RESIDENCE_BOSS_BEATEN': 0x909, 'FLAG_ASHEN_MOLTRES_CAUGHT': 0x90A, 'FLAG_ASHEN_LUGIA_CAUGHT': 0x90B,
      'FLAG_ITEM_RESIDENCE_1': 0x90C, 'FLAG_ASHEN_RESIDENCE_LETTER': 0x90D}
claim_flags(FL, 'Thane Residence (gen_postgame_residence.py)')

# ---------------- trainers ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    out += IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
    return out
def block(name, cls, pic, gender, music, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\n\n'
            % (name, cls, pic, gender, music)) + '\n'.join(mons)
TRAINERS = [
    ('TRAINER_FELIX', 'TRAINER_RESIDENCE_ASHA', 'Thane Residence (BURN: Covenant kindler)',
     block('ASHA', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Mismagius', 81, 24), mon('Ninetales', 81, 24, 'Glowing Rad Stim'), mon('Typhlosion', 82, 24)])),
    ('TRAINER_MICHELLE', 'TRAINER_RESIDENCE_BRAND', 'Thane Residence (BURN: Covenant ash monk)',
     block('BRAND', 'Black Belt', 'Black Belt', 'Male', 'Intense', [
         mon('Hariyama', 81, 24), mon('Blaziken', 82, 24, 'Glowing Core Shard'), mon('Lucario', 81, 24)])),
    ('TRAINER_JULIE', 'TRAINER_RESIDENCE_MARL', 'Thane Residence (BURN: Covenant looter)',
     block('MARL', 'Ruin Maniac', 'Ruin Maniac', 'Male', 'Hiker', [
         mon('Torkoal', 81, 24), mon('Claydol', 81, 24), mon('Krookodile', 82, 24, 'Glowing Rad Tonic')])),
    ('TRAINER_DECLAN', 'TRAINER_RESIDENCE_HERALD', 'Thane Residence desk (BURN: the Covenant herald)',
     block('HERALD', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Volcarona', 84, 31, 'Molten Rad Stim', 'Flame Body', 'Timid', ('Quiver Dance', 'Fiery Dance', 'Bug Buzz', 'Giga Drain')),
         mon('Gholdengo', 84, 31, 'Choice Specs', 'Good as Gold', 'Modest', ('Make It Rain', 'Shadow Ball', 'Focus Blast', 'Trick')),
         mon('Talonflame', 85, 31, 'Heavy-Duty Boots', 'Gale Wings', 'Jolly', ('Brave Bird', 'Flare Blitz', 'Swords Dance', 'Roost')),
         mon('Mimikyu', 85, 31, 'Molten Core Shard', 'Disguise', 'Jolly', ('Play Rough', 'Shadow Claw', 'Shadow Sneak', 'Swords Dance')),
         mon('Incineroar', 85, 31, 'Sitrus Berry', 'Intimidate', 'Careful', ('Flare Blitz', 'Knock Off', 'Fake Out', 'Parting Shot')),
         mon('Armarouge', 86, 31, 'Life Orb', 'Flash Fire', 'Modest', ('Armor Cannon', 'Expanding Force', 'Aura Sphere', 'Calm Mind'))])),
    ('TRAINER_DAISY', 'TRAINER_RESIDENCE_GRAVES', 'Thane Residence (SEAL: Halcyon liquidator)',
     block('GRAVES', 'Gentleman', 'Gentleman', 'Male', 'Rich', [
         mon('Persian', 81, 24), mon('Bronzong', 81, 24, 'Leftovers'), mon('Magnezone', 82, 24)])),
    ('TRAINER_VIOLET', 'TRAINER_RESIDENCE_ELLIS', 'Thane Residence (SEAL: Halcyon appraiser)',
     block('ELLIS', 'Lady', 'Lady', 'Female', 'Rich', [
         mon('Gardevoir', 81, 24), mon('Sylveon', 81, 24), mon('Togekiss', 82, 24, 'Leftovers')])),
    ('TRAINER_CHIP', 'TRAINER_RESIDENCE_MORROW', 'Thane Residence (SEAL: Halcyon records clerk)',
     block('MORROW', 'Team Rocket Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Porygon-Z', 81, 24), mon('Rotom-Wash', 81, 24), mon('Klinklang', 82, 24, 'Sitrus Berry')])),
    ('TRAINER_FOSTER', 'TRAINER_RESIDENCE_HOLLIS', 'Thane Residence desk (SEAL: Steward Hollis)',
     block('HOLLIS', 'Gentleman', 'Gentleman', 'Male', 'Rich', [
         mon('Slowking', 84, 31, 'Assault Vest', 'Regenerator', 'Calm', ('Scald', 'Psyshock', 'Future Sight', 'Flamethrower')),
         mon('Aegislash', 84, 31, 'Leftovers', 'Stance Change', 'Quiet', ('Shadow Ball', 'Flash Cannon', 'King\'s Shield', 'Shadow Sneak')),
         mon('Hatterene', 85, 31, 'Life Orb', 'Magic Bounce', 'Quiet', ('Dazzling Gleam', 'Psychic', 'Mystical Fire', 'Trick Room')),
         mon('Kingambit', 85, 31, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
         mon('Mr. Rime', 85, 31, 'Never-Melt Ice', 'Screen Cleaner', 'Modest', ('Freeze-Dry', 'Psychic', 'Focus Blast', 'Rapid Spin')),
         mon('Grimmsnarl', 86, 31, 'Light Clay', 'Prankster', 'Careful', ('Spirit Break', 'Reflect', 'Light Screen', 'Parting Shot'))])),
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
open('src/data/trainers.party', 'w').write(tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % (a, c) for c, a, _, _ in TRAINERS if a not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for c, a, where, _ in TRAINERS:
    if a not in doc: doc += '| %s | %s | %s |\n' % (c, a, where)
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)

# ---------------- the house: 18x12, GenericBuilding art ----------------
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
H1 = grid(git_blob('data/layouts/House1/map.bin'), 10, 9)
H2 = grid(git_blob('data/layouts/House2/map.bin'), 11, 8)
W, H = 18, 12
g = [[cell(0x223)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = cell(0x205, 1, 0); g[1][x] = cell(0x20D, 1, 0); g[2][x] = cell(0x224)
for y in range(3, H): g[y][0] = cell(0x239)
def stamp(src, sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w): g[dy + j][dx + i] = raw(src[sy + j][sx + i])
stamp(H1, 0, 0, 2, 3, 0, 0)      # cabinet
stamp(H1, 2, 0, 2, 3, 2, 0)      # drawers
stamp(H1, 6, 0, 1, 2, 4, 0)      # window
stamp(H2, 5, 0, 1, 2, 5, 0)      # portrait
stamp(H1, 6, 0, 1, 2, 6, 0)      # window
stamp(H1, 2, 0, 2, 3, 7, 0)      # drawers
stamp(H2, 5, 0, 1, 2, 9, 0)      # portrait
stamp(H1, 6, 0, 1, 2, 10, 0)     # window
stamp(H1, 0, 0, 2, 3, 11, 0)     # cabinet
stamp(H1, 6, 0, 1, 2, 13, 0)     # window
stamp(H1, 2, 0, 2, 3, 14, 0)     # drawers
stamp(H1, 8, 1, 1, 2, 16, 1)     # wall plants
stamp(H1, 8, 1, 1, 2, 17, 1)
DESK = (7, 4)
stamp(H2, 4, 4, 4, 2, DESK[0], DESK[1])   # the Director's desk (chairs either side)
stamp(H2, 4, 4, 4, 2, 12, 8)              # side table
stamp(H2, 0, 6, 1, 2, 1, 9)               # plants
stamp(H2, 0, 6, 1, 2, 16, 9)
MAT = (8, H - 1)
g[H - 1][8] = cell(0x208); g[H - 1][9] = cell(0x209)
LID = 'LAYOUT_THANE_RESIDENCE'
d = 'data/layouts/ThaneResidence'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/House1/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': LID, 'name': 'ThaneResidence_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_Building',
     'secondary_tileset': 'gTileset_GenericBuilding', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- the Spire: the villa door + the legendaries outside ----------------
SP = 'data/maps/HalcyonSpire/map.json'
sj = json.load(open(SP))
DOOR = (52, 6)
sj['warp_events'] = [w for w in sj['warp_events'] if (w['x'], w['y']) != DOOR] + \
    [{'x': DOOR[0], 'y': DOOR[1], 'elevation': 0, 'dest_map': 'MAP_THANE_RESIDENCE', 'dest_warp_id': '0'}]
door_warp = len(sj['warp_events']) - 1
for b in sj['bg_events']:
    if (b['x'], b['y']) == DOOR: b['script'] = 'HalcyonSpire_EventScript_VillaDoor'
def obj(lid, gfx, x, y, move, script, flag='0', ttype='TRAINER_TYPE_NONE', sight='0', elev=3):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
MOLTRES, LUGIA = (56, 7), (61, 7)
sj['object_events'] = [o for o in sj['object_events'] if o['local_id'] not in ('LOCALID_SPIRE_MOLTRES', 'LOCALID_SPIRE_LUGIA')]
sj['object_events'] += [
    obj('LOCALID_SPIRE_MOLTRES', 'OBJ_EVENT_GFX_SPECIES(MOLTRES)', MOLTRES[0], MOLTRES[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'HalcyonSpire_EventScript_Moltres', 'FLAG_HIDE_SPIRE_MOLTRES'),
    obj('LOCALID_SPIRE_LUGIA', 'OBJ_EVENT_GFX_SPECIES(LUGIA)', LUGIA[0], LUGIA[1], 'MOVEMENT_TYPE_FACE_LEFT',
        'HalcyonSpire_EventScript_Lugia', 'FLAG_HIDE_SPIRE_LUGIA')]
wj(SP, sj)

ss = 'data/maps/HalcyonSpire/scripts.inc'
s = rd(ss)
if 'THANE RESIDENCE' not in s:
    a = 'HalcyonSpire_OnLoadEnd:\n\tend\n'
    assert s.count(a) == 1
    s = s.replace(a, '\t@ ... and the Director\'s house on the east terrace: the THANE RESIDENCE (gen_postgame_residence.py)\n'
                     '\tsetmetatile 52, 6, METATILE_Lilycove_Door, FALSE\n' + a)
    a = '\tcall HalcyonSpire_EventScript_SetBeachIlse\n'
    assert s.count(a) == 1
    s = s.replace(a, a + '\tcall HalcyonSpire_EventScript_SetResidenceLegends\n')
    open(ss, 'w').write(s)
spire_block = '''HalcyonSpire_EventScript_SetResidenceLegends::
	setflag FLAG_HIDE_SPIRE_MOLTRES
	setflag FLAG_HIDE_SPIRE_LUGIA
	goto_if_unset FLAG_ASHEN_RESIDENCE_BOSS_BEATEN, Common_EventScript_NopReturn
	call_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_ShowMoltres
	call_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_ShowLugia
	return

HalcyonSpire_EventScript_ShowMoltres::
	goto_if_set FLAG_ASHEN_MOLTRES_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_SPIRE_MOLTRES
	return

HalcyonSpire_EventScript_ShowLugia::
	goto_if_set FLAG_ASHEN_LUGIA_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_SPIRE_LUGIA
	return

HalcyonSpire_EventScript_VillaDoor::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_EventScript_VillaDoorOpen
	msgbox HalcyonSpire_Text_LockedDoor, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_VillaDoorOpen::
	msgbox HalcyonSpire_Text_VillaDoorOpen, MSGBOX_SIGN
	end

'''
for mon_, sp in (('Moltres', 'MOLTRES'), ('Lugia', 'LUGIA')):
    spire_block += '''HalcyonSpire_EventScript_%(m)s::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_%(S)s, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_%(S)s, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, HalcyonSpire_EventScript_%(m)sCaught
	msgbox HalcyonSpire_Text_%(m)sStays, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_%(m)sCaught::
	setflag FLAG_ASHEN_%(S)s_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

''' % {'m': mon_, 'S': sp}
spire_block += textblock('HalcyonSpire_Text_VillaDoorOpen', BLUE + 'The lock has been forced. The door to the Director\'s house stands open.')
spire_block += textblock('HalcyonSpire_Text_MoltresStays', BLUE + 'MOLTRES shakes the ash from its wings and settles back among the burnt roses.')
spire_block += textblock('HalcyonSpire_Text_LugiaStays', BLUE + 'LUGIA folds its wings on the sea wall and watches the water.')
replace_block(ss, 'residence', spire_block)

# ---------------- ThaneResidence map ----------------
B, S = 'FLAG_HIDE_RESIDENCE_BURN', 'FLAG_HIDE_RESIDENCE_SEAL'
BOSS = (8, 3)
def T(x, y, gfx, move, alias, flag, sight):
    return obj('LOCALID_' + alias[8:], gfx, x, y, move, 'ThaneResidence_EventScript_%s' % alias[18:].title(), flag,
               'TRAINER_TYPE_NORMAL', str(sight))
objs = [
    T(3, 8, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_RESIDENCE_ASHA', B, 5),
    T(14, 6, 'OBJ_EVENT_GFX_BLACK_BELT', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_RESIDENCE_BRAND', B, 5),
    T(4, 4, 'OBJ_EVENT_GFX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_RESIDENCE_MARL', B, 3),
    obj('LOCALID_RESIDENCE_HERALD', 'OBJ_EVENT_GFX_HEX_MANIAC', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'ThaneResidence_EventScript_Herald', 'FLAG_HIDE_RESIDENCE_HERALD'),
    T(3, 8, 'OBJ_EVENT_GFX_GENTLEMAN', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_RESIDENCE_GRAVES', S, 5),
    T(14, 6, 'OBJ_EVENT_GFX_WOMAN_3', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_RESIDENCE_ELLIS', S, 5),
    T(4, 4, 'OBJ_EVENT_GFX_SCIENTIST_1', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_RESIDENCE_MORROW', S, 3),
    obj('LOCALID_RESIDENCE_HOLLIS', 'OBJ_EVENT_GFX_GENTLEMAN', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'ThaneResidence_EventScript_Hollis', 'FLAG_HIDE_RESIDENCE_HOLLIS'),
    obj('LOCALID_RESIDENCE_ITEM', 'OBJ_EVENT_GFX_ITEM_BALL', 16, 4, 'MOVEMENT_TYPE_LOOK_AROUND', 'Common_EventScript_FindItem',
        'FLAG_ITEM_RESIDENCE_1', sight='ITEM_ABILITY_CAPSULE'),
]
def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}
bgs = [sign(8, DESK[1], 'ThaneResidence_EventScript_Letter'), sign(9, DESK[1], 'ThaneResidence_EventScript_Letter'),
       sign(8, DESK[1] + 1, 'ThaneResidence_EventScript_Letter'), sign(9, DESK[1] + 1, 'ThaneResidence_EventScript_Letter'),
       sign(5, 1, 'ThaneResidence_EventScript_Portrait'), sign(9, 1, 'ThaneResidence_EventScript_Portrait')]
m = {'id': 'MAP_THANE_RESIDENCE', 'name': 'ThaneResidence', 'layout': LID, 'music': 'MUS_LILYCOVE_MUSEUM',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_HALCYON_SPIRE', 'requires_flash': False, 'weather': 'WEATHER_NONE',
     'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True,
     'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
     'object_events': objs,
     'warp_events': [{'x': 8, 'y': H - 1, 'elevation': 0, 'dest_map': 'MAP_HALCYON_SPIRE', 'dest_warp_id': str(door_warp)},
                     {'x': 9, 'y': H - 1, 'elevation': 0, 'dest_map': 'MAP_HALCYON_SPIRE', 'dest_warp_id': str(door_warp)}],
     'coord_events': [], 'bg_events': bgs}
os.makedirs('data/maps/ThaneResidence', exist_ok=True)
wj('data/maps/ThaneResidence/map.json', m)

# ---------------- scripts ----------------
def trainer(name, intro, defeat, after):
    alias = 'TRAINER_RESIDENCE_' + name.upper()
    s = 'ThaneResidence_EventScript_%s::\n' % name
    s += '\ttrainerbattle_single %s, ThaneResidence_Text_%sIntro, ThaneResidence_Text_%sDefeat\n' % (alias, name, name)
    s += '\tmsgbox ThaneResidence_Text_%sAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % name
    s += textblock('ThaneResidence_Text_%sIntro' % name, intro) + textblock('ThaneResidence_Text_%sDefeat' % name, defeat)
    s += textblock('ThaneResidence_Text_%sAfter' % name, after)
    return s

def boss(name, lid, alias, item, legend, intro, defeat, after, rises):
    return '''ThaneResidence_EventScript_%(n)s::
	lock
	faceplayer
	msgbox ThaneResidence_Text_%(n)sIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro %(a)s, ThaneResidence_Text_%(n)sDefeat
	msgbox ThaneResidence_Text_%(n)sAfter, MSGBOX_DEFAULT
	giveitem %(i)s
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_RESIDENCE_BOSS_BEATEN
	removeobject %(l)s
	fadescreen FADE_FROM_BLACK
	delay 30
	playmoncry SPECIES_%(L)s, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox ThaneResidence_Text_%(n)sRises, MSGBOX_DEFAULT
	release
	end

''' % {'n': name, 'a': alias, 'i': item, 'l': lid, 'L': legend} + \
        textblock('ThaneResidence_Text_%sIntro' % name, intro) + textblock('ThaneResidence_Text_%sDefeat' % name, defeat) + \
        textblock('ThaneResidence_Text_%sAfter' % name, after) + textblock('ThaneResidence_Text_%sRises' % name, BLUE + rises)

out = ['@ Ashen Requiem postgame: THE THANE RESIDENCE, the Director\'s house on the Spire\'s east terrace.\n'
       '@ Generated by tools/ashen/gen_postgame_residence.py (re-run it rather than editing by hand).\n\n',
       '''ThaneResidence_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ThaneResidence_OnTransition
	.byte 0

ThaneResidence_OnTransition:
	setflag FLAG_HIDE_RESIDENCE_BURN
	setflag FLAG_HIDE_RESIDENCE_SEAL
	setflag FLAG_HIDE_RESIDENCE_HERALD
	setflag FLAG_HIDE_RESIDENCE_HOLLIS
	goto_if_set FLAG_REQUIEM_BURN, ThaneResidence_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, ThaneResidence_EventScript_SetupSeal
	end

ThaneResidence_EventScript_SetupBurn::
	clearflag FLAG_HIDE_RESIDENCE_BURN
	goto_if_set FLAG_ASHEN_RESIDENCE_BOSS_BEATEN, ThaneResidence_EventScript_SetupEnd
	clearflag FLAG_HIDE_RESIDENCE_HERALD
	end

ThaneResidence_EventScript_SetupSeal::
	clearflag FLAG_HIDE_RESIDENCE_SEAL
	goto_if_set FLAG_ASHEN_RESIDENCE_BOSS_BEATEN, ThaneResidence_EventScript_SetupEnd
	clearflag FLAG_HIDE_RESIDENCE_HOLLIS
ThaneResidence_EventScript_SetupEnd::
	end

ThaneResidence_EventScript_Portrait::
	msgbox ThaneResidence_Text_Portrait, MSGBOX_SIGN
	end

ThaneResidence_EventScript_Letter::
	lockall
	msgbox ThaneResidence_Text_Letter, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, ThaneResidence_EventScript_LetterBurn
	call_if_set FLAG_REQUIEM_SEAL, ThaneResidence_EventScript_LetterSeal
	setflag FLAG_ASHEN_RESIDENCE_LETTER
	releaseall
	end

ThaneResidence_EventScript_LetterBurn::
	msgbox ThaneResidence_Text_LetterBurn, MSGBOX_DEFAULT
	return

ThaneResidence_EventScript_LetterSeal::
	msgbox ThaneResidence_Text_LetterSeal, MSGBOX_DEFAULT
	return

''']
out.append(textblock('ThaneResidence_Text_Portrait', BLUE + 'The window looks out over the sea wall. Beside it hangs a portrait of DIRECTOR AUREL THANE, painted the year the Core opened. Someone turned it to face the wall, then turned it back.'))
out.append(textblock('ThaneResidence_Text_Letter', BLUE + 'A letter on the desk, sealed and never sent. "MARA. If you are reading this, I could not say it to your face. The key was mine. The order was mine. I thought I could carry it so you would not have to. I was wrong about that too."'))
out.append(textblock('ThaneResidence_Text_LetterBurn', BLUE + 'The corner of the letter is scorched. Someone held it to a flame, and then, for some reason, put it out.'))
out.append(textblock('ThaneResidence_Text_LetterSeal', BLUE + 'Under it, an envelope from the Lantern Press, addressed to MARA. It is empty. She has already read the letter.'))
# BURN
out.append(trainer('Asha', 'The Director slept in silk while the Core burned. Tonight his house learns what we learned.', 'The flame bends...', 'Every page in this house goes into the fire. Every one.'))
out.append(trainer('Brand', 'Halcyon locked us out for eight years. Now we hold the door. Turn back.', 'Your fists are honest. I\'ll give you that.', 'The HERALD is at the desk. Go and hear the sermon.'))
out.append(trainer('Marl', 'Silver! Crystal! Pictures with gold frames! The Covenant says burn it. I say sell it first.', 'Fine, fine, take a look around.', 'The good stuff\'s upstairs. Wait, there is no upstairs.'))
out.append(boss('Herald', 'LOCALID_RESIDENCE_HERALD', 'TRAINER_RESIDENCE_HERALD', 'ITEM_CHOICE_SCARF', 'MOLTRES',
                'You again. LANTERNROW feels like another life, doesn\'t it?|I preached that the fire would cleanse CINDERHALL. You chose to let it burn. So I came here, to his desk, to finish the sermon.|His letters. His lies. His daughter\'s name on every page. Let\'s see if you\'ll let THESE burn too.',
                'The fire... chose you.',
                'Keep the scarf. It was his. He wore it to the funerals.|I won\'t touch the letter on the desk. It\'s for her, not for us.',
                'Outside, something answers the fire. A great burning bird has landed in the Director\'s garden.'))
# SEAL
out.append(trainer('Graves', 'This property is held by HALCYON pending auction. You are trespassing on an asset.', 'An unscheduled write-down.', 'The furniture alone covers a year of legal fees. Sad, isn\'t it?'))
out.append(trainer('Ellis', 'Oil on canvas, original frame... and a visitor. Neither is in my inventory.', 'Priceless. Truly.', 'The portrait won\'t sell. Nobody wants his face on their wall.'))
out.append(trainer('Morrow', 'Records clerk. I\'m listing the files for shredding. Don\'t read anything you see.', 'Misfiled.', 'STEWARD HOLLIS has the private files at the desk. He won\'t let us near them.'))
out.append(boss('Hollis', 'LOCALID_RESIDENCE_HOLLIS', 'TRAINER_RESIDENCE_HOLLIS', 'ITEM_WEAKNESS_POLICY', 'LUGIA',
                'I kept this house for thirty years. I poured his coffee the morning of the INCIDENT.|HALCYON wants these files shredded. The PRESS wants them printed. I want them burned, so MISS MARA never has to read them.|I am an old man. Indulge me with a proper battle.',
                'Thirty years, and I never once won an argument in this house.',
                'Take this. He kept it for when things went wrong. They always did.|The files are yours. Give them to the PRESS. MISS MARA would want the truth more than she\'d want me to protect her.',
                'Out on the sea wall, a great silver shape comes down out of the clouds, as if it had waited eight years for this.'))
os.makedirs('data/maps/ThaneResidence', exist_ok=True)
open('data/maps/ThaneResidence/scripts.inc', 'w').write(''.join(out))

# ---------------- groups, includes ----------------
mg = json.load(open('data/maps/map_groups.json'))
if 'ThaneResidence' not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append('ThaneResidence')
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/OldCinderhall/scripts.inc"\n'
if 'data/maps/ThaneResidence/scripts.inc' not in es:
    assert es.count(anchor) == 1
    es = es.replace(anchor, anchor + '\t.include "data/maps/ThaneResidence/scripts.inc"\n')
    open('data/event_scripts.s', 'w').write(es)
print('ok, villa warp', door_warp)
