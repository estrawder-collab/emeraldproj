#include "global.h"
#include "test/test.h"
#include "battle.h"
#include "data.h"
#include "item.h"
#include "pokemon.h"
#include "trainer_pools.h"
#include "battle_transition.h"
#include "constants/abilities.h"
#include "constants/battle_ai.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/opponents.h"
#include "constants/songs.h"
#include "constants/trainers.h"

// Ashen Requiem: the Cinderhall species on trainers' teams (tools/ashen/gen_newcomer_teams.py).
// A trainer generator that is re-run writes its teams back and the new kinds are gone again: these tests say so.
// Run with: make check TESTS="Ashen teams"

// A test build has its own small gTrainers (test/battle/trainer_control.party), so the game's real teams are
// compiled into this file from the same generated header src/data.c uses.
static const struct Trainer sGameTrainers[DIFFICULTY_COUNT][TRAINERS_COUNT] =
{
#include "../src/data/trainers.h"
};

static const struct Trainer *GameTrainer(u32 trainerId)
{
    return &sGameTrainers[DIFFICULTY_NORMAL][trainerId];
}

static bool32 IsCinderhall(u32 species)
{
    return species > SPECIES_CUSTOM_START && species < SPECIES_ASHEN_ORIGINALS_END
        && !gSpeciesInfo[species].isMegaEvolution && !gSpeciesInfo[species].isGigantamax;   // battle forms are not kinds
}

static u32 CountOnTeam(u32 trainerId, u32 species)
{
    const struct Trainer *trainer = GameTrainer(trainerId);
    u32 i, n = 0;

    for (i = 0; i < trainer->partySize; i++)
    {
        if (trainer->party[i].species == species)
            n++;
    }
    return n;
}

static u32 CinderhallOnTeam(u32 trainerId)
{
    const struct Trainer *trainer = GameTrainer(trainerId);
    u32 i, n = 0;

    for (i = 0; i < trainer->partySize; i++)
    {
        if (IsCinderhall(trainer->party[i].species))
            n++;
    }
    return n;
}

TEST("Ashen teams: every Cinderhall species but the PRESERVE's is on at least one trainer's team")
{
    u32 species, id, teams;

    for (species = SPECIES_CUSTOM_START + 1; species < SPECIES_ASHEN_ORIGINALS_END; species++)
    {
        if (!IsCinderhall(species))
            continue;
        // the BREEDERS' PRESERVE species (Dec 2026) live behind the farmhouse and nowhere else: no trainer has one
        if (species == SPECIES_BLOSSALOPE || species == SPECIES_LOAMOLE || species == SPECIES_MANAGROVE
         || species == SPECIES_SAPLYNX || species == SPECIES_NECTRILL || species == SPECIES_BEVELDAM)
            continue;
        teams = 0;
        for (id = 1; id < TRAINERS_COUNT; id++)
            teams += CountOnTeam(id, species) != 0;
        EXPECT_GE(teams, 1);
    }
}

