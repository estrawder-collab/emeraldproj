// Ashen Requiem: WYNNE'S NOTES and the sanitized POKeDEX. The POKeDEX is HALCYON-issued: on a caught Cinderhall
// POKeMON's INFO page SELECT swaps its entry for NATURALIST WYNNE's field notes (pokedex_plus_hgss.c). Six families
// are evidence: until their ARCHIVE partition is read the entry is a HALCYON REGISTRY cover story and the notes are
// torn out. Data: src/data/ashen_wynne_notes.h (tools/ashen/gen_wynne_notes.py).
#include "global.h"
#include "ashen_wynne_notes.h"
#include "event_data.h"
#include "pokedex.h"
#include "pokemon.h"
#include "constants/species.h"

#include "data/ashen_wynne_notes.h"

const struct AshenWynneNote *AshenWynneNoteFor(u16 species)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sAshenWynneNotes); i++)
    {
        if (sAshenWynneNotes[i].species == species)
            return &sAshenWynneNotes[i];
    }
    return NULL;
}

bool32 AshenWynneRestored(const struct AshenWynneNote *n)
{
    if (n == NULL || n->clue == 0xFF)
        return TRUE;
    return (VarGet(VAR_ASHEN_ARCHIVE) >> n->clue) & 1;
}

// the entry the POKeDEX shows by default: the HALCYON cover story while the evidence is missing
const u8 *AshenWynneOfficialText(u16 species, const u8 *entry)
{
    const struct AshenWynneNote *n = AshenWynneNoteFor(species);
    if (n != NULL && n->registry != NULL && !AshenWynneRestored(n))
        return n->registry;
    return entry;
}

const u8 *AshenWynneNoteText(const struct AshenWynneNote *n)
{
    return AshenWynneRestored(n) ? n->note : sAshenWynneTorn;
}

// special (FIELD JOURNAL ledger): how many families' notes can be read = a form caught and the pages not torn out
u16 AshenWynneNotesReadable(void)
{
    u32 i, j, n = 0;
    for (i = 0; i < ARRAY_COUNT(sAshenWynneNotes); i++)
    {
        const struct AshenWynneNote *e = &sAshenWynneNotes[i];
        bool32 firstOfFamily = TRUE;
        // count each family once, at its first row
        if (i > 0 && sAshenWynneNotes[i - 1].family == e->family)
            firstOfFamily = FALSE;
        if (!firstOfFamily || !AshenWynneRestored(e))
            continue;
        for (j = i; j < ARRAY_COUNT(sAshenWynneNotes) && sAshenWynneNotes[j].family == e->family; j++)
        {
            if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(sAshenWynneNotes[j].species), FLAG_GET_CAUGHT))
            {
                n++;
                break;
            }
        }
    }
    gSpecialVar_Result = n;
    return n;
}
