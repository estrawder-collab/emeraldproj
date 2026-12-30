#!/usr/bin/env python3
"""Ashen Requiem: the Ashen Circuit's PICK THREE mode = expansion 1.18's Bring X Pick Y (team preview). Re-runnable.

Run AFTER gen_postgame_circuit.py, gen_circuit_doubles.py, gen_circuit_rentals.py, gen_circuit_gauntlet.py and
gen_circuit_points.py (they rewrite HalcyonSpire_Circuit/scripts.inc; this one edits it in place, between `@ pick`
lines and an `@ >>> circuit pick` / `@ <<< circuit pick` block).
LIORA's menu gets PICK THREE (VAR_TEMP_7 = 4; needs six POKeMON, no eggs: special AshenCircuitCanPick). Every bout is
then `bringxpicky BXPY_BATTLE_SINGLE, 6, 3, <the drawn trainer>`: both sides see the other's six and send three (the
trainer's three by expansion's matchup AI). BXPY_RETAIN_CHANGES is FALSE, so the party is as it was after each bout.
Best streak in VAR_CIRCUIT_BEST_PICK (aliases vanilla VAR_JAGGED_PASS_STATE, 0x40C8). B_FLAG_BXPY = FLAG_ASHEN_BXPY."""
import os, re

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
P = 'data/maps/HalcyonSpire_Circuit/scripts.inc'
PRE = 'HalcyonSpire_Circuit_'


def main():
    s = open(P).read()
    # clean an earlier run
    s = re.sub(r'[^\n]*@ pick\n', '', s)
    s = re.sub(r'\n?@ >>> circuit pick.*?@ <<< circuit pick\n', '\n', s, flags=re.S)
    # every ring bout: the PICK THREE branch right after the trainer flag is cleared
    fights = re.findall(r'(%sEventScript_Fight(\w+))::\n(.*?)\ttrainerbattle_no_intro (\w+), (\w+)\n' % PRE, s, flags=re.S)
    picks = []
    for label, n, body, trainer, defeat in fights:
        m = re.search(r'\tcleartrainerflag %s\n' % trainer, body)
        assert m, label
        new_body = body.replace(m.group(0), m.group(0) + '\tgoto_if_eq VAR_TEMP_7, 4, %sEventScript_Pick%s  @ pick\n' % (PRE, n), 1)
        s = s.replace('%s::\n%s' % (label, body), '%s::\n%s' % (label, new_body), 1)
        picks.append((n, trainer, defeat))
    # LIORA's menu
    s = s.replace('\tdynmultipush %sText_Rental, 2\n' % PRE,
                  '\tdynmultipush %sText_Rental, 2\n\tdynmultipush %sText_Pick, 4  @ pick\n' % (PRE, PRE), 1)
    s = s.replace('\tgoto_if_eq VAR_RESULT, 2, %sEventScript_Rental\n' % PRE,
                  '\tgoto_if_eq VAR_RESULT, 2, %sEventScript_Rental\n\tgoto_if_eq VAR_RESULT, 4, %sEventScript_PickMode  @ pick\n'
                  % (PRE, PRE), 1)
    # the streak
    s = s.replace('\tgoto_if_eq VAR_TEMP_7, 1, %sEventScript_BestDoubles\n' % PRE,
                  '\tgoto_if_eq VAR_TEMP_7, 1, %sEventScript_BestDoubles\n\tgoto_if_eq VAR_TEMP_7, 4, %sEventScript_BestPick  @ pick\n'
                  % (PRE, PRE), 1)
    assert s.count('@ pick\n') == len(picks) + 3, s.count('@ pick\n')
    blk = ['@ >>> circuit pick (tools/ashen/gen_circuit_pick.py)']
    blk.append('''%(p)sEventScript_PickMode::
	special AshenCircuitCanPick
	goto_if_eq VAR_RESULT, FALSE, %(p)sEventScript_PickNeedSix
	setvar VAR_TEMP_7, 4
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST_PICK
	msgbox %(p)sText_PickOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 4
	return

%(p)sEventScript_PickNeedSix::
	msgbox %(p)sText_PickNeedSix, MSGBOX_DEFAULT
	setvar VAR_RESULT, MULTI_B_PRESSED
	return

%(p)sEventScript_BestPick::
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_PICK, %(p)sEventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST_PICK, VAR_TEMP_2
	goto %(p)sEventScript_AfterBest
''' % {'p': PRE})
    for n, trainer, defeat in picks:
        blk.append('%sEventScript_Pick%s::\n\tbringxpicky BXPY_BATTLE_SINGLE, 6, 3, %s, %s\n\tgoto %sEventScript_After\n'
                   % (PRE, n, trainer, defeat, PRE))
    blk.append('''%(p)sText_Pick:
	.string "PICK THREE$"

%(p)sText_PickOn:
	.string "LIORA: Team sheets! You both bring\\n"
	.string "six, look over each other's, and\\l"
	.string "send out three.\\p"
	.string "Best streak so far: {STR_VAR_1}.$"

%(p)sText_PickNeedSix:
	.string "LIORA: PICK THREE is six against\\n"
	.string "six. Come back with a full team.$"
@ <<< circuit pick
''' % {'p': PRE})
    s = s.rstrip('\n') + '\n\n' + '\n'.join(blk)
    open(P, 'w').write(s)
    print('PICK THREE: %d bouts' % len(picks))


if __name__ == '__main__':
    main()
