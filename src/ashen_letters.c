// Ashen Requiem: THE LAST POST, the undelivered letters side quest (tools/ashen/gen_letters.py writes the scripts).
// Delivered letters are bits 0-6 of VAR_ASHEN_LETTERS.
#include "global.h"
#include "event_data.h"
#include "constants/vars.h"
#include "pokemon.h"
#include "rtc.h"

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
