// Ashen Requiem: THE DAILY BOUT (tools/ashen/gen_challenge.py writes this file). Rule of the day = RTC day % 8.
// No EWRAM data here (this file links before ashen_harness.c).
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/vars.h"

extern u8 gAshenRematchLevel;

enum { RULE_MONO, RULE_NO_ITEMS, RULE_LV50, RULE_THREE, RULE_NO_ITEMS_LV50 };

static const struct { u8 kind; u8 type; const u8 *name; } sRules[8] = {
    { RULE_MONO, TYPE_FIRE, COMPOUND_STRING("FIRE POKéMON ONLY") },
    { RULE_NO_ITEMS, 0, COMPOUND_STRING("NO ITEMS") },
    { RULE_MONO, TYPE_WATER, COMPOUND_STRING("WATER POKéMON ONLY") },
    { RULE_LV50, 0, COMPOUND_STRING("LEVEL 50 OR UNDER") },
    { RULE_MONO, TYPE_GRASS, COMPOUND_STRING("GRASS POKéMON ONLY") },
    { RULE_THREE, 0, COMPOUND_STRING("THREE POKéMON AT MOST") },
    { RULE_MONO, TYPE_ELECTRIC, COMPOUND_STRING("ELECTRIC POKéMON ONLY") },
    { RULE_NO_ITEMS_LV50, 0, COMPOUND_STRING("NO ITEMS, LEVEL 50 OR UNDER") },
};

static u32 Today(void)
{
    RtcCalcLocalTime();
    return gLocalTime.days;
}

// VAR_RESULT = today's rule (0-7); STR_VAR_1 = its name; VAR_0x8005 = TRUE if it shuts the Bag
void AshenChallengeToday(void)
{
    u32 r = Today() % 8;
    gSpecialVar_Result = r;
    StringCopy(gStringVar1, sRules[r].name);
    gSpecialVar_0x8005 = (sRules[r].kind == RULE_NO_ITEMS || sRules[r].kind == RULE_NO_ITEMS_LV50);
}

// VAR_RESULT = 0 if the party keeps today's rule, else 1; STR_VAR_2 = the first POKeMON that breaks it
void AshenChallengeCheck(void)
{
    u32 r = Today() % 8, i, n = 0;
    gSpecialVar_Result = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES);
        bool32 bad = FALSE;
        if (species == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
            continue;
        n++;
        switch (sRules[r].kind)
        {
        case RULE_MONO:
            bad = GetSpeciesType(species, 0) != sRules[r].type && GetSpeciesType(species, 1) != sRules[r].type;
            break;
        case RULE_NO_ITEMS:
            bad = GetMonData(mon, MON_DATA_HELD_ITEM) != ITEM_NONE;
            break;
        case RULE_LV50:
            bad = GetMonData(mon, MON_DATA_LEVEL) > 50;
            break;
        case RULE_THREE:
            bad = n > 3;
            break;
        case RULE_NO_ITEMS_LV50:
            bad = GetMonData(mon, MON_DATA_HELD_ITEM) != ITEM_NONE || GetMonData(mon, MON_DATA_LEVEL) > 50;
            break;
        }
        if (bad)
        {
            GetMonData(mon, MON_DATA_NICKNAME, gStringVar2);
            StringGet_Nickname(gStringVar2);
            gSpecialVar_Result = 1;
            return;
        }
    }
}

// raise ORLEN's team for today's bout; VAR_RESULT = which team (0-3)
void AshenChallengeArm(void)
{
    u32 r = Today() % 8, i, top = 0, lv;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES);
        if (species != SPECIES_NONE && !GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG) && GetMonData(&gPlayerParty[i], MON_DATA_LEVEL) > top)
            top = GetMonData(&gPlayerParty[i], MON_DATA_LEVEL);
    }
    if (sRules[r].kind == RULE_LV50 || sRules[r].kind == RULE_NO_ITEMS_LV50)
        lv = 50;
    else
        lv = top > 32 ? top - 2 : 30;
    if (lv > 82)
        lv = 82;
    gAshenRematchLevel = lv;
    gSpecialVar_Result = (Today() / 8) % 4;
}

// VAR_RESULT = today's prize (0-7)
void AshenChallengePrize(void)
{
    gSpecialVar_Result = (Today() * 3 + 1) % 8;
}
