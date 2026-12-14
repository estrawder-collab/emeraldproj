#!/usr/bin/env python3
"""Ashen Requiem: the FIELD JOURNAL (key item 894, re-runnable; data/scripts/ashen_journal.inc).

Using it opens a chapter menu (LETTERS / WITNESSES / THE PARENT / HALCYON PAPERS / THE NAMES); each chapter lists only
the entries you have found, and picking one shows a short note of what it said. The landlady gives it with the
Pokedex (story 2 -> 3), and saves past that get it on their next talk with her. Conditions read the quests' own state:
VAR_ASHEN_LETTERS bits (AshenLetterTest), VAR_ASHEN_INQUIRY bits (AshenInquiryTest), flags and VAR_ASHEN_STORY.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
P = 'AshenJournal'


def letter(i): return ('setvar VAR_0x8004, %d\n\tspecial AshenLetterTest\n\tgoto_if_eq VAR_RESULT, FALSE' % i)
def witness(i): return ('setvar VAR_0x8004, %d\n\tspecial AshenInquiryTest\n\tgoto_if_eq VAR_RESULT, FALSE' % i)
def flag(f): return 'goto_if_unset %s,' % f
def story(n): return 'goto_if_lt VAR_ASHEN_STORY, %d,' % n


# chapter -> [(menu label, condition (script line ending in a jump to the skip label), note paragraphs)]
CHAPTERS = [
    ('LETTERS', [
        ('To MRS. ODELL', letter(0), ['From TOMAS, CORE maintenance: home Thursday, doubles until the vents are fixed.', 'He never came home.']),
        ('To MAE', letter(1), ['From JORAN, welding crew: the alarm panel was "down for maintenance" that week.']),
        ('To BROTHER AMMON', letter(2), ['From a HALCYON clerk, "E.": they shredded the inspection reports the day before 03:12.']),
        ('To SIGNALMAN PIKE', letter(3), ['A rail rota: a double shift on the express line, 03:00 to 07:00. It never reached him.']),
        ('To SMITH TOVE', letter(4), ['An apprentice\'s bellows design. "Can we build it Monday, boss?"']),
        ('To OLD ROWAN', letter(5), ['Blue tomato seeds from his sister\'s allotment. Still sealed.']),
        ('To CONDUCTOR AMSEL', letter(6), ['CORE SHUTTLE operations: service suspended after the 02:30 run. They knew at half past two.']),
        ('The last letter', flag('FLAG_ASHEN_LETTERS_DONE'), ['To your family, posted the evening before: the vents acting up, nobody listening. Pancakes on Sunday.']),
    ]),
    ('WITNESSES', [
        ('DORA, signals', witness(0), ['The shuttle board read ALL CLEAR all night. The last trip left at 02:30. No stop order came.']),
        ('HUGH, engineer', witness(1), ['Coolant pressure fell off a cliff at 02:51. HALCYON took the logbook next morning.']),
        ('NELL, farmer', witness(2), ['No sirens, before or after. A bang at 03:12 and a white sky.']),
        ('ABEL, sexton', witness(3), ['412 death certificates, signed in one night. Every one says "fire."']),
        ('RHYS, stoker', witness(4), ['Three days after, the furnace crews burned boxes of CORE maintenance records. One page survived: FAILED.']),
        ('OONA, keyclerk', witness(5), ['The DIRECTOR\'S KEY went out at 02:58 and came back at 03:20.']),
        ('SOLANGE\'s file', 'setvar VAR_0x8004, 14\n\tspecial AshenInquiryTest\n\tgoto_if_eq VAR_RESULT, FALSE',
         ['He knew. He went down there, came back eight minutes after, and nobody stopped him. Filed with the PRESS.']),
    ]),
    ('THE PARENT', [
        ('Engineer\'s ID', story(6), ['Found in the wrecked CORE SHUTTLE car in RUSTLINE: your parent\'s CORE engineer ID.']),
        ('The vision', story(19), ['VESPER\'s reading: your parent at the console, trying to vent the CORE. The safeties locked under "the DIRECTOR\'S KEY."']),
        ('Notebook page 1', flag('FLAG_ASHEN_PAGE_1'), ['A page from your parent\'s notebook, found in the shuttle wreck.']),
        ('Notebook page 2', flag('(FLAG_ASHEN_PAGE_1+1)'), ['A page from your parent\'s notebook, found at the CORE\'s control housing.']),
        ('Notebook page 3', flag('(FLAG_ASHEN_PAGE_1+2)'), ['A page from your parent\'s notebook, found in the SUNKEN INTAKE.']),
        ('Notebook page 4', flag('(FLAG_ASHEN_PAGE_1+3)'), ['A page from your parent\'s notebook, found at the UNDERTOW berth.']),
        ('The recorder', flag('FLAG_ASHEN_FOUND_RECORDER'), ['The CORE\'s control recorder, cemented into a HALCYON crate: your parent\'s last words, and the order that overrode them.']),
        ('The desk letter', flag('FLAG_ASHEN_HOME_LETTER'), ['On the desk at home, 02:50 that night. The last thing your parent wrote.']),
    ]),
    ('HALCYON PAPERS', [
        ('Soil report', story(11), ['OKONKWO\'s lab in GARDENSHADE: the soil isn\'t burnt. It\'s irradiated.']),
        ('Burn manifest', story(14), ['VOSS\'s manifest from the FURNACE TUNNELS: what HALCYON burned, and when.']),
        ('Control log', story(25), ['Shown by SISTER MAELIS in the CATACOMBS: a manual override at 03:12, keyed by DIRECTOR\'S KEY: A. THANE.']),
        ('Renewal Plan', story(33), ['From the Director\'s desk: the CINDERHALL RENEWAL PLAN, dated six months before the disaster.']),
        ('Thane\'s letter', flag('FLAG_ASHEN_RESIDENCE_LETTER'), ['Unsent, in the THANE RESIDENCE. Addressed to MARA.']),
    ]),
    ('THE NAMES', [
        ('Chalk lists', 'special AshenJournalNamesCount\n\tgoto_if_eq VAR_RESULT, 0,',
         ['Lists of the dead chalked on walls across the burn zone. You have copied {STR_VAR_1} of the twelve.']),
    ]),
]


def main():
    s = '@ Ashen Requiem: the FIELD JOURNAL (tools/ashen/gen_journal.py).\nEventScript_AshenJournal::\n\tlockall\n'
    s += '%s_Chapters::\n' % P
    s += '\tmessage %s_Text_Open\n\twaitmessage\n' % P
    for k, (name, entries) in enumerate(CHAPTERS):
        s += '\tdynmultipush %s_Text_Ch%d, %d\n' % (P, k, k)
    s += '\tdynmultipush %s_Text_Close, 99\n' % P
    s += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n'
    for k in range(len(CHAPTERS)):
        s += '\tgoto_if_eq VAR_RESULT, %d, %s_Ch%d\n' % (k, P, k)
    s += '\tcloseMessage\n\treleaseall\n\tend\n\n'.replace('closeMessage', 'closemessage')
    body = ''
    for k, (name, entries) in enumerate(CHAPTERS):
        s += '%s_Ch%d::\n\tsetvar VAR_0x8009, 0\n' % (P, k)
        for e, (label, cond, note) in enumerate(entries):
            skip = '%s_Ch%dSkip%d' % (P, k, e)
            s += '\t%s %s\n' % (cond, skip)
            s += '\tdynmultipush %s_Text_Ch%dE%d, %d\n\taddvar VAR_0x8009, 1\n%s:\n' % (P, k, e, e, skip)
        s += '\tgoto_if_eq VAR_0x8009, 0, %s_Empty\n' % P
        s += '\tmessage %s_Text_Ch%d\n\twaitmessage\n' % (P, k)
        s += '\tdynmultipush %s_Text_Back, 99\n\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n' % P
        for e in range(len(entries)):
            s += '\tgoto_if_eq VAR_RESULT, %d, %s_Ch%dRead%d\n' % (e, P, k, e)
        s += '\tgoto %s_Chapters\n\n' % P
        for e, (label, cond, note) in enumerate(entries):
            s += '%s_Ch%dRead%d::\n' % (P, k, e)
            if '{STR_VAR_1}' in note[0]:
                s += '\tspecial AshenJournalNamesCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT\n'
            s += '\tmsgbox %s_Text_Ch%dN%d, MSGBOX_DEFAULT\n\tgoto %s_Ch%d\n\n' % (P, k, e, P, k)
            body += '%s_Text_Ch%dE%d:\n\t.string "%s$"\n\n' % (P, k, e, label)
            body += text('%s_Text_Ch%dN%d' % (P, k, e), note)
        body += '%s_Text_Ch%d:\n\t.string "%s$"\n\n' % (P, k, name)
    s += '%s_Empty::\n\tmsgbox %s_Text_Empty, MSGBOX_DEFAULT\n\tgoto %s_Chapters\n\n' % (P, P, P)
    s += body
    s += '%s_Text_Close:\n\t.string "CLOSE$"\n\n%s_Text_Back:\n\t.string "BACK$"\n\n' % (P, P)
    s += text('%s_Text_Open' % P, ['The FIELD JOURNAL. Which chapter?'])
    s += text('%s_Text_Empty' % P, ['Nothing written in this chapter yet.'])
    open('data/scripts/ashen_journal.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/scripts/ashen_journal.inc"\n'
    if inc not in es:
        a = '\t.include "data/scripts/ashen_letters.inc"\n'
        es = es.replace(a, a + inc); open('data/event_scripts.s', 'w').write(es)
    # the landlady hands it over
    p = 'data/maps/SaltgateDocks_PlayerFlat/scripts.inc'
    t = open(p).read()
    if 'ITEM_FIELD_JOURNAL' not in t:
        t = t.replace('\tmsgbox SaltgateDocks_PlayerFlat_Text_TownMap, MSGBOX_DEFAULT\n\tgiveitem ITEM_TOWN_MAP\n',
                      '\tmsgbox SaltgateDocks_PlayerFlat_Text_TownMap, MSGBOX_DEFAULT\n\tgiveitem ITEM_TOWN_MAP\n'
                      '\tmsgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT\n\tgiveitem ITEM_FIELD_JOURNAL\n', 1)
        t = t.replace('\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateTownMap\n',
                      '\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateTownMap\n'
                      '\tcheckitem ITEM_FIELD_JOURNAL\n\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateJournal\n', 1)
        t = t.replace('SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::',
                      'SaltgateDocks_PlayerFlat_EventScript_LateJournal::\n\tmsgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT\n'
                      '\tgiveitem ITEM_FIELD_JOURNAL\n\trelease\n\tend\n\nSaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::', 1)
        t = t.rstrip('\n') + '\n\n' + text('SaltgateDocks_PlayerFlat_Text_Journal',
            ['And this notebook. My late husband kept one for the PRESS. Write down what you find out there.',
             'Somebody should.'])
        assert t.count('ITEM_FIELD_JOURNAL') == 3
        open(p, 'w').write(t)
    print('field journal written')


if __name__ == '__main__':
    main()