TEST("Ashen teams: the route, postgame and rematch trainers have their new kind, once")
{
    static const u16 sTeams[][2] =
    {
        // ordinary trainers near each creature's home
        {TRAINER_RAILBRIDGE_DALE, SPECIES_BOLLERMIT}, {TRAINER_RAILBRIDGE_TIMMY, SPECIES_VOLEMBER},
        {TRAINER_RAILBRIDGE_EDWARD, SPECIES_RIVETPUP}, {TRAINER_RAILBRIDGE_KALEB, SPECIES_SHUTTABBY},
        {TRAINER_WITHERED_BRANDI, SPECIES_STRAWISP}, {TRAINER_WITHERED_DEREK, SPECIES_TOPIARCHIN},
        {TRAINER_GLASS_CELINA, SPECIES_VITRELK}, {TRAINER_GLASS_BRYAN, SPECIES_SLAGAPACE},
        {TRAINER_FURNACE_CREW_2, SPECIES_STOKROAK},
        {TRAINER_HIGHWAY_LUNG, SPECIES_PAPYRE}, {TRAINER_HIGHWAY_WYATT, SPECIES_TREADILLO}, {TRAINER_HIGHWAY_JAYLEN, SPECIES_MARMOLDER},
        {TRAINER_HIGHWAY_SOPHIE, SPECIES_STUBBLAZE},
        {TRAINER_FLOOD_PAT, SPECIES_BEACONCH}, {TRAINER_FLOOD_MYLES, SPECIES_GASKEEL}, {TRAINER_FLOOD_MARCEL, SPECIES_DERRICLAW},
        {TRAINER_FLOOD_TAMMY, SPECIES_CAPSTANCER}, {TRAINER_FLOOD_CALE, SPECIES_FUSELING},
        {TRAINER_FLOOD_VANESSA, SPECIES_VITRIARCH},
        {TRAINER_HOLLOW_DARIAN, SPECIES_MOURNAVEN}, {TRAINER_HOLLOW_BILLY, SPECIES_JARVA}, {TRAINER_HOLLOW_WOOD_SCOUT, SPECIES_EMBADGER}, {TRAINER_HOLLOW_WOOD_LYLE, SPECIES_MAZEQUILL},
        {TRAINER_CATACOMB_MARK, SPECIES_NOCTALLY},
        {TRAINER_PYLON_PHIL, SPECIES_OHMERON}, {TRAINER_PYLON_JENNA, SPECIES_WICKERVIX},
        {TRAINER_PYLON_DORAN, SPECIES_FURNAPACE}, {TRAINER_PYLON_MARIS, SPECIES_MORAYDUCT},
        {TRAINER_SPIRE_ROAD_KIRA, SPECIES_PURRVEIL}, {TRAINER_SPIRE_ROAD_HAYATE, SPECIES_SCARABLOOM},
        {TRAINER_SPIRE_ROAD_HOLM, SPECIES_CHARBROCK}, {TRAINER_SPIRE_ROAD_ROOK, SPECIES_CHALKULA},
        {TRAINER_SPIRE_ROAD_ELISE, SPECIES_KILNCHUCK},
        // both endings' casts of the postgame areas
        {TRAINER_REACH_VESTA, SPECIES_KLAXOWL}, {TRAINER_REACH_OKORO, SPECIES_KLAXOWL},
        {TRAINER_MIRE_BRACKEN, SPECIES_NEWTRON}, {TRAINER_MIRE_MARSH, SPECIES_NEWTRON},
        {TRAINER_CINDER_DREG, SPECIES_FERROCUR}, {TRAINER_CINDER_HOLT, SPECIES_FERROCUR},
        {TRAINER_RELAY_CINDER, SPECIES_REDACRANE}, {TRAINER_RELAY_ONEIL, SPECIES_REDACRANE},
        {TRAINER_BREAKWATER_FINCH, SPECIES_NETTLEBUOY}, {TRAINER_BREAKWATER_NELL, SPECIES_NETTLEBUOY},
        {TRAINER_UNDERTOW_CORM, SPECIES_HEARTHULK}, {TRAINER_UNDERTOW_SKIFF, SPECIES_SONANGLER},
        {TRAINER_WANTED_KOTA, SPECIES_WEIRGEON},      // the Spillway's engineer (MOST WANTED, both endings)
        // the leaders' rematch teams and WREN's gym team (lv 78-85: grown forms)
        {TRAINER_DEX_REMATCH, SPECIES_DERRICLAW}, {TRAINER_NADIA_REMATCH, SPECIES_FERROCUR}, {TRAINER_FERN_REMATCH, SPECIES_LABYRINTHORN},
        {TRAINER_BRAM_REMATCH, SPECIES_SMELTOAD}, {TRAINER_VESPER_REMATCH, SPECIES_PYRIGAMI}, {TRAINER_JUNO_AND_TAL_REMATCH, SPECIES_PHAROPOD},
        {TRAINER_OSRIC_REMATCH, SPECIES_LAMENTALON}, {TRAINER_SKYE_REMATCH, SPECIES_OHMERON}, {TRAINER_MARA_REMATCH, SPECIES_SCARABLOOM},
        {TRAINER_ILSE_REMATCH, SPECIES_PURRVEIL}, {TRAINER_WREN_1, SPECIES_TREADNOUGHT},
    };
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sTeams); i++)
    {
        EXPECT_EQ(CountOnTeam(sTeams[i][0], sTeams[i][1]), 1);
        EXPECT_EQ(CinderhallOnTeam(sTeams[i][0]), 1);     // one new kind a team, no more
    }
}

