#include "global.h"
#include "battle_message.h"
#include "dexnav.h"
#include "hall_of_fame.h"
#include "malloc.h"
#include "pokedex.h"
#include "pokemon.h"
#include "string_util.h"
#include "strings.h"
#include "constants/species.h"
#include "test/test.h"

// Ashen Requiem: the save layout rules (docs/ashen_requiem/save_layout.md). The sizes and offsets themselves are
// checked when the game is built (src/save.c); these tests check where the Pokedex flags and DexNav search levels
// of old and new species are actually read and written.

static void ClearDexData(void)
{
    memset(gSaveBlock1Ptr->dexSeen, 0, sizeof(gSaveBlock1Ptr->dexSeen));
    memset(gSaveBlock1Ptr->dexCaught, 0, sizeof(gSaveBlock1Ptr->dexCaught));
    memset(&gSaveBlock2Ptr->pokedex, 0, sizeof(gSaveBlock2Ptr->pokedex));
    memset(gSaveBlock3Ptr, 0, sizeof(*gSaveBlock3Ptr));
}

struct Snapshot
{
    struct SaveBlock1 *sb1;
    struct SaveBlock2 *sb2;
    struct SaveBlock3 *sb3;
};

static void TakeSnapshot(struct Snapshot *snap)
{
    snap->sb1 = Alloc(sizeof(struct SaveBlock1));
    snap->sb2 = Alloc(sizeof(struct SaveBlock2));
    snap->sb3 = Alloc(sizeof(struct SaveBlock3));
    memcpy(snap->sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1));
    memcpy(snap->sb2, gSaveBlock2Ptr, sizeof(struct SaveBlock2));
    memcpy(snap->sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3));
}

static void FreeSnapshot(struct Snapshot *snap)
{
    Free(snap->sb1);
    Free(snap->sb2);
    Free(snap->sb3);
}

TEST("Ashen save: Pokedex numbers 1-1032 keep their flags where Build 46 has them")
{
    u32 i;

    ClearDexData();
    GetSetPokedexFlag(1, FLAG_SET_SEEN);
    GetSetPokedexFlag(NATIONAL_DEX_PECHARUNT, FLAG_SET_CAUGHT); // 1025, the last number of Build 46
    GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS, FLAG_SET_SEEN); // 1032, the last number the old arrays hold
    EXPECT_EQ(gSaveBlock1Ptr->dexSeen[0], 0x01);
    EXPECT_EQ(gSaveBlock1Ptr->dexCaught[128], 0x01);
    EXPECT_EQ(gSaveBlock1Ptr->dexSeen[128], 0x80);
    EXPECT(GetSetPokedexFlag(1, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(1, FLAG_GET_CAUGHT));
    EXPECT(GetSetPokedexFlag(NATIONAL_DEX_PECHARUNT, FLAG_GET_CAUGHT));
    EXPECT(!GetSetPokedexFlag(NATIONAL_DEX_PECHARUNT, FLAG_GET_SEEN));
    EXPECT(GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(2, FLAG_GET_SEEN));
    for (i = 0; i < ASHEN_EXTRA_DEX_FLAG_BYTES; i++)
    {
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[i], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[i], 0);
    }
}

