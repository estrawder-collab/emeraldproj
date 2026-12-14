#!/usr/bin/env python3
"""Ashen Requiem: CIRCUIT RENTALS (round 15; re-runnable; run AFTER gen_postgame_circuit.py and gen_circuit_doubles.py,
which rewrite the Circuit's scripts).

LIORA's mode menu gets a third choice, RENTAL: singles with three borrowed POKeMON (lv 85, drawn at the start of the run
by AshenCircuitRentalDraw from a pool of strong non-legendaries, a held item each). The party is swapped only around each
battle (src/ashen_rentals.c: AshenCircuitRentalIn before trainerbattle, AshenCircuitRentalOut first thing after),
so a save made between battles never holds the rentals. Best streak in VAR_CIRCUIT_BEST_RENTAL (0x4062, the unused
vanilla VAR_ROUTE103_STATE). VAR_TEMP_7 = 2 on the Circuit map while a rental run is on.
"""
import re

P = 'data/maps/HalcyonSpire_Circuit/scripts.inc'
N = 'HalcyonSpire_Circuit'


def text(label, s):
    return '%s:\n%s\n' % (label, s)


def main():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE103_STATE\s+0x4062 // Unused Var',
               '#define VAR_CIRCUIT_BEST_RENTAL                          0x4062 // Ashen Requiem: best Ashen Circuit rental streak', s)
    assert 'VAR_CIRCUIT_BEST_RENTAL' in s; open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenCircuitRentalDraw' not in s:
        s = s.replace('\tdef_special AshenCircuitCanDouble\n', '\tdef_special AshenCircuitCanDouble\n' + ''.join(
            '\tdef_special AshenCircuitRental%s\n' % n for n in ('Draw', 'In', 'Out', 'Clear')), 1)
        assert 'AshenCircuitRentalDraw' in s
    open(p, 'w').write(s)

    s = open(P).read()
    s = re.sub(r'\n?@ >>> circuit rentals.*?@ <<< circuit rentals\n', '\n', s, flags=re.S)
    # every battle: rentals in right before it
    s = re.sub(r'\tspecial AshenCircuitRentalIn\n', '', s)
    s = re.sub(r'(\ttrainerbattle_no_intro )', r'\tspecial AshenCircuitRentalIn\n\1', s)
    # ...and out first thing after
    s = s.replace('%s_EventScript_After::\n\tspecial AshenCircuitRentalOut\n' % N, '%s_EventScript_After::\n' % N)
    s = s.replace('%s_EventScript_After::\n' % N, '%s_EventScript_After::\n\tspecial AshenCircuitRentalOut\n' % N, 1)
    # best streak per mode
    a = '\tgoto_if_eq VAR_TEMP_7, 1, %s_EventScript_BestDoubles\n' % N
    b = '\tgoto_if_eq VAR_TEMP_7, 2, %s_EventScript_BestRental\n' % N
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, b + a)
    # the end of a run: forget the rentals, show the rental best
    a = '\tcall_if_eq VAR_TEMP_7, 1, %s_EventScript_BufferBestDoubles\n\tsetvar VAR_TEMP_7, 0\n' % N
    b = '\tcall_if_eq VAR_TEMP_7, 2, %s_EventScript_BufferBestRental\n\tspecial AshenCircuitRentalClear\n' % N
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, a.replace('\tsetvar VAR_TEMP_7, 0\n', b + '\tsetvar VAR_TEMP_7, 0\n'))
    # the mode menu: a third choice
    a = '\tdynmultipush %s_Text_Doubles, 1\n\tdynmultistack 0, 0, FALSE, 2, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n' % N
    if a in s:
        s = s.replace(a, '\tdynmultipush %s_Text_Doubles, 1\n\tdynmultipush %s_Text_Rental, 2\n'
                         '\tdynmultistack 0, 0, FALSE, 3, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n' % (N, N))
    a = '\tgoto_if_eq VAR_RESULT, 0, %s_EventScript_ModeEnd\n' % N
    b = '\tgoto_if_eq VAR_RESULT, 2, %s_EventScript_Rental\n' % N
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, a + b)
    a = '%s_EventScript_Mode::\n\tsetvar VAR_TEMP_7, 0\n' % N
    s = s.replace(a + '\tspecial AshenCircuitRentalClear\n', a)
    s = s.replace(a, a + '\tspecial AshenCircuitRentalClear\n')
    blk = '''@ >>> circuit rentals (tools/ashen/gen_circuit_rentals.py)
%(N)s_EventScript_Rental::
	setvar VAR_TEMP_7, 2
	special AshenCircuitRentalDraw
	msgbox %(N)s_Text_RentalOn, MSGBOX_DEFAULT
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST_RENTAL
	msgbox %(N)s_Text_RentalBest, MSGBOX_DEFAULT
	setvar VAR_RESULT, 2
	return

%(N)s_EventScript_BestRental::
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_RENTAL, %(N)s_EventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST_RENTAL, VAR_TEMP_2
	goto %(N)s_EventScript_AfterBest

%(N)s_EventScript_BufferBestRental::
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_RENTAL
	return

''' % {'N': N}
    blk += text('%s_Text_Rental' % N, '\t.string "RENTAL$"\n')
    blk += text('%s_Text_RentalOn' % N, '\t.string "LIORA: Rentals! Your own team sits\\n"\n'
                '\t.string "this one out. Tonight you fight with\\l"\n'
                '\t.string "{STR_VAR_1}, {STR_VAR_2} and {STR_VAR_3}.$"\n')
    blk += text('%s_Text_RentalBest' % N, '\t.string "LIORA: Best rental streak so far:\\n"\n'
                '\t.string "{STR_VAR_1}. Borrowed fists, real crowd.$"\n')
    blk += '@ <<< circuit rentals\n'
    s = s.rstrip('\n') + '\n\n' + blk
    open(P, 'w').write(s)
    print('circuit rentals wired')


if __name__ == '__main__':
    main()
