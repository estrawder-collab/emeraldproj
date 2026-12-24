// Ashen Requiem: THE FLARE RUN, a time trial on the OLD HIGHWAY (tools/ashen/gen_beacon.py writes this file).
// VAR_ASHEN_RUN: lit 0-4, tiers paid 8-10 (gold, silver, bronze), called off 12, met 13, running 15.
// VAR_ASHEN_RUN_TIME = frames so far (game frames: counted once per overworld pass), VAR_ASHEN_RUN_BEST = best (0 none).
#include "global.h"
#include "event_data.h"
#include "string_util.h"
#include "text.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/vars.h"

#define FLARE_COUNT   5
#define RUN_RUNNING   (1 << 15)
#define RUN_MET       (1 << 13)
#define RUN_CALLED    (1 << 12)
#define RUN_PAID(t)   (1 << (8 + (t)))
#define PAR_GOLD      1340
#define PAR_SILVER    2280
#define PAR_BRONZE    4160

static u32 LitCount(u32 v)
{
    u32 i, n = 0;
    for (i = 0; i < FLARE_COUNT; i++)
        n += (v >> i) & 1;
    return n;
}

static void SetFlareGfx(u32 v)
{
    u32 i;
    for (i = 0; i < FLARE_COUNT; i++)
        VarSet(VAR_OBJ_GFX_ID_1 + i, ((v & RUN_RUNNING) && ((v >> i) & 1)) ? OBJ_EVENT_GFX_ASHEN_CANDLE
                                                                           : OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT);
}

// once per overworld pass: the clock, and leaving the highway calls the run off
void AshenBeaconTick(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), t;
    if (!(v & RUN_RUNNING))
        return;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_OLD_HIGHWAY)
     || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLD_HIGHWAY))
    {
        VarSet(VAR_ASHEN_RUN, (v & ~RUN_RUNNING) | RUN_CALLED);
        return;
    }
    t = VarGet(VAR_ASHEN_RUN_TIME);
    if (t < 0xFFFF)
        VarSet(VAR_ASHEN_RUN_TIME, t + 1);
}

// ON_TRANSITION: the flares' look
void AshenBeaconSetGfx(void)
{
    SetFlareGfx(VarGet(VAR_ASHEN_RUN));
}

static void BufferTime(u8 *dst, u32 frames)
{
    u32 tenths = frames * 10 / 60, min = tenths / 600, sec = (tenths / 10) % 60;
    u8 *p = ConvertIntToDecimalStringN(dst, min, STR_CONV_MODE_LEFT_ALIGN, 2);
    *p++ = CHAR_COLON;
    p = ConvertIntToDecimalStringN(p, sec, STR_CONV_MODE_LEADING_ZEROS, 2);
    *p++ = CHAR_PERIOD;
    ConvertIntToDecimalStringN(p, tenths % 10, STR_CONV_MODE_LEFT_ALIGN, 1);
}

// VAR_RESULT = 0 idle, 1 running, 2 called off (the note is cleared); VAR_0x8005 = flares lit; STR_VAR_1 = time so far,
// STR_VAR_2 = best (or "--"), VAR_0x8006 = TRUE if there is a best
void AshenBeaconStatus(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), best = VarGet(VAR_ASHEN_RUN_BEST);
    gSpecialVar_0x8005 = LitCount(v);
    BufferTime(gStringVar1, VarGet(VAR_ASHEN_RUN_TIME));
    gSpecialVar_0x8006 = best != 0;
    if (best)
        BufferTime(gStringVar2, best);
    else
        StringCopy(gStringVar2, COMPOUND_STRING("--"));
    if (v & RUN_RUNNING)
        gSpecialVar_Result = 1;
    else if (v & RUN_CALLED)
    {
        VarSet(VAR_ASHEN_RUN, v & ~RUN_CALLED);
        gSpecialVar_Result = 2;
    }
    else
        gSpecialVar_Result = 0;
}

void AshenBeaconMeet(void)
{
    VarSet(VAR_ASHEN_RUN, VarGet(VAR_ASHEN_RUN) | RUN_MET);
}

// GO: flares out, clock at zero
void AshenBeaconStart(void)
{
    u32 v = (VarGet(VAR_ASHEN_RUN) & ~(0x1F | RUN_CALLED)) | RUN_RUNNING;
    VarSet(VAR_ASHEN_RUN, v);
    VarSet(VAR_ASHEN_RUN_TIME, 0);
    SetFlareGfx(v);
}

// VAR_0x8004 = flare -> lights it during a run: VAR_RESULT = flares lit now; 0xFF if no run or already lit
void AshenBeaconLight(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), i = gSpecialVar_0x8004;
    if (!(v & RUN_RUNNING) || i >= FLARE_COUNT || ((v >> i) & 1))
    {
        gSpecialVar_Result = 0xFF;
        return;
    }
    v |= 1 << i;
    VarSet(VAR_ASHEN_RUN, v);
    SetFlareGfx(v);
    gSpecialVar_Result = LitCount(v);
}

// all five lit: the run ends. STR_VAR_1 = time, STR_VAR_2 = best, VAR_RESULT = tier (0 gold, 1 silver, 2 bronze,
// 3 none), VAR_0x8006 = TRUE for a new best
void AshenBeaconFinish(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), t = VarGet(VAR_ASHEN_RUN_TIME), best = VarGet(VAR_ASHEN_RUN_BEST);
    VarSet(VAR_ASHEN_RUN, v & ~RUN_RUNNING);
    gSpecialVar_0x8006 = (best == 0 || t < best);
    if (gSpecialVar_0x8006)
        VarSet(VAR_ASHEN_RUN_BEST, best = t);
    BufferTime(gStringVar1, t);
    BufferTime(gStringVar2, best);
    gSpecialVar_Result = t <= PAR_GOLD ? 0 : t <= PAR_SILVER ? 1 : t <= PAR_BRONZE ? 2 : 3;
}

// VAR_0x8004 = tier reached -> VAR_RESULT = the slowest tier at or above it not yet paid (marked paid now), 3 if none
void AshenBeaconNextReward(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN);
    s32 t;
    for (t = 2; t >= (s32)gSpecialVar_0x8004; t--)
    {
        if (!(v & RUN_PAID(t)))
        {
            VarSet(VAR_ASHEN_RUN, v | RUN_PAID(t));
            gSpecialVar_Result = t;
            return;
        }
    }
    gSpecialVar_Result = 3;
}

// STR_VAR_1 / _2 / _3 = the gold / silver / bronze par times
void AshenBeaconBufferPars(void)
{
    BufferTime(gStringVar1, PAR_GOLD);
    BufferTime(gStringVar2, PAR_SILVER);
    BufferTime(gStringVar3, PAR_BRONZE);
}
