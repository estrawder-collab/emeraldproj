#!/usr/bin/env python3
"""Ashen Requiem: FACTIONS, round 1 (Jan 2027): RUSTBREAKER CAMPS and HALCYON PATROLS (the logic is src/ashen_factions.c).

RUSTBREAKERS: Rustline's salvage crews run three hidden scrap camps in the ruins. Each camp = a DEALER (black-market TMs,
radiation gear; prices ignore the HALCYON file) and a MEDIC (heals for nothing, whatever HALCYON's file says). Each dealer
also has one unredacted DATA DRIVE, a copy of an ARCHIVE partition (so it can be read without the KEYCARD), ¥2000.
Report a camp to the KILN's WELLNESS CLERK and HALCYON pays ¥5000 and lowers your file by 30, but the camp is raided and
gone for good, and the other dealers won't sell drives to a snitch.
HALCYON PATROLS: while the file is FLAGGED (70+), an officer walks Withered Walk (story 8), the Old Highway (16) and Pylon
Walk (27), battles on sight, scales to your team (ashen_scaling.c), and once beaten leaves for the day (file -15).

Re-runnable: objects LOCALID_RUST_<MAP>_DEALER / _MEDIC / LOCALID_PATROL_<MAP> (placed once, kept on re-runs), map scripts
between `@ >>> factions` / `@ <<< factions`, shared scripts in data/scripts/ashen_factions.inc, trainers recycled (NOLEN /
STAN / BARRY, Route 125/126 swimmers). Then gen_journal.py and check_text.py.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, replace_block
import check_reach as cr
from gen_strays import add_transition

# ---------------- camps ----------------
# (map, target, dealer name, dealer gfx, medic name, medic gfx, stock, archive clue on the drive, intro, drive line)
CAMPS = [
    ('Rustline_EastYard', (24, 17), 'MAGGS', 'OBJ_EVENT_GFX_HIKER', 'PATCH', 'OBJ_EVENT_GFX_WOMAN_2',
     ['ITEM_TM_THIEF', 'ITEM_TM_TORMENT', 'ITEM_TM_SNATCH', 'ITEM_FULL_HEAL', 'ITEM_ESCAPE_ROPE', 'ITEM_SAFETY_GOGGLES',
      'ITEM_DIM_RAD_TONIC', 'ITEM_DIM_RAD_STIM', 'ITEM_DIM_ASH_CANDY', 'ITEM_DECON_SPRAY', 'ITEM_FILTERED_RATIONS',
      'ITEM_LEAD_LINED_VEST'], 0,
     'MAGGS: RUSTBREAKERS. We strip what HALCYON left in the yards and sell it back to the people it belonged to.|'
     'Nobody here asks to see your file. Buying?',
     'Pulled this off a HALCYON ops terminal we cut out of the depot. It still has the night shift\'s orders on it.'),
    ('Glassfields', (22, 105), 'KESTREL', 'OBJ_EVENT_GFX_EXPERT_F', 'SOLDER', 'OBJ_EVENT_GFX_MAN_3',
     ['ITEM_TM_DIG', 'ITEM_TM_ROCK_TOMB', 'ITEM_TM_SANDSTORM', 'ITEM_TM_SLUDGE_BOMB', 'ITEM_HYPER_POTION', 'ITEM_FULL_HEAL',
      'ITEM_SAFETY_GOGGLES', 'ITEM_GLOWING_RAD_TONIC', 'ITEM_GLOWING_RAD_STIM', 'ITEM_GLOWING_ASH_CANDY', 'ITEM_DECON_SPRAY',
      'ITEM_FILTERED_RATIONS', 'ITEM_OVERCLOCKED_CAPACITOR'], 1,
     'KESTREL: You walked past three HALCYON markers to get here. Good. Nobody else bothers.|'
     'This camp is RUSTBREAKER ground. We sell what the glass gives up. Buying?',
     'A WELLNESS OFFICE courier dropped this in the sand. Soil figures. The real ones.'),
    ('OldHighway', (88, 14), 'DOYLE', 'OBJ_EVENT_GFX_MANIAC', 'BRACE', 'OBJ_EVENT_GFX_WOMAN_4',
     ['ITEM_TM_SHADOW_BALL', 'ITEM_TM_GIGA_DRAIN', 'ITEM_TM_FIRE_BLAST', 'ITEM_TM_BLIZZARD', 'ITEM_TM_THUNDER',
      'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_SAFETY_GOGGLES', 'ITEM_GLOWING_CORE_SHARD', 'ITEM_GLOWING_ASH_CANDY',
      'ITEM_DECON_SPRAY', 'ITEM_FILTERED_RATIONS', 'ITEM_LEAD_LINED_VEST', 'ITEM_OVERCLOCKED_CAPACITOR'], 2,
     'DOYLE: Every wreck on this highway had something in the boot. We got there before HALCYON\'s trucks.|'
     'RUSTBREAKER prices. No file, no questions. Buying?',
     'From a HALCYON flight van that never made it off the highway. A flight order, timed.'),
]
CAMP_STORY = [6, 12, 16]          # = sCampOpen in src/ashen_factions.c
DRIVE_PRICE = 2000
# Bootleg move burner: every dealer writes these six moves into any POKeMON (universal moves in
# special_movesets.json); paid only if the move takes.
BURNER_PRICE = 3000
BURNER = ['JURY_RIG', 'ACID_WASH', 'BLACKOUT_PULSE', 'SCAVENGE', 'PURGE_PROTOCOL', 'DATA_WIPE']
BURNER_NAMES = ['JURY-RIG', 'ACID WASH', 'BLACKOUT PULSE', 'SCAVENGE', 'PURGE PROTOCOL', 'DATA WIPE']
MOVE_IDS = {'JURY_RIG': 858, 'ACID_WASH': 859, 'BLACKOUT_PULSE': 860, 'SCAVENGE': 861, 'PURGE_PROTOCOL': 862, 'DATA_WIPE': 863}
REPORT_PAY = 5000

# ---------------- patrols ----------------
# (map, target, slot, alias, name, gfx, pic, gender, facing, team, intro, defeat, after)
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv=20, itm=None):
    return '%s%s\nLevel: %d\n%s\n' % (sp, ' @ ' + itm if itm else '', lv, IV(iv))
PATROLS = [
    ('WitheredWalk', (27, 10), 'TRAINER_NOLEN', 'TRAINER_PATROL_WITHERED', 'HARGROVE', 'OBJ_EVENT_GFX_WOMAN_5', 'Rocket Grunt F Frlg', 'Female',
     'MOVEMENT_TYPE_FACE_LEFT', [mon('Magnemite', 24), mon('Skarmory', 25)],
     'HALCYON QUARANTINE PATROL. Your name is on our list. Step over here.|Your POKéMON are contraband until HALCYON says otherwise.',
     'You... that\'s obstruction.', 'Fine. I didn\'t see you. I\'ll lose the page. Don\'t make me find it again.'),
    ('OldHighway', (55, 9), 'TRAINER_STAN', 'TRAINER_PATROL_HIGHWAY', 'ROWE', 'OBJ_EVENT_GFX_BLACK_BELT', 'Rocket Grunt M Frlg', 'Male',
     'MOVEMENT_TYPE_FACE_RIGHT', [mon('Magneton', 36), mon('Bronzong', 36), mon('Skarmory', 37)],
     'HALCYON QUARANTINE PATROL. Flagged file, flagged face. You\'re coming in for screening.',
     'Stand down... standing down.', 'Go on, then. The report says the road was empty.'),
    ('PylonWalk', (30, 7), 'TRAINER_BARRY', 'TRAINER_PATROL_PYLON', 'VANCE', 'OBJ_EVENT_GFX_BLACK_BELT', 'Rocket Grunt M Frlg', 'Male',
     'MOVEMENT_TYPE_FACE_LEFT', [mon('Magnezone', 54), mon('Corviknight', 54), mon('Metagross', 55, itm='Sitrus Berry')],
     'HALCYON QUARANTINE PATROL. The SPIRE wants a word with you. I\'m the word.',
     'The SPIRE won\'t like this.', 'I\'ll tell them the pylons were quiet today.'),
]
ALIASES = [p[3] for p in PATROLS]

# ---------------- flags / var ----------------
fh = rd('include/constants/flags.h')
for i in range(3):
    v = 0x94D + i
    fh = re.sub(r'#define FLAG_UNUSED_0x%X\s+\(DAILY_FLAGS_START \+ 0x%X\) // Unused Flag' % (v, v - 0x920),
                '#define FLAG_DAILY_ASHEN_PATROL_%d (DAILY_FLAGS_START + 0x%X) // Ashen Requiem: a HALCYON patrol beaten today (gen_factions.py)'
                % (i + 1, v - 0x920), fh)
    assert 'FLAG_DAILY_ASHEN_PATROL_%d ' % (i + 1) in fh
open('include/constants/flags.h', 'w').write(fh)
vh = rd('include/constants/vars.h')
if 'VAR_ASHEN_FACTIONS' not in vh:
    vh = vh.replace('#define VAR_TRICK_HOUSE_BEING_WATCHED_STATE              0x40A5\n',
                    '#define VAR_TRICK_HOUSE_BEING_WATCHED_STATE              0x40A5\n'
                    '#define VAR_ASHEN_FACTIONS                               0x40A5 // Ashen Requiem: FACTIONS (camps found 0-2, reported 3-5, drives 6-8, patrols beaten 9-11; only the vanilla Trick House used it)\n', 1)
    assert 'VAR_ASHEN_FACTIONS' in vh
    open('include/constants/vars.h', 'w').write(vh)

# ---------------- trainers ----------------
tp = rd('src/data/trainers.party')
for (m, _t, const, alias, name, gfx, pic, gender, face, team, *_r) in PATROLS:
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
add = ''.join('#define %-34s %s\n' % (p[3], p[2]) for p in PATROLS if p[3] + ' ' not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for p in PATROLS:
    if p[3] not in doc: doc += '| %s | %s | %s (HALCYON quarantine patrol, gen_factions.py) |\n' % (p[2], p[3], p[0])
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)


# ---------------- placement ----------------
def lidname(m): return re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper().replace('__', '_')


def free_temp(m, taken=()):
    """the first FLAG_TEMP_11..1F the map doesn't use yet"""
    txt = rd('data/maps/%s/map.json' % m) + rd('data/maps/%s/scripts.inc' % m)
    txt = re.sub(r'@ >>> factions.*?@ <<< factions\n', '', txt, flags=re.S)
    j = json.loads(rd('data/maps/%s/map.json' % m))
    for o in j['object_events']:
        if o.get('local_id', '').startswith(('LOCALID_RUST_', 'LOCALID_PATROL_')):
            txt = txt.replace('"flag": "%s"' % o.get('flag'), '')
    used = set(int(h, 16) for h in re.findall(r'FLAG_TEMP_([0-9A-F]+)\b', txt))
    for f in range(0x11, 0x20):
        if f not in used and f not in taken:
            return 'FLAG_TEMP_%X' % f
    raise SystemExit('no free temp flag on ' + m)


