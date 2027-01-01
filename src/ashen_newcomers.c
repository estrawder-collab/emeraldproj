// Ashen Requiem: the new kinds of Cinderhall (the species HAWSER logs on SALTGATE's quay). The list is written by
// tools/ashen/gen_newcomers.py. A kind is caught when its first form or the form it grows into is in the POKeDEX.
#include "global.h"
#include "event_data.h"
#include "pokedex.h"
#include "pokemon.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/vars.h"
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

// Ashen Requiem: FIELD SKETCHES (tools/ashen/gen_sketch.py). NATURALIST WYNNE sketches one caught kind a day.
static bool32 KindCaught(u32 kind, u32 *firstCaught)
{
    u32 j;
    for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
    {
        u32 species = sAshenNewcomerKinds[kind][j];
        if (species != SPECIES_NONE && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
        {
            if (firstCaught)
                *firstCaught = species;
            return TRUE;
        }
    }
    return FALSE;
}

static u32 SketchTodayKind(u32 *species)
{
    u32 i, n = AshenNewcomersCount(), pick;

    if (n == 0)
        return 0xFF;
    RtcCalcLocalTime();
    pick = (gLocalTime.days * 7u + 3) % n;
    for (i = 0; i < ARRAY_COUNT(sAshenNewcomerKinds); i++)
        if (KindCaught(i, species) && pick-- == 0)
            return i;
    return 0xFF;
}

// special AshenSketchToday: VAR_RESULT = today's kind (an index into the kinds) among the caught ones, 0xFF if none;
// STR_VAR_1 = the first of its forms you've caught
void AshenSketchToday(void)
{
    u32 species = SPECIES_NONE;

    gSpecialVar_Result = SketchTodayKind(&species);
    if (gSpecialVar_Result != 0xFF)
        StringCopy(gStringVar1, GetSpeciesName(species));
}

// special AshenSketchPartyHas: VAR_0x8004 = kind -> VAR_RESULT = TRUE if a party POKeMON (not an egg) is any of its forms
void AshenSketchPartyHas(void)
{
    u32 i, j, kind = gSpecialVar_0x8004;

    gSpecialVar_Result = FALSE;
    if (kind >= ARRAY_COUNT(sAshenNewcomerKinds))
        return;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
            if (species != SPECIES_NONE && species == sAshenNewcomerKinds[kind][j])
                gSpecialVar_Result = TRUE;
    }
}

// special AshenSketchAdd: one more sketch. VAR_0x8005 = the new count, VAR_0x8006 = the day's prize (0-5),
// VAR_RESULT = the extra now due (1 at 5, 2 at 15, 3 at 30 sketches; 0 none), marked paid
void AshenSketchAdd(void)
{
    static const u8 sAt[] = {5, 15, 30};
    u32 v = VarGet(VAR_ASHEN_SKETCHES), count = v & 0xFF, i;

    if (count < 255)
        count++;
    gSpecialVar_0x8005 = count;
    gSpecialVar_0x8006 = (count - 1) % 6;
    gSpecialVar_Result = 0;
    for (i = 0; i < ARRAY_COUNT(sAt); i++)
    {
        if (count >= sAt[i] && !(v & (1 << (8 + i))))
        {
            v |= 1 << (8 + i);
            gSpecialVar_Result = i + 1;
            break;
        }
    }
    VarSet(VAR_ASHEN_SKETCHES, (v & ~0xFF) | count | (1 << 15));
}

// For the quest marker: today's sketch isn't drawn yet and a POKeMON of today's kind is in the party
bool32 AshenSketchReady(void)
{
    u32 species, kind, i, j;

    if (FlagGet(FLAG_DAILY_ASHEN_SKETCH))
        return FALSE;
    kind = SketchTodayKind(&species);
    if (kind == 0xFF)
        return FALSE;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
            if (species != SPECIES_NONE && species == sAshenNewcomerKinds[kind][j])
                return TRUE;
    }
    return FALSE;
}
