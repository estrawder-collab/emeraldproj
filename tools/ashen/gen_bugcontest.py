#!/usr/bin/env python3
"""Ashen Requiem: THE HOLLOW WOOD BUG CONTEST, daily (round 21; re-runnable). JUDGE BARNABY at the wood's north glade
(from story 23) signs you up once a day: for 400 steps every wild POKeMON in HOLLOW WOOD is a bug from the contest pool,
and the best bug you catch is your entry (src/ashen_bugcontest.c scores it: level, IVs, HP left, rarity). Three regulars
enter too; place 1-4 pays a stone (rotates by day) / Silver Powder / Sitrus Berry x3 / Ultra Ball x2.
Scripts between `@ >>> bugcontest` / `@ <<< bugcontest`; the step messages in data/scripts/ashen_bugcontest.inc.
"""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'bugcontest'
M = 'HollowWood'
P, T = '%s_EventScript_BugJudge' % M, '%s_Text_BugJudge' % M


def main():
    gl.place(M, 'LOCALID_HOLLOW_WOOD_BUG_JUDGE', 'OBJ_EVENT_GFX_GENTLEMAN', (15, 9), P)
    b = P + '::\n\tlock\n\tfaceplayer\n'
    b += '\tgoto_if_lt VAR_ASHEN_STORY, 23, %sEarly\n' % P
    b += '\tspecial AshenBugContestStepsLeft\n\tgoto_if_ne VAR_RESULT, 0, %sOn\n' % P
    b += '\tgoto_if_ne VAR_ASHEN_BUG_SCORE, 0, %sJudge\n' % P
    b += '\tgoto_if_set FLAG_DAILY_ASHEN_BUG, %sTomorrow\n' % P
    b += '\tmsgbox %sIntro, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sNo\n' % (T, P)
    b += '\tsetflag FLAG_DAILY_ASHEN_BUG\n\tspecial AshenBugContestStart\n\tplayse SE_DING_DONG\n'
    b += '\tmsgbox %sGo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'On::\n\tmsgbox %sOn, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sOnNo\n' % (T, P)
    b += '\tgoto_if_eq VAR_ASHEN_BUG_SCORE, 0, %sOnNothing\n\tgoto %sJudge\n\n' % (P, P)
    b += P + 'OnNothing::\n\tsetvar VAR_ASHEN_BUG, 0\n\tmsgbox %sNothing, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'OnNo::\n\tmsgbox %sOnNo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Judge::\n\tmsgbox %sJudging, MSGBOX_DEFAULT\n\tspecial AshenBugContestJudge\n' % T
    b += '\tgoto_if_eq VAR_RESULT, 0, %sNone\n' % P
    b += '\tcopyvar VAR_0x8009, VAR_RESULT\n\tmsgbox %sEntry, MSGBOX_DEFAULT\n' % T
    for k in range(1, 5):
        b += '\tgoto_if_eq VAR_0x8009, %d, %sPlace%d\n' % (k, P, k)
    b += '\trelease\n\tend\n\n'
    for k in range(1, 5):
        b += P + 'Place%d::\n' % k
        if k == 1:
            b += '\tplayfanfare MUS_OBTAIN_TMHM\n\tmsgbox %sPlace1, MSGBOX_DEFAULT\n\twaitfanfare\n' % T
        else:
            b += '\tmsgbox %sPlace%d, MSGBOX_DEFAULT\n' % (T, k)
        b += '\tgiveitem VAR_0x8005, VAR_0x8006\n\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'None::\n\tmsgbox %sNone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Tomorrow::\n\tmsgbox %sTomorrow, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'No::\n\tmsgbox %sNo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Early::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Early', ['BARNABY: The wood\'s still too quiet for a contest. Give it time.'])
    b += text(T + 'Intro', ['BARNABY: Ah, a fresh face! I judge the HOLLOW WOOD BUG CONTEST. We held it every spring before the ASHFALL.',
                            'The bugs came back first, you know. They always do. So I started it up again.',
                            'Four hundred steps. Every wild POKeMON in the wood will be a bug while it runs. Catch your best one; I judge level, health, strength and how rare it is.',
                            'One go a day. Shall I put your name down?'])
    b += text(T + 'Go', ['BARNABY: Your name\'s down. Off you go! The whistle blows in four hundred steps. Bring your catch back here.'])
    b += text(T + 'On', ['BARNABY: You\'ve {STR_VAR_1} steps left. Do you want to stop now and be judged?'])
    b += text(T + 'OnNo', ['BARNABY: Then go on! The best ones hide in the long grass.'])
    b += text(T + 'Nothing', ['BARNABY: Not a single bug? Never mind. Come back tomorrow and try again.'])
    b += text(T + 'Judging', ['BARNABY: Let\'s see what you caught...'])
    b += text(T + 'Entry', ['BARNABY: Your entry: {STR_VAR_1}. It scores {STR_VAR_2} points.'])
    b += text(T + 'Place1', ['BARNABY: That beats every regular today! FIRST PLACE goes to {PLAYER}!'])
    b += text(T + 'Place2', ['BARNABY: The best regular scored {STR_VAR_3}, so you take SECOND PLACE. Very respectable!'])
    b += text(T + 'Place3', ['BARNABY: The best regular scored {STR_VAR_3}. THIRD PLACE for you. Not bad at all.'])
    b += text(T + 'Place4', ['BARNABY: The regulars beat you today, I\'m afraid; the best scored {STR_VAR_3}. But everyone who enters gets something.'])
    b += text(T + 'After', ['BARNABY: Keep the bug, of course. Come back tomorrow for another go!'])
    b += text(T + 'None', ['BARNABY: Not a single bug? Never mind. Come back tomorrow and try again.'])
    b += text(T + 'Tomorrow', ['BARNABY: One contest a day, I\'m afraid. The bugs need their rest too.'])
    b += text(T + 'No', ['BARNABY: Suit yourself. I\'ll be here every day.'])
    gs.put_block(M, b)
    s = 'EventScript_AshenBugContestTimeUp::\n\tlockall\n\tplayse SE_DING_DONG\n\tmsgbox EventScript_AshenBugContestText_TimeUp, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s += 'EventScript_AshenBugContestLeft::\n\tlockall\n\tmsgbox EventScript_AshenBugContestText_Left, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s += text('EventScript_AshenBugContestText_TimeUp', [BLUE + 'A whistle shrills through the wood. Time\'s up! Take your catch to BARNABY at the north glade.'])
    s += text('EventScript_AshenBugContestText_Left', [BLUE + 'You left HOLLOW WOOD, so the bug contest is over. BARNABY at the north glade will still judge your best catch.'])
    open('data/scripts/ashen_bugcontest.inc', 'w').write('@ Ashen Requiem: the Hollow Wood bug contest (tools/ashen/gen_bugcontest.py)\n' + s)
    es = open('data/event_scripts.s').read()
    if 'ashen_bugcontest.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_shuttle.inc"\n', '\t.include "data/scripts/ashen_shuttle.inc"\n\t.include "data/scripts/ashen_bugcontest.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    print('bug contest written')


if __name__ == '__main__':
    main()
