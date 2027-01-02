// Ashen Requiem: Reborn / Rejuvenation-style passwords.
// Typed on a naming screen (NAMING_SCREEN_PASSWORD) at the start of a new game or at any PC (PASSWORDS), driven by
// data/scripts/ashen_passwords.inc. Case-insensitive, except "Demon". Toggles are save flags (FLAG_ASHEN_PW_*), the level
// options and the mono type are vars. Entering a toggle that's on asks whether to turn it off.
// The effects are hooked where the game does the thing (see the "Ashen Requiem: password" comments):
// trainer IVs/EVs/levels (battle_setup.c), items in battle (battle_util.c / battle_ai_items.c), prize money and sale
// prices, Exp. and EVs gained, the damage roll, ability weather, AI omniscience, IVs of POKéMON you get, Wonder Trade.
#include "global.h"
#include "ashen_passwords.h"
#include "battle.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "event_data.h"
#include "item.h"
#include "main.h"
#include "naming_screen.h"
#include "overworld.h"
#include "pokedex.h"
#include "pokemon.h"
#include "random.h"
#include "string_util.h"
#include "constants/battle.h"
#include "constants/characters.h"
#include "constants/items.h"
#include "constants/region_map_sections.h"

// ---------------------------------------------------------------------------
// The toggles

enum
{
    PW_NOITEMS,
    PW_STOPITEMS,
    PW_NOPENNY,
    PW_MONEYBAGS,
    PW_FULLIVS,
    PW_EMPTYIVS,
    PW_NOEXP,
    PW_STOPGAINS,
    PW_OPP0IV,
    PW_OPP0EV,
    PW_OPP31IV,
    PW_OPP252EV,
    PW_OPP85EV,
    PW_NOROLLS,
    PW_GEN5WEATHER,
    PW_AICHEATS,
    PW_NUZLOCKE,
    PW_TOGGLE_COUNT
};

struct AshenToggle
{
    u16 flag;
    u8 rival1, rival2;      // turned off when this one turns on (PW_TOGGLE_COUNT = none)
    const u8 *name;
    const u8 *desc;
};

#define NONE PW_TOGGLE_COUNT
static const struct AshenToggle sToggles[PW_TOGGLE_COUNT] =
{
    [PW_NOITEMS]     = {FLAG_ASHEN_PW_NOITEMS, NONE, NONE, COMPOUND_STRING("NOITEMS"),
                        COMPOUND_STRING("Nobody can use items in trainer\nbattles. POKé BALLS still work.")},
    [PW_STOPITEMS]   = {FLAG_ASHEN_PW_STOPITEMS, NONE, NONE, COMPOUND_STRING("STOPITEMS"),
                        COMPOUND_STRING("Opposing trainers can't use items\nin battle. Held items still work.")},
    [PW_NOPENNY]     = {FLAG_ASHEN_PW_NOPENNY, PW_MONEYBAGS, NONE, COMPOUND_STRING("NOPENNY"),
                        COMPOUND_STRING("Prize money and sale prices are\ncut by 80%.")},
    [PW_MONEYBAGS]   = {FLAG_ASHEN_PW_MONEYBAGS, PW_NOPENNY, NONE, COMPOUND_STRING("MONEYBAGS"),
                        COMPOUND_STRING("Trainers pay double prize money.")},
    [PW_FULLIVS]     = {FLAG_ASHEN_PW_FULLIVS, PW_EMPTYIVS, NONE, COMPOUND_STRING("FULLIVS"),
                        COMPOUND_STRING("POKéMON you catch or receive have\n31 IVs in every stat.")},
    [PW_EMPTYIVS]    = {FLAG_ASHEN_PW_EMPTYIVS, PW_FULLIVS, NONE, COMPOUND_STRING("EMPTYIVS"),
                        COMPOUND_STRING("POKéMON you catch or receive have\n0 IVs in every stat.")},
    [PW_NOEXP]       = {FLAG_ASHEN_PW_NOEXP, NONE, NONE, COMPOUND_STRING("NOEXP"),
                        COMPOUND_STRING("Your POKéMON gain no Exp. Points\nfrom battles.")},
    [PW_STOPGAINS]   = {FLAG_ASHEN_PW_STOPGAINS, NONE, NONE, COMPOUND_STRING("STOPGAINS"),
                        COMPOUND_STRING("Your POKéMON gain no EVs from\nbattles.")},
    [PW_OPP0IV]      = {FLAG_ASHEN_PW_OPP0IV, PW_OPP31IV, NONE, COMPOUND_STRING("OPP0IV"),
                        COMPOUND_STRING("Opposing trainers' POKéMON have\n0 IVs.")},
    [PW_OPP0EV]      = {FLAG_ASHEN_PW_OPP0EV, PW_OPP252EV, PW_OPP85EV, COMPOUND_STRING("OPP0EV"),
                        COMPOUND_STRING("Opposing trainers' POKéMON have\n0 EVs.")},
    [PW_OPP31IV]     = {FLAG_ASHEN_PW_OPP31IV, PW_OPP0IV, NONE, COMPOUND_STRING("HIGHSTANDARD"),
                        COMPOUND_STRING("Opposing trainers' POKéMON have\n31 IVs in every stat.")},
    [PW_OPP252EV]    = {FLAG_ASHEN_PW_OPP252EV, PW_OPP0EV, PW_OPP85EV, COMPOUND_STRING("FULLEVS"),
                        COMPOUND_STRING("Opposing trainers' POKéMON have\n252 EVs in every stat.")},
    [PW_OPP85EV]     = {FLAG_ASHEN_PW_OPP85EV, PW_OPP0EV, PW_OPP252EV, COMPOUND_STRING("FLATEVS"),
                        COMPOUND_STRING("Opposing trainers' POKéMON have\n85 EVs in every stat.")},
    [PW_NOROLLS]     = {FLAG_ASHEN_PW_NOROLLS, NONE, NONE, COMPOUND_STRING("NODAMAGEROLL"),
                        COMPOUND_STRING("Damage never rolls: every hit\ndoes 93% of its range.")},
    [PW_GEN5WEATHER] = {FLAG_ASHEN_PW_GEN5WEATHER, NONE, NONE, COMPOUND_STRING("GEN5WEATHER"),
                        COMPOUND_STRING("Weather set by an Ability lasts\nuntil something replaces it.")},
    [PW_AICHEATS]    = {FLAG_ASHEN_PW_AICHEATS, NONE, NONE, COMPOUND_STRING("OMNISCIENCE"),
                        COMPOUND_STRING("Trainers know all of your\nPOKéMON and their moves.")},
    [PW_NUZLOCKE]    = {FLAG_ASHEN_PW_NUZLOCKE, NONE, NONE, COMPOUND_STRING("NUZLOCKE"),
                        COMPOUND_STRING("Only the first wild POKéMON in\neach area can be caught. Dupes\land shinies don't count.\pA POKéMON that faints can't be\nhealed or revived.")},
};
#undef NONE

