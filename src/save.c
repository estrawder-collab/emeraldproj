#include "global.h"
#include "agb_flash.h"
#include "gba/flash_internal.h"
#include "fieldmap.h"
#include "save.h"
#include "task.h"
#include "decompress.h"
#include "load_save.h"
#include "overworld.h"
#include "hall_of_fame.h"
#include "pokemon_storage_system.h"
#include "trainer_hill.h"
#include "link.h"
#include "constants/game_stat.h"

static u16 CalculateChecksum(void *, u16);
static bool8 ReadFlashSector(u8, struct SaveSector *);
static u8 GetSaveValidStatus(const struct SaveSectorLocation *);
static u8 CopySaveSlotData(u16, struct SaveSectorLocation *);
static u8 TryWriteSector(u8, u8 *);
static u8 HandleWriteSector(u16, const struct SaveSectorLocation *);
static u8 HandleReplaceSector(u16, const struct SaveSectorLocation *);
static void CopyToSaveBlock3(u32, struct SaveSector *);
static void CopyFromSaveBlock3(u32, struct SaveSector *);

// Divide save blocks into individual chunks to be written to flash sectors

/*
 * Sector Layout:
 *
 * Sectors 0 - 13:      Save Slot 1
 * Sectors 14 - 27:     Save Slot 2
 * Sectors 28 - 29:     Hall of Fame
 * Sector 30:           Trainer Hill
 * Sector 31:           Recorded Battle
 *
 * There are two save slots for saving the player's game data. We alternate between
 * them each time the game is saved, so that if the current save slot is corrupt,
 * we can load the previous one. We also rotate the sectors in each save slot
 * so that the same data is not always being written to the same sector. This
 * might be done to reduce wear on the flash memory, but I'm not sure, since all
 * 14 sectors get written anyway.
 *
 * See SECTOR_ID_* constants in save.h
 */

#define SAVEBLOCK_CHUNK(structure, chunkNum)                                   \
{                                                                              \
    chunkNum * SECTOR_DATA_SIZE,                                               \
    sizeof(structure) >= chunkNum * SECTOR_DATA_SIZE ?                         \
    min(sizeof(structure) - chunkNum * SECTOR_DATA_SIZE, SECTOR_DATA_SIZE) : 0 \
}

struct
{
    u16 offset;
    u16 size;
} static const sSaveSlotLayout[NUM_SECTORS_PER_SLOT] =
{
    SAVEBLOCK_CHUNK(struct SaveBlock2, 0), // SECTOR_ID_SAVEBLOCK2

    SAVEBLOCK_CHUNK(struct SaveBlock1, 0), // SECTOR_ID_SAVEBLOCK1_START
    SAVEBLOCK_CHUNK(struct SaveBlock1, 1),
    SAVEBLOCK_CHUNK(struct SaveBlock1, 2),
    SAVEBLOCK_CHUNK(struct SaveBlock1, 3), // SECTOR_ID_SAVEBLOCK1_END

    SAVEBLOCK_CHUNK(struct PokemonStorage, 0), // SECTOR_ID_PKMN_STORAGE_START
    SAVEBLOCK_CHUNK(struct PokemonStorage, 1),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 2),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 3),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 4),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 5),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 6),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 7),
    SAVEBLOCK_CHUNK(struct PokemonStorage, 8), // SECTOR_ID_PKMN_STORAGE_END
};

// These will produce an error if a save struct is larger than the space
// alloted for it in the flash.
STATIC_ASSERT(sizeof(struct SaveBlock3) <= SAVE_BLOCK_3_CHUNK_SIZE * NUM_SECTORS_PER_SLOT, SaveBlock3FreeSpace);
STATIC_ASSERT(sizeof(struct SaveBlock2) <= SECTOR_DATA_SIZE, SaveBlock2FreeSpace);
STATIC_ASSERT(sizeof(struct SaveBlock1) <= SECTOR_DATA_SIZE * (SECTOR_ID_SAVEBLOCK1_END - SECTOR_ID_SAVEBLOCK1_START + 1), SaveBlock1FreeSpace);
STATIC_ASSERT(sizeof(struct PokemonStorage) <= SECTOR_DATA_SIZE * (SECTOR_ID_PKMN_STORAGE_END - SECTOR_ID_PKMN_STORAGE_START + 1), PokemonStorageFreeSpace);

