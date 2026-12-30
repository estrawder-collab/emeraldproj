#include "global.h"
#include "battle.h"
#include "battle_ai_util.h"
#include "battle_anim.h"
#include "battle_controllers.h"
#include "battle_message.h"
#include "battle_setup.h"
#include "battle_tower.h"
#include "battle_z_move.h"
#include "data.h"
#include "event_data.h"
#include "frontier_util.h"
#include "graphics.h"
#include "international_string_util.h"
#include "item.h"
#include "link.h"
#include "menu.h"
#include "palette.h"
#include "party_menu.h"
#include "recorded_battle.h"
#include "string_util.h"
#include "strings.h"
#include "test_runner.h"
#include "text.h"
#include "trainer_hill.h"
#include "window.h"
#include "line_break.h"
#include "constants/abilities.h"
#include "constants/battle_dome.h"
#include "constants/battle_string_ids.h"
#include "constants/comparison_operators.h"
#include "constants/flags.h"
#include "constants/frontier_util.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/opponents.h"
#include "constants/species.h"
#include "constants/trainers.h"
#include "constants/trainer_hill.h"
#include "constants/vars.h"
#include "constants/weather.h"
#include "trainer_slide.h"
#include "battle_message.h"

static u32 BattlerHPPercentage(enum BattlerId battler, enum ComparisonOperators operation, u32 threshold);
static u32 GetPartyMonCount(u32 lastId, struct Pokemon *party, bool32 onlyAlive);
static bool32 DoesTrainerHaveSlideMessage(enum DifficultyLevel difficulty, u32 trainerId, u32 slideId);
static bool32 ShouldRunTrainerSlideFirstCriticalHit(enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideFirstSuperEffectiveHit(enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideFirstSTABMove(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideFirstFainted(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideFirstIneffectiveMove(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideLastSwitchIn(enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideLastHalfHP(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId);
static bool32 ShouldRunTrainerSlideLastLowHp(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId);
static void SetTrainerSlideParameters(enum BattlerId battler, u32* lastId, u32* trainerId, u32* retValue);
static bool32 IsSlideInitalizedOrPlayed(enum BattlerId battler, enum TrainerSlideType slideId);

// Partner trainers must be added as TRAINER_PARTNER(PARTNER_XXXX)
static const u8* const sTrainerSlides[DIFFICULTY_COUNT][TRAINER_PARTNER(PARTNER_COUNT)][TRAINER_SLIDE_COUNT] =
{
    [DIFFICULTY_NORMAL] =
    {
        // >>> ashen slides (tools/ashen/gen_trainer_slides.py)
        [TRAINER_DEX_HARROW_1] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The tide's going out on me.\nOne more cast, then.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_NADIA_KURZ_1] =
        {
            [TRAINER_SLIDE_SELF_Z_MOVE] = COMPOUND_STRING("Every rivet in this yard,\nall at once!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Down to the last girder.\nIt'll hold. It has to.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_FERN_OKONKWO_1] =
        {
            [TRAINER_SLIDE_SELF_Z_MOVE] = COMPOUND_STRING("Roots under ash still grow.\nWatch them push through!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One bed left. I've coaxed\ngreen out of worse soil.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_BRAM_HOLLOWAY_1] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("Stoke it! Let the whole\nKILN see this fire!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last coal in the furnace.\nIt burns the hottest.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_LANTERN_TINKATUFF] =
        {
            [TRAINER_SLIDE_SELF_TERA] = COMPOUND_STRING("Don't look at me like that.\nI'm not done yet!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_LANTERN_LAMPENT] =
        {
            [TRAINER_SLIDE_SELF_TERA] = COMPOUND_STRING("Don't look at me like that.\nI'm not done yet!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_VESPER_LANE_1] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("I read this turn a week ago.\nIt ends the same way.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The cards are thin now.\nOne left to turn.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_TOWER_TINKATON] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The COVENANT says burn it.\nMaybe they're right!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_TOWER_CHANDELURE] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The COVENANT says burn it.\nMaybe they're right!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_JUNO_AND_TAL_1] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("JUNO: Full current!\nTAL: Every line live!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("TAL: Last circuit.\nJUNO: Then we overload it!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_FATHER_OSRIC_1] =
        {
            [TRAINER_SLIDE_SELF_TERA] = COMPOUND_STRING("Let the vigil candle\nburn through the dark.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One soul still kneels.\nThe vigil isn't over.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_SKYE_ARDEN_1] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("Full throttle! Clear the\nsky over the SKYWAY!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last plane in the air.\nI've landed on less.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_SPIRE_CALLOWAY] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The DIRECTOR pays for the\nbest. Let me show you why.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MARA_THANE_1] =
        {
            [TRAINER_SLIDE_SELF_TERA] = COMPOUND_STRING("My father built this city.\nI'll be the one to mend it.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last bloom on the roof.\nIt's still standing.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_CORE_TINKATON] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("If the CORE goes, I go with\nit. Hit me with everything!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last one. Don't you dare\nhold back. Not now.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_CORE_CHANDELURE] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("If the CORE goes, I go with\nit. Hit me with everything!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last one. Don't you dare\nhold back. Not now.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ILSE_MARROW_1] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("I signed that report. I won't\nsign away this fight.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("That's my last. Whatever\nhappens, you've earned it.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ELITE_SABLE] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The badge says stand down.\nI don't take orders from it.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last one left on patrol.\nNo backup is coming.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ELITE_MOIRA] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("Four hundred and twelve.\nI signed every one.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One more name to write.\nDon't let it be yours.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ELITE_VERA] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("One key, one lock. I kept it\nsimple. That was the flaw.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Down to the last seal.\nIt holds. It always held.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ELITE_VARRICK] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("I cleared the sky that night.\nNow I'll clear this field.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last wing in the air.\nHold formation.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CHAMPION_AUREL] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("HALCYON doesn't lose.\nIt outlasts.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One left. CINDERHALL was\nbuilt on less than this.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MERIDIAN_SABLE] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("Off duty or not,\nI still hit hard.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MERIDIAN_MOIRA] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The ledger's closed.\nI'm still counting.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MERIDIAN_VERA] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("I rebuilt the safety.\nTwo keys this time.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MERIDIAN_VARRICK] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("No orders up here.\nJust the wind and me.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MERIDIAN_AUREL] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("The siren never sounded.\nHear this instead!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last card, at the top\nof the mast.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_DEX_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Rain's back in SALTGATE.\nSo am I. Last cast!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_NADIA_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The yard's got new steel.\nLast girder going up!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_FERN_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("MIREWOOD is still black.\nI'll make it green yet.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_BRAM_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Fires out at the KILN?\nNot this one.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_VESPER_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("I didn't read you right\nthe first time. Now I do.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The last card. I never\nlike turning it over.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_JUNO_AND_TAL_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("JUNO: Grid's still live!\nTAL: For one more round!{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("TAL: Last circuit.\nJUNO: Then we overload it!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_OSRIC_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("Every candle is lit now.\nOne more vigil.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One soul still kneels.\nThe vigil isn't over.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_SKYE_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_DYNAMAX] = COMPOUND_STRING("Last run before landing.\nStrap in!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MARA_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_TERA] = COMPOUND_STRING("My father's gone.\nThe garden stays.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last bloom on the roof.\nIt's still standing.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_ILSE_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("An old woman's last stand.\nDon't you dare go easy.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("That's my last. Make\nit count.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_TINKATON_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The pipes can wait.\nThis can't!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CORIN_CHANDELURE_REMATCH] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("The pipes can wait.\nThis can't!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_WREN_1] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last bit of scrap in the heap.\nI can build anything from it.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CALLOWAY_REACH_BURN] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("Still the best money\ncan buy. Watch.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Nowhere left to run.\nSo I'll stand.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CALLOWAY_REACH_SEAL] =
        {
            [TRAINER_SLIDE_SELF_MEGA_EVOLUTION] = COMPOUND_STRING("Still the best money\ncan buy. Watch.{PAUSE_UNTIL_PRESS}"),
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Nowhere left to run.\nSo I'll stand.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MIRE_MAELIS] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The fire wants one more.\nI'll give it.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_MIRE_VOSS] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Decon protocol says fall\nback. I'm not falling back.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CINDER_EMBRY] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The keeper's flame doesn't\ngo out. Not tonight.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CINDER_PELL] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The demolition order stands.\nOne more signature.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_RELAY_KINDLE] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Burn the drives.\nBurn all of it!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_RELAY_HASK] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One partition left.\nI'll wipe it myself.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_UNDERTOW_VARN] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The ground remembers the\nheat. So do I.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_UNDERTOW_REIN] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Counsel moves for\na final motion.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_RESIDENCE_HERALD] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Hear me, little ember!\nOne more sermon!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_RESIDENCE_HOLLIS] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("One asset left. I'll\nliquidate it myself.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_BREAKWATER_ODO] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Last lamp on the\nbreakwater. Keep it lit.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_BREAKWATER_QUENT] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("The harbor closes at dusk.\nYou're out of time.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CAMP_SELWYN] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Detainee 214, last verse.\nSing it with me.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CAMP_VALE] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Name, number, release.\nYou're not released yet.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_STACK_MAGDA] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Stoke the stack!\nOne more burn!{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_STACK_TARRANT] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Three failed inspections.\nThis one I'll pass.{PAUSE_UNTIL_PRESS}"),
        },
        [TRAINER_CIRCUIT_LIORA] =
        {
            [TRAINER_SLIDE_SELF_LAST_SWITCHIN] = COMPOUND_STRING("Final bout of the set!\nGive the crowd a show!{PAUSE_UNTIL_PRESS}"),
        },
        // <<< ashen slides
    },
};

static const u8* const sFrontierTrainerSlides[DIFFICULTY_COUNT][FRONTIER_TRAINERS_COUNT][TRAINER_SLIDE_COUNT] =
{
    [DIFFICULTY_NORMAL] =
    {
    },
};

#define TRAINER_RED_TEST    1
#define TRAINER_LEAF_TEST   2
#define PARTNER_STEVEN_TEST 1

static const u8* const sTestTrainerSlides[DIFFICULTY_COUNT][MAX_TRAINERS_COUNT_EMERALD + PARTNER_COUNT][TRAINER_SLIDE_COUNT] =
{
#include "../test/battle/trainer_slides.h"
};

static u32 BattlerHPPercentage(enum BattlerId battler, enum ComparisonOperators operation, u32 threshold)
{
    switch (operation)
    {
    case LESS_THAN:
        return gBattleMons[battler].hp < (gBattleMons[battler].maxHP / threshold);
    case EQUAL:
        return gBattleMons[battler].hp == (gBattleMons[battler].maxHP / threshold);
    case GREATER_THAN:
        return gBattleMons[battler].hp > (gBattleMons[battler].maxHP / threshold);
    case LESS_THAN_OR_EQUAL:
        return gBattleMons[battler].hp <= (gBattleMons[battler].maxHP / threshold);
    case GREATER_THAN_OR_EQUAL:
        return gBattleMons[battler].hp >= (gBattleMons[battler].maxHP / threshold);
    case NOT_EQUAL:
    default:
        return gBattleMons[battler].hp != (gBattleMons[battler].maxHP / threshold);
    }
}

static const s8 sMultiBattleOrder[] = {0, 2, 3, 1, 4, 5};

static u32 GetPartyMonCount(u32 lastId, struct Pokemon *party, bool32 onlyAlive)
{
    u32 count = 0;

    for (u32 i = 0; i < lastId; i++)
    {
        enum Species species = GetMonData(&party[i], MON_DATA_SPECIES_OR_EGG);
        if (species != SPECIES_NONE
                && species != SPECIES_EGG
                && (!onlyAlive || GetMonData(&party[i], MON_DATA_HP)))
        {
            count++;
        }
    }

    return count;
}

static const u8* const *GetTrainerSlideArray(enum DifficultyLevel difficulty, u32 trainerId, u32 slideId)
{
#if TESTING
    return (FlagGet(TESTING_FLAG_TRAINER_SLIDES) ? sTestTrainerSlides[difficulty][trainerId] : NULL);
#else
    if (HasAnyBattleFlags(BATTLE_TYPE_FRONTIER))
        return sFrontierTrainerSlides[difficulty][trainerId];
    else
        return sTrainerSlides[difficulty][trainerId];
#endif // TESTING
}

static bool32 DoesTrainerHaveSlideMessage(enum DifficultyLevel difficulty, u32 trainerId, u32 slideId)
{
    const u8* const *trainerSlides = GetTrainerSlideArray(difficulty, trainerId, slideId);
    const u8* const *trainerSlidesNormal = GetTrainerSlideArray(DIFFICULTY_NORMAL, trainerId, slideId);

#if TESTING
    if (VarGet(TESTING_VAR_TRAINER_SLIDES) == slideId)
    {
        if (trainerSlides[slideId] == NULL)
            return (trainerSlidesNormal[slideId] != NULL);
        else
            return TRUE;
    }
    else
    {
        return FALSE;
    }
#else
    if (trainerSlides[slideId] == NULL)
        return (trainerSlidesNormal[slideId] != NULL);
    else
        return TRUE;
#endif // TESTING
}

void SetTrainerSlideMessage(enum DifficultyLevel difficulty, u32 trainerId, u32 slideId)
{
    const u8* const *trainerSlides = GetTrainerSlideArray(difficulty, trainerId, slideId);
    const u8* const *trainerSlidesNormal = GetTrainerSlideArray(DIFFICULTY_NORMAL, trainerId, slideId);

    if (trainerSlides[slideId] != NULL)
        gBattleStruct->trainerSlideMsg = trainerSlides[slideId];
    else
        gBattleStruct->trainerSlideMsg = trainerSlidesNormal[slideId];
}

static bool32 ShouldRunTrainerSlideFirstCriticalHit(enum BattlerId battler, enum TrainerSlideType slideId)
{
    return IsTrainerSlideInitialized(battler, slideId);
}

static bool32 ShouldRunTrainerSlideFirstSuperEffectiveHit(enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (slideId == TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT)
    {
        if (GetBattlerSide(battler) == GetBattlerSide(gBattlerAttacker))
            return FALSE;
    }
    else
    {
        if (GetBattlerSide(battler) != GetBattlerSide(gBattlerAttacker))
            return FALSE;
    }

    if (!IsTrainerSlideInitialized(battler, slideId))
        return FALSE;

    if (!IsBattlerAlive(battler))
        return FALSE;

    return TRUE;
}

static bool32 ShouldRunTrainerSlideFirstSTABMove(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (!IsTrainerSlideInitialized(battler, slideId))
        return FALSE;

    if (GetPartyMonCount(lastId, GetBattlerParty(battler), TRUE) != GetPartyMonCount(lastId, GetBattlerParty(battler), FALSE))
        return FALSE;

    return TRUE;
}

static bool32 ShouldRunTrainerSlideFirstFainted(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (gBattlerFainted == GetPartnerBattler(battler))
        return FALSE;

    enum BattlerId partyBattler = battler;

    if (slideId == TRAINER_SLIDE_ATTACKER_FAINTS_FIRST_MON)
        partyBattler = gBattlerFainted;

    return ((GetPartyMonCount(lastId, GetBattlerParty(partyBattler), TRUE) == (GetPartyMonCount(lastId, GetBattlerParty(partyBattler), FALSE) - 1)));
}

static bool32 ShouldRunTrainerSlideFirstIneffectiveMove(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (!IsTrainerSlideInitialized(battler, slideId))
        return FALSE;

    return (GetPartyMonCount(lastId, GetBattlerParty(battler), TRUE) == GetPartyMonCount(lastId, GetBattlerParty(battler), FALSE));
}

static bool32 ShouldRunTrainerSlideLastSwitchIn(enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (slideId == TRAINER_SLIDE_OPPONENT_LAST_SWITCHIN)
    {
        enum BattlerId oppositeBattler = GetOppositeBattler(battler);
        enum BattlerId oppositePartner = IsDoubleBattle() ? GetPartnerBattler(oppositeBattler) : oppositeBattler;

        return (CountUsablePartyMons(oppositeBattler) == 0 && CountUsablePartyMons(oppositePartner) == 0);
    }
    return !HasBattlerViablePartyMonsForSwitch(battler);
}

static bool32 ShouldRunTrainerSlideLastHalfHP(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (IsSlideInitalizedOrPlayed(battler, slideId))
        return FALSE;

    if (slideId == TRAINER_SLIDE_OPPONENT_LAST_HALF_HP)
    {
        enum BattlerId oppositeBattler = GetOppositeBattler(battler);
        enum BattlerId oppositePartner = GetPartnerBattler(oppositeBattler);

        bool32 oppositeLastMon = GetPartyMonCount(lastId, GetBattlerParty(oppositeBattler), TRUE) == 1;
        bool32 partnerLastMon = GetPartyMonCount(lastId, GetBattlerParty(oppositePartner), TRUE) == 1;

        if (!(oppositeLastMon || partnerLastMon))
            return FALSE;

        return ((oppositeLastMon && BattlerHPPercentage(oppositeBattler, GREATER_THAN, 4) && BattlerHPPercentage(oppositeBattler, LESS_THAN_OR_EQUAL, 2))
         || (partnerLastMon && BattlerHPPercentage(oppositePartner, GREATER_THAN, 4) && BattlerHPPercentage(oppositePartner, LESS_THAN_OR_EQUAL, 2)));
    }
    else
    {
        if (GetPartyMonCount(lastId, GetBattlerParty(battler), TRUE) != 1)
            return FALSE;

        if (BattlerHPPercentage(battler, GREATER_THAN, 2))
            return FALSE;

        return (BattlerHPPercentage(battler, GREATER_THAN, 4));
    }
}

static bool32 ShouldRunTrainerSlideLastLowHp(u32 lastId, enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (IsSlideInitalizedOrPlayed(battler, slideId))
        return FALSE;

    if (slideId == TRAINER_SLIDE_OPPONENT_LAST_LOW_HP)
    {
        enum BattlerId oppositeBattler = GetOppositeBattler(battler);
        enum BattlerId oppositePartner = GetPartnerBattler(oppositeBattler);

        bool32 oppositeLastMon = GetPartyMonCount(lastId, GetBattlerParty(oppositeBattler), TRUE) == 1;
        bool32 partnerLastMon = GetPartyMonCount(lastId, GetBattlerParty(oppositePartner), TRUE) == 1;

        if (!(oppositeLastMon || partnerLastMon))
            return FALSE;

        if (!IsBattlerAlive(battler))
            return FALSE;

        return ((oppositeLastMon && BattlerHPPercentage(oppositeBattler, LESS_THAN_OR_EQUAL, 4))
             || (partnerLastMon && BattlerHPPercentage(oppositePartner, LESS_THAN_OR_EQUAL, 4)));
    }
    else
    {
        if (GetPartyMonCount(lastId, GetBattlerParty(battler), TRUE) != 1)
            return FALSE;

        if (!IsBattlerAlive(battler))
            return FALSE;

        return (BattlerHPPercentage(battler, LESS_THAN_OR_EQUAL, 4));
    }
}

static void SetTrainerSlideParameters(enum BattlerId battler, u32* lastId, u32* trainerId, u32* retValue)
{
    if ((battler & BIT_SIDE) == B_SIDE_OPPONENT)
    {
        if (HasAnyBattleFlags(BATTLE_TYPE_TWO_OPPONENTS))
        {
            if (AreMultiPartiesHalfTeams())
                *lastId = MULTI_PARTY_SIZE;
            if (GetBattlerTrainer(battler) == B_TRAINER_OPPONENT_B)
            {
                *trainerId = TRAINER_BATTLE_PARAM.opponentB;
                *retValue = TRAINER_SLIDE_TARGET_TRAINER_B;
            }
        }
    }
    else if (GetBattlerTrainer(battler) == B_TRAINER_PARTNER && HasAnyBattleFlags(BATTLE_TYPE_INGAME_PARTNER))
    {
        if (AreMultiPartiesHalfTeams())
            *lastId = MULTI_PARTY_SIZE;
        *trainerId = gPartnerTrainerId;
        *retValue = TRAINER_SLIDE_TARGET_TRAINER_PARTNER;
    }
    else if (BattlerIsPlayer(battler))
    {
        *trainerId = TRAINER_NONE;
        *retValue = TRAINER_SLIDE_TARGET_NONE;
    }
}

enum TrainerSlideTargets ShouldDoTrainerSlide(enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (BattlerIsPlayer(battler))
        return TRAINER_SLIDE_TARGET_NONE;

    u32 lastId = PARTY_SIZE, trainerId = TRAINER_BATTLE_PARAM.opponentA;
    u32 retValue = TRAINER_SLIDE_TARGET_TRAINER_A;
    bool32 shouldRun = FALSE;

    if (!IsTrainerBattle())
        return TRAINER_SLIDE_TARGET_NONE;

    if (!IsDoubleBattle() && (battler > B_BATTLER_1))
        return TRAINER_SLIDE_TARGET_NONE;

    if (GetBattlerTrainer(battler) == B_TRAINER_PLAYER)
        return TRAINER_SLIDE_TARGET_NONE;

    SetTrainerSlideParameters(battler, &lastId, &trainerId, &retValue);
    if (IsSpecialTrainer(trainerId))
        return TRAINER_SLIDE_TARGET_NONE;

    enum DifficultyLevel difficulty = GetCurrentDifficultyLevel();

    if (IsTrainerSlidePlayed(battler, slideId))
        return TRAINER_SLIDE_TARGET_NONE;

    if (!DoesTrainerHaveSlideMessage(difficulty,trainerId,slideId))
        return TRAINER_SLIDE_TARGET_NONE;

    switch (slideId)
    {
        case TRAINER_SLIDE_DEFENDER_TAKES_FIRST_CRITICAL_HIT:
        case TRAINER_SLIDE_ATTACKER_LANDS_FIRST_CRITICAL_HIT:
            shouldRun = ShouldRunTrainerSlideFirstCriticalHit(battler, slideId);
            break;
        case TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT:
        case TRAINER_SLIDE_ATTACKER_LANDS_FIRST_SUPER_EFFECTIVE_HIT:
            shouldRun = ShouldRunTrainerSlideFirstSuperEffectiveHit(battler, slideId);
            break;
        case TRAINER_SLIDE_DEFENDER_TAKES_FIRST_STAB_MOVE:
        case TRAINER_SLIDE_ATTACKER_LANDS_FIRST_STAB_MOVE:
            shouldRun = ShouldRunTrainerSlideFirstSTABMove(lastId, battler, slideId);
            break;
        case TRAINER_SLIDE_DEFENDER_LOSES_FIRST_MON:
        case TRAINER_SLIDE_ATTACKER_FAINTS_FIRST_MON:
            shouldRun = ShouldRunTrainerSlideFirstFainted(lastId, battler, slideId);
            break;
        case TRAINER_SLIDE_ATTACKER_LANDS_FIRST_INEFFECTIVE:
        case TRAINER_SLIDE_DEFENDER_TAKES_FIRST_INEFFECTIVE:
            shouldRun = ShouldRunTrainerSlideFirstIneffectiveMove(lastId, battler, slideId);
            break;
        case TRAINER_SLIDE_OPPONENT_LAST_SWITCHIN:
        case TRAINER_SLIDE_SELF_LAST_SWITCHIN:
            shouldRun = ShouldRunTrainerSlideLastSwitchIn(battler, slideId);
            break;
        case TRAINER_SLIDE_OPPONENT_LAST_HALF_HP:
        case TRAINER_SLIDE_SELF_LAST_HALF_HP:
            shouldRun = ShouldRunTrainerSlideLastHalfHP(lastId, battler, slideId);
            break;
        case TRAINER_SLIDE_OPPONENT_LAST_LOW_HP:
        case TRAINER_SLIDE_SELF_LAST_LOW_HP:
            shouldRun = ShouldRunTrainerSlideLastLowHp(lastId, battler, slideId);
            break;
        case TRAINER_SLIDE_BEFORE_FIRST_TURN:
        case TRAINER_SLIDE_SELF_MEGA_EVOLUTION:
        case TRAINER_SLIDE_SELF_Z_MOVE:
        case TRAINER_SLIDE_SELF_DYNAMAX:
        case TRAINER_SLIDE_SELF_TERA:
        case TRAINER_SLIDE_OPPONENT_MEGA_EVOLUTION:
        case TRAINER_SLIDE_OPPONENT_Z_MOVE:
        case TRAINER_SLIDE_OPPONENT_DYNAMAX:
        case TRAINER_SLIDE_OPPONENT_TERA:
            shouldRun = TRUE;
            break;
        default:
            return TRAINER_SLIDE_TARGET_NONE;
    }

    if (shouldRun == FALSE)
        return TRAINER_SLIDE_TARGET_NONE;

    // Prevents slides triggering twice in single-trainer doubles
    if (GetBattlerTrainer(battler) == GetBattlerTrainer(GetPartnerBattler(battler)))
        MarkTrainerSlideAsPlayed(GetPartnerBattler(battler), slideId);

    MarkTrainerSlideAsPlayed(battler, slideId);
    SetTrainerSlideMessage(difficulty,trainerId,slideId);
    gBattleScripting.battler = battler;
    return retValue;
}

static bool32 IsSlideInitalizedOrPlayed(enum BattlerId battler, enum TrainerSlideType slideId)
{
    if (IsTrainerSlideInitialized(battler, slideId))
        return TRUE;

    if (IsTrainerSlidePlayed(battler, slideId))
        return TRUE;

    return FALSE;
}

void TryInitializeFirstSTABMoveTrainerSlide(enum BattlerId battlerDef, enum BattlerId battlerAtk, enum Type moveType)
{
    /*enum TrainerSlideType slideId = TRAINER_SLIDE_ATTACKER_LANDS_FIRST_STAB_MOVE;
    enum BattlerId slideBattler = battlerAtk;

    if (BattlerIsPlayer(battlerAtk))
    {
        slideId = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_STAB_MOVE;
        slideBattler = battlerDef;
    }

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        return;

    if (IS_BATTLER_OF_TYPE(battlerAtk, moveType) == FALSE)
        return;

    InitalizeTrainerSlide(slideBattler, slideId);*/

    enum TrainerSlideType slideId = TRAINER_SLIDE_ATTACKER_LANDS_FIRST_STAB_MOVE;
    enum BattlerId slideBattler = battlerAtk;
    bool32 skip = FALSE;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        skip = TRUE;

    if (IS_BATTLER_OF_TYPE(battlerAtk, moveType) == FALSE)
        return;

    if (GetBattlerSide(battlerDef) == GetBattlerSide(battlerAtk))
        return;

    if (!skip)
        InitalizeTrainerSlide(slideBattler, slideId);

    slideId = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_STAB_MOVE;
    slideBattler = battlerDef;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        return;

    InitalizeTrainerSlide(slideBattler, slideId);
}

void TryInitializeTrainerSlidePlayerLandsFirstCriticalHit(enum BattlerId target)
{
    enum TrainerSlideType slideId = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_CRITICAL_HIT;

    if (IsSlideInitalizedOrPlayed(target, slideId))
        return;

    if (IsOnPlayerSide(target))
        return;

    InitalizeTrainerSlide(target, slideId);
}

void TryInitializeTrainerSlideEnemyLandsFirstCriticalHit(enum BattlerId target)
{
    enum TrainerSlideType slideId = TRAINER_SLIDE_ATTACKER_LANDS_FIRST_CRITICAL_HIT;

    if (IsSlideInitalizedOrPlayed(gBattlerAttacker, slideId))
        return;

    if (!IsOnPlayerSide(target))
        return;

    InitalizeTrainerSlide(gBattlerAttacker, slideId);
}

void TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(enum BattlerId battlerDef, enum BattlerId battlerAtk)
{
    enum TrainerSlideType slideId = TRAINER_SLIDE_ATTACKER_LANDS_FIRST_SUPER_EFFECTIVE_HIT;
    enum BattlerId slideBattler = battlerAtk;
    bool32 skip = FALSE;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        skip = TRUE;

    if (GetBattlerSide(battlerDef) == GetBattlerSide(battlerAtk))
        return;

    if (!skip)
        InitalizeTrainerSlide(slideBattler, slideId);

    slideId = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT;
    slideBattler = battlerDef;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        return;

    InitalizeTrainerSlide(slideBattler, slideId);
}

void TryInitializeTrainerSlideFirstIneffectiveMove(enum BattlerId battlerDef, enum BattlerId battlerAtk)
{
    enum TrainerSlideType slideId = TRAINER_SLIDE_ATTACKER_LANDS_FIRST_INEFFECTIVE;
    enum BattlerId slideBattler = battlerAtk;
    bool32 skip = FALSE;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        skip = TRUE;

    if (GetBattlerSide(battlerDef) == GetBattlerSide(battlerAtk))
        return;

    if (!skip)
        InitalizeTrainerSlide(slideBattler, slideId);

    slideId = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_INEFFECTIVE;
    slideBattler = battlerDef;

    if (IsSlideInitalizedOrPlayed(slideBattler, slideId))
        return;

    InitalizeTrainerSlide(slideBattler, slideId);
}

bool32 IsTrainerSlideInitialized(enum BattlerId battler, enum TrainerSlideType slideId)
{
    u32 arrayIndex = slideId / TRAINER_SLIDES_PER_ARRAY;
    u32 bitPosition = slideId % TRAINER_SLIDES_PER_ARRAY;

    return (gBattleStruct->slideMessageStatus.messageInitalized[battler][arrayIndex] & (1 << bitPosition)) != 0;
}

bool32 IsTrainerSlidePlayed(enum BattlerId battler, enum TrainerSlideType slideId)
{
    u32 arrayIndex = slideId / TRAINER_SLIDES_PER_ARRAY;
    u32 bitPosition = slideId % TRAINER_SLIDES_PER_ARRAY;

    return (gBattleStruct->slideMessageStatus.messagePlayed[battler][arrayIndex] & (1 << bitPosition)) != 0;
}

void InitalizeTrainerSlide(enum BattlerId battler, enum TrainerSlideType slideId)
{
    u32 arrayIndex = slideId / TRAINER_SLIDES_PER_ARRAY;
    u32 bitPosition = slideId % TRAINER_SLIDES_PER_ARRAY;

    gBattleStruct->slideMessageStatus.messageInitalized[battler][arrayIndex] |= (1 << bitPosition);
}

void MarkInitializedTrainerSlidesAsPlayed(enum BattlerId battler, enum TrainerSlideType slideId)
{
    u32 arrayIndex = slideId / TRAINER_SLIDES_PER_ARRAY;
    u32 bitPosition = slideId % TRAINER_SLIDES_PER_ARRAY;

    if (IsTrainerSlideInitialized(battler, slideId) && !IsTrainerSlidePlayed(battler, slideId))
        gBattleStruct->slideMessageStatus.messagePlayed[battler][arrayIndex] |= (1 << bitPosition);
}

void MarkTrainerSlideAsPlayed(enum BattlerId battler, enum TrainerSlideType slideId)
{
    u32 arrayIndex = slideId / TRAINER_SLIDES_PER_ARRAY;
    u32 bitPosition = slideId % TRAINER_SLIDES_PER_ARRAY;

    gBattleStruct->slideMessageStatus.messagePlayed[battler][arrayIndex] |= (1 << bitPosition);
}
