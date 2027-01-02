#include "global.h"
#include "test/test.h"
#include "daycare.h"
#include "wild_encounter.h"
#include "constants/map_groups.h"
#include "constants/maps.h"

// Ashen Requiem: the land list's new row (slots 12-17) and the water list's two new places (slots 5 and 6),
// docs/ashen_requiem/cinderhall_species.md.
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

    // Every species of ours is met somewhere, only ever in new places. On land: 8 times in a hundred as a list's first
    // one (places 12 and 13), 4 times in a hundred as its second, rarer one (places 14 and 15). In the water: the two
    // new places of a water list (5 and 6), 8 times in a hundred.
    for (species = SPECIES_CUSTOM_START + 1; species < SPECIES_ASHEN_ORIGINALS_END; species++)
    {
        if (gSpeciesInfo[species].isMegaEvolution || gSpeciesInfo[species].isGigantamax)
            continue;       // battle forms (gimmick_forms/) live nowhere
        homes = 0;
        for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
        {
            for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
            {
                const struct WildPokemonInfo *info = gWildMonHeaders[i].encounterTypes[t].landMonsInfo;
                const struct WildPokemonInfo *water = gWildMonHeaders[i].encounterTypes[t].waterMonsInfo;

                if (info != NULL)
                {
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
                if (water != NULL)
                {
                    for (slot = 0; slot < NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
                        EXPECT_NE(water->wildPokemon[slot].species, species);
                    rolls = 0;
                    for (roll = 0; roll < 100; roll++)
                    {
                        if (water->wildPokemon[AshenWaterSlotFromRoll(roll)].species == species)
                            rolls++;
                    }
                    if (rolls != 0)
                    {
                        EXPECT_EQ(water->wildPokemon[5].species, species);
                        EXPECT_EQ(water->wildPokemon[6].species, species);
                        EXPECT_EQ(rolls, 8); // 4% + 4%
                        homes++;
                    }
                }
                // and never in a fishing, Rock Smash or hidden list
                if (gWildMonHeaders[i].encounterTypes[t].rockSmashMonsInfo != NULL)
                {
                    for (slot = 0; slot < NUM_ROCK_SMASH_MONS_ENCOUNTER_SLOTS; slot++)
                        EXPECT_NE(gWildMonHeaders[i].encounterTypes[t].rockSmashMonsInfo->wildPokemon[slot].species, species);
                }
                if (gWildMonHeaders[i].encounterTypes[t].fishingMonsInfo != NULL)
                {
                    for (slot = 0; slot < NUM_FISHING_MONS_ENCOUNTER_SLOTS; slot++)
                        EXPECT_NE(gWildMonHeaders[i].encounterTypes[t].fishingMonsInfo->wildPokemon[slot].species, species);
                }
            }
        }
        // a first form is met somewhere; a grown form (CAPSTANCER, DERRICLAW, ...) is only ever raised from its first
        // form, so it has no place in any list. The four late species that got a first form of their own (Jan 2027)
        // keep their old homes: FERROCUR, PURRVEIL, OHMERON and SCARABLOOM are met both ways.
        if (GetEggSpecies(species) == species || species == SPECIES_FERROCUR || species == SPECIES_PURRVEIL
         || species == SPECIES_OHMERON || species == SPECIES_SCARABLOOM)
            EXPECT_GE(homes, 1);
        else
            EXPECT_EQ(homes, 0);
    }
}

TEST("Ashen wild slots: eight routes have a second, rarer Cinderhall species")
{
    static const struct { u16 mapGroup, mapNum, first, second; } sRoutes[] =
    {
        {MAP_GROUP(MAP_OLD_HIGHWAY), MAP_NUM(MAP_OLD_HIGHWAY), SPECIES_PAPYRE, SPECIES_TREADILLO},
        {MAP_GROUP(MAP_GLASSFIELDS), MAP_NUM(MAP_GLASSFIELDS), SPECIES_VITRELK, SPECIES_SLAGAPACE},
        {MAP_GROUP(MAP_WITHERED_WALK), MAP_NUM(MAP_WITHERED_WALK), SPECIES_STRAWISP, SPECIES_TOPIARCHIN},
        {MAP_GROUP(MAP_SPIRE_ROAD), MAP_NUM(MAP_SPIRE_ROAD), SPECIES_PURRVEIL, SPECIES_SCARABLOOM},
        // the first forms of four late species (Jan 2027)
        {MAP_GROUP(MAP_SALTGATE_DOCKS), MAP_NUM(MAP_SALTGATE_DOCKS), SPECIES_BOLLERMIT, SPECIES_SHUTTABBY},
        {MAP_GROUP(MAP_OLD_RAIL_BRIDGE), MAP_NUM(MAP_OLD_RAIL_BRIDGE), SPECIES_VOLEMBER, SPECIES_RIVETPUP},
        {MAP_GROUP(MAP_FLOODGATE_ROAD), MAP_NUM(MAP_FLOODGATE_ROAD), SPECIES_BEACONCH, SPECIES_FUSELING},
        {MAP_GROUP(MAP_HOLLOW_WOOD), MAP_NUM(MAP_HOLLOW_WOOD), SPECIES_EMBADGER, SPECIES_JARVA},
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
            EXPECT(info->wildPokemon[slot].species < SPECIES_CUSTOM_START || info->wildPokemon[slot].species >= SPECIES_ASHEN_ORIGINALS_END); // no original took one of the twelve (a regional form may, gen_night_wild.py FORMS)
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

// ---- the water list's two new places (slots 5 and 6)

// the slot a roll gave before the new places existed (chances 60 30 5 4 1)
static u32 ClassicWaterSlot(u32 roll)
{
    static const u8 sLimits[] = {60, 90, 95, 99};
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sLimits); i++)
    {
        if (roll < sLimits[i])
            return i;
    }
    return ARRAY_COUNT(sLimits);
}

static const struct WildPokemonInfo *WaterInfoOf(u32 mapGroup, u32 mapNum)
{
    u32 i, t;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup != mapGroup || gWildMonHeaders[i].mapNum != mapNum)
            continue;
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            if (gWildMonHeaders[i].encounterTypes[t].waterMonsInfo != NULL)
                return gWildMonHeaders[i].encounterTypes[t].waterMonsInfo;
        }
    }
    return NULL;
}

