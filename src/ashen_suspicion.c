// Ashen Requiem: SUSPICION (the HALCYON file). A hidden 0-100 count in VAR_ASHEN_SUSPICION, only while HALCYON still rules the
// city (story < 37, not Champion). It rises with illegal salvage: digging a Geiger hotspot (+4), running a distillation rig or
// the FIELD STILL (+3), cashing a bounty on HALCYON staff at the Lantern Press (+6). It falls by 10 every new day, by 20 when
// a clinic's screening fee is paid, and to 0 when the STATIC at the Lantern Press "loses" the file (¥3000).
// Tiers: CLEAR < 40 <= WATCHED < 70 <= FLAGGED. WATCHED: mart buy prices +25%, the nurse warns. FLAGGED: prices +50%, the
// nurse heals only after a screening fee (she heals anyway, grudgingly, if you can't pay). No EWRAM data here.
#include "global.h"
#include "event_data.h"
#include "money.h"
#include "string_util.h"
#include "text.h"
#include "constants/flags.h"
#include "constants/vars.h"

#define SUSPICION_MAX 100
#define TIER_WATCHED 40
#define TIER_FLAGGED 70

static bool32 SuspicionActive(void)
{
    return !FlagGet(FLAG_IS_CHAMPION) && VarGet(VAR_ASHEN_STORY) < 37;
}

static u32 Level(void)
{
    u32 v = VarGet(VAR_ASHEN_SUSPICION);
    return v > SUSPICION_MAX ? SUSPICION_MAX : v;
}

void AshenSuspicionAdd(u32 n)
{
    u32 v;
    if (!SuspicionActive())
        return;
    v = Level() + n;
    VarSet(VAR_ASHEN_SUSPICION, v > SUSPICION_MAX ? SUSPICION_MAX : v);
}

static void Lower(u32 n)
{
    u32 v = Level();
    VarSet(VAR_ASHEN_SUSPICION, v > n ? v - n : 0);
}

void AshenSuspicionLower(u32 n)
{
    Lower(n);
}

// FACTIONS (src/ashen_factions.c): a Rustbreaker dealer's prices ignore the file
bool8 gAshenBlackMarket;

// 0 CLEAR, 1 WATCHED, 2 FLAGGED (always 0 once HALCYON has fallen)
u32 AshenSuspicionTierValue(void)
{
    u32 v;
    if (!SuspicionActive())
        return 0;
    v = Level();
    return v >= TIER_FLAGGED ? 2 : v >= TIER_WATCHED ? 1 : 0;
}

// specialvar: the tier
u16 AshenSuspicionTier(void)
{
    gSpecialVar_Result = AshenSuspicionTierValue();
    return gSpecialVar_Result;
}

// Lantern Press bounty payout (no arguments: VAR_0x8004 is the board's counter there)
void AshenSuspicionBounty(void)
{
    AshenSuspicionAdd(6);
}

// DoDailyEvents (clock.c): a day's quiet cools the file
void AshenSuspicionDaily(u32 days)
{
    Lower(days >= 10 ? SUSPICION_MAX : days * 10);
}

// Mart buy price with the file's mark on it
u32 AshenSuspicionPrice(u32 price)
{
    if (gAshenBlackMarket)
        return price;
    switch (AshenSuspicionTierValue())
    {
    case 1: return price + price / 4;
    case 2: return price + price / 2;
    default: return price;
    }
}

// Clinic screening fee: VAR_RESULT = fee (¥500 + ¥250 a badge), STR_VAR_1 = the amount
static u32 Fee(void)
{
    u32 i, badges = 0;
    for (i = FLAG_BADGE01_GET; i <= FLAG_BADGE08_GET; i++)
        badges += FlagGet(i);
    badges += FlagGet(FLAG_BADGE09_GET) + FlagGet(FLAG_BADGE10_GET);
    return 500 + 250 * badges;
}

void AshenSuspicionFee(void)
{
    u32 fee = Fee();
    gSpecialVar_Result = IsEnoughMoney(&gSaveBlock1Ptr->money, fee);
    ConvertIntToDecimalStringN(gStringVar1, fee, STR_CONV_MODE_LEFT_ALIGN, 5);
}

void AshenSuspicionPayFee(void)
{
    RemoveMoney(&gSaveBlock1Ptr->money, Fee());
    Lower(20);
}

// The STATIC loses your file: VAR_RESULT = TRUE if paid (¥3000)
void AshenSuspicionScrub(void)
{
    gSpecialVar_Result = FALSE;
    if (!IsEnoughMoney(&gSaveBlock1Ptr->money, 3000))
        return;
    RemoveMoney(&gSaveBlock1Ptr->money, 3000);
    VarSet(VAR_ASHEN_SUSPICION, 0);
    gSpecialVar_Result = TRUE;
}

// An official stonewalled you (THE ARCHIVE, half the evidence): it goes on your file
void AshenSuspicionStonewall(void)
{
    AshenSuspicionAdd(15);
}

// THE ARCHIVE (gen_terminals.py): VAR_ASHEN_ARCHIVE bits 0-5 clues, 8-10 keycard tier
u16 AshenArchiveTier(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_ARCHIVE) >> 8) & 7;
    return gSpecialVar_Result;
}

u16 AshenArchiveClues(void)
{
    u32 v = VarGet(VAR_ASHEN_ARCHIVE) & 0x3F, n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    gSpecialVar_Result = n;
    return n;
}

// VAR_0x8004 = a mask of clues -> how many of them are read
u16 AshenArchiveEvidence(void)
{
    u32 v = VarGet(VAR_ASHEN_ARCHIVE) & gSpecialVar_0x8004 & 0x3F, n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    gSpecialVar_Result = n;
    return n;
}

// VAR_0x8004 = the new tier (never lowers it)
void AshenArchiveSetTier(void)
{
    u32 v = VarGet(VAR_ASHEN_ARCHIVE);
    if (gSpecialVar_0x8004 > ((v >> 8) & 7))
        VarSet(VAR_ASHEN_ARCHIVE, (v & ~0x700) | ((gSpecialVar_0x8004 & 7) << 8));
}

// FIELD JOURNAL ledger: STR_VAR_3 = the file's state
void AshenSuspicionBuffer(void)
{
    static const u8 *const sNames[] = { COMPOUND_STRING("CLEAR"), COMPOUND_STRING("WATCHED"), COMPOUND_STRING("FLAGGED") };
    if (!SuspicionActive())
        StringCopy(gStringVar3, COMPOUND_STRING("CLOSED"));
    else
        StringCopy(gStringVar3, sNames[AshenSuspicionTierValue()]);
}
