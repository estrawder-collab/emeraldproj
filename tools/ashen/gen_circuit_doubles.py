#!/usr/bin/env python3
"""CIRCUIT DOUBLES (round 14): the ASHEN CIRCUIT asks SINGLES or DOUBLES before a run. In a doubles run every opponent
(same pool, same LIORA) fights a double battle: GetTrainerBattleType (include/data.h) returns DOUBLES while
AshenCircuitForceDoubles() is true (on the Circuit map with VAR_TEMP_7 = 1; src/ashen_circuit_doubles.c). Doubles keep
their own best streak, VAR_CIRCUIT_BEST_DOUBLES (0x4056, the unused vanilla VAR_PACIFIDLOG_TOWN_STATE); the host, the
end of a run and the scoreboard show both.

Patches data/maps/HalcyonSpire_Circuit/scripts.inc, which gen_postgame_circuit.py rewrites: run this AFTER it.
Re-runnable (each patch checks whether it is in already).
"""
import os, re, sys

P = 'data/maps/HalcyonSpire_Circuit/scripts.inc'
M = 'HalcyonSpire_Circuit'

C = '''// Ashen Requiem: CIRCUIT DOUBLES (tools/ashen/gen_circuit_doubles.py).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "constants/maps.h"

// TRUE while a doubles run is on in the ASHEN CIRCUIT (VAR_TEMP_7 = 1 on its map). Read by GetTrainerBattleType.
bool32 AshenCircuitForceDoubles(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_HALCYON_SPIRE_CIRCUIT)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_HALCYON_SPIRE_CIRCUIT)
        && VarGet(VAR_TEMP_7) == 1;
}

// VAR_RESULT = TRUE if the party has two POKeMON that can fight
void AshenCircuitCanDouble(void)
{
    u32 i, n = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG)
         && GetMonData(mon, MON_DATA_HP) != 0)
            n++;
    }
    gSpecialVar_Result = (n >= 2);
}
'''


