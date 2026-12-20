#!/usr/bin/env python3
"""Ashen Requiem: THE NIGHT SCHOOL, a mid-game side quest (round 33; re-runnable; run after gen_halls.py / gen_crew.py,
then gen_journal.py for the LEDGER line).

The Brineworks school burned with the rest of the district. TEACHER ADAEZE teaches the dock kids (and anyone else) at
night in THE PUMP SHED (Brineworks_Hall). Six lessons of three questions each, one lesson per stretch of the story
(LOCK below: story values). All three right = the lesson is passed and pays; a wrong answer explains and you can sit
the lesson again at once. With all six she hands over a diploma, the school's old PORYGON (lv 30) and an UP-GRADE.
State: VAR_ASHEN_SCHOOL (0x4090, aliases vanilla VAR_BRINEY_HOUSE_STATE, only Briney's house / Rusturf used it):
bits 0-5 passed, 14 graduated, 15 met, through the generic AshenBitTest / AshenBitSet / AshenBitCount specials.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_halls as gh
import gen_crew as gc

BLUE = gc.BLUE
VAR = 'VAR_ASHEN_SCHOOL'
HALL = 'Brineworks_Hall'
LID = 'LOCALID_SCHOOL_ADAEZE'
GFX = 'OBJ_EVENT_GFX_WOMAN_1'
LOCK = [21, 23, 26, 30, 34, 36]
LOCK_WHERE = ['', 'after the BRINEWORKS gym', 'after the OLD QUARTER\'s cathedral', 'after the SKYWAY',
              'after the SPIRE', 'after the CORE']
# (title, [(question, [options], right index, why)])
LESSONS = [
    ('TYPES', [
        ('FIRE moves on a GRASS POKeMON hit...', ['Half as hard', 'Twice as hard', 'Not at all'], 1,
         'FIRE burns GRASS: twice the damage.'),
        ('What can\'t a NORMAL move touch at all?', ['ROCK', 'STEEL', 'GHOST'], 2,
         'GHOSTS can\'t be touched by NORMAL moves. ROCK and STEEL only take half.'),
        ('ELECTRIC moves on a GROUND type do...', ['No damage', 'Double', 'Half'], 0,
         'GROUND soaks up ELECTRIC moves completely.'),
    ]),
    ('STATUS', [
        ('Which status chips HP AND halves ATTACK?', ['Poison', 'Burn', 'Paralysis'], 1,
         'A burn hurts every turn and halves physical ATTACK.'),
        ('Bad poison (TOXIC) hurts...', ['More each turn', 'Less each turn', 'Same each turn'], 0,
         'TOXIC gets worse every turn it stays in.'),
        ('Which type can never be burned?', ['WATER', 'GRASS', 'FIRE'], 2,
         'FIRE types can\'t be burned. Down here we noticed.'),
    ]),
    ('WEATHER AND TERRAIN', [
        ('In the rain, WATER moves get...', ['Weaker', 'Stronger', 'No change'], 1,
         'Rain powers WATER moves up and FIRE moves down.'),
        ('THUNDER, used in the rain...', ['Always misses', 'Hits twice', 'Never misses'], 2,
         'In rain THUNDER never misses. HURRICANE too.'),
        ('Which TERRAIN powers up GRASS moves?', ['Grassy', 'Misty', 'Psychic'], 0,
         'GRASSY TERRAIN. FERN\'s whole gym runs on it.'),
    ]),
    ('THE ASH ITEMS', [
        ('A CORE SHARD powers moves up, but...', ['Drops SPEED', 'Burns its holder', 'Breaks'], 1,
         'A CORE SHARD burns its holder every turn. The hotter the shard, the worse.'),
        ('Which ABILITY stops the CORE SHARD burn?', ['LEVITATE', 'INTIMIDATE', 'MAGIC GUARD'], 2,
         'MAGIC GUARD: only direct hits hurt it.'),
        ('ASH CANDY gives Exp., but...', ['It scars an IV', 'It lowers level', 'It eats a move'], 0,
         'Every ASH CANDY scars one of the POKeMON\'s IVs. Nothing from the CORE comes free.'),
    ]),
    ('SPEED AND ROOMS', [
        ('Under TRICK ROOM, who moves first?', ['The fastest', 'The slowest', 'The heaviest'], 1,
         'TRICK ROOM turns SPEED upside down: slowest first.'),
        ('TAILWIND doubles SPEED for...', ['Both sides', 'The foe', 'Your side'], 2,
         'TAILWIND blows for your side only, for a few turns.'),
        ('QUICK ATTACK goes first thanks to its...', ['Priority', 'Power', 'Accuracy'], 0,
         'Priority. A +1 move goes before any normal move, whatever the SPEED.'),
    ]),
    ('THE WHOLE CHART', [
        ('Which type takes no damage from DRAGON?', ['STEEL', 'FAIRY', 'ICE'], 1,
         'FAIRY types shrug off DRAGON moves completely.'),
        ('PSYCHIC moves on a DARK type do...', ['Double', 'Half', 'No damage'], 2,
         'DARK types can\'t be read. PSYCHIC moves do nothing.'),
        ('STEEL is weak to FIRE, FIGHTING and...', ['GROUND', 'WATER', 'ELECTRIC'], 0,
         'GROUND. Three weaknesses, and it resists almost everything else.'),
    ]),
]
REWARDS = ['ITEM_RARE_CANDY, 2', 'ITEM_PP_UP, 2', 'ITEM_ABILITY_CAPSULE', 'ITEM_RARE_CANDY, 3', 'ITEM_BOTTLE_CAP',
           'ITEM_GOLD_BOTTLE_CAP']
bit = lambda b, op='Test': gc.bit(b, op).replace(gc.VAR, VAR)
text = lambda label, pages, blue=False: gc.text(label, pages, blue)


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    if 'VAR_ASHEN_SCHOOL' not in s:
        a = '#define VAR_BRINEY_HOUSE_STATE                           0x4090\n'
        assert a in s
        s = s.replace(a, a + '#define VAR_ASHEN_SCHOOL                                 0x4090 // Ashen Requiem: THE NIGHT SCHOOL (passed 0-5, graduated 14, met 15; only Briney\'s house used it)\n')
        open(p, 'w').write(s)
    p = 'data/event_scripts.s'; s = open(p).read()
    inc = '\t.include "data/scripts/ashen_school.inc"\n'
    if inc not in s:
        a = '\t.include "data/scripts/ashen_crew.inc"\n'
        assert a in s
        s = s.replace(a, a + inc); open(p, 'w').write(s)
    p = 'tools/ashen/gen_journal.py'; s = open(p).read()
    if 'THE NIGHT SCHOOL' not in s:
        a = "        ('THE NIGHT CREW',"
        assert a in s
        s = s.replace(a, "        ('THE NIGHT SCHOOL', 'goto_if_eq VAR_ASHEN_SCHOOL, 0,', ['{STR_VAR_1} of ADAEZE\\'s 6 lessons passed.'], 'setvar VAR_0x8004, 25\\n\\tspecial AshenLedgerCount\\n\\tbuffernumberstring STR_VAR_1, VAR_RESULT'),\n" + a, 1)
        b = '    case 24: r = AshenLedgerBits(VarGet(VAR_ASHEN_CREW), 6); break;\n'
        assert b in s
        s = s.replace(b, b + '    case 25: r = AshenLedgerBits(VarGet(VAR_ASHEN_SCHOOL), 6); break;\n', 1)
        open(p, 'w').write(s)


def main():
    plumbing()
    S, T = 'EventScript_AshenSchool', 'AshenSchool_Text'
    gc.put_person(HALL, LID, GFX, S)
    p = 'data/maps/%s/map.json' % HALL; j = gc.json.load(open(p))     # at the blackboard, behind her desk
    for o in j['object_events']:
        if o.get('local_id') == LID: o['x'], o['y'] = 8, 3
    gh.write_json(p, j)
    sc = '@ Ashen Requiem: THE NIGHT SCHOOL (tools/ashen/gen_school.py). VAR_ASHEN_SCHOOL: passed 0-5, graduated 14, met 15.\n\n'
    sc += '%s::\n\tlock\n\tfaceplayer\n' % S
    sc += bit(14) + '\tgoto_if_eq VAR_RESULT, TRUE, %sDone\n' % S
    sc += bit(15) + '\tgoto_if_eq VAR_RESULT, TRUE, %sNext\n' % S
    sc += bit(15, 'Set') + '\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % T
    sc += '%sNext::\n' % S
    for k in range(6):
        sc += bit(k) + '\tgoto_if_eq VAR_RESULT, FALSE, %sOffer%d\n' % (S, k)
    sc += '\tgoto %sGraduate\n\n' % S
    for k, (title, qs) in enumerate(LESSONS):
        sc += '%sOffer%d::\n' % (S, k)
        sc += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sLocked%d\n' % (LOCK[k], S, k)
        sc += '\tmsgbox %sOffer%d, MSGBOX_YESNO\n' % (T, k)
        sc += '\tgoto_if_eq VAR_RESULT, NO, %sLater\n' % S
        for q, (question, opts, right, why) in enumerate(qs):
            sc += '\tmessage %sL%dQ%d\n\twaitmessage\n' % (T, k, q)
            sc += '\tdynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, %s\n' % ', '.join(
                '%sL%dQ%dA%d' % (T, k, q, a) for a in range(len(opts)))
            sc += '\tgoto_if_ne VAR_RESULT, %d, %sWrong%d_%d\n' % (right, S, k, q)
        sc += bit(k, 'Set')
        sc += '\tplayse SE_SUCCESS\n\tmsgbox %sPass%d, MSGBOX_DEFAULT\n' % (T, k)
        sc += '\tgiveitem %s\n' % REWARDS[k]
        sc += '\tgoto %sNext\n\n' % S if k == 5 else '\tmsgbox %sSeeYou, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
        sc += '%sLocked%d::\n\tmsgbox %sLocked%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
        for q in range(3):
            sc += '%sWrong%d_%d::\n\tplayse SE_FAILURE\n\tmsgbox %sWrong%d_%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, q, T, k, q)
    sc += '''%(S)sLater::
	msgbox %(T)sLater, MSGBOX_DEFAULT
	release
	end

%(S)sGraduate::
	msgbox %(T)sGraduate, MSGBOX_DEFAULT
	givemon SPECIES_PORYGON, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
%(SET14)s	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotPorygon
	waitmessage
	waitfanfare
	giveitem ITEM_UPGRADE
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sNoRoom::
	msgbox %(T)sNoRoom, MSGBOX_DEFAULT
	release
	end

%(S)sDone::
	msgbox %(T)sDone, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'SET14': bit(14, 'Set')}
    sc += text(T + 'Intro', ['ADAEZE: Oh! A new face. Sit, sit. Anywhere but the third crate, it wobbles.',
                             'ADAEZE: The BRINEWORKS school burned with everything else. So now we have night school, here, after the shifts.',
                             'ADAEZE: Kids, dockers, anyone who wants to learn how a battle really works. Six lessons. Pass all six and you graduate.'])
    for k, (title, qs) in enumerate(LESSONS):
        sc += text(T + 'Offer%d' % k, ['ADAEZE: Lesson %d: %s. Three questions, all three right to pass. Ready?' % (k + 1, title)])
        for q, (question, opts, right, why) in enumerate(qs):
            sc += text(T + 'L%dQ%d' % (k, q), ['ADAEZE: ' + question])
            for a, o in enumerate(opts):
                sc += '%sL%dQ%dA%d:\n\t.string "%s$"\n\n' % (T, k, q, a, o)
            sc += text(T + 'Wrong%d_%d' % (k, q), ['ADAEZE: Not quite. %s' % why,
                                                    'ADAEZE: Sit the lesson again whenever you like. Nobody fails my class, they just stay longer.'])
        sc += text(T + 'Pass%d' % k, ['ADAEZE: Three for three! Lesson %d passed.' % (k + 1),
                                      'ADAEZE: The school fund still pays out prizes. Small ones. Here.'])
        if k:
            sc += text(T + 'Locked%d' % k, ['ADAEZE: Lesson %d is %s. Come back %s, it\'ll make more sense then.' % (k + 1, LESSONS[k][0], LOCK_WHERE[k])])
        else:
            sc += text(T + 'Locked0', ['ADAEZE: Class starts once you\'ve settled in down here.'])
    sc += text(T + 'SeeYou', ['ADAEZE: Same crate, next lesson. I\'ll be here.'])
    sc += text(T + 'Later', ['ADAEZE: No rush. The chalk keeps.'])
    sc += text(T + 'Graduate', ['ADAEZE: All six lessons. You know the chart better than half the gym leaders I\'ve met.',
                                'ADAEZE: Here. A diploma, chalk on a slate. And one more thing...',
                                'ADAEZE: This PORYGON ran the school\'s old computer. The computer burned. PORYGON didn\'t.',
                                'ADAEZE: It\'s been bored ever since. Take it out into the world.'])
    sc += text(T + 'GotPorygon', ['The school\'s PORYGON joined you!'], blue=True)
    sc += text(T + 'Bye', ['ADAEZE: That UP-GRADE was the computer\'s last part. Use it from your bag and see what PORYGON does with it.'])
    sc += text(T + 'NoRoom', ['ADAEZE: Your team\'s full. Make a space and come back for your prize.'])
    sc += text(T + 'Done', ['ADAEZE: My best student! The kids still ask about you. Go easy on the gym leaders.'])
    open('data/scripts/ashen_school.inc', 'w').write(sc)
    print('the night school written')


if __name__ == '__main__':
    main()