// ---------------------------------------------------------------------------
// The words

enum
{
    KIND_TOGGLE,    // arg = PW_*
    KIND_PACK,      // arg = pack index
    KIND_GIFT,      // arg = gift index
    KIND_BUILTIN,   // arg = builtin message index
    KIND_LEVEL,
    KIND_PERCENT,
    KIND_MONO,      // arg = TYPE_*
    KIND_SECRET,
};

enum { GIFT_EXP_SHARE, GIFT_SHINY_CHARM, GIFT_MINTS, GIFT_POWER_PACK, GIFT_COUNT };

struct AshenWord
{
    const u8 *word;     // lower case
    u8 kind;
    u8 arg;
};

static const struct AshenWord sWords[] =
{
    {COMPOUND_STRING("noitems"),      KIND_TOGGLE, PW_NOITEMS},
    {COMPOUND_STRING("stopitems"),    KIND_TOGGLE, PW_STOPITEMS},
    {COMPOUND_STRING("nopenny"),      KIND_TOGGLE, PW_NOPENNY},
    {COMPOUND_STRING("moneybags"),    KIND_TOGGLE, PW_MONEYBAGS},
    {COMPOUND_STRING("richboy"),      KIND_TOGGLE, PW_MONEYBAGS},
    {COMPOUND_STRING("doublemoney"),  KIND_TOGGLE, PW_MONEYBAGS},
    {COMPOUND_STRING("fullivs"),      KIND_TOGGLE, PW_FULLIVS},
    {COMPOUND_STRING("31ivs"),        KIND_TOGGLE, PW_FULLIVS},
    {COMPOUND_STRING("allivs"),       KIND_TOGGLE, PW_FULLIVS},
    {COMPOUND_STRING("mischievous"),  KIND_TOGGLE, PW_FULLIVS},
    {COMPOUND_STRING("emptyivs"),     KIND_TOGGLE, PW_EMPTYIVS},
    {COMPOUND_STRING("0ivs"),         KIND_TOGGLE, PW_EMPTYIVS},
    {COMPOUND_STRING("noivs"),        KIND_TOGGLE, PW_EMPTYIVS},
    {COMPOUND_STRING("noexp"),        KIND_TOGGLE, PW_NOEXP},
    {COMPOUND_STRING("zeroexp"),      KIND_TOGGLE, PW_NOEXP},
    {COMPOUND_STRING("0exp"),         KIND_TOGGLE, PW_NOEXP},
    {COMPOUND_STRING("stopgains"),    KIND_TOGGLE, PW_STOPGAINS},
    {COMPOUND_STRING("opp0iv"),       KIND_TOGGLE, PW_OPP0IV},
    {COMPOUND_STRING("opp0ev"),       KIND_TOGGLE, PW_OPP0EV},
    {COMPOUND_STRING("highstandard"), KIND_TOGGLE, PW_OPP31IV},
    {COMPOUND_STRING("opp31iv"),      KIND_TOGGLE, PW_OPP31IV},
    {COMPOUND_STRING("fullevs"),      KIND_TOGGLE, PW_OPP252EV},
    {COMPOUND_STRING("opp252ev"),     KIND_TOGGLE, PW_OPP252EV},
    {COMPOUND_STRING("flatevs"),      KIND_TOGGLE, PW_OPP85EV},
    {COMPOUND_STRING("85evs"),        KIND_TOGGLE, PW_OPP85EV},
    {COMPOUND_STRING("nodamageroll"), KIND_TOGGLE, PW_NOROLLS},
    {COMPOUND_STRING("norolls"),      KIND_TOGGLE, PW_NOROLLS},
    {COMPOUND_STRING("rolls"),        KIND_TOGGLE, PW_NOROLLS},
    {COMPOUND_STRING("gen5weather"),  KIND_TOGGLE, PW_GEN5WEATHER},
    {COMPOUND_STRING("omniscience"),  KIND_TOGGLE, PW_AICHEATS},
    {COMPOUND_STRING("aicheats"),     KIND_TOGGLE, PW_AICHEATS},
    {COMPOUND_STRING("nuzlocke"),     KIND_TOGGLE, PW_NUZLOCKE},
    {COMPOUND_STRING("litemode"),     KIND_PACK, 0},
    {COMPOUND_STRING("easymode"),     KIND_PACK, 1},
    {COMPOUND_STRING("hardmode"),     KIND_PACK, 2},
    {COMPOUND_STRING("casspack"),     KIND_PACK, 3},
    {COMPOUND_STRING("goodtaste"),    KIND_PACK, 3},
    {COMPOUND_STRING("qol"),          KIND_PACK, 4},
    {COMPOUND_STRING("freeexpall"),   KIND_GIFT, GIFT_EXP_SHARE},
    {COMPOUND_STRING("shinycharm"),   KIND_GIFT, GIFT_SHINY_CHARM},
    {COMPOUND_STRING("earlyshiny"),   KIND_GIFT, GIFT_SHINY_CHARM},
    {COMPOUND_STRING("mintyfresh"),   KIND_GIFT, GIFT_MINTS},
    {COMPOUND_STRING("mintpack"),     KIND_GIFT, GIFT_MINTS},
    {COMPOUND_STRING("powerpack"),    KIND_GIFT, GIFT_POWER_PACK},
    {COMPOUND_STRING("easyhms"),      KIND_BUILTIN, 0},
    {COMPOUND_STRING("nohms"),        KIND_BUILTIN, 0},
    {COMPOUND_STRING("hmitems"),      KIND_BUILTIN, 0},
    {COMPOUND_STRING("notmxneeded"),  KIND_BUILTIN, 0},
    {COMPOUND_STRING("nopoisondam"),  KIND_BUILTIN, 1},
    {COMPOUND_STRING("antidote"),     KIND_BUILTIN, 1},
    {COMPOUND_STRING("hardcap"),      KIND_BUILTIN, 2},
    {COMPOUND_STRING("noevcap"),      KIND_BUILTIN, 3},
    {COMPOUND_STRING("gen2mode"),     KIND_BUILTIN, 3},
    {COMPOUND_STRING("leveloffset"),  KIND_LEVEL, 0},
    {COMPOUND_STRING("setlevel"),     KIND_LEVEL, 0},
    {COMPOUND_STRING("flatlevel"),    KIND_LEVEL, 0},
    {COMPOUND_STRING("percentlevel"), KIND_PERCENT, 0},
    {COMPOUND_STRING("levelpercent"), KIND_PERCENT, 0},
    {COMPOUND_STRING("0312"),         KIND_SECRET, 0},
    {COMPOUND_STRING("cinderhall"),   KIND_SECRET, 1},
};

