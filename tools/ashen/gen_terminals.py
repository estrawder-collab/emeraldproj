#!/usr/bin/env python3
"""Ashen Requiem: THE ARCHIVE. Evidence-gated terminals + interrogations (the owner's systems list, Jan 2027).

Re-runnable. Writes data/scripts/ashen_terminals.inc, points six existing bg events (terminals, logbooks, monitors) at
EventScript_AshenTerminal_N, and hooks the two officials' talk scripts (`@ >>> archive` lines). Run check_text.py and
gen_journal.py after it.

State: VAR_ASHEN_ARCHIVE (0x409F, aliases the vanilla-only VAR_MOSSDEEP_SPACE_CENTER_STATE):
  bits 0-5  = partitions decrypted (the CLUES below), bits 8-10 = DECRYPTION KEYCARD tier (0 = none, 1-4),
  bit 11 = the Kiln Wellness clerk confessed, bit 12 = the museum curator confessed, bit 13 = the STATIC's master key.
KEYCARD: the STATIC OPERATOR at the Lantern Press hands out tier 1 from story 17. Tier 2 = the Wellness clerk confesses
(SHUTTLE + SOIL), tier 3 = the curator confesses (AIRSPACE + SIRENS), tier 4 = the STATIC again after the SIPHON clue.
Confronting an official with only part of the evidence gets you stonewalled and +15 on your HALCYON file (suspicion).
Each terminal still shows its old public text; the partition is a YES/NO on top once your tier is high enough.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
from gen_letters import text

# n: (map, bg script to wrap, tier, clue title, partition text)
# archive clue -> MYCELIAL CHOIR saboteur site (gen_choir.py: the lab, the hangar, the pump house)
CHOIR_GUARD = {1: 0, 2: 1, 5: 2}

TERMINALS = [
    ('Rustline_RailCar', 'Rustline_RailCar_EventScript_Wreckage', 1, 'Shuttle log', [
        'The car\'s black box still has a partition. KEYCARD TIER 1 opens it.',
        'OPS ORDER 02:30: SUSPEND CORE SHUTTLE. REASON: SCHEDULED MAINTENANCE.',
        'AUTHORIZED: HALCYON OPERATIONS. COPY TO: WELLNESS OFFICE, THE KILN.',
        'Nobody schedules maintenance for half past two in the morning. They cleared the line first.']),
    ('Gardenshade_Lab', 'Gardenshade_Lab_EventScript_PC', 1, 'Raw soil data', [
        'Under OKONKWO\'s files sits a HALCYON sync folder. KEYCARD TIER 1 opens it.',
        'SAMPLE 7, WITHERED WALK: CAESIUM-137, 41 TIMES BACKGROUND.',
        'FILE RENAMED BY WELLNESS OFFICE: "BRUSH FIRE RESIDUE, NO ACTION."',
        'The KILN\'s WELLNESS OFFICE saw this reading. They signed something else.']),
    ('Skyway_Hangar', 'Skyway_Hangar_EventScript_Logbook', 2, 'Airspace order', [
        'The logbook\'s back cover hides a data strip. KEYCARD TIER 2 reads it.',
        'NOTICE 02:10: ALL AIRSPACE OVER THE CORE CLOSED. NO RESCUE FLIGHTS.',
        'That\'s an hour before 03:12. Someone cleared the sky before there was a fire to fly over.']),
    ('HalcyonSpire_4F', 'HalcyonSpire_4F_EventScript_Monitors', 2, 'Siren grid', [
        'One monitor has a SECURITY partition. KEYCARD TIER 2 opens it.',
        'SIREN GRID: INHIBIT SET 02:05. CONSOLE: A.T. REASON: "AVOID PANIC."',
        'The sirens didn\'t fail. They were switched off, an hour early, from this floor.']),
    ('TheCore', 'TheCore_EventScript_ControlHousing', 3, 'Spire feed', [
        'The housing\'s console still runs. A sealed partition asks for KEYCARD TIER 3.',
        'SPIRE FEED: OUTPUT NOMINAL. GRID DRAW 96% FROM CORE SIPHON.',
        'CONTAINMENT: ACTIVE. SIGNAL INSIDE: STABLE. DO NOT VENT.',
        "The CORE never went dark. It's still feeding the SPIRE. And something down there is still being kept in."]),
    ('Mirewood_PumpHouse', 'Mirewood_PumpHouse_EventScript_Log', 4, 'Deep outfall', [
        'Past the outfall log, a locked ledger. Only KEYCARD TIER 4 opens it.',
        'SECOND CHANNEL: DEEP CONTAINMENT COOLANT, DIVERTED NIGHTLY.',
        'NOTE IN THE MARGIN: "KEEP IT ASLEEP. THE CITY RUNS ON IT."',
        'HALCYON drained the swamp to keep whatever sleeps in the CORE asleep.']),
]

# official: (map, talk label, evidence clue numbers, confessed bit, new tier, stonewall line, confession pages)
OFFICIALS = [
    ('TheKiln_WellnessOffice', 'TheKiln_WellnessOffice_EventScript_Clerk', (0, 1), 11, 2,
     ['CLERK: A shuttle order? That proves nothing. Who told you to go digging in our files?',
      '...I\'ll be noting this visit.'],
     ['CLERK: ...The shuttle order AND the soil file. You have both.',
      'Fine. The SPIRE called at 02:00. Clear the line, word the reports. "Brush fire." I typed it.',
      'I thought it was to stop a panic. Then the numbers came in, and I kept typing.',
      'Take this. It\'s my clearance. TIER 2. It opens what they let me see. Maybe it opens more.']),
    ('HalcyonSpire_Museum', 'HalcyonSpire_Museum_EventScript_Curator', (2, 3), 12, 3,
     ['CURATOR: The exhibit is accurate, young one. Please lower your voice in the gallery.'],
     ['CURATOR: The airspace notice... and the siren grid. Both before 03:12.',
      'I wrote the NIGHT exhibit from a draft the Director sent down. "A natural event."',
      'I knew the times didn\'t fit. I hung it anyway. It was a beautiful frame.',
      "Here. My archive key. TIER 3. The CORE's housing has a console they never wiped."]),
]

# SAMPLE partitions (the owner's gameplay-loops spec: partitions that need a mutant sample). VAR_ASHEN_ARCHIVE bit 6 / 7.
# terminal n: (bit, gate, ask page, pages). gate = a tuple of exact species (any one owned, party or PC) or an int (that
# many of the eight Cinderhall mutant lines owned, special CountCinderhallMutantsCaught). Needs a KEYCARD (any tier).
SAMPLES = {
    1: (6, ('SPECIES_PARAS_CINDERHALL', 'SPECIES_PARASECT_CINDERHALL'),
        "OKONKWO's analyser takes a live sample. Your CINDERHALL PARASECT line fits the reader. Match it against the sync folder?",
        ['MATCH: SPORE PROTEIN CARRIES CORE COOLANT TRACER C-7.',
         'HALCYON NOTE: "MUTATION RATE WITHIN PROJECTIONS. DO NOT PUBLISH."',
         'They knew the POKeMON would change. They had projections for it.']),
    4: (7, 5,
        'A registry folder wants five specimen scans. You own {STR_VAR_1} of the CINDERHALL mutant lines. Upload them?',
        ['SEEDBED REGISTRY: EIGHT LINES EXPECTED. WEEZING, MUK, PARASECT, SKARMORY, TANGROWTH, LANTURN, MAROWAK, PORYGON-Z.',
         'FIRST SIGHTINGS EXPECTED WITHIN SIX MONTHS OF RELEASE. FILED UNDER THE RENEWAL PLAN.',
         'The list is dated before the ASHFALL. They knew what the CORE would make, down to the species.']),
}

HEAD = '@ Ashen Requiem: THE ARCHIVE (tools/ashen/gen_terminals.py writes this file). State in VAR_ASHEN_ARCHIVE.\n\n'


def bits(test):
    return '\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % test


def main():
    inc = [HEAD]
    # the keycard's own use from the bag
    inc.append('EventScript_AshenKeycard::\n\tlockall\n\tspecialvar VAR_RESULT, AshenArchiveTier\n'
               '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n\tspecialvar VAR_RESULT, AshenArchiveClues\n'
               '\tbuffernumberstring STR_VAR_2, VAR_RESULT\n\tmsgbox Text_AshenKeycard, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n')
    inc.append(text('Text_AshenKeycard', ['DECRYPTION KEYCARD: clearance TIER {STR_VAR_1}. Partitions decrypted: {STR_VAR_2} of 6.']))
    for n, (m, orig, tier, title, pages) in enumerate(TERMINALS):
        L = 'EventScript_AshenTerminal_%d' % n
        inc.append('%s::\n\tlockall\n' % L)
        if n in CHOIR_GUARD:       # a MYCELIAL CHOIR saboteur may be at this terminal (gen_choir.py)
            inc.append('\tcall EventScript_AshenChoirGuard_%d\n' % CHOIR_GUARD[n])
        inc.append('\tspecialvar VAR_RESULT, AshenArchiveTier\n\tgoto_if_eq VAR_RESULT, 0, %s_Public\n' % L)
        inc.append(bits(n) + '\tgoto_if_eq VAR_RESULT, TRUE, %s_Again\n' % L)
        inc.append('\tspecialvar VAR_RESULT, AshenArchiveTier\n\tgoto_if_lt VAR_RESULT, %d, %s_Locked\n' % (tier, L))
        inc.append('\tplayse SE_PC_LOGIN\n\tmsgbox Text_AshenTerminal_%d_Ask, MSGBOX_YESNO\n' % n)
        inc.append('\tgoto_if_eq VAR_RESULT, NO, %s_Public\n' % L)
        inc.append('%s_Read::\n\tplayse SE_SELECT\n\tmsgbox Text_AshenTerminal_%d, MSGBOX_DEFAULT\n' % (L, n))
        inc.append('\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % n)
        if n in SAMPLES:
            inc.append('\tcall EventScript_AshenSample_%d\n' % n)
        inc.append('\treleaseall\n\tend\n\n')
        inc.append('%s_Again::\n\tmsgbox Text_AshenTerminal_Again, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %s_Read\n'
                   '\tgoto %s_Public\n\n' % (L, L, L))
        inc.append('%s_Locked::\n\tbuffernumberstring STR_VAR_1, %d\n\tmsgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT\n'
                   '\tgoto %s_Public\n\n' % (L, tier, L))
        inc.append('%s_Public::\n' % L + ('\tcall EventScript_AshenSample_%d\n' % n if n in SAMPLES else '')
                   + '\treleaseall\n\tgoto %s\n\n' % orig)
        inc.append(text('Text_AshenTerminal_%d_Ask' % n, [pages[0] + ' DECRYPT it?']))
        inc.append(text('Text_AshenTerminal_%d' % n, pages[1:]))
    for n, (bit, gate, ask, pages) in SAMPLES.items():
        S = 'EventScript_AshenSample_%d' % n
        inc.append('%s::\n\tspecialvar VAR_RESULT, AshenArchiveTier\n\tgoto_if_eq VAR_RESULT, 0, %s_Ret\n' % (S, S))
        inc.append(bits(bit) + '\tgoto_if_eq VAR_RESULT, TRUE, %s_Ret\n' % S)
        if isinstance(gate, int):
            inc.append('\tspecialvar VAR_RESULT, CountCinderhallMutantsCaught\n\tgoto_if_lt VAR_RESULT, %d, %s_Ret\n'
                       '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n' % (gate, S))
        else:
            for sp in gate:
                inc.append('\tsetvar VAR_0x8004, %s\n\tspecial CheckExactSpeciesOwned\n\tgoto_if_eq VAR_RESULT, TRUE, %s_Have\n' % (sp, S))
            inc.append('\tgoto %s_Ret\n%s_Have::\n' % (S, S))
        inc.append('\tplayse SE_PC_LOGIN\n\tmsgbox Text_AshenSample_%d_Ask, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %s_Ret\n' % (n, S))
        inc.append('\tplayse SE_PIN\n\tmsgbox Text_AshenSample_%d, MSGBOX_DEFAULT\n' % n)
        inc.append('\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % bit)
        inc.append('%s_Ret::\n\treturn\n\n' % S)
        inc.append(text('Text_AshenSample_%d_Ask' % n, [ask]))
        inc.append(text('Text_AshenSample_%d' % n, pages))
    inc.append(text('Text_AshenTerminal_Again', ['The decrypted partition is still open. Read it again?']))
    inc.append(text('Text_AshenTerminal_Locked', ['An ENCRYPTED PARTITION. Your KEYCARD doesn\'t clear it. It needs TIER {STR_VAR_1}.']))

    for k, (m, label, clues, cbit, tier, stone, conf) in enumerate(OFFICIALS):
        L = 'EventScript_AshenInterrogate_%d' % k
        inc.append('%s::\n' % L + bits(cbit) + '\tgoto_if_eq VAR_RESULT, TRUE, %s_Ret\n' % L)
        inc.append('\tsetvar VAR_0x8004, %d\n\tspecialvar VAR_RESULT, AshenArchiveEvidence\n' % sum(1 << c for c in clues))
        inc.append('\tgoto_if_eq VAR_RESULT, 0, %s_Ret\n\tlock\n\tfaceplayer\n' % L)
        inc.append('\tmsgbox Text_AshenInterrogate_Ask, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %s_No\n' % L)
        inc.append('\tsetvar VAR_0x8004, %d\n\tspecialvar VAR_RESULT, AshenArchiveEvidence\n' % sum(1 << c for c in clues))
        inc.append('\tgoto_if_lt VAR_RESULT, %d, %s_Stone\n' % (len(clues), L))
        inc.append('\tplayse SE_PIN\n\tapplymovement VAR_LAST_TALKED, Common_Movement_ExclamationMark\n\twaitmovement 0\n')
        inc.append('\tmsgbox Text_AshenInterrogate_%d, MSGBOX_DEFAULT\n' % k)
        inc.append('\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % cbit)
        inc.append('\tsetvar VAR_0x8004, %d\n\tspecial AshenArchiveSetTier\n\tbuffernumberstring STR_VAR_1, %d\n' % (tier, tier))
        inc.append('\tplayse SE_PC_LOGIN\n\tmsgbox Text_AshenKeycardUp, MSGBOX_DEFAULT\n\trelease\n\tend\n\n')
        inc.append('%s_Stone::\n\tmsgbox Text_AshenInterrogate_%d_Stone, MSGBOX_DEFAULT\n\tspecial AshenSuspicionStonewall\n'
                   '\trelease\n\tend\n\n' % (L, k))
        inc.append('%s_No::\n\trelease\n%s_Ret::\n\treturn\n\n' % (L, L))
        inc.append(text('Text_AshenInterrogate_%d' % k, conf))
        inc.append(text('Text_AshenInterrogate_%d_Stone' % k, stone))
    inc.append(text('Text_AshenInterrogate_Ask', ['EVIDENCE: Put what you decrypted in front of them?']))
    inc.append(text('Text_AshenKeycardUp', ['{COLOR BLUE}{SHADOW LIGHT_BLUE}Your DECRYPTION KEYCARD now clears TIER {STR_VAR_1}.']))

    # the STATIC OPERATOR: tier 1 from story 17, tier 4 once the SIPHON partition is read (clue 4)
    inc.append('EventScript_AshenStaticHooks::\n\tcall EventScript_AshenStaticKeycard\n\tcall EventScript_AshenStaticScrub\n\treturn\n\n')
    inc.append('EventScript_AshenStaticKeycard::\n\tgoto_if_lt VAR_ASHEN_STORY, 17, EventScript_AshenStaticKeycard_Ret\n'
               '\tspecialvar VAR_RESULT, AshenArchiveTier\n\tgoto_if_eq VAR_RESULT, 0, EventScript_AshenStaticKeycard_Give\n'
               + bits(13) + '\tgoto_if_eq VAR_RESULT, TRUE, EventScript_AshenStaticKeycard_Ret\n'
               + bits(4) + '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenStaticKeycard_Ret\n'
               '\tmsgbox Text_AshenStaticMaster, MSGBOX_DEFAULT\n'
               '\tsetvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 13\n\tspecial AshenBitSet\n'
               '\tsetvar VAR_0x8004, 4\n\tspecial AshenArchiveSetTier\n\tbuffernumberstring STR_VAR_1, 4\n'
               '\tplayse SE_PC_LOGIN\n\tmsgbox Text_AshenKeycardUp, MSGBOX_DEFAULT\n\treturn\n\n'
               'EventScript_AshenStaticKeycard_Give::\n\tmsgbox Text_AshenStaticGive, MSGBOX_DEFAULT\n'
               '\tgiveitem ITEM_DECRYPTION_KEYCARD\n\tsetvar VAR_0x8004, 1\n\tspecial AshenArchiveSetTier\n'
               '\tmsgbox Text_AshenStaticGive2, MSGBOX_DEFAULT\nEventScript_AshenStaticKeycard_Ret::\n\treturn\n\n')
    inc.append(text('Text_AshenStaticGive', ['STATIC OPERATOR: Before you go. HALCYON left its old terminals running all over the city.',
                                             'Their public logs are lies. Under them sit partitions. This card opens the shallow ones.']))
    inc.append(text('Text_AshenStaticGive2', ['Try the shuttle wreck in RUSTLINE and OKONKWO\'s PC in GARDENSHADE.',
                                              'Take what you find to the people who signed it. Officials talk when you have both halves.',
                                              'Go in with half, and they\'ll just put your name on a list.']))
    inc.append(text('Text_AshenStaticMaster', ['STATIC OPERATOR: The SPIRE FEED... it\'s still running on the CORE?',
                                               'Then the Director\'s own keys are in that grid. Give me the card. ...There. Master clearance.']))
    open('data/scripts/ashen_terminals.inc', 'w').write(''.join(inc))

    # bg events -> terminal scripts
    for n, (m, orig, *_r) in enumerate(TERMINALS):
        p = 'data/maps/%s/map.json' % m
        j = json.load(open(p))
        hits = 0
        for b in j['bg_events']:
            if b.get('script') in (orig, 'EventScript_AshenTerminal_%d' % n):
                b['script'] = 'EventScript_AshenTerminal_%d' % n
                hits += 1
        assert hits, (m, orig)
        open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')

    # officials: a call at the top of their talk script
    for k, (m, label, *_r) in enumerate(OFFICIALS):
        p = 'data/maps/%s/scripts.inc' % m
        s = open(p).read()
        s = re.sub(r'\tcall EventScript_AshenInterrogate_\d+ @ >>> archive\n', '', s)
        head = label + '::\n'
        assert head in s, label
        # after the RUSTBREAKER camp report if gen_factions.py put one there (the report asks first)
        rep = head + '\tcall EventScript_AshenCampReport @ >>> factions\n'
        at = rep if rep in s else head
        s = s.replace(at, at + '\tcall EventScript_AshenInterrogate_%d @ >>> archive\n' % k, 1)
        open(p, 'w').write(s)
    print('archive: %d terminals, %d officials' % (len(TERMINALS), len(OFFICIALS)))


if __name__ == '__main__':
    main()
