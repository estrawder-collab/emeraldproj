#include "global.h"
#include "event_data.h"
#include "overworld.h"
#include "constants/vars.h"
#include "test/test.h"

// Ashen Requiem: VAR_ASHEN_TOGGLES (0x406E) holds the Geiger counter's switch (bit 0), the Repel Censer's (bit 1) and
// whatever else is filed there later. The engine also knows that number as FireRed's Safari Zone gate scene and used
// to clear it, whatever the build, after Fly, Teleport, an escape rope, a whiteout and on CONTINUE (src/overworld.c):
// the counter and the censer went out without a word. (The whiteout and CONTINUE paths are checked in the running
// game: they load a map.)

TEST("Ashen toggles: the number is not FireRed's Safari gate scene by accident")
{
    // if either define moves, this test and ResetSafariZoneEntranceScene (src/overworld.c) want another look
    EXPECT_EQ(VAR_ASHEN_TOGGLES, 0x406E);
    EXPECT_EQ(VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, VAR_ASHEN_TOGGLES);
    EXPECT_EQ(IS_FRLG, 0);
}

TEST("Ashen toggles: Fly, Teleport and an escape rope leave the Geiger counter and the Repel Censer switched on")
{
    u32 i;
    static const u16 values[] = {1, 2, 4, 7};

    for (i = 0; i < ARRAY_COUNT(values); i++)
    {
        VarSet(VAR_ASHEN_TOGGLES, values[i]);
        Overworld_ResetStateAfterFly();
        EXPECT_EQ(VarGet(VAR_ASHEN_TOGGLES), values[i]);
        Overworld_ResetStateAfterDigEscRope();
        EXPECT_EQ(VarGet(VAR_ASHEN_TOGGLES), values[i]);
        Overworld_ResetStateAfterTeleport();
        EXPECT_EQ(VarGet(VAR_ASHEN_TOGGLES), values[i]);
    }
    VarSet(VAR_ASHEN_TOGGLES, 0);
}
