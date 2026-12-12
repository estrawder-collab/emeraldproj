#ifndef GUARD_ASHEN_PASSWORDS_H
#define GUARD_ASHEN_PASSWORDS_H

// Ashen Requiem: Reborn / Rejuvenation-style passwords (src/ashen_passwords.c, data/scripts/ashen_passwords.inc).
// Entered at the start of a new game (ferry) or any time at a PC (PASSWORDS). Each toggle is a save flag.

// VAR_RESULT from AshenPW_Apply
#define ASHEN_PW_RESULT_EMPTY    0   // nothing typed
#define ASHEN_PW_RESULT_MESSAGE  1   // gStringVar4 holds what happened
#define ASHEN_PW_RESULT_ASK_OFF  2   // a toggle that's already on: ask "turn it off?" (gStringVar4 = question)
#define ASHEN_PW_RESULT_LEVEL    3   // leveloffset: show the offset menu
#define ASHEN_PW_RESULT_PERCENT  4   // percentlevel: show the percent menu

bool32 AshenPW_On(u32 flag);              // FlagGet, for readability at the hook sites
bool32 AshenPW_OpponentIVs(u32 *iv);      // TRUE + value when opp0iv / opp31iv is on
bool32 AshenPW_OpponentEVs(u32 *ev);      // TRUE + value when opp0ev / opp252ev / opp85ev is on
void AshenPW_AdjustTrainerParty(struct Pokemon *party, u32 count);
void AshenPW_ApplyObtainedIVs(struct Pokemon *mon);
u32 AshenPW_MoneyMultiplier(u32 money);
u32 AshenPW_MonoType(void);               // TYPE_NONE when off

// Nuzlocke
bool32 AshenNuzlocke_BlocksCatch(void);
void AshenNuzlocke_OnWildBattleStart(void);
void AshenNuzlocke_OnWildBattleEnd(void);
bool32 AshenNuzlocke_IsDead(struct Pokemon *mon);   // fainted and the nuzlocke is on (and someone's still alive)

#endif // GUARD_ASHEN_PASSWORDS_H