static const u8 sPackLitemode[] = {PW_OPP0IV, PW_OPP0EV, PW_TOGGLE_COUNT};
static const u8 sPackEasymode[] = {PW_FULLIVS, PW_MONEYBAGS, PW_OPP0IV, PW_OPP0EV, PW_STOPITEMS, PW_TOGGLE_COUNT};
static const u8 sPackHardmode[] = {PW_NOITEMS, PW_NOPENNY, PW_OPP252EV, PW_EMPTYIVS, PW_TOGGLE_COUNT};
static const u8 sPackCasspack[] = {PW_NOITEMS, PW_FULLIVS, PW_NOROLLS, PW_OPP31IV, PW_TOGGLE_COUNT};
static const u8 sPackQol[]      = {PW_TOGGLE_COUNT}; // gifts only
static const u8 *const sPacks[] = {sPackLitemode, sPackEasymode, sPackHardmode, sPackCasspack, sPackQol};
static const u8 *const sPackNames[] =
{
    COMPOUND_STRING("LITEMODE"), COMPOUND_STRING("EASYMODE"), COMPOUND_STRING("HARDMODE"),
    COMPOUND_STRING("CASSPACK"), COMPOUND_STRING("QOL"),
};

// Demon (case-sensitive): every player-friendly code (not Exp, Mono or Nuzlocke) + the MON TOOLS.
static const u8 sDemonToggles[] = {PW_FULLIVS, PW_MONEYBAGS, PW_TOGGLE_COUNT};

