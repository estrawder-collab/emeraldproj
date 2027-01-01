// Ashen Requiem: FACTIONS, round 1 (Jan 2027; tools/ashen/gen_factions.py writes the maps and scripts).
// RUSTBREAKER CAMPS: three hidden scrap camps (Rustline's East Yard, the Glassfields, the Old Highway). A dealer sells
// black-market stock at prices the HALCYON file doesn't touch, a medic heals for nothing, and each camp has one unredacted
// data drive (a copy of an ARCHIVE partition). The Kiln's Wellness clerk pays for camp locations: a reported camp is
// raided and gone for good, the file drops 30, and the other dealers won't deal drives to a snitch.
// HALCYON PATROLS: while the file is FLAGGED, an officer patrols Withered Walk, the Old Highway and Pylon Walk and battles
// on sight (scaled to your team). Beating one loses your file's latest page (-15) and they leave for the day.
// VAR_ASHEN_FACTIONS (0x40A5): bits 0-2 camp found, 3-5 reported, 6-8 drive read, 9-11 patrol ever beaten,
// 12-14 CHOIR saboteur beaten, 15 the CHOIR's CANTOR beaten (round 2, tools/ashen/gen_choir.py).
// No EWRAM data here.
#include "global.h"
#include "data.h"
#include "event_data.h"
#include "string_util.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "constants/vars.h"

extern bool8 gAshenBlackMarket;                  // ashen_suspicion.c
void AshenSuspicionLower(u32 n);
u32 AshenSuspicionTierValue(void);

#define CAMPS 3
#define PATROLS 3

static const u8 sCampOpen[CAMPS] = {6, 12, 16};
static const u8 sPatrolOpen[PATROLS] = {8, 16, 27};
static const u16 sPatrolTrainers[PATROLS] = {TRAINER_PATROL_WITHERED, TRAINER_PATROL_HIGHWAY, TRAINER_PATROL_PYLON};
static const u16 sPatrolDaily[PATROLS] = {FLAG_DAILY_ASHEN_PATROL_1, FLAG_DAILY_ASHEN_PATROL_2, FLAG_DAILY_ASHEN_PATROL_3};

static u32 Bits(void)
{
    return VarGet(VAR_ASHEN_FACTIONS);
}

static void SetBit(u32 bit)
{
    VarSet(VAR_ASHEN_FACTIONS, Bits() | (1 << bit));
}

static u32 Count(u32 v)
{
    u32 n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    return n;
}

// VAR_0x8004 = camp -> VAR_RESULT: the camp stands (its chapter is open and nobody reported it)
u16 AshenCampStands(void)
{
    u32 c = gSpecialVar_0x8004;
    gSpecialVar_Result = c < CAMPS && VarGet(VAR_ASHEN_STORY) >= sCampOpen[c] && !((Bits() >> (3 + c)) & 1);
    return gSpecialVar_Result;
}

// VAR_0x8004 = camp: the dealer has met you
void AshenCampFound(void)
{
    if (gSpecialVar_0x8004 < CAMPS)
        SetBit(gSpecialVar_0x8004);
}

// VAR_RESULT = camps you know of that HALCYON doesn't (the Wellness clerk's offer), none once HALCYON has fallen
u16 AshenCampReportable(void)
{
    u32 v = Bits();
    gSpecialVar_Result = (FlagGet(FLAG_IS_CHAMPION) || VarGet(VAR_ASHEN_STORY) >= 37) ? 0 : Count(v & ~(v >> 3) & 7);
    return gSpecialVar_Result;
}

// VAR_0x8004 = camp -> VAR_RESULT: found and not yet reported
u16 AshenCampCanReport(void)
{
    u32 c = gSpecialVar_0x8004, v = Bits();
    gSpecialVar_Result = c < CAMPS && ((v >> c) & 1) && !((v >> (3 + c)) & 1);
    return gSpecialVar_Result;
}

// VAR_0x8004 = camp: reported to HALCYON. The raid is tonight; your file loses 30.
void AshenCampReport(void)
{
    if (gSpecialVar_0x8004 >= CAMPS)
        return;
    SetBit(3 + gSpecialVar_0x8004);
    AshenSuspicionLower(30);
}

