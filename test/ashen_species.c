#include "global.h"
#include "test/test.h"
// Ashen Requiem: the Mega / Gigantamax forms (gimmick_forms/) are battle-only copies, not kinds of their own
#define IS_BATTLE_FORM(sp) (gSpeciesInfo[sp].isMegaEvolution || gSpeciesInfo[sp].isGigantamax)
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
    u32 first = 0;

    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_CUSTOM_END; i++)
        if (!IS_BATTLE_FORM(i)) PARAMETRIZE_LABEL("ID:%d - %S", i, GetSpeciesName(i)) { species = i; }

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
    while (learnset[first].move != LEVEL_UP_MOVE_END && learnset[first].level == 0)
        first++; // an evolved form's list opens with the move it learns on evolving (level 0)
    EXPECT_NE(learnset[first].move, LEVEL_UP_MOVE_END);
    EXPECT_EQ(learnset[first].level, 1);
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
        if (!IS_BATTLE_FORM(i)) PARAMETRIZE_LABEL("ID:%d - %S", i, GetSpeciesName(i)) { species = i; }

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

// Fourteen of them grow up (the evolved forms were added after the first 24; ids and Pokedex numbers at the end).
u32 AshenNewcomersCount(void);
u32 AshenNewcomersTotal(void);

TEST("Ashen species: the fourteen that evolve do so by level, and an egg gives the first form")
{
    static const u16 sLines[][3] = {
        {SPECIES_BOLLERMIT, 24, SPECIES_CAPSTANCER},
        {SPECIES_VOLEMBER, 28, SPECIES_MARMOLDER},
        {SPECIES_STRAWISP, 34, SPECIES_STUBBLAZE},
        {SPECIES_TOPIARCHIN, 36, SPECIES_MAZEQUILL},
        {SPECIES_VITRELK, 38, SPECIES_VITRIARCH},
        {SPECIES_STOKROAK, 38, SPECIES_SMELTOAD},
        {SPECIES_SLAGAPACE, 40, SPECIES_FURNAPACE},
        {SPECIES_PAPYRE, 42, SPECIES_PYRIGAMI},
        {SPECIES_TREADILLO, 42, SPECIES_TREADNOUGHT},
        {SPECIES_BEACONCH, 46, SPECIES_PHAROPOD},
        {SPECIES_GASKEEL, 48, SPECIES_MORAYDUCT},
        {SPECIES_MOURNAVEN, 50, SPECIES_LAMENTALON},
        {SPECIES_EMBADGER, 50, SPECIES_CHARBROCK},
        {SPECIES_NOCTALLY, 50, SPECIES_CHALKULA},
    };
    u32 i, lines = 0;
    enum Species sp;

    for (i = 0; i < ARRAY_COUNT(sLines); i++)
    {
        const struct Evolution *evos = GetSpeciesEvolutions(sLines[i][0]);
        u32 method, level, target;      // copies: EXPECT_* can't take a bit-field

        EXPECT(evos != NULL);
        if (evos == NULL)
            continue;
        method = evos[0].method; level = evos[0].param; target = evos[0].targetSpecies;
        EXPECT_EQ(method, EVO_LEVEL);
        EXPECT_EQ(level, sLines[i][1]);
        EXPECT_EQ(target, sLines[i][2]);
        EXPECT_EQ(evos[1].method, EVOLUTIONS_END);                 // one way to evolve, one form to grow into
        EXPECT(GetSpeciesEvolutions(sLines[i][2]) == NULL);        // the grown form is the last stage
        EXPECT_EQ(GetEggSpecies(sLines[i][2]), sLines[i][0]);
        EXPECT_EQ(GetEggSpecies(sLines[i][0]), sLines[i][0]);
        // the grown form is the stronger one
        EXPECT_GT(GetSpeciesBaseStatTotal(sLines[i][2]), GetSpeciesBaseStatTotal(sLines[i][0]));
        // one family, one growth rate: a POKeMON keeps its Exp. when it evolves, so its level must not jump
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].growthRate, gSpeciesInfo[sLines[i][2]].growthRate);
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].genderRatio, gSpeciesInfo[sLines[i][2]].genderRatio);
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].types[0], gSpeciesInfo[sLines[i][2]].types[0]);
        EXPECT_EQ(gSpeciesInfo[sLines[i][0]].types[1], gSpeciesInfo[sLines[i][2]].types[1]);
        // the grown form's first move is the one it learns on evolving (level 0)
        EXPECT_EQ(GetSpeciesLevelUpLearnset(sLines[i][2])[0].level, 0);
    }
    // ... and nobody else among the Cinderhall species evolves
    for (sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_CUSTOM_END; sp++)
        if (!IS_BATTLE_FORM(sp)) lines += GetSpeciesEvolutions(sp) != NULL;
    EXPECT_EQ(lines, ARRAY_COUNT(sLines));
}

TEST("Ashen species: a first form is weaker and easier to catch than a Cinderhall species with no evolution")
{
    enum Species sp;

    for (sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_CUSTOM_END; sp++)
    {
        if (IS_BATTLE_FORM(sp))
            continue;
        if (GetSpeciesEvolutions(sp) != NULL)
        {
            EXPECT_LE(GetSpeciesBaseStatTotal(sp), 420);
            EXPECT_GE(gSpeciesInfo[sp].catchRate, 90);
            EXPECT_NE(gSpeciesInfo[sp].itemRare, ITEM_NONE);      // each first form may hold something worth a look
        }
        else
        {
            EXPECT_GE(GetSpeciesBaseStatTotal(sp), 470);          // a grown form or a single-stage species
            EXPECT_LE(GetSpeciesBaseStatTotal(sp), 540);
        }
    }
}

TEST("Ashen species: HAWSER's count takes a kind as caught in either form, and there are 31 kinds")
{
    memset(gSaveBlock1Ptr->dexSeen, 0, sizeof(gSaveBlock1Ptr->dexSeen));
    memset(gSaveBlock1Ptr->dexCaught, 0, sizeof(gSaveBlock1Ptr->dexCaught));
    memset(&gSaveBlock2Ptr->pokedex, 0, sizeof(gSaveBlock2Ptr->pokedex));
    EXPECT_EQ(AshenNewcomersTotal(), 31);      // 24 until WEIRGEON of the SPILLWAY, 25 until the BREEDERS' PRESERVE's six
    EXPECT_EQ(AshenNewcomersCount(), 0);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_CAPSTANCER), FLAG_SET_CAUGHT);   // the grown form alone
    EXPECT_EQ(AshenNewcomersCount(), 1);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_BOLLERMIT), FLAG_SET_CAUGHT);    // both forms: still one kind
    EXPECT_EQ(AshenNewcomersCount(), 1);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_SONANGLER), FLAG_SET_CAUGHT);
    EXPECT_EQ(AshenNewcomersCount(), 2);
    for (enum Species sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_CUSTOM_END; sp++)
        GetSetPokedexFlag(SpeciesToNationalPokedexNum(sp), FLAG_SET_CAUGHT);
    EXPECT_EQ(AshenNewcomersCount(), 31);
}