def place(m, lid, target, obj):
    """keeps an object where an earlier run put it, else finds open reachable floor near target"""
    j = cr.map_json(m)
    old = [o for o in j['object_events'] if o.get('local_id') == lid]
    if old:
        o = old[0]; o.update({k: v for k, v in obj.items()}); wj('data/maps/%s/map.json' % m, j); cr._maps[m] = j
        return o['x'], o['y']
    cr._maps[m] = j
    cr.check(m)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    goodxy = {(x, y): z for (x, y, z) in good}
    busy = {(e['x'], e['y']) for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) +
            (j.get('bg_events') or []) + j['object_events']}
    sight = set()
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE': continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, n + 1): sight.add((o['x'] + dx * k, o['y'] + dy * k))
    tx, ty = target
    best = None
    for (x, y), z in goodxy.items():
        if not (2 <= x < L.W - 2 and 2 <= y < L.H - 2) or (x, y) in sight: continue
        if beh[(x, y)] not in ('MB_NORMAL', 'MB_SHORT_GRASS', 'MB_SAND', 'MB_ASHGRASS') or L.get(x, y)[2] in (0, 15): continue
        if any(abs(x - bx) <= 1 and abs(y - by) <= 1 for (bx, by) in busy): continue
        nb = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
        if not all(p in goodxy for p in nb): continue
        d = (x - tx) ** 2 + (y - ty) ** 2
        if best is None or d < best[0]: best = (d, x, y, L.get(x, y)[2])
    assert best, (m, lid)
    _, x, y, z = best
    o = {'local_id': lid, 'x': x, 'y': y, 'elevation': z, 'movement_range_x': 0, 'movement_range_y': 0,
         'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0'}
    o.update(obj)
    j['object_events'].append(o)
    wj('data/maps/%s/map.json' % m, j)
    cr._maps[m] = j
    return x, y