// Ashen Requiem: SAVE LAYOUT LOCK (docs/ashen_requiem/save_layout.md). Players' saves depend on these numbers, which are
// Build 53's (the bigger bag pockets moved SaveBlock1; Build 46's were 15568 / 0x3598 / 0x3619). If one of these lines stops the build, the change you just made moves saved data or runs out of room:
// put new data in free space instead, or write a migration before touching the number. (Adding a field at the very
// END of a block is safe, older saves read it as zero: then update that block's size here and in test/save.c.)
STATIC_ASSERT(sizeof(struct SaveBlock1) == 15804, AshenSaveBlock1Changed);
STATIC_ASSERT(sizeof(struct SaveBlock2) == 3884, AshenSaveBlock2Changed);
STATIC_ASSERT(sizeof(struct SaveBlock3) == 1576, AshenSaveBlock3Changed);
STATIC_ASSERT(sizeof(struct PokemonStorage) == 34144, AshenPokemonStorageChanged);
STATIC_ASSERT(offsetof(struct SaveBlock1, dexSeen) == 0x3684 && offsetof(struct SaveBlock1, dexCaught) == 0x3705, AshenDexFlagsMoved);
STATIC_ASSERT(NUM_DEX_FLAG_BYTES == 129, AshenDexFlagArraysResized);
STATIC_ASSERT(offsetof(struct SaveBlock2, pokedex) == 0x18 && sizeof(struct Pokedex) == 0x78, AshenPokedexStructChanged);
STATIC_ASSERT(offsetof(struct Pokedex, ashenDexSeen) == 0x10 && offsetof(struct Pokedex, ashenDexCaught) == 0x1C && offsetof(struct Pokedex, ashenDexNavLevels) == 0x28, AshenExtraDexDataMoved);
STATIC_ASSERT(offsetof(struct SaveBlock3, dexNavChain) == ASHEN_LEGACY_SPECIES_COUNT, AshenDexNavChainMoved);
// Species ids and Pokedex numbers are stored in saved POKeMON and flags: custom ones are only ever ADDED AT THE END.
STATIC_ASSERT(SPECIES_CUSTOM_START + 1 == ASHEN_LEGACY_SPECIES_COUNT, AshenCustomSpeciesIdsMoved);
STATIC_ASSERT(NATIONAL_DEX_PECHARUNT == 1025, AshenDexNumbersMoved);
// (An engine update that adds species or Pokedex numbers of its own trips the two lines above: saved custom POKeMON
// would then need their ids remapped when an old save is loaded. Don't just change the numbers.)
// Room left: Pokedex numbers up to 1128, 80 custom species. When one of these two fires, add a second block (SaveBlock1's
// filler1 is still free) and teach AshenDexFlagByte / AshenDexNavSearchLevelPtr about it.
STATIC_ASSERT(NATIONAL_DEX_COUNT <= ASHEN_DEX_NUMBER_CAPACITY, AshenPokedexNumbersFull);
// Custom species past the 80 DexNav search-level slots (ids 1653+, the round-3 Cinderhall first stages) have no search
// level: AshenDexNavSearchLevelPtr returns NULL and their level reads 0. Their Pokedex flags are their base's number.
STATIC_ASSERT(NUM_SPECIES - ASHEN_LEGACY_SPECIES_COUNT <= ASHEN_CUSTOM_SPECIES_SLOTS + 8, AshenCustomSpeciesFull);
// Cinderhall species that are in a build someone has played: one line each, never edited afterwards (their ids and
// Pokedex numbers are inside saved POKeMON and Pokedex flags). New species go AFTER the last one in species.h and pokedex.h.
STATIC_ASSERT(SPECIES_MOURNAVEN == 1573 && NATIONAL_DEX_MOURNAVEN == 1026, AshenSpeciesMoved_Mournaven);
STATIC_ASSERT(SPECIES_PAPYRE == 1574 && NATIONAL_DEX_PAPYRE == 1027, AshenSpeciesMoved_Papyre);
STATIC_ASSERT(SPECIES_EMBADGER == 1575 && NATIONAL_DEX_EMBADGER == 1028, AshenSpeciesMoved_Embadger);
STATIC_ASSERT(SPECIES_PURRVEIL == 1576 && NATIONAL_DEX_PURRVEIL == 1029, AshenSpeciesMoved_Purrveil);
STATIC_ASSERT(SPECIES_BEACONCH == 1577 && NATIONAL_DEX_BEACONCH == 1030, AshenSpeciesMoved_Beaconch);
STATIC_ASSERT(SPECIES_STRAWISP == 1578 && NATIONAL_DEX_STRAWISP == 1031, AshenSpeciesMoved_Strawisp);
STATIC_ASSERT(SPECIES_VITRELK == 1579 && NATIONAL_DEX_VITRELK == 1032, AshenSpeciesMoved_Vitrelk);
STATIC_ASSERT(SPECIES_OHMERON == 1580 && NATIONAL_DEX_OHMERON == 1033, AshenSpeciesMoved_Ohmeron);
STATIC_ASSERT(SPECIES_VOLEMBER == 1581 && NATIONAL_DEX_VOLEMBER == 1034, AshenSpeciesMoved_Volember);
STATIC_ASSERT(SPECIES_BOLLERMIT == 1582 && NATIONAL_DEX_BOLLERMIT == 1035, AshenSpeciesMoved_Bollermit);
STATIC_ASSERT(SPECIES_STOKROAK == 1583 && NATIONAL_DEX_STOKROAK == 1036, AshenSpeciesMoved_Stokroak);
STATIC_ASSERT(SPECIES_NOCTALLY == 1584 && NATIONAL_DEX_NOCTALLY == 1037, AshenSpeciesMoved_Noctally);
STATIC_ASSERT(SPECIES_NEWTRON == 1585 && NATIONAL_DEX_NEWTRON == 1038, AshenSpeciesMoved_Newtron);
STATIC_ASSERT(SPECIES_TREADILLO == 1586 && NATIONAL_DEX_TREADILLO == 1039, AshenSpeciesMoved_Treadillo);
STATIC_ASSERT(SPECIES_KLAXOWL == 1587 && NATIONAL_DEX_KLAXOWL == 1040, AshenSpeciesMoved_Klaxowl);
STATIC_ASSERT(SPECIES_SLAGAPACE == 1588 && NATIONAL_DEX_SLAGAPACE == 1041, AshenSpeciesMoved_Slagapace);
STATIC_ASSERT(SPECIES_FERROCUR == 1589 && NATIONAL_DEX_FERROCUR == 1042, AshenSpeciesMoved_Ferrocur);
STATIC_ASSERT(SPECIES_HEARTHULK == 1590 && NATIONAL_DEX_HEARTHULK == 1043, AshenSpeciesMoved_Hearthulk);
STATIC_ASSERT(SPECIES_TOPIARCHIN == 1591 && NATIONAL_DEX_TOPIARCHIN == 1044, AshenSpeciesMoved_Topiarchin);
STATIC_ASSERT(SPECIES_SCARABLOOM == 1592 && NATIONAL_DEX_SCARABLOOM == 1045, AshenSpeciesMoved_Scarabloom);
STATIC_ASSERT(SPECIES_REDACRANE == 1593 && NATIONAL_DEX_REDACRANE == 1046, AshenSpeciesMoved_Redacrane);
STATIC_ASSERT(SPECIES_GASKEEL == 1594 && NATIONAL_DEX_GASKEEL == 1047, AshenSpeciesMoved_Gaskeel);
STATIC_ASSERT(SPECIES_NETTLEBUOY == 1595 && NATIONAL_DEX_NETTLEBUOY == 1048, AshenSpeciesMoved_Nettlebuoy);
STATIC_ASSERT(SPECIES_SONANGLER == 1596 && NATIONAL_DEX_SONANGLER == 1049, AshenSpeciesMoved_Sonangler);
STATIC_ASSERT(SPECIES_CAPSTANCER == 1597 && NATIONAL_DEX_CAPSTANCER == 1050, AshenSpeciesMoved_Capstancer);
STATIC_ASSERT(SPECIES_MARMOLDER == 1598 && NATIONAL_DEX_MARMOLDER == 1051, AshenSpeciesMoved_Marmolder);
STATIC_ASSERT(SPECIES_STUBBLAZE == 1599 && NATIONAL_DEX_STUBBLAZE == 1052, AshenSpeciesMoved_Stubblaze);
STATIC_ASSERT(SPECIES_MAZEQUILL == 1600 && NATIONAL_DEX_MAZEQUILL == 1053, AshenSpeciesMoved_Mazequill);
STATIC_ASSERT(SPECIES_VITRIARCH == 1601 && NATIONAL_DEX_VITRIARCH == 1054, AshenSpeciesMoved_Vitriarch);
STATIC_ASSERT(SPECIES_FURNAPACE == 1602 && NATIONAL_DEX_FURNAPACE == 1055, AshenSpeciesMoved_Furnapace);
STATIC_ASSERT(SPECIES_SMELTOAD == 1603 && NATIONAL_DEX_SMELTOAD == 1056, AshenSpeciesMoved_Smeltoad);
STATIC_ASSERT(SPECIES_PYRIGAMI == 1604 && NATIONAL_DEX_PYRIGAMI == 1057, AshenSpeciesMoved_Pyrigami);
STATIC_ASSERT(SPECIES_TREADNOUGHT == 1605 && NATIONAL_DEX_TREADNOUGHT == 1058, AshenSpeciesMoved_Treadnought);
STATIC_ASSERT(SPECIES_PHAROPOD == 1606 && NATIONAL_DEX_PHAROPOD == 1059, AshenSpeciesMoved_Pharopod);
STATIC_ASSERT(SPECIES_MORAYDUCT == 1607 && NATIONAL_DEX_MORAYDUCT == 1060, AshenSpeciesMoved_Morayduct);
STATIC_ASSERT(SPECIES_LAMENTALON == 1608 && NATIONAL_DEX_LAMENTALON == 1061, AshenSpeciesMoved_Lamentalon);
STATIC_ASSERT(SPECIES_CHARBROCK == 1609 && NATIONAL_DEX_CHARBROCK == 1062, AshenSpeciesMoved_Charbrock);
STATIC_ASSERT(SPECIES_CHALKULA == 1610 && NATIONAL_DEX_CHALKULA == 1063, AshenSpeciesMoved_Chalkula);
STATIC_ASSERT(SPECIES_WEIRGEON == 1611 && NATIONAL_DEX_WEIRGEON == 1064, AshenSpeciesMoved_Weirgeon);
STATIC_ASSERT(SPECIES_BLOSSALOPE == 1620 && NATIONAL_DEX_BLOSSALOPE == 1065, AshenSpeciesMoved_Blossalope);
STATIC_ASSERT(SPECIES_LOAMOLE == 1621 && NATIONAL_DEX_LOAMOLE == 1066, AshenSpeciesMoved_Loamole);
STATIC_ASSERT(SPECIES_MANAGROVE == 1622 && NATIONAL_DEX_MANAGROVE == 1067, AshenSpeciesMoved_Managrove);
STATIC_ASSERT(SPECIES_SAPLYNX == 1623 && NATIONAL_DEX_SAPLYNX == 1068, AshenSpeciesMoved_Saplynx);
STATIC_ASSERT(SPECIES_NECTRILL == 1624 && NATIONAL_DEX_NECTRILL == 1069, AshenSpeciesMoved_Nectrill);
STATIC_ASSERT(SPECIES_BEVELDAM == 1625 && NATIONAL_DEX_BEVELDAM == 1070, AshenSpeciesMoved_Beveldam);
STATIC_ASSERT(SPECIES_DERRICLAW == 1626 && NATIONAL_DEX_DERRICLAW == 1071, AshenSpeciesMoved_Derriclaw);
STATIC_ASSERT(SPECIES_KILNCHUCK == 1627 && NATIONAL_DEX_KILNCHUCK == 1072, AshenSpeciesMoved_Kilnchuck);
STATIC_ASSERT(SPECIES_WICKERVIX == 1628 && NATIONAL_DEX_WICKERVIX == 1073, AshenSpeciesMoved_Wickervix);
STATIC_ASSERT(SPECIES_LABYRINTHORN == 1629 && NATIONAL_DEX_LABYRINTHORN == 1074, AshenSpeciesMoved_Labyrinthorn);
STATIC_ASSERT(SPECIES_RIVETPUP == 1630 && NATIONAL_DEX_RIVETPUP == 1075, AshenSpeciesMoved_Rivetpup);
STATIC_ASSERT(SPECIES_SHUTTABBY == 1631 && NATIONAL_DEX_SHUTTABBY == 1076, AshenSpeciesMoved_Shuttabby);
STATIC_ASSERT(SPECIES_FUSELING == 1632 && NATIONAL_DEX_FUSELING == 1077, AshenSpeciesMoved_Fuseling);
STATIC_ASSERT(SPECIES_JARVA == 1633 && NATIONAL_DEX_JARVA == 1078, AshenSpeciesMoved_Jarva);
// The battle forms (Mega / Gigantamax, Dec 2026): never saved, pinned so the ids after them stay put.
STATIC_ASSERT(SPECIES_WEEZING_CINDERHALL_MEGA == 1645, AshenSpeciesMoved_WeezingCinderhallMega);
STATIC_ASSERT(SPECIES_MAROWAK_CINDERHALL_MEGA == 1646, AshenSpeciesMoved_MarowakCinderhallMega);
STATIC_ASSERT(SPECIES_TANGROWTH_CINDERHALL_GMAX == 1647, AshenSpeciesMoved_TangrowthCinderhallGmax);
STATIC_ASSERT(SPECIES_PARASECT_CINDERHALL_GMAX == 1648, AshenSpeciesMoved_ParasectCinderhallGmax);
STATIC_ASSERT(SPECIES_MUK_CINDERHALL_GMAX == 1649, AshenSpeciesMoved_MukCinderhallGmax);
STATIC_ASSERT(SPECIES_LANTURN_CINDERHALL_GMAX == 1650, AshenSpeciesMoved_LanturnCinderhallGmax);
// The battle forms (Mega / Gigantamax, Dec 2026): never saved, pinned so the ids after them stay put.
STATIC_ASSERT(SPECIES_LAMENTALON_MEGA == 1612, AshenSpeciesMoved_LamentalonMega);
STATIC_ASSERT(SPECIES_CHARBROCK_MEGA == 1613, AshenSpeciesMoved_CharbrockMega);
STATIC_ASSERT(SPECIES_TREADNOUGHT_MEGA == 1614, AshenSpeciesMoved_TreadnoughtMega);
STATIC_ASSERT(SPECIES_PHAROPOD_MEGA == 1615, AshenSpeciesMoved_PharopodMega);
STATIC_ASSERT(SPECIES_HEARTHULK_GMAX == 1616, AshenSpeciesMoved_HearthulkGmax);
STATIC_ASSERT(SPECIES_KLAXOWL_GMAX == 1617, AshenSpeciesMoved_KlaxowlGmax);
STATIC_ASSERT(SPECIES_OHMERON_GMAX == 1618, AshenSpeciesMoved_OhmeronGmax);
STATIC_ASSERT(SPECIES_WEIRGEON_GMAX == 1619, AshenSpeciesMoved_WeirgeonGmax);
// The Cinderhall regional forms (Jan 2027): saved by species id.
STATIC_ASSERT(SPECIES_WEEZING_CINDERHALL == 1634, AshenSpeciesMoved_WeezingCinderhall);
STATIC_ASSERT(SPECIES_MUK_CINDERHALL == 1635, AshenSpeciesMoved_MukCinderhall);
STATIC_ASSERT(SPECIES_PARASECT_CINDERHALL == 1636, AshenSpeciesMoved_ParasectCinderhall);
STATIC_ASSERT(SPECIES_SKARMORY_CINDERHALL == 1637, AshenSpeciesMoved_SkarmoryCinderhall);
STATIC_ASSERT(SPECIES_LANTURN_CINDERHALL == 1638, AshenSpeciesMoved_LanturnCinderhall);
STATIC_ASSERT(SPECIES_MAROWAK_CINDERHALL == 1639, AshenSpeciesMoved_MarowakCinderhall);
STATIC_ASSERT(SPECIES_PORYGON_Z_CINDERHALL == 1640, AshenSpeciesMoved_PorygonZCinderhall);
STATIC_ASSERT(SPECIES_TANGROWTH_CINDERHALL == 1641, AshenSpeciesMoved_TangrowthCinderhall);
// The Cinderhall regional forms (round 2, first stages): saved by species id.
STATIC_ASSERT(SPECIES_GRIMER_CINDERHALL == 1642, AshenSpeciesMoved_GrimerCinderhall);
STATIC_ASSERT(SPECIES_TANGELA_CINDERHALL == 1643, AshenSpeciesMoved_TangelaCinderhall);
STATIC_ASSERT(SPECIES_CHINCHOU_CINDERHALL == 1644, AshenSpeciesMoved_ChinchouCinderhall);
// The Cinderhall regional forms (round 3, first stages): saved by species id.
STATIC_ASSERT(SPECIES_KOFFING_CINDERHALL == 1651, AshenSpeciesMoved_KoffingCinderhall);
STATIC_ASSERT(SPECIES_PARAS_CINDERHALL == 1652, AshenSpeciesMoved_ParasCinderhall);
STATIC_ASSERT(SPECIES_ROOKIDEE_CINDERHALL == 1653, AshenSpeciesMoved_RookideeCinderhall);
STATIC_ASSERT(SPECIES_CUBONE_CINDERHALL == 1654, AshenSpeciesMoved_CuboneCinderhall);
STATIC_ASSERT(SPECIES_PORYGON_CINDERHALL == 1655, AshenSpeciesMoved_PorygonCinderhall);
STATIC_ASSERT(SPECIES_PORYGON2_CINDERHALL == 1656, AshenSpeciesMoved_Porygon2Cinderhall);
STATIC_ASSERT(ITEM_LAMENTALONITE == 902, AshenItemMoved_Lamentalonite);
STATIC_ASSERT(ITEM_CHARBROCKITE == 903, AshenItemMoved_Charbrockite);
STATIC_ASSERT(ITEM_TREADNOUGHTITE == 904, AshenItemMoved_Treadnoughtite);
STATIC_ASSERT(ITEM_PHAROPODITE == 905, AshenItemMoved_Pharopodite);
// A POKeMON's moves are saved by number (11 bits each). The engine's own list ends at 847; the Ashen signature moves
// follow it and only ever grow at their END. (The Z-Moves and Max Moves after them are never saved.)
STATIC_ASSERT(MOVE_MALIGNANT_CHAIN == 847 && MOVES_COUNT_ALL <= 2047, AshenMoveNumbersMoved);
STATIC_ASSERT(MOVE_DIRGE == 848 && MOVE_REDACT == 849 && MOVE_SCRAM == 850 && MOVE_DERAIL == 851
           && MOVE_COOLANT_LEAK == 852 && MOVE_KLAXON == 853 && MOVE_STUBBLE_BURN == 854
           && MOVE_ISOTOPE_VENT == 855 && MOVE_PACKET_LOSS == 856 && MOVE_SLAG_BURST == 857
           && MOVE_JURY_RIG == 858 && MOVE_ACID_WASH == 859 && MOVE_BLACKOUT_PULSE == 860
           && MOVE_SCAVENGE == 861 && MOVE_PURGE_PROTOCOL == 862 && MOVE_DATA_WIPE == 863, AshenSignatureMovesMoved);
