// Ashen Requiem: CHAMPION PERKS (tools/ashen/gen_champion.py writes this file). No EWRAM data here.
#include "global.h"
#include "event_data.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/flags.h"
#include "constants/vars.h"

static const struct { const u8 *leader; const u8 *town; } sChallengers[] = {
    { COMPOUND_STRING("DEX"), COMPOUND_STRING("SALTGATE DOCKS") },
    { COMPOUND_STRING("NADIA"), COMPOUND_STRING("RUSTLINE") },
    { COMPOUND_STRING("FERN"), COMPOUND_STRING("GARDENSHADE") },
    { COMPOUND_STRING("BRAM"), COMPOUND_STRING("THE KILN") },
    { COMPOUND_STRING("VESPER"), COMPOUND_STRING("LANTERNROW") },
    { COMPOUND_STRING("WREN"), COMPOUND_STRING("the BRINEWORKS") },
    { COMPOUND_STRING("OSRIC"), COMPOUND_STRING("the OLD QUARTER") },
    { COMPOUND_STRING("SKYE"), COMPOUND_STRING("the SKYWAY") },
    { COMPOUND_STRING("MARA"), COMPOUND_STRING("HALCYON SPIRE") }
};

// returns (specialvar) and sets VAR_RESULT = today's challenger (clinic index, RTC day % 9) from story 39 once Champion, else 0xFF;
// STR_VAR_2 = the leader, STR_VAR_3 = the town
u16 AshenChallengerToday(void)
{
    u32 i;
    gSpecialVar_Result = 0xFF;
    if (!FlagGet(FLAG_IS_CHAMPION) || VarGet(VAR_ASHEN_STORY) < 39)
        return 0xFF;
    RtcCalcLocalTime();
    i = gLocalTime.days % ARRAY_COUNT(sChallengers);
    gSpecialVar_Result = i;
    StringCopy(gStringVar2, sChallengers[i].leader);
    StringCopy(gStringVar3, sChallengers[i].town);
    return i;
}

// Mart buy price: 20% off for the Champion (never below 1)
u32 AshenChampionPrice(u32 price)
{
    if (price == 0 || !FlagGet(FLAG_IS_CHAMPION))
        return price;
    price = price * 4 / 5;
    return price ? price : 1;
}
