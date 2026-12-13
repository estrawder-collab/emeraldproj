// Ashen Requiem: THE LAST POST, the undelivered letters side quest (tools/ashen/gen_letters.py writes the scripts).
// Delivered letters are bits 0-6 of VAR_ASHEN_LETTERS.
#include "global.h"
#include "event_data.h"
#include "constants/vars.h"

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
