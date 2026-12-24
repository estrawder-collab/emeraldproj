#!/usr/bin/env python3
"""Ashen Requiem postgame: CORE COOLING STACK 2, in the Glassfields' west bay (re-runnable, run from the repo root).

The cracked chimney in the dunes (Glassfields sign 5,54) was one of the CORE's cooling stacks. From story 39 its
maintenance hatch is forced open: reading the sign offers to climb in (warp to CoolingStack_Base; you come back out at
5,55, a warp event added to Glassfields). Two floors on own layouts in Aqua Hideout's art (General + Facility, the
Purification Tower's Floor class from gen_purification.py):
  BASE (19x14): the condenser basin, pipes, the inspection board (FAILED x3, signed off by TARRANT); a Lantern Press medic.
  TOP (19x12): the condenser deck under the stack's mouth; the outlet valve (welded shut at 02:49 the night of the ASHFALL).
  BURN: Covenant stokers BRISK / ADA, then STOKER MAGDA, who wants the stack to breathe fire once more -> Loaded Dice,
    VOLCANION lv70 bursts out of the steam.
  SEAL: Halcyon engineers COLE / RENA, then CHIEF ENGINEER TARRANT, pouring cement down the stack to bury
    his signatures -> Clear Amulet, KYUREM lv70 forms in the frozen coolant.
Flags: 0x4AF boss beaten, 0x91E Volcanion caught, 0x91F Kyurem caught (DAILY_FLAGS_START fixed at 0x920 so the
last two system slots could be used). Hide flags = FLAG_TEMP_11-16 set on transition. Trainers recycle VINCENT, LEROY
(Burn crew), ALBERT, WARREN (Seal crew), KEIRA (Magda), JENNIFER (Tarrant).
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock

# ---------------- flags ----------------
fh = rd('include/constants/flags.h')
fh = fh.replace('#define DAILY_FLAGS_START                           (FLAG_UNUSED_0x91F + (8 - FLAG_UNUSED_0x91F % 8))',
                '#define DAILY_FLAGS_START                           (SYSTEM_FLAGS + 0xC0) // Ashen Requiem: = 0x920 (0x91E/0x91F are used)')
fh = re.sub(r'#define FLAG_UNUSED_0x4AF\s+0x4AF // Unused Flag',
            '#define FLAG_ASHEN_STACK_BOSS_BEATEN                                0x4AF // Ashen Requiem: Cooling Stack (gen_postgame_stack.py)', fh)
fh = re.sub(r'#define FLAG_UNUSED_0x91E\s+\(SYSTEM_FLAGS \+ 0xBE\) // Unused Flag',
            '#define FLAG_ASHEN_VOLCANION_CAUGHT                 (SYSTEM_FLAGS + 0xBE) // Ashen Requiem: Cooling Stack', fh)
fh = re.sub(r'#define FLAG_UNUSED_0x91F\s+\(SYSTEM_FLAGS \+ 0xBF\) // Unused Flag',
            '#define FLAG_ASHEN_KYUREM_CAUGHT                    (SYSTEM_FLAGS + 0xBF) // Ashen Requiem: Cooling Stack', fh)
for n in ('FLAG_ASHEN_STACK_BOSS_BEATEN', 'FLAG_ASHEN_VOLCANION_CAUGHT', 'FLAG_ASHEN_KYUREM_CAUGHT', '(SYSTEM_FLAGS + 0xC0) // Ashen'):
    assert n in fh, n
open('include/constants/flags.h', 'w').write(fh)

# ---------------- trainers ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    return out + IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
def block(name, cls, pic, gender, music, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\n\n'
            % (name, cls, pic, gender, music)) + '\n'.join(mons)
TRAINERS = [
    ('TRAINER_VINCENT', 'TRAINER_STACK_BRISK', 'Cooling Stack (BURN: Covenant stoker)',
     block('BRISK', 'Kindler', 'Kindler', 'Male', 'Intense', [
         mon('Coalossal', 83, 24, 'Glowing Core Shard'), mon('Torkoal', 83, 24), mon('Houndoom', 84, 24)])),
    ('TRAINER_LEROY', 'TRAINER_STACK_ADA', 'Cooling Stack (BURN: Covenant bellows-keeper)',
     block('ADA', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Salazzle', 83, 24), mon('Centiskorch', 83, 24, 'Glowing Rad Stim'), mon('Mismagius', 84, 24)])),
    ('TRAINER_ALBERT', 'TRAINER_STACK_COLE', 'Cooling Stack (SEAL: Halcyon cement crew)',
     block('COLE', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', 'Male', 'Suspicious', [
         mon('Hippowdon', 83, 24), mon('Avalugg', 83, 24, 'Leftovers'), mon('Copperajah', 84, 24)])),
    ('TRAINER_WARREN', 'TRAINER_STACK_RENA', 'Cooling Stack (SEAL: Halcyon site engineer)',
     block('RENA', 'Team Rocket Frlg', 'Rocket Grunt F Frlg', 'Female', 'Suspicious', [
         mon('Frosmoth', 83, 24), mon('Magnezone', 83, 24), mon('Glaceon', 84, 24, 'Sitrus Berry')])),
    ('TRAINER_KEIRA', 'TRAINER_STACK_MAGDA', 'Cooling Stack (BURN: Stoker Magda)',
     block('MAGDA', 'Kindler', 'Kindler', 'Female', 'Intense', [
         mon('Torkoal', 85, 31, 'Heat Rock', 'Drought', 'Quiet', ('Eruption', 'Earth Power', 'Solar Beam', 'Stealth Rock')),
         mon('Volcarona', 85, 31, 'Heavy-Duty Boots', 'Flame Body', 'Timid', ('Quiver Dance', 'Fiery Dance', 'Bug Buzz', 'Giga Drain')),
         mon('Chandelure', 85, 31, 'Choice Specs', 'Flash Fire', 'Modest', ('Shadow Ball', 'Fire Blast', 'Energy Ball', 'Trick')),
         mon('Coalossal', 86, 31, 'Leftovers', 'Steam Engine', 'Relaxed', ('Rapid Spin', 'Heat Wave', 'Stone Edge', 'Will-O-Wisp')),
         mon('Arcanine', 86, 31, 'Life Orb', 'Intimidate', 'Adamant', ('Flare Blitz', 'Extreme Speed', 'Close Combat', 'Wild Charge')),
         mon('Skeledirge', 87, 31, 'Molten Core Shard', 'Unaware', 'Modest', ('Torch Song', 'Shadow Ball', 'Earth Power', 'Slack Off'))])),
    ('TRAINER_JENNIFER', 'TRAINER_STACK_TARRANT', 'Cooling Stack (SEAL: Chief Engineer Tarrant)',
     block('TARRANT', 'Team Rocket Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Ninetales-Alola', 85, 31, 'Icy Rock', 'Snow Warning', 'Timid', ('Blizzard', 'Moonblast', 'Aurora Veil', 'Freeze-Dry')),
         mon('Avalugg', 85, 31, 'Leftovers', 'Sturdy', 'Impish', ('Avalanche', 'Body Press', 'Recover', 'Rapid Spin')),
         mon('Kingambit', 85, 31, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
         mon('Frosmoth', 86, 31, 'Heavy-Duty Boots', 'Ice Scales', 'Timid', ('Quiver Dance', 'Ice Beam', 'Bug Buzz', 'Giga Drain')),
         mon('Copperajah', 86, 31, 'Choice Band', 'Sheer Force', 'Adamant', ('Iron Head', 'Play Rough', 'Earthquake', 'Superpower')),
         mon('Cetitan', 87, 31, 'Sitrus Berry', 'Slush Rush', 'Adamant', ('Icicle Crash', 'Liquidation', 'Earthquake', 'Belly Drum'))])),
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

# ---------------- layouts (the Purification Tower's Floor class) ----------------
ns = {}
src = rd('tools/ashen/gen_purification.py').split('# ---------------- 1F')[0]
exec(compile(src, 'gen_purification.py', 'exec'), ns)
Floor = ns['Floor']
base = Floor(19, 14, door=True)
base.generator(2)
base.cabinets(5, 4)               # pipes + the inspection board (sign 6,1)
base.stairs(15, up=True)          # warp (16,1) up to the deck
base.tank(3, 6, 8)                # condenser basin
base.crates(15, 8)
base.mat(9)
base.save('CoolingStackBase', 'LAYOUT_COOLING_STACK_BASE')
top = Floor(19, 12)
top.stairs(1, up=False)           # warp (2,1) back down
top.cabinets(5, 3)                # the outlet valve gauges (sign 6,1)
top.reactor(8)                    # the condenser under the stack's mouth
top.generator(14)
top.crates(16, 7)
top.save('CoolingStackTop', 'LAYOUT_COOLING_STACK_TOP')

# ---------------- maps ----------------
def obj(lid, gfx, x, y, move, script, flag='0', ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH', 'script': script}
def mapjson(name, mid, lid, objs, warps, bgs, scripts_name):
    return {'id': mid, 'name': name, 'layout': lid, 'music': 'MUS_ASHEN_CORE', 'region': 'REGION_HOENN',
            'region_map_section': 'MAPSEC_GLASSFIELDS', 'requires_flash': False, 'weather': 'WEATHER_NONE',
            'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': True, 'allow_running': True,
            'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
            'object_events': objs, 'warp_events': warps, 'coord_events': [], 'bg_events': bgs}

T11, T12, T13, T14, T15, T16 = ('FLAG_TEMP_%d' % n for n in range(11, 17))
gj = json.load(open('data/maps/Glassfields/map.json'))
gw = [w for w in gj['warp_events'] if w['dest_map'] != 'MAP_COOLING_STACK_BASE']
gw.append({'x': 5, 'y': 55, 'elevation': 0, 'dest_map': 'MAP_COOLING_STACK_BASE', 'dest_warp_id': '0'})
gj['warp_events'] = gw
wj('data/maps/Glassfields/map.json', gj)
GW = len(gw) - 1                   # Glassfields' warp index for coming back out
B = 'CoolingStack_Base'
bobjs = [
    obj('LOCALID_STACK_BRISK', 'OBJ_EVENT_GFX_MAN_5', 13, 2, 'MOVEMENT_TYPE_FACE_RIGHT', B + '_EventScript_Brisk', T11, 'TRAINER_TYPE_NORMAL', '3'),
    obj('LOCALID_STACK_ADA', 'OBJ_EVENT_GFX_HEX_MANIAC', 17, 3, 'MOVEMENT_TYPE_FACE_LEFT', B + '_EventScript_Ada', T11, 'TRAINER_TYPE_NORMAL', '5'),
    obj('LOCALID_STACK_COLE', 'OBJ_EVENT_GFX_MAN_2', 13, 2, 'MOVEMENT_TYPE_FACE_RIGHT', B + '_EventScript_Cole', T12, 'TRAINER_TYPE_NORMAL', '3'),
    obj('LOCALID_STACK_RENA', 'OBJ_EVENT_GFX_WOMAN_5', 17, 3, 'MOVEMENT_TYPE_FACE_LEFT', B + '_EventScript_Rena', T12, 'TRAINER_TYPE_NORMAL', '5'),
    obj('LOCALID_STACK_MEDIC', 'OBJ_EVENT_GFX_NURSE', 3, 12, 'MOVEMENT_TYPE_FACE_RIGHT', B + '_EventScript_Medic'),
]
os.makedirs('data/maps/' + B, exist_ok=True)
wj('data/maps/%s/map.json' % B,
   mapjson(B, 'MAP_COOLING_STACK_BASE', 'LAYOUT_COOLING_STACK_BASE', bobjs,
           [{'x': 9, 'y': 13, 'elevation': 3, 'dest_map': 'MAP_GLASSFIELDS', 'dest_warp_id': str(GW)},
            {'x': 10, 'y': 13, 'elevation': 3, 'dest_map': 'MAP_GLASSFIELDS', 'dest_warp_id': str(GW)},
            {'x': 16, 'y': 1, 'elevation': 3, 'dest_map': 'MAP_COOLING_STACK_TOP', 'dest_warp_id': '0'}],
           [sign(6, 1, B + '_EventScript_Board')], B))
TP = 'CoolingStack_Top'
tobjs = [
    obj('LOCALID_STACK_MAGDA', 'OBJ_EVENT_GFX_MAN_3', 9, 7, 'MOVEMENT_TYPE_FACE_DOWN', TP + '_EventScript_Magda', T13),
    obj('LOCALID_STACK_TARRANT', 'OBJ_EVENT_GFX_SCIENTIST_1', 9, 7, 'MOVEMENT_TYPE_FACE_DOWN', TP + '_EventScript_Tarrant', T14),
    obj('LOCALID_STACK_VOLCANION', 'OBJ_EVENT_GFX_SPECIES(VOLCANION)', 10, 6, 'MOVEMENT_TYPE_FACE_DOWN', TP + '_EventScript_Volcanion', T15),
    obj('LOCALID_STACK_KYUREM', 'OBJ_EVENT_GFX_SPECIES(KYUREM)', 10, 6, 'MOVEMENT_TYPE_FACE_DOWN', TP + '_EventScript_Kyurem', T16),
]
os.makedirs('data/maps/' + TP, exist_ok=True)
wj('data/maps/%s/map.json' % TP,
   mapjson(TP, 'MAP_COOLING_STACK_TOP', 'LAYOUT_COOLING_STACK_TOP', tobjs,
           [{'x': 2, 'y': 1, 'elevation': 3, 'dest_map': 'MAP_COOLING_STACK_BASE', 'dest_warp_id': '2'}],
           [sign(6, 1, TP + '_EventScript_Valve')], TP))

# ---------------- scripts ----------------
def transition(P, top):
    s = '%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\t.byte 0\n\n%s_OnTransition:\n' % (P, P, P)
    if not top:
        s += ('\tsetflag FLAG_TEMP_11\n\tsetflag FLAG_TEMP_12\n'
              '\tcall_if_set FLAG_REQUIEM_BURN, %s_EventScript_ShowBurn\n\tcall_if_set FLAG_REQUIEM_SEAL, %s_EventScript_ShowSeal\n\tend\n\n'
              '%s_EventScript_ShowBurn::\n\tclearflag FLAG_TEMP_11\n\treturn\n\n%s_EventScript_ShowSeal::\n\tclearflag FLAG_TEMP_12\n\treturn\n\n'
              % (P, P, P, P))
    else:
        s += ('\tsetflag FLAG_TEMP_13\n\tsetflag FLAG_TEMP_14\n\tcall %s_EventScript_SetLegends\n'
              '\tgoto_if_set FLAG_ASHEN_STACK_BOSS_BEATEN, %s_EventScript_TransEnd\n'
              '\tcall_if_set FLAG_REQUIEM_BURN, %s_EventScript_ShowMagda\n\tcall_if_set FLAG_REQUIEM_SEAL, %s_EventScript_ShowTarrant\n'
              '%s_EventScript_TransEnd::\n\tend\n\n'
              '%s_EventScript_ShowMagda::\n\tclearflag FLAG_TEMP_13\n\treturn\n\n%s_EventScript_ShowTarrant::\n\tclearflag FLAG_TEMP_14\n\treturn\n\n'
              '%s_EventScript_SetLegends::\n\tsetflag FLAG_TEMP_15\n\tsetflag FLAG_TEMP_16\n'
              '\tgoto_if_unset FLAG_ASHEN_STACK_BOSS_BEATEN, Common_EventScript_NopReturn\n'
              '\tcall_if_set FLAG_REQUIEM_BURN, %s_EventScript_ShowVolcanion\n\tcall_if_set FLAG_REQUIEM_SEAL, %s_EventScript_ShowKyurem\n\treturn\n\n'
              '%s_EventScript_ShowVolcanion::\n\tgoto_if_set FLAG_ASHEN_VOLCANION_CAUGHT, Common_EventScript_NopReturn\n\tclearflag FLAG_TEMP_15\n\treturn\n\n'
              '%s_EventScript_ShowKyurem::\n\tgoto_if_set FLAG_ASHEN_KYUREM_CAUGHT, Common_EventScript_NopReturn\n\tclearflag FLAG_TEMP_16\n\treturn\n\n'
              % ((P,) * 12))
    return s


def trainer(P, name, intro, defeat, after):
    alias = 'TRAINER_STACK_' + name.upper()
    s = '%s_EventScript_%s::\n\ttrainerbattle_single %s, %s_Text_%sIntro, %s_Text_%sDefeat\n' % (P, name, alias, P, name, P, name)
    s += '\tmsgbox %s_Text_%sAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % (P, name)
    return s + textblock('%s_Text_%sIntro' % (P, name), intro) + textblock('%s_Text_%sDefeat' % (P, name), defeat) + \
        textblock('%s_Text_%sAfter' % (P, name), after)


def boss(P, name, lid, item, legend, intro, defeat, after, rises):
    return '''%(P)s_EventScript_%(n)s::
	lock
	faceplayer
	msgbox %(P)s_Text_%(n)sIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_STACK_%(N)s, %(P)s_Text_%(n)sDefeat
	msgbox %(P)s_Text_%(n)sAfter, MSGBOX_DEFAULT
	giveitem %(i)s
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_STACK_BOSS_BEATEN
	removeobject %(l)s
	call %(P)s_EventScript_SetLegends
	addobject LOCALID_STACK_%(L)s
	fadescreen FADE_FROM_BLACK
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	delay 30
	playmoncry SPECIES_%(L)s, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox %(P)s_Text_%(n)sRises, MSGBOX_DEFAULT
	release
	end

''' % {'P': P, 'n': name, 'N': name.upper(), 'i': item, 'l': lid, 'L': legend} + \
        textblock('%s_Text_%sIntro' % (P, name), intro) + textblock('%s_Text_%sDefeat' % (P, name), defeat) + \
        textblock('%s_Text_%sAfter' % (P, name), after) + textblock('%s_Text_%sRises' % (P, name), BLUE + rises)


def legend(P, mon_, sp):
    return '''%(P)s_EventScript_%(m)s::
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
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(P)s_EventScript_%(m)sCaught
	msgbox %(P)s_Text_%(m)sStays, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_%(m)sCaught::
	setflag FLAG_ASHEN_%(S)s_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

''' % {'P': P, 'm': mon_, 'S': sp}


hdr = '@ Ashen Requiem postgame: CORE COOLING STACK 2 (tools/ashen/gen_postgame_stack.py; re-run it rather than editing).\n\n'
out = [hdr, transition(B, False), '''%(P)s_EventScript_Medic::
	lock
	faceplayer
	msgbox %(P)s_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox %(P)s_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_Board::
	msgbox %(P)s_Text_Board, MSGBOX_SIGN
	end

''' % {'P': B}]
out.append(textblock(B + '_Text_Medic', 'LANTERN PRESS medic. The PRESS sent me after the bodies stopped being news. Sit down, I\'ll patch you up.'))
out.append(textblock(B + '_Text_MedicDone', 'Done. Mind the steam up top. It\'s still warm after eight years.'))
out.append(textblock(B + '_Text_Board', BLUE + '"STACK 2 CONDENSER: INSPECTION FAILED. INSPECTION FAILED. INSPECTION FAILED." Each line is signed off underneath: "Acceptable risk. TARRANT, Chief Engineer."'))
out.append(trainer(B, 'Brisk', 'The stack breathed for the CORE once. MAGDA says it\'ll breathe for us now.', 'Damped down...', 'Go on up. MAGDA\'s stoking the condenser.'))
out.append(trainer(B, 'Ada', 'I keep the bellows going. One good gust and the whole bay sees the flame.', 'Out of air...', 'Fire needs air. That\'s all this place ever was: a throat.'))
out.append(trainer(B, 'Cole', 'Cement crew. HALCYON contract. You\'re not on the list.', 'Set too fast...', 'The CHIEF\'s on the deck. We pour at dusk.'))
out.append(trainer(B, 'Rena', 'Site engineer. Nothing up there you need to see.', 'Out of spec...', 'He signed those inspections. Now he wants them under ten feet of concrete.'))
open('data/maps/%s/scripts.inc' % B, 'w').write(''.join(out))

out = [hdr, transition(TP, True), '%s_EventScript_Valve::\n\tmsgbox %s_Text_Valve, MSGBOX_SIGN\n\tend\n\n' % (TP, TP)]
out.append(textblock(TP + '_Text_Valve', BLUE + 'The condenser\'s outlet valve has been welded shut. A tag wired to it reads: "SAVINGS MEASURE. 02:49. A.T."'))
out.append(boss(TP, 'Magda', 'LOCALID_STACK_MAGDA', 'ITEM_LOADED_DICE', 'VOLCANION',
                'Eight years this throat has been choking on its own steam. The valve was welded shut at 02:49, did you know? Twenty-three minutes before.|You let CINDERHALL burn. Then let the stack breathe! One breath of fire, straight up, for everyone who couldn\'t.',
                'The fire... goes where you send it.',
                'Take the dice. I gambled on a lot of things tonight.|Listen. Something down in the condenser just took a breath.',
                'The welded valve tears loose with a shriek. Steam and fire roar up the stack, and something stands in the middle of it.'))
out.append(boss(TP, 'Tarrant', 'LOCALID_STACK_TARRANT', 'ITEM_CLEAR_AMULET', 'KYUREM',
                'Chief Engineer TARRANT. I signed those inspections. Acceptable risk. And I welded the outlet shut myself, to save on the coolant bill.|The PRESS is digging. So the stack goes under concrete tonight, and my name with it. Unless you stop me.',
                'Then let them dig.',
                'The amulet was a gift from my crew. Most of them are on the memorial now.|Do you hear that? The coolant in the condenser... it\'s freezing.',
                'The old coolant in the condenser freezes in an instant, white frost racing up the walls, and something vast takes shape in the ice.'))
out.append(legend(TP, 'Volcanion', 'VOLCANION'))
out.append(legend(TP, 'Kyurem', 'KYUREM'))
out.append(textblock(TP + '_Text_VolcanionStays', BLUE + 'VOLCANION vents a column of steam and settles back over the condenser.'))
out.append(textblock(TP + '_Text_KyuremStays', BLUE + 'KYUREM sinks back into the frozen coolant, watching you.'))
open('data/maps/%s/scripts.inc' % TP, 'w').write(''.join(out))

# ---------------- Glassfields: the hatch ----------------
gp = 'data/maps/Glassfields/scripts.inc'
g = rd(gp)
g = re.sub(r'Glassfields_EventScript_CoolingStack::\n.*?\tend\n', '''Glassfields_EventScript_CoolingStack::
	lockall
	msgbox Glassfields_Text_CoolingStack, MSGBOX_DEFAULT
	goto_if_lt VAR_ASHEN_STORY, 39, Glassfields_EventScript_CoolingStackEnd
	msgbox Glassfields_Text_CoolingStackHatch, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_CoolingStackEnd
	closemessage
	playse SE_EXIT
	setescapewarp MAP_GLASSFIELDS, 5, 55
	warp MAP_COOLING_STACK_BASE, 0
	waitstate
Glassfields_EventScript_CoolingStackEnd::
	releaseall
	end
''', g, count=1, flags=re.S)
if 'Glassfields_Text_CoolingStackHatch:' not in g:
    g = g.rstrip('\n') + '\n\n' + textblock('Glassfields_Text_CoolingStackHatch', BLUE + 'Its maintenance hatch has been forced open. Warm air breathes out of it. Climb inside?')
open(gp, 'w').write(g)

mg = json.load(open('data/maps/map_groups.json'))
for n in (B, TP):
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/HalcyonBreakwater/scripts.inc"\n'
for n in (B, TP):
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % n
    if inc not in es:
        es = es.replace(anchor, anchor + inc)
open('data/event_scripts.s', 'w').write(es)
print('ok')