TEST("Ashen save: Pokedex numbers above 1032 use SaveBlock2's spare bytes and move nothing else")
{
    struct Snapshot snap;

    ClearDexData();
    TakeSnapshot(&snap);
    GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 1, FLAG_SET_SEEN);    // 1033, the first number outside the old arrays
    GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 8, FLAG_SET_CAUGHT);  // 1040
    GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY, FLAG_SET_CAUGHT);     // 1128, the last number there is room for
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0x01);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], 0x80);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[ASHEN_EXTRA_DEX_FLAG_BYTES - 1], 0x80);
    EXPECT(GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 1, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 1, FLAG_GET_CAUGHT));
    EXPECT(GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 8, FLAG_GET_CAUGHT));
    EXPECT(!GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 2, FLAG_GET_SEEN));
    EXPECT(GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY, FLAG_GET_CAUGHT));
    // SaveBlock1 and SaveBlock3 are untouched; in SaveBlock2 only the two new flag arrays changed
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    memcpy(snap.sb2->pokedex.ashenDexSeen, gSaveBlock2Ptr->pokedex.ashenDexSeen, sizeof(snap.sb2->pokedex.ashenDexSeen));
    memcpy(snap.sb2->pokedex.ashenDexCaught, gSaveBlock2Ptr->pokedex.ashenDexCaught, sizeof(snap.sb2->pokedex.ashenDexCaught));
    EXPECT(memcmp(snap.sb2, gSaveBlock2Ptr, sizeof(struct SaveBlock2)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: OHMERON and VOLEMBER, the first species past number 1032, keep their flags in SaveBlock2")
{
    struct Snapshot snap;
    u32 ohmeron = SpeciesToNationalPokedexNum(SPECIES_OHMERON), volember = SpeciesToNationalPokedexNum(SPECIES_VOLEMBER);

    EXPECT_EQ(SpeciesToNationalPokedexNum(SPECIES_VITRELK), ASHEN_LEGACY_DEX_NUMBERS);     // 1032: the last one in SaveBlock1
    EXPECT_EQ(ohmeron, ASHEN_LEGACY_DEX_NUMBERS + 1);
    EXPECT_EQ(volember, ASHEN_LEGACY_DEX_NUMBERS + 2);
    ClearDexData();
    TakeSnapshot(&snap);
    GetSetPokedexFlag(ohmeron, FLAG_SET_SEEN);
    GetSetPokedexFlag(volember, FLAG_SET_SEEN);
    GetSetPokedexFlag(volember, FLAG_SET_CAUGHT);
    // these two bits are in players' saves from now on: bit 0 = OHMERON, bit 1 = VOLEMBER
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0x03);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], 0x02);
    EXPECT(GetSetPokedexFlag(ohmeron, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(ohmeron, FLAG_GET_CAUGHT));
    EXPECT(GetSetPokedexFlag(volember, FLAG_GET_CAUGHT));
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_SEEN), 2);
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 1);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: BOLLERMIT, STOKROAK, NOCTALLY and NEWTRON take the next four extra flags")
{
    static const u16 sSpecies[] = {SPECIES_BOLLERMIT, SPECIES_STOKROAK, SPECIES_NOCTALLY, SPECIES_NEWTRON};
    static const u8 sBitsSoFar[] = {0x04, 0x0C, 0x1C, 0x3C};  // bit 2 = BOLLERMIT ... bit 5 = NEWTRON
    struct Snapshot snap;
    u32 i;

    ClearDexData();
    TakeSnapshot(&snap);
    for (i = 0; i < ARRAY_COUNT(sSpecies); i++)
    {
        u32 number = SpeciesToNationalPokedexNum(sSpecies[i]);

        EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 3 + i);    // 1035-1038
        GetSetPokedexFlag(number, FLAG_SET_SEEN);
        GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
        // these bits are in players' saves from now on
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], sBitsSoFar[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], sBitsSoFar[i]);
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    }
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 4);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: TREADILLO, KLAXOWL, SLAGAPACE and FERROCUR take the next four extra flags, into the second byte")
{
    static const u16 sSpecies[] = {SPECIES_TREADILLO, SPECIES_KLAXOWL, SPECIES_SLAGAPACE, SPECIES_FERROCUR};
    static const u8 sByte0[] = {0x40, 0xC0, 0xC0, 0xC0};  // bit 6 = TREADILLO, bit 7 = KLAXOWL
    static const u8 sByte1[] = {0x00, 0x00, 0x01, 0x03};  // bit 0 of the second byte = SLAGAPACE, bit 1 = FERROCUR
    struct Snapshot snap;
    u32 i;

    ClearDexData();
    TakeSnapshot(&snap);
    for (i = 0; i < ARRAY_COUNT(sSpecies); i++)
    {
        u32 number = SpeciesToNationalPokedexNum(sSpecies[i]);

        EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 7 + i);    // 1039-1042
        GetSetPokedexFlag(number, FLAG_SET_SEEN);
        GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
        // these bits are in players' saves from now on
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], sByte0[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[1], sByte1[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], sByte0[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[1], sByte1[i]);
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_SEEN));
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    }
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 4);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: the seven of the fifth round take the next seven extra flags, into the third byte")
{
    static const u16 sSpecies[] = {SPECIES_HEARTHULK, SPECIES_TOPIARCHIN, SPECIES_SCARABLOOM, SPECIES_REDACRANE,
                                   SPECIES_GASKEEL, SPECIES_NETTLEBUOY, SPECIES_SONANGLER};
    static const u8 sByte1[] = {0x04, 0x0C, 0x1C, 0x3C, 0x7C, 0xFC, 0xFC};  // bits 2-7 of the second byte
    static const u8 sByte2[] = {0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x01};  // bit 0 of the third byte = SONANGLER
    struct Snapshot snap;
    u32 i;

    ClearDexData();
    TakeSnapshot(&snap);
    for (i = 0; i < ARRAY_COUNT(sSpecies); i++)
    {
        u32 number = SpeciesToNationalPokedexNum(sSpecies[i]);

        EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 11 + i);    // 1043-1049
        GetSetPokedexFlag(number, FLAG_SET_SEEN);
        GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
        // these bits are in players' saves from now on
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[1], sByte1[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[2], sByte2[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[1], sByte1[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[2], sByte2[i]);
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_SEEN));
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    }
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 7);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: the four evolved forms take the next four extra flags of the third byte")
{
    static const u16 sSpecies[] = {SPECIES_CAPSTANCER, SPECIES_MARMOLDER, SPECIES_STUBBLAZE, SPECIES_MAZEQUILL};
    static const u8 sByte2[] = {0x02, 0x06, 0x0E, 0x1E};    // bits 1-4 of the third byte (bit 0 is SONANGLER's)
    struct Snapshot snap;
    u32 i;

    ClearDexData();
    TakeSnapshot(&snap);
    for (i = 0; i < ARRAY_COUNT(sSpecies); i++)
    {
        u32 number = SpeciesToNationalPokedexNum(sSpecies[i]);

        EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 18 + i);    // 1050-1053
        GetSetPokedexFlag(number, FLAG_SET_SEEN);
        GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
        // these bits are in players' saves from now on
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[1], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[2], sByte2[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[1], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[2], sByte2[i]);
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_SEEN));
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    }
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 4);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: the ten evolved forms of the second round take the next ten extra flags, into the fourth byte")
{
    static const u16 sSpecies[] = {SPECIES_VITRIARCH, SPECIES_FURNAPACE, SPECIES_SMELTOAD, SPECIES_PYRIGAMI, SPECIES_TREADNOUGHT,
                                   SPECIES_PHAROPOD, SPECIES_MORAYDUCT, SPECIES_LAMENTALON, SPECIES_CHARBROCK, SPECIES_CHALKULA};
    static const u8 sByte2[] = {0x20, 0x60, 0xE0, 0xE0, 0xE0, 0xE0, 0xE0, 0xE0, 0xE0, 0xE0};    // bits 5-7 of the third byte
    static const u8 sByte3[] = {0x00, 0x00, 0x00, 0x01, 0x03, 0x07, 0x0F, 0x1F, 0x3F, 0x7F};    // bits 0-6 of the fourth byte
    struct Snapshot snap;
    u32 i;

    ClearDexData();
    TakeSnapshot(&snap);
    for (i = 0; i < ARRAY_COUNT(sSpecies); i++)
    {
        u32 number = SpeciesToNationalPokedexNum(sSpecies[i]);

        EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 22 + i);    // 1054-1063
        GetSetPokedexFlag(number, FLAG_SET_SEEN);
        GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
        // these bits are in players' saves from now on
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[1], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[2], sByte2[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[3], sByte3[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[0], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[1], 0);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[2], sByte2[i]);
        EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[3], sByte3[i]);
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_SEEN));
        EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    }
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 10);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: WEIRGEON takes the last extra flag of the fourth byte")
{
    struct Snapshot snap;
    u32 number = SpeciesToNationalPokedexNum(SPECIES_WEIRGEON);

    ClearDexData();
    TakeSnapshot(&snap);
    EXPECT_EQ(number, ASHEN_LEGACY_DEX_NUMBERS + 32);    // 1064
    GetSetPokedexFlag(number, FLAG_SET_SEEN);
    GetSetPokedexFlag(number, FLAG_SET_CAUGHT);
    // this bit is in players' saves from now on
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[0], 0);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[1], 0);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[2], 0);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[3], 0x80);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexSeen[4], 0);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[3], 0x80);
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexCaught[4], 0);
    EXPECT(GetSetPokedexFlag(number, FLAG_GET_SEEN));
    EXPECT(GetSetPokedexFlag(number, FLAG_GET_CAUGHT));
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 1);
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: a Pokedex number with no room is read as unseen and never written")
{
    struct Snapshot snap;

    ClearDexData();
    TakeSnapshot(&snap);
    GetSetPokedexFlag(NATIONAL_DEX_NONE, FLAG_SET_SEEN);
    GetSetPokedexFlag(NATIONAL_DEX_NONE, FLAG_SET_CAUGHT);
    GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY + 1, FLAG_SET_SEEN);
    GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY + 1, FLAG_SET_CAUGHT);
    GetSetPokedexFlag(0xFFFF, FLAG_SET_CAUGHT);
    EXPECT(!GetSetPokedexFlag(NATIONAL_DEX_NONE, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY + 1, FLAG_GET_CAUGHT));
    EXPECT(!GetSetPokedexFlag(0xFFFF, FLAG_GET_CAUGHT));
    EXPECT(memcmp(snap.sb1, gSaveBlock1Ptr, sizeof(struct SaveBlock1)) == 0);
    EXPECT(memcmp(snap.sb2, gSaveBlock2Ptr, sizeof(struct SaveBlock2)) == 0);
    EXPECT(memcmp(snap.sb3, gSaveBlock3Ptr, sizeof(struct SaveBlock3)) == 0);
    FreeSnapshot(&snap);
}

