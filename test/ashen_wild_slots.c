#include "global.h"
#include "test/test.h"
#include "wild_encounter.h"
#include "constants/map_groups.h"
#include "constants/maps.h"

// Ashen Requiem: the land list's new row (slots 12-17, docs/ashen_requiem/cinderhall_species.md).
// Run with: make check TESTS="Ashen wild"

// the slot a roll gave before the new row existed (chances 20 20 10 10 10 10 5 5 4 4 1 1)
static u32 ClassicLandSlot(u32 roll)
{
    static const u8 sLimits[] = {20, 40, 50, 60, 70, 80, 85, 90, 94, 98, 99};
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sLimits); i++)
    {
        if (roll < sLimits[i])
            return i;
    }
    return ARRAY_COUNT(sLimits);
}

static const struct WildPokemonInfo *LandInfoOf(u32 mapGroup, u32 mapNum)
{
    u32 i, t;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup != mapGroup || gWildMonHeaders[i].mapNum != mapNum)
            continue;
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            if (gWildMonHeaders[i].encounterTypes[t].landMonsInfo != NULL)
                return gWildMonHeaders[i].encounterTypes[t].landMonsInfo;
        }
    }
    return NULL;
}

TEST("Ashen wild slots: a roll gives its classic slot or that slot's partner in the new row")
{
    u32 roll, slot, classic;

    for (roll = 0; roll < 100; roll++)
    {
        slot = AshenLandSlotFromRoll(roll);
        classic = ClassicLandSlot(roll);
        EXPECT_LT(slot, NUM_LAND_MONS_ENCOUNTER_SLOTS);
        if (slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS)
            EXPECT_EQ(slot, classic);
        else
            EXPECT_EQ(slot, classic + NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS);
    }
}

TEST("Ashen wild slots: the chances are 16 16 8 8 8 8 5 5 4 4 1 1 and 4 4 2 2 2 2")
{
    static const u8 sChances[NUM_LAND_MONS_ENCOUNTER_SLOTS] = {16, 16, 8, 8, 8, 8, 5, 5, 4, 4, 1, 1, 4, 4, 2, 2, 2, 2};
    u8 count[NUM_LAND_MONS_ENCOUNTER_SLOTS] = {0};
    u32 roll, slot;

    for (roll = 0; roll < 100; roll++)
        count[AshenLandSlotFromRoll(roll)]++;
    for (slot = 0; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
        EXPECT_EQ(count[slot], sChances[slot]);
}

// Every land table of the game, every roll: a slot of the new row that is a copy gives the POKeMON and the level
// range its classic slot gives, so a map with nothing in the new row spawns what it always did.
TEST("Ashen wild slots: tables with nothing in the new row give the same POKeMON and levels for every roll")
{
    u32 i, t, roll, slot, classic, tables = 0, withNewRow = 0;
    const struct WildPokemon *mons;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            bool32 hasNew = FALSE;

            if (gWildMonHeaders[i].encounterTypes[t].landMonsInfo == NULL)
                continue;
            mons = gWildMonHeaders[i].encounterTypes[t].landMonsInfo->wildPokemon;
            tables++;
            for (roll = 0; roll < 100; roll++)
            {
                slot = AshenLandSlotFromRoll(roll);
                classic = ClassicLandSlot(roll);
                if (slot != classic && !AshenIsLandSlotCopy(mons, slot))
                {
                    hasNew = TRUE; // a real entry in the new row: a species of its own, never an empty slot
                    EXPECT_NE(mons[slot].species, SPECIES_NONE);
                    continue;
                }
                EXPECT_EQ(mons[slot].species, mons[classic].species);
                EXPECT_EQ(mons[slot].minLevel, mons[classic].minLevel);
                EXPECT_EQ(mons[slot].maxLevel, mons[classic].maxLevel);
            }
            if (hasNew)
                withNewRow++;
        }
    }
    EXPECT_GT(tables, 50);          // this build has 114 land tables
    EXPECT_GE(withNewRow, 1);       // Hollow Road
    EXPECT_LT(withNewRow, tables);  // and it is not every table
}

