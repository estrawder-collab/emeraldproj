#!/usr/bin/env python3
"""Ashen Requiem: THE DAILY BOUT, a challenge board (round 17; re-runnable; run after the people-placing generators).

REFEREE ORLEN keeps a chalk board in the Brineworks. Each day (RTC day % 8) has a rule:
  0 MONO FIRE   1 NO ITEMS   2 MONO WATER   3 LEVEL 50 OR UNDER   4 MONO GRASS   5 THREE OR FEWER   6 MONO ELECTRIC
  7 NO ITEMS + LEVEL 50 OR UNDER
Your party must keep the rule (every POKeMON of the type / nothing held / no POKeMON over 50 / at most three); "no items"
also shuts the Bag in that battle (B_VAR_NO_BAG_USE = VAR_ASHEN_NO_BAG 0x4065). ORLEN fights with one of four teams
(recycled GARRET / LUIS / SPENCER / ROLAND = TRAINER_CHALLENGE_A-D, raised by the mid-game rematch code to your top level
- 2, or 50 on level days). A loss doesn't white out (B_FLAG_NO_WHITEOUT). One win a day (FLAG_DAILY_ASHEN_CHALLENGE 0x925)
pays the day's prize; wins are counted in VAR_ASHEN_CHALLENGE_WINS (0x4066). src/ashen_challenge.c has the specials.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'challenge'
gs.TAG = TAG
M = 'Brineworks'
SLOTS = [('TRAINER_GARRET', 'TRAINER_CHALLENGE_A'), ('TRAINER_LUIS', 'TRAINER_CHALLENGE_B'),
         ('TRAINER_SPENCER', 'TRAINER_CHALLENGE_C'), ('TRAINER_ROLAND', 'TRAINER_CHALLENGE_D')]
TEAMS = [['Arcanine', 'Lapras', 'Breloom'], ['Gyarados', 'Magnezone', 'Tangrowth', 'Hippowdon'],
         ['Houndoom', 'Slowbro', 'Ferrothorn'], ['Togekiss', 'Krookodile', 'Rotom-Wash', 'Mamoswine']]
PRIZES = ['ITEM_ABILITY_CAPSULE', 'ITEM_BOTTLE_CAP', 'ITEM_PP_UP, 2', 'ITEM_RARE_CANDY, 3', 'ITEM_HEART_SCALE, 3',
          'ITEM_BIG_NUGGET', 'ITEM_STAR_PIECE, 2', 'ITEM_NUGGET, 2']

C = r'''// Ashen Requiem: THE DAILY BOUT (tools/ashen/gen_challenge.py writes this file). Rule of the day = RTC day % 8.
// No EWRAM data here (this file links before ashen_harness.c).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/vars.h"

extern u8 gAshenRematchLevel;

enum { RULE_MONO, RULE_NO_ITEMS, RULE_LV50, RULE_THREE, RULE_NO_ITEMS_LV50 };

static const struct { u8 kind; u8 type; const u8 *name; } sRules[8] = {
    { RULE_MONO, TYPE_FIRE, COMPOUND_STRING("FIRE POKéMON ONLY") },
    { RULE_NO_ITEMS, 0, COMPOUND_STRING("NO ITEMS") },
    { RULE_MONO, TYPE_WATER, COMPOUND_STRING("WATER POKéMON ONLY") },
    { RULE_LV50, 0, COMPOUND_STRING("LEVEL 50 OR UNDER") },
    { RULE_MONO, TYPE_GRASS, COMPOUND_STRING("GRASS POKéMON ONLY") },
    { RULE_THREE, 0, COMPOUND_STRING("THREE POKéMON AT MOST") },
    { RULE_MONO, TYPE_ELECTRIC, COMPOUND_STRING("ELECTRIC POKéMON ONLY") },
    { RULE_NO_ITEMS_LV50, 0, COMPOUND_STRING("NO ITEMS, LEVEL 50 OR UNDER") },
};

static u32 Today(void)
{
    RtcCalcLocalTime();
    return gLocalTime.days;
}

// VAR_RESULT = today's rule (0-7); STR_VAR_1 = its name; VAR_0x8005 = TRUE if it shuts the Bag
void AshenChallengeToday(void)
{
    u32 r = Today() % 8;
    gSpecialVar_Result = r;
    StringCopy(gStringVar1, sRules[r].name);
    gSpecialVar_0x8005 = (sRules[r].kind == RULE_NO_ITEMS || sRules[r].kind == RULE_NO_ITEMS_LV50);
}

// VAR_RESULT = 0 if the party keeps today's rule, else 1; STR_VAR_2 = the first POKeMON that breaks it
void AshenChallengeCheck(void)
{
    u32 r = Today() % 8, i, n = 0;
    gSpecialVar_Result = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES);
        bool32 bad = FALSE;
        if (species == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
            continue;
        n++;
        switch (sRules[r].kind)
        {
        case RULE_MONO:
            bad = GetSpeciesType(species, 0) != sRules[r].type && GetSpeciesType(species, 1) != sRules[r].type;
            break;
        case RULE_NO_ITEMS:
            bad = GetMonData(mon, MON_DATA_HELD_ITEM) != ITEM_NONE;
            break;
        case RULE_LV50:
            bad = GetMonData(mon, MON_DATA_LEVEL) > 50;
            break;
        case RULE_THREE:
            bad = n > 3;
            break;
        case RULE_NO_ITEMS_LV50:
            bad = GetMonData(mon, MON_DATA_HELD_ITEM) != ITEM_NONE || GetMonData(mon, MON_DATA_LEVEL) > 50;
            break;
        }
        if (bad)
        {
            GetMonData(mon, MON_DATA_NICKNAME, gStringVar2);
            StringGet_Nickname(gStringVar2);
            gSpecialVar_Result = 1;
            return;
        }
    }
}

// raise ORLEN's team for today's bout; VAR_RESULT = which team (0-3)
void AshenChallengeArm(void)
{
    u32 r = Today() % 8, i, top = 0, lv;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES);
        if (species != SPECIES_NONE && !GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG) && GetMonData(&gPlayerParty[i], MON_DATA_LEVEL) > top)
            top = GetMonData(&gPlayerParty[i], MON_DATA_LEVEL);
    }
    if (sRules[r].kind == RULE_LV50 || sRules[r].kind == RULE_NO_ITEMS_LV50)
        lv = 50;
    else
        lv = top > 32 ? top - 2 : 30;
    if (lv > 82)
        lv = 82;
    gAshenRematchLevel = lv;
    gSpecialVar_Result = (Today() / 8) % 4;
}

// VAR_RESULT = today's prize (0-7)
void AshenChallengePrize(void)
{
    gSpecialVar_Result = (Today() * 3 + 1) % 8;
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE106_STATE\s+0x4065 // Unused Var',
               '#define VAR_ASHEN_NO_BAG                                 0x4065 // Ashen Requiem: B_VAR_NO_BAG_USE (the daily bout)', s)
    s = re.sub(r'#define VAR_ROUTE107_STATE\s+0x4066 // Unused Var',
               '#define VAR_ASHEN_CHALLENGE_WINS                         0x4066 // Ashen Requiem: daily bouts won', s)
    assert 'VAR_ASHEN_NO_BAG' in s and 'VAR_ASHEN_CHALLENGE_WINS' in s; open(p, 'w').write(s)
    p = 'include/config/battle.h'; s = open(p).read()
    s = re.sub(r'#define B_VAR_NO_BAG_USE         0 ', '#define B_VAR_NO_BAG_USE         VAR_ASHEN_NO_BAG ', s)
    assert 'B_VAR_NO_BAG_USE         VAR_ASHEN_NO_BAG' in s; open(p, 'w').write(s)
    p = 'include/constants/flags.h'; s = open(p).read()
    s = re.sub(r'#define FLAG_UNUSED_0x925\s+\(DAILY_FLAGS_START \+ 0x5\)  // Unused Flag',
               '#define FLAG_DAILY_ASHEN_CHALLENGE                  (DAILY_FLAGS_START + 0x5)  // Ashen Requiem: the daily bout (gen_challenge.py)', s)
    assert 'FLAG_DAILY_ASHEN_CHALLENGE' in s; open(p, 'w').write(s)
    open('src/ashen_challenge.c', 'w').write(C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenChallengeToday' not in s:
        s = s.replace('\tdef_special AshenRoamerCaught\n', '\tdef_special AshenRoamerCaught\n' + ''.join(
            '\tdef_special AshenChallenge%s\n' % n for n in ('Today', 'Check', 'Arm', 'Prize')), 1)
        assert 'AshenChallengeToday' in s
    open(p, 'w').write(s)
    # the four teams
    p = 'src/data/trainers.party'; s = open(p).read()
    for (slot, alias), team in zip(SLOTS, TEAMS):
        i = s.index('=== %s ===' % slot)
        j = s.index('\n=== ', i + 5)
        k = s.rfind('\n/*', 0, i)
        head = '/* Ashen Requiem: recycled as %s (gen_challenge.py) */\n' % alias
        body = ('=== %s ===\nName: ORLEN\nClass: Black Belt\nPic: Black Belt\nGender: Male\nMusic: Intense\n'
                'Double Battle: No\nAI: Smart Trainer\n\n' % slot)
        body += '\n'.join('%s\nLevel: 40\nIVs: 24 HP / 24 Atk / 24 Def / 24 SpA / 24 SpD / 24 Spe\n' % mon for mon in team)
        start = k + 1 if k != -1 and s[k + 1:i].startswith('/* Ashen Requiem: recycled as %s' % alias) else i
        s = s[:start] + head + body + s[j:]
    open(p, 'w').write(s)
    p = 'include/constants/opponents.h'; s = open(p).read()
    for slot, alias in SLOTS:
        if '#define %s ' % alias not in s:
            s = s.replace('#endif  // GUARD_CONSTANTS_OPPONENTS_H', '#define %s %s // Ashen Requiem: the daily bout\n#endif  // GUARD_CONSTANTS_OPPONENTS_H' % (alias, slot))
    assert all('#define %s ' % a in s for _, a in SLOTS), 'opponents.h guard not found'
    open(p, 'w').write(s)
    p = 'docs/ashen_requiem/trainer_slots.md'; s = open(p).read()
    for slot, alias in SLOTS:
        if '| %s |' % slot not in s:
            s = s.rstrip('\n') + '\n| %s | %s | Brineworks, the daily bout (ORLEN) |\n' % (slot, alias)
    open(p, 'w').write(s)


def main():
    plumbing()
    S, T = '%s_EventScript_Orlen' % M, '%s_Text_Orlen' % M
    gl.place(M, 'LOCALID_BRINE_ORLEN', 'OBJ_EVENT_GFX_BLACK_BELT', (34, 16), S)
    blk = '''%(S)s::
	lock
	faceplayer
	special AshenChallengeToday
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGE, %(S)sDone
	msgbox %(T)sToday, MSGBOX_DEFAULT
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sBye
	special AshenChallengeCheck
	goto_if_ne VAR_RESULT, 0, %(S)sBroken
	msgbox %(T)sGo, MSGBOX_DEFAULT
	closemessage
	special HealPlayerParty
	special AshenChallengeToday
	call_if_eq VAR_0x8005, TRUE, %(S)sShutBag
	setflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	special AshenChallengeArm
	switch VAR_RESULT
''' % {'S': S, 'T': T}
    for i, (slot, alias) in enumerate(SLOTS):
        blk += '\tcase %d, %sTeam%d\n' % (i, S, i)
    blk += '\tend\n\n'
    for i, (slot, alias) in enumerate(SLOTS):
        blk += '%sTeam%d::\n\tcleartrainerflag %s\n\ttrainerbattle_no_intro %s, %sLost\n\tgoto %sAfter\n\tend\n\n' % (S, i, alias, alias, T, S)
    blk += '''%(S)sShutBag::
	setvar VAR_ASHEN_NO_BAG, 1
	return

%(S)sAfter::
	setvar VAR_ASHEN_NO_BAG, 0
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	specialvar VAR_RESULT, GetBattleOutcome
	special HealPlayerParty
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, %(S)sLoss
	setflag FLAG_DAILY_ASHEN_CHALLENGE
	addvar VAR_ASHEN_CHALLENGE_WINS, 1
	msgbox %(T)sWin, MSGBOX_DEFAULT
	special AshenChallengePrize
''' % {'S': S, 'T': T}
    for i in range(len(PRIZES)):
        blk += '\tgoto_if_eq VAR_RESULT, %d, %sPrize%d\n' % (i, S, i)
    blk += '\tgoto %sPrize0\n\n' % S
    for i, p in enumerate(PRIZES):
        blk += '%sPrize%d::\n\tgiveitem %s\n\tgoto %sBye\n\n' % (S, i, p, S)
    blk += '''%(S)sLoss::
	msgbox %(T)sLoss, MSGBOX_DEFAULT
	release
	end

%(S)sBroken::
	msgbox %(T)sBroken, MSGBOX_DEFAULT
	release
	end

%(S)sDone::
	msgbox %(T)sDone, MSGBOX_DEFAULT
	release
	end

%(S)sBye::
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'Today', ['ORLEN: Daily bout! The board says today\'s rule is: {STR_VAR_1}.',
                              'Keep the rule, beat me, and the prize is yours. One win a day.'])
    blk += text(T + 'Ask', ['Step into the ring?'])
    blk += text(T + 'Broken', ['ORLEN: Not with {STR_VAR_2} you don\'t. Read the board: {STR_VAR_1}.'])
    blk += text(T + 'Go', ['ORLEN: Rules are rules. I\'ll patch your team up first. Ready... fight!'])
    blk += text(T + 'Lost', ['That\'s the bout. Well fought.'])
    blk += text(T + 'Win', ['ORLEN: Clean win, by the rules! Here\'s today\'s prize.'])
    blk += text(T + 'Loss', ['ORLEN: Not today. Your team\'s patched up; come back and try again.'])
    blk += text(T + 'Done', ['ORLEN: You\'ve had your bout today. New rule tomorrow.'])
    blk += text(T + 'Bye', ['ORLEN: Board changes at midnight.'])
    gs.put_block(M, blk)
    print('daily bout written')


if __name__ == '__main__':
    main()
