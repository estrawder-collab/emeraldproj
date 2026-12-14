// Ashen Requiem: the ROAMING LEGEND (tools/ashen/gen_roamer.py writes the map objects and scripts). From story 39 one
// legendary roams ten routes: SPECTRIER after the Burn, GLASTRIER after the Seal (lv 70). It stays on its route until
// you've been there and left (or it got away from a battle); then it moves on to another. The DexNav's top bar says
// where it is. VAR_ASHEN_ROAMER (0x4064): bits 0-3 route, bit 4 placed, bit 5 caught, bit 6 you were on its route.
// No EWRAM data here (this file links before ashen_harness.c).
#include "global.h"
#include "event_data.h"
#include "overworld.h"
#include "random.h"
#include "region_map.h"
#include "string_util.h"
#include "pokemon.h"
#include "constants/characters.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/species.h"
#include "constants/vars.h"

#define ROAM_PLACED  (1 << 4)
#define ROAM_CAUGHT  (1 << 5)
#define ROAM_VISITED (1 << 6)

static const u16 sRoamMaps[] = {
    MAP_WITHERED_WALK, MAP_GLASSFIELDS, MAP_OLD_HIGHWAY, MAP_FLOODGATE_ROAD, MAP_HOLLOW_ROAD,
    MAP_PYLON_WALK, MAP_SPIRE_ROAD, MAP_NORTH_REACH, MAP_MIREWOOD, MAP_OLD_RAIL_BRIDGE,
};
#define ROAM_COUNT ARRAY_COUNT(sRoamMaps)

static bool32 RoamerActive(void)
{
    return VarGet(VAR_ASHEN_STORY) >= 39 && !(VarGet(VAR_ASHEN_ROAMER) & ROAM_CAUGHT);
}

u32 AshenRoamerSpecies(void)
{
    return FlagGet(FLAG_REQUIEM_SEAL) ? SPECIES_GLASTRIER : SPECIES_SPECTRIER;
}

static bool32 OnRoamerMap(u32 v)
{
    u16 m = sRoamMaps[v & 0xF];
    return gSaveBlock1Ptr->location.mapGroup == (m >> 8) && gSaveBlock1Ptr->location.mapNum == (m & 0xFF);
}

static u32 Relocate(u32 v)
{
    u32 old = v & 0xF, n = Random() % (ROAM_COUNT - 1);
    if (n >= old)
        n++;
    return (v & ~0x4F) | n | ROAM_PLACED;
}

// every map load, before the map's ON_TRANSITION script
void AshenRoamerOnMapLoad(void)
{
    u32 v;
    if (!RoamerActive())
        return;
    VarSet(VAR_OBJ_GFX_ID_D, OBJ_EVENT_MON + AshenRoamerSpecies());
    v = VarGet(VAR_ASHEN_ROAMER);
    if (!(v & ROAM_PLACED))
        v = Relocate(v | 0xF);
    else if ((v & ROAM_VISITED) && !OnRoamerMap(v))
        v = Relocate(v);
    if (OnRoamerMap(v))
        v |= ROAM_VISITED;
    VarSet(VAR_ASHEN_ROAMER, v);
}

// VAR_RESULT = TRUE if the legend is on this map now
void AshenRoamerHere(void)
{
    gSpecialVar_Result = RoamerActive() && (VarGet(VAR_ASHEN_ROAMER) & ROAM_PLACED) && OnRoamerMap(VarGet(VAR_ASHEN_ROAMER));
}

// it got away: off to another route (it won't be back here until you've left)
void AshenRoamerFled(void)
{
    VarSet(VAR_ASHEN_ROAMER, Relocate(VarGet(VAR_ASHEN_ROAMER)));
}

void AshenRoamerCaught(void)
{
    VarSet(VAR_ASHEN_ROAMER, VarGet(VAR_ASHEN_ROAMER) | ROAM_CAUGHT);
}

// for the DexNav's top bar: TRUE and dst = "SPECTRIER: HOLLOW ROAD" while it roams
bool32 AshenRoamerHint(u8 *dst)
{
    u32 v = VarGet(VAR_ASHEN_ROAMER);
    u16 m;
    const struct MapHeader *header;
    if (!RoamerActive() || !(v & ROAM_PLACED))
        return FALSE;
    m = sRoamMaps[v & 0xF];
    header = Overworld_GetMapHeaderByGroupAndId(m >> 8, m & 0xFF);
    dst = StringCopy(dst, GetSpeciesName(AshenRoamerSpecies()));
    *dst++ = CHAR_COLON;
    *dst++ = CHAR_SPACE;
    GetMapName(dst, header->regionMapSectionId, 0);
    return TRUE;
}
