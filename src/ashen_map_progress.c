// Ashen Requiem: AREA PROGRESS. The Town Map and the Fly map show, under the name of the section under the cursor,
// how many of its sight trainers you have beaten and how many of its items (item balls, hidden items) you have found.
// The table is written by tools/ashen/gen_map_progress.py.
#include "global.h"
#include "ashen_map_progress.h"
#include "battle_setup.h"
#include "event_data.h"
#include "pokedex.h"
#include "pokemon.h"
#include "constants/species.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/flags.h"
#include "constants/opponents.h"
#include "constants/region_map_sections.h"
#include "constants/vars.h"

struct AshenProgressEntry
{
    u16 mapsec;
    u8 kind;    // 0 trainer, 1 item flag, 2 wild species
    u16 id;
    u8 cond;    // 0 always, 1 BURN only, 2 SEAL only, 3 not after the SEAL, 4 not after the BURN, 5 postgame
};

#include "data/ashen_map_progress.h"

static bool32 ProgressEntryCounts(const struct AshenProgressEntry *e)
{
    bool32 postgame = VarGet(VAR_ASHEN_STORY) >= 39;

    switch (e->cond)
    {
    case 1:
        return FlagGet(FLAG_REQUIEM_BURN);
    case 2:
        return FlagGet(FLAG_REQUIEM_SEAL);
    case 3:
        return !FlagGet(FLAG_REQUIEM_SEAL);
    case 4:
        return !FlagGet(FLAG_REQUIEM_BURN);
    case 5:
        return postgame;
    default:
        return TRUE;
    }
}

bool32 AshenMapProgress(u16 mapsec, u16 *c)
{
    u32 i;

    for (i = 0; i < 6; i++)
        c[i] = 0;
    for (i = 0; i < ARRAY_COUNT(sAshenProgress); i++)
    {
        const struct AshenProgressEntry *e = &sAshenProgress[i];
        if (e->mapsec != mapsec || !ProgressEntryCounts(e))
            continue;
        c[e->kind * 2 + 1]++;
        if (e->kind == 0 ? HasTrainerBeenFought(e->id)
          : e->kind == 1 ? FlagGet(e->id)
          : GetSetPokedexFlag(SpeciesToNationalPokedexNum(e->id), FLAG_GET_CAUGHT))
            c[e->kind * 2]++;
    }
    return c[1] + c[3] + c[5] != 0;
}

static const u8 sText_Trainers[] = _("TRAINERS  ");
static const u8 sText_Items[] = _("ITEMS  ");
static const u8 sText_Caught[] = _("CAUGHT  ");

static u8 *BufferCount(u8 *s, const u8 *label, u16 done, u16 total)
{
    s = StringCopy(s, label);
    s = ConvertIntToDecimalStringN(s, done, STR_CONV_MODE_LEFT_ALIGN, 3);
    *s++ = CHAR_SLASH;
    s = ConvertIntToDecimalStringN(s, total, STR_CONV_MODE_LEFT_ALIGN, 3);
    *s = EOS;
    return s;
}

// Three lines, "CAUGHT  5/9", "TRAINERS  3/7" and "ITEMS  2/5"; a line the section has nothing for is left empty.
// FALSE if there is nothing to count in that section (yet).
bool32 AshenBufferMapProgressLines(u16 mapsec, u8 *caughtLine, u8 *trainersLine, u8 *itemsLine)
{
    u16 c[6];

    caughtLine[0] = trainersLine[0] = itemsLine[0] = EOS;
    if (!AshenMapProgress(mapsec, c))
        return FALSE;
    if (c[5])
        BufferCount(caughtLine, sText_Caught, c[4], c[5]);
    if (c[1])
        BufferCount(trainersLine, sText_Trainers, c[0], c[1]);
    if (c[3])
        BufferCount(itemsLine, sText_Items, c[2], c[3]);
    return TRUE;
}