TEST("Ashen save: resetting the Pokedex clears the flags kept in SaveBlock2 too")
{
    ClearDexData();
    GetSetPokedexFlag(5, FLAG_SET_CAUGHT);
    GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 1, FLAG_SET_SEEN);
    GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY, FLAG_SET_CAUGHT);
    ResetPokedex();
    EXPECT(!GetSetPokedexFlag(5, FLAG_GET_CAUGHT));
    EXPECT(!GetSetPokedexFlag(ASHEN_LEGACY_DEX_NUMBERS + 1, FLAG_GET_SEEN));
    EXPECT(!GetSetPokedexFlag(ASHEN_DEX_NUMBER_CAPACITY, FLAG_GET_CAUGHT));
}

TEST("Ashen save: the Pokedex counts include numbers kept in SaveBlock2")
{
    ClearDexData();
    GetSetPokedexFlag(NATIONAL_DEX_BULBASAUR, FLAG_SET_SEEN);
    GetSetPokedexFlag(NATIONAL_DEX_BULBASAUR, FLAG_SET_CAUGHT);
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_SEEN), 1);
    EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 1);
    // every real number from the old limit on, whichever block it is kept in
    if (NATIONAL_DEX_COUNT > NATIONAL_DEX_PECHARUNT)
    {
        u32 i, extra = 0;
        for (i = NATIONAL_DEX_PECHARUNT + 1; i <= NATIONAL_DEX_COUNT; i++, extra++)
            GetSetPokedexFlag(i, FLAG_SET_CAUGHT);
        EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_CAUGHT), 1 + extra);
        EXPECT_EQ(GetNationalPokedexCount(FLAG_GET_SEEN), 1);
    }
}

