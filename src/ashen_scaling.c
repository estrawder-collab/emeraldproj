// Ashen Requiem: LEVEL SCALING (OPTION > LEVELS, Jan 2027). VAR_ASHEN_SETTINGS bits 0-1: 0 FIXED (the levels as built),
// 1 BADGES (anything built below your badge tier is raised to it, never lowered), 2 TEAM (trainers and wild POKeMON follow
// your strongest POKeMON, up or down, never over the level cap). Trainers keep the gaps inside their team; a raised one
// evolves the way a trainer's would and, when its moves weren't hand-picked, knows the moves of its new level.
// Off in the postgame (the Champion's cap is gone and the postgame has its own bands), off when a rematch / the daily
// bout / the Circuit has already set the levels (gAshenRematchLevel), and only on our own maps. No EWRAM data.
#include "global.h"
#include "ashen_rematch.h"
#include "caps.h"
#include "data.h"
#include "event_data.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/map_groups.h"
#include "constants/trainers.h"

enum { ASHEN_LEVELS_FIXED, ASHEN_LEVELS_BADGES, ASHEN_LEVELS_TEAM };

enum Species AshenEvolveForLevel(enum Species species, u32 level); // ashen_rematch.c
bool32 AshenIsPatrolTrainer(const struct Trainer *trainer); // ashen_factions.c

u32 AshenScalingMode(void)
{
    u32 mode = VarGet(VAR_ASHEN_SETTINGS) & 3;
    if (mode > ASHEN_LEVELS_TEAM || FlagGet(FLAG_IS_CHAMPION))
        return ASHEN_LEVELS_FIXED;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS))
        return ASHEN_LEVELS_FIXED;
    return mode;
}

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
    return top ? top : 5;
}

static bool32 IsBossClass(u32 trainerClass)
{
    switch (trainerClass)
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
        return TRUE;
    default:
        return FALSE;
    }
}

static s32 Clamp(s32 level, s32 cap)
{
    if (level > cap)
        level = cap;
    if (level > MAX_LEVEL)
        level = MAX_LEVEL;
    if (level < 2)
        level = 2;
    return level;
}

// How far to move a trainer whose strongest POKeMON is `top` (0 = leave it)
static s32 TrainerShift(u32 top, u32 trainerClass)
{
    u32 mode = AshenScalingMode(), cap = GetCurrentLevelCap();
    s32 want;
    bool32 boss = IsBossClass(trainerClass);

    if (mode == ASHEN_LEVELS_BADGES)
    {
        want = boss ? (s32)cap : (s32)cap - 3;
        return want > (s32)top ? want - (s32)top : 0;
    }
    if (mode == ASHEN_LEVELS_TEAM)
    {
        s32 you = min(PlayerTopLevel(), cap);
        want = boss ? you + 1 : you - 2;
        return Clamp(want, cap) - (s32)top;
    }
    return 0;
}

// After CreateNPCTrainerPartyFromTrainer built the foe's party
void AshenScaleTrainerParty(struct Pokemon *party, u32 count, const struct Trainer *trainer, const u32 *monIndices)
{
    u32 i, top = 0, cap = GetCurrentLevelCap();
    s32 shift;

    bool32 patrol = AshenIsPatrolTrainer(trainer);   // FACTIONS: HALCYON patrols always meet you at your level

    if (gAshenRematchLevel != 0 || (!patrol && AshenScalingMode() == ASHEN_LEVELS_FIXED))
        return;
    for (i = 0; i < count; i++)
        if (GetMonData(&party[i], MON_DATA_SPECIES) != SPECIES_NONE && GetMonData(&party[i], MON_DATA_LEVEL) > top)
            top = GetMonData(&party[i], MON_DATA_LEVEL);
    if (patrol)
    {
        s32 want = Clamp((s32)min(PlayerTopLevel(), cap) - 1, cap);
        shift = want > (s32)top ? want - (s32)top : 0;
    }
    else
        shift = TrainerShift(top, trainer->trainerClass);
    if (shift == 0)
        return;
    for (i = 0; i < count; i++)
    {
        struct Pokemon *mon = &party[i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES), evolved;
        u32 old, level, exp, hp;
        bool32 handPicked = trainer->party[monIndices[i]].moves[0] != MOVE_NONE;

        if (species == SPECIES_NONE)
            continue;
        old = GetMonData(mon, MON_DATA_LEVEL);
        level = Clamp((s32)old + shift, max(cap, old));
        if (level == old)
            continue;
        evolved = species;
        if (level > old)
            evolved = AshenEvolveForLevel(species, level);
        if (evolved != species)
        {
            u8 nick[POKEMON_NAME_BUFFER_SIZE];
            GetMonData(mon, MON_DATA_NICKNAME, nick);
            if (StringCompare(nick, GetSpeciesName(species)) == 0)
                SetMonData(mon, MON_DATA_NICKNAME, GetSpeciesName(evolved));
            SetMonData(mon, MON_DATA_SPECIES, &evolved);
        }
        exp = gExperienceTables[gSpeciesInfo[evolved].growthRate][level];
        SetMonData(mon, MON_DATA_EXP, &exp);
        SetMonData(mon, MON_DATA_LEVEL, &level);
        if (!handPicked && level > old)
            GiveMonInitialMoveset(mon);
        CalculateMonStats(mon);
        hp = GetMonData(mon, MON_DATA_MAX_HP);
        SetMonData(mon, MON_DATA_HP, &hp);
    }
}

// ChooseWildMonLevel: `tableMax` = the highest level on that list (or the slot's own for fishing / hidden)
u32 AshenScaleWildLevel(u32 level, u32 tableMax)
{
    u32 mode = AshenScalingMode(), cap = GetCurrentLevelCap();
    s32 want;

    if (mode == ASHEN_LEVELS_BADGES)
    {
        want = (s32)cap - 5;
        if (want > (s32)tableMax)
            return Clamp((s32)level + want - (s32)tableMax, cap);
        return level;
    }
    if (mode == ASHEN_LEVELS_TEAM)
    {
        want = (s32)min(PlayerTopLevel(), cap) - 3;
        return Clamp((s32)level + want - (s32)tableMax, cap);
    }
    return level;
}