STATIC_ASSERT(MOVE_BRINE_SURGE == 864 && MOVE_SPORE_LANTERN == 865 && MOVE_REBAR_DIVE == 866
           && MOVE_RAZOR_SNARE == 867 && MOVE_ABYSSAL_PULSE == 868 && MOVE_CINDER_TOLL == 869, AshenFormMovesMoved);
// An ability is saved as its slot (0-2), except MON TOOLS' "any ability", which keeps the number in 9 bits.
STATIC_ASSERT(ABILITY_AURA_GUARD == 319 && ABILITY_LEAD_LINED == 320 && ABILITY_BRAMBLE == 321 && ABILITY_VIGIL_PYRE == 328 && ABILITY_HYDRO_TURBINE == 330 && ABILITIES_COUNT <= 512, AshenAbilityNumbersMoved);

COMMON_DATA u16 gLastWrittenSector = 0;
COMMON_DATA u32 gLastSaveCounter = 0;
COMMON_DATA u16 gLastKnownGoodSector = 0;
COMMON_DATA u32 gDamagedSaveSectors = 0;
COMMON_DATA u32 gSaveCounter = 0;
COMMON_DATA struct SaveSector *gReadWriteSector = NULL; // Pointer to a buffer for reading/writing a sector
COMMON_DATA u16 gIncrementalSectorId = 0;
COMMON_DATA u16 gSaveFileStatus = 0;
COMMON_DATA MainCallback gGameContinueCallback = NULL;
COMMON_DATA struct SaveSectorLocation gRamSaveSectorLocations[NUM_SECTORS_PER_SLOT] = {0};
COMMON_DATA u16 gSaveAttemptStatus = 0;

