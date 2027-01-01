// Ashen Requiem: mid-game rematches. A route trainer you've already beaten offers a rematch once your team has
// outgrown theirs (top level 6+ above their strongest). Their team is raised to just under yours: levels ramp up to
// (your top level - 2, never over the level cap), each POKeMON evolves the way a trainer's would by then, and gets the
// moves it would know at its new level. Only ordinary outdoor trainers on our maps (intro text, no follow-up script,
// one opponent); leaders, Elites, rivals and boss classes never rematch this way.
#include "global.h"
#include "battle_setup.h"
#include "caps.h"
#include "data.h"
#include "event_data.h"
#include "overworld.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/trainers.h"
#include "constants/map_groups.h"

COMMON_DATA u8 gAshenRematchLevel = 0;   // 0 = not a rematch; else the strongest POKeMON's new level

#define ASHEN_REMATCH_GAP 6

static u32 PlayerTopLevel(void)
{
    u32 i, top = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        if (GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
            continue;
        if (GetMonData(mon, MON_DATA_LEVEL) > top)
            top = GetMonData(mon, MON_DATA_LEVEL);
    }
    return top;
}

static u32 TrainerTopLevel(u16 trainerId)
{
    const struct Trainer *trainer = GetTrainerStructFromId(trainerId);
    u32 i, top = 0;
    for (i = 0; i < trainer->partySize; i++)
    {
        if (trainer->party[i].lvl > top)
            top = trainer->party[i].lvl;
    }
    return top;
}

static bool32 IsRematchClass(u16 trainerId)
{
    switch (GetTrainerClassFromId(trainerId))
    {
    case TRAINER_CLASS_LEADER:
    case TRAINER_CLASS_ELITE_FOUR:
    case TRAINER_CLASS_CHAMPION:
    case TRAINER_CLASS_RIVAL:
    case TRAINER_CLASS_MAGMA_LEADER:
    case TRAINER_CLASS_AQUA_LEADER:
    case TRAINER_CLASS_MAGMA_ADMIN:
    case TRAINER_CLASS_AQUA_ADMIN:
    case TRAINER_CLASS_CHANNELER_FRLG:
    case TRAINER_CLASS_LEADER_FRLG:
    case TRAINER_CLASS_ELITE_FOUR_FRLG:
    case TRAINER_CLASS_CHAMPION_FRLG:
        return FALSE;
    default:
        return TRUE;
    }
}

#define ASHEN_REMATCH_CEILING 82

static u32 RematchTarget(void)
{
    u32 target = PlayerTopLevel();
    u32 cap = GetCurrentLevelCap();
    target = (target > 2) ? target - 2 : 1;
    if (target > cap)
        target = cap;
    if (target > ASHEN_REMATCH_CEILING)    // route trainers stay under the postgame bosses (lv 84-90)
        target = ASHEN_REMATCH_CEILING;
    return target;
}

// The trainer in TRAINER_BATTLE_PARAM is beaten: may they offer a rematch?
bool32 AshenRematchAvailable(void)
{
    u16 trainerId = TRAINER_BATTLE_PARAM.opponentA;

    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS))
        return FALSE;
    if (!IsMapTypeOutdoors(gMapHeader.mapType))
        return FALSE;
    if (TRAINER_BATTLE_PARAM.introTextA == NULL || TRAINER_BATTLE_PARAM.continueScript
     || TRAINER_BATTLE_PARAM.opponentB != 0 || TRAINER_BATTLE_PARAM.isRematch || TRAINER_BATTLE_PARAM.earlyRival)
        return FALSE;
    if (trainerId == 0 || !IsRematchClass(trainerId))
        return FALSE;
    return RematchTarget() >= TrainerTopLevel(trainerId) + ASHEN_REMATCH_GAP - 2;
}

// Script: the player said yes.
void AshenRematchArm(void)
{
    gAshenRematchLevel = RematchTarget();
}

enum Species AshenEvolveForLevel(enum Species species, u32 level);
static enum Species EvolveForLevel(enum Species species, u32 level)
{
    u32 step, i;
    for (step = 0; step < 3; step++)
    {
        const struct Evolution *evo = GetSpeciesEvolutions(species);
        enum Species next = SPECIES_NONE;
        if (evo == NULL)
            break;
        for (i = 0; evo[i].method != EVOLUTIONS_END; i++)
        {
            bool32 ok = FALSE;
            if (evo[i].method == EVO_LEVEL)
                ok = (evo[i].param != 0) ? (level >= evo[i].param) : (level >= 36);
            else if (evo[i].method == EVO_ITEM || evo[i].method == EVO_TRADE)
                ok = (level >= 36);
            if (ok && evo[i].targetSpecies != SPECIES_NONE)
            {
                next = evo[i].targetSpecies;
                break;
            }
        }
        if (next == SPECIES_NONE)
            break;
        species = next;
    }
    return species;
}

// After the opposing party is built (CreateNPCTrainerPartyFromTrainer): raise it for a rematch. One-shot.
void AshenRematchApplyToParty(struct Pokemon *party, u32 count)
{
    u32 i, target = gAshenRematchLevel;

    if (target == 0)
        return;
    gAshenRematchLevel = 0;
    for (i = 0; i < count; i++)
    {
        struct Pokemon *mon = &party[i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);
        u32 level, exp, hp;
        s32 ramp = (s32)target - (s32)(count - 1 - i);

        if (species == SPECIES_NONE)
            continue;
        level = GetMonData(mon, MON_DATA_LEVEL);
        if (ramp > (s32)level)
            level = ramp;
        if (level > MAX_LEVEL)
            level = MAX_LEVEL;
        {
            enum Species evolved = EvolveForLevel(species, level);
            if (evolved != species)
            {
                u8 nick[POKEMON_NAME_BUFFER_SIZE];
                GetMonData(mon, MON_DATA_NICKNAME, nick);
                if (StringCompare(nick, GetSpeciesName(species)) == 0)   // not nicknamed: take the new name
                    SetMonData(mon, MON_DATA_NICKNAME, GetSpeciesName(evolved));
                species = evolved;
            }
        }
        SetMonData(mon, MON_DATA_SPECIES, &species);
        exp = gExperienceTables[gSpeciesInfo[species].growthRate][level];
        SetMonData(mon, MON_DATA_EXP, &exp);
        SetMonData(mon, MON_DATA_LEVEL, &level);
        GiveMonInitialMoveset(mon);
        CalculateMonStats(mon);
        hp = GetMonData(mon, MON_DATA_MAX_HP);
        SetMonData(mon, MON_DATA_HP, &hp);
    }
}

// shared with ashen_scaling.c
enum Species AshenEvolveForLevel(enum Species species, u32 level)
{
    return EvolveForLevel(species, level);
}