blocks = {}          # map -> script text
trans = {}           # map -> transition lines
temps = {}           # map -> temp flags taken this run

for c, (m, target, dname, dgfx, mname, mgfx, stock, clue, intro, driveline) in enumerate(CAMPS):
    taken = temps.setdefault(m, [])
    flag = free_temp(m, [int(f[10:], 16) for f in taken]); taken.append(flag)
    base = 'LOCALID_RUST_' + lidname(m)
    P = '%s_EventScript_Rust' % m
    dx, dy = place(m, base + '_DEALER', target, {'graphics_id': dgfx, 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN',
                                                  'script': P + 'Dealer', 'flag': flag})
    mx, my = place(m, base + '_MEDIC', (dx + 3, dy), {'graphics_id': mgfx, 'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND',
                                                      'script': P + 'Medic', 'flag': flag})
    s = ''
    s += '%s_EventScript_RustTransition::\n\tsetvar VAR_0x8004, %d\n\tspecial AshenCampStands\n' % (m, c)
    s += '\tgoto_if_eq VAR_RESULT, FALSE, %s_EventScript_RustHide\n\tclearflag %s\n\treturn\n' % (m, flag)
    s += '%s_EventScript_RustHide::\n\tsetflag %s\n\treturn\n\n' % (m, flag)
    s += '%sDealer::\n\tlock\n\tfaceplayer\n' % P
    s += '\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % c
    s += '\tgoto_if_eq VAR_RESULT, TRUE, %sMenu\n' % P
    s += '\tsetvar VAR_0x8004, %d\n\tspecial AshenCampFound\n' % c
    s += '\tmsgbox %s_Text_RustIntro, MSGBOX_DEFAULT\n' % m
    s += '%sMenu::\n\tmessage %s_Text_RustWhat\n\twaitmessage\n' % (P, m)
    s += ('\tdynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, AshenRust_Text_Trade, AshenRust_Text_Drive, AshenRust_Text_Burner, gText_Cancel2\n'
          '\tswitch VAR_RESULT\n\tcase 0, %sTrade\n\tcase 1, %sDrive\n\tcase 2, %sBurner\n' % (P, P, P))
    s += '\tmsgbox AshenRust_Text_Bye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
    s += ('%sTrade::\n\tmessage AshenRust_Text_Stock\n\twaitmessage\n\tspecial AshenBlackMarketOpen\n'
          '\tpokemart %s_RustStock\n\tspecial AshenBlackMarketClose\n\tgoto %sMenu\n\n') % (P, m, P)
    s += '%sBurner::\n\tcall AshenRust_EventScript_Burner\n\tgoto %sMenu\n\n' % (P, P)
    s += '%sDrive::\n\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (P, 6 + c)
    s += '\tgoto_if_eq VAR_RESULT, TRUE, %sDriveAgain\n' % P
    s += '\tspecialvar VAR_RESULT, AshenCampSnitch\n\tgoto_if_eq VAR_RESULT, TRUE, AshenRust_EventScript_Snitch\n'
    s += '\tmsgbox %s_Text_RustDrive, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sMenu\n' % (m, P)
    s += '\tcheckmoney %d\n\tgoto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_NoMoney\n' % DRIVE_PRICE
    s += '\tremovemoney %d\n\tplayse SE_SHOP\n\twaitse\n' % DRIVE_PRICE
    s += '\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (6 + c)
    s += '%sDriveRead::\n\tplayse SE_PC_LOGIN\n\tmsgbox AshenRust_Text_Plug, MSGBOX_DEFAULT\n' % P
    s += '\tmsgbox Text_AshenTerminal_%d, MSGBOX_DEFAULT\n' % clue
    s += '\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % clue
    s += '\tgoto %sMenu\n\n' % P
    s += '%sDriveAgain::\n\tmsgbox AshenRust_Text_DriveAgain, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sDriveRead\n\tgoto %sMenu\n\n' % (P, P, P)
    s += '%sMedic::\n\tlock\n\tfaceplayer\n\tmsgbox %s_Text_RustMedic, MSGBOX_DEFAULT\n' % (P, m)
    s += '\tcall Common_EventScript_OutOfCenterPartyHeal\n\tmsgbox AshenRust_Text_Healed, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
    s += '\t.align 2\n%s_RustStock:\n' % m + ''.join('\t.2byte %s\n' % i for i in stock) + '\tpokemartlistend\n\n'
    s += textblock('%s_Text_RustIntro' % m, intro)
    s += textblock('%s_Text_RustWhat' % m, '%s: What\'ll it be?' % dname)
    s += textblock('%s_Text_RustDrive' % m, '%s: %s ¥%d and it\'s yours. Deal?' % (dname, driveline, DRIVE_PRICE))
    s += textblock('%s_Text_RustMedic' % m, '%s: Camp rules. Nobody bleeds here, file or no file. Let\'s see them.' % mname)
    blocks[m] = blocks.get(m, '') + s
    trans.setdefault(m, []).append('%s_EventScript_RustTransition' % m)
    print('camp  %-18s dealer %d,%d  medic %d,%d  %s' % (m, dx, dy, mx, my, flag))

