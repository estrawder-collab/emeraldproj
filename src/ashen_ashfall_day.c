#include "global.h"
#include "event_data.h"
#include "rtc.h"
#include "constants/vars.h"

// Ashen Requiem: THE ASHFALL VIGIL (tools/ashen/gen_ashfall_day.py). Once a year, on the real 12 March (03/12, the time the
// CORE went up), candles burn at the memorials, the newsboys cry the memorial edition, townsfolk say a word for the day
// and the candle-warden in SALTGATE gives a SACRED ASH once a year.
// The date is the cartridge clock's own (RtcGetInfo: on an emulator, the phone's or PC's date), not the game's local
// clock, which counts days from the start of the save. A clock error = no vigil.
// The gift's year lives in VAR_ASHEN_TOGGLES bits 9-15 as (two-digit year + 1); 0 = never.

#define ASHEN_ASHFALL_MONTH 3
#define ASHEN_ASHFALL_DAY   12
#define ASHEN_GIFT_SHIFT    9
#define ASHEN_GIFT_MASK     (0x7F << ASHEN_GIFT_SHIFT)

u8 gAshenAshfallForce; // harness / testing: 1 = treat today as the day

static bool32 ReadDate(u32 *year, u32 *month, u32 *day)
{
    struct SiiRtcInfo rtc;

    if (RtcGetErrorStatus() & RTC_ERR_FLAG_MASK)
        return FALSE;
    RtcGetInfo(&rtc);
    if (RtcGetErrorStatus() & RTC_ERR_FLAG_MASK)
        return FALSE;
    *year = ConvertBcdToBinary(rtc.year);
    *month = ConvertBcdToBinary(rtc.month);
    *day = ConvertBcdToBinary(rtc.day);
    return *month >= 1 && *month <= 12 && *day >= 1 && *day <= 31;
}

bool32 AshenIsAshfallDay(void)
{
    u32 y, m, d;

    if (gAshenAshfallForce)
        return TRUE;
    if (!ReadDate(&y, &m, &d))
        return FALSE;
    return m == ASHEN_ASHFALL_MONTH && d == ASHEN_ASHFALL_DAY;
}

static u32 GiftYearTag(void)
{
    u32 y = 0, m, d;

    ReadDate(&y, &m, &d);
    return (y % 100) + 1;
}

// special: VAR_RESULT = TRUE on the day
void AshenAshfallDay(void)
{
    gSpecialVar_Result = AshenIsAshfallDay();
}

// special: VAR_RESULT = TRUE if this year's gift is still to be given
void AshenAshfallGiftDue(void)
{
    u32 tag = (VarGet(VAR_ASHEN_TOGGLES) & ASHEN_GIFT_MASK) >> ASHEN_GIFT_SHIFT;
    gSpecialVar_Result = (tag != GiftYearTag());
}

// special: mark this year's gift as given
void AshenAshfallGiftMark(void)
{
    u32 v = VarGet(VAR_ASHEN_TOGGLES) & ~ASHEN_GIFT_MASK;
    VarSet(VAR_ASHEN_TOGGLES, v | (GiftYearTag() << ASHEN_GIFT_SHIFT));
}
