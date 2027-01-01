// Ashen Requiem: the new kinds of Cinderhall (the species HAWSER logs on SALTGATE's quay). The list is written by
// tools/ashen/gen_newcomers.py. A kind is caught when its first form or the form it grows into is in the POKeDEX.
#include "global.h"
#include "event_data.h"
#include "pokedex.h"
#include "pokemon.h"
#include "constants/species.h"
#include "data/ashen_newcomers.h"

u32 AshenNewcomersTotal(void)
{
    return ARRAY_COUNT(sAshenNewcomerKinds);
}

u32 AshenNewcomersCount(void)
{
    u32 i, j, n = 0;

    for (i = 0; i < ARRAY_COUNT(sAshenNewcomerKinds); i++)
    {
        for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
        {
            u32 species = sAshenNewcomerKinds[i][j];
            if (species != SPECIES_NONE && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
            {
                n++;
                break;
            }
        }
    }
    return n;
}

// special AshenNewcomersCaught: VAR_RESULT = how many of the new kinds are caught (the FIELD JOURNAL's ledger)
void AshenNewcomersCaught(void)
{
    gSpecialVar_Result = AshenNewcomersCount();
}
