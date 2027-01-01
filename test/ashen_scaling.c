#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "wild_encounter.h"
#include "constants/map_groups.h"
#include "constants/vars.h"
#include "test/test.h"

// Ashen Requiem: OPTION > LEVELS (src/ashen_scaling.c). No badges: the cap is 14. A land list built at 5-6.
// FIXED keeps 5-6; BADGES raises the list so its top sits at cap - 5 = 9; TEAM follows the party's strongest
// (held to the cap) minus 3, up or down; none of it applies in the postgame.

static void MakeList(struct WildPokemon *list)
{
    u32 i;
    for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
    {
        list[i].minLevel = 5;
        list[i].maxLevel = 6;
        list[i].species = SPECIES_POOCHYENA;
    }
}

static u32 Lowest(const struct WildPokemon *list, u32 *highest)
{
    u32 i, lo = 255, hi = 0;
    for (i = 0; i < 64; i++)
    {
        u32 lv = ChooseWildMonLevel(list, 0, WILD_AREA_LAND);
        lo = min(lo, lv);
        hi = max(hi, lv);
    }
    *highest = hi;
    return lo;
}

TEST("Ashen scaling: wild levels follow OPTION > LEVELS")
{
    struct WildPokemon list[NUM_LAND_MONS_ENCOUNTER_SLOTS];
    u32 lo, hi;

    MakeList(list);
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(MAP_SALTGATE_DOCKS);
    FlagClear(FLAG_IS_CHAMPION);
    ZeroPlayerPartyMons();

    VarSet(VAR_ASHEN_SETTINGS, 0);
    lo = Lowest(list, &hi);
    EXPECT_EQ(lo, 5);
    EXPECT_EQ(hi, 6);

    VarSet(VAR_ASHEN_SETTINGS, 1);
    lo = Lowest(list, &hi);
    EXPECT_EQ(lo, 8);
    EXPECT_EQ(hi, 9);

    CreateMon(&gPlayerParty[0], SPECIES_WOBBUFFET, 40, 0, OTID_STRUCT_PLAYER_ID);
    VarSet(VAR_ASHEN_SETTINGS, 2);
    lo = Lowest(list, &hi);
    EXPECT_EQ(lo, 10);
    EXPECT_EQ(hi, 11);

    FlagSet(FLAG_IS_CHAMPION);
    lo = Lowest(list, &hi);
    EXPECT_EQ(lo, 5);
    EXPECT_EQ(hi, 6);
    FlagClear(FLAG_IS_CHAMPION);
    VarSet(VAR_ASHEN_SETTINGS, 0);
}
