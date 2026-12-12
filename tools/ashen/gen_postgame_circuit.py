"""Ashen Requiem postgame: THE ASHEN CIRCUIT, a battle hall in the Halcyon Spire district (the old GILDED CLUB, door 31,23).
Run from repo root. Re-runnable: everything it writes is keyed and replaced. Run it AFTER gen_door_lines.py (that one no
longer owns the club door's sign).

From story 39 HalcyonSpire_OnLoad puts the club's door back (METATILE_Lilycove_Door). Inside (LAYOUT_ASHEN_CIRCUIT 18x14,
Building + BattleArena art on a new plan): the club's wall, a host's desk (LIORA 9,3; you talk from 9,4), a scoreboard
cabinet (best streak), the ring (x 5-12, rows 6-11) between spectator benches, the door mat 9,13.
A run: sets of seven battles. Battles 1-6 of a set are drawn without repeats from fifteen of the region's best (leader
rematch teams, Corin, Wren, the four Meridian Elites; `AshenCircuitPrepare`, src/ashen_circuit.c), the seventh is LIORA
herself (recycled TRAINER_TUCKER). The team is healed after every win; a loss doesn't white out (B_FLAG_NO_WHITEOUT =
FLAG_ASHEN_CIRCUIT_NO_WHITEOUT, set only during a run) and ends the streak. Each cleared set pays a prize (Master Ball
once, at the seventh set). Best streak = VAR_CIRCUIT_BEST.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- flags / vars ----------------
FLAGS = {0x4E9: ('FLAG_ASHEN_CIRCUIT_NO_WHITEOUT', 'set only during an Ashen Circuit run (B_FLAG_NO_WHITEOUT)'),
         0x4EA: ('FLAG_HIDE_CIRCUIT_FOE', 'the Ashen Circuit opponent in the ring (VAR_OBJ_GFX_ID_0)'),
         0x4EB: ('FLAG_ASHEN_CIRCUIT_MASTER_BALL', 'got the Master Ball for the Ashen Circuit\'s seventh set')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)
VARS = {0x40F8: ('VAR_CIRCUIT_BEST', 'best Ashen Circuit win streak')}
s = rd('include/constants/vars.h')
for k, (name, why) in VARS.items():
    if name in s: continue
    s, n = re.subn(r'#define VAR_UNUSED_0x%04X(\s+)0x%04X(\s*)// Unused Var' % (k, k),
                   '#define %s 0x%04X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/vars.h', s)
edit('include/config/battle.h', '#define B_FLAG_NO_WHITEOUT          0 ', '#define B_FLAG_NO_WHITEOUT          FLAG_ASHEN_CIRCUIT_NO_WHITEOUT') \
    if '#define B_FLAG_NO_WHITEOUT          0 ' in rd('include/config/battle.h') else None

# ---------------- Liora (recycled TRAINER_TUCKER: a Frontier Brain slot; the Frontier is unreachable here) ----------
IV = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
def mon(sp, lv, itm, ability, nature, ev, moves):
    return '%s @ %s\nLevel: %d\nAbility: %s\nNature: %s\n%s\nEVs: %s\n%s' % (sp, itm, lv, ability, nature, IV, ev,
                                                                       ''.join('- %s\n' % m for m in moves))
LIORA = ('Name: LIORA\nClass: Cooltrainer\nPic: Cooltrainer F\nGender: Female\nMusic: Cool\nDouble Battle: No\n'
         'AI: Smart Trainer\n\n' + '\n'.join([
    mon('Volcarona', 89, 'Heavy-Duty Boots', 'Flame Body', 'Timid', '252 SpA / 4 SpD / 252 Spe',
        ['Quiver Dance', 'Fiery Dance', 'Bug Buzz', 'Giga Drain']),
    mon('Primarina', 89, 'Leftovers', 'Liquid Voice', 'Modest', '252 HP / 252 SpA / 4 SpD',
        ['Moonblast', 'Hyper Voice', 'Energy Ball', 'Calm Mind']),
    mon('Gholdengo', 89, 'Choice Specs', 'Good as Gold', 'Modest', '4 HP / 252 SpA / 252 Spe',
        ['Make It Rain', 'Shadow Ball', 'Focus Blast', 'Trick']),
    mon('Ursaluna', 89, 'Flame Orb', 'Guts', 'Adamant', '252 HP / 252 Atk / 4 Def',
        ['Facade', 'Headlong Rush', 'Crunch', 'Swords Dance']),
    mon('Dragonite', 90, 'Weakness Policy', 'Multiscale', 'Adamant', '252 Atk / 4 Def / 252 Spe',
        ['Dragon Dance', 'Extreme Speed', 'Earthquake', 'Fire Punch']),
    mon('Garchomp', 90, 'Life Orb', 'Rough Skin', 'Jolly', '252 Atk / 4 Def / 252 Spe',
        ['Swords Dance', 'Earthquake', 'Dragon Claw', 'Stone Edge'])]))
tp = rd('src/data/trainers.party')
const, alias = 'TRAINER_TUCKER', 'TRAINER_CIRCUIT_LIORA'
i = tp.index('=== %s ===\n' % const)
j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])
if tail: j -= len(tail.group(0))
note = '/* Ashen Requiem: recycled as %s */\n' % alias
pre = tp[:i]
if pre.endswith(note): pre = pre[:-len(note)]
tp = pre + note + '=== %s ===\n' % const + LIORA.rstrip('\n') + '\n\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if alias not in op: edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', '#define %-34s %s\n#define TRAINER_FATHER_OSRIC_1 ' % (alias, const))
doc = rd('docs/ashen_requiem/trainer_slots.md')
if alias not in doc: wr('docs/ashen_requiem/trainer_slots.md', doc + '| %s | %s | Ashen Circuit host (Frontier Brain slot; Frontier unused) |\n' % (const, alias))

# ---------------- layout ----------------
LJ = json.load(open('data/layouts/layouts.json'))
def vl(lid):
    l = next(x for x in LJ['layouts'] if x.get('id') == lid)
    return l, grid(open(l['blockdata_filepath'], 'rb').read(), l['width'], l['height'])
RL, R = vl('LAYOUT_BATTLE_FRONTIER_BATTLE_ARENA_BATTLE_ROOM')
_, LB = vl('LAYOUT_BATTLE_FRONTIER_BATTLE_ARENA_LOBBY')
W, H = 18, 14
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
rc = lambda x: 0 if x == 0 else 15 if x == W - 1 else x - 1      # 18 columns from the room's 16
g = [[cell(0x202)] * W for _ in range(H)]
for y in range(3):
    for x in range(W): g[y][x] = raw(R[y][rc(x)])
for y in range(6, 12):                                             # benches + ring = room rows 4-9
    for x in range(W): g[y][x] = raw(R[y - 2][rc(x)])
# the host's desk: two desk pieces either side of her (rows 3-4), so she is only reached from 9,4
for x, m in ((8, 0x204), (10, 0x206)): g[3][x], g[4][x] = cell(0x211, 1, 0), cell(m, 1, 0)
for k, (a, b) in enumerate(((0x291, 0x299), (0x292, 0x29A), (0x293, 0x29B))):   # scoreboard cabinet
    g[3][1 + k], g[4][1 + k] = cell(a, 1, 0), cell(b, 1, 0)
for (x, y) in ((15, 3), (16, 3), (0, 12), (17, 12), (0, 13), (17, 13)): g[y][x] = cell(0x289, 1, 0)   # potted plants
for x, m in zip((8, 9, 10), (0x29C, 0x29D, 0x29E)): g[13][x] = raw(LB[12][x - 2])      # door mat (lobby's)
d = 'data/layouts/AshenCircuit'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(open(RL['border_filepath'], 'rb').read())
e = {'id': 'LAYOUT_ASHEN_CIRCUIT', 'name': 'AshenCircuit_Layout', 'width': W, 'height': H,
     'primary_tileset': RL['primary_tileset'], 'secondary_tileset': RL['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- map.json ----------------
def obj(lid, gfx, x, y, move, script, flag='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}
P = 'HalcyonSpire_Circuit'
spire = json.load(open('data/maps/HalcyonSpire/map.json'))
CLUB = (31, 23)
spire['warp_events'] = [w for w in spire['warp_events'] if (w['x'], w['y']) != CLUB] + \
    [{'x': CLUB[0], 'y': CLUB[1], 'elevation': 0, 'dest_map': 'MAP_HALCYON_SPIRE_CIRCUIT', 'dest_warp_id': '0'}]
club_warp = len(spire['warp_events']) - 1
for b in spire['bg_events']:
    if (b['x'], b['y']) == CLUB: b['script'] = 'HalcyonSpire_EventScript_CircuitDoor'
wj('data/maps/HalcyonSpire/map.json', spire)
h = {'id': 'MAP_HALCYON_SPIRE_CIRCUIT', 'name': P, 'layout': 'LAYOUT_ASHEN_CIRCUIT', 'music': 'MUS_B_ARENA',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_HALCYON_SPIRE', 'requires_flash': False, 'weather': 'WEATHER_NONE',
     'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True, 'show_map_name': False,
     'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
     'object_events': [
         obj('LOCALID_CIRCUIT_HOST', 'OBJ_EVENT_GFX_WOMAN_5', 9, 3, 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Host'),
         obj('LOCALID_CIRCUIT_FOE', 'OBJ_EVENT_GFX_VAR_0', 11, 8, 'MOVEMENT_TYPE_FACE_LEFT', '0x0', 'FLAG_HIDE_CIRCUIT_FOE'),
         obj('LOCALID_CIRCUIT_FAN_1', 'OBJ_EVENT_GFX_MAN_3', 2, 8, 'MOVEMENT_TYPE_FACE_RIGHT', P + '_EventScript_Fan1'),
         obj('LOCALID_CIRCUIT_FAN_2', 'OBJ_EVENT_GFX_WOMAN_2', 15, 9, 'MOVEMENT_TYPE_FACE_LEFT', P + '_EventScript_Fan2'),
         obj('LOCALID_CIRCUIT_FAN_3', 'OBJ_EVENT_GFX_BOY_1', 14, 7, 'MOVEMENT_TYPE_FACE_LEFT', P + '_EventScript_Fan3')],
     'warp_events': [{'x': 9, 'y': 13, 'elevation': 0, 'dest_map': 'MAP_HALCYON_SPIRE', 'dest_warp_id': str(club_warp)}],
     'coord_events': [],
     'bg_events': [{'type': 'sign', 'x': x, 'y': 4, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                    'script': P + '_EventScript_Scoreboard'} for x in (1, 2, 3)]}
wj('data/maps/%s/map.json' % P, h)
mg = json.load(open('data/maps/map_groups.json'))
if P not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(P)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
if 'data/maps/%s/scripts.inc' % P not in es:
    edit('data/event_scripts.s', anchor, anchor + '\t.include "data/maps/%s/scripts.inc"\n' % P)

# Spire: the club's door comes back with the rest of the postgame doors
sp = 'data/maps/HalcyonSpire/scripts.inc'; s = rd(sp)
if 'ASHEN CIRCUIT' not in s:
    edit(sp, 'HalcyonSpire_OnLoadEnd:', '\t@ ... and the GILDED CLUB is open: the ASHEN CIRCUIT (gen_postgame_circuit.py)\n'
         '\tsetmetatile %d, %d, METATILE_Lilycove_Door, FALSE\nHalcyonSpire_OnLoadEnd:' % CLUB)
s = rd(sp)
DOOR = '''@ >>> circuit door
HalcyonSpire_EventScript_CircuitDoor::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_EventScript_CircuitDoorOpen
	msgbox HalcyonSpire_Text_CircuitDoorShut, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_CircuitDoorOpen::
	msgbox HalcyonSpire_Text_CircuitDoorOpen, MSGBOX_SIGN
	end

HalcyonSpire_Text_CircuitDoorShut:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE GILDED CLUB. Members only.\\p"
	.string "Music and laughter leak under the\\n"
	.string "door.$"

HalcyonSpire_Text_CircuitDoorOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE GILDED CLUB is painted over.\\n"
	.string "New letters: THE ASHEN CIRCUIT.\\l"
	.string "Open to all.$"
@ <<< circuit door
'''
s = re.sub(r'@ >>> circuit door\n.*?@ <<< circuit door\n', '', s, flags=re.S)
wr(sp, s.rstrip('\n') + '\n\n' + DOOR)

# ---------------- C table (graphics per opponent) ----------------
POOL = [  # index: (trainer or (tinkaton, chandelure), gfx, name, intro, defeat)
    ('TRAINER_DEX_REMATCH', 'SAILOR', 'DEX HARROW',
     "Rain's coming in off the harbor, kid. Same as the day we met. Let's see if you still float!",
     "Sunk again. Saltgate's going to hear about this."),
    ('TRAINER_NADIA_REMATCH', 'WOMAN_2', 'NADIA',
     "The Rustline crew bet a week of rations on me. Don't make me walk home hungry!",
     "Barriers down. Guess I'm buying the rations."),
    ('TRAINER_FERN_REMATCH', 'WOMAN_3', 'FERN',
     "My hedges grow back now. So does my team. Let me show you!",
     "Pruned to the roots. Well played."),
    ('TRAINER_BRAM_REMATCH', 'HIKER', 'BRAM',
     "The foundry's cold for the night. I brought the heat with me!",
     "Ha! You'd make a fine smith."),
    ('TRAINER_VESPER_REMATCH', 'PHOEBE', 'VESPER',
     "I've already seen how this ends. I came anyway.",
     "I saw it right. I just hoped I hadn't."),
    ('TRAINER_OSRIC_REMATCH', 'GENTLEMAN', 'OSRIC',
     "Even in the light, the vigil goes on. Stand and be weighed.",
     "Weighed, and found worthy. Go in peace."),
    ('TRAINER_SKYE_REMATCH', 'WINONA', 'SKYE',
     "No cable cars, no Director. Just wind and wings this time!",
     "Grounded! Good flying, really."),
    ('TRAINER_MARA_REMATCH', 'ANABEL', 'MARA',
     "My father built this hall for his investors. Tonight it's mine. Let's make it count.",
     "The first fair fight this room has ever seen."),
    ('TRAINER_ILSE_REMATCH', 'EXPERT_F', 'ILSE',
     "I signed a report I'll regret forever. Losing to you I can live with. Ready?",
     "Thank you. I needed to lose to someone honest."),
    (('TRAINER_CORIN_TINKATON_REMATCH', 'TRAINER_CORIN_CHANDELURE_REMATCH'), 'YOUNGSTER', 'CORIN',
     "Hey! They put me on the guest list! No holding back this time!",
     "Still can't catch you. Never stopped trying, though."),
    ('TRAINER_WREN_1', 'BOY_2', 'WREN',
     "The Brineworks gym is mine now, so this counts as a leader's challenge! Scrap team, go!",
     "Ugh! Back to the workshop. I'm adding a turbo."),
    ('TRAINER_MERIDIAN_SABLE', 'SIDNEY', 'SABLE',
     "I kept the peace for the wrong people. In this ring at least the rules are fair.",
     "Fair rules, fair loss. Noted."),
    ('TRAINER_MERIDIAN_MOIRA', 'PHOEBE', 'MOIRA',
     "I counted all 412 names. Every battle reminds me why I kept counting.",
     "Rest well. All of you."),
    ('TRAINER_MERIDIAN_VERA', 'GLACIA', 'VERA',
     "One key, one point of failure. I designed it. Now I test everything twice. Including you.",
     "Tested. Passed. Unlike my safety."),
    ('TRAINER_MERIDIAN_VARRICK', 'DRAKE', 'VARRICK',
     "I cleared the skies that night on orders. Tonight I fly for myself!",
     "Down in flames. Fitting."),
    ('TRAINER_CIRCUIT_LIORA', 'WOMAN_5', 'LIORA',
     "Six wins! Then the ring is yours, if you can take it from me!",
     "The ring changes hands! Take a bow, CHAMPION."),
]
wr('src/data/ashen_circuit.h', '// Ashen Requiem: written by tools/ashen/gen_postgame_circuit.py. Ring sprite per Circuit opponent\n'
   '// (index = the script\'s switch case; the last one is LIORA, the seventh battle of every set).\n'
   '#define CIRCUIT_POOL %d\nstatic const u16 sCircuitGfx[CIRCUIT_POOL + 1] = {\n%s};\n'
   % (len(POOL) - 1, ''.join('    OBJ_EVENT_GFX_%s,   // %s\n' % (p[1], p[2]) for p in POOL)))

# ---------------- scripts ----------------
def wrap(t, width=33):
    """Text box string: lines of <= width chars, two per box (\\n then \\l, new box with \\p)."""
    vis = lambda u: len(re.sub(r'\{STR_VAR_\d\}', 'XXXXXXX', re.sub(r'\{(COLOR|SHADOW)\x00?[^}]*\}', '', u)))
    words, lines, cur = t.replace('{SHADOW ', '{SHADOW\x00').split(' '), [], ''
    for w in words:
        if cur and vis(cur) + 1 + vis(w) > width: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    lines = [l.replace('\x00', ' ') for l in lines]
    out = ''
    for i, l in enumerate(lines):
        out += l
        if i == len(lines) - 1: break
        out += '\\n' if i == 0 else '\\l'
    return out
def text(label, t):
    """t may have '|' page breaks."""
    pages = [wrap(p) for p in t.split('|')]
    body = '\\p'.join(pages)
    chunks = re.split(r'(?<=\\[nlp])', body)
    return '%s:\n%s' % (label, ''.join('\t.string "%s"\n' % c for c in chunks[:-1]) + '\t.string "%s$"\n' % chunks[-1])

S = []
A = S.append
A('''@ Ashen Requiem postgame: THE ASHEN CIRCUIT (written by tools/ashen/gen_postgame_circuit.py; re-running replaces this file)
%(P)s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(P)s_OnTransition
	.byte 0

%(P)s_OnTransition:
	setflag FLAG_HIDE_CIRCUIT_FOE
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	end

%(P)s_EventScript_Host::
	lock
	faceplayer
	goto_if_set FLAG_TEMP_1, %(P)s_EventScript_HostAsk
	setflag FLAG_TEMP_1
	msgbox %(P)s_Text_Welcome, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_HostBurn
	call_if_set FLAG_REQUIEM_SEAL, %(P)s_EventScript_HostSeal
	msgbox %(P)s_Text_Rules, MSGBOX_DEFAULT
%(P)s_EventScript_HostAsk::
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST
	msgbox %(P)s_Text_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(P)s_EventScript_Declined
	msgbox %(P)s_Text_Begin, MSGBOX_DEFAULT
	closemessage
	special HealPlayerParty
	setvar VAR_TEMP_2, 0
	setvar VAR_TEMP_4, 0
	setvar VAR_TEMP_5, 0
	setflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	applymovement LOCALID_PLAYER, %(P)s_Movement_ToRing
	waitmovement 0
	goto %(P)s_EventScript_Next
	end

%(P)s_EventScript_HostBurn::
	msgbox %(P)s_Text_HostBurn, MSGBOX_DEFAULT
	return

%(P)s_EventScript_HostSeal::
	msgbox %(P)s_Text_HostSeal, MSGBOX_DEFAULT
	return

%(P)s_EventScript_Declined::
	msgbox %(P)s_Text_Declined, MSGBOX_DEFAULT
	release
	end

@ one battle: draw the opponent, put them in the ring, fight
%(P)s_EventScript_Next::
	special AshenCircuitPrepare
	copyvar VAR_TEMP_3, VAR_RESULT
	call_if_eq VAR_TEMP_3, %(LIORA)d, %(P)s_EventScript_HostLeavesDesk
	clearflag FLAG_HIDE_CIRCUIT_FOE
	addobject LOCALID_CIRCUIT_FOE
	playse SE_DOOR
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox %(P)s_Text_BattleNumber, MSGBOX_DEFAULT
''' % {'P': P, 'LIORA': len(POOL) - 1})
A('\tswitch VAR_TEMP_3\n' + ''.join('\tcase %d, %s_EventScript_Fight%d\n' % (i, P, i) for i in range(len(POOL))) + '\tend\n\n')
for i, (tr, gfx, name, intro, defeat) in enumerate(POOL):
    A('%s_EventScript_Fight%d::\n\tmsgbox %s_Text_Intro%d, MSGBOX_DEFAULT\n\tclosemessage\n' % (P, i, P, i))
    if isinstance(tr, tuple):
        A('\tgoto_if_ne VAR_STARTER_MON, 0, %s_EventScript_Fight%dB\n' % (P, i))
        A('\tcleartrainerflag %s\n\ttrainerbattle_no_intro %s, %s_Text_Defeat%d\n\tgoto %s_EventScript_After\n\tend\n\n' % (tr[0], tr[0], P, i, P))
        A('%s_EventScript_Fight%dB::\n' % (P, i))
        tr = tr[1]
    A('\tcleartrainerflag %s\n\ttrainerbattle_no_intro %s, %s_Text_Defeat%d\n\tgoto %s_EventScript_After\n\tend\n\n' % (tr, tr, P, i, P))
A('''%(P)s_EventScript_HostLeavesDesk::
	removeobject LOCALID_CIRCUIT_HOST
	return

%(P)s_EventScript_After::
	specialvar VAR_RESULT, GetBattleOutcome
	copyvar VAR_TEMP_6, VAR_RESULT
	removeobject LOCALID_CIRCUIT_FOE
	setflag FLAG_HIDE_CIRCUIT_FOE
	call_if_eq VAR_TEMP_3, %(LIORA)d, %(P)s_EventScript_HostBack
	special HealPlayerParty
	goto_if_ne VAR_TEMP_6, B_OUTCOME_WON, %(P)s_EventScript_Lost
	addvar VAR_TEMP_2, 1
	addvar VAR_TEMP_4, 1
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST, %(P)s_EventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST, VAR_TEMP_2
%(P)s_EventScript_AfterBest::
	goto_if_eq VAR_TEMP_4, 7, %(P)s_EventScript_SetCleared
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	buffernumberstring STR_VAR_2, VAR_0x8004
	msgbox %(P)s_Text_WonNext, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, %(P)s_EventScript_Next
	goto %(P)s_EventScript_AskRetire
	end

%(P)s_EventScript_HostBack::
	addobject LOCALID_CIRCUIT_HOST
	return

%(P)s_EventScript_AskRetire::
	msgbox %(P)s_Text_AskRetire, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(P)s_EventScript_Next
	goto %(P)s_EventScript_End
	end

%(P)s_EventScript_SetCleared::
	setvar VAR_TEMP_4, 0
	addvar VAR_TEMP_5, 1
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox %(P)s_Text_SetCleared, MSGBOX_DEFAULT
	call %(P)s_EventScript_Prize
	msgbox %(P)s_Text_AnotherSet, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, %(P)s_EventScript_Next
	goto %(P)s_EventScript_End
	end

@ prizes by set (this run): 1 Bottle Cap x2, 2 Ability Capsule, 3 Gold Bottle Cap, 4 Ability Patch, 5 Molten Ash Candy x2,
@ 6 PP Max x3, 7 Master Ball (once; Gold Bottle Cap after), then 3-6 again
%(P)s_EventScript_Prize::
	copyvar VAR_0x8004, VAR_TEMP_5
	goto_if_le VAR_0x8004, 7, %(P)s_EventScript_PrizePick
%(P)s_EventScript_PrizeWrap::
	subvar VAR_0x8004, 4
	goto_if_gt VAR_0x8004, 7, %(P)s_EventScript_PrizeWrap
	goto_if_eq VAR_0x8004, 7, %(P)s_EventScript_PrizeWrapTo3
	goto %(P)s_EventScript_PrizePick
%(P)s_EventScript_PrizeWrapTo3::
	setvar VAR_0x8004, 3
%(P)s_EventScript_PrizePick::
	switch VAR_0x8004
	case 1, %(P)s_EventScript_Prize1
	case 2, %(P)s_EventScript_Prize2
	case 3, %(P)s_EventScript_Prize3
	case 4, %(P)s_EventScript_Prize4
	case 5, %(P)s_EventScript_Prize5
	case 6, %(P)s_EventScript_Prize6
	case 7, %(P)s_EventScript_Prize7
	return
%(P)s_EventScript_Prize1::
	giveitem ITEM_BOTTLE_CAP, 2
	return
%(P)s_EventScript_Prize2::
	giveitem ITEM_ABILITY_CAPSULE
	return
%(P)s_EventScript_Prize3::
	giveitem ITEM_GOLD_BOTTLE_CAP
	return
%(P)s_EventScript_Prize4::
	giveitem ITEM_ABILITY_PATCH
	return
%(P)s_EventScript_Prize5::
	giveitem ITEM_MOLTEN_ASH_CANDY, 2
	return
%(P)s_EventScript_Prize6::
	giveitem ITEM_PP_MAX, 3
	return
%(P)s_EventScript_Prize7::
	goto_if_set FLAG_ASHEN_CIRCUIT_MASTER_BALL, %(P)s_EventScript_Prize3
	giveitem ITEM_MASTER_BALL
	goto_if_eq VAR_RESULT, FALSE, %(P)s_EventScript_PrizeFull
	setflag FLAG_ASHEN_CIRCUIT_MASTER_BALL
	return
%(P)s_EventScript_PrizeFull::
	return

%(P)s_EventScript_Lost::
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox %(P)s_Text_Lost, MSGBOX_DEFAULT
	goto %(P)s_EventScript_End
	end

%(P)s_EventScript_End::
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST
	msgbox %(P)s_Text_End, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, %(P)s_Movement_FromRing
	waitmovement 0
	release
	end

%(P)s_Movement_ToRing:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_right
	step_end

%(P)s_Movement_FromRing:
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_up
	step_end

%(P)s_EventScript_Scoreboard::
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST
	msgbox %(P)s_Text_Scoreboard, MSGBOX_SIGN
	end

%(P)s_EventScript_Fan1::
	goto_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_Fan1Burn
	msgbox %(P)s_Text_Fan1Seal, MSGBOX_NPC
	end
%(P)s_EventScript_Fan1Burn::
	msgbox %(P)s_Text_Fan1Burn, MSGBOX_NPC
	end

%(P)s_EventScript_Fan2::
	goto_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_Fan2Burn
	msgbox %(P)s_Text_Fan2Seal, MSGBOX_NPC
	end
%(P)s_EventScript_Fan2Burn::
	msgbox %(P)s_Text_Fan2Burn, MSGBOX_NPC
	end

%(P)s_EventScript_Fan3::
	msgbox %(P)s_Text_Fan3, MSGBOX_NPC
	end

''' % {'P': P, 'LIORA': len(POOL) - 1})
TEXT = {
    'Welcome': "LIORA: Welcome to the ASHEN CIRCUIT. When this was the GILDED CLUB, Halcyon kept fighters here to amuse "
               "its investors.|Now the ring is open to anyone. I'm LIORA. I used to book those fights. Now I keep them honest.",
    'HostBurn': "The COVENANT calls every match a trial by fire. I call it a good night's work.",
    'HostSeal': "The LANTERN PRESS broadcasts every match, so the whole region can watch.",
    'Rules': "The rules: seven battles make a set. I heal your team after every win.|Lose once and your streak ends. The "
             "seventh battle of every set is against me, and every set you clear pays a prize.",
    'Ask': "Your best streak is {STR_VAR_1}. Step into the ring?",
    'Declined': "The ring will be here. So will I.",
    'Begin': "Then take your place! Ladies and gentlemen, a challenger!",
    'BattleNumber': "{COLOR BLUE}{SHADOW LIGHT_BLUE}BATTLE {STR_VAR_1}!",
    'WonNext': "LIORA: That's {STR_VAR_1} in a row! Ready for battle {STR_VAR_2}?",
    'AskRetire': "LIORA: Retire now? Your streak ends here.",
    'SetCleared': "LIORA: A clean set! {STR_VAR_1} wins in a row. Here's your purse!",
    'AnotherSet': "LIORA: Go again? Your streak carries on.",
    'Lost': "LIORA: That's the bell! The streak ends at {STR_VAR_1}. Your team's patched up, don't worry.",
    'End': "LIORA: Final streak: {STR_VAR_1}. Best ever: {STR_VAR_2}. Come back any time.",
    'Scoreboard': "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE ASHEN CIRCUIT. Best streak on the board: {STR_VAR_1}.",
    'Fan1Burn': "The COVENANT folks cheer every knockout like it's a sermon. Weird crowd. Great matches.",
    'Fan1Seal': "My kids watch these on the LANTERN PRESS broadcast. Say hi to the camera!",
    'Fan2Burn': "This club wouldn't let my father past the door. Tonight I've got the best seat in the house.",
    'Fan2Seal': "They're rebuilding the old town with the ticket money. Every match lays a brick.",
    'Fan3': "I've got a whole notebook of who beats who. LIORA's never lost a seventh match. Not once!",
}
for i, (tr, gfx, name, intro, defeat) in enumerate(POOL):
    TEXT['Intro%d' % i] = '%s: %s' % (name, intro)
    TEXT['Defeat%d' % i] = defeat
for k, v in TEXT.items(): A(text('%s_Text_%s' % (P, k), v) + '\n')
wr('data/maps/%s/scripts.inc' % P, ''.join(S))
print('ok')