EWRAM_DATA struct SaveSector gSaveDataBuffer = {0}; // Buffer used for reading/writing sectors

void ClearSaveData(void)
{
    u16 i;

    // Clear the full save two sectors at a time
    for (i = 0; i < SECTORS_COUNT / 2; i++)
    {
        EraseFlashSector(i);
        EraseFlashSector(i + SECTORS_COUNT / 2);
    }
}

void Save_ResetSaveCounters(void)
{
    gSaveCounter = 0;
    gLastWrittenSector = 0;
    gDamagedSaveSectors = 0;
}

static bool32 SetDamagedSectorBits(u8 op, u8 sectorId)
{
    bool32 retVal = FALSE;

    switch (op)
    {
    case ENABLE:
        gDamagedSaveSectors |= (1 << sectorId);
        break;
    case DISABLE:
        gDamagedSaveSectors &= ~(1 << sectorId);
        break;
    case CHECK: // unused
        if (gDamagedSaveSectors & (1 << sectorId))
            retVal = TRUE;
        break;
    }

    return retVal;
}

static u8 WriteSaveSectorOrSlot(u16 sectorId, const struct SaveSectorLocation *locations)
{
    u32 status;
    u16 i;

    gReadWriteSector = &gSaveDataBuffer;

    if (sectorId != FULL_SAVE_SLOT)
    {
        // A sector was specified, just write that sector.
        // This is never reached, FULL_SAVE_SLOT is always used instead.
        status = HandleWriteSector(sectorId, locations);
    }
    else
    {
        // No sector was specified, write full save slot.
        gLastKnownGoodSector = gLastWrittenSector; // backup the current written sector before attempting to write.
        gLastSaveCounter = gSaveCounter;
        gLastWrittenSector++;
        gLastWrittenSector = gLastWrittenSector % NUM_SECTORS_PER_SLOT;
        gSaveCounter++;
        status = SAVE_STATUS_OK;

        for (i = 0; i < NUM_SECTORS_PER_SLOT; i++)
            HandleWriteSector(i, locations);

        if (gDamagedSaveSectors)
        {
            // At least one sector save failed
            status = SAVE_STATUS_ERROR;
            gLastWrittenSector = gLastKnownGoodSector;
            gSaveCounter = gLastSaveCounter;
        }
    }

    return status;
}

static u8 HandleWriteSector(u16 sectorId, const struct SaveSectorLocation *locations)
{
    u16 i;
    u16 sector;
    u8 *data;
    u16 size;

    // Adjust sector id for current save slot
    sector = sectorId + gLastWrittenSector;
    sector %= NUM_SECTORS_PER_SLOT;
    sector += NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);

    // Get current save data
    data = locations[sectorId].data;
    size = locations[sectorId].size;

    // Clear temp save sector
    for (i = 0; i < SECTOR_SIZE; i++)
        ((u8 *)gReadWriteSector)[i] = 0;

    // Set footer data
    gReadWriteSector->id = sectorId;
    gReadWriteSector->signature = SECTOR_SIGNATURE;
    gReadWriteSector->counter = gSaveCounter;

    // Copy current data to temp buffer for writing
    for (i = 0; i < size; i++)
        gReadWriteSector->data[i] = data[i];

    CopyFromSaveBlock3(sectorId, gReadWriteSector);

    gReadWriteSector->checksum = CalculateChecksum(data, size);

    return TryWriteSector(sector, gReadWriteSector->data);
}

static u8 HandleWriteSectorNBytes(u8 sectorId, u8 *data, u16 size)
{
    u16 i;
    struct SaveSector *sector = &gSaveDataBuffer;

    // Clear temp save sector
    for (i = 0; i < SECTOR_SIZE; i++)
        ((u8 *)sector)[i] = 0;

    sector->signature = SECTOR_SIGNATURE;

    // Copy data to temp buffer for writing
    for (i = 0; i < size; i++)
        sector->data[i] = data[i];

    sector->id = CalculateChecksum(data, size); // though this appears to be incorrect, it might be some sector checksum instead of a whole save checksum and only appears to be relevent to HOF data, if used.
    return TryWriteSector(sectorId, sector->data);
}

static u8 TryWriteSector(u8 sector, u8 *data)
{
    if (ProgramFlashSectorAndVerify(sector, data)) // is damaged?
    {
        // Failed
        SetDamagedSectorBits(ENABLE, sector);
        return SAVE_STATUS_ERROR;
    }
    else
    {
        // Succeeded
        SetDamagedSectorBits(DISABLE, sector);
        return SAVE_STATUS_OK;
    }
}

