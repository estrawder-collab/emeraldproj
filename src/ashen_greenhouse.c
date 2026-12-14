// Ashen Requiem: the greenhouse (tools/ashen/gen_greenhouse.py writes this file). No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "rtc.h"

// VAR_RESULT = today's rare seed (0-7)
void AshenGreenhouseSeed(void)
{
    RtcCalcLocalTime();
    gSpecialVar_Result = (gLocalTime.days * 5 + 2) % 8;
}