TEST("Ashen save: DexNav search levels of Build 46's species stay in SaveBlock3, custom species use SaveBlock2")
{
    EXPECT(AshenDexNavSearchLevelPtr(SPECIES_BULBASAUR) == &gSaveBlock3Ptr->dexNavSearchLevels[SPECIES_BULBASAUR]);
    EXPECT(AshenDexNavSearchLevelPtr(ASHEN_LEGACY_SPECIES_COUNT - 1) == &gSaveBlock3Ptr->dexNavSearchLevels[ASHEN_LEGACY_SPECIES_COUNT - 1]);
    EXPECT(AshenDexNavSearchLevelPtr(ASHEN_LEGACY_SPECIES_COUNT) == &gSaveBlock2Ptr->pokedex.ashenDexNavLevels[0]);
    EXPECT(AshenDexNavSearchLevelPtr(ASHEN_LEGACY_SPECIES_COUNT + ASHEN_CUSTOM_SPECIES_SLOTS - 1) == &gSaveBlock2Ptr->pokedex.ashenDexNavLevels[ASHEN_CUSTOM_SPECIES_SLOTS - 1]);
    EXPECT(AshenDexNavSearchLevelPtr(ASHEN_LEGACY_SPECIES_COUNT + ASHEN_CUSTOM_SPECIES_SLOTS) == NULL);
    // the chain counter sits straight after Build 46's species, as it does in that build's saves
    EXPECT_EQ((u8 *)&gSaveBlock3Ptr->dexNavChain - (u8 *)gSaveBlock3Ptr, ASHEN_LEGACY_SPECIES_COUNT);
}

TEST("Ashen save: a custom species' search level does not touch the DexNav chain")
{
    u32 i;

    ClearDexData();
    gMapHeader.regionMapSectionId = MAPSEC_NONE;
    gSaveBlock3Ptr->dexNavChain = 7;
    gDexNavSpecies = ASHEN_LEGACY_SPECIES_COUNT; // the first custom species id
    for (i = 0; i < 3; i++)
        TryIncrementSpeciesSearchLevel();
    EXPECT_EQ(gSaveBlock2Ptr->pokedex.ashenDexNavLevels[0], 3);
    EXPECT_EQ(gSaveBlock3Ptr->dexNavChain, 7);
    gDexNavSpecies = SPECIES_PIKACHU;
    TryIncrementSpeciesSearchLevel();
    EXPECT_EQ(gSaveBlock3Ptr->dexNavSearchLevels[SPECIES_PIKACHU], 1);
    EXPECT_EQ(gSaveBlock3Ptr->dexNavChain, 7);
    gDexNavSpecies = ASHEN_LEGACY_SPECIES_COUNT + ASHEN_CUSTOM_SPECIES_SLOTS; // no slot: nothing happens
    TryIncrementSpeciesSearchLevel();
    EXPECT_EQ(gSaveBlock3Ptr->dexNavChain, 7);
    gDexNavSpecies = SPECIES_NONE;
    ClearDexData();
}

