#!/usr/bin/env python3
"""Ashen Requiem: MOST WANTED, the Lantern Press's second bounty sheet (postgame; round 19; re-runnable, run after
gen_bounties.py).

From story 39, once the first board is cleared (FLAG_ASHEN_BOUNTY_ALL), reading the Press's board shows a second sheet:
the seven Halcyon officers whose signatures are on the CINDERHALL RENEWAL PLAN. When the Director fell they ran. Each
hides in a postgame corner (lv 80-86, six POKeMON); beat one and the board pays when you next read it: money + an item.
All seven: a MASTER BALL. Both endings (in the Burn the Covenant hunts them too, in the Seal the courts want them).
State: VAR_ASHEN_WANTED (0x4075): bits 0-6 paid, 8 all paid (AshenBitTest / Set / Count with VAR_0x8005 = the var).
Officers are LOCALID_WANTED_<MAP> objects placed like the assessors; scripts between `@ >>> wanted` / `@ <<< wanted`, the
board's part in data/scripts/ashen_wanted.inc (EventScript_AshenBountyBoard's AllDone path jumps there from story 39).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, replace_block
import check_reach as cr

STORY = 39
VAR = 'VAR_ASHEN_WANTED'
VARNUM = 0x4075


def mon(sp, lv, itm=None, nature=None, ability=None, moves=None):
    s = '%s%s\nLevel: %d\nIVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: s += 'Ability: %s\n' % ability
    if nature: s += '%s Nature\n' % nature
    if moves: s += ''.join('- %s\n' % m for m in moves)
    return s

# (map, target, slot, alias, name, title, gfx, pic, gender, where, money, item, qty, team, intro, defeat, after)
W = [
    ('NorthReach', (22, 46), 'TRAINER_HITOSHI', 'TRAINER_WANTED_HESS', 'HESS', 'COMPTROLLER', 'OBJ_EVENT_GFX_GENTLEMAN',
     'Gentleman', 'Male', 'in the burnt woods of NORTH REACH', 20000, 'ITEM_PP_MAX', 3,
     [mon('Cloyster', 80, 'King\'s Rock'), mon('Froslass', 80), mon('Scizor', 81, 'Choice Band'),
      mon('Mamoswine', 81), mon('Aggron', 82, 'Leftovers'), mon('Weavile', 82, 'Life Orb')],
     'You read the PRESS. Then you know my name is on page one. COMPTROLLER HESS. I approved the budget for the bulldozers.|'
     'I\'m not going back to the city to be stared at.',
     'Audited...',
     'Tell the PRESS where I am. I\'m tired of the cold.'),
    ('Mirewood', (20, 32), 'TRAINER_YUJI', 'TRAINER_WANTED_LINDQVIST', 'LINDQVIST', 'DR.', 'OBJ_EVENT_GFX_SCIENTIST_1',
     'Scientist Frlg', 'Male', 'out in the MIREWOOD swamp', 22000, 'ITEM_BOTTLE_CAP', 3,
     [mon('Toxapex', 81, 'Black Sludge'), mon('Amoonguss', 81), mon('Gengar', 81, 'Focus Sash'),
      mon('Salazzle', 82), mon('Nidoking', 82, 'Life Orb'), mon('Roserade', 83, 'Sitrus Berry')],
     'I wrote the clinic pledges. "No radiation found." I signed four hundred of them.|'
     'The coolant ran into this swamp. Somehow this is the only place I can sleep.',
     'Diagnosis: beaten.',
     'Four hundred pledges. I remember every name. That\'s my sentence, whatever the court says.'),
    ('OldCinderhall', (22, 18), 'TRAINER_DAISUKE', 'TRAINER_WANTED_ORME', 'ORME', 'PLANNER', 'OBJ_EVENT_GFX_EXPERT_M',
     'Expert M', 'Male', 'among the shut houses of OLD CINDERHALL', 24000, 'ITEM_ABILITY_CAPSULE', 2,
     [mon('Garchomp', 82, 'Rocky Helmet'), mon('Tyranitar', 82, 'Chople Berry'), mon('Excadrill', 82, 'Air Balloon'),
      mon('Golem', 83), mon('Rhyperior', 83, 'Weakness Policy'), mon('Gigalith', 83, 'Sitrus Berry')],
     'I drew the new city. Glass towers on this street. A plaza where the school was.|'
     'I come back here to see what I\'d have knocked down. I can\'t stop coming back.',
     'The plan is... void.',
     'I measured every house on this street for demolition. Now I\'m the only one who knows how big they were.'),
    ('Spillway', (22, 18), 'TRAINER_ATSUSHI', 'TRAINER_WANTED_KOTA', 'KOTA', 'ENGINEER', 'OBJ_EVENT_GFX_EXPERT_M',
     'Expert M', 'Male', 'up on the SPILLWAY plateau', 26000, 'ITEM_GOLD_BOTTLE_CAP', 1,
     [mon('Rotom-Wash', 83, 'Leftovers'), mon('Lanturn', 83), mon('Starmie', 83, 'Life Orb'),
      mon('Magnezone', 84, 'Choice Specs'), mon('Kingdra', 84), mon('Electivire', 84, 'Expert Belt')],
     'The vent valves were mine. Halcyon told me to weld them shut "for the inspection".|'
     'I did. I always did what I was told. Up here the water\'s too loud to hear anyone tell me anything.',
     'Pressure... released.',
     'Welded shut. Two words. I\'ll be explaining them to the court for the rest of my life.'),
    ('HalcyonNorthStrand', (30, 24), 'TRAINER_DREW', 'TRAINER_WANTED_BASK', 'BASK', 'WARDEN', 'OBJ_EVENT_GFX_MAN_4',
     'Rocket Grunt M Frlg', 'Male', 'by the old holding camp on the NORTH STRAND', 28000, 'ITEM_ABILITY_PATCH', 1,
     [mon('Conkeldurr', 84, 'Flame Orb'), mon('Hydreigon', 84, 'Choice Scarf'), mon('Lucario', 84, 'Life Orb'),
      mon('Krookodile', 85), mon('Machamp', 85, 'Sitrus Berry'), mon('Kingambit', 85, 'Black Glasses')],
     'Forty days I ran this camp. Nine hundred and seventeen people. "Processing". Nobody left without my stamp.|'
     'I came back to burn the intake ledger. Somebody already took it.',
     'Released...',
     'Twelve TRANSFERRED. I never asked where. I\'ll tell the PRESS everything I know. It isn\'t much.'),
    ('HalcyonBreakwater', (24, 20), 'TRAINER_LARRY', 'TRAINER_WANTED_SELBY', 'SELBY', 'CAPTAIN', 'OBJ_EVENT_GFX_SAILOR',
     'Sailor', 'Male', 'out on the BREAKWATER', 30000, 'ITEM_GOLD_BOTTLE_CAP', 2,
     [mon('Gyarados', 85, 'Leftovers'), mon('Pelipper', 85, 'Damp Rock'), mon('Kingdra', 85, 'Choice Specs'),
      mon('Barraskewda', 85, 'Choice Band'), mon('Swampert', 86), mon('Dragonite', 86, 'Lum Berry')],
     'My boats turned back the fishing fleet that night. "Exclusion zone." They\'d have pulled people off the beach.|'
     'Now I wait for a boat of my own. It hasn\'t come.',
     'Run aground.',
     'No boat\'s coming, is it. Tell them CAPTAIN SELBY will be at the harbour office in the morning.'),
    ('Glassfields', (30, 30), 'TRAINER_SHANE', 'TRAINER_WANTED_PELLAM', 'PELLAM', 'TREASURER', 'OBJ_EVENT_GFX_WOMAN_5',
     'Lady', 'Female', 'in the open sand of the GLASSFIELDS', 40000, 'ITEM_PP_MAX', 5,
     [mon('Hatterene', 85, 'Life Orb'), mon('Gardevoir', 85, 'Choice Specs'), mon('Alakazam', 85, 'Focus Sash'),
      mon('Clefable', 86, 'Leftovers'), mon('Metagross', 86, 'Assault Vest'), mon('Sylveon', 86, 'Sitrus Berry')],
     'I paid for all of it. The cement, the clinics, the camp, the plan. Every receipt in my own hand.|'
     'Out here the sand fills in your footprints. I liked that. Until you.',
     'The accounts... are closed.',
     'Seven signatures. Mine was the last. Go and collect. The PRESS can have the receipts.'),
]

# ---------------- trainers (recycled unused vanilla slots) ----------------
tp = rd('src/data/trainers.party')
for (m, _, const, alias, name, title, gfx, pic, gender, *_r) in W:
    team = _r[4]
    body = ('Name: %s\nClass: Team Rocket Frlg\nPic: %s\nGender: %s\nMusic: Suspicious\nDouble Battle: No\nAI: Smart Trainer\n\n'
            % (name, pic, gender)) + '\n'.join(team)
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
add = ''.join('#define %-34s %s\n' % (w[3], w[2]) for w in W if w[3] not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for w in W:
    if w[3] not in doc: doc += '| %s | %s | %s (Halcyon signatory, MOST WANTED) |\n' % (w[2], w[3], w[0])
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)


# ---------------- the officers ----------------
# maps you only reach by raft / winch (check_reach can't follow those): spots picked by hand, open floor all round
FIXED = {'Spillway': (20, 4), 'HalcyonNorthStrand': (9, 5), 'HalcyonBreakwater': (16, 5)}


def place(m, target, lid):
    j = cr.map_json(m)
    old = [o for o in j['object_events'] if o.get('local_id') == lid]
    if old:
        return j, old[0]['x'], old[0]['y']
    if m in FIXED:
        x, y = FIXED[m]
        L, beh = cr.layout(j['layout'])
        j['object_events'].append({'local_id': lid, 'graphics_id': None, 'x': x, 'y': y, 'elevation': L.get(x, y)[2],
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0, 'movement_range_y': 0,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
            'script': '%s_EventScript_Wanted' % m, 'flag': 'FLAG_TEMP_19'})
        return j, x, y
    cr._maps[m] = j
    cr.check(m)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    goodxy = {(x, y): z for (x, y, z) in good}
    busy = set()
    for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) + (j.get('bg_events') or []) + j['object_events']:
        busy.add((e['x'], e['y']))
    sight = set()
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE':
            continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, n + 1):
                sight.add((o['x'] + dx * k, o['y'] + dy * k))
    tx, ty = target
    best = None
    for (x, y), z in goodxy.items():
        if not (2 <= x < L.W - 2 and 2 <= y < L.H - 2) or (x, y) in sight:
            continue
        if beh[(x, y)] not in ('MB_NORMAL', 'MB_SAND', 'MB_DEEP_SAND') or L.get(x, y)[2] in (0, 15):
            continue
        if any(abs(x - bx) <= 2 and abs(y - by) <= 2 for (bx, by) in busy):
            continue
        nb = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
        if not all(p in goodxy for p in nb):
            continue
        d = (x - tx) ** 2 + (y - ty) ** 2
        if best is None or d < best[0]:
            best = (d, x, y, L.get(x, y)[2])
    assert best, m
    _, x, y, z = best
    j['object_events'].append({'local_id': lid, 'graphics_id': None, 'x': x, 'y': y, 'elevation': z,
        'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
        'script': '%s_EventScript_Wanted' % m, 'flag': 'FLAG_TEMP_19'})
    return j, x, y


def add_transition_call(m):
    """hide the officer before story 39 (FLAG_TEMP_19, set on transition)."""
    sys.path.insert(0, 'tools/ashen')
    import gen_strays as gs
    gs.TAG = 'wanted'
    gs.add_transition(m, '%s_OnTransitionWanted' % m)


for n, (m, target, const, alias, name, title, gfx, pic, gender, where, money, item, qty, team, intro, defeat, after) in enumerate(W):
    lid = 'LOCALID_WANTED_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
    j, x, y = place(m, target, lid)
    o = [o for o in j['object_events'] if o.get('local_id') == lid][0]
    o['graphics_id'] = gfx
    o['flag'] = 'FLAG_TEMP_19'
    wj('data/maps/%s/map.json' % m, j)
    cr._maps[m] = j
    s = '%s_OnTransitionWanted::\n\tsetflag FLAG_TEMP_19\n' % m
    s += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %s_OnTransitionWantedEnd\n' % (STORY, m)
    s += '\tgoto_if_unset FLAG_ASHEN_BOUNTY_ALL, %s_OnTransitionWantedEnd\n' % m
    s += '\tclearflag FLAG_TEMP_19\n%s_OnTransitionWantedEnd::\n\treturn\n\n' % m
    s += '%s_EventScript_Wanted::\n' % m
    s += '\ttrainerbattle_single %s, %s_Text_WantedIntro, %s_Text_WantedDefeat\n' % (alias, m, m)
    s += '\tmsgbox %s_Text_WantedAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % m
    s += textblock('%s_Text_WantedIntro' % m, '%s %s: %s' % (title, name, intro))
    s += textblock('%s_Text_WantedDefeat' % m, defeat)
    s += textblock('%s_Text_WantedAfter' % m, '%s: %s' % (name, after))
    replace_block('data/maps/%s/scripts.inc' % m, 'wanted', s)
    add_transition_call(m)
    print('%-20s %-10s at %d,%d' % (m, name, x, y))

# ---------------- the board's second sheet ----------------
out = ['@ Ashen Requiem: MOST WANTED, the bounty board\'s second sheet. Generated by tools/ashen/gen_wanted.py.\n\n']
out.append('EventScript_AshenWantedBoard::\n')
out.append('\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 8\n\tspecial AshenBitTest\n' % VAR)
out.append('\tgoto_if_eq VAR_RESULT, TRUE, AshenWanted_AllDone\n')
out.append('\tmsgbox AshenWanted_Text_Header, MSGBOX_DEFAULT\n')
for i in range(7):
    out.append('\tcall AshenWanted_Pay%d\n' % (i + 1))
out.append('\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 7\n\tspecial AshenBitCount\n' % VAR)
out.append('\tgoto_if_eq VAR_RESULT, 7, AshenWanted_All\n')
out.append('\tbuffernumberstring STR_VAR_1, VAR_RESULT\n\tmsgbox AshenWanted_Text_Count, MSGBOX_DEFAULT\n')
for i, w in enumerate(W):
    out.append('\tgoto_if_not_defeated %s, AshenWanted_Hint%d\n' % (w[3], i + 1))
out.append('\treleaseall\n\tend\n\n')
out.append('AshenWanted_Ret::\n\treturn\n\n')
for i, w in enumerate(W):
    n = i + 1
    alias, name, title, where, money, item, qty = w[3], w[4], w[5], w[9], w[10], w[11], w[12]
    out.append('AshenWanted_Pay%d::\n' % n)
    out.append('\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, i))
    out.append('\tgoto_if_eq VAR_RESULT, TRUE, AshenWanted_Ret\n')
    out.append('\tgoto_if_not_defeated %s, AshenWanted_Ret\n' % alias)
    out.append('\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, i))
    out.append('\tmsgbox AshenWanted_Text_Paid%d, MSGBOX_DEFAULT\n' % n)
    out.append('\taddmoney %d\n\tplayse SE_SHOP\n\twaitse\n' % money)
    out.append('\tgiveitem %s, %d\n\treturn\n\n' % (item, qty))
    out.append('AshenWanted_Hint%d::\n\tmsgbox AshenWanted_Text_Hint%d, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % (n, n))
out.append('AshenWanted_All::\n\tmsgbox AshenWanted_Text_All, MSGBOX_DEFAULT\n\tgiveitem ITEM_MASTER_BALL\n'
           '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 8\n\tspecial AshenBitSet\n\treleaseall\n\tend\n\n' % VAR)
out.append('AshenWanted_AllDone::\n\tmsgbox AshenWanted_Text_AllDone, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n')
out.append(textblock('AshenWanted_Text_Header', BLUE + 'A second sheet is pinned over the empty board: MOST WANTED.|'
    'The seven Halcyon officers who signed the CINDERHALL RENEWAL PLAN. They ran when the Director fell.|'
    'Find them, and the PRESS pays. The courts will want them too.'))
for i, w in enumerate(W):
    out.append(textblock('AshenWanted_Text_Paid%d' % (i + 1), BLUE + '%s %s is crossed off. The PRESS pays ¥%d.' % (w[5], w[4], w[10])))
    out.append(textblock('AshenWanted_Text_Hint%d' % (i + 1), BLUE + 'Still wanted: %s %s, seen %s.' % (w[5], w[4], w[9])))
out.append(textblock('AshenWanted_Text_Count', BLUE + 'Signatories found: {STR_VAR_1} of 7.'))
out.append(textblock('AshenWanted_Text_All', BLUE + 'All seven names are crossed off. Under the last one someone has pinned a MASTER BALL and a note:|'
    '"Seven signatures, seven answers. - the PRESS"'))
out.append(textblock('AshenWanted_Text_AllDone', BLUE + 'MOST WANTED: every name crossed off. The sheet is being kept for the trial.'))
open('data/scripts/ashen_wanted.inc', 'w').write(''.join(out))

es = rd('data/event_scripts.s')
if 'ashen_wanted.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_bounties.inc"\n',
                    '\t.include "data/scripts/ashen_bounties.inc"\n\t.include "data/scripts/ashen_wanted.inc"\n', 1)
    assert 'ashen_wanted.inc' in es
    open('data/event_scripts.s', 'w').write(es)

# the first board's "all done" path hands over to the second sheet in the postgame
bi = rd('data/scripts/ashen_bounties.inc')
hook = 'AshenBounty_AllDone::\n\tgoto_if_ge VAR_ASHEN_STORY, %d, EventScript_AshenWantedBoard\n' % STORY
if hook not in bi:
    bi = bi.replace('AshenBounty_AllDone::\n', hook, 1)
    open('data/scripts/ashen_bounties.inc', 'w').write(bi)
gb = rd('tools/ashen/gen_bounties.py')
old = "out.append('AshenBounty_AllDone::\\n\\tmsgbox"
if old in gb:
    gb = gb.replace(old, "out.append('AshenBounty_AllDone::\\n\\tgoto_if_ge VAR_ASHEN_STORY, 39, EventScript_AshenWantedBoard\\n\\tmsgbox", 1)
    open('tools/ashen/gen_bounties.py', 'w').write(gb)
print('ok')