for p, (m, target, const, alias, name, gfx, pic, gender, face, team, intro, defeat, after) in enumerate(PATROLS):
    taken = temps.setdefault(m, [])
    flag = free_temp(m, [int(f[10:], 16) for f in taken]); taken.append(flag)
    lid = 'LOCALID_PATROL_' + lidname(m)
    P = '%s_EventScript_Patrol' % m
    x, y = place(m, lid, target, {'graphics_id': gfx, 'movement_type': face, 'trainer_type': 'TRAINER_TYPE_NORMAL',
                                  'trainer_sight_or_berry_tree_id': '4', 'script': P, 'flag': flag})
    s = '%sTransition::\n\tsetvar VAR_0x8004, %d\n\tspecial AshenPatrolOut\n' % (P, p)
    s += '\tgoto_if_eq VAR_RESULT, FALSE, %sHide\n\tclearflag %s\n\tcleartrainerflag %s\n\treturn\n' % (P, flag, alias)
    s += '%sHide::\n\tsetflag %s\n\treturn\n\n' % (P, flag)
    s += '%s::\n\ttrainerbattle_single %s, %s_Text_PatrolIntro, %s_Text_PatrolDefeat, %sWon\n' % (P, alias, m, m, P)
    s += '\tmsgbox %s_Text_PatrolAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % m
    # the first time any officer loses, they drop a CONTRABAND INHIBITOR (HALCYON seals mutants with them)
    s += '%sWon::\n\tsetvar VAR_0x8005, VAR_ASHEN_FACTIONS\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (P, 9 + p)
    s += '\tcall_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_PatrolDrop\n'
    s += '\tsetvar VAR_0x8004, %d\n\tspecial AshenPatrolBeaten\n' % p
    s += '\tmsgbox %s_Text_PatrolAfter, MSGBOX_DEFAULT\n\tfadescreen FADE_TO_BLACK\n\tremoveobject %s\n' % (m, lid)
    s += '\tsetflag %s\n\tfadescreen FADE_FROM_BLACK\n\treleaseall\n\tend\n\n' % flag
    s += textblock('%s_Text_PatrolIntro' % m, intro)
    s += textblock('%s_Text_PatrolDefeat' % m, defeat)
    s += textblock('%s_Text_PatrolAfter' % m, after)
    blocks[m] = blocks.get(m, '') + s
    trans.setdefault(m, []).append('%sTransition' % P)
    print('patrol %-17s %s at %d,%d  %s' % (m, name, x, y, flag))

