// Test harness mailbox (debug builds only). The BizHawk script ashen_test.lua writes a command into
// gAshenHarness; the overworld runs it on the next frame the player is free to move.
#include "global.h"
#include "ashen_field_tools.h"
extern bool8 gAshenScorchedBattle;
void AshenMakeScorched(struct Pokemon *mon);
#include "ashen_harness.h"
#include "field_control_avatar.h"
#include "field_screen_effect.h"
#include "overworld.h"
#include "script.h"
#include "script_pokemon_util.h"
#include "constants/global.h"
#include "credits.h"
#include "item.h"
#include "main.h"
#include "battle_setup.h"
#include "pokemon.h"
#include "wild_encounter.h"
#include "save.h"
#include "sound.h"
#include "event_data.h"
#include "starter_choose.h"
#include "constants/items.h"

// hl.c `script 5` (test only): the party becomes one Lv 5 starter, as the pier scene leaves it, so the opening fight
// can be played again and again from a later save. gSpecialVar_0x8004 = 0 LITWICK, 1 SHROODLE, 2 TINKATINK.
void AshenHarnessStarterOnly(void)
{
#if DEBUG_OVERWORLD_MENU == TRUE
    ZeroPlayerPartyMons();
    ScriptGiveMon(GetStarterPokemon(gSpecialVar_0x8004), 5, ITEM_NONE);
#endif
}

#if DEBUG_OVERWORLD_MENU == TRUE
EWRAM_DATA struct AshenHarness gAshenHarness = {0};

extern const u8 EventScript_AshenMonTools[];
extern const u8 EventScript_AshenJournal[];
extern const u8 EventScript_AshenRadioDial[];
extern const u8 EventScript_AshenHarnessHatchEgg[];
extern const u8 EventScript_AshenHarnessPlayCry[];
extern const u8 EventScript_AshenHarnessPier[];
extern const u8 EventScript_AshenHarnessMining[];
extern const u8 EventScript_AshenHarnessGiveItems[];
extern const u8 EventScript_AshenHarnessLiora[];
extern const u8 EventScript_AshenHarnessAurel[];
extern const u8 EventScript_AshenHarnessTownMap[];
static const u8 *const sAshenHarnessScripts[] = { EventScript_AshenMonTools, EventScript_AshenJournal, EventScript_AshenRadioDial,
                                                  EventScript_AshenHarnessHatchEgg, EventScript_AshenHarnessPlayCry,
                                                  EventScript_AshenHarnessPier, EventScript_AshenHarnessMining,
                                                  EventScript_AshenHarnessGiveItems, EventScript_AshenHarnessLiora,
                                                  EventScript_AshenHarnessAurel,
                                                  EventScript_AshenHarnessTownMap };

void AshenHarness_Poll(void)
{
    struct AshenHarness *h = &gAshenHarness;
    h->free = !ArePlayerFieldControlsLocked() && !ScriptContext_IsEnabled();
    h->frame++;
    if (h->magic != ASHEN_HARNESS_MAGIC || h->cmd == ASHEN_HARNESS_NONE)
        return;
    if (!h->free)
        return;

    switch (h->cmd)
    {
    case ASHEN_HARNESS_WARP:
        SetWarpDestination(h->mapGroup, h->mapNum, WARP_ID_NONE, h->x, h->y);
        DoWarp();
        ResetInitialPlayerAvatarState();
        break;
    case ASHEN_HARNESS_GIVEMON:
        h->result = ScriptGiveMon(h->species, h->level, h->item);
        break;
    case ASHEN_HARNESS_HEAL:
        HealPlayerParty();
        break;
    case ASHEN_HARNESS_GIVEITEM:   // item id in .item, quantity in .level
        h->result = AddBagItem(h->item, h->level ? h->level : 1);
        break;
    case ASHEN_HARNESS_WILD:
        CreateWildMon(h->species, h->level);
        if (h->item == 1)
        {
            bool8 shiny = TRUE;
            SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_IS_SHINY, &shiny);
        }
        else if (h->item == 2) // a SCORCHED wild POKeMON (ashen_scorched.c)
        {
            AshenMakeScorched(&gParties[B_TRAINER_OPPONENT_A][0]);
            gAshenScorchedBattle = TRUE;
        }
        BattleSetup_StartWildBattle();
        break;
    case ASHEN_HARNESS_SAVE:
        h->result = TrySavingData(SAVE_NORMAL);
        break;
    case ASHEN_HARNESS_COUNTITEM:
    {
        u16 n = CountTotalItemQuantityInBag(h->item);
        h->result = n > 255 ? 255 : n;
        break;
    }
    case ASHEN_HARNESS_PLAYBGM:
        PlayNewMapMusic(h->species);
        break;
    case ASHEN_HARNESS_SCRIPT:
        if (h->item == 100)   // hl `script 100`: the fly map (as the SIGNAL FLARE opens it)
            SetMainCallback2(CB2_AshenOpenFlyMapWithFlare);
        else if (h->item < ARRAY_COUNT(sAshenHarnessScripts))
        {
            LockPlayerFieldControls();
            ScriptContext_SetupScript(sAshenHarnessScripts[h->item]);
        }
        break;
    case ASHEN_HARNESS_CREDITS:
        SetMainCallback2(CB2_StartCreditsSequence);
        break;
    }
    h->cmd = ASHEN_HARNESS_NONE;
    h->done++;
}
#else
void AshenHarness_Poll(void) {}
#endif