static const u8 *const sBuiltins[] =
{
    COMPOUND_STRING("Field tools already do the work of\nHMs here. No POKéMON has to learn\lthem."),
    COMPOUND_STRING("Poison already can't hurt your\nPOKéMON outside of battle here."),
    COMPOUND_STRING("Level caps are always on in\nASHEN REQUIEM."),
    COMPOUND_STRING("There's no 510 EV cap here. Every\nstat can already take 252."),
};

static const u8 *const sSecrets[] =
{
    COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}The screen flickers.\pEvery clock in CINDERHALL stopped\nat 03:12. Some of them still say so."),
    COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}The screen flickers.\pPOPULATION: 61,000\nPOPULATION: 0\pThe second line is crossed out\nin pen. Someone wrote: STILL HERE."),
};

static const struct { const u8 *word; u8 type; } sTypeWords[] =
{
    {COMPOUND_STRING("normal"), TYPE_NORMAL},     {COMPOUND_STRING("fire"), TYPE_FIRE},
    {COMPOUND_STRING("water"), TYPE_WATER},       {COMPOUND_STRING("grass"), TYPE_GRASS},
    {COMPOUND_STRING("electric"), TYPE_ELECTRIC}, {COMPOUND_STRING("ice"), TYPE_ICE},
    {COMPOUND_STRING("fighting"), TYPE_FIGHTING}, {COMPOUND_STRING("poison"), TYPE_POISON},
    {COMPOUND_STRING("ground"), TYPE_GROUND},     {COMPOUND_STRING("flying"), TYPE_FLYING},
    {COMPOUND_STRING("psychic"), TYPE_PSYCHIC},   {COMPOUND_STRING("bug"), TYPE_BUG},
    {COMPOUND_STRING("rock"), TYPE_ROCK},         {COMPOUND_STRING("ghost"), TYPE_GHOST},
    {COMPOUND_STRING("dragon"), TYPE_DRAGON},     {COMPOUND_STRING("dark"), TYPE_DARK},
    {COMPOUND_STRING("steel"), TYPE_STEEL},       {COMPOUND_STRING("fairy"), TYPE_FAIRY},
};

static const s8 sLevelOffsets[] = {-10, -5, 5, 10, 20, 0};       // the menu in ashen_passwords.inc, last = off
static const s8 sLevelPercents[] = {-20, 10, 25, 50, 0};

static EWRAM_DATA u8 sInput[16] = {0};
static EWRAM_DATA u8 sPendingOff = 0;

// ---------------------------------------------------------------------------
// Helpers

bool32 AshenPW_On(u32 flag)
{
    return FlagGet(flag);
}

static bool32 ToggleOn(u32 t)
{
    return FlagGet(sToggles[t].flag);
}

static void SetToggle(u32 t, bool32 on)
{
    if (on)
    {
        FlagSet(sToggles[t].flag);
        if (sToggles[t].rival1 != PW_TOGGLE_COUNT)
            FlagClear(sToggles[sToggles[t].rival1].flag);
        if (sToggles[t].rival2 != PW_TOGGLE_COUNT)
            FlagClear(sToggles[sToggles[t].rival2].flag);
    }
    else
    {
        FlagClear(sToggles[t].flag);
    }
}

static void Append(const u8 *s)
{
    StringAppend(gStringVar4, s);
}

// "NAME is on." + description
static void BufferToggleOn(u32 t)
{
    StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
    Append(sToggles[t].name);
    Append(COMPOUND_STRING(" is on.\p"));
    Append(sToggles[t].desc);
}