for m, s in blocks.items():
    t = '%s_EventScript_FactionsTransition::\n' % m + ''.join('\tcall %s\n' % l for l in trans[m]) + '\treturn\n\n'
    replace_block('data/maps/%s/scripts.inc' % m, 'factions', t + s)
    add_transition(m, '%s_EventScript_FactionsTransition' % m)

# ---------------- shared scripts + the Wellness clerk's offer ----------------
CAMP_WHERE = ['RUSTLINE\'s east yard', 'the GLASSFIELDS', 'the OLD HIGHWAY']
out = ['@ Ashen Requiem: FACTIONS (RUSTBREAKER camps, HALCYON patrols). Generated by tools/ashen/gen_factions.py.\n\n']
out.append('AshenRust_EventScript_NoMoney::\n\tmsgbox AshenRust_Text_NoMoney, MSGBOX_DEFAULT\n\trelease\n\tend\n\n')
out.append('AshenRust_EventScript_Snitch::\n\tmsgbox AshenRust_Text_Snitch, MSGBOX_DEFAULT\n\trelease\n\tend\n\n')
# the clerk: called at the top of TheKiln_WellnessOffice_EventScript_Clerk (after the ARCHIVE interrogation)
out.append('EventScript_AshenCampReport::\n\tspecialvar VAR_RESULT, AshenCampReportable\n\tgoto_if_eq VAR_RESULT, 0, AshenRust_Ret\n')
out.append('\tlock\n\tfaceplayer\n\tmsgbox AshenRust_Text_ClerkAsk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, AshenRust_EventScript_ClerkNo\n')
for c in range(3):
    out.append('\tsetvar VAR_0x8004, %d\n\tspecialvar VAR_RESULT, AshenCampCanReport\n' % c)
    out.append('\tgoto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_Skip%d\n\tdynmultipush AshenRust_Text_Where%d, %d\n' % (c, c, c))
    out.append('AshenRust_EventScript_Skip%d:\n' % c)
