// Ashen Requiem: THE LAST POST, the undelivered letters side quest (tools/ashen/gen_letters.py writes the scripts).
// Delivered letters are bits 0-6 of VAR_ASHEN_LETTERS.
#include "global.h"
#include "event_data.h"
#include "constants/vars.h"
#include "pokemon.h"
#include "rtc.h"
#include "constants/species.h"
#include "pokedex.h"

#define ASHEN_LETTER_COUNT 7

static u32 CountLetters(u32 v)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_LETTER_COUNT; i++)
        n += (v >> i) & 1;
    return n;
}

// VAR_0x8004 = letter -> VAR_RESULT = TRUE if it was delivered
void AshenLetterTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_LETTERS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = letter -> marks it delivered, VAR_RESULT = how many are delivered now
void AshenLetterMark(void)
{
    u16 v = VarGet(VAR_ASHEN_LETTERS) | (1 << gSpecialVar_0x8004);
    VarSet(VAR_ASHEN_LETTERS, v);
    gSpecialVar_Result = CountLetters(v);
}

// VAR_RESULT = how many are delivered, VAR_0x8005 = the first one still in the satchel (ASHEN_LETTER_COUNT if none)
void AshenLetterCount(void)
{
    u32 i, v = VarGet(VAR_ASHEN_LETTERS);
    gSpecialVar_Result = CountLetters(v);
    for (i = 0; i < ASHEN_LETTER_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE STRAYS (tools/ashen/gen_strays.py). VAR_ASHEN_STRAYS: bits 0-5 strays found, 8-13 paid for,
// 14 quest done (PIP given), 15 started (BRIGID's tags).
#define ASHEN_STRAY_COUNT 6

static u32 CountStrays(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_STRAY_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenStrayTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_STRAYS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenStraySet(void)
{
    VarSet(VAR_ASHEN_STRAYS, VarGet(VAR_ASHEN_STRAYS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = strays found, VAR_0x8005 = the first one still out (ASHEN_STRAY_COUNT if none)
void AshenStrayFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_STRAYS);
    gSpecialVar_Result = CountStrays(v, 0);
    for (i = 0; i < ASHEN_STRAY_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first stray found but not paid for (marked paid now), ASHEN_STRAY_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenStrayNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_STRAYS);
    for (i = 0; i < ASHEN_STRAY_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_STRAYS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountStrays(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE INQUIRY (tools/ashen/gen_inquiry.py). VAR_ASHEN_INQUIRY: bits 0-5 statements taken,
// 14 the advocate's questions answered, 15 started.
#define ASHEN_WITNESS_COUNT 6

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenInquiryTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_INQUIRY) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenInquirySet(void)
{
    VarSet(VAR_ASHEN_INQUIRY, VarGet(VAR_ASHEN_INQUIRY) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = statements taken, VAR_0x8005 = the first witness still to see (ASHEN_WITNESS_COUNT if none)
void AshenInquiryCount(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_INQUIRY);
    for (i = 0; i < ASHEN_WITNESS_COUNT; i++)
        n += (v >> i) & 1;
    gSpecialVar_Result = n;
    for (i = 0; i < ASHEN_WITNESS_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: the LANTERN PRESS job board (tools/ashen/gen_jobs.py). One job a day (FLAG_DAILY_ASHEN_JOB).
#define ASHEN_JOB_COUNT 8

// VAR_RESULT = today's job (the RTC's day count mod ASHEN_JOB_COUNT)
void AshenJobToday(void)
{
    RtcCalcLocalTime();
    gSpecialVar_Result = gLocalTime.days % ASHEN_JOB_COUNT;
}

// VAR_0x8004 = type -> VAR_RESULT = TRUE if a POKeMON of that type (not an egg) is in the party
void AshenPartyHasType(void)
{
    u32 i;
    gSpecialVar_Result = FALSE;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        if (species == SPECIES_NONE || species == SPECIES_EGG)
            continue;
        if (GetSpeciesType(species, 0) == gSpecialVar_0x8004 || GetSpeciesType(species, 1) == gSpecialVar_0x8004)
        {
            gSpecialVar_Result = TRUE;
            return;
        }
    }
}

// Ashen Requiem: the FIELD JOURNAL (tools/ashen/gen_journal.py): VAR_RESULT = chalk lists of the 412 names copied
void AshenJournalNamesCount(void)
{
    u32 i, n = 0;
    for (i = 0; i < 12; i++)
        n += FlagGet(FLAG_ASHEN_NAMES_1 + i) ? 1 : 0;
    gSpecialVar_Result = n;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: BEFORE (tools/ashen/gen_photos.py). VAR_ASHEN_PHOTOS: bits 0-5 prints found, 8-13 paid for, 14 done.
#define ASHEN_PHOTO_COUNT 6

static u32 CountPhotos(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_PHOTO_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenPhotoTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_PHOTOS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenPhotoSet(void)
{
    VarSet(VAR_ASHEN_PHOTOS, VarGet(VAR_ASHEN_PHOTOS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_PHOTO_COUNT if none)
void AshenPhotoFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_PHOTOS);
    gSpecialVar_Result = CountPhotos(v, 0);
    for (i = 0; i < ASHEN_PHOTO_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_PHOTO_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenPhotoNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_PHOTOS);
    for (i = 0; i < ASHEN_PHOTO_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_PHOTOS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountPhotos(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE RETURN (tools/ashen/gen_return.py). VAR_ASHEN_RETURN: bits 0-5 paid for, 14 done, 15 started.
#define ASHEN_RETURN_COUNT 6
static const u16 sAshenReturnLines[ASHEN_RETURN_COUNT][3] = {
    {SPECIES_BUDEW, SPECIES_ROSELIA, SPECIES_ROSERADE},
    {SPECIES_CACNEA, SPECIES_CACTURNE, SPECIES_NONE},
    {SPECIES_NATU, SPECIES_XATU, SPECIES_NONE},
    {SPECIES_SHINX, SPECIES_LUXIO, SPECIES_LUXRAY},
    {SPECIES_PHANTUMP, SPECIES_TREVENANT, SPECIES_NONE},
    {SPECIES_SWABLU, SPECIES_ALTARIA, SPECIES_NONE}
};

static bool32 AshenReturnLineCaught(u32 i)
{
    u32 j;
    for (j = 0; j < 3 && sAshenReturnLines[i][j] != SPECIES_NONE; j++)
        if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(sAshenReturnLines[i][j]), FLAG_GET_CAUGHT))
            return TRUE;
    return FALSE;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
// Ashen Requiem: the quest markers ask whether Odalys has a caught line to pay for (round 23)
bool32 AshenReturnHasUnpaid(void)
{
    u32 i, v = VarGet(VAR_ASHEN_RETURN);
    if (!(v & 0x8000) || (v & 0x4000))
        return FALSE;
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
        if (AshenReturnLineCaught(i) && !((v >> i) & 1))
            return TRUE;
    return FALSE;
}

void AshenReturnTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_RETURN) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenReturnSet(void)
{
    VarSet(VAR_ASHEN_RETURN, VarGet(VAR_ASHEN_RETURN) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = how many of the six lines are caught, VAR_0x8005 = the first one not caught (ASHEN_RETURN_COUNT if none)
void AshenReturnCaught(void)
{
    u32 i, n = 0, first = ASHEN_RETURN_COUNT;
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
    {
        if (AshenReturnLineCaught(i))
            n++;
        else if (first == ASHEN_RETURN_COUNT)
            first = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = first;
}

// VAR_RESULT = the first line caught but not paid for (marked paid now), ASHEN_RETURN_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenReturnNextReward(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_RETURN);
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
    {
        if (AshenReturnLineCaught(i) && !((v >> i) & 1))
        {
            v |= 1 << i;
            VarSet(VAR_ASHEN_RETURN, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
        n += (v >> i) & 1;
    gSpecialVar_0x8005 = n;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE TOY BOX (tools/ashen/gen_toys.py). VAR_ASHEN_TOYS: bits 0-5 dolls found, 8-13 paid for, 14 done.
#define ASHEN_TOY_COUNT 6

static u32 CountToys(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_TOY_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenToyTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_TOYS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenToySet(void)
{
    VarSet(VAR_ASHEN_TOYS, VarGet(VAR_ASHEN_TOYS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = dolls found, VAR_0x8005 = the first one still out (ASHEN_TOY_COUNT if none)
void AshenToyFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_TOYS);
    gSpecialVar_Result = CountToys(v, 0);
    for (i = 0; i < ASHEN_TOY_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first doll found but not paid for (marked paid now), ASHEN_TOY_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenToyNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_TOYS);
    for (i = 0; i < ASHEN_TOY_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_TOYS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountToys(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE PIRATE SET (tools/ashen/gen_radio.py). VAR_ASHEN_RETURN bits 7-11 = radio parts.
// VAR_RESULT = parts found, VAR_0x8005 = first missing part (5 if none).
void AshenRadioParts(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_RETURN), first = 5;
    for (i = 0; i < 5; i++)
    {
        if ((v >> (7 + i)) & 1)
            n++;
        else if (first == 5)
            first = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = first;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE SURVEY STAKES (tools/ashen/gen_markers.py). VAR_ASHEN_INQUIRY bits 8-11 = step.
void AshenStakeGet(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF;
}

// VAR_0x8004 = new step
void AshenStakeSet(void)
{
    VarSet(VAR_ASHEN_INQUIRY, (VarGet(VAR_ASHEN_INQUIRY) & ~0x0F00) | ((gSpecialVar_0x8004 & 0xF) << 8));
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: GREEN AGAIN (tools/ashen/gen_green.py). VAR_ASHEN_LETTERS bits 8-13 = places logged, 14 done, 15 started.
#include "berry.h"
#include "item.h"
#include "constants/berry.h"
#include "constants/items.h"
#include "data/ashen_green.h"

#define GREEN_SHIFT 8
#define GREEN_DONE  (1 << 14)
#define GREEN_START (1 << 15)

// VAR_RESULT = 0 not started, 1 started, 2 done
void AshenGreenState(void)
{
    u16 v = VarGet(VAR_ASHEN_LETTERS);
    gSpecialVar_Result = (v & GREEN_DONE) ? 2 : ((v & GREEN_START) ? 1 : 0);
}

// VAR_0x8004 = 1 start, 2 done
void AshenGreenSet(void)
{
    VarSet(VAR_ASHEN_LETTERS, VarGet(VAR_ASHEN_LETTERS) | (gSpecialVar_0x8004 == 2 ? GREEN_DONE : GREEN_START));
}

static bool32 AshenGreenGrowing(u32 area)
{
    u32 i, berry = ItemIdToBerryType(ITEM_SITRUS_BERRY);
    for (i = 0; sAshenGreenTrees[area][i] != BERRY_TREE_NONE; i++)
    {
        u32 id = sAshenGreenTrees[area][i], stage = GetStageByBerryTreeId(id);
        if (GetBerryTypeByBerryTreeId(id) == berry && stage != BERRY_STAGE_NO_BERRY)
            return TRUE;
    }
    return FALSE;
}

// Logs every place with a Sitrus growing now. VAR_RESULT = places logged in all, VAR_0x8005 = newly logged this visit,
// VAR_0x8006 = the first place still missing (6 if none).
void AshenGreenSurvey(void)
{
    u32 i, n = 0, fresh = 0, v = VarGet(VAR_ASHEN_LETTERS);
    for (i = 0; i < ARRAY_COUNT(sAshenGreenTrees); i++)
    {
        if (!((v >> (GREEN_SHIFT + i)) & 1) && AshenGreenGrowing(i))
        {
            v |= 1 << (GREEN_SHIFT + i);
            fresh++;
        }
    }
    VarSet(VAR_ASHEN_LETTERS, v);
    gSpecialVar_0x8006 = ARRAY_COUNT(sAshenGreenTrees);
    for (i = 0; i < ARRAY_COUNT(sAshenGreenTrees); i++)
    {
        if ((v >> (GREEN_SHIFT + i)) & 1)
            n++;
        else if (gSpecialVar_0x8006 == ARRAY_COUNT(sAshenGreenTrees))
            gSpecialVar_0x8006 = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = fresh;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE VIGIL (tools/ashen/gen_vigil.py). VAR_ASHEN_VIGIL: bits 0-5 lit, 8-13 paid, 14 done, 15 started.
#define ASHEN_VIGIL_COUNT 6

static u32 CountVigil(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_VIGIL_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenVigilTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_VIGIL) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenVigilSet(void)
{
    VarSet(VAR_ASHEN_VIGIL, VarGet(VAR_ASHEN_VIGIL) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = places lit, VAR_0x8005 = the first one still dark (ASHEN_VIGIL_COUNT if none)
void AshenVigilFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_VIGIL);
    gSpecialVar_Result = CountVigil(v, 0);
    for (i = 0; i < ASHEN_VIGIL_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first place lit but not paid for (marked paid now), ASHEN_VIGIL_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenVigilNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_VIGIL);
    for (i = 0; i < ASHEN_VIGIL_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_VIGIL, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountVigil(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE SIRENS (tools/ashen/gen_sirens.py). VAR_ASHEN_SIRENS: bits 0-5 spliced, 8-13 paid, 14 done,
// 15 started.
#define ASHEN_SIREN_COUNT 6

static u32 CountSirens(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_SIREN_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenSirenTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_SIRENS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenSirenSet(void)
{
    VarSet(VAR_ASHEN_SIRENS, VarGet(VAR_ASHEN_SIRENS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = sirens spliced, VAR_0x8005 = the first one still dead (ASHEN_SIREN_COUNT if none)
void AshenSirenFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_SIRENS);
    gSpecialVar_Result = CountSirens(v, 0);
    for (i = 0; i < ASHEN_SIREN_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first siren spliced but not paid for (marked paid now), ASHEN_SIREN_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenSirenNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_SIRENS);
    for (i = 0; i < ASHEN_SIREN_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_SIRENS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountSirens(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE ROSE WINDOW (tools/ashen/gen_glass.py). VAR_ASHEN_GLASS: bits 0-5 panels found, 8-13 paid for, 14 done.
#define ASHEN_GLASS_COUNT 6

static u32 CountGlass(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_GLASS_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenGlassTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_GLASS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenGlassSet(void)
{
    VarSet(VAR_ASHEN_GLASS, VarGet(VAR_ASHEN_GLASS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_GLASS_COUNT if none)
void AshenGlassFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_GLASS);
    gSpecialVar_Result = CountGlass(v, 0);
    for (i = 0; i < ASHEN_GLASS_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_GLASS_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenGlassNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_GLASS);
    for (i = 0; i < ASHEN_GLASS_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_GLASS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountGlass(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE LOST EXHIBITS (tools/ashen/gen_exhibits.py). VAR_ASHEN_EXHIBITS: bits 0-5 found, 8-13 paid for, 14 done.
#define ASHEN_EXHIBIT_COUNT 6

static u32 CountExhibits(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_EXHIBIT_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenExhibitTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_EXHIBITS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenExhibitSet(void)
{
    VarSet(VAR_ASHEN_EXHIBITS, VarGet(VAR_ASHEN_EXHIBITS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_EXHIBIT_COUNT if none)
void AshenExhibitFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_EXHIBITS);
    gSpecialVar_Result = CountExhibits(v, 0);
    for (i = 0; i < ASHEN_EXHIBIT_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_EXHIBIT_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenExhibitNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_EXHIBITS);
    for (i = 0; i < ASHEN_EXHIBIT_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_EXHIBITS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountExhibits(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE BRASS BAND (tools/ashen/gen_band.py). VAR_ASHEN_BAND: 0-5 players found, 8-13 paid, 14 done, 15 started.
#define ASHEN_BAND_COUNT 6

static u32 CountBand(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_BAND_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

void AshenBandTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_BAND) >> gSpecialVar_0x8004) & 1;
}

void AshenBandSet(void)
{
    VarSet(VAR_ASHEN_BAND, VarGet(VAR_ASHEN_BAND) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = players found, VAR_0x8005 = the first one still missing (ASHEN_BAND_COUNT if none)
void AshenBandFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_BAND);
    gSpecialVar_Result = CountBand(v, 0);
    for (i = 0; i < ASHEN_BAND_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first player found but not paid for (marked now), ASHEN_BAND_COUNT if none; VAR_0x8005 = paid after
void AshenBandNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_BAND);
    for (i = 0; i < ASHEN_BAND_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_BAND, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountBand(v, 8);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE FOSSIL BENCH (tools/ashen/gen_fossils.py). VAR_ASHEN_FOSSILS: one bit per kind revived.
// VAR_0x8004 = kind -> sets its bit
void AshenFossilSet(void)
{
    VarSet(VAR_ASHEN_FOSSILS, VarGet(VAR_ASHEN_FOSSILS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = kinds revived
void AshenFossilCount(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_FOSSILS);
    for (i = 0; i < 11; i++)
        n += (v >> i) & 1;
    gSpecialVar_Result = n;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: generic bit specials (round 19). VAR_0x8005 = the var, VAR_0x8004 = the bit.
#include "string_util.h"
#include "constants/characters.h"

void AshenBitTest(void)
{
    gSpecialVar_Result = (VarGet(gSpecialVar_0x8005) >> gSpecialVar_0x8004) & 1;
}

void AshenBitSet(void)
{
    VarSet(gSpecialVar_0x8005, VarGet(gSpecialVar_0x8005) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = how many of bits 0..VAR_0x8004-1 of var VAR_0x8005 are set, VAR_0x8006 = the first clear one (0xFF if none)
void AshenBitCount(void)
{
    u32 i, n = 0, first = 0xFF, v = VarGet(gSpecialVar_0x8005);
    for (i = 0; i < gSpecialVar_0x8004; i++)
    {
        if ((v >> i) & 1)
            n++;
        else if (first == 0xFF)
            first = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8006 = first;
}

// THE STOPPED CLOCKS: gStringVar1 = the time now, "16:05"
void AshenBufferClockTime(void)
{
    u8 *p;
    RtcCalcLocalTime();
    p = ConvertIntToDecimalStringN(gStringVar1, gLocalTime.hours, STR_CONV_MODE_LEFT_ALIGN, 2);
    *p++ = CHAR_COLON;
    ConvertIntToDecimalStringN(p, gLocalTime.minutes, STR_CONV_MODE_LEADING_ZEROS, 2);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: HIDDEN GROTTOS (tools/ashen/gen_grottos.py). VAR_ASHEN_GROTTOS: bits 0-2 POKeMON met, 4-6 item taken,
// 8-10 grotto found; grottos 3-5 the same bits of VAR_ASHEN_GROTTOS2, addressed as bit + 16; grottos 6-8 the same bits
// of VAR_ASHEN_GROTTOS3, addressed as bit + 32.

static u16 AshenGrottoVar(u32 b)
{
    return b >= 32 ? VAR_ASHEN_GROTTOS3 : b >= 16 ? VAR_ASHEN_GROTTOS2 : VAR_ASHEN_GROTTOS;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenGrottoTest(void)
{
    u32 b = gSpecialVar_0x8004;
    gSpecialVar_Result = (VarGet(AshenGrottoVar(b)) >> (b & 15)) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenGrottoSet(void)
{
    u32 b = gSpecialVar_0x8004;
    u16 var = AshenGrottoVar(b);
    VarSet(var, VarGet(var) | (1 << (b & 15)));
}

// the nine found bits as one number (grotto i = bit i)
u32 AshenGrottoFoundMask(void)
{
    return ((VarGet(VAR_ASHEN_GROTTOS) >> 8) & 7) | (((VarGet(VAR_ASHEN_GROTTOS2) >> 8) & 7) << 3)
         | (((VarGet(VAR_ASHEN_GROTTOS3) >> 8) & 7) << 6);
}

// VAR_RESULT = grottos found
void AshenGrottoFound(void)
{
    u32 v = AshenGrottoFoundMask(), n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    gSpecialVar_Result = n;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: the FIELD JOURNAL's LEDGER (tools/ashen/gen_journal.py). VAR_0x8004 = quest -> VAR_RESULT = progress.
void AshenReturnCaught(void);
u32 AshenGrottoFoundMask(void);

static u32 AshenLedgerBits(u32 v, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += (v >> i) & 1;
    return c;
}

static u32 AshenLedgerFlags(u32 first, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += FlagGet(first + i) ? 1 : 0;
    return c;
}

void AshenLedgerCount(void)
{
    u32 r = 0;
    switch (gSpecialVar_0x8004)
    {
    case 0: r = AshenLedgerBits(VarGet(VAR_ASHEN_LETTERS), 7); break;
    case 1: r = AshenLedgerBits(VarGet(VAR_ASHEN_STRAYS), 6); break;
    case 2: r = AshenLedgerBits(VarGet(VAR_ASHEN_INQUIRY), 6); break;
    case 3: r = AshenLedgerBits(VarGet(VAR_ASHEN_PHOTOS), 6); break;
    case 4: AshenReturnCaught(); r = gSpecialVar_Result; break;
    case 5: r = AshenLedgerFlags(FLAG_ASHEN_NAMES_1, 12); break;
    case 6: r = AshenLedgerFlags(FLAG_ASHEN_BOUNTY_1, 7); break;
    case 7: r = AshenLedgerFlags(FLAG_ASHEN_PAGE_1, 4); break;
    case 8: r = AshenLedgerFlags(FLAG_ASHEN_SHUTTLE_SALTGATE, 6) + (FlagGet(FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE) ? 1 : 0); break;
    case 9: r = VarGet(VAR_CIRCUIT_BEST); break;
    case 10: r = AshenLedgerBits(VarGet(VAR_ASHEN_RETURN) >> 7, 5); break;
    case 11: r = AshenLedgerBits(VarGet(VAR_ASHEN_TOYS), 6); break;
    case 12: r = VarGet(VAR_ASHEN_BARTER); break;
    case 13: { u32 st = (VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF; r = st == 0 ? 0 : (st > 7 ? 6 : st - 1); break; }
    case 14: r = AshenLedgerBits(VarGet(VAR_ASHEN_LETTERS) >> 8, 6); break;
    case 15: r = AshenLedgerBits(VarGet(VAR_ASHEN_VIGIL), 6); break;
    case 16: r = AshenLedgerBits(VarGet(VAR_ASHEN_SIRENS), 6); break;
    case 17: r = AshenLedgerBits(AshenGrottoFoundMask(), 9); break;
    case 18: r = AshenLedgerBits(VarGet(VAR_ASHEN_GLASS), 6); break;
    case 19: r = AshenLedgerBits(VarGet(VAR_ASHEN_EXHIBITS), 6); break;
    case 20: r = AshenLedgerBits(VarGet(VAR_ASHEN_BAND), 6); break;
    case 21: r = AshenLedgerBits(VarGet(VAR_ASHEN_FOSSILS), 11); break;
    case 22: r = AshenLedgerBits(VarGet(VAR_ASHEN_CLOCKS), 6); break;
    case 23: r = AshenLedgerBits(VarGet(VAR_ASHEN_WANTED), 7); break;
    case 24: r = AshenLedgerBits(VarGet(VAR_ASHEN_CREW), 6); break;
    case 25: r = AshenLedgerBits(VarGet(VAR_ASHEN_SCHOOL), 6); break;
    case 26: r = AshenLedgerBits(VarGet(VAR_ASHEN_RECIPES) >> 8, 6); break;
    case 27: r = AshenLedgerBits(VarGet(VAR_ASHEN_WEATHER), 6); break;
    case 28: r = AshenLedgerBits(VarGet(VAR_ASHEN_MURAL), 6); break;
    }
    gSpecialVar_Result = r;
}