static bool32 GiveGift(u32 gift)
{
    u32 i;
    switch (gift)
    {
    case GIFT_EXP_SHARE:
        if (FlagGet(FLAG_ASHEN_PW_GOT_EXP_SHARE))
            return FALSE;
        FlagSet(FLAG_ASHEN_PW_GOT_EXP_SHARE);
        AddBagItem(ITEM_EXP_SHARE, 1);
        Append(COMPOUND_STRING("Got the EXP. SHARE. Use it from\nthe bag to switch it off and on.\p"));
        return TRUE;
    case GIFT_SHINY_CHARM:
        if (FlagGet(FLAG_ASHEN_PW_GOT_SHINY_CHARM))
            return FALSE;
        FlagSet(FLAG_ASHEN_PW_GOT_SHINY_CHARM);
        AddBagItem(ITEM_SHINY_CHARM, 1);
        Append(COMPOUND_STRING("Got the SHINY CHARM.\p"));
        return TRUE;
    case GIFT_MINTS:
        if (FlagGet(FLAG_ASHEN_PW_GOT_MINTS))
            return FALSE;
        FlagSet(FLAG_ASHEN_PW_GOT_MINTS);
        for (i = ITEM_LONELY_MINT; i <= ITEM_SERIOUS_MINT; i++)
            AddBagItem(i, 5);
        Append(COMPOUND_STRING("Got 5 of every Nature MINT.\p"));
        return TRUE;
    case GIFT_POWER_PACK:
        if (FlagGet(FLAG_ASHEN_PW_GOT_POWER_PACK))
            return FALSE;
        FlagSet(FLAG_ASHEN_PW_GOT_POWER_PACK);
        AddBagItem(ITEM_MACHO_BRACE, 1);
        for (i = ITEM_POWER_WEIGHT; i <= ITEM_POWER_ANKLET; i++)
            AddBagItem(i, 1);
        Append(COMPOUND_STRING("Got the MACHO BRACE and all six\nPOWER items for EV training.\p"));
        return TRUE;
    }
    return FALSE;
}

// Turns on every toggle in list; appends each name. Returns how many were newly turned on.
static u32 TurnOnList(const u8 *list)
{
    u32 n = 0;
    for (; *list != PW_TOGGLE_COUNT; list++)
    {
        if (!ToggleOn(*list))
        {
            SetToggle(*list, TRUE);
            if (n++)
                Append(COMPOUND_STRING(", "));
            Append(sToggles[*list].name);
        }
    }
    return n;
}

static void Lowercase(u8 *dst, const u8 *src)
{
    u32 i;
    for (i = 0; src[i] != EOS && i < sizeof(sInput) - 1; i++)
        dst[i] = (src[i] >= CHAR_A && src[i] <= CHAR_Z) ? src[i] - CHAR_A + CHAR_a : src[i];
    // drop trailing spaces
    while (i > 0 && dst[i - 1] == CHAR_SPACE)
        i--;
    dst[i] = EOS;
}

// ---------------------------------------------------------------------------
// Specials

void AshenPW_Enter(void)
{
    sInput[0] = EOS;
    DoNamingScreen(NAMING_SCREEN_PASSWORD, sInput, 0, 0, 0, CB2_ReturnToFieldContinueScript);
}

static u32 ApplyDemon(void)
{
    u32 i;
    StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
    if (FlagGet(FLAG_ASHEN_PW_DEMON))
    {
        FlagClear(FLAG_ASHEN_PW_DEMON);
        for (i = 0; sDemonToggles[i] != PW_TOGGLE_COUNT; i++)
            SetToggle(sDemonToggles[i], FALSE);
        Append(COMPOUND_STRING("DEMON is off. FULLIVS and\nMONEYBAGS are off again.\pWhat you were given, you keep."));
        return ASHEN_PW_RESULT_MESSAGE;
    }
    FlagSet(FLAG_ASHEN_PW_DEMON);
    Append(COMPOUND_STRING("DEMON is on.\p"));
    for (i = 0; i < GIFT_COUNT; i++)
        GiveGift(i);
    if (!FlagGet(FLAG_RECEIVED_MON_TOOLS))
    {
        FlagSet(FLAG_RECEIVED_MON_TOOLS);
        AddBagItem(ITEM_MON_TOOLS, 1);
        Append(COMPOUND_STRING("Got the ARCHIVE FIELD UNIT: the\nstat editor and the rest. Register\lit to SELECT.\p"));
    }
    if (TurnOnList(sDemonToggles))
        Append(COMPOUND_STRING(" on."));
    else
        Append(COMPOUND_STRING("Everything DEMON turns on was\nalready on."));
    return ASHEN_PW_RESULT_MESSAGE;
}

// VAR_RESULT = ASHEN_PW_RESULT_*
bool32 AshenDailyCodeTry(const u8 *word);