TEST("Ashen wild slots: Hollow Road has Murkrow back and MOURNAVEN in the new row")
{
    const struct WildPokemonInfo *info = LandInfoOf(MAP_GROUP(MAP_HOLLOW_ROAD), MAP_NUM(MAP_HOLLOW_ROAD));
    u32 roll, crow = 0, murkrow = 0, slot;

    ASSUME(info != NULL);
    EXPECT_EQ(info->wildPokemon[5].species, SPECIES_MURKROW);
    EXPECT_EQ(info->wildPokemon[12].species, SPECIES_MOURNAVEN);
    EXPECT_EQ(info->wildPokemon[13].species, SPECIES_MOURNAVEN);
    for (slot = 0; slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
    {
        EXPECT_NE(info->wildPokemon[slot].species, SPECIES_MOURNAVEN); // it took nobody's place
        EXPECT(!AshenIsLandSlotCopy(info->wildPokemon, slot));
    }
    EXPECT(!AshenIsLandSlotCopy(info->wildPokemon, 12));
    EXPECT(!AshenIsLandSlotCopy(info->wildPokemon, 13));
    for (slot = 14; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
        EXPECT(AshenIsLandSlotCopy(info->wildPokemon, slot));
    for (roll = 0; roll < 100; roll++)
    {
        if (info->wildPokemon[AshenLandSlotFromRoll(roll)].species == SPECIES_MOURNAVEN)
            crow++;
        if (info->wildPokemon[AshenLandSlotFromRoll(roll)].species == SPECIES_MURKROW)
            murkrow++;
    }
    EXPECT_EQ(crow, 8);      // 4% + 4%, out of the two commonest kinds' share
    EXPECT_EQ(murkrow, 10);  // what it had before the crow came
}

TEST("Ashen wild slots: every Cinderhall species lives in a new row and took nobody's place")
{
    u32 species, i, t, slot, roll, homes, rolls;

    // Every species of ours is met somewhere, only ever in the new row: 8 times in a hundred as a list's first one
    // (places 12 and 13), 4 times in a hundred as its second, rarer one (places 14 and 15)
    for (species = SPECIES_CUSTOM_START + 1; species < SPECIES_CUSTOM_END; species++)
    {
        homes = 0;
        for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
        {
            for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
            {
                const struct WildPokemonInfo *info = gWildMonHeaders[i].encounterTypes[t].landMonsInfo;

                if (info == NULL)
                    continue;
                for (slot = 0; slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
                    EXPECT_NE(info->wildPokemon[slot].species, species);
                rolls = 0;
                for (roll = 0; roll < 100; roll++)
                {
                    if (info->wildPokemon[AshenLandSlotFromRoll(roll)].species == species)
                        rolls++;
                }
                if (rolls != 0)
                {
                    if (info->wildPokemon[12].species == species)
                    {
                        EXPECT_EQ(info->wildPokemon[13].species, species);
                        EXPECT_EQ(rolls, 8); // the list's first one: 4% + 4%
                    }
                    else
                    {
                        EXPECT_GT(info->wildPokemon[12].species, SPECIES_CUSTOM_START); // another of ours came first
                        EXPECT_EQ(info->wildPokemon[14].species, species);
                        EXPECT_EQ(info->wildPokemon[15].species, species);
                        EXPECT_EQ(rolls, 4); // the list's second one: 2% + 2%
                    }
                    homes++;
                }
            }
        }
        EXPECT_GE(homes, 1);
    }
}

TEST("Ashen wild slots: the Old Highway and Glassfields have a second, rarer Cinderhall species")
{
    static const struct { u16 mapGroup, mapNum, first, second; } sRoutes[] =
    {
        {MAP_GROUP(MAP_OLD_HIGHWAY), MAP_NUM(MAP_OLD_HIGHWAY), SPECIES_PAPYRE, SPECIES_TREADILLO},
        {MAP_GROUP(MAP_GLASSFIELDS), MAP_NUM(MAP_GLASSFIELDS), SPECIES_VITRELK, SPECIES_SLAGAPACE},
    };
    u32 r, roll, slot, first, second, classic[NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS];
    // what the classic twelve keep when places 12-15 are taken: the four commonest give up 4 4 2 2
    static const u8 sKept[NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS] = {16, 16, 8, 8, 10, 10, 5, 5, 4, 4, 1, 1};

    for (r = 0; r < ARRAY_COUNT(sRoutes); r++)
    {
        const struct WildPokemonInfo *info = LandInfoOf(sRoutes[r].mapGroup, sRoutes[r].mapNum);

        ASSUME(info != NULL);
        EXPECT_EQ(info->wildPokemon[12].species, sRoutes[r].first);
        EXPECT_EQ(info->wildPokemon[13].species, sRoutes[r].first);
        EXPECT_EQ(info->wildPokemon[14].species, sRoutes[r].second);
        EXPECT_EQ(info->wildPokemon[15].species, sRoutes[r].second);
        EXPECT(AshenIsLandSlotCopy(info->wildPokemon, 16));  // two places of the row are still free
        EXPECT(AshenIsLandSlotCopy(info->wildPokemon, 17));
        // for an ability that draws a type each species is one kind, not two
        EXPECT(!AshenIsLandSlotRepeat(info->wildPokemon, 12));
        EXPECT(AshenIsLandSlotRepeat(info->wildPokemon, 13));
        EXPECT(!AshenIsLandSlotRepeat(info->wildPokemon, 14));
        EXPECT(AshenIsLandSlotRepeat(info->wildPokemon, 15));
        first = second = 0;
        memset(classic, 0, sizeof(classic));
        for (roll = 0; roll < 100; roll++)
        {
            slot = AshenLandSlotFromRoll(roll);
            if (slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS)
                classic[slot]++;
            else if (info->wildPokemon[slot].species == sRoutes[r].first)
                first++;
            else if (info->wildPokemon[slot].species == sRoutes[r].second)
                second++;
            else
                classic[slot - NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS]++; // a free place of the row counts for its partner
        }
        EXPECT_EQ(first, 8);    // 4% + 4%
        EXPECT_EQ(second, 4);   // 2% + 2%
        for (slot = 0; slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
        {
            EXPECT_EQ(classic[slot], sKept[slot]);
            EXPECT_LT(info->wildPokemon[slot].species, SPECIES_CUSTOM_START); // nobody of the twelve was replaced
        }
    }
}

TEST("Ashen wild slots: a species with two places of the new row is one kind for a type-drawing ability")
{
    const struct WildPokemonInfo *info = LandInfoOf(MAP_GROUP(MAP_HOLLOW_ROAD), MAP_NUM(MAP_HOLLOW_ROAD));
    u32 i, t, slot;
    bool32 allCopies;

    ASSUME(info != NULL);
    EXPECT(!AshenIsLandSlotRepeat(info->wildPokemon, 12)); // MOURNAVEN's first place counts
    EXPECT(AshenIsLandSlotRepeat(info->wildPokemon, 13));  // its second place does not
    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            const struct WildPokemonInfo *land = gWildMonHeaders[i].encounterTypes[t].landMonsInfo;

            if (land == NULL)
                continue;
            // a classic place is never a repeat, whatever species the classic twelve share
            for (slot = 0; slot < NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
                EXPECT(!AshenIsLandSlotRepeat(land->wildPokemon, slot));
            // and a list with nothing in the new row (all copies) has no repeat either
            allCopies = TRUE;
            for (slot = NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
            {
                if (!AshenIsLandSlotCopy(land->wildPokemon, slot))
                    allCopies = FALSE;
            }
            if (allCopies)
            {
                for (slot = NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
                    EXPECT(!AshenIsLandSlotRepeat(land->wildPokemon, slot));
            }
        }
    }
}

TEST("Ashen wild slots: the Battle Pike and Pyramid tables are filled up with copies too")
{
    u32 i, t, slot;

    for (i = 0; gBattlePikeWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            if (gBattlePikeWildMonHeaders[i].encounterTypes[t].landMonsInfo == NULL)
                continue;
            for (slot = NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
                EXPECT(AshenIsLandSlotCopy(gBattlePikeWildMonHeaders[i].encounterTypes[t].landMonsInfo->wildPokemon, slot));
        }
    }
    for (i = 0; gBattlePyramidWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            if (gBattlePyramidWildMonHeaders[i].encounterTypes[t].landMonsInfo == NULL)
                continue;
            for (slot = NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS; slot < NUM_LAND_MONS_ENCOUNTER_SLOTS; slot++)
                EXPECT(AshenIsLandSlotCopy(gBattlePyramidWildMonHeaders[i].encounterTypes[t].landMonsInfo->wildPokemon, slot));
        }
    }
}
