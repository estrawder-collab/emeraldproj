// Ashen Requiem: THE COLOR WALL, a mid-game side quest (tools/ashen/gen_mural.py, Jan 2027). LUCE paints the rusted boxcar
// in RUSTLINE's EAST YARD the way the city looked before the ASHFALL. The ash gives her grey, brown, black and white; the
// other six colours she matches from a POKeMON of that Pokedex body colour in your party.
// VAR_ASHEN_MURAL: painted 0-5 (RED YELLOW GREEN BLUE PINK PURPLE), done 14, started 15. No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/vars.h"

static const u8 sColors[6] = {BODY_COLOR_RED, BODY_COLOR_YELLOW, BODY_COLOR_GREEN, BODY_COLOR_BLUE, BODY_COLOR_PINK,
                              BODY_COLOR_PURPLE};
static const u8 sName0[] = _("RED"), sName1[] = _("YELLOW"), sName2[] = _("GREEN"), sName3[] = _("BLUE"),
                sName4[] = _("PINK"), sName5[] = _("PURPLE"), sNothing[] = _("nothing yet"), sComma[] = _(", ");
static const u8 *const sNames[6] = {sName0, sName1, sName2, sName3, sName4, sName5};

// the first colour not yet painted that a party POKeMON has; *slot = that party slot
static u32 FindColor(u32 *slot)
{
    u32 painted = VarGet(VAR_ASHEN_MURAL) & 0x3F, c, i;
    for (c = 0; c < 6; c++)
    {
        if (painted & (1u << c))
            continue;
        for (i = 0; i < PARTY_SIZE; i++)
        {
            u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES);
            if (species == SPECIES_NONE || GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG))
                continue;
            if (gSpeciesInfo[species].bodyColor == sColors[c])
            {
                *slot = i;
                return c;
            }
        }
    }
    return 0xFF;
}

// special: VAR_RESULT = colour index 0-5 of the first unpainted colour in the party (0xFF none);
// STR_VAR_1 = that POKeMON's name, STR_VAR_2 = the colour's name
void AshenMuralFind(void)
{
    u32 slot = 0, c = FindColor(&slot);
    gSpecialVar_Result = c;
    if (c == 0xFF)
        return;
    GetMonData(&gPlayerParty[slot], MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
    StringCopy(gStringVar2, sNames[c]);
}

static void ListColors(u32 mask)
{
    u32 c, n = 0;
    gStringVar2[0] = EOS;
    for (c = 0; c < 6; c++)
    {
        if (!(mask & (1u << c)))
            continue;
        if (n++)
            StringAppend(gStringVar2, sComma);
        StringAppend(gStringVar2, sNames[c]);
    }
    if (n == 0)
        StringCopy(gStringVar2, sNothing);
}

// special: STR_VAR_2 = the colours still missing ("PINK, PURPLE")
void AshenMuralMissing(void)
{
    ListColors(~VarGet(VAR_ASHEN_MURAL) & 0x3F);
}

// special: STR_VAR_2 = the colours painted so far (or "nothing yet")
void AshenMuralPainted(void)
{
    ListColors(VarGet(VAR_ASHEN_MURAL) & 0x3F);
}

// quest marker: LUCE has started and a colour she needs is in the party, or all six are painted and the prize waits
bool32 AshenMuralReady(void)
{
    u16 v = VarGet(VAR_ASHEN_MURAL);
    u32 slot;
    if (!(v & 0x8000) || (v & 0x4000))
        return FALSE;
    if ((v & 0x3F) == 0x3F)
        return TRUE;
    return FindColor(&slot) != 0xFF;
}