def sub_once(s, a, b, path):
    assert s.count(a) == 1, (path, a[:70])
    return s.replace(a, b)


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    # var + C + specials + the battle-type hook
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_PACIFIDLOG_TOWN_STATE\s+0x4056 // Unused Var',
               '#define VAR_CIRCUIT_BEST_DOUBLES                         0x4056 // Ashen Requiem: best Ashen Circuit doubles streak', s)
    assert 'VAR_CIRCUIT_BEST_DOUBLES' in s; open(p, 'w').write(s)
    open('src/ashen_circuit_doubles.c', 'w').write(C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenCircuitCanDouble' not in s:
        s = sub_once(s, '\tdef_special AshenCircuitPrepare\n', '\tdef_special AshenCircuitPrepare\n\tdef_special AshenCircuitCanDouble\n', p)
        open(p, 'w').write(s)
    p = 'include/data.h'; s = open(p).read()
    if 'AshenCircuitForceDoubles' not in s:
        a = 'static inline const enum TrainerBattleType GetTrainerBattleType(u16 trainerId)\n{\n'
        s = sub_once(s, a, 'bool32 AshenCircuitForceDoubles(void); // Ashen Requiem: CIRCUIT DOUBLES\n\n' + a +
                     '    if (AshenCircuitForceDoubles() && GetTrainerStructFromId(trainerId)->partySize >= 2)\n'
                     '        return TRAINER_BATTLE_TYPE_DOUBLES;\n', p)
        open(p, 'w').write(s)

    s = open(P).read()
    if 'EventScript_Mode' not in s:
        a = ('\tgoto_if_eq VAR_RESULT, NO, %s_EventScript_Declined\n\tmsgbox %s_Text_Begin, MSGBOX_DEFAULT\n' % (M, M))
        s = sub_once(s, a, ('\tgoto_if_eq VAR_RESULT, NO, %(M)s_EventScript_Declined\n\tcall %(M)s_EventScript_Mode\n'
                            '\tgoto_if_eq VAR_RESULT, MULTI_B_PRESSED, %(M)s_EventScript_Declined\n'
                            '\tmsgbox %(M)s_Text_Begin, MSGBOX_DEFAULT\n') % {'M': M}, P)
        a = '\tbuffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST\n\tmsgbox %s_Text_Ask, MSGBOX_YESNO\n' % M
        s = sub_once(s, a, '\tbuffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST\n\tbuffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES\n'
                     '\tmsgbox %s_Text_Ask, MSGBOX_YESNO\n' % M, P)
        a = ('\tgoto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST, %(M)s_EventScript_AfterBest\n\tcopyvar VAR_CIRCUIT_BEST, VAR_TEMP_2\n'
             % {'M': M})
        s = sub_once(s, a, ('\tgoto_if_eq VAR_TEMP_7, 1, %(M)s_EventScript_BestDoubles\n' + a +
                            '\tgoto %(M)s_EventScript_AfterBest\n%(M)s_EventScript_BestDoubles::\n'
                            '\tgoto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_DOUBLES, %(M)s_EventScript_AfterBest\n'
                            '\tcopyvar VAR_CIRCUIT_BEST_DOUBLES, VAR_TEMP_2\n') % {'M': M}, P)
        a = ('%(M)s_EventScript_End::\n\tclearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT\n\tbuffernumberstring STR_VAR_1, VAR_TEMP_2\n'
             '\tbuffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST\n') % {'M': M}
        s = sub_once(s, a, a + '\tcall_if_eq VAR_TEMP_7, 1, %(M)s_EventScript_BufferBestDoubles\n\tsetvar VAR_TEMP_7, 0\n' % {'M': M}, P)
        a = '%(M)s_EventScript_Scoreboard::\n\tbuffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST\n' % {'M': M}
        s = sub_once(s, a, a + '\tbuffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES\n', P)
        s = re.sub(r'%s_Text_Ask:\n.*?\n\n' % M, lambda _m:
                   '%s_Text_Ask:\n\t.string "Best streaks: {STR_VAR_1} in singles,\\n"\n\t.string "{STR_VAR_2} in doubles. Step into the\\l"\n'
                   '\t.string "ring?$"\n\n' % M, s, count=1, flags=re.S)
        s = re.sub(r'%s_Text_Scoreboard:\n.*?\n\n' % M, lambda _m:
                   '%s_Text_Scoreboard:\n\t.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE ASHEN CIRCUIT. Best streaks\\n"\n'
                   '\t.string "on the board: {STR_VAR_1} singles,\\l"\n\t.string "{STR_VAR_2} doubles.$"\n\n' % M, s, count=1, flags=re.S)
        s = s.rstrip('\n') + '''

@ >>> circuit doubles (tools/ashen/gen_circuit_doubles.py)
%(M)s_EventScript_Mode::
	setvar VAR_TEMP_7, 0
	message %(M)s_Text_Mode
	waitmessage
	dynmultipush %(M)s_Text_Singles, 0
	dynmultipush %(M)s_Text_Doubles, 1
	dynmultistack 0, 0, FALSE, 2, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, %(M)s_EventScript_ModeEnd
	goto_if_eq VAR_RESULT, 0, %(M)s_EventScript_ModeEnd
	special AshenCircuitCanDouble
	goto_if_eq VAR_RESULT, FALSE, %(M)s_EventScript_NeedTwo
	setvar VAR_TEMP_7, 1
	msgbox %(M)s_Text_DoublesOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 1
%(M)s_EventScript_ModeEnd::
	return

%(M)s_EventScript_NeedTwo::
	msgbox %(M)s_Text_NeedTwo, MSGBOX_DEFAULT
	setvar VAR_RESULT, MULTI_B_PRESSED
	return

%(M)s_EventScript_BufferBestDoubles::
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES
	return

%(M)s_Text_Mode:
	.string "LIORA: Singles or doubles tonight?$"

%(M)s_Text_Singles:
	.string "SINGLES$"

%(M)s_Text_Doubles:
	.string "DOUBLES$"

%(M)s_Text_DoublesOn:
	.string "LIORA: Doubles! Two at a time, every\\n"
	.string "fight. The crowd loves a mess.$"

%(M)s_Text_NeedTwo:
	.string "LIORA: Doubles takes two fighters\\n"
	.string "who can stand. Come back with a\\l"
	.string "fuller team.$"
@ <<< circuit doubles
''' % {'M': M}
        open(P, 'w').write(s)
    print('circuit doubles patched')


if __name__ == '__main__':
    main()
