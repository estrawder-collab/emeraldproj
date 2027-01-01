#!/usr/bin/env python3
"""Ashen Requiem: FACTIONS, round 2 (Jan 2027): THE MYCELIAL CHOIR (logic in src/ashen_factions.c, after round 1).

An eco-cult in the spore-choked woods, not the COVENANT (the fire cult). The CHOIR believes the ASHFALL was the world's
fever: the planet burning out an infection (HALCYON, the CORE, the SPIRE). Proof keeps the machine alive (HALCYON rebuilds,
the Press demands the CORE be restarted to pay for it), so they wipe evidence and let the woods take the rest back. They
guard the mutated wildlife.

THE GROVE (HOLLOW WOOD, from story 23): CANTOR HYSSOP and TENDER MALLOW (herbal remedies and spore gear). From story 30 the
CANTOR duels you for the right to keep digging up the past; the win gives a COVERT CLOAK and her Act III hint (when the
SPIRE's siphon goes dark, the woods take the crater back).
SABOTEURS: a CHORISTER wipes three of the ARCHIVE terminals while you haven't read them yet: GARDENSHADE_LAB (clue 1,
from story 23), SKYWAY_HANGAR (clue 2, from story 30), MIREWOOD_PUMPHOUSE (clue 5, from story 39). While one stands there
the terminal is busy (EventScript_AshenChoirGuard_N, called by gen_terminals.py's terminal scripts); beat them and it's
yours. Read the partition first and they never come.
VAR_ASHEN_FACTIONS bits 12-14 = saboteur beaten, 15 = CANTOR beaten.

Re-runnable: objects LOCALID_CHOIR_* (placed once, kept on re-runs), map scripts between `@ >>> choir` / `@ <<< choir`,
shared scripts in data/scripts/ashen_choir.inc, trainers recycled (GWEN, AUSTINA, DEAN, RICHARD: vanilla Route 109 /
126 / 131 trainers), class TAMER_FRLG renamed CHOIR. Then gen_npc_portraits.py, gen_journal.py, check_text.py.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, replace_block
import check_reach as cr
import gen_letters as gl
from gen_strays import add_transition

IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv=20, itm=None, ab=None):
    return '%s%s\n%sLevel: %d\n%s\n' % (sp, ' @ ' + itm if itm else '', 'Ability: %s\n' % ab if ab else '', lv, IV(iv))

CLASS = 'Tamer Frlg'            # shown as CHOIR (src/battle_main.c)

# ---------------- saboteurs ----------------
# (site, map, xy, facing, slot, alias, name, gfx, pic, gender, clue, story, team, intro, defeat, after)
SABOTEURS = [
    (0, 'Gardenshade_Lab', (5, 2), 'MOVEMENT_TYPE_FACE_UP', 'TRAINER_GWEN', 'TRAINER_CHOIR_LAB', 'ANISE', 'OBJ_EVENT_GFX_WOMAN_3',
     'Aroma Lady', 'Female', 1, 23,
     [mon('Parasect', 45, itm='Big Root'), mon('Amoonguss', 46), mon('Vileplume', 47, itm='Miracle Seed')],
     'Shh. I\'m almost done. This machine has been whispering soil numbers for years.|'
     'The woods don\'t need a record of how they died. They need to be left alone. Step back.',
     'The spores will settle either way...',
     'Read it, then. The CHOIR will remember that you chose the machine\'s memory over the forest\'s.'),
    (1, 'Skyway_Hangar', (7, 2), 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_AUSTINA', 'TRAINER_CHOIR_HANGAR', 'TANSY', 'OBJ_EVENT_GFX_WOMAN_1',
     'Aroma Lady', 'Female', 2, 30,
     [mon('Breloom', 52, itm='Focus Sash'), mon('Shiinotic', 52), mon('Amoonguss', 53, itm='Black Sludge')],
     'A pilot\'s logbook. Dates, times, who closed the sky. More proof for the SPIRE to bargain with.|'
     'The sky was closed so the fever could burn. Let it stay closed in here too.',
     'The CANTOR said you hear the wrong song...',
     'Keep your logbook. The moss grows over paper faster than over wounds.'),
    (2, 'Mirewood_PumpHouse', (3, 2), 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_DEAN', 'TRAINER_CHOIR_PUMP', 'BURDOCK', 'OBJ_EVENT_GFX_MAN_4',
     'Bug Maniac', 'Male', 5, 39,
     [mon('Amoonguss', 82, iv=31, itm='Rocky Helmet'), mon('Toedscruel', 82, iv=31), mon('Lurantis', 83, iv=31, itm='Leftovers'),
      mon('Brute Bonnet', 84, iv=31, itm='Booster Energy')],
     'This log says where HALCYON poured the coolant. The MIRE already knows. It drank it.|'
     'The woods are healing around the poison. Dig it up and you poison them twice.',
     'Rot... is patient.',
     'Go on. The MIRE will keep its own count, whatever that log says.'),
]

# ---------------- the grove ----------------
GROVE = 'HollowWood'
GROVE_STORY = 23
CANTOR_STORY = 30
CANTOR = ('TRAINER_RICHARD', 'TRAINER_CHOIR_CANTOR', 'HYSSOP', 'OBJ_EVENT_GFX_OLD_WOMAN', 'Aroma Lady Frlg', 'Female',
          [mon('Amoonguss', 58, itm='Rocky Helmet'), mon('Parasect', 58, ab='Dry Skin', itm='Big Root'),
           mon('Shiinotic', 59), mon('Toedscruel', 59, itm='Leftovers'), mon('Breloom', 60, itm='Toxic Orb', ab='Poison Heal'),
           mon('Scarabloom', 61, iv=25, itm='Miracle Seed')])
TENDER_STOCK = ['ITEM_ENERGY_POWDER', 'ITEM_ENERGY_ROOT', 'ITEM_HEAL_POWDER', 'ITEM_REVIVAL_HERB', 'ITEM_TINY_MUSHROOM',
                'ITEM_BIG_ROOT', 'ITEM_MIRACLE_SEED', 'ITEM_ABSORB_BULB', 'ITEM_SPORE_FILTER', 'ITEM_SAFETY_GOGGLES', 'ITEM_LEAF_STONE']
CANTOR_PRIZE = 'ITEM_COVERT_CLOAK'
ALIASES = [s[5] for s in SABOTEURS] + [CANTOR[1]]

# ---------------- trainers ----------------
tp = rd('src/data/trainers.party')
def put_trainer(const, alias, name, pic, gender, team):
    global tp
    body = ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: Hiker\nDouble Battle: No\nAI: Smart Trainer\n\n'
            % (name, CLASS, pic, gender)) + '\n'.join(team)
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])
    if tail: j -= len(tail.group(0))
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    pre = tp[:i]
    if pre.endswith(note): pre = pre[:-len(note)]
    tp = pre + note + '=== %s ===\n' % const + body.rstrip('\n') + '\n\n' + tp[j:]
for s in SABOTEURS:
    put_trainer(s[4], s[5], s[6], s[8], s[9], s[12])
put_trainer(CANTOR[0], CANTOR[1], CANTOR[2], CANTOR[4], CANTOR[5], CANTOR[6])
open('src/data/trainers.party', 'w').write(tp)
op = rd('include/constants/opponents.h')
pairs = [(s[5], s[4]) for s in SABOTEURS] + [(CANTOR[1], CANTOR[0])]
add = ''.join('#define %-34s %s\n' % (a, c) for a, c in pairs if a + ' ' not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for s in SABOTEURS:
    if s[5] not in doc: doc += '| %s | %s | %s (MYCELIAL CHOIR saboteur, gen_choir.py) |\n' % (s[4], s[5], s[1])
if CANTOR[1] not in doc: doc += '| %s | %s | HollowWood (MYCELIAL CHOIR CANTOR, gen_choir.py) |\n' % (CANTOR[0], CANTOR[1])
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)
bm = rd('src/battle_main.c')
bm = bm.replace('[TRAINER_CLASS_TAMER_FRLG] =           { _("TAMER"), 10 },',
                '[TRAINER_CLASS_TAMER_FRLG] =           { _("CHOIR"), 10 }, /* Ashen Requiem: unused in Emerald, the MYCELIAL CHOIR (gen_choir.py) */')
assert '_("CHOIR")' in bm
open('src/battle_main.c', 'w').write(bm)


# ---------------- placement ----------------
def free_temp(m, taken=()):
    txt = rd('data/maps/%s/map.json' % m) + rd('data/maps/%s/scripts.inc' % m)
    txt = re.sub(r'@ >>> choir.*?@ <<< choir\n', '', txt, flags=re.S)
    j = json.loads(rd('data/maps/%s/map.json' % m))
    for o in j['object_events']:
        if o.get('local_id', '').startswith('LOCALID_CHOIR_'):
            txt = txt.replace('"flag": "%s"' % o.get('flag'), '')
    used = set(int(h, 16) for h in re.findall(r'FLAG_TEMP_([0-9A-F]+)\b', txt))
    for f in range(0x11, 0x20):
        if f not in used and f not in taken:
            return 'FLAG_TEMP_%X' % f
    raise SystemExit('no free temp flag on ' + m)


def put_obj(m, lid, xy, obj, target=None):
    """keeps an object where an earlier run put it; xy = a fixed cell, or None to search near target"""
    j = cr.map_json(m)
    old = [o for o in j['object_events'] if o.get('local_id') == lid]
    if old:
        old[0].update(obj)
    else:
        if xy is None:
            gl.place(m, lid, obj['graphics_id'], target, obj['script'], ok_beh=('MB_NORMAL', 'MB_SHORT_GRASS', 'MB_ASHGRASS'))
            j = cr.map_json(m)
            [o for o in j['object_events'] if o.get('local_id') == lid][0].update(obj)
        else:
            L, _beh = cr.layout(j['layout'])
            o = {'local_id': lid, 'x': xy[0], 'y': xy[1], 'elevation': L.get(*xy)[2], 'movement_range_x': 0,
                 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0'}
            o.update(obj)
            j['object_events'].append(o)
    wj('data/maps/%s/map.json' % m, j)
    cr._maps[m] = j
    o = [o for o in j['object_events'] if o.get('local_id') == lid][0]
    return o['x'], o['y']


blocks, trans = {}, {}
for (site, m, xy, face, const, alias, name, gfx, pic, gender, clue, story, team, intro, defeat, after) in SABOTEURS:
    flag = free_temp(m)
    lid = 'LOCALID_CHOIR_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper().replace('__', '_')
    P = '%s_EventScript_Choir' % m
    x, y = put_obj(m, lid, xy, {'graphics_id': gfx, 'movement_type': face, 'script': P, 'flag': flag})
    s = '%sShow::\n\tsetvar VAR_0x8004, %d\n\tspecialvar VAR_RESULT, AshenChoirSaboteurHere\n' % (P, site)
    s += '\tgoto_if_eq VAR_RESULT, FALSE, %sHide\n\tclearflag %s\n\tcleartrainerflag %s\n\treturn\n' % (P, flag, alias)
    s += '%sHide::\n\tsetflag %s\n\treturn\n\n' % (P, flag)
    s += '%s::\n\ttrainerbattle_single %s, %s_Text_ChoirIntro, %s_Text_ChoirDefeat, %sWon\n' % (P, alias, m, m, P)
    s += '\tmsgbox %s_Text_ChoirAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % m
    s += '%sWon::\n\tsetvar VAR_0x8004, %d\n\tspecial AshenChoirSaboteurBeaten\n' % (P, site)
    s += '\tmsgbox %s_Text_ChoirAfter, MSGBOX_DEFAULT\n\tfadescreen FADE_TO_BLACK\n\tremoveobject %s\n' % (m, lid)
    s += '\tsetflag %s\n\tfadescreen FADE_FROM_BLACK\n\tmsgbox AshenChoir_Text_Left, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % flag
    s += textblock('%s_Text_ChoirIntro' % m, '%s: %s' % (name, intro))
    s += textblock('%s_Text_ChoirDefeat' % m, defeat)
    s += textblock('%s_Text_ChoirAfter' % m, '%s: %s' % (name, after))
    blocks[m] = blocks.get(m, '') + s
    trans.setdefault(m, []).append('%sShow' % P)
    print('saboteur %-20s %s at %d,%d  %s' % (m, name, x, y, flag))

# the grove
m = GROVE
flag = free_temp(m)
P = '%s_EventScript_Choir' % m
cx, cy = put_obj(m, 'LOCALID_CHOIR_CANTOR', None, {'graphics_id': CANTOR[3], 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN',
                                                    'script': P + 'Cantor', 'flag': flag}, target=(15, 18))
tx, ty = put_obj(m, 'LOCALID_CHOIR_TENDER', None, {'graphics_id': 'OBJ_EVENT_GFX_POKEFAN_F', 'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND',
                                                  'script': P + 'Tender', 'flag': flag}, target=(cx + 3, cy))
s = '%sShow::\n\tgoto_if_lt VAR_ASHEN_STORY, %d, %sHide\n\tclearflag %s\n\tcleartrainerflag %s\n\treturn\n' % (
    P, GROVE_STORY, P, flag, CANTOR[1])
s += '%sHide::\n\tsetflag %s\n\treturn\n\n' % (P, flag)
s += '%sCantor::\n\tlock\n\tfaceplayer\n' % P
s += '\tgoto_if_set FLAG_REQUIEM_BURN, %sCantorBurn\n\tgoto_if_set FLAG_REQUIEM_SEAL, %sCantorSeal\n' % (P, P)
s += '\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, 15\n\tspecial AshenBitTest\n'
s += '\tgoto_if_eq VAR_RESULT, TRUE, %sCantorAfter\n' % P
s += '\tgoto_if_ge VAR_ASHEN_STORY, %d, %sCantorDuel\n' % (CANTOR_STORY, P)
s += '\tmsgbox %s_Text_ChoirCreed, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % m
s += '%sCantorDuel::\n\tspecial AshenChoirBuffer\n\tmsgbox %s_Text_ChoirDuelAsk, MSGBOX_YESNO\n' % (P, m)
s += '\tgoto_if_eq VAR_RESULT, NO, %sCantorNo\n' % P
s += '\ttrainerbattle_single %s, %s_Text_ChoirCantorIntro, %s_Text_ChoirCantorDefeat, %sCantorWon\n' % (CANTOR[1], m, m, P)
s += '\trelease\n\tend\n\n'
s += '%sCantorNo::\n\tmsgbox %s_Text_ChoirCantorNo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, m)
s += '%sCantorWon::\n\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, 15\n\tspecial AshenBitSet\n' % P
s += '\tmsgbox %s_Text_ChoirCantorWon, MSGBOX_DEFAULT\n\tgiveitem %s\n' % (m, CANTOR_PRIZE)
s += '\tmsgbox %s_Text_ChoirSiphon, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % m
s += '%sCantorAfter::\n\tmsgbox %s_Text_ChoirCantorAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, m)
s += '%sCantorBurn::\n\tmsgbox %s_Text_ChoirBurn, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, m)
s += '%sCantorSeal::\n\tmsgbox %s_Text_ChoirSeal, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, m)
s += '%sTender::\n\tlock\n\tfaceplayer\n\tmsgbox %s_Text_ChoirTender, MSGBOX_DEFAULT\n' % (P, m)
s += '\tpokemart %s_ChoirStock\n\tmsgbox %s_Text_ChoirTenderBye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (m, m)
s += '\t.align 2\n%s_ChoirStock:\n' % m + ''.join('\t.2byte %s\n' % i for i in TENDER_STOCK) + '\tpokemartlistend\n\n'
T = {
    'Creed': 'HYSSOP: Hush, child of the city. Listen to the wood. Under the ash it is singing.|'
             'We are the CHOIR. The ASHFALL was no accident and no crime. It was a fever. The world burned out what was '
             'killing it.|Every log you dig up, every partition you crack, feeds the machine. Proof means blame, blame '
             'means money, and money means they light the CORE again.|So we wipe what they wrote and let the moss write '
             'over it. And we keep the changed ones safe, the new kinds the wood made.',
    'DuelAsk': 'HYSSOP: My choristers tell me you keep reaching the terminals before them. {STR_VAR_1} of 3 songs '
               'you have cut short.|Then let the wood judge between us. Will you face the CHOIR?',
    'CantorIntro': 'HYSSOP: Then hear us. Every spore in this hollow knows your name by now.',
    'CantorDefeat': 'The song... carries on without me.',
    'CantorNo': 'HYSSOP: The wood is patient. So am I.',
    'CantorWon': 'HYSSOP: You fight like something that wants to live. Perhaps the wood can use that. Take this: '
                 'a cloak our tenders weave from spore silk. Nothing clings to it.',
    'Siphon': 'HYSSOP: A last thing, since you carry so much truth about. The SPIRE\'s lights never dim. Ask yourself '
              'what feeds them now the CORE is cold.|When that light goes out, the woods will walk into the crater and '
              'take it back. When the day comes, you will have to choose who you stand with.',
    'CantorAfter': 'HYSSOP: Keep digging, then. But when you find the root of it, remember the wood was here first.',
    'Burn': 'HYSSOP: You let the fire finish its work. The ash is soil now. We will plant in it, and we will not '
            'forget who struck the match.',
    'Seal': 'HYSSOP: You closed the wound. Good. A sealed wound heals. Go gently in the woods, and let the moss do '
            'the rest.',
    'Tender': 'MALLOW: Remedies from the hollow. Bitter, but honest. The CHOIR keeps no files, so no one counts what you buy.',
    'TenderBye': 'MALLOW: Mind the spores on the way out. They like you.',
}
for k, v in T.items():
    s += textblock('%s_Text_Choir%s' % (m, k), v)
blocks[m] = blocks.get(m, '') + s
trans.setdefault(m, []).append('%sShow' % P)
print('grove   %-20s cantor %d,%d  tender %d,%d  %s' % (m, cx, cy, tx, ty, flag))

for m, s in blocks.items():
    t = '%s_EventScript_ChoirTransition::\n' % m + ''.join('\tcall %s\n' % l for l in trans[m]) + '\treturn\n\n'
    replace_block('data/maps/%s/scripts.inc' % m, 'choir', t + s)
    add_transition(m, '%s_EventScript_ChoirTransition' % m)

# ---------------- shared scripts: the terminal guard ----------------
out = ['@ Ashen Requiem: FACTIONS round 2, the MYCELIAL CHOIR. Generated by tools/ashen/gen_choir.py.\n\n']
for site in range(3):
    out.append('EventScript_AshenChoirGuard_%d::\n\tsetvar VAR_0x8004, %d\n\tspecialvar VAR_RESULT, AshenChoirSaboteurHere\n' % (site, site))
    out.append('\tgoto_if_eq VAR_RESULT, TRUE, AshenChoir_EventScript_Busy\n\treturn\n\n')
out.append('AshenChoir_EventScript_Busy::\n\tmsgbox AshenChoir_Text_Busy, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n')
out.append(textblock('AshenChoir_Text_Busy', BLUE + 'Someone in a moss-green hood is bent over the console, '
                     'wiping it file by file. You can\'t get near it.'))
out.append(textblock('AshenChoir_Text_Left', BLUE + 'The CHORISTER slipped away. The console is still intact.'))
open('data/scripts/ashen_choir.inc', 'w').write(''.join(out))
es = rd('data/event_scripts.s')
if 'ashen_choir.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_factions.inc"\n',
                    '\t.include "data/scripts/ashen_factions.inc"\n\t.include "data/scripts/ashen_choir.inc"\n', 1)
    assert 'ashen_choir.inc' in es
    open('data/event_scripts.s', 'w').write(es)
sp = rd('data/specials.inc')
for s in ['AshenChoirSaboteurHere', 'AshenChoirSaboteurBeaten', 'AshenChoirBuffer']:
    if '\tdef_special %s\n' % s not in sp:
        sp = sp.replace('\tdef_special AshenFactionsBuffer\n', '\tdef_special AshenFactionsBuffer\n\tdef_special %s\n' % s, 1)
open('data/specials.inc', 'w').write(sp)
print('ok')
