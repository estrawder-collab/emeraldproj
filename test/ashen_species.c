#include "global.h"
#include "test/test.h"
#include "daycare.h"
#include "pokedex.h"
#include "pokemon.h"
#include "constants/cries.h"
#include "constants/moves.h"

// Ashen Requiem: the Cinderhall species (the custom range of include/constants/species.h).
// One run per species: everything the game looks up for a POKeMON has to be there, so a half-added species
// fails here and not on a player's screen. Run with: make check TESTS="Ashen species"
// (how to add one: docs/ashen_requiem/cinderhall_species.md).

TEST("Ashen species: every Cinderhall species has all of its data")
{
    enum Species species = SPECIES_NONE;
    const struct SpeciesInfo *info;
    const struct LevelUpMove *learnset;
    struct Pokemon mon;
    u32 natDexNum, cryId; // copies: EXPECT_* can't take a bit-field

    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_CUSTOM_END; i++)
        PARAMETRIZE_LABEL("ID:%d - %S", i, GetSpeciesName(i)) { species = i; }

    if (species == SPECIES_NONE)
        return; // no Cinderhall species in this build

    info = &gSpeciesInfo[species];
    natDexNum = info->natDexNum;
    cryId = info->cryId;
    EXPECT(IsSpeciesEnabled(species));

    // stats, types, abilities
    EXPECT_GT(info->baseHP, 0);
    EXPECT_NE(info->types[0], TYPE_NONE);
    EXPECT_NE(info->abilities[0], ABILITY_NONE);
    EXPECT_GT(info->catchRate, 0);

    // its own Pokedex number, after the engine's last one, and the number leads back to it
    EXPECT_GT(natDexNum, NATIONAL_DEX_PECHARUNT);
    EXPECT_LE(natDexNum, NATIONAL_DEX_COUNT);
    EXPECT_EQ(NationalPokedexNumToSpecies(natDexNum), species);
    EXPECT_EQ(SpeciesToNationalPokedexNum(species), natDexNum);

    // graphics and sound
    EXPECT(info->frontPic != NULL);
    EXPECT(info->backPic != NULL);
    EXPECT(info->palette != NULL);
    EXPECT(info->shinyPalette != NULL);
    EXPECT(info->iconSprite != NULL);
    EXPECT(info->footprint != NULL);
    EXPECT(info->overworldData.images != NULL); // followers and the wild POKeMON on the map
    EXPECT_NE(cryId, CRY_NONE);
    EXPECT_LT(cryId, CRY_COUNT);

    // moves: its own level-up list with a move at level 1, and a TM / tutor list
    learnset = GetSpeciesLevelUpLearnset(species);
    EXPECT(learnset != gSpeciesInfo[SPECIES_NONE].levelUpLearnset);
    EXPECT_NE(learnset[0].move, LEVEL_UP_MOVE_END);
    EXPECT_EQ(learnset[0].level, 1);
    EXPECT(GetSpeciesTeachableLearnset(species) != gSpeciesInfo[SPECIES_NONE].teachableLearnset);

    // one of any level knows at least one move once it is given its moves (CreateMon alone gives none)
    CreateMon(&mon, species, 1, 0x1234, OTID_STRUCT_PRESET(0));
    GiveMonInitialMoveset(&mon);
    EXPECT_NE(GetMonData(&mon, MON_DATA_MOVE1), MOVE_NONE);
    CreateMon(&mon, species, 100, 0x1234, OTID_STRUCT_PRESET(0));
    GiveMonInitialMoveset(&mon);
    EXPECT_NE(GetMonData(&mon, MON_DATA_MOVE1), MOVE_NONE);
    EXPECT_NE(GetMonData(&mon, MON_DATA_MOVE4), MOVE_NONE);
    EXPECT_EQ(GetMonData(&mon, MON_DATA_SPECIES), species);

    // its EGG is a Cinderhall species too (itself, or the first stage of its own line)
    EXPECT_GT(GetEggSpecies(species), SPECIES_CUSTOM_START);
    EXPECT_LT(GetEggSpecies(species), SPECIES_CUSTOM_END);
}

TEST("Ashen species: each one can be taught a TM (PROTECT) and nothing outside its list")
{
    enum Species species = SPECIES_NONE;

    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_CUSTOM_END; i++)
        PARAMETRIZE_LABEL("ID:%d - %S", i, GetSpeciesName(i)) { species = i; }

    if (species == SPECIES_NONE)
        return;

    // the party menu asks exactly this when a TM is used from the BAG (CanTeachMove, src/party_menu.c)
    EXPECT(CanLearnTeachableMove(species, MOVE_PROTECT));
    EXPECT(!CanLearnTeachableMove(species, MOVE_SKETCH));
}

TEST("Ashen species: no two Cinderhall species share a Pokedex number")
{
    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_CUSTOM_END; i++)
    {
        for (enum Species j = i + 1; j < SPECIES_CUSTOM_END; j++)
        {
            // forms of one species may share a number; different lines may not
            if (GetFormSpeciesId(i, 0) != GetFormSpeciesId(j, 0))
                EXPECT_NE(SpeciesToNationalPokedexNum(i), SpeciesToNationalPokedexNum(j));
        }
    }
}
