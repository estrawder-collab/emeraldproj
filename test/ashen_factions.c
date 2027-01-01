#include "global.h"
#include "test/test.h"
#include "data.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "constants/vars.h"

// Ashen Requiem: FACTIONS (src/ashen_factions.c)
u16 AshenCampStands(void);
void AshenCampFound(void);
u16 AshenCampReportable(void);
void AshenCampReport(void);
u16 AshenCampSnitch(void);
u16 AshenPatrolOut(void);
void AshenPatrolBeaten(void);
void AshenBlackMarketOpen(void);
void AshenBlackMarketClose(void);
u32 AshenSuspicionPrice(u32 price);
bool32 AshenIsPatrolTrainer(const struct Trainer *trainer);

TEST("Ashen factions: camps open by chapter, a report raids them and cools the file")
{
    FlagClear(FLAG_IS_CHAMPION);
    VarSet(VAR_ASHEN_FACTIONS, 0);
    VarSet(VAR_ASHEN_STORY, 5);
    gSpecialVar_0x8004 = 0;
    EXPECT_EQ(AshenCampStands(), FALSE);
    VarSet(VAR_ASHEN_STORY, 20);
    EXPECT_EQ(AshenCampStands(), TRUE);
    EXPECT_EQ(AshenCampReportable(), 0);
    AshenCampFound();
    EXPECT_EQ(AshenCampReportable(), 1);
    EXPECT_EQ(AshenCampSnitch(), FALSE);
    VarSet(VAR_ASHEN_SUSPICION, 80);
    AshenCampReport();
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 50);
    EXPECT_EQ(AshenCampStands(), FALSE);
    EXPECT_EQ(AshenCampSnitch(), TRUE);
    EXPECT_EQ(AshenCampReportable(), 0);
    VarSet(VAR_ASHEN_FACTIONS, 0);
    VarSet(VAR_ASHEN_SUSPICION, 0);
}

TEST("Ashen factions: patrols walk only while the file is FLAGGED, once a day")
{
    FlagClear(FLAG_IS_CHAMPION);
    FlagClear(FLAG_DAILY_ASHEN_PATROL_1);
    VarSet(VAR_ASHEN_FACTIONS, 0);
    VarSet(VAR_ASHEN_STORY, 20);
    gSpecialVar_0x8004 = 0;
    VarSet(VAR_ASHEN_SUSPICION, 50);
    EXPECT_EQ(AshenPatrolOut(), FALSE);
    VarSet(VAR_ASHEN_SUSPICION, 75);
    EXPECT_EQ(AshenPatrolOut(), TRUE);
    gSpecialVar_0x8004 = 2;                 // Pylon Walk opens at story 27
    EXPECT_EQ(AshenPatrolOut(), FALSE);
    gSpecialVar_0x8004 = 0;
    AshenPatrolBeaten();
    EXPECT_EQ(VarGet(VAR_ASHEN_SUSPICION), 60);
    EXPECT_EQ(AshenPatrolOut(), FALSE);
    EXPECT(AshenIsPatrolTrainer(GetTrainerStructFromId(TRAINER_PATROL_HIGHWAY)));
    EXPECT(!AshenIsPatrolTrainer(GetTrainerStructFromId(TRAINER_BOUNTY_KELL)));
    FlagClear(FLAG_DAILY_ASHEN_PATROL_1);
    VarSet(VAR_ASHEN_FACTIONS, 0);
    VarSet(VAR_ASHEN_SUSPICION, 0);
}

TEST("Ashen factions: black-market prices ignore the HALCYON file")
{
    FlagClear(FLAG_IS_CHAMPION);
    VarSet(VAR_ASHEN_STORY, 20);
    VarSet(VAR_ASHEN_SUSPICION, 90);
    EXPECT_EQ(AshenSuspicionPrice(400), 600);
    AshenBlackMarketOpen();
    EXPECT_EQ(AshenSuspicionPrice(400), 400);
    AshenBlackMarketClose();
    EXPECT_EQ(AshenSuspicionPrice(400), 600);
    VarSet(VAR_ASHEN_SUSPICION, 0);
}
