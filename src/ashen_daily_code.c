// Ashen Requiem: THE DAILY CODE. Every edition of the LANTERN PRESS prints a HALCYON NET maintenance code on page four
// (a word and three digits, from the RTC day). The newsboys read it out (special AshenDailyCodeBuffer); typed at any PC
// as a password (ashen_passwords.c AshenPW_Apply) it gives the day's small gift once (FLAG_DAILY_ASHEN_CODE).
// No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "item.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/flags.h"
#include "constants/items.h"

static const u8 *const sCodeWords[] = {
    COMPOUND_STRING("EMBER"), COMPOUND_STRING("CINDER"), COMPOUND_STRING("LANTERN"), COMPOUND_STRING("SIGNAL"),
    COMPOUND_STRING("HARBOR"), COMPOUND_STRING("RELAY"), COMPOUND_STRING("STATIC"), COMPOUND_STRING("WIRE"),
    COMPOUND_STRING("ASHFALL"), COMPOUND_STRING("BEACON"), COMPOUND_STRING("FURNACE"), COMPOUND_STRING("SKYWAY"),
};
static const struct { u16 item; u8 count; } sCodeGifts[] = {
    {ITEM_RARE_CANDY, 1}, {ITEM_PP_UP, 1}, {ITEM_ULTRA_BALL, 5}, {ITEM_MAX_REVIVE, 1},
    {ITEM_NUGGET, 1}, {ITEM_HEART_SCALE, 3}, {ITEM_LUM_BERRY, 2}, {ITEM_STAR_PIECE, 1},
};

static u32 DayHash(void)
{
    RtcCalcLocalTime();
    return ((u32)(gLocalTime.days + 1201) * 2654435761u) >> 8;
}

// the code in capitals, e.g. "EMBER417"
static u8 *BufferCode(u8 *dst)
{
    u32 h = DayHash();
    dst = StringCopy(dst, sCodeWords[h % ARRAY_COUNT(sCodeWords)]);
    return ConvertIntToDecimalStringN(dst, 100 + (h >> 8) % 900, STR_CONV_MODE_LEADING_ZEROS, 3);
}

// special: STR_VAR_3 = today's code, STR_VAR_2 = today's gift
void AshenDailyCodeBuffer(void)
{
    u32 g = DayHash() % ARRAY_COUNT(sCodeGifts);
    BufferCode(gStringVar3);
    CopyItemName(sCodeGifts[g].item, gStringVar2);
}

static u8 Lower(u8 c)
{
    return (c >= CHAR_A && c <= CHAR_Z) ? c - CHAR_A + CHAR_a : c;
}

// ashen_passwords.c: `word` is the typed password in lower case. TRUE if it was today's code (gStringVar4 = the answer).
bool32 AshenDailyCodeTry(const u8 *word)
{
    u8 code[16];
    u32 i, g;
    BufferCode(code);
    for (i = 0; code[i] != EOS; i++)
        code[i] = Lower(code[i]);
    if (StringCompare(word, code))
        return FALSE;
    if (FlagGet(FLAG_DAILY_ASHEN_CODE))
    {
        StringCopy(gStringVar4, COMPOUND_STRING("HALCYON NET: code already used.\nA new one prints tomorrow."));
        return TRUE;
    }
    g = DayHash() % ARRAY_COUNT(sCodeGifts);
    if (!CheckBagHasSpace(sCodeGifts[g].item, sCodeGifts[g].count))
    {
        StringCopy(gStringVar4, COMPOUND_STRING("HALCYON NET: code accepted, but\nyour BAG is full. Make room first."));
        return TRUE;
    }
    FlagSet(FLAG_DAILY_ASHEN_CODE);
    AddBagItem(sCodeGifts[g].item, sCodeGifts[g].count);
    CopyItemName(sCodeGifts[g].item, gStringVar2);
    ConvertIntToDecimalStringN(gStringVar1, sCodeGifts[g].count, STR_CONV_MODE_LEFT_ALIGN, 2);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}HALCYON NET: code accepted.\nA supply locker clicks open:\p{STR_VAR_1} x {STR_VAR_2}!"));
    return TRUE;
}