static u32 RestoreSaveBackupVarsAndIncrement(const struct SaveSectorLocation *locations)
{
    gReadWriteSector = &gSaveDataBuffer;
    gLastKnownGoodSector = gLastWrittenSector;
    gLastSaveCounter = gSaveCounter;
    gLastWrittenSector++;
    gLastWrittenSector %= NUM_SECTORS_PER_SLOT;
    gSaveCounter++;
    gIncrementalSectorId = 0;
    gDamagedSaveSectors = 0;
    return 0;
}

static u32 RestoreSaveBackupVars(const struct SaveSectorLocation *locations)
{
    gReadWriteSector = &gSaveDataBuffer;
    gLastKnownGoodSector = gLastWrittenSector;
    gLastSaveCounter = gSaveCounter;
    gIncrementalSectorId = 0;
    gDamagedSaveSectors = 0;
    return 0;
}

static u8 HandleWriteIncrementalSector(u16 numSectors, const struct SaveSectorLocation *locations)
{
    u8 status;

    if (gIncrementalSectorId < numSectors - 1)
    {
        status = SAVE_STATUS_OK;
        HandleWriteSector(gIncrementalSectorId, locations);
        gIncrementalSectorId++;
        if (gDamagedSaveSectors)
        {
            status = SAVE_STATUS_ERROR;
            gLastWrittenSector = gLastKnownGoodSector;
            gSaveCounter = gLastSaveCounter;
        }
    }
    else
    {
        // Exceeded max sector, finished
        status = SAVE_STATUS_ERROR;
    }

    return status;
}

static u8 HandleReplaceSectorAndVerify(u16 sectorId, const struct SaveSectorLocation *locations)
{
    u8 status = SAVE_STATUS_OK;

    HandleReplaceSector(sectorId - 1, locations);

    if (gDamagedSaveSectors)
    {
        status = SAVE_STATUS_ERROR;
        gLastWrittenSector = gLastKnownGoodSector;
        gSaveCounter = gLastSaveCounter;
    }
    return status;
}

// Similar to HandleWriteSector, but fully erases the sector first, and skips writing the first signature byte
static u8 HandleReplaceSector(u16 sectorId, const struct SaveSectorLocation *locations)
{
    u16 i;
    u16 sector;
    u8 *data;
    u16 size;
    u8 status;

    // Adjust sector id for current save slot
    sector = sectorId + gLastWrittenSector;
    sector %= NUM_SECTORS_PER_SLOT;
    sector += NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);

    // Get current save data
    data = locations[sectorId].data;
    size = locations[sectorId].size;

    // Clear temp save sector.
    for (i = 0; i < SECTOR_SIZE; i++)
        ((u8 *)gReadWriteSector)[i] = 0;

    // Set footer data
    gReadWriteSector->id = sectorId;
    gReadWriteSector->signature = SECTOR_SIGNATURE;
    gReadWriteSector->counter = gSaveCounter;

    // Copy current data to temp buffer for writing
    for (i = 0; i < size; i++)
        gReadWriteSector->data[i] = data[i];

    CopyFromSaveBlock3(sectorId, gReadWriteSector);

    gReadWriteSector->checksum = CalculateChecksum(data, size);

    // Erase old save data
    EraseFlashSector(sector);

    status = SAVE_STATUS_OK;

    // Write new save data up to signature field
    for (i = 0; i < SECTOR_SIGNATURE_OFFSET; i++)
    {
        if (ProgramFlashByte(sector, i, ((u8 *)gReadWriteSector)[i]))
        {
            status = SAVE_STATUS_ERROR;
            break;
        }
    }

    if (status == SAVE_STATUS_ERROR)
    {
        // Writing save data failed
        SetDamagedSectorBits(ENABLE, sector);
        return SAVE_STATUS_ERROR;
    }
    else
    {
        // Writing save data succeeded, write signature and counter
        status = SAVE_STATUS_OK;

        // Write signature (skipping the first byte) and counter fields.
        // The byte of signature that is skipped is instead written by WriteSectorSignatureByte or WriteSectorSignatureByte_NoOffset
        for (i = 0; i < SECTOR_SIZE - (SECTOR_SIGNATURE_OFFSET + 1); i++)
        {
            if (ProgramFlashByte(sector, SECTOR_SIGNATURE_OFFSET + 1 + i, ((u8 *)gReadWriteSector)[SECTOR_SIGNATURE_OFFSET + 1 + i]))
            {
                status = SAVE_STATUS_ERROR;
                break;
            }
        }

        if (status == SAVE_STATUS_ERROR)
        {
            // Writing signature/counter failed
            SetDamagedSectorBits(ENABLE, sector);
            return SAVE_STATUS_ERROR;
        }
        else
        {
            // Succeeded
            SetDamagedSectorBits(DISABLE, sector);
            return SAVE_STATUS_OK;
        }
    }
}

static u8 WriteSectorSignatureByte_NoOffset(u16 sectorId, const struct SaveSectorLocation *locations)
{
    // Adjust sector id for current save slot
    // This first line lacking -1 is the only difference from WriteSectorSignatureByte
    u16 sector = sectorId + gLastWrittenSector;
    sector %= NUM_SECTORS_PER_SLOT;
    sector += NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);

    // Write just the first byte of the signature field, which was skipped by HandleReplaceSector
    if (ProgramFlashByte(sector, SECTOR_SIGNATURE_OFFSET, SECTOR_SIGNATURE & 0xFF))
    {
        // Sector is damaged, so enable the bit in gDamagedSaveSectors and restore the last written sector and save counter.
        SetDamagedSectorBits(ENABLE, sector);
        gLastWrittenSector = gLastKnownGoodSector;
        gSaveCounter = gLastSaveCounter;
        return SAVE_STATUS_ERROR;
    }
    else
    {
        // Succeeded
        SetDamagedSectorBits(DISABLE, sector);
        return SAVE_STATUS_OK;
    }
}

static u8 CopySectorSignatureByte(u16 sectorId, const struct SaveSectorLocation *locations)
{
    // Adjust sector id for current save slot
    u16 sector = sectorId + gLastWrittenSector - 1;
    sector %= NUM_SECTORS_PER_SLOT;
    sector += NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);

    // Copy just the first byte of the signature field from the read/write buffer
    if (ProgramFlashByte(sector, SECTOR_SIGNATURE_OFFSET, ((u8 *)gReadWriteSector)[SECTOR_SIGNATURE_OFFSET]))
    {
        // Sector is damaged, so enable the bit in gDamagedSaveSectors and restore the last written sector and save counter.
        SetDamagedSectorBits(ENABLE, sector);
        gLastWrittenSector = gLastKnownGoodSector;
        gSaveCounter = gLastSaveCounter;
        return SAVE_STATUS_ERROR;
    }
    else
    {
        // Succeeded
        SetDamagedSectorBits(DISABLE, sector);
        return SAVE_STATUS_OK;
    }
}

static u8 WriteSectorSignatureByte(u16 sectorId, const struct SaveSectorLocation *locations)
{
    // Adjust sector id for current save slot
    u16 sector = sectorId + gLastWrittenSector - 1;
    sector %= NUM_SECTORS_PER_SLOT;
    sector += NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);

    // Write just the first byte of the signature field, which was skipped by HandleReplaceSector
    if (ProgramFlashByte(sector, SECTOR_SIGNATURE_OFFSET, SECTOR_SIGNATURE & 0xFF))
    {
        // Sector is damaged, so enable the bit in gDamagedSaveSectors and restore the last written sector and save counter.
        SetDamagedSectorBits(ENABLE, sector);
        gLastWrittenSector = gLastKnownGoodSector;
        gSaveCounter = gLastSaveCounter;
        return SAVE_STATUS_ERROR;
    }
    else
    {
        // Succeeded
        SetDamagedSectorBits(DISABLE, sector);
        return SAVE_STATUS_OK;
    }
}