out.append('\tdynmultipush gText_Cancel2, 99\n\tmessage AshenRust_Text_ClerkWhich\n\twaitmessage\n'
           '\tdynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n')
for c in range(3):
    out.append('\tgoto_if_eq VAR_RESULT, %d, AshenRust_EventScript_Report%d\n' % (c, c))
out.append('\tgoto AshenRust_EventScript_ClerkNo\n\n')
for c in range(3):
    out.append('AshenRust_EventScript_Report%d::\n\tsetvar VAR_0x8004, %d\n\tspecial AshenCampReport\n' % (c, c))
    out.append('\tmsgbox AshenRust_Text_Reported%d, MSGBOX_DEFAULT\n\taddmoney %d\n\tplayse SE_SHOP\n\twaitse\n' % (c, REPORT_PAY))
    out.append('\tmsgbox AshenRust_Text_ClerkThanks, MSGBOX_DEFAULT\n\trelease\n\tend\n\n')
out.append('AshenRust_EventScript_ClerkNo::\n\tmsgbox AshenRust_Text_ClerkNo, MSGBOX_DEFAULT\n\treturn\n\n')
out.append('AshenRust_Ret::\n\treturn\n\n')
out.append('AshenRust_EventScript_PatrolDrop::\n\tmsgbox AshenRust_Text_PatrolDrop, MSGBOX_DEFAULT\n'
           '\tgiveitem ITEM_CONTRABAND_INHIBITOR\n\treturn\n\n')
out.append('AshenRust_Text_Trade:\n\t.string "TRADE$"\n\nAshenRust_Text_Drive:\n\t.string "DATA DRIVE$"\n\n'
           'AshenRust_Text_Burner:\n\t.string "MOVE BURNER$"\n\n')
# Shared burner: pick one of the six (move info panel), teach through the tutor path, pay if it took.
out.append('AshenRust_EventScript_Burner::\n\tmsgbox AshenRust_Text_BurnerHello, MSGBOX_DEFAULT\n'
           'AshenRust_EventScript_BurnerList::\n')
for k, mv in enumerate(BURNER):
    out.append('\tdynmultipush AshenRust_Text_Burn%d, %d\n' % (k, 0x1000 + MOVE_IDS[mv]))
out.append('\tdynmultipush gText_Cancel2, 99\n\tsetvar VAR_0x8005, 1\n\tmessage AshenRust_Text_BurnerWhich\n\twaitmessage\n'
           '\tdynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_ASHEN_INFO\n'
           '\tgoto_if_lt VAR_RESULT, 0x1000, AshenRust_Ret\n\tgoto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenRust_Ret\n'
           '\tsubvar VAR_RESULT, 0x1000\n\tcopyvar VAR_0x8009, VAR_RESULT\n'
           '\tcheckmoney %d\n\tgoto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_BurnerBroke\n'
           '\tbuffermovename STR_VAR_2, VAR_0x8009\n\tmsgbox AshenRust_Text_BurnerWho, MSGBOX_DEFAULT\n'
           '\tcopyvar VAR_0x8005, VAR_0x8009\n\tcall MoveTutor_EventScript_OpenBox\n'
           '\tgoto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_BurnerList\n'
           '\tremovemoney %d\n\tplayse SE_SHOP\n\twaitse\n\tmsgbox AshenRust_Text_BurnerDone, MSGBOX_DEFAULT\n\treturn\n\n' % (BURNER_PRICE, BURNER_PRICE))
