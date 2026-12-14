// Ashen Requiem: THE HOLLOW WOOD BUG CONTEST (round 21; tools/ashen/gen_bugcontest.py writes the scripts). Once a day the
// judge at the wood's north glade signs you up: for 400 steps every wild POKeMON that comes out of the undergrowth is a
// BUG (the contest pool below), and the best bug you catch is your entry. Leave the wood and the contest ends.
// Score = level (40-46 -> 20-32) + IVs (sum / 6) + HP left (percent / 5) + rarity (10 / 20 / 30). Three regulars enter
// every day with scores drawn from the day, and the judge ranks you among them.
// VAR_ASHEN_BUG: steps left in bits 0-9, active in bit 15. VAR_ASHEN_BUG_SCORE / _SPECIES = the best entry so far.
// No EWRAM data (this file may link before ashen_harness.c).
#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "field_weather.h"
#include "overworld.h"
#include "pokemon.h"
#include "random.h"
#include "rtc.h"
#include "string_util.h"
#include "wild_encounter.h"
#include "wild_encounter_ow.h"
#include "constants/battle.h"
#include "constants/items.h"
#include "constants/map_groups.h"
#include "constants/species.h"
#include "constants/vars.h"

#define CONTEST_STEPS 400
#define ACTIVE        0x8000

struct AshenBug { u16 species; u8 weight, rarity; };
static const struct AshenBug sContestPool[] = {
    {SPECIES_BUTTERFREE, 12, 10},
    {SPECIES_BEEDRILL,   12, 10},
    {SPECIES_VENOMOTH,   12, 10},
    {SPECIES_ARIADOS,    12, 10},
    {SPECIES_LEDIAN,     12, 10},
    {SPECIES_DUSTOX,     12, 10},
    {SPECIES_YANMEGA,     5, 20},
    {SPECIES_FORRETRESS,  5, 20},
    {SPECIES_ILLUMISE,    5, 20},
    {SPECIES_VOLBEAT,     5, 20},
    {SPECIES_SCYTHER,     3, 30},
    {SPECIES_PINSIR,      3, 30},
    {SPECIES_HERACROSS,   2, 30},
};

static bool32 InHollowWood(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_HOLLOW_WOOD)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_HOLLOW_WOOD);
}

bool32 AshenBugContestActive(void)
{
    return (VarGet(VAR_ASHEN_BUG) & ACTIVE) && InHollowWood();
}

// an OWE coming out of the undergrowth during the contest (wild_encounter_ow.c CreateEnemyPartyOWE)
void AshenBugContestCreateMon(void)
{
    u32 i, total = 0, r;
    for (i = 0; i < ARRAY_COUNT(sContestPool); i++)
        total += sContestPool[i].weight;
    r = Random() % total;
    for (i = 0; i < ARRAY_COUNT(sContestPool) - 1; i++)
    {
        if (r < sContestPool[i].weight)
            break;
        r -= sContestPool[i].weight;
    }
    CreateWildMon(sContestPool[i].species, 40 + Random() % 7);
}

// 0 nothing, 1 time is up, 2 left the wood (TryStartStepCountScript, field_control_avatar.c)
u32 AshenBugContestStep(void)
{
    u32 v = VarGet(VAR_ASHEN_BUG);
    if (!(v & ACTIVE))
        return 0;
    if (!InHollowWood())
    {
        VarSet(VAR_ASHEN_BUG, 0);
        return 2;
    }
    v--;
    if ((v & 0x3FF) == 0)
    {
        VarSet(VAR_ASHEN_BUG, 0);
        return 1;
    }
    VarSet(VAR_ASHEN_BUG, v);
    return 0;
}

static u32 Rarity(u32 species)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sContestPool); i++)
        if (sContestPool[i].species == species)
            return sContestPool[i].rarity;
    return 15;   // a bug from the wood's own table (Ariados and Venomoth are in the pool; anything else is uncommon)
}

static u32 ScoreMon(struct Pokemon *mon)
{
    u32 species = GetMonData(mon, MON_DATA_SPECIES), level = GetMonData(mon, MON_DATA_LEVEL);
    u32 ivs = GetMonData(mon, MON_DATA_HP_IV) + GetMonData(mon, MON_DATA_ATK_IV) + GetMonData(mon, MON_DATA_DEF_IV)
            + GetMonData(mon, MON_DATA_SPEED_IV) + GetMonData(mon, MON_DATA_SPATK_IV) + GetMonData(mon, MON_DATA_SPDEF_IV);
    u32 hp = GetMonData(mon, MON_DATA_HP), maxHp = GetMonData(mon, MON_DATA_MAX_HP);
    u32 score = (level > 30 ? (level - 30) * 2 : 0) + ivs / 6 + (maxHp ? hp * 100 / maxHp / 5 : 0) + Rarity(species);
    return score;
}