TEST("Ashen wild slots: a water roll gives its classic slot or that slot's partner, with chances 56 26 5 4 1 and 4 4")
{
    static const u8 sChances[NUM_WATER_MONS_ENCOUNTER_SLOTS] = {56, 26, 5, 4, 1, 4, 4};
    u8 count[NUM_WATER_MONS_ENCOUNTER_SLOTS] = {0};
    u32 roll, slot, classic;

    for (roll = 0; roll < 100; roll++)
    {
        slot = AshenWaterSlotFromRoll(roll);
        classic = ClassicWaterSlot(roll);
        EXPECT_LT(slot, NUM_WATER_MONS_ENCOUNTER_SLOTS);
        if (slot < NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS)
            EXPECT_EQ(slot, classic);
        else
            EXPECT_EQ(slot, classic + NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS); // 5 only out of slot 0's rolls, 6 out of slot 1's
        count[slot]++;
    }
    for (slot = 0; slot < NUM_WATER_MONS_ENCOUNTER_SLOTS; slot++)
        EXPECT_EQ(count[slot], sChances[slot]);
}

// Every water table of the game, every roll: a new place that is a copy gives the POKeMON and the level range its
// classic place gives, so water with nothing in the new places holds what it always did.
TEST("Ashen wild slots: water tables with nothing in the new places give the same POKeMON and levels for every roll")
{
    u32 i, t, roll, slot, classic, tables = 0, withNew = 0;
    const struct WildPokemon *mons;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
        {
            bool32 hasNew = FALSE;

            if (gWildMonHeaders[i].encounterTypes[t].waterMonsInfo == NULL)
                continue;
            mons = gWildMonHeaders[i].encounterTypes[t].waterMonsInfo->wildPokemon;
            tables++;
            for (slot = 0; slot < NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
            {
                EXPECT(!AshenIsWaterSlotCopy(mons, slot));
                EXPECT(!AshenIsWaterSlotRepeat(mons, slot)); // a classic place is never a repeat
            }
            for (roll = 0; roll < 100; roll++)
            {
                slot = AshenWaterSlotFromRoll(roll);
                classic = ClassicWaterSlot(roll);
                if (slot != classic && !AshenIsWaterSlotCopy(mons, slot))
                {
                    hasNew = TRUE; // a real entry in a new place: a species of its own, never an empty slot
                    EXPECT_NE(mons[slot].species, SPECIES_NONE);
                    continue;
                }
                EXPECT_EQ(mons[slot].species, mons[classic].species);
                EXPECT_EQ(mons[slot].minLevel, mons[classic].minLevel);
                EXPECT_EQ(mons[slot].maxLevel, mons[classic].maxLevel);
            }
            if (hasNew)
                withNew++;
            else
            {
                EXPECT(!AshenIsWaterSlotRepeat(mons, 5)); // all copies: nothing counts twice
                EXPECT(!AshenIsWaterSlotRepeat(mons, 6));
            }
        }
    }
    EXPECT_GT(tables, 20);          // every sea route, pond and cave pool of the game
    EXPECT_GE(withNew, 4);          // Floodgate Road, Halcyon Bay, its seabed, the Sunken Intake
    EXPECT_LT(withNew, tables);
}