out.append('AshenRust_EventScript_BurnerBroke::\n\tmsgbox AshenRust_Text_NoMoney, MSGBOX_DEFAULT\n\treturn\n\n')
for k, nm in enumerate(BURNER_NAMES):
    out.append('AshenRust_Text_Burn%d:\n\t.string "%s$"\n\n' % (k, nm))
out.append(textblock('AshenRust_Text_BurnerHello', 'Bootleg move discs. We cut them off HALCYON crew tech: they burn straight into any POKeMON, no TM licence needed.|¥%d a burn, and only if it takes.' % BURNER_PRICE))
out.append(textblock('AshenRust_Text_BurnerWhich', 'Which disc?'))
out.append(textblock('AshenRust_Text_BurnerWho', '{STR_VAR_2}. Which POKeMON gets it?'))
out.append(textblock('AshenRust_Text_BurnerDone', 'Burned clean. Don\'t tell HALCYON where you got it.'))

for c in range(3):
    out.append('AshenRust_Text_Where%d:\n\t.string "%s$"\n\n' % (c, CAMP_WHERE[c].replace("'", "'")))
    out.append(textblock('AshenRust_Text_Reported%d' % c,
                         'CLERK: %s. A RUSTBREAKER camp. Noted. HALCYON thanks you, and HALCYON pays.|'
                         'Enforcement goes in tonight. Whatever they had, it\'s ours now.' % CAMP_WHERE[c].replace('the ', 'The ', 1)))
T = {
    'Bye': 'Mind how you go. HALCYON doesn\'t patrol the ruins. Much.',
    'Stock': 'Cash up front. Prices are prices: we don\'t read files here.',
    'Plug': BLUE + 'You plug the drive into its cracked reader. A partition opens.',
    'DriveAgain': 'Same drive, same files. Want another look?',
    'NoMoney': 'Short? Come back when you\'re not.',
    'Snitch': 'A drive? Word reached us about a camp that got raided. Someone talked.|No drives for anyone from the KILN\'s side of the line. Trade\'s still open. Just about.',
    'Healed': 'There. Good as a clinic. Better: no paperwork.',
    'ClerkAsk': 'CLERK: One more thing. HALCYON pays for information on RUSTBREAKER scrap camps. Illegal salvage.|A location would make your file look a great deal better. Know of one?',
    'ClerkWhich': 'CLERK: Where?',
    'ClerkThanks': 'CLERK: Your file will reflect your cooperation.',
    'ClerkNo': 'CLERK: Pity. The offer stands.',
    'PatrolDrop': BLUE + 'The officer dropped a sealed HALCYON case in the scuffle. It holds an INHIBITOR SEAL.',
}
for k, v in T.items():
    out.append(textblock('AshenRust_Text_%s' % k, v))
open('data/scripts/ashen_factions.inc', 'w').write(''.join(out))

es = rd('data/event_scripts.s')
if 'ashen_factions.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_terminals.inc"\n',
                    '\t.include "data/scripts/ashen_terminals.inc"\n\t.include "data/scripts/ashen_factions.inc"\n', 1)
    assert 'ashen_factions.inc' in es
    open('data/event_scripts.s', 'w').write(es)
p = 'data/maps/TheKiln_WellnessOffice/scripts.inc'
t = rd(p)
hook = '\tcall EventScript_AshenCampReport @ >>> factions\n'
t = t.replace(hook, '')
if True:
    t = t.replace('\tcall EventScript_AshenInterrogate_0 @ >>> archive\n', hook + '\tcall EventScript_AshenInterrogate_0 @ >>> archive\n', 1)
    assert hook in t
    open(p, 'w').write(t)
sp = rd('data/specials.inc')
for s in ['AshenCampStands', 'AshenCampFound', 'AshenCampReportable', 'AshenCampCanReport', 'AshenCampReport',
          'AshenCampSnitch', 'AshenBlackMarketOpen', 'AshenBlackMarketClose', 'AshenPatrolOut', 'AshenPatrolBeaten',
          'AshenFactionsBuffer']:
    if '\tdef_special %s\n' % s not in sp:
        sp = sp.replace('\tdef_special AshenArchiveClues\n', '\tdef_special AshenArchiveClues\n\tdef_special %s\n' % s, 1)
open('data/specials.inc', 'w').write(sp)
print('ok')
