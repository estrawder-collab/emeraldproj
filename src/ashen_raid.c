// Ashen Requiem: THE CORE TITAN, the weekly raid boss (written by tools/ashen/gen_raid.py; edit the generator).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "rtc.h"
#include "script_pokemon_util.h"
#include "constants/event_objects.h"
#include "constants/species.h"

static const u16 sRaidSpecies[] = {SPECIES_TYRANITAR, SPECIES_DRAGONITE, SPECIES_METAGROSS, SPECIES_GARCHOMP, SPECIES_VOLCARONA, SPECIES_HYDREIGON, SPECIES_KINGAMBIT, SPECIES_BAXCALIBUR};

static u32 RaidWeek(void)
{
    RtcCalcLocalTime();
    return gLocalTime.days / 7;
}

static u32 RaidSpecies(void)
{
    return sRaidSpecies[RaidWeek() % ARRAY_COUNT(sRaidSpecies)];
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

// VAR_RESULT = TRUE when the wins count (VAR_0x8009) is a multiple of VAR_0x8004
void AshenTitanEvery5(void)
{
    gSpecialVar_Result = gSpecialVar_0x8004 && (gSpecialVar_0x8009 % gSpecialVar_0x8004) == 0;
}
