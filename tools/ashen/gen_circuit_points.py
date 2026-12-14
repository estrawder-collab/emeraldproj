#!/usr/bin/env python3
"""Ashen Requiem: CIRCUIT POINTS + the EXCHANGE (round 21; re-runnable; run AFTER gen_postgame_circuit.py,
gen_circuit_doubles.py, gen_circuit_rentals.py and gen_circuit_gauntlet.py, which rewrite the Circuit's scripts).
Every Ashen Circuit win earns 1 CP (VAR_ASHEN_CIRCUIT_PTS), a cleared set of seven 5 more, a Gauntlet bout 2 more and a
cleared Gauntlet 10 more. QUARTERMASTER BRAMLEY by the ring trades CP for held items, mints and move tutoring (the
vanilla tutor path: MoveTutor_EventScript_OpenBox with VAR_0x8005 = the move; CP are only taken once a move is taught).
Scripts between `@ >>> cpshop` / `@ <<< cpshop`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'cpshop'
M = 'HalcyonSpire_Circuit'
P, T = '%s_EventScript_Cp' % M, '%s_Text_Cp' % M
VAR = 'VAR_ASHEN_CIRCUIT_PTS'

HELD = [('LIFE_ORB', 20), ('CHOICE_BAND', 24), ('CHOICE_SPECS', 24), ('CHOICE_SCARF', 24), ('FOCUS_SASH', 16),
        ('LEFTOVERS', 16), ('ASSAULT_VEST', 20), ('ROCKY_HELMET', 12), ('WEAKNESS_POLICY', 16), ('EXPERT_BELT', 14),
        ('HEAVY_DUTY_BOOTS', 14), ('LIGHT_CLAY', 10), ('EVIOLITE', 16), ('BOTTLE_CAP', 25), ('ABILITY_CAPSULE', 30),
        ('ABILITY_PATCH', 60)]
MINTS = ['ADAMANT', 'JOLLY', 'MODEST', 'TIMID', 'BOLD', 'IMPISH', 'CALM', 'CAREFUL', 'BRAVE', 'QUIET', 'RELAXED',
         'SASSY']
MINT_CP = 6
TUTOR = ['DRAIN_PUNCH', 'KNOCK_OFF', 'U_TURN', 'EARTH_POWER', 'HEAT_WAVE', 'SUPERPOWER', 'IRON_HEAD', 'GUNK_SHOT',
         'SEED_BOMB', 'HYPER_VOICE', 'STEALTH_ROCK', 'ICY_WIND', 'FOUL_PLAY', 'PLAY_ROUGH']
TUTOR_CP = 10

EARN = [  # (label line, the line after which the points go, amount)
    ('%s_EventScript_After::' % M, '\taddvar VAR_TEMP_4, 1\n', 1),
    ('%s_EventScript_SetCleared::' % M, '\taddvar VAR_TEMP_5, 1\n', 5),
    ('%s_EventScript_GauntletWon::' % M, '\tspecial AshenGauntletRecord\n', 2),
    ('%s_EventScript_GauntletCleared::' % M, '\tspecial HealPlayerParty\n', 10),
]


def name(c):
    return c.replace('_', ' ')


def earn():
    p = 'data/maps/%s/scripts.inc' % M
    s = open(p).read()
    for label, after, n in EARN:
        i = s.index(label)
        j = s.index(after, i) + len(after)
        add = '\taddvar %s, %d\n' % (VAR, n)
        if not s[j:].startswith(add):
            s = s[:j] + add + s[j:]
    open(p, 'w').write(s)


def main():
    earn()
    gl.place(M, 'LOCALID_CIRCUIT_QUARTERMASTER', 'OBJ_EVENT_GFX_EXPERT_M', (14, 4), P)
    b = P + '::\n\tlock\n\tfaceplayer\n\tmsgbox %sHello, MSGBOX_DEFAULT\n' % T
    b += P + 'Menu::\n\tbuffernumberstring STR_VAR_1, %s\n\tmessage %sWhich\n\twaitmessage\n' % (VAR, T)
    b += '\tdynmultipush %sCatHeld, 1\n\tdynmultipush %sCatMint, 2\n\tdynmultipush %sCatTutor, 3\n\tdynmultipush %sCatBye, 0\n' % (T, T, T, T)
    b += '\tdynmultistack 0, 0, FALSE, 4, FALSE, 1, DYN_MULTICHOICE_CB_NONE\n'
    b += '\tgoto_if_eq VAR_RESULT, 1, %sHeld\n\tgoto_if_eq VAR_RESULT, 2, %sMint\n\tgoto_if_eq VAR_RESULT, 3, %sTutor\n' % (P, P, P)
    b += P + 'Bye::\n\tmsgbox %sBye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    for c in ('Held', 'Mint', 'Tutor'):
        b += text(T + 'Cat' + c, [{'Held': 'HELD ITEMS', 'Mint': 'MINTS (%d CP)' % MINT_CP, 'Tutor': 'MOVE TUTOR (%d CP)' % TUTOR_CP}[c]])
    b += text(T + 'CatBye', ['NOTHING'])

    def submenu(kind, entries):
        s = P + kind + '::\n\tbuffernumberstring STR_VAR_1, %s\n\tmessage %sWhich%s\n\twaitmessage\n' % (VAR, T, kind)
        for k, (lab, _) in enumerate(entries):
            s += '\tdynmultipush %s%s%d, %d\n' % (T, kind, k, k + 1)
        s += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 1, DYN_MULTICHOICE_CB_NONE\n'
        s += '\tgoto_if_eq VAR_RESULT, MULTI_B_PRESSED, %sMenu\n' % P
        s += '\tgoto_if_eq VAR_RESULT, 0, %sMenu\n' % P
        for k in range(len(entries)):
            s += '\tgoto_if_eq VAR_RESULT, %d, %s%s%d\n' % (k + 1, P, kind, k)
        s += '\tgoto %sMenu\n\n' % P
        return s

    held = [('%s  %d CP' % (name(i), c), (i, c)) for i, c in HELD]
    b += submenu('Held', held)
    for k, (lab, (i, c)) in enumerate(held):
        b += text('%sHeld%d' % (T, k), [lab])
        b += '%sHeld%d::\n\tsetvar VAR_0x8008, %d\n\tsetvar VAR_0x8009, ITEM_%s\n\tgoto %sBuy\n\n' % (P, k, c, i, P)
    mints = [('%s MINT' % m, m) for m in MINTS]
    b += submenu('Mint', mints)
    for k, (lab, m) in enumerate(mints):
        b += text('%sMint%d' % (T, k), [lab])
        b += '%sMint%d::\n\tsetvar VAR_0x8008, %d\n\tsetvar VAR_0x8009, ITEM_%s_MINT\n\tgoto %sBuy\n\n' % (P, k, MINT_CP, m, P)
    tut = [(name(m), m) for m in TUTOR]
    b += submenu('Tutor', tut)
    for k, (lab, m) in enumerate(tut):
        b += text('%sTutor%d' % (T, k), [lab])
        b += '%sTutor%d::\n\tsetvar VAR_0x8008, %d\n\tsetvar VAR_0x8009, MOVE_%s\n\tgoto %sTeach\n\n' % (P, k, TUTOR_CP, m, P)
    b += P + 'Buy::\n\tgoto_if_lt %s, VAR_0x8008, %sShort\n' % (VAR, P)
    b += '\tbufferitemname STR_VAR_2, VAR_0x8009\n\tbuffernumberstring STR_VAR_3, VAR_0x8008\n'
    b += '\tmsgbox %sConfirm, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sMenu\n' % (T, P)
    b += '\tcheckitemspace VAR_0x8009, 1\n\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n' % P
    b += '\tsubvar %s, VAR_0x8008\n\tplayse SE_SHOP\n\tgiveitem VAR_0x8009\n\tgoto %sMenu\n\n' % (VAR, P)
    b += P + 'Teach::\n\tgoto_if_lt %s, VAR_0x8008, %sShort\n' % (VAR, P)
    b += '\tbuffermovename STR_VAR_2, VAR_0x8009\n\tbuffernumberstring STR_VAR_3, VAR_0x8008\n'
    b += '\tmsgbox %sTeachWho, MSGBOX_DEFAULT\n\tcopyvar VAR_0x8005, VAR_0x8009\n' % T
    b += '\tcopyvar VAR_0x800A, VAR_0x8008\n\tcall MoveTutor_EventScript_OpenBox\n'
    b += '\tgoto_if_eq VAR_RESULT, FALSE, %sMenu\n\tsubvar %s, VAR_0x800A\n' % (P, VAR)
    b += '\tmsgbox %sTaught, MSGBOX_DEFAULT\n\tgoto %sMenu\n\n' % (T, P)
    b += P + 'Short::\n\tmsgbox %sShort, MSGBOX_DEFAULT\n\tgoto %sMenu\n\n' % (T, P)
    b += P + 'Full::\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\tgoto %sMenu\n\n' % (T, P)
    b += text(T + 'Hello', ['BRAMLEY: Quartermaster of the ASHEN CIRCUIT. Every win in that ring earns you Circuit Points: one a bout, five for a set of seven, more in the GAUNTLET.',
                            'I trade them for the good stuff HALCYON used to keep for its own fighters.'])
    b += text(T + 'Which', ['You have {STR_VAR_1} CP. What\'ll it be?'])
    b += text(T + 'WhichHeld', ['{STR_VAR_1} CP. Which item?'])
    b += text(T + 'WhichMint', ['{STR_VAR_1} CP. Mints change how a POKeMON\'s nature shapes its stats. Which?'])
    b += text(T + 'WhichTutor', ['{STR_VAR_1} CP. I\'ll teach one move for %d CP, and only charge if it takes. Which?' % TUTOR_CP])
    b += text(T + 'Confirm', ['{STR_VAR_2} for {STR_VAR_3} CP?'])
    b += text(T + 'TeachWho', ['{STR_VAR_2}, {STR_VAR_3} CP. Which POKeMON should learn it?'])
    b += text(T + 'Taught', ['BRAMLEY: There. Points well spent.'])
    b += text(T + 'Short', ['BRAMLEY: You\'re short on CP. Win a few more bouts and come back.'])
    b += text(T + 'Full', ['BRAMLEY: Your BAG\'s full. Make some room first.'])
    b += text(T + 'Bye', ['BRAMLEY: The ring\'s open whenever you are.'])
    gs.put_block(M, b)
    print('circuit points + exchange written')


if __name__ == '__main__':
    main()
