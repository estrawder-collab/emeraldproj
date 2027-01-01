#include "global.h"
#include "test/test.h"
#include "event_data.h"
#include "constants/vars.h"
#include "constants/flags.h"

// Ashen Requiem: SUSPICION (src/ashen_suspicion.c)
void AshenSuspicionAdd(u32 n);
void AshenSuspicionDaily(u32 days);
u32 AshenSuspicionTierValue(void);
u32 AshenSuspicionPrice(u32 price);

TEST("Ashen suspicion: tiers, prices, daily cooling and HALCYON's fall")
{
    VarSet(VAR_ASHEN_STORY, 20);
    FlagClear(FLAG_IS_CHAMPION);
    VarSet(VAR_ASHEN_SUSPICION, 0);
    EXPECT_EQ(AshenSuspicionTierValue(), 0);
    EXPECT_EQ(AshenSuspicionPrice(200), 200);
    AshenSuspicionAdd(40);
    EXPECT_EQ(AshenSuspicionTierValue(), 1);
    EXPECT_EQ(AshenSuspicionPrice(200), 250);
    AshenSuspicionAdd(90);
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 100);
    EXPECT_EQ(AshenSuspicionPrice(200), 300);
    AshenSuspicionDaily(3);
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 70);
    EXPECT_EQ(AshenSuspicionTierValue(), 2);
    VarSet(VAR_ASHEN_STORY, 37);
    EXPECT_EQ(AshenSuspicionTierValue(), 0);
    EXPECT_EQ(AshenSuspicionPrice(200), 200);
    AshenSuspicionAdd(10);
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 70);
    AshenSuspicionDaily(20);
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 0);
}