void AshenPW_Apply(void)
{
    u8 word[sizeof(sInput)];
    u32 i;

    gSpecialVar_Result = ASHEN_PW_RESULT_MESSAGE;
    if (sInput[0] == EOS)
    {
        gSpecialVar_Result = ASHEN_PW_RESULT_EMPTY;
        return;
    }
    if (!StringCompare(sInput, COMPOUND_STRING("Demon")))
    {
        gSpecialVar_Result = ApplyDemon();
        return;
    }
    Lowercase(word, sInput);

    // mono<type> or just the type
    for (i = 0; i < ARRAY_COUNT(sTypeWords); i++)
    {
        const u8 *w = word;
        if (w[0] == CHAR_m && w[1] == CHAR_o && w[2] == CHAR_n && w[3] == CHAR_o)
            w += 4;
        if (!StringCompare(w, sTypeWords[i].word))
        {
            StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
            if (VarGet(VAR_ASHEN_PW_MONO) == sTypeWords[i].type + 1)
            {
                VarSet(VAR_ASHEN_PW_MONO, 0);
                Append(COMPOUND_STRING("MONOTYPE is off."));
            }
            else
            {
                VarSet(VAR_ASHEN_PW_MONO, sTypeWords[i].type + 1);
                Append(COMPOUND_STRING("MONOTYPE is on: "));
                Append(gTypesInfo[sTypeWords[i].type].name);
                Append(COMPOUND_STRING(".\pRandom POKéMON from WONDER TRADE\nwill all be that type."));
            }
            return;
        }
    }

    for (i = 0; i < ARRAY_COUNT(sWords); i++)
    {
        if (StringCompare(word, sWords[i].word))
            continue;
        switch (sWords[i].kind)
        {
        case KIND_TOGGLE:
            if (ToggleOn(sWords[i].arg))
            {
                sPendingOff = sWords[i].arg;
                StringCopy(gStringVar4, sToggles[sWords[i].arg].name);
                Append(COMPOUND_STRING(" is already on.\nTurn it off?"));
                gSpecialVar_Result = ASHEN_PW_RESULT_ASK_OFF;
            }
            else
            {
                SetToggle(sWords[i].arg, TRUE);
                BufferToggleOn(sWords[i].arg);
            }
            return;
        case KIND_PACK:
            StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
            Append(sPackNames[sWords[i].arg]);
            Append(COMPOUND_STRING(":\p"));
            if (sWords[i].arg == 4) // qol: the gifts
            {
                u32 g, given = 0;
                for (g = 0; g < GIFT_COUNT; g++)
                    given += GiveGift(g);
                if (!given)
                    Append(COMPOUND_STRING("You already have all of it."));
            }
            else if (TurnOnList(sPacks[sWords[i].arg]))
            {
                Append(COMPOUND_STRING(" on."));
            }
            else
            {
                Append(COMPOUND_STRING("All of it was already on."));
            }
            return;
        case KIND_GIFT:
            StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
            if (!GiveGift(sWords[i].arg))
                Append(COMPOUND_STRING("You've already been given that."));
            return;
        case KIND_BUILTIN:
            StringCopy(gStringVar4, sBuiltins[sWords[i].arg]);
            return;
        case KIND_LEVEL:
            gSpecialVar_Result = ASHEN_PW_RESULT_LEVEL;
            return;
        case KIND_PERCENT:
            gSpecialVar_Result = ASHEN_PW_RESULT_PERCENT;
            return;
        case KIND_SECRET:
            StringCopy(gStringVar4, sSecrets[sWords[i].arg]);
            return;
        }
    }
    if (AshenDailyCodeTry(word)) // Ashen Requiem: the LANTERN PRESS's daily code (ashen_daily_code.c)
        return;
    StringCopy(gStringVar4, COMPOUND_STRING("ACCESS DENIED.\nThat password isn't recognized."));
}

void AshenPW_ConfirmOff(void)
{
    SetToggle(sPendingOff, FALSE);
    StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
    Append(sToggles[sPendingOff].name);
    Append(COMPOUND_STRING(" is off."));
}

static void BufferSigned(s32 v, bool32 percent)
{
    u8 num[8];
    StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
    if (v == 0)
    {
        Append(percent ? COMPOUND_STRING("PERCENTLEVEL is off.") : COMPOUND_STRING("LEVELOFFSET is off."));
        return;
    }
    Append(COMPOUND_STRING("Opposing trainers' POKéMON are\n"));
    Append(v > 0 ? COMPOUND_STRING("+") : COMPOUND_STRING("-"));
    ConvertIntToDecimalStringN(num, v > 0 ? v : -v, STR_CONV_MODE_LEFT_ALIGN, 3);
    Append(num);
    Append(percent ? COMPOUND_STRING("% in level.") : COMPOUND_STRING(" levels."));
}

// VAR_RESULT = menu index (B = off)
void AshenPW_SetLevelOffset(void)
{
    s32 v = gSpecialVar_Result < ARRAY_COUNT(sLevelOffsets) ? sLevelOffsets[gSpecialVar_Result] : 0;
    VarSet(VAR_ASHEN_PW_LEVEL_OFFSET, (u16)v);
    BufferSigned(v, FALSE);
}

void AshenPW_SetLevelPercent(void)
{
    s32 v = gSpecialVar_Result < ARRAY_COUNT(sLevelPercents) ? sLevelPercents[gSpecialVar_Result] : 0;
    VarSet(VAR_ASHEN_PW_LEVEL_PERCENT, (u16)v);
    BufferSigned(v, TRUE);
}

