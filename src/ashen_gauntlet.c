// Ashen Requiem: THE GAUNTLET, the Ashen Circuit's boss rush (tools/ashen/gen_circuit_gauntlet.py writes this file).
// VAR_ASHEN_GAUNTLET: bits 0-3 best (bosses beaten in one run), bit 4 cleared once, bits 8-15 clears.
// No EWRAM data here: this file links before ashen_harness.c.
#include "global.h"
#include "event_data.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/vars.h"

static const u16 sGauntletGfx[2][6] = {
    { OBJ_EVENT_GFX_ASHEN_OW_CALLOWAY, OBJ_EVENT_GFX_ASHEN_MAELIS, OBJ_EVENT_GFX_ASHEN_ROBE_RANK, OBJ_EVENT_GFX_ASHEN_ROBE_RANK, OBJ_EVENT_GFX_ASHEN_ROBE_RANK, OBJ_EVENT_GFX_ASHEN_AUREL },
    { OBJ_EVENT_GFX_ASHEN_OW_CALLOWAY, OBJ_EVENT_GFX_ASHEN_OW_VOSS, OBJ_EVENT_GFX_ASHEN_OW_PELL, OBJ_EVENT_GFX_ASHEN_OW_HASK, OBJ_EVENT_GFX_ASHEN_OW_REIN, OBJ_EVENT_GFX_ASHEN_AUREL },
};

// VAR_TEMP_2 = bout (0-5) -> VAR_RESULT = the script's case (0-5 Burn, 6-11 Seal), VAR_OBJ_GFX_ID_0 = ring sprite
void AshenGauntletPrepare(void)
{
    u32 bout = VarGet(VAR_TEMP_2), seal = FlagGet(FLAG_REQUIEM_SEAL) ? 1 : 0;
    if (bout > 5)
        bout = 5;
    gSpecialVar_Result = seal * 6 + bout;
    VarSet(VAR_OBJ_GFX_ID_0, sGauntletGfx[seal][bout]);
}

// VAR_TEMP_2 = bosses beaten this run -> keeps the best
void AshenGauntletRecord(void)
{
    u32 v = VarGet(VAR_ASHEN_GAUNTLET), n = VarGet(VAR_TEMP_2);
    if (n > 15)
        n = 15;
    if (n > (v & 15))
        VarSet(VAR_ASHEN_GAUNTLET, (v & ~15) | n);
}

// a clear: VAR_RESULT = TRUE the first time
void AshenGauntletCleared(void)
{
    u32 v = VarGet(VAR_ASHEN_GAUNTLET), clears = v >> 8;
    gSpecialVar_Result = !(v & 0x10);
    if (clears < 255)
        clears++;
    VarSet(VAR_ASHEN_GAUNTLET, (v & 0xFF) | 0x10 | (clears << 8));
}

// STR_VAR_2 = best run (for LIORA's goodbye)
void AshenGauntletBest(void)
{
    gSpecialVar_Result = VarGet(VAR_ASHEN_GAUNTLET) & 15;
}
