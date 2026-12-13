#!/usr/bin/env python3
"""Ashen Requiem: the LANTERN PRESS job board, one small job a day (re-runnable; run after gen_strays/gen_inquiry).

DISPATCHER JUNE stands outside the Lantern Press in Lanternrow (from story 17, when the Press opens to you; before that
she says the Press isn't taking on help). Each day (RTC day count mod 8, AshenJobToday in src/ashen_letters.c) she has
one job: bring supplies (checked and taken with checkitem / removeitem) or show a POKeMON of a type
(AshenPartyHasType). Done once a day: FLAG_DAILY_ASHEN_JOB (daily flag 0x923, cleared by ClearDailyFlags).
Pay: 1000 money + the job's item. Scripts between `@ >>> jobs` / `@ <<< jobs` in Lanternrow/scripts.inc.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
M = 'Lanternrow'
# kind, what (item constant / type constant), count, job text, item name for the 'you need' line, reward
JOBS = [
    ('item', 'ITEM_BURN_HEAL', 2, 'The BRINEWORKS clinic is out of BURN HEAL again. Bring me two and I\'ll send them down.', 'two BURN HEALS', 'ITEM_RARE_CANDY'),
    ('item', 'ITEM_POTION', 3, 'The field medic at the SPILLWAY camp wants POTIONS. Three will do.', 'three POTIONS', 'ITEM_NUGGET'),
    ('item', 'ITEM_REPEL', 2, 'Soil testers going into the GLASSFIELDS need REPELS. Two, please.', 'two REPELS', 'ITEM_PP_UP'),
    ('type', 'TYPE_FIRE', 0, 'THE KILN wants a FIRE-type POKeMON to relight a cold furnace. Show me one and I\'ll vouch for you.', 'a FIRE-type POKeMON', 'ITEM_GLOWING_ASH_CANDY'),
    ('type', 'TYPE_WATER', 0, 'The PURIFICATION TOWER needs a WATER-type POKeMON to test a pump. Show me one.', 'a WATER-type POKeMON', 'ITEM_RARE_CANDY'),
    ('item', 'ITEM_ANTIDOTE', 2, 'MIREWOOD runoff got into a well in HOLLOW ROAD. Two ANTIDOTES for the family.', 'two ANTIDOTES', 'ITEM_NUGGET'),
    ('type', 'TYPE_FLYING', 0, 'We\'re short a courier. Show me a FLYING-type POKeMON and the PRESS will sign it up.', 'a FLYING-type POKeMON', 'ITEM_PP_UP'),
    ('item', 'ITEM_POKE_BALL', 3, 'BRIGID\'s shelter in SALTGATE needs POKe BALLS for the strays. Three, if you can spare them.', 'three POKe BALLS', 'ITEM_RARE_CANDY'),
]


def main():
    S, T = '%s_EventScript_Dispatcher' % M, '%s_Text_Dispatcher' % M
    gl.place(M, 'LOCALID_JOBS_DISPATCHER', 'OBJ_EVENT_GFX_WOMAN_4', (13, 18), S)
    blk = '''%(S)s::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 17, %(S)sClosed
	goto_if_set FLAG_DAILY_ASHEN_JOB, %(S)sDoneToday
	special AshenJobToday
''' % {'S': S}
    for k in range(len(JOBS)): blk += '\tgoto_if_eq VAR_RESULT, %d, %sJob%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k, (kind, what, n, job, need, reward) in enumerate(JOBS):
        blk += '%sJob%d::\n\tmsgbox %sJob%d, MSGBOX_DEFAULT\n' % (S, k, T, k)
        if kind == 'item':
            blk += '\tcheckitem %s, %d\n\tgoto_if_eq VAR_RESULT, FALSE, %sNeed%d\n' % (what, n, S, k)
            blk += '\tmsgbox %sHandOver, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sLater\n' % (T, S)
            blk += '\tremoveitem %s, %d\n' % (what, n)
        else:
            blk += '\tsetvar VAR_0x8004, %s\n\tspecial AshenPartyHasType\n\tgoto_if_eq VAR_RESULT, FALSE, %sNeed%d\n' % (what, S, k)
            blk += '\tmsgbox %sShowed, MSGBOX_DEFAULT\n' % T
        blk += '\tsetflag FLAG_DAILY_ASHEN_JOB\n\tmsgbox %sPaid, MSGBOX_DEFAULT\n\taddmoney 1000\n\tplayse SE_SHOP\n' % T
        blk += '\tgiveitem %s\n\tmsgbox %sTomorrow, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (reward, T)
        blk += '%sNeed%d::\n\tmsgbox %sNeed%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '''%(S)sLater::
	msgbox %(T)sLater, MSGBOX_DEFAULT
	release
	end

%(S)sClosed::
	msgbox %(T)sClosed, MSGBOX_DEFAULT
	release
	end

%(S)sDoneToday::
	msgbox %(T)sDoneToday, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    for k, (kind, what, n, job, need, reward) in enumerate(JOBS):
        blk += text(T + 'Job%d' % k, ['JUNE: Today\'s job for the PRESS:', job.replace('POKeMON', 'POKéMON').replace('POKe BALLS', 'POKé BALLS')])
        blk += text(T + 'Need%d' % k, ['JUNE: Come back with %s. The job\'s open till midnight.' % need.replace('POKeMON', 'POKéMON').replace('POKe BALLS', 'POKé BALLS')])
    blk += text(T + 'HandOver', ['JUNE: You\'ve got them. Hand them over?'])
    blk += text(T + 'Showed', ['JUNE: That\'ll do nicely. I\'ll write you up as the volunteer.'])
    blk += text(T + 'Paid', ['JUNE: Job done. The PRESS pays what it can.', BLUE + 'You got ¥1000 for the job.'])
    blk += text(T + 'Tomorrow', ['JUNE: New board goes up tomorrow.'])
    blk += text(T + 'Later', ['JUNE: Suit yourself. The job\'s open till midnight.'])
    blk += text(T + 'Closed', ['JUNE: The PRESS isn\'t taking on help. Not till we know who we can trust.'])
    blk += text(T + 'DoneToday', ['JUNE: That\'s today\'s job done. Come back tomorrow, there\'s always something.'])
    p = 'data/maps/%s/scripts.inc' % M
    s = open(p).read()
    s = re.sub(r'\n*@ >>> jobs[^\n]*\n.*?@ <<< jobs\n', '\n', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n\n@ >>> jobs (tools/ashen/gen_jobs.py)\n' + blk + '@ <<< jobs\n')
    print('job board written')


if __name__ == '__main__':
    main()
