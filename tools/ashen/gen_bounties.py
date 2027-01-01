#!/usr/bin/env python3
"""Ashen Requiem: the Lantern Press bounty board (mid-game side content).

From story 17 (the Press has the burn manifest) the board on the Press's back wall posts seven Halcyon ASSESSORS who are
back in the burn zone marking homes for demolition. Each stands off the road on a route (talk to battle; before story 17
they only wave you off). Beat one and the board pays when you next read it: money + an item. All seven: an Amulet Coin.
Round 13: once the board is cleared, Halcyon rehires them: each assessor offers one rematch a day, scaled to the player like
the mid-game rematches (AshenRematchArm), and a PRESS runner pays on the spot (FLAG_DAILY_ASHEN_BOUNTY_1-7 = daily 0x935-0x93B).

Re-runnable: recycled trainer slots are rewritten, the assessors are LOCALID_BOUNTY_<MAP> objects (placed automatically on
open reachable floor near a target spot), map scripts sit between `@ >>> bounty` / `@ <<< bounty`, the board's scripts
are data/scripts/ashen_bounties.inc. Run from the repo root.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, claim_flags, replace_block
import check_reach as cr

STORY_OPEN = 17

# (map, target spot, slot, alias, name, gfx, pic, gender, where, money, reward item, qty, team, intro, defeat, after, early)
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None):
    return '%s%s\nLevel: %d\n%s\n' % (sp, ' @ ' + itm if itm else '', lv, IV(iv))

B = [
    ('WitheredWalk', (22, 16), 'TRAINER_EDGAR', 'TRAINER_BOUNTY_KELL', 'KELL', 'OBJ_EVENT_GFX_SCIENTIST_1', 'Scientist Frlg', 'Male',
     'WITHERED WALK', 3000, 'ITEM_RARE_CANDY', 3,
     [mon('Magneton', 36, 20), mon('Bronzong', 36, 20), mon('Forretress', 37, 20)],
     'Halcyon Renewal survey. This orchard is condemned, and so is the farmhouse.|Who sent you? The PRESS? Then the PRESS can pay for your POKéMON CENTER bill.',
     'The survey... can wait.',
     'Fine. Tell the PRESS this lot stays on the map. For now.',
     'Halcyon Renewal survey. Stay behind the line, please.'),
    ('Glassfields', (24, 95), 'TRAINER_HOPE', 'TRAINER_BOUNTY_ODA', 'ODA', 'OBJ_EVENT_GFX_WOMAN_3', 'Rocket Grunt F Frlg', 'Female',
     'the GLASSFIELDS', 4000, 'ITEM_PP_UP', 2,
     [mon('Sandslash', 37, 20), mon('Skarmory', 37, 20), mon('Hippowdon', 38, 20, 'Sitrus Berry')],
     'Every house in this valley is "unsound". I write it down, the crews come, and the sand takes the rest.|Your face is on the PRESS board, too, you know.',
     'Unsound. Very unsound.',
     'Take my notice down if you want. The sand will still be here.',
     'Halcyon survey. The ground here is unsound. Keep walking.'),
    ('OldHighway', (66, 14), 'TRAINER_VITO', 'TRAINER_BOUNTY_FENWICK', 'FENWICK', 'OBJ_EVENT_GFX_SCIENTIST_1', 'Scientist Frlg', 'Male',
     'the OLD HIGHWAY', 5000, 'ITEM_BOTTLE_CAP', 1,
     [mon('Probopass', 37, 20), mon('Klang', 38, 20), mon('Steelix', 38, 20, 'Sitrus Berry')],
     'These cars were people\'s homes for a year. Now they\'re "debris". My signature makes it so.|You want to argue with a signature?',
     'My pen ran out.',
     'The wrecks stay. I\'ll write that they\'re too heavy to move.',
     'Debris survey. Don\'t touch the cars.'),
    ('FloodgateRoad', (54, 5), 'TRAINER_SHANNON', 'TRAINER_BOUNTY_LYSANDRA', 'LYSANDRA', 'OBJ_EVENT_GFX_WOMAN_3', 'Rocket Grunt F Frlg', 'Female',
     'FLOODGATE ROAD', 6000, 'ITEM_ABILITY_CAPSULE', 1,
     [mon('Lanturn', 43, 24), mon('Magneton', 43, 24), mon('Slowbro', 44, 24, 'Leftovers')],
     'When the gates open, this road floods. When it floods, the houses are "uninhabitable". I just open the gates.|Step aside, or get wet.',
     'Soaked. Wonderful.',
     'The gates stay shut. You can tell the BRINEWORKS who shut them.',
     'Floodgate maintenance. Nothing to see.'),
    ('HollowRoad', (24, 56), 'TRAINER_OWEN', 'TRAINER_BOUNTY_BRANNOCK', 'BRANNOCK', 'OBJ_EVENT_GFX_SCIENTIST_1', 'Scientist Frlg', 'Male',
     'HOLLOW ROAD', 8000, 'ITEM_BOTTLE_CAP', 2,
     [mon('Excadrill', 49, 24), mon('Scizor', 49, 24), mon('Rhydon', 50, 24, 'Sitrus Berry')],
     'The village up the road buried its dead in the burn zone. Halcyon wants the graves "relocated". Quietly.|You are not quiet.',
     'Loud AND strong. Unfair.',
     'Nobody moves a grave. I\'ll file it as "soil too hard".',
     'Survey work. The village is closed.'),
    ('PylonWalk', (40, 3), 'TRAINER_CAROLINE', 'TRAINER_BOUNTY_MERRIT', 'MERRIT', 'OBJ_EVENT_GFX_WOMAN_3', 'Rocket Grunt F Frlg', 'Female',
     'PYLON WALK', 10000, 'ITEM_GOLD_BOTTLE_CAP', 1,
     [mon('Electivire', 55, 24), mon('Bisharp', 55, 24), mon('Metagross', 56, 24, 'Sitrus Berry')],
     'These pylons still carry the Core\'s old line. I\'m here to cut the record of where it ran.|No line, no lawsuit. Simple.',
     'Short circuit.',
     'The record stays. I\'ll send a copy to the PRESS myself.',
     'Line inspection. Stay off the wires.'),
    ('SpireRoad', (30, 72), 'TRAINER_SAMUEL', 'TRAINER_BOUNTY_QUILL', 'QUILL', 'OBJ_EVENT_GFX_SCIENTIST_1', 'Scientist Frlg', 'Male',
     'SPIRE ROAD', 12000, 'ITEM_ABILITY_PATCH', 1,
     [mon('Corviknight', 61, 26), mon('Magnezone', 61, 26), mon('Kingambit', 62, 26, 'Sitrus Berry')],
     'I signed the first demolition order in CINDERHALL. Eight years ago, three days after.|I\'m the senior assessor. I don\'t lose to children with a PRESS pass.',
     'Senior assessor... retired.',
     'Seven notices down. Go and collect. The PRESS pays better than Halcyon ever did.',
     'Senior assessor. The road ahead is Halcyon property.'),
]

FLAGS = {'FLAG_ASHEN_BOUNTY_%d' % (i + 1): 0x8FB + i for i in range(7)}
FLAGS['FLAG_ASHEN_BOUNTY_ALL'] = 0x902
claim_flags(FLAGS, 'bounty board')
fh = rd('include/constants/flags.h')
for i in range(7):
    v = 0x935 + i
    fh = re.sub(r'#define FLAG_UNUSED_0x%X\s+\(DAILY_FLAGS_START \+ 0x%X\) // Unused Flag' % (v, v - 0x920),
                '#define FLAG_DAILY_ASHEN_BOUNTY_%d (DAILY_FLAGS_START + 0x%X) // Ashen Requiem: a rehired assessor beaten today'
                % (i + 1, v - 0x920), fh)
    assert 'FLAG_DAILY_ASHEN_BOUNTY_%d ' % (i + 1) in fh
open('include/constants/flags.h', 'w').write(fh)
REHIRED_PAY = 3000

# ---------------- trainers (recycled unused vanilla slots: Victory Road, unreachable) ----------------
tp = rd('src/data/trainers.party')
for (m, _, const, alias, name, gfx, pic, gender, *_r) in B:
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
add = ''.join('#define %-34s %s\n' % (b[3], b[2]) for b in B if b[3] not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for b in B:
    if b[3] not in doc: doc += '| %s | %s | %s (Halcyon assessor, Lantern Press bounty) |\n' % (b[2], b[3], b[0])
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)

# ---------------- the assessors on their routes ----------------
def place(m, target, lid):
    j = cr.map_json(m)
    old = [o for o in j['object_events'] if o.get('local_id') == lid]
    if old:                      # re-runs keep the assessor where the tester guide / checklist say it is
        return j, old[0]['x'], old[0]['y']
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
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
        if beh[(x, y)] != 'MB_NORMAL' or L.get(x, y)[2] in (0, 15):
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
        'script': '%s_EventScript_Bounty' % m, 'flag': '0'})
    return j, x, y

for (m, target, const, alias, name, gfx, pic, gender, where, money, item, qty, team, intro, defeat, after, early) in B:
    lid = 'LOCALID_BOUNTY_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
    j, x, y = place(m, target, lid)
    [o for o in j['object_events'] if o.get('local_id') == lid][0]['graphics_id'] = gfx
    wj('data/maps/%s/map.json' % m, j)
    s = '%s_EventScript_Bounty::\n' % m
    s += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %s_EventScript_BountyEarly\n' % (STORY_OPEN, m)
    s += '\tgoto_if_set FLAG_ASHEN_BOUNTY_ALL, %s_EventScript_BountyRehired\n' % m
    s += '\ttrainerbattle_single %s, %s_Text_BountyIntro, %s_Text_BountyDefeat\n' % (alias, m, m)
    s += '\tmsgbox %s_Text_BountyAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % m
    n = [b[3] for b in B].index(alias) + 1
    s += '%s_EventScript_BountyRehired::\n\tlock\n\tfaceplayer\n' % m
    s += '\tgoto_if_set FLAG_DAILY_ASHEN_BOUNTY_%d, %s_EventScript_BountyTomorrow\n' % (n, m)
    s += '\tmsgbox %s_Text_BountyRehired, MSGBOX_YESNO\n' % m
    s += '\tgoto_if_eq VAR_RESULT, NO, %s_EventScript_BountyNotToday\n' % m
    s += '\tspecial AshenRematchArm\n\tcleartrainerflag %s\n' % alias
    s += '\ttrainerbattle_single %s, %s_Text_BountyRehiredIntro, %s_Text_BountyRehiredDefeat, %s_EventScript_BountyRehiredWon\n' % (alias, m, m, m)
    s += '\trelease\n\tend\n\n'
    s += '%s_EventScript_BountyRehiredWon::\n\tsetflag FLAG_DAILY_ASHEN_BOUNTY_%d\n' % (m, n)
    s += '\tmsgbox %s_Text_BountyRunner, MSGBOX_DEFAULT\n\taddmoney %d\n\tplayse SE_SHOP\n\twaitse\n' % (m, REHIRED_PAY)
    s += '\tgiveitem ITEM_RARE_CANDY\n\trelease\n\tend\n\n'
    s += '%s_EventScript_BountyNotToday::\n\tmsgbox %s_Text_BountyNotToday, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (m, m)
    s += '%s_EventScript_BountyTomorrow::\n\tmsgbox %s_Text_BountyTomorrow, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (m, m)
    s += textblock('%s_Text_BountyRehired' % m, 'Halcyon took me back. New contract, new team, same notices.|The PRESS reposted me this morning, I hear. Want to collect?')
    s += textblock('%s_Text_BountyRehiredIntro' % m, 'Then let\'s see if you\'re still worth the bounty.')
    s += textblock('%s_Text_BountyRehiredDefeat' % m, 'Fired twice in one week...')
    s += textblock('%s_Text_BountyRunner' % m, BLUE + 'A PRESS runner who was watching from the road hands over today\'s bounty: ¥%d.' % REHIRED_PAY)
    s += textblock('%s_Text_BountyNotToday' % m, 'Suit yourself. I\'ll be marking doors.')
    s += textblock('%s_Text_BountyTomorrow' % m, 'Twice in a day? Come back tomorrow. Halcyon rehires us every morning.')
    s += '%s_EventScript_BountyEarly::\n\tmsgbox %s_Text_BountyEarly, MSGBOX_NPC\n\tend\n\n' % (m, m)
    s += textblock('%s_Text_BountyIntro' % m, intro)
    s += textblock('%s_Text_BountyDefeat' % m, defeat)
    s += textblock('%s_Text_BountyAfter' % m, after)
    s += textblock('%s_Text_BountyEarly' % m, early)
    replace_block('data/maps/%s/scripts.inc' % m, 'bounty', s)
    print('%-14s %-8s at %d,%d' % (m, name, x, y))

# ---------------- the board (the poster on the Press's back wall, 6-7,1) ----------------
j = cr.map_json('Lanternrow_Press')
j['bg_events'] = [b for b in j.get('bg_events', []) if b.get('script') != 'EventScript_AshenBountyBoard']
for x in (6, 7):
    j['bg_events'].append({'type': 'sign', 'x': x, 'y': 1, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                           'script': 'EventScript_AshenBountyBoard'})
wj('data/maps/Lanternrow_Press/map.json', j)

out = ['@ Ashen Requiem: the Lantern Press bounty board. Generated by tools/ashen/gen_bounties.py, do not edit by hand.\n\n']
out.append('EventScript_AshenBountyBoard::\n\tlockall\n')
out.append('\tgoto_if_lt VAR_ASHEN_STORY, %d, AshenBounty_Closed\n' % STORY_OPEN)
out.append('\tgoto_if_set FLAG_ASHEN_BOUNTY_ALL, AshenBounty_AllDone\n')
out.append('\tmsgbox AshenBounty_Text_Header, MSGBOX_DEFAULT\n')
out.append('\tsetvar VAR_0x8004, 0\n')
for i in range(7):
    out.append('\tcall AshenBounty_Pay%d\n' % (i + 1))
out.append('\tsetvar VAR_0x8005, 0\n')
for i in range(7):
    out.append('\tcall_if_set FLAG_ASHEN_BOUNTY_%d, AshenBounty_Count\n' % (i + 1))
out.append('\tgoto_if_eq VAR_0x8005, 7, AshenBounty_All\n')
out.append('\tbuffernumberstring STR_VAR_1, VAR_0x8005\n')
out.append('\tmsgbox AshenBounty_Text_Count, MSGBOX_DEFAULT\n')
for i, b in enumerate(B):
    out.append('\tgoto_if_not_defeated %s, AshenBounty_Hint%d\n' % (b[3], i + 1))
out.append('\treleaseall\n\tend\n\n')
out.append('AshenBounty_Count::\n\taddvar VAR_0x8005, 1\n\treturn\n\n')
out.append('AshenBounty_Ret::\n\treturn\n\n')
for i, b in enumerate(B):
    n = i + 1
    alias, name, where, money, item, qty = b[3], b[4], b[8], b[9], b[10], b[11]
    out.append('AshenBounty_Pay%d::\n' % n)
    out.append('\tgoto_if_set FLAG_ASHEN_BOUNTY_%d, AshenBounty_Ret\n' % n)
    out.append('\tgoto_if_not_defeated %s, AshenBounty_Ret\n' % alias)
    out.append('\tsetflag FLAG_ASHEN_BOUNTY_%d\n\taddvar VAR_0x8004, 1\n\tspecial AshenSuspicionBounty\n' % n)  # ashen_suspicion.c
    out.append('\tmsgbox AshenBounty_Text_Paid%d, MSGBOX_DEFAULT\n' % n)
    out.append('\taddmoney %d\n\tplayse SE_SHOP\n\twaitse\n' % money)
    out.append('\tgiveitem %s, %d\n\treturn\n\n' % (item, qty))
    out.append('AshenBounty_Hint%d::\n\tmsgbox AshenBounty_Text_Hint%d, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % (n, n))
out.append('AshenBounty_All::\n\tmsgbox AshenBounty_Text_All, MSGBOX_DEFAULT\n\tgiveitem ITEM_AMULET_COIN\n'
           '\tsetflag FLAG_ASHEN_BOUNTY_ALL\n\treleaseall\n\tend\n\n')
out.append('AshenBounty_AllDone::\n\tgoto_if_ge VAR_ASHEN_STORY, 39, EventScript_AshenWantedBoard\n\tmsgbox AshenBounty_Text_AllDone, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n')
out.append('AshenBounty_Closed::\n\tmsgbox AshenBounty_Text_Closed, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n')

out.append(textblock('AshenBounty_Text_Closed', BLUE + 'Notices about lost POKéMON and the price of bread. Someone has pinned up a blank sheet headed BOUNTIES.'))
out.append(textblock('AshenBounty_Text_Header', BLUE + 'LANTERN PRESS BOUNTIES|Halcyon ASSESSORS are back in the burn zone, marking homes for demolition.|Stop one, and the PRESS pays. Their notices come down when you report back here.'))
for i, b in enumerate(B):
    out.append(textblock('AshenBounty_Text_Paid%d' % (i + 1), BLUE + 'ASSESSOR %s\'s notice comes down. The PRESS pays ¥%d.' % (b[4], b[9])))
    out.append(textblock('AshenBounty_Text_Hint%d' % (i + 1), BLUE + 'Still posted: ASSESSOR %s, last seen off the road on %s.' % (b[4], b[8])))
out.append(textblock('AshenBounty_Text_Count', BLUE + 'Bounties cleared: {STR_VAR_1} of 7.'))
out.append(textblock('AshenBounty_Text_All', BLUE + 'Every notice is down. Someone has pinned a coin to the empty board, with a note:|"For the one who kept the houses standing. - the PRESS"'))
out.append(textblock('AshenBounty_Text_AllDone', BLUE + 'The board is empty. Every Halcyon notice is down.'))
open('data/scripts/ashen_bounties.inc', 'w').write(''.join(out))

es = rd('data/event_scripts.s')
if 'ashen_bounties.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_names412.inc"\n',
                    '\t.include "data/scripts/ashen_names412.inc"\n\t.include "data/scripts/ashen_bounties.inc"\n', 1)
    assert 'ashen_bounties.inc' in es
    open('data/event_scripts.s', 'w').write(es)
print('ok')
