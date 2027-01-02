#include "global.h"
#include "test/test.h"
#include "event_data.h"
#include "pokemon.h"
#include "ashen_wynne_notes.h"
#include "constants/vars.h"

// Ashen Requiem: WYNNE'S NOTES and the sanitized POKeDEX (src/ashen_wynne_notes.c)
TEST("Ashen Wynne notes: every Cinderhall species has one, evidence entries need their ARCHIVE file")
{
    u32 sp;
    static const u8 sEntry[] = _("entry");
    for (sp = SPECIES_MOURNAVEN; sp < SPECIES_LAMENTALON_MEGA; sp++)
        EXPECT(AshenWynneNoteFor(sp) != NULL);
    for (sp = SPECIES_BLOSSALOPE; sp < SPECIES_ASHEN_ORIGINALS_END; sp++)
        EXPECT(AshenWynneNoteFor(sp) != NULL);
    EXPECT(AshenWynneNoteFor(SPECIES_PIKACHU) == NULL);

    VarSet(VAR_ASHEN_ARCHIVE, 0);
    EXPECT(AshenWynneOfficialText(SPECIES_RIVETPUP, sEntry) != sEntry);        // the HALCYON cover story
    EXPECT(AshenWynneOfficialText(SPECIES_FERROCUR, sEntry) != sEntry);        // the whole family
    EXPECT(AshenWynneOfficialText(SPECIES_BOLLERMIT, sEntry) == sEntry);       // no evidence needed
    EXPECT(AshenWynneNoteText(AshenWynneNoteFor(SPECIES_RIVETPUP)) != AshenWynneNoteFor(SPECIES_RIVETPUP)->note);
    VarSet(VAR_ASHEN_ARCHIVE, 1 << 0);                                          // the shuttle log
    EXPECT(AshenWynneOfficialText(SPECIES_RIVETPUP, sEntry) == sEntry);
    EXPECT(AshenWynneNoteText(AshenWynneNoteFor(SPECIES_RIVETPUP)) == AshenWynneNoteFor(SPECIES_RIVETPUP)->note);
    EXPECT(AshenWynneOfficialText(SPECIES_STRAWISP, sEntry) != sEntry);        // the soil file is still unread
    VarSet(VAR_ASHEN_ARCHIVE, 0);
}
