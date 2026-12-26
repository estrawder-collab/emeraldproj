#include "global.h"
#include "test/test.h"
#include "move.h"
#include "pokemon.h"
#include "starter_choose.h"
#include "constants/items.h"
#include "constants/moves.h"

// Ashen Requiem: the three starters (LITWICK, SHROODLE, TINKATINK) after the starter rebalance.
// What changed and why: docs/ashen_requiem/starters.md
// Run with: make check TESTS="Ashen starters"

static u32 LevelEvolution(enum Species species, enum Species target)
{
    const struct Evolution *evos = GetSpeciesEvolutions(species);
    u32 i;

    if (evos == NULL)
        return 0;
    for (i = 0; evos[i].method != EVOLUTIONS_END; i++)
    {
        if (evos[i].method == EVO_LEVEL && evos[i].targetSpecies == target)
            return evos[i].param;
    }
    return 0;
}

static bool32 ItemEvolution(enum Species species, u32 item, enum Species target)
{
    const struct Evolution *evos = GetSpeciesEvolutions(species);
    u32 i;

    if (evos == NULL)
        return FALSE;
    for (i = 0; evos[i].method != EVOLUTIONS_END; i++)
    {
        if (evos[i].method == EVO_ITEM && evos[i].param == item && evos[i].targetSpecies == target)
            return TRUE;
    }
    return FALSE;
}

// the level a species learns a move at by level-up, 0 for "as it evolves", 0xFF for never
static u32 LearnsAt(enum Species species, enum Move move)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    u32 i;

    for (i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].move == move)
            return learnset[i].level;
    }
    return 0xFF;
}

TEST("Ashen starters: LITWICK, SHROODLE and TINKATINK are the three on offer")
{
    EXPECT_EQ(GetStarterPokemon(0), SPECIES_LITWICK);
    EXPECT_EQ(GetStarterPokemon(1), SPECIES_SHROODLE);
    EXPECT_EQ(GetStarterPokemon(2), SPECIES_TINKATINK);
}

TEST("Ashen starters: every line has its middle strength in the 20s and its last form by Lv 40")
{
    // three stages: 22 / 40 and 24 / 38
    EXPECT_EQ(LevelEvolution(SPECIES_LITWICK, SPECIES_LAMPENT), 22);
    EXPECT_EQ(LevelEvolution(SPECIES_LAMPENT, SPECIES_CHANDELURE), 40);
    EXPECT_EQ(LevelEvolution(SPECIES_TINKATINK, SPECIES_TINKATUFF), 24);
    EXPECT_EQ(LevelEvolution(SPECIES_TINKATUFF, SPECIES_TINKATON), 38);
    // two stages: one evolution between the other lines' two
    EXPECT_EQ(LevelEvolution(SPECIES_SHROODLE, SPECIES_GRAFAIAI), 30);
    // the DUSK STONE still works on a LAMPENT (the first one in the game comes after the sixth badge)
    EXPECT(ItemEvolution(SPECIES_LAMPENT, ITEM_DUSK_STONE, SPECIES_CHANDELURE));
}

TEST("Ashen starters: the three last forms are within 15 base stat points of each other")
{
    u32 a = GetSpeciesBaseStatTotal(SPECIES_CHANDELURE);
    u32 b = GetSpeciesBaseStatTotal(SPECIES_TINKATON);
    u32 c = GetSpeciesBaseStatTotal(SPECIES_GRAFAIAI);
    u32 lo = min(a, min(b, c)), hi = max(a, max(b, c));

    EXPECT_EQ(a, 520);
    EXPECT_EQ(b, 506);
    EXPECT_EQ(c, 515);
    EXPECT_LE(hi - lo, 15);
}

