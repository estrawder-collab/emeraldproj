#ifndef GUARD_ASHEN_WYNNE_NOTES_H
#define GUARD_ASHEN_WYNNE_NOTES_H

// Ashen Requiem: WYNNE'S NOTES and the sanitized POKeDEX (src/ashen_wynne_notes.c, tools/ashen/gen_wynne_notes.py)
struct AshenWynneNote
{
    u16 species;
    u8 family;          // index of the family (one note each)
    u8 clue;            // VAR_ASHEN_ARCHIVE bit that restores the entry, 0xFF = none
    const u8 *note;     // WYNNE's field notes
    const u8 *registry; // HALCYON REGISTRY cover story shown until the clue is read (NULL = none)
};

const struct AshenWynneNote *AshenWynneNoteFor(u16 species);
bool32 AshenWynneRestored(const struct AshenWynneNote *n);
const u8 *AshenWynneOfficialText(u16 species, const u8 *entry);
const u8 *AshenWynneNoteText(const struct AshenWynneNote *n);
u16 AshenWynneNotesReadable(void);

#endif // GUARD_ASHEN_WYNNE_NOTES_H
