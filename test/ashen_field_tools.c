#include "global.h"
#include "ashen_field_tools.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_effect.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "item.h"
#include "overworld.h"
#include "script.h"
#include "task.h"
#include "constants/field_effects.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "pokemon.h"
#include "test/test.h"

// Ashen Requiem: GRAPPLE WINCH (Waterfall), REBREATHER (Dive), STORM LANTERN (Flash)

static void UseCaveMap(void)
{
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_GRANITE_CAVE_B1F), MAP_NUM(MAP_GRANITE_CAVE_B1F));
}

TEST("Ashen: the field tools are key items")
{
    EXPECT_EQ(GetItemPocket(ITEM_GRAPPLE_WINCH), POCKET_KEY_ITEMS);
    EXPECT_EQ(GetItemPocket(ITEM_REBREATHER), POCKET_KEY_ITEMS);
    EXPECT_EQ(GetItemPocket(ITEM_STORM_LANTERN), POCKET_KEY_ITEMS);
}

TEST("Ashen: a dark cave stays dark without the Storm Lantern")
{
    ClearBag();
    UseCaveMap();
    EXPECT(gMapHeader.cave);
    FlagClear(FLAG_SYS_USE_FLASH);
    SetDefaultFlashLevel();
    EXPECT_EQ(GetFlashLevel(), gMaxFlashLevel - 1);
    EXPECT(!FlagGet(FLAG_SYS_USE_FLASH));
}

TEST("Ashen: the Storm Lantern lights a dark cave")
{
    ClearBag();
    AddBagItem(ITEM_STORM_LANTERN, 1);
    UseCaveMap();
    FlagClear(FLAG_SYS_USE_FLASH);
    SetDefaultFlashLevel();
    EXPECT_EQ(GetFlashLevel(), 1);
    EXPECT(FlagGet(FLAG_SYS_USE_FLASH));
    ClearBag();
}

TEST("Ashen: the Storm Lantern does nothing outside caves")
{
    ClearBag();
    AddBagItem(ITEM_STORM_LANTERN, 1);
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_SALTGATE_DOCKS), MAP_NUM(MAP_SALTGATE_DOCKS));
    FlagClear(FLAG_SYS_USE_FLASH);
    SetDefaultFlashLevel();
    EXPECT_EQ(GetFlashLevel(), 0);
    EXPECT(!FlagGet(FLAG_SYS_USE_FLASH));
    ClearBag();
}

TEST("Ashen: the tool checks follow the bag")
{
    ClearBag();
    EXPECT(!AshenHasWaterfallTool());
    EXPECT(!AshenHasDiveTool());
    EXPECT(!AshenHasFlashTool());
    AddBagItem(ITEM_GRAPPLE_WINCH, 1);
    AddBagItem(ITEM_REBREATHER, 1);
    AddBagItem(ITEM_STORM_LANTERN, 1);
    EXPECT(AshenHasWaterfallTool());
    EXPECT(AshenHasDiveTool());
    EXPECT(AshenHasFlashTool());
    ClearBag();
}

TEST("Ashen: a POKeMON that knows SPORE LANTERN lights a dark cave")
{
    ClearBag();
    ZeroPlayerPartyMons();
    CreateMon(&gPlayerParty[0], SPECIES_PARAS, 20, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT(!AshenHasFlashTool());
    enum Move move = MOVE_SPORE_LANTERN;
    SetMonData(&gPlayerParty[0], MON_DATA_MOVE1, &move);
    EXPECT(AshenHasFlashTool());
    UseCaveMap();
    FlagClear(FLAG_SYS_USE_FLASH);
    SetDefaultFlashLevel();
    EXPECT_EQ(GetFlashLevel(), 1);
    ZeroPlayerPartyMons();
}

TEST("Ashen: the Rebreather dives with no POKeMON cut-in")
{
    ResetTasks();
    FieldEffectActiveListClear();
    UseCaveMap(); // not underwater, and the player stands on no dive tile, so no warp happens
    gFieldEffectArguments[0] = PARTY_SIZE;
    gFieldEffectArguments[1] = 1;
    FieldEffectStart(FLDEFF_USE_DIVE);
    RunTasks();
    RunTasks();
    RunTasks();
    EXPECT(!FieldEffectActiveListContains(FLDEFF_FIELD_MOVE_SHOW_MON_INIT));
    EXPECT(!FieldEffectActiveListContains(FLDEFF_FIELD_MOVE_SHOW_MON));
    // with a POKeMON this would still wait for its cut-in; the tool finishes at once
    EXPECT(!FieldEffectActiveListContains(FLDEFF_USE_DIVE));
    ResetTasks();
    FieldEffectActiveListClear();
    UnlockPlayerFieldControls();
}