TEST("Ashen wild slots: GASKEEL, NETTLEBUOY, SONANGLER and WEIRGEON live in the new water places and took nobody's place")
{
    static const struct { u16 mapGroup, mapNum, species; } sWaters[] =
    {
        {MAP_GROUP(MAP_FLOODGATE_ROAD), MAP_NUM(MAP_FLOODGATE_ROAD), SPECIES_GASKEEL},
        {MAP_GROUP(MAP_HALCYON_BAY), MAP_NUM(MAP_HALCYON_BAY), SPECIES_NETTLEBUOY},
        {MAP_GROUP(MAP_HALCYON_BAY_UNDERWATER), MAP_NUM(MAP_HALCYON_BAY_UNDERWATER), SPECIES_SONANGLER},
        {MAP_GROUP(MAP_SUNKEN_INTAKE), MAP_NUM(MAP_SUNKEN_INTAKE), SPECIES_SONANGLER},
        {MAP_GROUP(MAP_SPILLWAY), MAP_NUM(MAP_SPILLWAY), SPECIES_WEIRGEON},
    };
    static const u8 sKept[NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS] = {56, 26, 5, 4, 1}; // the two commonest gave 4 each
    u32 w, roll, slot, ours, classic[NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS];

    for (w = 0; w < ARRAY_COUNT(sWaters); w++)
    {
        const struct WildPokemonInfo *info = WaterInfoOf(sWaters[w].mapGroup, sWaters[w].mapNum);

        ASSUME(info != NULL);
        EXPECT_EQ(info->wildPokemon[5].species, sWaters[w].species);
        EXPECT_EQ(info->wildPokemon[6].species, sWaters[w].species);
        EXPECT(!AshenIsWaterSlotCopy(info->wildPokemon, 5));
        EXPECT(!AshenIsWaterSlotCopy(info->wildPokemon, 6));
        // for an ability that draws a type it is one kind, not two
        EXPECT(!AshenIsWaterSlotRepeat(info->wildPokemon, 5));
        EXPECT(AshenIsWaterSlotRepeat(info->wildPokemon, 6));
        ours = 0;
        memset(classic, 0, sizeof(classic));
        for (roll = 0; roll < 100; roll++)
        {
            slot = AshenWaterSlotFromRoll(roll);
            if (slot < NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS)
                classic[slot]++;
            else if (info->wildPokemon[slot].species == sWaters[w].species)
                ours++;
        }
        EXPECT_EQ(ours, 8);     // 4% + 4%
        for (slot = 0; slot < NUM_WATER_MONS_CLASSIC_ENCOUNTER_SLOTS; slot++)
        {
            EXPECT_EQ(classic[slot], sKept[slot]);
            EXPECT(info->wildPokemon[slot].species < SPECIES_CUSTOM_START || info->wildPokemon[slot].species >= SPECIES_ASHEN_ORIGINALS_END); // no original took one of the five (a regional form may)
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

// Ashen Requiem: night lists (tools/ashen/gen_night_wild.py). The day list is the TIME_MORNING fallback.
TEST("Ashen wild night: night lists keep the day's Cinderhall places and the Return species")
{
    u32 i, s, nights = 0;

    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        const struct WildPokemonInfo *day = gWildMonHeaders[i].encounterTypes[OW_TIME_OF_DAY_FALLBACK].landMonsInfo;
        const struct WildPokemonInfo *night = gWildMonHeaders[i].encounterTypes[TIME_NIGHT].landMonsInfo;
        u32 changed = 0;
        if (day == NULL || night == NULL || day == night)
            continue;
        nights++;
        for (s = 0; s < NUM_LAND_MONS_ENCOUNTER_SLOTS; s++)
        {
            u16 d = day->wildPokemon[s].species;
            u16 n = night->wildPokemon[s].species;
            // first stages on late maps have their own levels (gen_night_wild.py FORM_LEVELS)
            if (d != SPECIES_CUBONE_CINDERHALL && d != SPECIES_PARAS_CINDERHALL
             && n != SPECIES_CUBONE_CINDERHALL && n != SPECIES_PARAS_CINDERHALL)
            {
                EXPECT_EQ(night->wildPokemon[s].minLevel, day->wildPokemon[s].minLevel);
                EXPECT_EQ(night->wildPokemon[s].maxLevel, day->wildPokemon[s].maxLevel);
            }
            // a new-row place that only copies its classic partner follows that partner's night species
            if (s >= NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS && d == day->wildPokemon[s - NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS].species)
                EXPECT_EQ(night->wildPokemon[s].species, night->wildPokemon[s - NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS].species);
            else if (s >= NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS || d == SPECIES_BUDEW || d == SPECIES_CACNEA || d == SPECIES_NATU
             || d == SPECIES_SHINX || d == SPECIES_SWABLU || d == SPECIES_PHANTUMP)
                EXPECT_EQ(night->wildPokemon[s].species, d);
            else if (night->wildPokemon[s].species != d)
                changed++;
        }
        EXPECT_GT(changed, 0);
    }
    EXPECT_EQ(nights, 17);  // nine routes of night species + eight more with the Cinderhall forms' night rates
}