// VAR_RESULT: you've reported any camp (word travels between camps)
u16 AshenCampSnitch(void)
{
    gSpecialVar_Result = (Bits() >> 3) & 7 ? TRUE : FALSE;
    return gSpecialVar_Result;
}

void AshenBlackMarketOpen(void)
{
    gAshenBlackMarket = TRUE;
}

void AshenBlackMarketClose(void)
{
    gAshenBlackMarket = FALSE;
}

// VAR_0x8004 = patrol -> VAR_RESULT: on its road today (the file is FLAGGED, its chapter is open, not beaten today)
u16 AshenPatrolOut(void)
{
    u32 p = gSpecialVar_0x8004;
    gSpecialVar_Result = p < PATROLS && VarGet(VAR_ASHEN_STORY) >= sPatrolOpen[p] && AshenSuspicionTierValue() == 2
                      && !FlagGet(sPatrolDaily[p]);
    return gSpecialVar_Result;
}

// VAR_0x8004 = patrol: beaten. It leaves for the day and the file loses its latest page.
void AshenPatrolBeaten(void)
{
    u32 p = gSpecialVar_0x8004;
    if (p >= PATROLS)
        return;
    FlagSet(sPatrolDaily[p]);
    SetBit(9 + p);
    AshenSuspicionLower(15);
}

// LEVEL SCALING (ashen_scaling.c): a patrol is always brought up to your team
bool32 AshenIsPatrolTrainer(const struct Trainer *trainer)
{
    u32 i;
    for (i = 0; i < PATROLS; i++)
        if (trainer == GetTrainerStructFromId(sPatrolTrainers[i]))
            return TRUE;
    return FALSE;
}

// FIELD JOURNAL ledger: STR_VAR_1 = camps found, STR_VAR_2 = reported
void AshenFactionsBuffer(void)
{
    u32 v = Bits();
    ConvertIntToDecimalStringN(gStringVar1, Count(v & 7), STR_CONV_MODE_LEFT_ALIGN, 1);
    ConvertIntToDecimalStringN(gStringVar2, Count((v >> 3) & 7), STR_CONV_MODE_LEFT_ALIGN, 1);
}

// ---- round 2: THE MYCELIAL CHOIR (tools/ashen/gen_choir.py) ----
// A CHORISTER wipes an ARCHIVE terminal while you haven't read it: the Gardenshade lab (clue 1), Skye's hangar (clue 2),
// the Mirewood pump house (clue 5). Beat them and the terminal is yours; read the partition first and they never come.
#define SABOTEURS 3
static const u8 sSaboteurStory[SABOTEURS] = {23, 30, 39};
static const u8 sSaboteurClue[SABOTEURS] = {1, 2, 5};

static bool32 ClueRead(u32 clue)
{
    return (VarGet(VAR_ASHEN_ARCHIVE) >> clue) & 1;
}

// VAR_0x8004 = site -> VAR_RESULT: a CHORISTER is at that terminal now
u16 AshenChoirSaboteurHere(void)
{
    u32 s = gSpecialVar_0x8004;
    gSpecialVar_Result = s < SABOTEURS && VarGet(VAR_ASHEN_STORY) >= sSaboteurStory[s]
                      && !((Bits() >> (12 + s)) & 1) && !ClueRead(sSaboteurClue[s]);
    return gSpecialVar_Result;
}

// VAR_0x8004 = site: that CHORISTER was beaten
void AshenChoirSaboteurBeaten(void)
{
    if (gSpecialVar_0x8004 < SABOTEURS)
        SetBit(12 + gSpecialVar_0x8004);
}

// STR_VAR_1 = CHOIR sites you got to first (saboteur beaten, or the partition read before they came), VAR_RESULT the same;
// STR_VAR_2 = the CANTOR line for the FIELD JOURNAL
void AshenChoirBuffer(void)
{
    u32 i, n = 0;
    for (i = 0; i < SABOTEURS; i++)
        if (((Bits() >> (12 + i)) & 1) || ClueRead(sSaboteurClue[i]))
            n++;
    ConvertIntToDecimalStringN(gStringVar1, n, STR_CONV_MODE_LEFT_ALIGN, 1);
    StringCopy(gStringVar2, (Bits() >> 15) & 1 ? COMPOUND_STRING("The CANTOR has heard you out.")
                                              : COMPOUND_STRING("The CANTOR waits in HOLLOW WOOD."));
    gSpecialVar_Result = n;
}