static u8 TryLoadSaveSlot(u16 sectorId, struct SaveSectorLocation *locations)
{
    u8 status;
    gReadWriteSector = &gSaveDataBuffer;
    if (sectorId != FULL_SAVE_SLOT)
    {
        // This function may not be used with a specific sector id
        status = SAVE_STATUS_ERROR;
    }
    else
    {
        status = GetSaveValidStatus(locations);
        CopySaveSlotData(FULL_SAVE_SLOT, locations);
    }

    return status;
}

// sectorId arg is ignored, this always reads the full save slot
static u8 CopySaveSlotData(u16 sectorId, struct SaveSectorLocation *locations)
{
    u16 i;
    u16 checksum;
    u16 slotOffset = NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);
    u16 id;

    for (i = 0; i < NUM_SECTORS_PER_SLOT; i++)
    {
        ReadFlashSector(i + slotOffset, gReadWriteSector);

        id = gReadWriteSector->id;
        if (id == 0)
            gLastWrittenSector = i;

        checksum = CalculateChecksum(gReadWriteSector->data, locations[id].size);

        // Only copy data for sectors whose signature and checksum fields are correct
        if (gReadWriteSector->signature == SECTOR_SIGNATURE && gReadWriteSector->checksum == checksum)
        {
            u16 j;
            for (j = 0; j < locations[id].size; j++)
                ((u8 *)locations[id].data)[j] = gReadWriteSector->data[j];
            CopyToSaveBlock3(id, gReadWriteSector);
        }
    }

    return SAVE_STATUS_OK;
}

static u8 GetSaveValidStatus(const struct SaveSectorLocation *locations)
{
    u16 i;
    u16 checksum;
    u32 saveSlot1Counter = 0;
    u32 saveSlot2Counter = 0;
    u32 validSectorFlags = 0;
    bool8 signatureValid = FALSE;
    u8 saveSlot1Status;
    u8 saveSlot2Status;

    // Check save slot 1
    for (i = 0; i < NUM_SECTORS_PER_SLOT; i++)
    {
        ReadFlashSector(i, gReadWriteSector);
        if (gReadWriteSector->signature == SECTOR_SIGNATURE)
        {
            signatureValid = TRUE;
            checksum = CalculateChecksum(gReadWriteSector->data, locations[gReadWriteSector->id].size);
            if (gReadWriteSector->checksum == checksum)
            {
                saveSlot1Counter = gReadWriteSector->counter;
                validSectorFlags |= 1 << gReadWriteSector->id;
            }
        }
    }

    if (signatureValid)
    {
        if (validSectorFlags == (1 << NUM_SECTORS_PER_SLOT) - 1)
            saveSlot1Status = SAVE_STATUS_OK;
        else
            saveSlot1Status = SAVE_STATUS_ERROR;
    }
    else
    {
        // No sectors in slot 1 have the correct signature, treat it as empty
        saveSlot1Status = SAVE_STATUS_EMPTY;
    }

    validSectorFlags = 0;
    signatureValid = FALSE;

    // Check save slot 2
    for (i = 0; i < NUM_SECTORS_PER_SLOT; i++)
    {
        ReadFlashSector(i + NUM_SECTORS_PER_SLOT, gReadWriteSector);
        if (gReadWriteSector->signature == SECTOR_SIGNATURE)
        {
            signatureValid = TRUE;
            checksum = CalculateChecksum(gReadWriteSector->data, locations[gReadWriteSector->id].size);
            if (gReadWriteSector->checksum == checksum)
            {
                saveSlot2Counter = gReadWriteSector->counter;
                validSectorFlags |= 1 << gReadWriteSector->id;
            }
        }
    }

    if (signatureValid)
    {
        if (validSectorFlags == (1 << NUM_SECTORS_PER_SLOT) - 1)
            saveSlot2Status = SAVE_STATUS_OK;
        else
            saveSlot2Status = SAVE_STATUS_ERROR;
    }
    else
    {
        // No sectors in slot 2 have the correct signature, treat it as empty.
        saveSlot2Status = SAVE_STATUS_EMPTY;
    }

    if (saveSlot1Status == SAVE_STATUS_OK && saveSlot2Status == SAVE_STATUS_OK)
    {
        if ((saveSlot1Counter == -1 && saveSlot2Counter ==  0)
         || (saveSlot1Counter ==  0 && saveSlot2Counter == -1))
        {
            if ((unsigned)(saveSlot1Counter + 1) < (unsigned)(saveSlot2Counter + 1))
                gSaveCounter = saveSlot2Counter;
            else
                gSaveCounter = saveSlot1Counter;
        }
        else
        {
            if (saveSlot1Counter < saveSlot2Counter)
                gSaveCounter = saveSlot2Counter;
            else
                gSaveCounter = saveSlot1Counter;
        }
        return SAVE_STATUS_OK;
    }

    // One or both save slots are not OK

    if (saveSlot1Status == SAVE_STATUS_OK)
    {
        gSaveCounter = saveSlot1Counter;
        if (saveSlot2Status == SAVE_STATUS_ERROR)
            return SAVE_STATUS_ERROR; // Slot 2 errored
        return SAVE_STATUS_OK; // Slot 1 is OK, slot 2 is empty
    }

    if (saveSlot2Status == SAVE_STATUS_OK)
    {
        gSaveCounter = saveSlot2Counter;
        if (saveSlot1Status == SAVE_STATUS_ERROR)
            return SAVE_STATUS_ERROR; // Slot 1 errored
        return SAVE_STATUS_OK; // Slot 2 is OK, slot 1 is empty
    }

    // Neither slot is OK, check if both are empty
    if (saveSlot1Status == SAVE_STATUS_EMPTY
     && saveSlot2Status == SAVE_STATUS_EMPTY)
    {
        gSaveCounter = 0;
        gLastWrittenSector = 0;
        return SAVE_STATUS_EMPTY;
    }

    // Both slots errored
    gSaveCounter = 0;
    gLastWrittenSector = 0;
    return SAVE_STATUS_CORRUPT;
}

static u8 TryLoadSaveSector(u8 sectorId, u8 *data, u16 size)
{
    u16 i;
    struct SaveSector *sector = &gSaveDataBuffer;
    ReadFlashSector(sectorId, sector);
    if (sector->signature == SECTOR_SIGNATURE)
    {
        u16 checksum = CalculateChecksum(sector->data, size);
        if (sector->id == checksum)
        {
            // Signature and checksum are correct, copy data
            for (i = 0; i < size; i++)
                data[i] = sector->data[i];
            return SAVE_STATUS_OK;
        }
        else
        {
            // Incorrect checksum
            return SAVE_STATUS_CORRUPT;
        }
    }
    else
    {
        // Incorrect signature value
        return SAVE_STATUS_EMPTY;
    }
}

// Return value always ignored
static bool8 ReadFlashSector(u8 sectorId, struct SaveSector *sector)
{
    ReadFlash(sectorId, 0, sector->data, SECTOR_SIZE);
    return TRUE;
}