TEST("Ashen teams: the story fights are as they were tested (no Cinderhall species)")
{
    static const u16 sStory[] =
    {
        // the rival
        TRAINER_CORIN_PIER_LITWICK, TRAINER_CORIN_PIER_SHROODLE, TRAINER_CORIN_PIER_TINKATINK,
        TRAINER_CORIN_LANTERN_TINKATUFF, TRAINER_CORIN_LANTERN_LAMPENT, TRAINER_CORIN_TOWER_TINKATON, TRAINER_CORIN_TOWER_CHANDELURE,
        TRAINER_CORIN_CORE_TINKATON, TRAINER_CORIN_CORE_CHANDELURE,
        // the ten leaders
        TRAINER_DEX_HARROW_1, TRAINER_NADIA_KURZ_1, TRAINER_FERN_OKONKWO_1, TRAINER_BRAM_HOLLOWAY_1, TRAINER_VESPER_LANE_1,
        TRAINER_JUNO_AND_TAL_1, TRAINER_FATHER_OSRIC_1, TRAINER_SKYE_ARDEN_1, TRAINER_MARA_THANE_1, TRAINER_ILSE_MARROW_1,
        // the League
        TRAINER_ELITE_SABLE, TRAINER_ELITE_MOIRA, TRAINER_ELITE_VERA, TRAINER_ELITE_VARRICK, TRAINER_CHAMPION_AUREL,
    };
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sStory); i++)
        EXPECT_EQ(CinderhallOnTeam(sStory[i]), 0);
}

TEST("Ashen teams: a new kind on a team is at a level where that form exists")
{
    u32 id, i, j, families = 0;
    enum Species first;

    // the levels come from the game's own evolution data, so a family added later is checked too
    for (first = SPECIES_CUSTOM_START + 1; first < SPECIES_ASHEN_ORIGINALS_END; first++)
    {
        const struct Evolution *evos = GetSpeciesEvolutions(first);

        if (evos == NULL)
            continue;
        families++;
        for (id = 1; id < TRAINERS_COUNT; id++)
        {
            const struct Trainer *trainer = GameTrainer(id);

            for (i = 0; i < trainer->partySize; i++)
            {
                u32 species = trainer->party[i].species, level = trainer->party[i].lvl;

                // nobody keeps a first form past the level it evolves at ...
                if (species == first)
                    EXPECT_LT(level, evos[0].param);
                // ... and nobody fields a grown form below it
                for (j = 0; evos[j].method != EVOLUTIONS_END; j++)
                {
                    if (species == evos[j].targetSpecies)
                        EXPECT_GE(level, evos[j].param);
                }
            }
        }
    }
    EXPECT_EQ(families, 22);      // 14 two-form lines, 4 third stages, 4 late species with a first form
}

// The opening fight on the pier (docs/ashen_requiem/starters.md). The three starters are no clean type triangle
// (Ghost and Normal moves do nothing to each other, Poison nothing to Steel), so each side's moves are checked here.
static uq4_12_t MoveOnSpecies(enum Move move, enum Species species)
{
    enum Type t1 = GetSpeciesType(species, 0), t2 = GetSpeciesType(species, 1);
    uq4_12_t mod = GetTypeModifier(GetMoveType(move), t1);

    if (t2 != t1)
        mod = uq4_12_multiply(mod, GetTypeModifier(GetMoveType(move), t2));
    return mod;
}