// CB2_EndWildBattle (battle_setup.c): a bug caught during the contest becomes the entry if it beats the last one
void AshenBugContestOnBattleEnd(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    u32 species, score;
    if (!AshenBugContestActive() || gBattleOutcome != B_OUTCOME_CAUGHT)
        return;
    species = GetMonData(mon, MON_DATA_SPECIES);
    if (GetSpeciesType(species, 0) != TYPE_BUG && GetSpeciesType(species, 1) != TYPE_BUG)
        return;
    score = ScoreMon(mon);
    if (score > VarGet(VAR_ASHEN_BUG_SCORE))
    {
        VarSet(VAR_ASHEN_BUG_SCORE, score);
        VarSet(VAR_ASHEN_BUG_SPECIES, species);
    }
}

// special: start a contest (clears the last entry, takes the wood's POKeMON away so the bugs come out)
void AshenBugContestStart(void)
{
    VarSet(VAR_ASHEN_BUG, ACTIVE | CONTEST_STEPS);
    VarSet(VAR_ASHEN_BUG_SCORE, 0);
    VarSet(VAR_ASHEN_BUG_SPECIES, SPECIES_NONE);
    DespawnAllOverworldWildEncounters(OWE_GENERATED, 0);
}

// special: VAR_RESULT = steps left (0 if no contest on)
void AshenBugContestStepsLeft(void)
{
    u32 v = VarGet(VAR_ASHEN_BUG);
    gSpecialVar_Result = (v & ACTIVE) ? (v & 0x3FF) : 0;
    ConvertIntToDecimalStringN(gStringVar1, gSpecialVar_Result, STR_CONV_MODE_LEFT_ALIGN, 3);
}

static u32 DayHash(u32 salt)
{
    RtcCalcLocalTime();
    return ((u32)gLocalTime.days * 2654435761u + salt * 40503u) >> 7;
}

// special: the judging. VAR_RESULT = your place (1-4), 0 if you caught no bug. STR_VAR_1 = your entry, STR_VAR_2 = its
// score, STR_VAR_3 = the best score among the regulars. VAR_0x8005 / _0x8006 = prize item / count.
static const u16 sFirstPrize[] = {ITEM_SUN_STONE, ITEM_SHINY_STONE, ITEM_DUSK_STONE, ITEM_DAWN_STONE, ITEM_MOON_STONE};
void AshenBugContestJudge(void)
{
    u32 score = VarGet(VAR_ASHEN_BUG_SCORE), i, best = 0, place = 1;
    VarSet(VAR_ASHEN_BUG, 0);
    if (score == 0)
    {
        gSpecialVar_Result = 0;
        return;
    }
    for (i = 0; i < 3; i++)
    {
        u32 rival = 52 + DayHash(i + 1) % 44;   // 52-95
        if (rival > best)
            best = rival;
        if (rival >= score)
            place++;
    }
    gSpecialVar_Result = place;
    StringCopy(gStringVar1, GetSpeciesName(VarGet(VAR_ASHEN_BUG_SPECIES)));
    ConvertIntToDecimalStringN(gStringVar2, score, STR_CONV_MODE_LEFT_ALIGN, 3);
    ConvertIntToDecimalStringN(gStringVar3, best, STR_CONV_MODE_LEFT_ALIGN, 3);
    switch (place)
    {
    case 1:
        gSpecialVar_0x8005 = sFirstPrize[DayHash(9) % ARRAY_COUNT(sFirstPrize)];
        gSpecialVar_0x8006 = 1;
        break;
    case 2:
        gSpecialVar_0x8005 = ITEM_SILVER_POWDER;
        gSpecialVar_0x8006 = 1;
        break;
    case 3:
        gSpecialVar_0x8005 = ITEM_SITRUS_BERRY;
        gSpecialVar_0x8006 = 3;
        break;
    default:
        gSpecialVar_0x8005 = ITEM_ULTRA_BALL;
        gSpecialVar_0x8006 = 2;
        break;
    }
    VarSet(VAR_ASHEN_BUG_SCORE, 0);
}
