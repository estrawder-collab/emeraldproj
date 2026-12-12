// Ashen Requiem: THE ASHEN CIRCUIT (postgame battle hall in the Halcyon Spire district; tools/ashen/gen_postgame_circuit.py).
#include "global.h"
#include "event_data.h"
#include "random.h"
#include "constants/event_objects.h"
#include "data/ashen_circuit.h"

// Draws the next opponent. VAR_TEMP_4 = battles already won in this set (0-6), VAR_TEMP_1 = opponents used in this set
// (bit mask). Battles 1-6 of a set are drawn from the pool without repeats; the seventh is LIORA (index CIRCUIT_POOL).
// Result: VAR_RESULT = opponent index (the script's switch case), VAR_OBJ_GFX_ID_0 = their ring sprite.
void AshenCircuitPrepare(void)
{
    u16 *used = GetVarPointer(VAR_TEMP_1);
    u16 inSet = VarGet(VAR_TEMP_4);
    u16 pick;

    if (inSet == 0)
        *used = 0;
    if (inSet >= 6)
    {
        pick = CIRCUIT_POOL;
    }
    else
    {
        u8 open[CIRCUIT_POOL];
        u32 n = 0, i;
        for (i = 0; i < CIRCUIT_POOL; i++)
            if (!(*used & (1 << i)))
                open[n++] = i;
        pick = open[Random() % n];
        *used |= 1 << pick;
    }
    gSpecialVar_Result = pick;
    VarSet(VAR_OBJ_GFX_ID_0, sCircuitGfx[pick]);
}
