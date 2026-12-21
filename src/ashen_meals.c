// Ashen Requiem: THE LAST LANTERN CAFE (Lanternrow). A meal gives a field buff for a number of steps:
//   1 EMBER STEW        Exp. x1.5 (ApplyExperienceMultipliers, battle_script_commands.c)
//   2 LUCKY HONEY CAKE  four more shiny rolls (pokemon.c, beside the Shiny Charm)
//   3 PEPPER BROTH      wild POKeMON spawn twice as often (SetNewOWESpawnCountdown, wild_encounter_ow.c)
//   4 GLASS CRUMBLE     catch odds x1.5 (ComputeCaptureOdds)
// round 35, unlocked by THE LOST RECIPES (gen_recipes.py: two recipe cards each):
//   5 CINDER TEA        trainer prize money x1.5 (battle_script_commands.c, after the password multiplier)
//   6 SALT PIE          EVs from battles doubled (MonGainEVs, pokemon.c)
//   7 HEARTH BREAD      an overworld wild POKeMON has its hidden ability 1 time in 4 (wild_encounter_ow.c)
// VAR_ASHEN_MEAL: type in bits 12-14, steps left in bits 0-11. A step (TryStartStepCountScript) counts it down; when it
// runs out EventScript_AshenMealWoreOff says so. No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "string_util.h"
#include "constants/vars.h"
#include "constants/characters.h"

static const u16 sMealSteps[] = {0, 600, 300, 400, 400, 500, 500, 400};
static const u8 sMealName1[] = _("EMBER STEW");
static const u8 sMealName2[] = _("HONEY CAKE");
static const u8 sMealName3[] = _("PEPPER BROTH");
static const u8 sMealName4[] = _("GLASS CRUMBLE");
static const u8 sMealName5[] = _("CINDER TEA");
static const u8 sMealName6[] = _("SALT PIE");
static const u8 sMealName7[] = _("HEARTH BREAD");
static const u8 *const sMealNames[] = {NULL, sMealName1, sMealName2, sMealName3, sMealName4, sMealName5, sMealName6, sMealName7};

u32 AshenMealType(void)
{
    u32 v = VarGet(VAR_ASHEN_MEAL);
    return (v & 0xFFF) ? (v >> 12) & 7 : 0;
}

bool32 AshenMealIs(u32 type)
{
    return AshenMealType() == type;
}

// TRUE on the step the meal runs out
bool32 AshenMealStep(void)
{
    u32 v = VarGet(VAR_ASHEN_MEAL);
    if ((v & 0xFFF) == 0)
        return FALSE;
    v--;
    if ((v & 0xFFF) == 0)
    {
        VarSet(VAR_ASHEN_MEAL, 0);
        return TRUE;
    }
    VarSet(VAR_ASHEN_MEAL, v);
    return FALSE;
}

// VAR_0x8004 = meal 1-4: start it (replaces any meal)
void AshenMealEat(void)
{
    u32 t = gSpecialVar_0x8004;
    if (t == 0 || t > 7)
        return;
    VarSet(VAR_ASHEN_MEAL, (t << 12) | sMealSteps[t]);
}

// VAR_RESULT = current meal (0 none), gStringVar1 = its name, gStringVar2 = steps left
void AshenMealStatus(void)
{
    u32 t = AshenMealType();
    gSpecialVar_Result = t;
    if (t == 0)
        return;
    StringCopy(gStringVar1, sMealNames[t]);
    ConvertIntToDecimalStringN(gStringVar2, VarGet(VAR_ASHEN_MEAL) & 0xFFF, STR_CONV_MODE_LEFT_ALIGN, 4);
}

// for the start menu's field notes: "STEW 312" style short name into dest, FALSE if no meal
static const u8 sMealShort1[] = _("STEW");
static const u8 sMealShort2[] = _("CAKE");
static const u8 sMealShort3[] = _("BROTH");
static const u8 sMealShort4[] = _("CRUMBLE");
static const u8 sMealShort5[] = _("TEA");
static const u8 sMealShort6[] = _("PIE");
static const u8 sMealShort7[] = _("BREAD");
static const u8 *const sMealShort[] = {NULL, sMealShort1, sMealShort2, sMealShort3, sMealShort4, sMealShort5, sMealShort6, sMealShort7};
bool32 AshenMealShort(u8 *dest)
{
    u32 t = AshenMealType();
    if (t == 0)
        return FALSE;
    dest = StringCopy(dest, sMealShort[t]);
    *dest++ = CHAR_SPACE;
    ConvertIntToDecimalStringN(dest, VarGet(VAR_ASHEN_MEAL) & 0xFFF, STR_CONV_MODE_LEFT_ALIGN, 4);
    return TRUE;
}
