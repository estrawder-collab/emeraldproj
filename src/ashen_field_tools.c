// Ashen Requiem: key items that stand in for the last three HMs.
//   GRAPPLE WINCH = Waterfall (GetInteractedWaterScript, EventScript_UseWaterfall)
//   REBREATHER    = Dive      (TrySetupDiveDownScript / TrySetupDiveEmergeScript, EventScript_UseDive*)
//   STORM LANTERN = Flash     (SetDefaultFlashLevel: dark caves start lit while it's in the bag)
// Like the RAFT, a tool works without the gym badge that unlocks the HM, and the field effects skip the
// POKéMON cut-in when their mon slot is PARTY_SIZE.
#include "global.h"
#include "ashen_field_tools.h"
#include "item.h"
#include "constants/items.h"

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
    return CheckBagHasItem(ITEM_STORM_LANTERN, 1);
}