// gStringVar4 = the active passwords, a few per line
void AshenPW_BufferActive(void)
{
    u32 i, n = 0, lineLen = 0;
    const u8 *names[PW_TOGGLE_COUNT + 4];
    u8 num[8];

    if (FlagGet(FLAG_ASHEN_PW_DEMON))
        names[n++] = COMPOUND_STRING("DEMON");
    for (i = 0; i < PW_TOGGLE_COUNT; i++)
        if (ToggleOn(i))
            names[n++] = sToggles[i].name;

    StringCopy(gStringVar4, COMPOUND_STRING("{COLOR BLUE}{SHADOW LIGHT_BLUE}"));
    if (n == 0 && !VarGet(VAR_ASHEN_PW_MONO) && !VarGet(VAR_ASHEN_PW_LEVEL_OFFSET) && !VarGet(VAR_ASHEN_PW_LEVEL_PERCENT))
    {
        Append(COMPOUND_STRING("No passwords are on."));
        return;
    }
    Append(COMPOUND_STRING("Passwords on:\p"));
    for (i = 0; i < n; i++)
    {
        u32 len = StringLength(names[i]);
        if (i)
        {
            if (lineLen + len + 2 > 26)
            {
                Append((i / 3) % 2 ? COMPOUND_STRING(",\l") : COMPOUND_STRING(",\n"));
                lineLen = 0;
            }
            else
            {
                Append(COMPOUND_STRING(", "));
                lineLen += 2;
            }
        }
        Append(names[i]);
        lineLen += len;
    }
    if (VarGet(VAR_ASHEN_PW_MONO))
    {
        Append(n ? COMPOUND_STRING("\pMONOTYPE: ") : COMPOUND_STRING("MONOTYPE: "));
        Append(gTypesInfo[VarGet(VAR_ASHEN_PW_MONO) - 1].name);
        n++;
    }
    if (VarGet(VAR_ASHEN_PW_LEVEL_OFFSET))
    {
        s16 v = VarGet(VAR_ASHEN_PW_LEVEL_OFFSET);
        Append(n ? COMPOUND_STRING("\pLEVELOFFSET: ") : COMPOUND_STRING("LEVELOFFSET: "));
        Append(v > 0 ? COMPOUND_STRING("+") : COMPOUND_STRING("-"));
        ConvertIntToDecimalStringN(num, v > 0 ? v : -v, STR_CONV_MODE_LEFT_ALIGN, 3);
        Append(num);
        n++;
    }
    if (VarGet(VAR_ASHEN_PW_LEVEL_PERCENT))
    {
        s16 v = VarGet(VAR_ASHEN_PW_LEVEL_PERCENT);
        Append(n ? COMPOUND_STRING("\pPERCENTLEVEL: ") : COMPOUND_STRING("PERCENTLEVEL: "));
        Append(v > 0 ? COMPOUND_STRING("+") : COMPOUND_STRING("-"));
        ConvertIntToDecimalStringN(num, v > 0 ? v : -v, STR_CONV_MODE_LEFT_ALIGN, 3);
        Append(num);
        Append(COMPOUND_STRING("%"));
    }
}

// ---------------------------------------------------------------------------
// Effects

bool32 AshenPW_OpponentIVs(u32 *iv)
{
    if (FlagGet(FLAG_ASHEN_PW_OPP0IV))
        *iv = 0;
    else if (FlagGet(FLAG_ASHEN_PW_OPP31IV))
        *iv = MAX_PER_STAT_IVS;
    else
        return FALSE;
    return TRUE;
}

bool32 AshenPW_OpponentEVs(u32 *ev)
{
    if (FlagGet(FLAG_ASHEN_PW_OPP0EV))
        *ev = 0;
    else if (FlagGet(FLAG_ASHEN_PW_OPP252EV))
        *ev = MAX_PER_STAT_EVS;
    else if (FlagGet(FLAG_ASHEN_PW_OPP85EV))
        *ev = 85;
    else
        return FALSE;
    return TRUE;
}

// After an opposing trainer's party is built: IV/EV overrides and level offsets.
void AshenPW_AdjustTrainerParty(struct Pokemon *party, u32 count)
{
    u32 i, j, iv, ev;
    bool32 setIV = AshenPW_OpponentIVs(&iv);
    bool32 setEV = AshenPW_OpponentEVs(&ev);
    s32 offset = (s16)VarGet(VAR_ASHEN_PW_LEVEL_OFFSET);
    s32 percent = (s16)VarGet(VAR_ASHEN_PW_LEVEL_PERCENT);

    if (!setIV && !setEV && !offset && !percent)
        return;
    for (i = 0; i < count; i++)
    {
        struct Pokemon *mon = &party[i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);
        if (species == SPECIES_NONE)
            continue;
        for (j = 0; j < NUM_STATS; j++)
        {
            if (setIV)
                SetMonData(mon, MON_DATA_HP_IV + j, &iv);
            if (setEV)
                SetMonData(mon, MON_DATA_HP_EV + j, &ev);
        }
        if (offset || percent)
        {
            s32 level = GetMonData(mon, MON_DATA_LEVEL);
            u32 exp;
            level = level + (level * percent) / 100 + offset;
            if (level < 1)
                level = 1;
            if (level > MAX_LEVEL)
                level = MAX_LEVEL;
            exp = gExperienceTables[gSpeciesInfo[species].growthRate][level];
            SetMonData(mon, MON_DATA_EXP, &exp);
            SetMonData(mon, MON_DATA_LEVEL, &level);
        }
        CalculateMonStats(mon);
        {
            u32 hp = GetMonData(mon, MON_DATA_MAX_HP);
            SetMonData(mon, MON_DATA_HP, &hp);
        }
    }
}