TEST("Ashen teams: on the pier CORIN's POKeMON and each starter can hurt one another")
{
    static const u16 sFights[][3] = {      // the fight, your starter, CORIN's POKeMON
        {TRAINER_CORIN_PIER_LITWICK, SPECIES_LITWICK, SPECIES_TINKATINK},
        {TRAINER_CORIN_PIER_TINKATINK, SPECIES_TINKATINK, SPECIES_LITWICK},
        {TRAINER_CORIN_PIER_SHROODLE, SPECIES_SHROODLE, SPECIES_LITWICK},
    };
    u32 i, j;

    for (i = 0; i < ARRAY_COUNT(sFights); i++)
    {
        const struct Trainer *trainer = GameTrainer(sFights[i][0]);
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(sFights[i][1]);
        u32 species = trainer->party[0].species, level = trainer->party[0].lvl, attacks = 0;
        u32 size = trainer->partySize;      // a copy: EXPECT_* can't take a bit-field
        enum Move first = learnset[0].move;

        EXPECT_EQ(size, 1);
        EXPECT_EQ(species, sFights[i][2]);
        EXPECT_GE(level, 4);     // Lv 5 like your starter, or Lv 4 where his has the type edge
        EXPECT_LE(level, 5);
        // the move in your starter's first slot is an attack, and it does something to his POKeMON
        EXPECT_EQ(learnset[0].level, 1);
        EXPECT_NE(GetMoveCategory(first), DAMAGE_CATEGORY_STATUS);
        EXPECT_NE(MoveOnSpecies(first, sFights[i][2]), UQ_4_12(0.0));
        // every attack he has does something to your starter, he has at least one, and none is a stalling move
        for (j = 0; j < MAX_MON_MOVES; j++)
        {
            enum Move move = trainer->party[0].moves[j];

            if (move == MOVE_NONE)
                continue;
            EXPECT_NE(move, MOVE_MINIMIZE);
            if (GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS)
                continue;
            attacks++;
            EXPECT_NE(MoveOnSpecies(move, sFights[i][1]), UQ_4_12(0.0));
        }
        EXPECT_GE(attacks, 1);
    }
}

// the signature moves and abilities (test/battle/ashen_signatures.c) are shown off by four boss teams
static const struct TrainerMon *MonOnTeam(u32 trainerId, u32 species)
{
    const struct Trainer *trainer = GameTrainer(trainerId);
    u32 i;

    for (i = 0; i < trainer->partySize; i++)
    {
        if (trainer->party[i].species == species)
            return &trainer->party[i];
    }
    return NULL;
}

static bool32 TrainerMonKnows(const struct TrainerMon *mon, enum Move move)
{
    u32 i;

    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        if (mon->moves[i] == move)
            return TRUE;
    }
    return FALSE;
}

TEST("Ashen teams: four boss teams carry a signature move or ability")
{
    const struct TrainerMon *crow = MonOnTeam(TRAINER_OSRIC_REMATCH, SPECIES_LAMENTALON);
    const struct TrainerMon *hound = MonOnTeam(TRAINER_NADIA_REMATCH, SPECIES_FERROCUR);
    const struct TrainerMon *hedge = MonOnTeam(TRAINER_FERN_REMATCH, SPECIES_LABYRINTHORN);
    const struct TrainerMon *warden = MonOnTeam(TRAINER_UNDERTOW_CORM, SPECIES_HEARTHULK);

    EXPECT(crow != NULL && hound != NULL && hedge != NULL && warden != NULL);
    EXPECT(TrainerMonKnows(crow, MOVE_DIRGE));
    EXPECT(TrainerMonKnows(hound, MOVE_DERAIL));
    EXPECT_EQ(hedge->ability, ABILITY_BRAMBLE);
    // the warden: a Core Shard's boost with none of its burn
    EXPECT_EQ(warden->ability, ABILITY_LEAD_LINED);
    EXPECT_EQ(GetItemHoldEffect(warden->heldItem), HOLD_EFFECT_ASHEN_CORE_SHARD);
    EXPECT(TrainerMonKnows(warden, MOVE_SCRAM));
}
