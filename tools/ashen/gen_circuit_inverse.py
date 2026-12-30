#!/usr/bin/env python3
"""Ashen Requiem: the Ashen Circuit's INVERSE mode = expansion's Inverse Battles (the type chart turned over: super
effective becomes not very effective, immunities become super effective). Re-runnable.

Run AFTER gen_circuit_pick.py (and the circuit generators before it): edits HalcyonSpire_Circuit/scripts.inc in place
(lines tagged `@ inverse` and an `@ >>> circuit inverse` / `@ <<< circuit inverse` block).
LIORA's menu gets INVERSE (VAR_TEMP_7 = 5): ordinary single bouts with FLAG_ASHEN_INVERSE (= B_FLAG_INVERSE_BATTLE)
set for the whole run; the flag is cleared at the run's end and on the map's ON_TRANSITION. Best streak in
VAR_CIRCUIT_BEST_INVERSE (aliases vanilla VAR_RECYCLE_GOODS, 0x4020, which nothing uses in this build)."""
import os, re

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
P = 'data/maps/HalcyonSpire_Circuit/scripts.inc'
PRE = 'HalcyonSpire_Circuit_'


def once(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)


def main():
    s = open(P).read()
    s = re.sub(r'[^\n]*@ inverse\n', '', s)
    s = re.sub(r'\n?@ >>> circuit inverse.*?@ <<< circuit inverse\n', '\n', s, flags=re.S)
    p = PRE
    s = once(s, '\tclearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT\n\tend\n',
             '\tclearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT\n\tclearflag FLAG_ASHEN_INVERSE  @ inverse\n\tend\n')
    s = once(s, '%sEventScript_End::\n\tclearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT\n' % p,
             '%sEventScript_End::\n\tclearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT\n\tclearflag FLAG_ASHEN_INVERSE  @ inverse\n'
             '\tcall_if_eq VAR_TEMP_7, 5, %sEventScript_BufferBestInverse  @ inverse\n' % (p, p))
    s = once(s, '\tdynmultipush %sText_Pick, 4  @ pick\n' % p,
             '\tdynmultipush %sText_Pick, 4  @ pick\n\tdynmultipush %sText_Inverse, 5  @ inverse\n' % (p, p))
    s = once(s, '\tgoto_if_eq VAR_RESULT, 4, %sEventScript_PickMode  @ pick\n' % p,
             '\tgoto_if_eq VAR_RESULT, 4, %sEventScript_PickMode  @ pick\n'
             '\tgoto_if_eq VAR_RESULT, 5, %sEventScript_InverseMode  @ inverse\n' % (p, p))
    s = once(s, '\tgoto_if_eq VAR_TEMP_7, 4, %sEventScript_BestPick  @ pick\n' % p,
             '\tgoto_if_eq VAR_TEMP_7, 4, %sEventScript_BestPick  @ pick\n'
             '\tgoto_if_eq VAR_TEMP_7, 5, %sEventScript_BestInverse  @ inverse\n' % (p, p))
    blk = '''@ >>> circuit inverse (tools/ashen/gen_circuit_inverse.py)
%(p)sEventScript_InverseMode::
	setvar VAR_TEMP_7, 5
	setflag FLAG_ASHEN_INVERSE
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST_INVERSE
	msgbox %(p)sText_InverseOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 5
	return

%(p)sEventScript_BestInverse::
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_INVERSE, %(p)sEventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST_INVERSE, VAR_TEMP_2
	goto %(p)sEventScript_AfterBest

%(p)sEventScript_BufferBestInverse::
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_INVERSE
	return

%(p)sText_Inverse:
	.string "INVERSE$"

%(p)sText_InverseOn:
	.string "LIORA: The chart's upside down\\n"
	.string "tonight. FIRE burns out on GRASS,\\l"
	.string "and nothing is immune to anything.\\p"
	.string "What hits hard is weak, and what\\n"
	.string "was weak hits hard. Even NORMAL\\l"
	.string "moves hit GHOSTS now, and hard.\\p"
	.string "Best streak so far: {STR_VAR_1}.$"
@ <<< circuit inverse
''' % {'p': p}
    s = s.rstrip('\n') + '\n\n' + blk
    open(P, 'w').write(s)
    print('INVERSE mode written')


if __name__ == '__main__':
    main()