// A POKéMON the player catches or is given (GiveCapturedMonToPlayer, Wonder Trade).
void AshenPW_ApplyObtainedIVs(struct Pokemon *mon)
{
    u32 j, iv, hp, maxHp;
    if (FlagGet(FLAG_ASHEN_PW_FULLIVS))
        iv = MAX_PER_STAT_IVS;
    else if (FlagGet(FLAG_ASHEN_PW_EMPTYIVS))
        iv = 0;
    else
        return;
    hp = GetMonData(mon, MON_DATA_HP);
    maxHp = GetMonData(mon, MON_DATA_MAX_HP);
    for (j = 0; j < NUM_STATS; j++)
        SetMonData(mon, MON_DATA_HP_IV + j, &iv);
    CalculateMonStats(mon);
    if (hp == maxHp && hp != 0)   // keep a full mon full
    {
        hp = GetMonData(mon, MON_DATA_MAX_HP);
        SetMonData(mon, MON_DATA_HP, &hp);
    }
}

u32 AshenPW_MoneyMultiplier(u32 money)
{
    if (FlagGet(FLAG_ASHEN_PW_MONEYBAGS))
        return money * 2;
    if (FlagGet(FLAG_ASHEN_PW_NOPENNY))
        return money / 5;
    return money;
}

u32 AshenPW_MonoType(void)
{
    u32 v = VarGet(VAR_ASHEN_PW_MONO);
    return (v > 0 && v < NUMBER_OF_MON_TYPES + 1) ? v - 1 : TYPE_NONE;
}

// ---------------------------------------------------------------------------
// Nuzlocke: one encounter per area (one area = one of our MAPSECs), dupes and shinies don't count, scripted
// (legendary/static) battles are free. Fainted = dead, unless the whole party is down (then the next heal brings them
// back rather than leave the player with nothing).

static s32 AreaFlag(void)
{
    s32 idx = (s32)gMapHeader.regionMapSectionId - MAPSEC_SALTGATE_DOCKS;
    if (idx < 0 || idx >= 48)
        return -1;
    return FLAG_ASHEN_NUZLOCKE_AREAS_START + idx;
}

static bool32 WildMonIsShiny(void)
{
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_IS_SHINY);
}

static bool32 SpeciesAlreadyCaught(enum Species species)
{
    return GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT);
}

bool32 AshenNuzlocke_BlocksCatch(void)
{
    s32 area;
    if (!FlagGet(FLAG_ASHEN_PW_NUZLOCKE) || !AshenIsNormalWildBattle())
        return FALSE;
    if (WildMonIsShiny())
        return FALSE;
    area = AreaFlag();
    if (area < 0)
        return FALSE;
    if (FlagGet(area))
        return TRUE;
    return SpeciesAlreadyCaught(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES));
}

// What the encounter was, noted when the battle starts (the enemy party is gone by the end).
static EWRAM_DATA bool8 sNuzlockeCounts = FALSE;

void AshenNuzlocke_OnWildBattleStart(void)
{
    enum Species species = GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES);
    sNuzlockeCounts = species != SPECIES_NONE && !WildMonIsShiny() && !SpeciesAlreadyCaught(species);
}

// CB2_EndWildBattle: a non-dupe, non-shiny encounter (or any catch) uses up the area.
void AshenNuzlocke_OnWildBattleEnd(void)
{
    s32 area;
    if (!FlagGet(FLAG_ASHEN_PW_NUZLOCKE) || (area = AreaFlag()) < 0)
        return;
    if (gBattleOutcome == B_OUTCOME_CAUGHT || sNuzlockeCounts)
        FlagSet(area);
}

bool32 AshenNuzlocke_IsDead(struct Pokemon *mon)
{
    u32 i;
    if (!FlagGet(FLAG_ASHEN_PW_NUZLOCKE) || GetMonData(mon, MON_DATA_HP) != 0
     || GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    for (i = 0; i < gPartiesCount[B_TRAINER_PLAYER]; i++)
    {
        struct Pokemon *m = &gParties[B_TRAINER_PLAYER][i];
        if (GetMonData(m, MON_DATA_SPECIES) != SPECIES_NONE && !GetMonData(m, MON_DATA_IS_EGG)
         && GetMonData(m, MON_DATA_HP) != 0)
            return TRUE;
    }
    return FALSE;   // everyone's down: let the heal through
}
