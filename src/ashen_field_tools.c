// Ashen Requiem: key items that stand in for the last three HMs.
//   GRAPPLE WINCH = Waterfall (GetInteractedWaterScript, EventScript_UseWaterfall)
//   REBREATHER    = Dive      (TrySetupDiveDownScript / TrySetupDiveEmergeScript, EventScript_UseDive*)
//   STORM LANTERN = Flash     (SetDefaultFlashLevel: dark caves start lit while it's in the bag)
// Like the RAFT, a tool works without the gym badge that unlocks the HM, and the field effects skip the
// POKéMON cut-in when their mon slot is PARTY_SIZE.
#include "global.h"
#include "safari_zone.h"
#include "ashen_field_tools.h"
#include "party_menu.h"
#include "pokemon.h"
#include "constants/moves.h"
#include "event_data.h"
#include "item.h"
#include "constants/items.h"
#include "follower_npc.h"
#include "overworld.h"
#include "region_map.h"
#include "main.h"

// SIGNAL FLARE (Fly): the bag (or SELECT) opens the fly map with this set; Task_UseFly then passes mon slot PARTY_SIZE
// to the fly-out effect (no POKeMON cut-in), and backing out of the map returns to the field.
COMMON_DATA bool8 gAshenFlyTool = 0;   // not EWRAM: the harness mailbox must stay the first EWRAM symbol (0x02000004)

bool32 AshenCanUseSignalFlare(void)
{
    if (GetSafariZoneFlag() && CannotEscapeSafari())   // the BREEDERS' PRESERVE: no flares
        return FALSE;
    return CheckFollowerNPCFlag(FOLLOWER_NPC_FLAG_CAN_LEAVE_ROUTE) && Overworld_MapTypeAllowsTeleportAndFly(gMapHeader.mapType);
}

void CB2_AshenOpenFlyMapWithFlare(void)
{
    gAshenFlyTool = TRUE;
    SetMainCallback2(CB2_OpenFlyMap);
}

bool32 AshenHasWaterfallTool(void)
{
    return CheckBagHasItem(ITEM_GRAPPLE_WINCH, 1);
}

bool32 AshenHasDiveTool(void)
{
    return CheckBagHasItem(ITEM_REBREATHER, 1);
}

bool32 AshenHasFlashTool(void)
{
    if (CheckBagHasItem(ITEM_STORM_LANTERN, 1))
        return TRUE;
    // Ashen Requiem: a party POKeMON that knows SPORE LANTERN lights dark caves too
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG)
         && MonKnowsMove(mon, MOVE_SPORE_LANTERN))
            return TRUE;
    }
    return FALSE;
}

u32 AshenCountBadges(void)
{
    u32 i, count = 0;

    for (i = FLAG_BADGE01_GET; i < FLAG_BADGE01_GET + NUM_BADGES; i++)
        count += FlagGet(i) ? 1 : 0;
    count += FlagGet(FLAG_BADGE09_GET) ? 1 : 0;
    count += FlagGet(FLAG_BADGE10_GET) ? 1 : 0;
    return count;
}
