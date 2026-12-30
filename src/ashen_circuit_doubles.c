// Ashen Requiem: CIRCUIT DOUBLES (tools/ashen/gen_circuit_doubles.py).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "constants/maps.h"

// TRUE while a doubles run is on in the ASHEN CIRCUIT (VAR_TEMP_7 = 1 on its map). Read by GetTrainerBattleType.
bool32 AshenCircuitForceDoubles(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_HALCYON_SPIRE_CIRCUIT)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_HALCYON_SPIRE_CIRCUIT)
        && VarGet(VAR_TEMP_7) == 1;
}

// VAR_RESULT = TRUE if the party has two POKeMON that can fight
void AshenCircuitCanDouble(void)
{
    u32 i, n = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG)
         && GetMonData(mon, MON_DATA_HP) != 0)
            n++;
    }
    gSpecialVar_Result = (n >= 2);
}

// Ashen Requiem: the Circuit's PICK THREE mode (Bring X Pick Y, gen_circuit_pick.py) needs six POKeMON, no eggs
void AshenCircuitCanPick(void)
{
    u32 i, n = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG))
            n++;
    }
    gSpecialVar_Result = (n >= PARTY_SIZE);
}
