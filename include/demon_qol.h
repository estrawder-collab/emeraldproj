#ifndef GUARD_DEMON_QOL_H
#define GUARD_DEMON_QOL_H

// Demon QoL (Demon_Quingar91) - flags/vars taken from Imperium's unused ones
#define FLAG_DEMON_NUZLOCKE      FLAG_UNUSED_0x3A
#define FLAG_DEMON_ITEM_MARKERS  FLAG_UNUSED_0x3C
#define VAR_DEMON_EXP_MULT       VAR_UNUSED_0x40F9
#define FLAG_DEMON_CODE          FLAG_UNUSED_0x3D
#define FLAG_DEMON_NOCLIP        FLAG_UNUSED_0x3E   // walk through walls
#define FLAG_DEMON_AUTOHEAL      FLAG_UNUSED_0x3F   // heal the party after every battle
#define FLAG_DEMON_REMATCH       FLAG_UNUSED_0x40   // beaten trainers offer a rematch
#define FLAG_DEMON_SNAG          FLAG_UNUSED_0x41   // Poke Balls work on trainers' Pokemon

bool32 Demon_NuzlockeOn(void);
bool32 Demon_IsMonDead(struct Pokemon *mon);
bool32 Demon_IsBoxMonDead(struct BoxPokemon *boxMon);
bool32 Demon_ToggleNuzlocke(void);
void Demon_NuzlockeBattleStart(void);
void Demon_NuzlockeBattleEnd(void);
bool32 Demon_NuzlockeBlocksItem(struct Pokemon *mon);
u32 Demon_CycleExpMultiplier(void);
bool32 Demon_ToggleDemonCode(void);
void Demon_ApplyExpMultiplier(s32 *expAmount);
void Demon_UpdateItemMarkers(void);
bool32 Demon_ToggleItemMarkers(void);
u16 Demon_GetBattlerAbility(u32 battler);
extern bool8 gDemonFlyFromTools;
bool32 Demon_CanCatchTrainerMon(void);
bool32 Demon_IsBallCaptureAnimActive(void);
bool32 Demon_NoClipAllows(s16 x, s16 y);
void Demon_BS_TrainerCatch(void);
void Demon_FreeLeftoverPicSprites(void);
void Demon_FreeCaughtMonDexView(void);
extern bool8 gDemonDexPageShown;

#endif // GUARD_DEMON_QOL_H
