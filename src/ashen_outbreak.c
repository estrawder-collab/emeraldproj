// Ashen Requiem: DAILY MASS OUTBREAKS. Each RTC day one route the story has opened swarms with one of its rarer POKeMON
// (land slots 4-11 of its wild table, a level above the route's best). Uses the engine's own outbreak fields in
// SaveBlock1, so the overworld spawner (CreateEnemyPartyOWE) makes 40% of the route's grass spawns that species. Rolled on
// map load when the day changes (VAR_ASHEN_OUTBREAK_DAY = day + 1). The PRESS NEWSBOYS read it out (AshenOutbreakBuffer).
// No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "mass_outbreak.h"
#include "overworld.h"
#include "pokemon.h"
#include "region_map.h"
#include "rtc.h"
#include "string_util.h"
#include "wild_encounter.h"
#include "constants/map_groups.h"
#include "constants/maps.h"
#include "constants/vars.h"

struct AshenOutbreakRoute { u8 group, num, minStory; };

#define R(map, story) {MAP_GROUP(map), MAP_NUM(map), story}
static const struct AshenOutbreakRoute sRoutes[] = {
    R(MAP_OLD_RAIL_BRIDGE, 4), R(MAP_WITHERED_WALK, 8), R(MAP_GLASSFIELDS, 11), R(MAP_OLD_HIGHWAY, 15),
    R(MAP_FLOODGATE_ROAD, 20), R(MAP_HOLLOW_ROAD, 23), R(MAP_HOLLOW_WOOD, 23), R(MAP_PYLON_WALK, 26),
    R(MAP_SPIRE_ROAD, 30), R(MAP_NORTH_REACH, 39), R(MAP_MIREWOOD, 39),
};
#undef R

static const struct WildPokemonInfo *LandInfo(u8 group, u8 num)
{
    u32 i, t;
    for (i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup != group || gWildMonHeaders[i].mapNum != num)
            continue;
        for (t = 0; t < TIMES_OF_DAY_COUNT; t++)
            if (gWildMonHeaders[i].encounterTypes[t].landMonsInfo != NULL)
                return gWildMonHeaders[i].encounterTypes[t].landMonsInfo;
        return NULL;
    }
    return NULL;
}

static u32 Mix(u32 x)
{
    x ^= x >> 16; x *= 0x7FEB352D; x ^= x >> 15; x *= 0x846CA68B; x ^= x >> 16;
    return x;
}

void AshenOutbreakOnMapLoad(void)
{
    u32 i, n = 0, day, story = VarGet(VAR_ASHEN_STORY), h, maxLv = 0, slot, k;
    const struct AshenOutbreakRoute *pick[ARRAY_COUNT(sRoutes)];
    const struct WildPokemonInfo *info;
    struct Pokemon mon;
    enum Species species;
    struct MassOutbreak ob = {0};

    RtcCalcLocalTime();
    day = (u16)gLocalTime.days;
    if (VarGet(VAR_ASHEN_OUTBREAK_DAY) == day + 1 && IsMassOutbreakActive())
        return;
    VarSet(VAR_ASHEN_OUTBREAK_DAY, day + 1);
    ZeroMassOutbreak();
    for (i = 0; i < ARRAY_COUNT(sRoutes); i++)
        if (story >= sRoutes[i].minStory && LandInfo(sRoutes[i].group, sRoutes[i].num) != NULL)
            pick[n++] = &sRoutes[i];
    if (n == 0)
        return;
    h = Mix(day * 0x9E3779B1 + 0x1234);
    k = h % n;
    info = LandInfo(pick[k]->group, pick[k]->num);
    for (i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
        if (info->wildPokemon[i].maxLevel > maxLv)
            maxLv = info->wildPokemon[i].maxLevel;
    slot = 4 + (Mix(h) % (NUM_LAND_MONS_CLASSIC_ENCOUNTER_SLOTS - 4)); // the classic slots only: the same pick as before the new row
    species = info->wildPokemon[slot].species;
    if (species == SPECIES_NONE)
        return;
    if (maxLv < MAX_LEVEL)
        maxLv++;
    CreateMon(&mon, species, maxLv, 0, OTID_STRUCT_PLAYER_ID);
    GiveMonInitialMoveset(&mon); // CreateMon leaves the move slots empty
    ob.species = species;
    ob.level = maxLv;
    for (i = 0; i < MAX_MON_MOVES; i++)
        ob.moves[i] = GetMonData(&mon, MON_DATA_MOVE1 + i);
    ob.probability = 40;
    ob.duration = 2;
    ob.location = (pick[k]->group << 8) | pick[k]->num;
    StartMassOutbreak(ob);
}

// VAR_RESULT = TRUE if a swarm is on; gStringVar1 = species, gStringVar2 = the place
void AshenOutbreakBuffer(void)
{
    gSpecialVar_Result = IsMassOutbreakActive() && gSaveBlock1Ptr->outbreakPokemonSpecies != SPECIES_NONE;
    if (!gSpecialVar_Result)
        return;
    StringCopy(gStringVar1, GetSpeciesName(gSaveBlock1Ptr->outbreakPokemonSpecies));
    GetMapName(gStringVar2, Overworld_GetMapHeaderByGroupAndId(gSaveBlock1Ptr->outbreakLocationMapGroup,
               gSaveBlock1Ptr->outbreakLocationMapNum)->regionMapSectionId, 0);
}