static u16 CalculateChecksum(void *data, u16 size)
{
    u16 i;
    u32 checksum = 0;

    for (i = 0; i < (size / 4); i++)
    {
        checksum += *((u32 *)data);
        data += sizeof(u32);
    }

    return ((checksum >> 16) + checksum);
}

static void UpdateSaveAddresses(void)
{
    int i = SECTOR_ID_SAVEBLOCK2;
    gRamSaveSectorLocations[i].data = (void *)(gSaveBlock2Ptr) + sSaveSlotLayout[i].offset;
    gRamSaveSectorLocations[i].size = sSaveSlotLayout[i].size;

    for (i = SECTOR_ID_SAVEBLOCK1_START; i <= SECTOR_ID_SAVEBLOCK1_END; i++)
    {
        gRamSaveSectorLocations[i].data = (void *)(gSaveBlock1Ptr) + sSaveSlotLayout[i].offset;
        gRamSaveSectorLocations[i].size = sSaveSlotLayout[i].size;
    }

    for (; i <= SECTOR_ID_PKMN_STORAGE_END; i++) //setting i to SECTOR_ID_PKMN_STORAGE_START does not match
    {
        gRamSaveSectorLocations[i].data = (void *)(gPokemonStoragePtr) + sSaveSlotLayout[i].offset;
        gRamSaveSectorLocations[i].size = sSaveSlotLayout[i].size;
    }
}

u8 HandleSavingData(u8 saveType)
{
    u8 i;
    u32 *backupVar = gTrainerHillVBlankCounter;

    gTrainerHillVBlankCounter = NULL;
    UpdateSaveAddresses();
    switch (saveType)
    {
    case SAVE_HALL_OF_FAME_ERASE_BEFORE:
        // Unused. Erases the special save sectors (HOF, Trainer Hill, Recorded Battle)
        // before overwriting HOF.
        for (i = SECTOR_ID_HOF_1; i < SECTORS_COUNT; i++)
            EraseFlashSector(i);
        [[fallthrough]];
    case SAVE_HALL_OF_FAME:
        if (GetGameStat(GAME_STAT_ENTERED_HOF) < 999)
            IncrementGameStat(GAME_STAT_ENTERED_HOF);

        // Write the full save slot first
        CopyPartyAndObjectsToSave();
        WriteSaveSectorOrSlot(FULL_SAVE_SLOT, gRamSaveSectorLocations);

        // Save the Hall of Fame
        if (gHoFSaveBuffer != NULL)
        {
            u8 *tempAddr = (void *) gHoFSaveBuffer;
            HandleWriteSectorNBytes(SECTOR_ID_HOF_1, tempAddr, SECTOR_DATA_SIZE);
            HandleWriteSectorNBytes(SECTOR_ID_HOF_2, tempAddr + SECTOR_DATA_SIZE, SECTOR_DATA_SIZE);
        }
        break;
    case SAVE_NORMAL:
    default:
        CopyPartyAndObjectsToSave();
        WriteSaveSectorOrSlot(FULL_SAVE_SLOT, gRamSaveSectorLocations);
        break;
    case SAVE_LINK:
    case SAVE_EREADER: // Dummied, now duplicate of SAVE_LINK
        // Used by link / Battle Frontier
        // Write only SaveBlocks 1 and 2 (skips the PC)
        CopyPartyAndObjectsToSave();
        for (i = SECTOR_ID_SAVEBLOCK2; i <= SECTOR_ID_SAVEBLOCK1_END; i++)
            HandleReplaceSector(i, gRamSaveSectorLocations);
        for (i = SECTOR_ID_SAVEBLOCK2; i <= SECTOR_ID_SAVEBLOCK1_END; i++)
            WriteSectorSignatureByte_NoOffset(i, gRamSaveSectorLocations);
        break;
    case SAVE_OVERWRITE_DIFFERENT_FILE:
        // Erase Hall of Fame
        for (i = SECTOR_ID_HOF_1; i < SECTORS_COUNT; i++)
            EraseFlashSector(i);

        // Overwrite save slot
        CopyPartyAndObjectsToSave();
        WriteSaveSectorOrSlot(FULL_SAVE_SLOT, gRamSaveSectorLocations);
        break;
    }
    gTrainerHillVBlankCounter = backupVar;
    return 0;
}

u8 TrySavingData(u8 saveType)
{
    if (gFlashMemoryPresent != TRUE)
    {
        gSaveAttemptStatus = SAVE_STATUS_ERROR;
        return SAVE_STATUS_ERROR;
    }

    HandleSavingData(saveType);
    if (!gDamagedSaveSectors)
    {
        gSaveAttemptStatus = SAVE_STATUS_OK;
        return SAVE_STATUS_OK;
    }
    else
    {
        DoSaveFailedScreen(saveType);
        gSaveAttemptStatus = SAVE_STATUS_ERROR;
        return SAVE_STATUS_ERROR;
    }
}

bool8 LinkFullSave_Init(void)
{
    if (gFlashMemoryPresent != TRUE)
        return TRUE;
    UpdateSaveAddresses();
    CopyPartyAndObjectsToSave();
    RestoreSaveBackupVarsAndIncrement(gRamSaveSectorLocations);
    return FALSE;
}

bool8 LinkFullSave_WriteSector(void)
{
    u8 status = HandleWriteIncrementalSector(NUM_SECTORS_PER_SLOT, gRamSaveSectorLocations);
    if (gDamagedSaveSectors)
        DoSaveFailedScreen(SAVE_NORMAL);

    // In this case "error" either means that an actual error was encountered
    // or that the given max sector has been reached (meaning it has finished successfully).
    // If there was an actual error the save failed screen above will also be shown.
    if (status == SAVE_STATUS_ERROR)
        return TRUE;
    else
        return FALSE;
}

bool8 LinkFullSave_ReplaceLastSector(void)
{
    HandleReplaceSectorAndVerify(NUM_SECTORS_PER_SLOT, gRamSaveSectorLocations);
    if (gDamagedSaveSectors)
        DoSaveFailedScreen(SAVE_NORMAL);
    return FALSE;
}

bool8 LinkFullSave_SetLastSectorSignature(void)
{
    CopySectorSignatureByte(NUM_SECTORS_PER_SLOT, gRamSaveSectorLocations);
    if (gDamagedSaveSectors)
        DoSaveFailedScreen(SAVE_NORMAL);
    return FALSE;
}

bool8 WriteSaveBlock2(void)
{
    if (gFlashMemoryPresent != TRUE)
        return TRUE;

    UpdateSaveAddresses();
    CopyPartyAndObjectsToSave();
    RestoreSaveBackupVars(gRamSaveSectorLocations);

    // Because RestoreSaveBackupVars is called immediately prior, gIncrementalSectorId will always be 0 below,
    // so this function only saves the first sector (SECTOR_ID_SAVEBLOCK2)
    HandleReplaceSectorAndVerify(gIncrementalSectorId + 1, gRamSaveSectorLocations);
    return FALSE;
}

// Used in conjunction with WriteSaveBlock2 to write both for certain link saves.
// This will be called repeatedly in a task, writing each sector of SaveBlock1 incrementally.
// It returns TRUE when finished.
bool8 WriteSaveBlock1Sector(void)
{
    bool32 finished = FALSE;
    u16 sectorId = ++gIncrementalSectorId; // Because WriteSaveBlock2 will have been called prior, this will be SECTOR_ID_SAVEBLOCK1_START
    if (sectorId <= SECTOR_ID_SAVEBLOCK1_END)
    {
        // Write a single sector of SaveBlock1
        HandleReplaceSectorAndVerify(gIncrementalSectorId + 1, gRamSaveSectorLocations);
        WriteSectorSignatureByte(sectorId, gRamSaveSectorLocations);
    }
    else
    {
        // Beyond SaveBlock1, don't write the sector.
        // Does write 1 byte of the next sector's signature field, but as these
        // are the same for all valid sectors it doesn't matter.
        WriteSectorSignatureByte(sectorId, gRamSaveSectorLocations);
        finished = TRUE;
    }

    if (gDamagedSaveSectors)
        DoSaveFailedScreen(SAVE_LINK);

    return finished;
}

