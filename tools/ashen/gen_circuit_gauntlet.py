#!/usr/bin/env python3
"""Ashen Requiem: THE GAUNTLET, the Ashen Circuit's boss rush (round 16; re-runnable; run AFTER gen_postgame_circuit.py,
gen_circuit_doubles.py and gen_circuit_rentals.py, which rewrite the Circuit's scripts).

Once the Last Edition has run (FLAG_ASHEN_FINALE_DONE: all six postgame bosses beaten), LIORA's mode menu offers a fourth
choice, GAUNTLET: the six bosses of YOUR ending back to back, healed once at the start and never between bouts:
  BURN  CALLOWAY (Burn team), SISTER MAELIS, KEEPER EMBRY, SISTER KINDLE, HIGH KINDLER VARN, AUREL
  SEAL  CALLOWAY (Seal team), VOSS, SURVEYOR PELL, ORIN HASK, COUNSEL REIN, AUREL
A loss ends it (no whiteout, healed after, as in every Circuit run). Clearing it the first time pays Ability Patch x2,
Gold Bottle Cap x3, Molten Ash Candy x5; later clears a Gold Bottle Cap. VAR_TEMP_7 = 3 on the Circuit map during a run.
VAR_ASHEN_GAUNTLET (0x405C, the unused VAR_LILYCOVE_CITY_STATE): bits 0-3 best (bosses beaten in one run), bit 4 cleared
once, bits 8-15 clears. Specials AshenGauntletPrepare / Record / Cleared in src/ashen_gauntlet.c.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl

P = 'data/maps/HalcyonSpire_Circuit/scripts.inc'
N = 'HalcyonSpire_Circuit'
# (trainer, gfx, intro, defeat) per ending, in bout order
BURN = [
    ('TRAINER_CALLOWAY_REACH_BURN', 'OBJ_EVENT_GFX_RICH_BOY',
     'CALLOWAY: You again. I came to the city to see the ashes up close. Fine. Let\'s add yours.',
     'I always did back the wrong horse.'),
    ('TRAINER_MIRE_MAELIS', 'OBJ_EVENT_GFX_ASHEN_MAELIS',
     'MAELIS: The fire asked for you by name. I only carry its messages.', 'Then the fire chose well.'),
    ('TRAINER_CINDER_EMBRY', 'OBJ_EVENT_GFX_HEX_MANIAC',
     'EMBRY: I keep the old town\'s embers. Tonight I keep this ring.', 'The embers go out. They always come back.'),
    ('TRAINER_RELAY_KINDLE', 'OBJ_EVENT_GFX_HEX_MANIAC',
     'KINDLE: The Relay burned clean. Let\'s see if you burn as well.', 'Clean. Like the drives.'),
    ('TRAINER_UNDERTOW_VARN', 'OBJ_EVENT_GFX_EXPERT_M',
     'VARN: The sea cave was mine. The sun goes where I go. Stand in it.', 'The tide always turns.'),
    ('TRAINER_MERIDIAN_AUREL', 'OBJ_EVENT_GFX_ASHEN_AUREL',
     'AUREL: Five of them down and still standing. The city chose a strange heir. Let me test the inheritance.',
     'Then it\'s yours. All of it.'),
]
SEAL = [
    ('TRAINER_CALLOWAY_REACH_SEAL', 'OBJ_EVENT_GFX_RICH_BOY',
     'CALLOWAY: I\'m told this is a fair fight. I\'ve never had one of those. Let\'s find out what it\'s like.',
     'So that\'s what fair feels like. I hate it.'),
    ('TRAINER_MIRE_VOSS', 'OBJ_EVENT_GFX_SCIENTIST_1',
     'VOSS: I cleaned up after Halcyon for eight years. I can clean up after you.', 'Fine. Write it in the log.'),
    ('TRAINER_CINDER_PELL', 'OBJ_EVENT_GFX_SCIENTIST_1',
     'PELL: Surveyed, measured, condemned. That was the job. You\'re next on the list.', 'The survey was wrong.'),
    ('TRAINER_RELAY_HASK', 'OBJ_EVENT_GFX_SCIENTIST_1',
     'HASK: I built HALCYON NET to never lose. Let\'s see if I built myself the same way.', 'I should have added a backup.'),
    ('TRAINER_UNDERTOW_REIN', 'OBJ_EVENT_GFX_WOMAN_4',
     'REIN: I drafted the Director\'s exit. I can draft yours.', 'Objection noted. And overruled.'),
    ('TRAINER_MERIDIAN_AUREL', 'OBJ_EVENT_GFX_ASHEN_AUREL',
     'AUREL: My daughter says I should lose with grace. Let\'s see if I learned anything.', 'Grace. Yes. I\'m learning.'),
]

C = '''// Ashen Requiem: THE GAUNTLET, the Ashen Circuit's boss rush (tools/ashen/gen_circuit_gauntlet.py writes this file).
// VAR_ASHEN_GAUNTLET: bits 0-3 best (bosses beaten in one run), bit 4 cleared once, bits 8-15 clears.
// No EWRAM data here: this file links before ashen_harness.c.
#include "global.h"
#include "event_data.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/vars.h"

static const u16 sGauntletGfx[2][6] = {
    { %s },
    { %s },
};

// VAR_TEMP_2 = bout (0-5) -> VAR_RESULT = the script's case (0-5 Burn, 6-11 Seal), VAR_OBJ_GFX_ID_0 = ring sprite
void AshenGauntletPrepare(void)
{
    u32 bout = VarGet(VAR_TEMP_2), seal = FlagGet(FLAG_REQUIEM_SEAL) ? 1 : 0;
    if (bout > 5)
        bout = 5;
    gSpecialVar_Result = seal * 6 + bout;
    VarSet(VAR_OBJ_GFX_ID_0, sGauntletGfx[seal][bout]);
}

// VAR_TEMP_2 = bosses beaten this run -> keeps the best
void AshenGauntletRecord(void)
{
    u32 v = VarGet(VAR_ASHEN_GAUNTLET), n = VarGet(VAR_TEMP_2);
    if (n > 15)
        n = 15;
    if (n > (v & 15))
        VarSet(VAR_ASHEN_GAUNTLET, (v & ~15) | n);
}

// a clear: VAR_RESULT = TRUE the first time
void AshenGauntletCleared(void)
{
    u32 v = VarGet(VAR_ASHEN_GAUNTLET), clears = v >> 8;
    gSpecialVar_Result = !(v & 0x10);
    if (clears < 255)
        clears++;
    VarSet(VAR_ASHEN_GAUNTLET, (v & 0xFF) | 0x10 | (clears << 8));
}

// STR_VAR_2 = best run (for LIORA's goodbye)
void AshenGauntletBest(void)
{
    gSpecialVar_Result = VarGet(VAR_ASHEN_GAUNTLET) & 15;
}
'''


def text(label, paras):
    return gl.text(label, paras)


def main():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_LILYCOVE_CITY_STATE\s+0x405C // Unused Var',
               '#define VAR_ASHEN_GAUNTLET                               0x405C // Ashen Requiem: THE GAUNTLET (best 0-3, cleared 4, clears 8-15)', s)
    assert 'VAR_ASHEN_GAUNTLET' in s; open(p, 'w').write(s)
    open('src/ashen_gauntlet.c', 'w').write(C % (', '.join(g for _, g, _, _ in BURN), ', '.join(g for _, g, _, _ in SEAL)))
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenGauntletPrepare' not in s:
        s = s.replace('\tdef_special AshenCircuitRentalClear\n', '\tdef_special AshenCircuitRentalClear\n' + ''.join(
            '\tdef_special AshenGauntlet%s\n' % n for n in ('Prepare', 'Record', 'Cleared', 'Best')), 1)
        assert 'AshenGauntletPrepare' in s
    open(p, 'w').write(s)

    s = open(P).read()
    s = re.sub(r'\n?@ >>> circuit gauntlet.*?@ <<< circuit gauntlet\n', '\n', s, flags=re.S)
    s = s.replace('%s_Text_Mode:\n\t.string "LIORA: Singles or doubles tonight?$"' % N,
                  '%s_Text_Mode:\n\t.string "LIORA: What\'s it to be tonight?$"' % N)
    # the mode menu: a fourth choice once the Last Edition has run
    a = '\tdynmultipush %s_Text_Rental, 2\n' % N
    b = ('\tcall_if_set FLAG_ASHEN_FINALE_DONE, %s_EventScript_PushGauntlet\n' % N)
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, a + b)
    s = s.replace('\tdynmultistack 0, 0, FALSE, 3, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n',
                  '\tdynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n')
    a = '\tgoto_if_eq VAR_RESULT, 2, %s_EventScript_Rental\n' % N
    b = '\tgoto_if_eq VAR_RESULT, 3, %s_EventScript_Gauntlet\n' % N
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, a + b)
    # one bout: the gauntlet draws its own opponent
    a = '%s_EventScript_Next::\n' % N
    b = '\tgoto_if_eq VAR_TEMP_7, 3, %s_EventScript_GauntletNext\n' % N
    s = s.replace(a + b, a)
    s = s.replace(a, a + b, 1)
    # after a bout: no heal while a gauntlet is on and won
    a = '\tcall_if_eq VAR_TEMP_3, 15, %s_EventScript_HostBack\n\tspecial HealPlayerParty\n' % N
    b = '\tcall_if_eq VAR_TEMP_3, 15, %s_EventScript_HostBack\n\tcall %s_EventScript_AfterHeal\n' % (N, N)
    if a in s:
        s = s.replace(a, b)
    assert b in s
    a = '\taddvar VAR_TEMP_2, 1\n\taddvar VAR_TEMP_4, 1\n'
    b = '\tgoto_if_eq VAR_TEMP_7, 3, %s_EventScript_GauntletWon\n' % N
    s = s.replace(a + b, a)
    assert s.count(a) == 1
    s = s.replace(a, a + b)
    # the end of a run: show the gauntlet best
    a = '\tcall_if_eq VAR_TEMP_7, 2, %s_EventScript_BufferBestRental\n' % N
    b = '\tcall_if_eq VAR_TEMP_7, 3, %s_EventScript_BufferBestGauntlet\n' % N
    s = s.replace(b, '')
    assert s.count(a) == 1
    s = s.replace(a, a + b)

    blk = '''%(N)s_EventScript_PushGauntlet::
	dynmultipush %(N)s_Text_Gauntlet, 3
	return

%(N)s_EventScript_Gauntlet::
	setvar VAR_TEMP_7, 3
	msgbox %(N)s_Text_GauntletOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 3
	return

%(N)s_EventScript_AfterHeal::
	goto_if_ne VAR_TEMP_7, 3, %(N)s_EventScript_AfterHealNow
	goto_if_eq VAR_TEMP_6, B_OUTCOME_WON, %(N)s_EventScript_AfterHealEnd
%(N)s_EventScript_AfterHealNow::
	special HealPlayerParty
%(N)s_EventScript_AfterHealEnd::
	return

%(N)s_EventScript_GauntletNext::
	special AshenGauntletPrepare
	copyvar VAR_TEMP_3, VAR_RESULT
	addvar VAR_TEMP_3, 100
	clearflag FLAG_HIDE_CIRCUIT_FOE
	addobject LOCALID_CIRCUIT_FOE
	playse SE_DOOR
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox %(N)s_Text_GauntletBout, MSGBOX_DEFAULT
	switch VAR_RESULT
''' % {'N': N}
    fights = BURN + SEAL
    for i in range(12):
        blk += '\tcase %d, %s_EventScript_GFight%d\n' % (i, N, i)
    blk += '\tend\n\n'
    for i, (tr, gfx, intro, defeat) in enumerate(fights):
        blk += '''%(N)s_EventScript_GFight%(i)d::
	msgbox %(N)s_Text_GIntro%(i)d, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag %(tr)s
	trainerbattle_no_intro %(tr)s, %(N)s_Text_GDefeat%(i)d
	goto %(N)s_EventScript_After
	end

''' % {'N': N, 'i': i, 'tr': tr}
    blk += '''%(N)s_EventScript_GauntletWon::
	special AshenGauntletRecord
	goto_if_ge VAR_TEMP_2, 6, %(N)s_EventScript_GauntletCleared
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox %(N)s_Text_GauntletNoRest, MSGBOX_DEFAULT
	goto %(N)s_EventScript_GauntletNext
	end

%(N)s_EventScript_GauntletCleared::
	special HealPlayerParty
	playfanfare MUS_OBTAIN_BADGE
	msgbox %(N)s_Text_GauntletCleared, MSGBOX_DEFAULT
	waitfanfare
	special AshenGauntletCleared
	goto_if_eq VAR_RESULT, FALSE, %(N)s_EventScript_GauntletAgain
	giveitem ITEM_ABILITY_PATCH, 2
	giveitem ITEM_GOLD_BOTTLE_CAP, 3
	giveitem ITEM_MOLTEN_ASH_CANDY, 5
	goto %(N)s_EventScript_End
	end

%(N)s_EventScript_GauntletAgain::
	giveitem ITEM_GOLD_BOTTLE_CAP
	goto %(N)s_EventScript_End
	end

%(N)s_EventScript_BufferBestGauntlet::
	special AshenGauntletBest
	buffernumberstring STR_VAR_2, VAR_RESULT
	return

''' % {'N': N}
    blk += text('%s_Text_Gauntlet' % N, ['GAUNTLET'])
    blk += text('%s_Text_GauntletOn' % N, ['LIORA: The GAUNTLET. Everyone who came for this city after the fire, one after another.',
                                           'I patch you up now and that\'s it. No breaks between bouts. No retiring halfway. Ready?'])
    blk += text('%s_Text_GauntletBout' % N, [gl.BLUE + 'GAUNTLET, BOUT {STR_VAR_1} OF 6!'])
    blk += text('%s_Text_GauntletNoRest' % N, ['LIORA: That\'s {STR_VAR_1} down! No rest, the next one\'s already in the ring!'])
    blk += text('%s_Text_GauntletCleared' % N, ['LIORA: That\'s all six! Nobody\'s ever walked out of the GAUNTLET standing! The ring\'s yours tonight!'])
    for i, (tr, gfx, intro, defeat) in enumerate(fights):
        blk += text('%s_Text_GIntro%d' % (N, i), [intro])
        blk += text('%s_Text_GDefeat%d' % (N, i), [defeat])
    s = s.rstrip('\n') + '\n\n@ >>> circuit gauntlet (tools/ashen/gen_circuit_gauntlet.py)\n' + blk + '@ <<< circuit gauntlet\n'
    open(P, 'w').write(s)
    print('gauntlet written')


if __name__ == '__main__':
    main()
