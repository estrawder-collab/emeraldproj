#!/usr/bin/env python3
"""Ashen Requiem: THE CORE TITAN, a weekly postgame raid boss (round 18; re-runnable).

From story 39 something big comes to drink the heat at THE CORE every week: one of eight pseudo-legendaries, lv 80, perfect
IVs, its hidden ability, +1 to all five stats on entry (settotemboost). The species is the RTC week (days / 7) mod 8
(src/ashen_raid.c AshenRaidPrepare, which also sets VAR_OBJ_GFX_ID_E to its overworld sprite). Beat it or catch it once a
week: Molten Ash Candy x2 + Bottle Cap; the 5th, 10th... clear adds a Gold Bottle Cap.
State: VAR_ASHEN_RAID_WEEK (0x4070, was VAR_ROUTE117_STATE) = week of the last clear + 1, VAR_ASHEN_RAID_WINS (0x4073, was
VAR_ROUTE120_STATE). The titan (LOCALID_CORE_TITAN) hides with FLAG_TEMP_17 (set on transition when it isn't here).
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'raid'
gs.TAG = TAG
M = 'TheCore'
FLAG = 'FLAG_TEMP_17'
SPECIES = ['TYRANITAR', 'DRAGONITE', 'METAGROSS', 'GARCHOMP', 'VOLCARONA', 'HYDREIGON', 'KINGAMBIT', 'BAXCALIBUR']

C = '''// Ashen Requiem: THE CORE TITAN, the weekly raid boss (written by tools/ashen/gen_raid.py; edit the generator).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "rtc.h"
#include "script_pokemon_util.h"
#include "constants/event_objects.h"
#include "constants/species.h"

static const u16 sRaidSpecies[] = {%(species)s};

static u32 RaidWeek(void)
{
    RtcCalcLocalTime();
    return gLocalTime.days / 7;
}

static u32 RaidSpecies(void)
{
    return sRaidSpecies[RaidWeek() %% ARRAY_COUNT(sRaidSpecies)];
}

// VAR_RESULT = TRUE if this week's titan is still out there; VAR_0x8004 = its species; VAR_OBJ_GFX_ID_E = its sprite
void AshenRaidPrepare(void)
{
    gSpecialVar_0x8004 = RaidSpecies();
    VarSet(VAR_OBJ_GFX_ID_E, OBJ_EVENT_MON + gSpecialVar_0x8004);
    gSpecialVar_Result = VarGet(VAR_ASHEN_RAID_WEEK) != (u16)(RaidWeek() + 1);
}

// after setwildbattle: makes the opponent this week's titan (lv 80, IVs 31, hidden ability)
void AshenRaidSetupMon(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    u32 i, iv = MAX_PER_STAT_IVS, abilityNum = 2;
    CreateScriptedWildMon(RaidSpecies(), 80, ITEM_NONE);
    for (i = 0; i < NUM_STATS; i++)
        SetMonData(mon, MON_DATA_HP_IV + i, &iv);
    SetMonData(mon, MON_DATA_ABILITY_NUM, &abilityNum);
    CalculateMonStats(mon);
}

// beaten or caught: marks the week, VAR_RESULT = wins so far
void AshenRaidWin(void)
{
    VarSet(VAR_ASHEN_RAID_WEEK, RaidWeek() + 1);
    VarSet(VAR_ASHEN_RAID_WINS, VarGet(VAR_ASHEN_RAID_WINS) + 1);
    gSpecialVar_Result = VarGet(VAR_ASHEN_RAID_WINS);
}
'''


def plumbing():
    open('src/ashen_raid.c', 'w').write(C % {'species': ', '.join('SPECIES_' + s for s in SPECIES)})
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE117_STATE\s+0x4070 // Unused Var',
               '#define VAR_ASHEN_RAID_WEEK                              0x4070 // Ashen Requiem: the Core titan, week of the last clear + 1', s)
    s = re.sub(r'#define VAR_ROUTE120_STATE\s+0x4073 // Unused Var',
               '#define VAR_ASHEN_RAID_WINS                              0x4073 // Ashen Requiem: the Core titan, clears', s)
    assert 'VAR_ASHEN_RAID_WINS' in s; open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenRaidPrepare' not in s:
        s = s.replace('\tdef_special AshenDecorOwnedCount\n', '\tdef_special AshenDecorOwnedCount\n' + ''.join(
            '\tdef_special AshenRaid%s\n' % n for n in ('Prepare', 'SetupMon', 'Win')), 1)
        assert 'AshenRaidPrepare' in s
    open(p, 'w').write(s)


def main():
    plumbing()
    S, T = '%s_EventScript_Titan' % M, '%s_Text_Titan' % M
    gl.place(M, 'LOCALID_CORE_TITAN', 'OBJ_EVENT_GFX_VAR_E', (30, 22), S, ok_beh=('MB_NORMAL', 'MB_MOUNTAIN_TOP'))
    gs.set_flag(M, 'LOCALID_CORE_TITAN', FLAG)
    import json
    j = json.load(open('data/maps/%s/map.json' % M))
    for o in j['object_events']:
        if o['local_id'] == 'LOCALID_CORE_TITAN': o['movement_type'] = 'MOVEMENT_TYPE_FACE_DOWN'
    open('data/maps/%s/map.json' % M, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gs.add_transition(M, '%s_OnTransitionTitan' % M)
    b = '''%(M)s_OnTransitionTitan::
	special AshenRaidPrepare
	goto_if_lt VAR_ASHEN_STORY, 39, %(M)s_OnTransitionTitanHide
	goto_if_eq VAR_RESULT, FALSE, %(M)s_OnTransitionTitanHide
	clearflag %(F)s
	return
%(M)s_OnTransitionTitanHide::
	setflag %(F)s
	return

%(S)s::
	lock
	special AshenRaidPrepare
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	msgbox %(T)sLook, MSGBOX_DEFAULT
	waitmoncry
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sNo
	setwildbattle SPECIES_TYRANITAR, 80
	special AshenRaidSetupMon
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 1, 1, 1
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, %(S)sBeaten
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(S)sBeaten
	msgbox %(T)sStill, MSGBOX_DEFAULT
	release
	end

%(S)sBeaten::
	special AshenRaidWin
	copyvar VAR_0x8009, VAR_RESULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CORE_TITAN
	setflag %(F)s
	fadescreen FADE_FROM_BLACK
	msgbox %(T)sAfter, MSGBOX_DEFAULT
	giveitem ITEM_MOLTEN_ASH_CANDY, 2
	giveitem ITEM_BOTTLE_CAP
	buffernumberstring STR_VAR_2, VAR_0x8009
	msgbox %(T)sCount, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenTitanEvery5
	goto_if_eq VAR_RESULT, FALSE, %(S)sEnd
	giveitem ITEM_GOLD_BOTTLE_CAP
%(S)sEnd::
	release
	end

%(S)sNo::
	msgbox %(T)sNo, MSGBOX_DEFAULT
	release
	end

''' % {'M': M, 'S': S, 'T': T, 'F': FLAG}
    b += text(T + 'Look', [BLUE + 'A {STR_VAR_1}, twice the size it has any right to be. It has been lying in the Core\'s heat for days, and the heat has gone into it.'])
    b += text(T + 'Ask', ['It turns, slowly, to look at you. Fight it?'])
    b += text(T + 'Still', [BLUE + 'The {STR_VAR_1} settles back into the heat. It isn\'t going anywhere. Not this week.'])
    b += text(T + 'After', [BLUE + 'The heat goes out of the rock where it lay. Something glints in the ash.'])
    b += text(T + 'Count', ['Titans brought down at the Core: {STR_VAR_2}.', 'Another will come when the week turns.'])
    b += text(T + 'No', [BLUE + 'You back away. It watches you go.'])
    gs.put_block(M, b)
    # every fifth clear: VAR_0x8009 = wins
    p = 'src/ashen_raid.c'; s = open(p).read()
    s += '''
// VAR_RESULT = TRUE when the wins count (VAR_0x8009) is a multiple of VAR_0x8004
void AshenTitanEvery5(void)
{
    gSpecialVar_Result = gSpecialVar_0x8004 && (gSpecialVar_0x8009 %% gSpecialVar_0x8004) == 0;
}
'''.replace('%%', '%')
    open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenTitanEvery5' not in s:
        s = s.replace('\tdef_special AshenRaidWin\n', '\tdef_special AshenRaidWin\n\tdef_special AshenTitanEvery5\n', 1)
    open(p, 'w').write(s)
    print('the core titan written')


if __name__ == '__main__':
    main()