TEST("Ashen starters: each last form learns a strong move as it evolves")
{
    EXPECT_EQ(LearnsAt(SPECIES_CHANDELURE, MOVE_FLAMETHROWER), 0);
    EXPECT_EQ(LearnsAt(SPECIES_TINKATON, MOVE_GIGATON_HAMMER), 0);
    EXPECT_EQ(LearnsAt(SPECIES_GRAFAIAI, MOVE_KNOCK_OFF), 0);
}

TEST("Ashen starters: a Lv 5 starter's first move is an attack that is not walled in the opening")
{
    struct Pokemon mon;

    // EMBER first (SMOG does nothing to CORIN's TINKATINK)
    CreateMon(&mon, SPECIES_LITWICK, 5, 0x1234, OTID_STRUCT_PRESET(0));
    GiveMonInitialMoveset(&mon);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE1), MOVE_EMBER);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE2), MOVE_ASTONISH);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE3), MOVE_SMOG);
    // BITE first (SCRATCH does nothing to CORIN's LITWICK)
    CreateMon(&mon, SPECIES_SHROODLE, 5, 0x1234, OTID_STRUCT_PRESET(0));
    GiveMonInitialMoveset(&mon);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE1), MOVE_BITE);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE2), MOVE_LEER);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE3), MOVE_SCRATCH);
    // TINKATINK is as it was
    CreateMon(&mon, SPECIES_TINKATINK, 5, 0x1234, OTID_STRUCT_PRESET(0));
    GiveMonInitialMoveset(&mon);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE1), MOVE_ASTONISH);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE2), MOVE_FAIRY_WIND);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_MOVE3), MOVE_BABY_DOLL_EYES);
}

TEST("Ashen starters: SHROODLE's line has a Ground move before the second gym, and keeps what it lost a slot for")
{
    // no TM in the game teaches DIG: without it Poison and Normal moves do nothing to NADIA's Steel types
    EXPECT_LE(LearnsAt(SPECIES_SHROODLE, MOVE_DIG), 20);
    EXPECT_LE(LearnsAt(SPECIES_GRAFAIAI, MOVE_DIG), 20);
    EXPECT_LE(LearnsAt(SPECIES_SHROODLE, MOVE_ACID_SPRAY), 10);
    EXPECT_LE(LearnsAt(SPECIES_SHROODLE, MOVE_SCRATCH), 5);
    EXPECT_LE(LearnsAt(SPECIES_GRAFAIAI, MOVE_BITE), 5);
}

TEST("Ashen starters: LITWICK's line has a Fire move stronger than EMBER before its last form")
{
    // Until this pass EMBER (40) was its best Fire attack from Lv 1 to Lv 39. CORIN's LAMPENT has always used FLAME BURST.
    u32 lit = LearnsAt(SPECIES_LITWICK, MOVE_FLAME_BURST);
    u32 lam = LearnsAt(SPECIES_LAMPENT, MOVE_FLAME_BURST);

    EXPECT_GE(lit, 22);
    EXPECT_LE(lit, 30);
    EXPECT_EQ(lam, lit);
    EXPECT_GT(GetMovePower(MOVE_FLAME_BURST), GetMovePower(MOVE_EMBER));
    EXPECT_LT(GetMovePower(MOVE_FLAME_BURST), GetMovePower(MOVE_FLAMETHROWER));
}

TEST("Ashen starters: a line shares its growth rate, so a starter's level does not jump when it evolves")
{
    static const u16 sLines[][3] = {
        {SPECIES_LITWICK, SPECIES_LAMPENT, SPECIES_CHANDELURE},
        {SPECIES_TINKATINK, SPECIES_TINKATUFF, SPECIES_TINKATON},
        {SPECIES_SHROODLE, SPECIES_GRAFAIAI, SPECIES_GRAFAIAI},
    };
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sLines); i++)
    {
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].growthRate, gSpeciesInfo[sLines[i][1]].growthRate);
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].growthRate, gSpeciesInfo[sLines[i][2]].growthRate);
        // all three starters level at the same pace
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].growthRate, gSpeciesInfo[SPECIES_LITWICK].growthRate);
    }
}
