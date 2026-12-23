// (named ashen_rentals.c, not ashen_circuit_rentals.c: its EWRAM data must link after ashen_harness.o, whose mailbox must be the first EWRAM symbol)
// Ashen Requiem: CIRCUIT RENTALS (tools/ashen/gen_circuit_rentals.py). LIORA's third mode: three borrowed POKeMON
// (lv 85, drawn from a pool of strong ones at the start of the run). The player's own party is swapped out only for the
// length of each battle (AshenCircuitRentalIn right before trainerbattle, AshenCircuitRentalOut first thing after), so
// the save never holds the rentals; they gain no Exp (BattleTypeAllowsExp).
#include "global.h"
#include "event_data.h"
#include "item.h"
#include "pokemon.h"
#include "random.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/species.h"

#define RENTAL_COUNT 3
#define RENTAL_LEVEL 85

static const u16 sRentalPool[] = {
    SPECIES_GARCHOMP, SPECIES_METAGROSS, SPECIES_SALAMENCE, SPECIES_TYRANITAR, SPECIES_DRAGONITE, SPECIES_GYARADOS,
    SPECIES_LUCARIO, SPECIES_GENGAR, SPECIES_ALAKAZAM, SPECIES_SCIZOR, SPECIES_HERACROSS, SPECIES_MAMOSWINE,
    SPECIES_ROTOM_WASH, SPECIES_VOLCARONA, SPECIES_HYDREIGON, SPECIES_EXCADRILL, SPECIES_CHANDELURE, SPECIES_HAXORUS,
    SPECIES_GOODRA, SPECIES_TOXAPEX, SPECIES_CORVIKNIGHT, SPECIES_DRAGAPULT, SPECIES_KINGAMBIT, SPECIES_BAXCALIBUR,
    SPECIES_TOGEKISS, SPECIES_ARCANINE, SPECIES_MILOTIC, SPECIES_WEAVILE, SPECIES_MAGNEZONE, SPECIES_GALLADE,
    SPECIES_GARDEVOIR, SPECIES_BLAZIKEN, SPECIES_SWAMPERT, SPECIES_SCEPTILE, SPECIES_INFERNAPE, SPECIES_GRENINJA,
    SPECIES_SYLVEON, SPECIES_SNORLAX, SPECIES_LAPRAS, SPECIES_AERODACTYL, SPECIES_KROOKODILE, SPECIES_BISHARP,
};
static const u16 sRentalItems[] = {
    ITEM_LEFTOVERS, ITEM_LIFE_ORB, ITEM_SITRUS_BERRY, ITEM_CHOICE_SCARF, ITEM_FOCUS_SASH, ITEM_EXPERT_BELT,
    ITEM_ASSAULT_VEST, ITEM_WEAKNESS_POLICY, ITEM_LUM_BERRY, ITEM_CHOICE_BAND,
};

static EWRAM_DATA struct Pokemon sRentalBackup[PARTY_SIZE] = {0};
static EWRAM_DATA bool8 sRentalSwapped = FALSE;
static EWRAM_DATA u16 sRentalSpecies[RENTAL_COUNT] = {0};
static EWRAM_DATA u16 sRentalItem[RENTAL_COUNT] = {0};
static EWRAM_DATA u32 sRentalPersonality[RENTAL_COUNT] = {0};

bool32 AshenCircuitRentalActive(void)
{
    return sRentalSwapped;
}

// Draws the run's three rentals; their names go into STR_VAR_1-3.
void AshenCircuitRentalDraw(void)
{
    u32 i, j;
    u8 *const bufs[RENTAL_COUNT] = {gStringVar1, gStringVar2, gStringVar3};
    for (i = 0; i < RENTAL_COUNT; i++)
    {
        u16 sp;
        do
        {
            sp = sRentalPool[Random() % ARRAY_COUNT(sRentalPool)];
            for (j = 0; j < i && sRentalSpecies[j] != sp; j++)
                ;
        } while (j < i);
        sRentalSpecies[i] = sp;
        sRentalItem[i] = sRentalItems[Random() % ARRAY_COUNT(sRentalItems)];
        sRentalPersonality[i] = Random32();
        StringCopy(bufs[i], GetSpeciesName(sp));
    }
}

void AshenCircuitRentalIn(void)
{
    u32 i, s;
    if (sRentalSwapped || sRentalSpecies[0] == SPECIES_NONE)
        return;
    for (i = 0; i < PARTY_SIZE; i++)
        sRentalBackup[i] = gPlayerParty[i];
    ZeroPlayerPartyMons();
    for (i = 0; i < RENTAL_COUNT; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        u32 iv = 24;
        CreateMon(mon, sRentalSpecies[i], RENTAL_LEVEL, sRentalPersonality[i], OTID_STRUCT_PLAYER_ID);
        GiveMonInitialMoveset(mon); // CreateMon leaves the move slots empty
        for (s = 0; s < NUM_STATS; s++)
            SetMonData(mon, MON_DATA_HP_IV + s, &iv);
        SetMonData(mon, MON_DATA_HELD_ITEM, &sRentalItem[i]);
        CalculateMonStats(mon);
    }
    CalculatePlayerPartyCount();
    sRentalSwapped = TRUE;
}

void AshenCircuitRentalOut(void)
{
    u32 i;
    if (!sRentalSwapped)
        return;
    for (i = 0; i < PARTY_SIZE; i++)
        gPlayerParty[i] = sRentalBackup[i];
    CalculatePlayerPartyCount();
    sRentalSwapped = FALSE;
}

// Forget the run's rentals (a new run draws again)
void AshenCircuitRentalClear(void)
{
    AshenCircuitRentalOut();
    sRentalSpecies[0] = SPECIES_NONE;
}
