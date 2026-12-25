// Ashen Requiem: MEDALS (tools/ashen/gen_medals.py). Worked out from state the game already keeps.
#include "global.h"
#include "event_data.h"
#include "money.h"
#include "overworld.h"
#include "pokedex.h"
#include "item.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/vars.h"

u32 AshenGrottoFoundMask(void);
u32 AshenNewcomersCount(void);
u32 AshenNewcomersTotal(void);

#define ASHEN_MEDAL_COUNT 69

static bool32 AshenMedalTools(void)
{
    static const u16 sTools[] = {ITEM_MACHETE, ITEM_SLEDGEHAMMER, ITEM_HAUL_GLOVES, ITEM_RAFT, ITEM_GRAPPLE_WINCH,
                                 ITEM_REBREATHER, ITEM_STORM_LANTERN, ITEM_SIGNAL_FLARE};
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sTools); i++)
        if (!CheckBagHasItem(sTools[i], 1))
            return FALSE;
    return TRUE;
}

static u32 AshenMedalPopCount(u32 v)
{
    u32 n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    return n;
}

static u32 AshenMedalFlags(u32 first, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += FlagGet(first + i) ? 1 : 0;
    return c;
}

static bool32 AshenMedalEarned(u32 i)
{
    switch (i)
    {
    case 0: return VarGet(VAR_ASHEN_STORY) >= 2;
    case 1: return FlagGet(FLAG_BADGE01_GET);
    case 2: return FlagGet(FLAG_BADGE05_GET);
    case 3: return FlagGet(FLAG_BADGE10_GET);
    case 4: return VarGet(VAR_ASHEN_STORY) >= 37;
    case 5: return VarGet(VAR_ASHEN_STORY) >= 39;
    case 6: return FlagGet(FLAG_ASHEN_FINALE_DONE);
    case 7: return GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 50;
    case 8: return GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 150;
    case 9: return GetNationalPokedexCount(FLAG_GET_SEEN) >= 300;
    case 10: return FlagGet(FLAG_ASHEN_LETTERS_DONE);
    case 11: return (VarGet(VAR_ASHEN_STRAYS) >> 14) & 1;
    case 12: return (VarGet(VAR_ASHEN_INQUIRY) >> 14) & 1;
    case 13: return (VarGet(VAR_ASHEN_PHOTOS) >> 14) & 1;
    case 14: return (VarGet(VAR_ASHEN_RETURN) >> 14) & 1;
    case 15: return (VarGet(VAR_ASHEN_TOYS) >> 14) & 1;
    case 16: return VarGet(VAR_ASHEN_BARTER) >= 7;
    case 17: return (VarGet(VAR_ASHEN_RETURN) >> 12) & 1;
    case 18: return FlagGet(FLAG_ASHEN_BOUNTY_ALL);
    case 19: return AshenMedalFlags(FLAG_ASHEN_NAMES_1, 12) == 12;
    case 20: return FlagGet(FLAG_ASHEN_HOME_LETTER);
    case 21: return FlagGet(FLAG_ASHEN_SHUTTLE_DONE);
    case 22: return VarGet(VAR_CIRCUIT_BEST) >= 7;
    case 23: return VarGet(VAR_CIRCUIT_BEST) >= 21;
    case 24: return VarGet(VAR_ASHEN_STORY) >= 37 && FlagGet(FLAG_ASHEN_PW_NUZLOCKE);
    case 25: return GetMoney(&gSaveBlock1Ptr->money) >= 500000;
    case 26: return gSaveBlock2Ptr->playTimeHours >= 20;
    case 27: return ((VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF) >= 8;
    case 28: return GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 250;
    case 29: return GetNationalPokedexCount(FLAG_GET_SEEN) >= 500;
    case 30: return VarGet(VAR_CIRCUIT_BEST) >= 49;
    case 31: return FlagGet(FLAG_DEFEATED_WREN_GYM);
    case 32: return FlagGet(FLAG_ASHEN_SUICUNE_CAUGHT);
    case 33: return FlagGet(FLAG_ASHEN_HO_OH_CAUGHT) || FlagGet(FLAG_ASHEN_CELEBI_CAUGHT);
    case 34: return FlagGet(FLAG_ASHEN_HOME_ARCANINE);
    case 35: return FlagGet(FLAG_ASHEN_RELAY_ROTOM);
    case 36: return (VarGet(VAR_ASHEN_LETTERS) >> 14) & 1;
    case 37: return FlagGet(FLAG_ASHEN_HOME_OPEN);
    case 38: return FlagGet(FLAG_ASHEN_FOUND_RECORDER);
    case 39: return AshenMedalTools();
    case 40: return CheckBagHasItem(ITEM_MACH_BIKE, 1);
    case 41: return CheckBagHasItem(ITEM_SUPER_ROD, 1);
    case 42: return GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 400;
    case 43: return gSaveBlock2Ptr->playTimeHours >= 50;
    case 44: return GetMoney(&gSaveBlock1Ptr->money) >= 999999;
    case 45: return (VarGet(VAR_ASHEN_VIGIL) >> 14) & 1;
    case 46: return VarGet(VAR_CIRCUIT_BEST_DOUBLES) >= 21;
    case 47: return (VarGet(VAR_ASHEN_SIRENS) >> 14) & 1;
    case 48: return VarGet(VAR_CIRCUIT_BEST_RENTAL) >= 7;
    case 49: return ((VarGet(VAR_ASHEN_GROTTOS) >> 8) & 7) == 7;
    case 50: return (AshenGrottoFoundMask() & 0x3F) == 0x3F;
    case 51: return (VarGet(VAR_ASHEN_GLASS) >> 14) & 1;
    case 52: return (VarGet(VAR_ASHEN_FISH) >> 15) & 1;
    case 53: return (VarGet(VAR_ASHEN_GAUNTLET) >> 4) & 1;
    case 54: return (VarGet(VAR_ASHEN_EXHIBITS) >> 14) & 1;
    case 55: return (VarGet(VAR_ASHEN_ROAMER) >> 5) & 1;
    case 56: return VarGet(VAR_ASHEN_CHALLENGE_WINS) >= 7;
    case 57: return VarGet(VAR_ASHEN_GREENHOUSE) & 1;
    case 58: return (VarGet(VAR_ASHEN_BAND) >> 14) & 1;
    case 59: return AshenMedalPopCount(VarGet(VAR_ASHEN_FOSSILS)) >= 5;
    case 60: return AshenMedalPopCount(VarGet(VAR_ASHEN_DECOR_OWNED)) >= 4;
    case 61: return VarGet(VAR_ASHEN_RAID_WINS) >= 1;
    case 62: return (VarGet(VAR_ASHEN_CLOCKS) >> 14) & 1;
    case 63: return GetGameStat(GAME_STAT_HATCHED_EGGS) >= 1;
    case 64: return (VarGet(VAR_ASHEN_WANTED) >> 8) & 1;
    case 65: return AshenGrottoFoundMask() == 0x1FF;
    case 66: return (VarGet(VAR_ASHEN_CREW) >> 14) & 1;
    case 67: return (VarGet(VAR_ASHEN_SCHOOL) >> 14) & 1;
    case 68: return AshenNewcomersCount() == AshenNewcomersTotal();
    }
    return FALSE;
}

// VAR_0x8004 = medal -> VAR_RESULT = earned
void AshenMedalTest(void)
{
    gSpecialVar_Result = AshenMedalEarned(gSpecialVar_0x8004) ? TRUE : FALSE;
}

// medals earned (the trainer card's back shows it too)
u32 AshenMedalsEarned(void)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_MEDAL_COUNT; i++)
        n += AshenMedalEarned(i) ? 1 : 0;
    return n;
}

u32 AshenMedalsTotal(void)
{
    return ASHEN_MEDAL_COUNT;
}

// VAR_RESULT = medals earned
void AshenMedalCount(void)
{
    gSpecialVar_Result = AshenMedalsEarned();
}