TEST("Ashen save: every species has a place for its Pokedex flags and its search level (forms past the slots excepted)")
{
    u32 species;

    for (species = SPECIES_NONE + 1; species < NUM_SPECIES; species++)
    {
        // past the 80 custom slots only regional forms may live (they read search level 0)
        EXPECT(AshenDexNavSearchLevelPtr(species) != NULL || GetBaseSpecies(species) != species);
        if (IsSpeciesEnabled(species))
            EXPECT(SpeciesToNationalPokedexNum(species) <= ASHEN_DEX_NUMBER_CAPACITY);
    }
    EXPECT(NATIONAL_DEX_COUNT <= ASHEN_DEX_NUMBER_CAPACITY);
}

static u32 HofSpecies(const struct HallofFameMon *mon)
{
    return mon->species; // a bit-field: EXPECT_EQ can't take it directly
}

static void SetHofMon(struct HallofFameMon *mon, u32 species, const u8 *name, u32 level)
{
    memset(mon, 0, sizeof(*mon));
    mon->species = species;
    mon->lvl = level;
    StringCopy(mon->nickname, name);
}

TEST("Ashen save: a Hall of Fame record stores an EGG under a number that never changes")
{
    struct HallofFameTeam team;
    static const u8 sName[] = _("Bulba");

    memset(&team, 0, sizeof(team));
    SetHofMon(&team.mon[0], SPECIES_BULBASAUR, sName, 50);
    SetHofMon(&team.mon[1], SPECIES_EGG, gText_EggNickname, 1);
    AshenHofTeamToSaved(&team);
    EXPECT_EQ(HofSpecies(&team.mon[0]), SPECIES_BULBASAUR);
    EXPECT_EQ(HofSpecies(&team.mon[1]), ASHEN_LEGACY_SPECIES_COUNT); // 1573, whatever SPECIES_EGG is in this build
    EXPECT_EQ(HofSpecies(&team.mon[2]), SPECIES_NONE);
    AshenHofTeamFromSaved(&team);
    EXPECT_EQ(HofSpecies(&team.mon[0]), SPECIES_BULBASAUR);
    EXPECT_EQ(HofSpecies(&team.mon[1]), SPECIES_EGG);
    EXPECT_EQ(HofSpecies(&team.mon[2]), SPECIES_NONE);
}

TEST("Ashen save: an EGG in a Hall of Fame record from Build 46 is still an EGG, a real species 1573 is not")
{
    struct HallofFameTeam team;
    static const u8 sName[] = _("Corvin");

    memset(&team, 0, sizeof(team));
    SetHofMon(&team.mon[0], ASHEN_LEGACY_SPECIES_COUNT, gText_EggNickname, 1);  // what Build 46 wrote for an EGG
    SetHofMon(&team.mon[1], ASHEN_LEGACY_SPECIES_COUNT, gText_BadEgg, 30);     // and for a Bad EGG
    SetHofMon(&team.mon[2], ASHEN_LEGACY_SPECIES_COUNT, sName, 60);            // a POKeMON whose species id is 1573
    SetHofMon(&team.mon[3], SPECIES_PIKACHU, gText_EggNickname, 5);            // a Pikachu nicknamed EGG stays a Pikachu
    AshenHofTeamFromSaved(&team);
    EXPECT_EQ(HofSpecies(&team.mon[0]), SPECIES_EGG);
    EXPECT_EQ(HofSpecies(&team.mon[1]), SPECIES_EGG);
    if (SPECIES_EGG != ASHEN_LEGACY_SPECIES_COUNT)
        EXPECT_EQ(HofSpecies(&team.mon[2]), ASHEN_LEGACY_SPECIES_COUNT);
    EXPECT_EQ(HofSpecies(&team.mon[3]), SPECIES_PIKACHU);
    AshenHofTeamToSaved(&team);   // saving again must not turn the real 1573 into an EGG
    if (SPECIES_EGG != ASHEN_LEGACY_SPECIES_COUNT)
        EXPECT_EQ(HofSpecies(&team.mon[2]), ASHEN_LEGACY_SPECIES_COUNT);
    EXPECT_EQ(HofSpecies(&team.mon[0]), ASHEN_LEGACY_SPECIES_COUNT);
}
