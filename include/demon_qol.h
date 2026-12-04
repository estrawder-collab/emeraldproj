#ifndef GUARD_DEMON_QOL_H
#define GUARD_DEMON_QOL_H

// Demon QoL (Demon_Quingar91) - flags/vars taken from Imperium's unused ones
#define FLAG_DEMON_NUZLOCKE      FLAG_UNUSED_0x3A
#define FLAG_DEMON_ITEM_MARKERS  FLAG_UNUSED_0x3C
#define VAR_DEMON_EXP_MULT       VAR_UNUSED_0x40F9
#define FLAG_DEMON_CODE          FLAG_UNUSED_0x3D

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

#endif // GUARD_DEMON_QOL_H
