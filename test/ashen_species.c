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

    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_ASHEN_ORIGINALS_END; i++)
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
    EXPECT_LT(GetEggSpecies(species), SPECIES_ASHEN_ORIGINALS_END);
}

TEST("Ashen species: each one can be taught a TM (PROTECT) and nothing outside its list")
{
    enum Species species = SPECIES_NONE;

    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_ASHEN_ORIGINALS_END; i++)
        if (!IS_BATTLE_FORM(i)) PARAMETRIZE_LABEL("ID:%d - %S", i, GetSpeciesName(i)) { species = i; }

    if (species == SPECIES_NONE)
        return;

    // the party menu asks exactly this when a TM is used from the BAG (CanTeachMove, src/party_menu.c)
    EXPECT(CanLearnTeachableMove(species, MOVE_PROTECT));
    EXPECT(!CanLearnTeachableMove(species, MOVE_SKETCH));
}

TEST("Ashen species: no two Cinderhall species share a Pokedex number")
{
    for (enum Species i = SPECIES_CUSTOM_START + 1; i < SPECIES_ASHEN_ORIGINALS_END; i++)
    {
        for (enum Species j = i + 1; j < SPECIES_ASHEN_ORIGINALS_END; j++)
        {
            // forms of one species may share a number; different lines may not
            if (GetFormSpeciesId(i, 0) != GetFormSpeciesId(j, 0))
                EXPECT_NE(SpeciesToNationalPokedexNum(i), SpeciesToNationalPokedexNum(j));
        }
    }
}

// Twenty-two lines of growth: the fourteen two-form families, the four that grow a third form (Jan 2027) and the
// four late species that got a first form of their own (ids and Pokedex numbers at the end).
u32 AshenNewcomersCount(void);
u32 AshenNewcomersTotal(void);

static const u16 sAshenLines[][3] = {
    {SPECIES_BOLLERMIT, 20, SPECIES_CAPSTANCER},
    {SPECIES_CAPSTANCER, 38, SPECIES_DERRICLAW},
    {SPECIES_VOLEMBER, 22, SPECIES_MARMOLDER},
    {SPECIES_MARMOLDER, 40, SPECIES_KILNCHUCK},
    {SPECIES_STRAWISP, 26, SPECIES_STUBBLAZE},
    {SPECIES_STUBBLAZE, 44, SPECIES_WICKERVIX},
    {SPECIES_TOPIARCHIN, 28, SPECIES_MAZEQUILL},
    {SPECIES_MAZEQUILL, 46, SPECIES_LABYRINTHORN},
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
    {SPECIES_RIVETPUP, 36, SPECIES_FERROCUR},
    {SPECIES_SHUTTABBY, 30, SPECIES_PURRVEIL},
    {SPECIES_FUSELING, 46, SPECIES_OHMERON},
    {SPECIES_JARVA, 50, SPECIES_SCARABLOOM},
};

static bool32 AshenIsGrownForm(enum Species sp)
{
    for (u32 i = 0; i < ARRAY_COUNT(sAshenLines); i++)
        if (sAshenLines[i][2] == sp) return TRUE;
    return FALSE;
}

static enum Species AshenFirstForm(enum Species sp)
{
    for (u32 i = 0; i < ARRAY_COUNT(sAshenLines); i++)
        if (sAshenLines[i][2] == sp) return AshenFirstForm(sAshenLines[i][0]);
    return sp;
}

TEST("Ashen species: the lines that evolve do so by level, and an egg gives the first form")
{
    u32 i, lines = 0;
    enum Species sp;

    for (i = 0; i < ARRAY_COUNT(sAshenLines); i++)
    {
        const struct Evolution *evos = GetSpeciesEvolutions(sAshenLines[i][0]);
        u32 method, level, target;      // copies: EXPECT_* can't take a bit-field
        enum Species from = sAshenLines[i][0], to = sAshenLines[i][2];

        EXPECT(evos != NULL);
        if (evos == NULL)
            continue;
        method = evos[0].method; level = evos[0].param; target = evos[0].targetSpecies;
        EXPECT_EQ(method, EVO_LEVEL);
        EXPECT_EQ(level, sAshenLines[i][1]);
        EXPECT_EQ(target, to);
        EXPECT_EQ(evos[1].method, EVOLUTIONS_END);                 // one way to evolve, one form to grow into
        EXPECT_EQ(GetEggSpecies(to), AshenFirstForm(to));
        EXPECT_EQ(GetEggSpecies(from), AshenFirstForm(from));
        // the grown form is the stronger one
        EXPECT_GT(GetSpeciesBaseStatTotal(to), GetSpeciesBaseStatTotal(from));
        // one family, one growth rate: a POKeMON keeps its Exp. when it evolves, so its level must not jump
        EXPECT_EQ(gSpeciesInfo[from].growthRate, gSpeciesInfo[to].growthRate);
        EXPECT_EQ(gSpeciesInfo[from].genderRatio, gSpeciesInfo[to].genderRatio);
        EXPECT_EQ(gSpeciesInfo[from].types[0], gSpeciesInfo[to].types[0]);
        EXPECT_EQ(gSpeciesInfo[from].types[1], gSpeciesInfo[to].types[1]);
    }
    // ... and nobody else among the Cinderhall species evolves
    for (sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_ASHEN_ORIGINALS_END; sp++)
        if (!IS_BATTLE_FORM(sp)) lines += GetSpeciesEvolutions(sp) != NULL;
    EXPECT_EQ(lines, ARRAY_COUNT(sAshenLines));
}

TEST("Ashen species: first forms are weak and easy to catch, middle forms between, the rest 470-540")
{
    enum Species sp;

    for (sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_ASHEN_ORIGINALS_END; sp++)
    {
        if (IS_BATTLE_FORM(sp))
            continue;
        if (GetSpeciesEvolutions(sp) != NULL && !AshenIsGrownForm(sp))
        {
            EXPECT_LE(GetSpeciesBaseStatTotal(sp), 420);             // a first form
            EXPECT_GE(gSpeciesInfo[sp].catchRate, 90);
            EXPECT_NE(gSpeciesInfo[sp].itemRare, ITEM_NONE);      // each first form may hold something worth a look
        }
        else if (GetSpeciesEvolutions(sp) != NULL)
        {
            EXPECT_GE(GetSpeciesBaseStatTotal(sp), 430);             // a middle form of a three-form line
            EXPECT_LE(GetSpeciesBaseStatTotal(sp), 469);
            EXPECT_GE(gSpeciesInfo[sp].catchRate, 60);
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
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_DERRICLAW), FLAG_SET_CAUGHT);    // the last form alone
    EXPECT_EQ(AshenNewcomersCount(), 1);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_BOLLERMIT), FLAG_SET_CAUGHT);    // both forms: still one kind
    EXPECT_EQ(AshenNewcomersCount(), 1);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_SONANGLER), FLAG_SET_CAUGHT);
    EXPECT_EQ(AshenNewcomersCount(), 2);
    for (enum Species sp = SPECIES_CUSTOM_START + 1; sp < SPECIES_ASHEN_ORIGINALS_END; sp++)
        GetSetPokedexFlag(SpeciesToNationalPokedexNum(sp), FLAG_SET_CAUGHT);
    EXPECT_EQ(AshenNewcomersCount(), 31);
}