u8 LoadGameSave(u8 saveType)
{
    u8 status;

    if (gFlashMemoryPresent != TRUE)
    {
        gSaveFileStatus = SAVE_STATUS_NO_FLASH;
        return SAVE_STATUS_ERROR;
    }

    UpdateSaveAddresses();
    switch (saveType)
    {
    case SAVE_NORMAL:
    default:
        status = TryLoadSaveSlot(FULL_SAVE_SLOT, gRamSaveSectorLocations);
        CopyPartyAndObjectsFromSave();
        gSaveFileStatus = status;
        gGameContinueCallback = NULL;
        break;
    case SAVE_HALL_OF_FAME:
        if (gHoFSaveBuffer != NULL)
        {
            u8 *hofData = (u8 *) gHoFSaveBuffer;
            status = TryLoadSaveSector(SECTOR_ID_HOF_1, hofData, SECTOR_DATA_SIZE);
            if (status == SAVE_STATUS_OK)
                status = TryLoadSaveSector(SECTOR_ID_HOF_2, &hofData[SECTOR_DATA_SIZE], SECTOR_DATA_SIZE);
        }
        else
        {
            status = SAVE_STATUS_ERROR;
        }
        break;
    }

    return status;
}

u16 GetSaveBlocksPointersBaseOffset(void)
{
    u16 i, slotOffset;
    struct SaveSector *sector;

    sector = gReadWriteSector = &gSaveDataBuffer;
    if (gFlashMemoryPresent != TRUE)
        return 0;
    UpdateSaveAddresses();
    GetSaveValidStatus(gRamSaveSectorLocations);
    slotOffset = NUM_SECTORS_PER_SLOT * (gSaveCounter % NUM_SAVE_SLOTS);
    for (i = 0; i < NUM_SECTORS_PER_SLOT; i++)
    {
        ReadFlashSector(i + slotOffset, gReadWriteSector);

        // Base offset for SaveBlock2 is calculated using the trainer id
        if (gReadWriteSector->id == SECTOR_ID_SAVEBLOCK2)
            return sector->data[offsetof(struct SaveBlock2, playerTrainerId[0])] +
                   sector->data[offsetof(struct SaveBlock2, playerTrainerId[1])] +
                   sector->data[offsetof(struct SaveBlock2, playerTrainerId[2])] +
                   sector->data[offsetof(struct SaveBlock2, playerTrainerId[3])];
    }
    return 0;
}

u32 TryReadSpecialSaveSector(u8 sector, u8 *dst)
{
    s32 i;
    s32 size;
    u8 *savData;

    if (sector != SECTOR_ID_TRAINER_HILL && sector != SECTOR_ID_RECORDED_BATTLE)
        return SAVE_STATUS_ERROR;

    ReadFlash(sector, 0, (u8 *)&gSaveDataBuffer, SECTOR_SIZE);
    if (*(u32 *)(&gSaveDataBuffer.data[0]) != SPECIAL_SECTOR_SENTINEL)
        return SAVE_STATUS_ERROR;

    // Copies whole save sector except u32 counter
    i = 0;
    size = SECTOR_COUNTER_OFFSET - 1;
    savData = &gSaveDataBuffer.data[4]; // data[4] to skip past SPECIAL_SECTOR_SENTINEL
    for (; i <= size; i++)
        dst[i] = savData[i];
    return SAVE_STATUS_OK;
}

u32 TryWriteSpecialSaveSector(u8 sector, u8 *src)
{
    s32 i;
    s32 size;
    u8 *savData;
    void *savDataBuffer;

    if (sector != SECTOR_ID_TRAINER_HILL && sector != SECTOR_ID_RECORDED_BATTLE)
        return SAVE_STATUS_ERROR;

    savDataBuffer = &gSaveDataBuffer;
    *(u32 *)(savDataBuffer) = SPECIAL_SECTOR_SENTINEL;

    // Copies whole save sector except u32 counter
    i = 0;
    size = SECTOR_COUNTER_OFFSET - 1;
    savData = &gSaveDataBuffer.data[4]; // data[4] to skip past SPECIAL_SECTOR_SENTINEL
    for (; i <= size; i++)
        savData[i] = src[i];
    if (ProgramFlashSectorAndVerify(sector, savDataBuffer) != 0)
        return SAVE_STATUS_ERROR;
    return SAVE_STATUS_OK;
}

#define tState         data[0]
#define tTimer         data[1]
#define tInBattleTower data[2]

// Note that this is very different from TrySavingData(SAVE_LINK).
// Most notably it does save the PC data.
void Task_LinkFullSave(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    switch (tState)
    {
    case 0:
        gSoftResetDisabled = TRUE;
        tState = 1;
        break;
    case 1:
        SetLinkStandbyCallback();
        tState = 2;
        break;
    case 2:
        if (IsLinkTaskFinished())
        {
            if (!tInBattleTower)
                SaveMapView();
            tState = 3;
        }
        break;
    case 3:
        if (!tInBattleTower)
            SetContinueGameWarpStatusToDynamicWarp();
        LinkFullSave_Init();
        tState = 4;
        break;
    case 4:
        if (++tTimer == 5)
        {
            tTimer = 0;
            tState = 5;
        }
        break;
    case 5:
        if (LinkFullSave_WriteSector())
            tState = 6;
        else
            tState = 4; // Not finished, delay again
        break;
    case 6:
        LinkFullSave_ReplaceLastSector();
        tState = 7;
        break;
    case 7:
        if (!tInBattleTower)
            ClearContinueGameWarpStatus2();
        SetLinkStandbyCallback();
        tState = 8;
        break;
    case 8:
        if (IsLinkTaskFinished())
        {
            LinkFullSave_SetLastSectorSignature();
            tState = 9;
        }
        break;
    case 9:
        SetLinkStandbyCallback();
        tState = 10;
        break;
    case 10:
        if (IsLinkTaskFinished())
            tState++;
        break;
    case 11:
        if (++tTimer > 5)
        {
            gSoftResetDisabled = FALSE;
            DestroyTask(taskId);
        }
        break;
    }
}

static u32 SaveBlock3Size(u32 sectorId)
{
    s32 begin = sectorId * SAVE_BLOCK_3_CHUNK_SIZE;
    s32 end = (sectorId + 1) * SAVE_BLOCK_3_CHUNK_SIZE;
    return max(0, min(end, (s32)sizeof(gSaveblock3)) - begin);
}

static void CopyToSaveBlock3(u32 sectorId, struct SaveSector *sector)
{
    u32 size = SaveBlock3Size(sectorId);
    memcpy((u8 *)&gSaveblock3 + (sectorId * SAVE_BLOCK_3_CHUNK_SIZE), sector->saveBlock3Chunk, size);
}

static void CopyFromSaveBlock3(u32 sectorId, struct SaveSector *sector)
{
    u32 size = SaveBlock3Size(sectorId);
    memcpy(sector->saveBlock3Chunk, (u8 *)&gSaveblock3 + (sectorId * SAVE_BLOCK_3_CHUNK_SIZE), size);
}
