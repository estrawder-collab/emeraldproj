#!/usr/bin/env python3
"""Ashen Requiem: THE INQUIRY, a mid-game side quest (re-runnable; run after the map generators, gen_static.py,
gen_letters.py and gen_strays.py, since it places people the same way and avoids theirs).

ADVOCATE SOLANGE of the Lantern Press stands on the OLD RAIL BRIDGE's south bank, building a case nobody will hear:
the night of the ASHFALL from the people who were there. She gives you her notebook; six witnesses, in places the other
quests don't use, give a statement each:
  0 SIGNALWOMAN DORA, Old Rail Bridge     the shuttle board said ALL CLEAR at 02:30
  1 ENGINEER HUGH, Purification Tower 1F  coolant pressure dropped at 02:51
  2 FARMER NELL, Hollow Road              no siren; the bang at 03:12
  3 SEXTON ABEL, Catacombs B1F            412 certificates, signed in one night
  4 STOKER RHYS, Furnace Tunnels          the maintenance records burned three days after
  5 KEYCLERK OONA, Halcyon Spire          the DIRECTOR'S KEY signed out 02:58, back in 03:20
With all six, Solange asks three questions (dynmultichoice, retry any time): the coolant time (02:51), the shuttle board
(ALL CLEAR), when the key came back (03:20). All right: Big Nugget, Shell Bell, Rare Candy x5.
State: VAR_ASHEN_INQUIRY 0x40FC (bits 0-5 statements, 14 done, 15 started; specials AshenInquiry* in src/ashen_letters.c).
Objects LOCALID_INQUIRY_<MAP> / LOCALID_INQUIRY_ADVOCATE; scripts between `@ >>> inquiry` / `@ <<< inquiry`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
TAG = 'inquiry'
# index, map, name, gfx, target, statement paragraphs
WITNESSES = [
    (0, 'OldRailBridge', 'SIGNALWOMAN DORA', 'OBJ_EVENT_GFX_WOMAN_4', (12, 84),
     ['DORA: I worked the board in SIGNAL BOX 3. The CORE SHUTTLE ran its last trip out at 02:30.',
      'The board said ALL CLEAR the whole night. No stop order ever came down the line. Not one.']),
    (1, 'PurificationTower_1F', 'ENGINEER HUGH', 'OBJ_EVENT_GFX_SCIENTIST_1', (5, 6),
     ['HUGH: The intake gauges here read the CORE\'s coolant line. At 02:51 the pressure dropped off a cliff.',
      'We logged it, rang it in. HALCYON came for the logbook the next morning. I never saw it again.']),
    (2, 'HollowRoad', 'FARMER NELL', 'OBJ_EVENT_GFX_WOMAN_5', (14, 58),
     ['NELL: People ask about the sirens. There weren\'t any. Not before, not after.',
      'Just a bang at 03:12, and the whole sky went white over the hill.']),
    (3, 'Catacombs_B1F', 'SEXTON ABEL', 'OBJ_EVENT_GFX_OLD_MAN', (18, 10),
     ['ABEL: The coroner signed four hundred and twelve certificates. In one night.',
      'Every one says "fire." Not one says what started it.']),
    (4, 'FurnaceTunnels', 'STOKER RHYS', 'OBJ_EVENT_GFX_HIKER', (20, 30),
     ['RHYS: Three days after, they had us feed the furnace with boxes of CORE maintenance records.',
      'Paid double for it. I kept one page back. It\'s an inspection, marked FAILED.']),
    (5, 'HalcyonSpire', 'KEYCLERK OONA', 'OBJ_EVENT_GFX_WOMAN_2', (30, 20),
     ['OONA: I kept the key log at HALCYON. The DIRECTOR\'S KEY went out at 02:58.',
      'It came back in at 03:20. Eight minutes after the CORE went. I wrote it in ink.']),
]
WHERE = ['on the OLD RAIL BRIDGE, by SIGNAL BOX 3', 'in the PURIFICATION TOWER', 'on HOLLOW ROAD',
         'down in the CATACOMBS', 'in the FURNACE TUNNELS', 'in the HALCYON SPIRE district']
ADVOCATE = ('ADVOCATE SOLANGE', 'OBJ_EVENT_GFX_WOMAN_3', (16, 92), 'OldRailBridge')
# question, options, index of the right one
QUESTIONS = [
    ('When did the coolant pressure drop?', ['02:30', '02:51', '03:12'], 1),
    ('What did the shuttle board say all night?', ['STOP', 'DELAYED', 'ALL CLEAR'], 2),
    ('When did the DIRECTOR\'S KEY come back?', ['02:58', '03:20', '03:12'], 1),
]
REWARDS = ['ITEM_BIG_NUGGET', 'ITEM_SHELL_BELL', 'ITEM_RARE_CANDY, 5']


def lid_of(m): return 'LOCALID_INQUIRY_' + re.sub(r'(?<!^)([A-Z0-9]+)', r'_\1', m.replace('_', '')).upper()


def put_block(m, blk):
    p = 'data/maps/%s/scripts.inc' % m
    s = open(p).read()
    s = re.sub(r'\n*@ >>> %s[^\n]*\n.*?@ <<< %s\n' % (TAG, TAG), '\n', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n\n@ >>> %s (tools/ashen/gen_inquiry.py)\n' % TAG + blk + '@ <<< %s\n' % TAG)


def bit(b, op='Test'):
    return '\tsetvar VAR_0x8004, %d\n\tspecial AshenInquiry%s\n' % (b, op)


def main():
    blocks = {}
    for i, m, name, gfx, target, stmt in WITNESSES:
        S, T = '%s_EventScript_Witness' % m, '%s_Text_Witness' % m
        gl.place(m, lid_of(m), gfx, target, S, ok_beh=('MB_NORMAL', 'MB_CAVE'))
        blk = '%s::\n\tlock\n\tfaceplayer\n' % S
        blk += bit(15) + '\tgoto_if_eq VAR_RESULT, FALSE, %sPlain\n' % S
        blk += bit(i) + '\tgoto_if_eq VAR_RESULT, TRUE, %sAgain\n' % S
        blk += '''	msgbox %(T)sStatement, MSGBOX_DEFAULT
	msgbox %(T)sNoted, MSGBOX_DEFAULT
''' % {'T': T}
        blk += bit(i, 'Set')
        blk += '''	release
	end

%(S)sAgain::
	msgbox %(T)sStatement, MSGBOX_DEFAULT
	release
	end

%(S)sPlain::
	msgbox %(T)sPlain, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
        blk += text(T + 'Statement', stmt)
        blk += text(T + 'Noted', [BLUE + 'You write %s\'s statement into SOLANGE\'s notebook, word for word.' % name.split()[-1]])
        blk += text(T + 'Plain', ['%s: Nobody\'s ever asked me about that night. If somebody came asking properly, with a notebook, I\'d tell them.' % name.split()[-1]])
        blocks.setdefault(m, '')
        blocks[m] += blk
    # the advocate
    name, gfx, target, m = ADVOCATE
    S, T = '%s_EventScript_Advocate' % m, '%s_Text_Advocate' % m
    gl.place(m, 'LOCALID_INQUIRY_ADVOCATE', gfx, target, S)
    blk = '%s::\n\tlock\n\tfaceplayer\n' % S
    blk += bit(15) + '\tgoto_if_eq VAR_RESULT, FALSE, %sIntro\n' % S
    blk += bit(14) + '\tgoto_if_eq VAR_RESULT, TRUE, %sDone\n' % S
    blk += '''	special AshenInquiryCount
	goto_if_eq VAR_RESULT, 6, %(S)sQuiz
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '''%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    blk += bit(15, 'Set')
    blk += '''	playfanfare MUS_OBTAIN_ITEM
	msgbox %(T)sGotBook, MSGBOX_DEFAULT
	waitfanfare
	msgbox %(T)sGo, MSGBOX_DEFAULT
	release
	end

%(S)sQuiz::
	msgbox %(T)sQuizIntro, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for q, (question, opts, right) in enumerate(QUESTIONS):
        blk += '\tmessage %sQ%d\n\twaitmessage\n' % (T, q)
        blk += '\tdynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, %s\n' % ', '.join('%sQ%dA%d' % (T, q, a) for a in range(len(opts)))
        blk += '\tgoto_if_ne VAR_RESULT, %d, %sWrong\n' % (right, S)
    blk += '''	msgbox %(T)sRight, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    blk += bit(14, 'Set')
    for r in REWARDS: blk += '\tgiveitem %s\n' % r
    blk += '''	msgbox %(T)sAfter, MSGBOX_DEFAULT
	release
	end

%(S)sWrong::
	msgbox %(T)sWrong, MSGBOX_DEFAULT
	release
	end

%(S)sDone::
	msgbox %(T)sDone, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['SOLANGE: LANTERN PRESS, legal desk. Such as it is.',
                              'HALCYON\'s report calls the ASHFALL "the INCIDENT." "An unforeseeable fire," it says. I\'m building the other report.',
                              'The people who were there are still around, if you know where to look. They\'ll talk to someone with this.'])
    blk += text(T + 'GotBook', [BLUE + 'You got SOLANGE\'s notebook.'])
    blk += text(T + 'Go', ['SOLANGE: Six witnesses. Write down exactly what they say, then come back to me.',
                           'I\'ll want to know you were listening.'])
    blk += text(T + 'Count', ['SOLANGE: {STR_VAR_1} of six statements so far.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['SOLANGE: I still need %s. Try %s.' % (WITNESSES[k][2], WHERE[k])])
    blk += text(T + 'QuizIntro', ['SOLANGE: All six. Let me check you\'ve got the details straight before this goes in the file.'])
    for q, (question, opts, right) in enumerate(QUESTIONS):
        blk += text(T + 'Q%d' % q, ['SOLANGE: %s' % question])
        for a, o in enumerate(opts):
            blk += '%sQ%dA%d:\n\t.string "%s$"\n\n' % (T, q, a, o)
    blk += text(T + 'Wrong', ['SOLANGE: That\'s not what your notes say. Read them again and come back. Details are all we\'ve got.'])
    blk += text(T + 'Right', ['SOLANGE: Coolant at 02:51. A board that said all clear. And the Director\'s key back in his hand at 03:20, eight minutes after.',
                              'He knew. He went down there, and he came back, and nobody stopped him.',
                              'It goes in the file. Here, for your trouble.'])
    blk += text(T + 'After', ['SOLANGE: Nobody may ever read this. But it\'s written down now. That counts for something.'])
    blk += text(T + 'Done', ['SOLANGE: The file\'s with the PRESS. Six signatures and one notebook. Thank you.'])
    blocks.setdefault(m, '')
    blocks[m] += blk
    for m, b in blocks.items():
        put_block(m, b)
    print('the inquiry written')


if __name__ == '__main__':
    main()
