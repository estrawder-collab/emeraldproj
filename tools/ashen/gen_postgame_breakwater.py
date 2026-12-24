#!/usr/bin/env python3
"""Ashen Requiem postgame: HARBOR LIGHT No. 2 on the BREAKWATER, north of Halcyon Spire (re-runnable, run from the repo root).

The Spire's free top edge (x 75-79, open sea east of the Undertow headland) joins a new sea map, HalcyonBreakwater
(30x36, General + Lilycove like the Spire, MAPSEC_HALCYON_BAY), reached by RAFT. A stone breakwater (the Spire pier's
platform pieces, rails solid, two open landing stages) runs from the south-west up to the light island, where the old
harbor light's keeper's hut (a Spire house, door chained) stands. The light has been dark since the ASHFALL.
  Before the Requiem: nobody there, the hut's notice ("CLOSED BY ORDER OF THE DIRECTOR").
  BURN: falling ash. Covenant FINCH (sailor) / WICK, then LAMPLIGHTER ODO, who means to relight it as a pyre beacon
    -> Expert Belt; LATIOS lands on the island.
  SEAL: fog. Halcyon harbor patrol SOREN / NELL, then HARBORMASTER QUENT, decommissioning the light for sale
    -> Assault Vest; LATIAS lands on the island.
Flags 0x90E-0x917 (system range). Trainers recycle DOMINIK, DOUGLAS, DARRIN, JEROME (crew), MATTHEW, DAVID (bosses).
Run gen_seam_tiles.py, gen_border_subst.py and gen_edge_extend.py after it.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, claim_flags, replace_block

FL = {'FLAG_HIDE_BREAKWATER_BURN': 0x90E, 'FLAG_HIDE_BREAKWATER_SEAL': 0x90F, 'FLAG_HIDE_BREAKWATER_ODO': 0x910,
      'FLAG_HIDE_BREAKWATER_QUENT': 0x911, 'FLAG_HIDE_BREAKWATER_LATIOS': 0x912, 'FLAG_HIDE_BREAKWATER_LATIAS': 0x913,
      'FLAG_ASHEN_BREAKWATER_BOSS_BEATEN': 0x914, 'FLAG_ASHEN_LATIOS_CAUGHT': 0x915, 'FLAG_ASHEN_LATIAS_CAUGHT': 0x916,
      'FLAG_ITEM_BREAKWATER_1': 0x917}
claim_flags(FL, 'Harbor Light / the Breakwater (gen_postgame_breakwater.py)')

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
    ('TRAINER_DOMINIK', 'TRAINER_BREAKWATER_FINCH', 'Breakwater (BURN: Covenant deckhand)',
     block('FINCH', 'Sailor', 'Sailor', 'Male', 'Male', [
         mon('Sharpedo', 82, 24, 'Glowing Core Shard'), mon('Torkoal', 82, 24), mon('Crawdaunt', 83, 24)])),
    ('TRAINER_DOUGLAS', 'TRAINER_BREAKWATER_WICK', 'Breakwater (BURN: Covenant wick-trimmer)',
     block('WICK', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Lampent', 82, 24), mon('Ninetales', 82, 24, 'Glowing Rad Stim'), mon('Froslass', 83, 24)])),
    ('TRAINER_DARRIN', 'TRAINER_BREAKWATER_SOREN', 'Breakwater (SEAL: Halcyon harbor patrol)',
     block('SOREN', 'Team Rocket Frlg', 'Sailor', 'Male', 'Suspicious', [
         mon('Golisopod', 82, 24), mon('Electivire', 82, 24, 'Leftovers'), mon('Starmie', 83, 24)])),
    ('TRAINER_JEROME', 'TRAINER_BREAKWATER_NELL', 'Breakwater (SEAL: Halcyon dock inspector)',
     block('NELL', 'Team Rocket Frlg', 'Rocket Grunt F Frlg', 'Female', 'Suspicious', [
         mon('Vaporeon', 82, 24), mon('Klefki', 82, 24), mon('Dhelmise', 83, 24, 'Sitrus Berry')])),
    ('TRAINER_MATTHEW', 'TRAINER_BREAKWATER_ODO', 'Harbor Light (BURN: Lamplighter Odo)',
     block('ODO', 'Kindler', 'Kindler', 'Male', 'Intense', [
         mon('Torkoal', 84, 31, 'Heat Rock', 'Drought', 'Quiet', ('Eruption', 'Earth Power', 'Solar Beam', 'Stealth Rock')),
         mon('Magmortar', 84, 31, 'Life Orb', 'Flame Body', 'Modest', ('Fire Blast', 'Thunderbolt', 'Focus Blast', 'Psychic')),
         mon('Gyarados', 85, 31, 'Leftovers', 'Intimidate', 'Jolly', ('Dragon Dance', 'Waterfall', 'Crunch', 'Earthquake')),
         mon('Delphox', 85, 31, 'Choice Specs', 'Magician', 'Timid', ('Mystical Fire', 'Psyshock', 'Dazzling Gleam', 'Grass Knot')),
         mon('Lanturn', 85, 31, 'Sitrus Berry', 'Volt Absorb', 'Calm', ('Scald', 'Discharge', 'Ice Beam', 'Thunder Wave')),
         mon('Ceruledge', 86, 31, 'Molten Core Shard', 'Flash Fire', 'Adamant', ('Bitter Blade', 'Poltergeist', 'Swords Dance', 'Shadow Sneak'))])),
    ('TRAINER_DAVID', 'TRAINER_BREAKWATER_QUENT', 'Harbor Light (SEAL: Harbormaster Quent)',
     block('QUENT', 'Team Rocket Frlg', 'Sailor', 'Male', 'Suspicious', [
         mon('Pelipper', 84, 31, 'Damp Rock', 'Drizzle', 'Bold', ('Hurricane', 'Scald', 'U-turn', 'Roost')),
         mon('Magnezone', 84, 31, 'Assault Vest', 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Tri Attack')),
         mon('Kingdra', 85, 31, 'Choice Specs', 'Swift Swim', 'Modest', ('Draco Meteor', 'Hydro Pump', 'Ice Beam', 'Flash Cannon')),
         mon('Barraskewda', 85, 31, 'Choice Band', 'Swift Swim', 'Adamant', ('Liquidation', 'Close Combat', 'Psychic Fangs', 'Aqua Jet')),
         mon('Toxapex', 85, 31, 'Black Sludge', 'Regenerator', 'Bold', ('Scald', 'Toxic', 'Recover', 'Haze')),
         mon('Ampharos', 86, 31, 'Life Orb', 'Static', 'Modest', ('Thunderbolt', 'Dragon Pulse', 'Focus Blast', 'Volt Switch'))])),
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
# the crew's vanilla maps (unreachable) still name these trainers: their scripts keep working as aliases.

# ---------------- the layout ----------------
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
W, H = 30, 36
WATER = cell(0x170, 0, 1)
g = [[WATER] * W for _ in range(H)]
plat = [[False] * W for _ in range(H)]
def platform(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): plat[y][x] = True
ISLAND = (14, 1, 27, 9)
platform(*ISLAND)
platform(19, 9, 22, 27)        # the arm north to the light (walk x 20-21)
platform(2, 25, 22, 28)        # the breakwater east-west (walk rows 26-27)
LANDINGS = {(2, 26), (2, 27), (9, 28), (10, 28)}   # open gaps in the rail where the raft can land
def P(x, y): return 0 <= x < W and 0 <= y < H and plat[y][x]
for y in range(H):
    for x in range(W):
        if not plat[y][x]: continue
        u, d, l, r = P(x, y - 1), P(x, y + 1), P(x - 1, y), P(x + 1, y)
        if (x, y) in LANDINGS: m, col = 0x05E, 0
        elif not u and not l: m, col = 0x055, 1
        elif not u and not r: m, col = 0x057, 1
        elif not d and not l: m, col = 0x065, 1
        elif not d and not r: m, col = 0x067, 1
        elif not u: m, col = 0x056, 1
        elif not d: m, col = 0x066, 1
        elif not l: m, col = 0x05D, 1
        elif not r: m, col = 0x05F, 1
        else: m, col = 0x05E, 0
        g[y][x] = cell(m, col, 3)
# inner corners where the arm meets the island/breakwater: keep them walkable
for (x, y) in ((20, 9), (21, 9), (20, 25), (21, 25), (20, 28), (21, 28)):
    pass
# the keeper's hut: the Spire's house at 40-43,9-12, door 41,12 chained (solid; a sign reads it)
SP_W = 80
spb = open('data/layouts/HalcyonSpire/map.bin', 'rb').read()
def spc(x, y): return struct.unpack_from('<H', spb, (y * SP_W + x) * 2)[0]
HUT = (18, 2)
for j in range(4):
    for i in range(4):
        v = spc(40 + i, 9 + j)
        if (i, j) == (1, 3): v |= 1 << 10
        g[HUT[1] + j][HUT[0] + i] = v
HUT_DOOR = (HUT[0] + 1, HUT[1] + 3)
LIGHT_SIGN = (HUT[0] + 4, HUT[1] + 3)
g[LIGHT_SIGN[1]][LIGHT_SIGN[0]] = cell(0x003, 1, 3)                 # the notice post
LID = 'LAYOUT_HALCYON_BREAKWATER'
d = 'data/layouts/HalcyonBreakwater'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open('data/layouts/HalcyonSpire/border.bin', 'rb').read())
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': LID, 'name': 'HalcyonBreakwater_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
     'secondary_tileset': 'gTileset_Lilycove', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- the map ----------------
OFFSET = 75   # this map's x = Spire x - 75 (Spire x 75-79 is open sea east of the Undertow headland)
def obj(lid, gfx, x, y, move, script, flag='0', ttype='TRAINER_TYPE_NONE', sight='0', elev=3):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
B, S = 'FLAG_HIDE_BREAKWATER_BURN', 'FLAG_HIDE_BREAKWATER_SEAL'
BOSS = (HUT[0] + 1, HUT[1] + 5)
def T(x, y, gfx, move, alias, flag, sight):
    name = alias[len('TRAINER_BREAKWATER_'):].title()
    return obj('LOCALID_BREAKWATER_' + name.upper(), gfx, x, y, move, 'HalcyonBreakwater_EventScript_%s' % name, flag,
               'TRAINER_TYPE_NORMAL', str(sight))
objs = [
    T(13, 26, 'OBJ_EVENT_GFX_SAILOR', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_BREAKWATER_FINCH', B, 4),
    T(21, 17, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_BREAKWATER_WICK', B, 5),
    T(13, 27, 'OBJ_EVENT_GFX_SAILOR', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_BREAKWATER_SOREN', S, 4),
    T(20, 17, 'OBJ_EVENT_GFX_WOMAN_5', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_BREAKWATER_NELL', S, 5),
    obj('LOCALID_BREAKWATER_ODO', 'OBJ_EVENT_GFX_MAN_3', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'HalcyonBreakwater_EventScript_Odo', 'FLAG_HIDE_BREAKWATER_ODO'),
    obj('LOCALID_BREAKWATER_QUENT', 'OBJ_EVENT_GFX_SAILOR', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'HalcyonBreakwater_EventScript_Quent', 'FLAG_HIDE_BREAKWATER_QUENT'),
    obj('LOCALID_BREAKWATER_LATIOS', 'OBJ_EVENT_GFX_SPECIES(LATIOS)', BOSS[0] + 3, BOSS[1], 'MOVEMENT_TYPE_FACE_LEFT',
        'HalcyonBreakwater_EventScript_Latios', 'FLAG_HIDE_BREAKWATER_LATIOS'),
    obj('LOCALID_BREAKWATER_LATIAS', 'OBJ_EVENT_GFX_SPECIES(LATIAS)', BOSS[0] + 3, BOSS[1], 'MOVEMENT_TYPE_FACE_LEFT',
        'HalcyonBreakwater_EventScript_Latias', 'FLAG_HIDE_BREAKWATER_LATIAS'),
    obj('LOCALID_BREAKWATER_ITEM', 'OBJ_EVENT_GFX_ITEM_BALL', 26, 3, 'MOVEMENT_TYPE_LOOK_AROUND', 'Common_EventScript_FindItem',
        'FLAG_ITEM_BREAKWATER_1', sight='ITEM_PP_MAX'),
]
def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}
bgs = [sign(HUT_DOOR[0], HUT_DOOR[1], 'HalcyonBreakwater_EventScript_HutDoor'),
       sign(LIGHT_SIGN[0], LIGHT_SIGN[1], 'HalcyonBreakwater_EventScript_Notice')]
mp = 'data/maps/HalcyonBreakwater/map.json'
m = {'id': 'MAP_HALCYON_BREAKWATER', 'name': 'HalcyonBreakwater', 'layout': LID, 'music': 'MUS_ROUTE118',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_HALCYON_BAY', 'requires_flash': False,
     'weather': 'WEATHER_NONE', 'map_type': 'MAP_TYPE_OCEAN_ROUTE', 'allow_cycling': False, 'allow_escaping': False,
     'allow_running': True, 'show_map_name': True, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL',
     'connections': [{'map': 'MAP_HALCYON_SPIRE', 'offset': -OFFSET, 'direction': 'down'}],
     'object_events': objs, 'warp_events': [], 'coord_events': [], 'bg_events': bgs}
os.makedirs('data/maps/HalcyonBreakwater', exist_ok=True)
wj(mp, m)
SP = 'data/maps/HalcyonSpire/map.json'
sj = json.load(open(SP))
sj['connections'] = [c for c in sj['connections'] if c['map'] != 'MAP_HALCYON_BREAKWATER'] + \
    [{'map': 'MAP_HALCYON_BREAKWATER', 'offset': OFFSET, 'direction': 'up'}]
wj(SP, sj)

# ---------------- scripts ----------------
def trainer(name, intro, defeat, after):
    alias = 'TRAINER_BREAKWATER_' + name.upper()
    s = 'HalcyonBreakwater_EventScript_%s::\n' % name
    s += '\ttrainerbattle_single %s, HalcyonBreakwater_Text_%sIntro, HalcyonBreakwater_Text_%sDefeat\n' % (alias, name, name)
    s += '\tmsgbox HalcyonBreakwater_Text_%sAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % name
    return s + textblock('HalcyonBreakwater_Text_%sIntro' % name, intro) + \
        textblock('HalcyonBreakwater_Text_%sDefeat' % name, defeat) + textblock('HalcyonBreakwater_Text_%sAfter' % name, after)

def boss(name, lid, alias, item, legend, intro, defeat, after, rises):
    return '''HalcyonBreakwater_EventScript_%(n)s::
	lock
	faceplayer
	msgbox HalcyonBreakwater_Text_%(n)sIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro %(a)s, HalcyonBreakwater_Text_%(n)sDefeat
	msgbox HalcyonBreakwater_Text_%(n)sAfter, MSGBOX_DEFAULT
	giveitem %(i)s
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_BREAKWATER_BOSS_BEATEN
	removeobject %(l)s
	call HalcyonBreakwater_EventScript_SetLegends
	addobject LOCALID_BREAKWATER_%(L)s
	fadescreen FADE_FROM_BLACK
	delay 30
	playmoncry SPECIES_%(L)s, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox HalcyonBreakwater_Text_%(n)sRises, MSGBOX_DEFAULT
	release
	end

''' % {'n': name, 'a': alias, 'i': item, 'l': lid, 'L': legend} + \
        textblock('HalcyonBreakwater_Text_%sIntro' % name, intro) + textblock('HalcyonBreakwater_Text_%sDefeat' % name, defeat) + \
        textblock('HalcyonBreakwater_Text_%sAfter' % name, after) + textblock('HalcyonBreakwater_Text_%sRises' % name, BLUE + rises)

def legend(mon_, sp):
    return '''HalcyonBreakwater_EventScript_%(m)s::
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
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, HalcyonBreakwater_EventScript_%(m)sCaught
	msgbox HalcyonBreakwater_Text_%(m)sStays, MSGBOX_DEFAULT
	release
	end

HalcyonBreakwater_EventScript_%(m)sCaught::
	setflag FLAG_ASHEN_%(S)s_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

''' % {'m': mon_, 'S': sp}

out = ['@ Ashen Requiem postgame: HARBOR LIGHT No. 2 on the breakwater north of Halcyon Spire.\n'
       '@ Generated by tools/ashen/gen_postgame_breakwater.py (re-run it rather than editing by hand).\n\n',
       '''HalcyonBreakwater_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonBreakwater_OnTransition
	.byte 0

HalcyonBreakwater_OnTransition:
	setflag FLAG_HIDE_BREAKWATER_BURN
	setflag FLAG_HIDE_BREAKWATER_SEAL
	setflag FLAG_HIDE_BREAKWATER_ODO
	setflag FLAG_HIDE_BREAKWATER_QUENT
	call HalcyonBreakwater_EventScript_SetLegends
	goto_if_set FLAG_REQUIEM_BURN, HalcyonBreakwater_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonBreakwater_EventScript_SetupSeal
	end

HalcyonBreakwater_EventScript_SetupBurn::
	setweather WEATHER_VOLCANIC_ASH
	clearflag FLAG_HIDE_BREAKWATER_BURN
	goto_if_set FLAG_ASHEN_BREAKWATER_BOSS_BEATEN, HalcyonBreakwater_EventScript_SetupEnd
	clearflag FLAG_HIDE_BREAKWATER_ODO
	end

HalcyonBreakwater_EventScript_SetupSeal::
	setweather WEATHER_FOG_HORIZONTAL
	clearflag FLAG_HIDE_BREAKWATER_SEAL
	goto_if_set FLAG_ASHEN_BREAKWATER_BOSS_BEATEN, HalcyonBreakwater_EventScript_SetupEnd
	clearflag FLAG_HIDE_BREAKWATER_QUENT
HalcyonBreakwater_EventScript_SetupEnd::
	end

HalcyonBreakwater_EventScript_SetLegends::
	setflag FLAG_HIDE_BREAKWATER_LATIOS
	setflag FLAG_HIDE_BREAKWATER_LATIAS
	goto_if_unset FLAG_ASHEN_BREAKWATER_BOSS_BEATEN, Common_EventScript_NopReturn
	call_if_set FLAG_REQUIEM_BURN, HalcyonBreakwater_EventScript_ShowLatios
	call_if_set FLAG_REQUIEM_SEAL, HalcyonBreakwater_EventScript_ShowLatias
	return

HalcyonBreakwater_EventScript_ShowLatios::
	goto_if_set FLAG_ASHEN_LATIOS_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_BREAKWATER_LATIOS
	return

HalcyonBreakwater_EventScript_ShowLatias::
	goto_if_set FLAG_ASHEN_LATIAS_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_BREAKWATER_LATIAS
	return

HalcyonBreakwater_EventScript_HutDoor::
	msgbox HalcyonBreakwater_Text_HutDoor, MSGBOX_SIGN
	end

HalcyonBreakwater_EventScript_Notice::
	lockall
	msgbox HalcyonBreakwater_Text_Notice, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, HalcyonBreakwater_EventScript_NoticeBurn
	call_if_set FLAG_REQUIEM_SEAL, HalcyonBreakwater_EventScript_NoticeSeal
	releaseall
	end

HalcyonBreakwater_EventScript_NoticeBurn::
	msgbox HalcyonBreakwater_Text_NoticeBurn, MSGBOX_DEFAULT
	return

HalcyonBreakwater_EventScript_NoticeSeal::
	msgbox HalcyonBreakwater_Text_NoticeSeal, MSGBOX_DEFAULT
	return

''']
out.append(textblock('HalcyonBreakwater_Text_HutDoor', BLUE + 'The keeper\'s door is chained shut. Salt has rusted the lock solid.'))
out.append(textblock('HalcyonBreakwater_Text_Notice', BLUE + '"HARBOR LIGHT No. 2. CLOSED BY ORDER OF THE DIRECTOR." Below, in pencil: "Dark since the ASHFALL. Ships came in blind for a week."'))
out.append(textblock('HalcyonBreakwater_Text_NoticeBurn', BLUE + 'Someone has painted the Covenant\'s flame over the Director\'s name.'))
out.append(textblock('HalcyonBreakwater_Text_NoticeSeal', BLUE + 'A Lantern Press flyer is pinned over it: "LIGHT No. 2 TO BE RELIT BY VOLUNTEERS. BRING OIL."'))
# BURN
out.append(trainer('Finch', 'The Covenant has the light now. We\'ll make it burn so every ship sees CINDERHALL.', 'Washed overboard...', 'ODO\'s at the hut. He\'s been carrying oil up all night.'))
out.append(trainer('Wick', 'I trim the wick. When it burns, the whole bay will know what Halcyon did.', 'The flame gutters...', 'A light that only warns isn\'t enough. It has to accuse.'))
out.append(boss('Odo', 'LOCALID_BREAKWATER_ODO', 'TRAINER_BREAKWATER_ODO', 'ITEM_EXPERT_BELT', 'LATIOS',
                'They called this a lighthouse. For eight years it was a gravestone.|You let CINDERHALL burn. Good. Now help me finish it: one fire here, so every sailor who passes knows the name.|Or stop me, if you think a dark tower says it better.',
                'Hah... the fire answers to you, not me.',
                'Take the belt. I used it to haul oil up the rocks.|Light it or leave it. I\'ve said what I came to say.',
                'Something blue streaks in low over the water and lands on the island rocks, as if the burning bay had called it.'))
# SEAL
out.append(trainer('Soren', 'Harbor patrol. This structure is HALCYON property, scheduled for sale.', 'Logged and filed.', 'The HARBORMASTER is at the hut with the buyers\' papers.'))
out.append(trainer('Nell', 'Dock inspection. The breakwater is condemned. Turn your raft around.', 'Inspection... failed.', 'Fine. Walk on it. If it falls in, it was condemned.'))
out.append(boss('Quent', 'LOCALID_BREAKWATER_QUENT', 'TRAINER_BREAKWATER_QUENT', 'ITEM_ASSAULT_VEST', 'LATIAS',
                'I ran this harbor for HALCYON. The night of the INCIDENT I was told to put the light out, so no ship would see the fire.|I did it. Ships came in blind for a week.|Now they want me to sell the tower and forget. Battle me, and maybe I\'ll stop pretending I don\'t remember.',
                'That\'s... enough. That\'s enough.',
                'The vest was mine. I wore it on the night I turned the light off.|Tell the PRESS volunteers they can have the key. The light should have stayed on.',
                'Through the fog, something red glides down and settles on the island, waiting, as if it knew the light would be lit again.'))
out.append(legend('Latios', 'LATIOS'))
out.append(legend('Latias', 'LATIAS'))
out.append(textblock('HalcyonBreakwater_Text_LatiosStays', BLUE + 'LATIOS circles once over the dark tower and settles back on the rocks.'))
out.append(textblock('HalcyonBreakwater_Text_LatiasStays', BLUE + 'LATIAS hovers by the light, watching the fog.'))
open('data/maps/HalcyonBreakwater/scripts.inc', 'w').write(''.join(out))

mg = json.load(open('data/maps/map_groups.json'))
if 'HalcyonBreakwater' not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append('HalcyonBreakwater')
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/ThaneResidence/scripts.inc"\n'
if 'data/maps/HalcyonBreakwater/scripts.inc' not in es:
    assert es.count(anchor) == 1
    es = es.replace(anchor, anchor + '\t.include "data/maps/HalcyonBreakwater/scripts.inc"\n')
    open('data/event_scripts.s', 'w').write(es)
print('ok')
