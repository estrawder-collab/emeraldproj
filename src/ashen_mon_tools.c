// Ashen Requiem: MON TOOLS. The portable version of the Demon QoL "Mon Tools" menu from the user's
// Emerald Imperium build. The menus live in data/scripts/ashen_mon_tools.inc; this file holds the specials.
//
// Conventions (all specials):
//   VAR_0x8004 = party slot being worked on (from ChoosePartyMon)
//   VAR_0x8005 = picker kind / move slot (summary screen result)
//   VAR_0x8006 = picked id (species, move, ability, nature, ball, ...)
//   VAR_0x8007 = number (level)
//
// Long lists use the dynamic multichoice: a special pushes the entries (ids offset by PICK_OFFSET so that
// MULTI_B_PRESSED can't clash with a real id), the script shows them with dynmultistack, then
// AshenMT_TakePick turns VAR_RESULT back into an id in VAR_0x8006.
#include "global.h"
#include "ashen_passwords.h"
#include "ashen_mon_tools.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "item.h"
#include "list_menu.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "move.h"
#include "move_relearner.h"
#include "overworld.h"
#include "party_menu.h"
#include "pokeball.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "pokemon_summary_screen.h"
#include "random.h"
#include "rtc.h"
#include "script.h"
#include "script_menu.h"
#include "script_pokemon_util.h"
#include "sound.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "battle_dynamax.h"
#include "battle_z_move.h"
#include "battle_main.h"
#include "constants/abilities.h"
#include "constants/moves.h"
#include "constants/pokeball.h"
#include "constants/rtc.h"
#include "constants/script_menu.h"
#include "constants/songs.h"

// MON_DATA_ASHEN_ABILITY is 9 bits wide (see struct PokemonSubstruct0)
STATIC_ASSERT(ABILITIES_COUNT <= 512, AshenAbilityOverrideFits);

#define PICK_OFFSET 0x1000
STATIC_ASSERT(NUM_SPECIES < PICK_OFFSET && MOVES_COUNT < PICK_OFFSET && ABILITIES_COUNT < PICK_OFFSET, AshenPickIdsFit);

enum
{
    PICK_SPECIES,
    PICK_MOVE,
    PICK_ABILITY,
    PICK_ABILITY_SLOT, // the species' own abilities (AshenMT_PushAbilitySlots); only used by the info panel
    PICK_ITEM,         // Add items (AshenMT_PushItems); only used by the info panel
};

#define OTHER_ABILITY_SLOT 3 // the "Other ability..." entry in the ability slot list

static struct Pokemon *SelectedMon(void)
{
    return &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
}

static void BufferNickname(void)
{
    GetMonData(SelectedMon(), MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
}

static s32 FirstLetterIndex(const u8 *name)
{
    if (name[0] >= CHAR_A && name[0] <= CHAR_Z)
        return name[0] - CHAR_A;
    if (name[0] >= CHAR_a && name[0] <= CHAR_z)
        return name[0] - CHAR_a;
    return -1;
}

static void PushEntry(const u8 *name, const u8 *suffix, u32 id)
{
    struct ListMenuItem item;
    u32 length = StringLength(name) + (suffix ? StringLength(suffix) : 0) + 1;
    u8 *buffer = Alloc(length);
    u8 *end;

    if (buffer == NULL)
        return;
    end = StringCopy(buffer, name);
    if (suffix)
        StringCopy(end, suffix);
    item.name = buffer;
    item.id = id + PICK_OFFSET;
    MultichoiceDynamic_PushElement(item);
}

static bool32 IsPickableSpecies(enum Species species)
{
    return species != SPECIES_NONE
        && species != SPECIES_EGG
        && IsSpeciesEnabled(species)
        && GetBaseSpecies(species) == species;
}

static bool32 IsPickableMove(enum Move move)
{
    return move != MOVE_NONE && !IsZMove(move) && !IsMaxMove(move);
}

// VAR_0x8005 = PICK_SPECIES / PICK_MOVE / PICK_ABILITY, VAR_0x8006 = letter (0 = A ... 25 = Z).
// VAR_RESULT = how many entries were pushed.
void AshenMT_PushNames(void)
{
    u32 i, count = 0;
    s32 letter = gSpecialVar_0x8006;

    switch (gSpecialVar_0x8005)
    {
    case PICK_SPECIES:
        for (i = 1; i < NUM_SPECIES; i++)
        {
            if (IsPickableSpecies(i) && FirstLetterIndex(GetSpeciesName(i)) == letter)
            {
                PushEntry(GetSpeciesName(i), NULL, i);
                count++;
            }
        }
        break;
    case PICK_MOVE:
        for (i = 1; i < MOVES_COUNT; i++)
        {
            if (IsPickableMove(i) && FirstLetterIndex(GetMoveName(i)) == letter)
            {
                PushEntry(GetMoveName(i), NULL, i);
                count++;
            }
        }
        break;
    case PICK_ABILITY:
        for (i = 1; i < ABILITIES_COUNT; i++)
        {
            if (FirstLetterIndex(gAbilitiesInfo[i].name) == letter)
            {
                PushEntry(gAbilitiesInfo[i].name, NULL, i);
                count++;
            }
        }
        break;
    }
    gSpecialVar_Result = count;
}

// After a dynmultistack of pushed entries: VAR_RESULT = TRUE and VAR_0x8006 = id, or VAR_RESULT = FALSE (B).
void AshenMT_TakePick(void)
{
    if (gSpecialVar_Result != MULTI_B_PRESSED && gSpecialVar_Result >= PICK_OFFSET)
    {
        gSpecialVar_0x8006 = gSpecialVar_Result - PICK_OFFSET;
        gSpecialVar_Result = TRUE;
    }
    else
    {
        gSpecialVar_Result = FALSE;
    }
}

// STR_VAR_1 = nickname, STR_VAR_2 = species, STR_VAR_3 = level; VAR_0x8007 = level
void AshenMT_BufferMon(void)
{
    struct Pokemon *mon = SelectedMon();
    gSpecialVar_0x8007 = GetMonData(mon, MON_DATA_LEVEL);
    BufferNickname();
    StringCopy(gStringVar2, GetSpeciesName(GetMonData(mon, MON_DATA_SPECIES)));
    ConvertIntToDecimalStringN(gStringVar3, GetMonData(mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
}

// ---------------------------------------------------------------------------
// Ability

static const u8 sText_HiddenMark[] = _(" (H)");
static const u8 sText_OtherAbility[] = _("Other ability…");

// Pushes the species' abilities (slot ids 0-2, hidden marked "(H)") and "Other ability..." (id 3).
// VAR_RESULT = number of different species abilities.
void AshenMT_PushAbilitySlots(void)
{
    enum Species species = GetMonData(SelectedMon(), MON_DATA_SPECIES);
    enum Ability seen[NUM_ABILITY_SLOTS];
    u32 i, j, count = 0;

    for (i = 0; i < NUM_ABILITY_SLOTS; i++)
    {
        enum Ability ability = GetSpeciesAbility(species, i);
        bool32 duplicate = FALSE;

        if (ability == ABILITY_NONE)
            continue;
        for (j = 0; j < count; j++)
        {
            if (seen[j] == ability)
                duplicate = TRUE;
        }
        if (duplicate)
            continue;
        seen[count++] = ability;
        PushEntry(gAbilitiesInfo[ability].name, i >= NUM_NORMAL_ABILITY_SLOTS ? sText_HiddenMark : NULL, i);
    }
    PushEntry(sText_OtherAbility, NULL, OTHER_ABILITY_SLOT);
    gSpecialVar_Result = count;
}

static void BufferAbilityResult(void)
{
    BufferNickname();
    StringCopy(gStringVar2, gAbilitiesInfo[GetMonAbility(SelectedMon())].name);
}

// VAR_0x8006 = ability slot (0-2). Clears any "any ability" override.
void AshenMT_SetAbilitySlot(void)
{
    struct Pokemon *mon = SelectedMon();
    u32 slot = gSpecialVar_0x8006;
    u16 none = ABILITY_NONE;

    SetMonData(mon, MON_DATA_ABILITY_NUM, &slot);
    SetMonData(mon, MON_DATA_ASHEN_ABILITY, &none);
    BufferAbilityResult();
}

// VAR_0x8006 = any ability. Uses the species slot instead when the species has that ability.
void AshenMT_SetAnyAbility(void)
{
    struct Pokemon *mon = SelectedMon();
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    u16 ability = gSpecialVar_0x8006;
    u32 i;

    for (i = 0; i < NUM_ABILITY_SLOTS; i++)
    {
        if (GetSpeciesAbility(species, i) == ability)
        {
            gSpecialVar_0x8006 = i;
            AshenMT_SetAbilitySlot();
            return;
        }
    }
    SetMonData(mon, MON_DATA_ASHEN_ABILITY, &ability);
    BufferAbilityResult();
}

// ---------------------------------------------------------------------------
// Moves

// VAR_0x8006 = move. VAR_RESULT: 0 = already knows it, 1 = learned it, 2 = needs to forget a move.
// STR_VAR_1 = nickname, STR_VAR_2 = move.
void AshenMT_TeachMove(void)
{
    struct Pokemon *mon = SelectedMon();
    enum Move move = gSpecialVar_0x8006;
    u32 i;

    BufferNickname();
    StringCopy(gStringVar2, GetMoveName(move));

    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        if (GetMonData(mon, MON_DATA_MOVE1 + i) == move)
        {
            gSpecialVar_Result = 0;
            return;
        }
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        if (GetMonData(mon, MON_DATA_MOVE1 + i) == MOVE_NONE)
        {
            SetMonMoveSlot(mon, move, i);
            gSpecialVar_Result = 1;
            return;
        }
    }
    gSpecialVar_Result = 2;
}

// Summary screen "pick a move to forget" showing the new move (VAR_0x8006). Result in VAR_0x8005
// (slot, or MAX_MON_MOVES if cancelled). Script: fadescreen FADE_TO_BLACK / special / fadescreen FADE_FROM_BLACK.
void AshenMT_ChooseMoveToReplace(void)
{
    ShowSelectMovePokemonSummaryScreen(gParties[B_TRAINER_PLAYER], gSpecialVar_0x8004, CB2_ReturnToField, gSpecialVar_0x8006);
    gFieldCallback = FieldCB_ContinueScriptHandleMusic;
}

// Before TeachMoveRelearnerMove: the next relearner visit lists every learnable move (gAshenRelearnAll).
// Uses the POKeMON picked by chooseboxmon. VAR_RESULT = TRUE if there is anything to learn.
void AshenMT_SetRelearnAll(void)
{
    gAshenRelearnFilter = gAshenRelearnOrder = 0;
    gSpecialVar_Result = AshenCountAllLearnableMoves(GetSelectedBoxMonFromPcOrParty()) > 0;
    gAshenRelearnAll = gSpecialVar_Result;
}

// Learnable moves view: VAR_0x8008 = what to show (ASHEN_RELEARN_SHOW_*), VAR_0x8009 = type menu index (0-17),
// VAR_RESULT in = order (ASHEN_RELEARN_ORDER_*). VAR_RESULT out = TRUE if any move matches.
static const u8 sAshenTypeMenu[] = {
    TYPE_NORMAL, TYPE_FIGHTING, TYPE_FLYING, TYPE_POISON, TYPE_GROUND, TYPE_ROCK, TYPE_BUG, TYPE_GHOST, TYPE_STEEL,
    TYPE_FIRE, TYPE_WATER, TYPE_GRASS, TYPE_ELECTRIC, TYPE_PSYCHIC, TYPE_ICE, TYPE_DRAGON, TYPE_DARK, TYPE_FAIRY,
};

static void AshenMT_ReadMoveView(void)
{
    gAshenRelearnFilter = gSpecialVar_0x8008 <= ASHEN_RELEARN_SHOW_NO_CONTACT ? gSpecialVar_0x8008 : ASHEN_RELEARN_SHOW_ALL;
    gAshenRelearnType = sAshenTypeMenu[gSpecialVar_0x8009 < ARRAY_COUNT(sAshenTypeMenu) ? gSpecialVar_0x8009 : 0];
    gAshenRelearnOrder = gSpecialVar_Result <= ASHEN_RELEARN_ORDER_TYPE ? gSpecialVar_Result : ASHEN_RELEARN_ORDER_NAME;
}

// "Any move" with the same view: pushes every move in the game that matches VAR_0x8008 / VAR_0x8009, in order
// VAR_RESULT (as AshenMT_SetRelearnFilter). VAR_RESULT out = how many were pushed.
void AshenMT_PushFilteredMoves(void)
{
    u16 *moves = Alloc(MOVES_COUNT * sizeof(u16));
    u32 i, n = 0;

    AshenMT_ReadMoveView();
    if (moves != NULL)
    {
        for (i = 1; i < MOVES_COUNT; i++)
        {
            if (IsPickableMove(i))
                moves[n++] = i;
        }
        n = AshenFilterAndSortMoveList(moves, n);
        for (i = 0; i < n; i++)
            PushEntry(GetMoveName(moves[i]), NULL, moves[i]);
        Free(moves);
    }
    gAshenRelearnFilter = gAshenRelearnOrder = 0;
    gSpecialVar_Result = n;
}

void AshenMT_SetRelearnFilter(void)
{
    AshenMT_ReadMoveView();
    gSpecialVar_Result = AshenCountAllLearnableMoves(GetSelectedBoxMonFromPcOrParty()) > 0;
    if (!gSpecialVar_Result)
        gAshenRelearnFilter = gAshenRelearnOrder = 0;
}

// Replaces move slot VAR_0x8005 with VAR_0x8006.
// STR_VAR_1 = nickname, STR_VAR_2 = new move, STR_VAR_3 = the forgotten move (the summary screen used the buffers).
void AshenMT_ReplaceMove(void)
{
    struct Pokemon *mon = SelectedMon();
    u32 slot = gSpecialVar_0x8005;

    if (slot >= MAX_MON_MOVES)
        return;
    BufferNickname();
    StringCopy(gStringVar2, GetMoveName(gSpecialVar_0x8006));
    StringCopy(gStringVar3, GetMoveName(GetMonData(mon, MON_DATA_MOVE1 + slot)));
    RemoveMonPPBonus(mon, slot);
    SetMonMoveSlot(mon, gSpecialVar_0x8006, slot);
}

// ---------------------------------------------------------------------------
// Add Mon

// VAR_0x8006 = species, VAR_0x8007 = level. VAR_RESULT = MON_GIVEN_TO_PARTY / _PC / MON_CANT_GIVE.
// On MON_GIVEN_TO_PARTY, VAR_0x8004 = its party slot. STR_VAR_2 = species name.
void AshenMT_GiveMon(void)
{
    enum Species species = gSpecialVar_0x8006;
    u32 level = gSpecialVar_0x8007;

    if (level < 1)
        level = 1;
    if (level > MAX_LEVEL)
        level = MAX_LEVEL;
    StringCopy(gStringVar2, GetSpeciesName(species));
    gSpecialVar_Result = ScriptGiveMon(species, level, ITEM_NONE);
    if (gSpecialVar_Result == MON_GIVEN_TO_PARTY)
        gSpecialVar_0x8004 = gPartiesCount[B_TRAINER_PLAYER] - 1;
}

// VAR_0x8007 = level
void AshenMT_SetLevel(void)
{
    struct Pokemon *mon = SelectedMon();
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    u32 level = gSpecialVar_0x8007;
    u32 exp;

    if (level < 1)
        level = 1;
    if (level > MAX_LEVEL)
        level = MAX_LEVEL;
    exp = gExperienceTables[gSpeciesInfo[species].growthRate][level];
    SetMonData(mon, MON_DATA_EXP, &exp);
    CalculateMonStats(mon);
    AshenMT_BufferMon();
}

// Number picker (levels, item counts): Up/Down +-1, Left/Right +-10, A = OK, B = cancel.
// VAR_0x8007 = start value and result; VAR_RESULT = TRUE on A. Special with waitstate.
#define tValue    data[0]
#define tWindowId data[1]
#define tMax      data[2]
#define tCount    data[3] // TRUE = an item count ("x 12"), FALSE = a level ("Lv. 12")

static const u8 sText_LevelPicker[] = _("{UP_ARROW}Lv. {STR_VAR_1}{DOWN_ARROW}");
static const u8 sText_CountPicker[] = _("{UP_ARROW}x {STR_VAR_1}{DOWN_ARROW}");

static void PrintLevelPicker(u8 taskId)
{
    u8 windowId = gTasks[taskId].tWindowId;
    ConvertIntToDecimalStringN(gStringVar1, gTasks[taskId].tValue, STR_CONV_MODE_RIGHT_ALIGN, 3);
    StringExpandPlaceholders(gStringVar4, gTasks[taskId].tCount ? sText_CountPicker : sText_LevelPicker);
    FillWindowPixelBuffer(windowId, PIXEL_FILL(1));
    AddTextPrinterParameterized(windowId, FONT_NORMAL, gStringVar4, 4, 1, TEXT_SKIP_DRAW, NULL);
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

static void Task_LevelPicker(u8 taskId)
{
    s16 value = gTasks[taskId].tValue;
    s16 max = gTasks[taskId].tMax;

    if (JOY_NEW(A_BUTTON) || JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        gSpecialVar_Result = JOY_NEW(A_BUTTON) ? TRUE : FALSE;
        if (gSpecialVar_Result)
            gSpecialVar_0x8007 = value;
        ClearStdWindowAndFrameToTransparent(gTasks[taskId].tWindowId, TRUE);
        RemoveWindow(gTasks[taskId].tWindowId);
        DestroyTask(taskId);
        ScriptContext_Enable();
        return;
    }

    if (JOY_REPEAT(DPAD_UP))
        value++;
    else if (JOY_REPEAT(DPAD_DOWN))
        value--;
    else if (JOY_REPEAT(DPAD_RIGHT))
        value += 10;
    else if (JOY_REPEAT(DPAD_LEFT))
        value -= 10;
    else
        return;

    if (value > max)
        value = (gTasks[taskId].tValue == max) ? 1 : max;
    else if (value < 1)
        value = (gTasks[taskId].tValue == 1) ? max : 1;
    PlaySE(SE_SELECT);
    gTasks[taskId].tValue = value;
    PrintLevelPicker(taskId);
}

static void StartNumberPicker(u32 value, u32 max, bool32 count)
{
    u8 taskId = CreateTask(Task_LevelPicker, 80);

    if (value < 1 || value > max)
        value = 1;
    gTasks[taskId].tValue = value;
    gTasks[taskId].tMax = max;
    gTasks[taskId].tCount = count;
    LoadMessageBoxAndBorderGfx();
    gTasks[taskId].tWindowId = CreateWindowFromRect(20, 9, 8, 2);
    SetStandardWindowBorderStyle(gTasks[taskId].tWindowId, FALSE);
    PrintLevelPicker(taskId);
    PutWindowTilemap(gTasks[taskId].tWindowId);
    CopyWindowToVram(gTasks[taskId].tWindowId, COPYWIN_FULL);
}

void AshenMT_ChooseLevel(void)
{
    u32 value = gSpecialVar_0x8007;

    if (value < 1 || value > MAX_LEVEL)
        value = 5;
    StartNumberPicker(value, MAX_LEVEL, FALSE);
}

// Item count: VAR_0x8007 = start, VAR_0x8008 = the most that fits in the bag (AshenMT_PrepareItemCount).
void AshenMT_ChooseItemCount(void)
{
    StartNumberPicker(gSpecialVar_0x8007, gSpecialVar_0x8008, TRUE);
}

#undef tMax
#undef tCount
#undef tValue
#undef tWindowId

// ---------------------------------------------------------------------------
// Add items. VAR_0x800A = group (the order of the script's group menu), VAR_0x800B = first letter
// (0 = A ... 25 = Z, 0xFF = all), VAR_0x8006 = the item picked.

enum
{
    ITEMS_BATTLE,
    ITEMS_HEAL,
    ITEMS_STATUS,
    ITEMS_HOLD,
    ITEMS_BERRIES,
    ITEMS_KEY,
    ITEMS_BALLS,
    ITEMS_TMS,
    ITEMS_EVOLUTION,
    ITEMS_TRAINING,
    ITEMS_MEGA,
    ITEMS_Z,
    ITEMS_TERA,
    ITEMS_RADIOACTIVE,
    ITEMS_OTHER,
    ITEM_GROUP_COUNT,
};

#define ITEM_LETTER_ALL 0xFF

static bool32 IsRadioactiveItem(enum Item item)
{
    return item >= ITEM_DIM_CORE_SHARD && item <= ITEM_MOLTEN_ASH_CANDY;
}

static u32 GetItemGroup(enum Item item)
{
    const u8 *name = GetItemName(item);

    const u8 *desc = GetItemDescription(item);

    if (item == ITEM_NONE || name == NULL || name[0] == EOS || name[0] == CHAR_QUESTION_MARK)
        return ITEM_GROUP_COUNT;
    // expansion placeholders: TM slots with no move (TM52-TM100 here) and items whose text is still "?????"
    if (GetItemPocket(item) == POCKET_TM_HM && GetItemTMHMMoveId(item) == MOVE_NONE)
        return ITEM_GROUP_COUNT;
    if (desc == NULL || desc[0] == EOS || (desc[0] == CHAR_QUESTION_MARK && desc[1] == CHAR_QUESTION_MARK))
        return ITEM_GROUP_COUNT;
    if (IsRadioactiveItem(item))
        return ITEMS_RADIOACTIVE;
    switch (GetItemPocket(item))
    {
    case POCKET_KEY_ITEMS: return ITEMS_KEY;
    case POCKET_BERRIES:   return ITEMS_BERRIES;
    case POCKET_POKE_BALLS: return ITEMS_BALLS;
    case POCKET_TM_HM:     return ITEMS_TMS;
    case POCKET_ITEMS:     break;
    default:               return ITEM_GROUP_COUNT;
    }
    switch (item)
    {
    case ITEM_ABILITY_CAPSULE:
    case ITEM_ABILITY_PATCH:
    case ITEM_BOTTLE_CAP:
    case ITEM_GOLD_BOTTLE_CAP:
        return ITEMS_TRAINING;
    default:
        break;
    }
    switch (gItemsInfo[item].sortType)
    {
    case ITEM_TYPE_X_ITEM:
    case ITEM_TYPE_BATTLE_ITEM:
    case ITEM_TYPE_AUX_ITEM:
        return ITEMS_BATTLE;
    case ITEM_TYPE_HEALTH_RECOVERY:
    case ITEM_TYPE_PP_RECOVERY:
        return ITEMS_HEAL;
    case ITEM_TYPE_STATUS_RECOVERY:
        return ITEMS_STATUS;
    case ITEM_TYPE_HELD_ITEM:
    case ITEM_TYPE_TYPE_BOOST_HELD_ITEM:
    case ITEM_TYPE_SPECIAL_HELD_ITEM:
    case ITEM_TYPE_EV_BOOST_HELD_ITEM:
    case ITEM_TYPE_INCENSE:
    case ITEM_TYPE_PLATE:
    case ITEM_TYPE_MEMORY:
    case ITEM_TYPE_DRIVE:
    case ITEM_TYPE_GEM:
        return ITEMS_HOLD;
    case ITEM_TYPE_EVOLUTION_ITEM:
    case ITEM_TYPE_EVOLUTION_STONE:
        return ITEMS_EVOLUTION;
    case ITEM_TYPE_STAT_BOOST_DRINK:
    case ITEM_TYPE_STAT_BOOST_FEATHER:
    case ITEM_TYPE_STAT_BOOST_MOCHI:
    case ITEM_TYPE_LEVEL_UP_ITEM:
    case ITEM_TYPE_NATURE_MINT:
        return ITEMS_TRAINING;
    case ITEM_TYPE_MEGA_STONE:
        return ITEMS_MEGA;
    case ITEM_TYPE_Z_CRYSTAL:
        return ITEMS_Z;
    case ITEM_TYPE_TERA_SHARD:
        return ITEMS_TERA;
    default:
        return ITEMS_OTHER;
    }
}

static u32 CountVarBits(u16 var, u32 first, u32 last)
{
    u32 i, n = 0, value = VarGet(var);
    for (i = first; i <= last; i++)
        n += (value >> i) & 1;
    return n;
}

// The key items this game hands out, and when the player has earned each one. A key item that isn't
// listed here (vanilla ones the story never gives) never shows.
static bool32 KeyItemEarned(enum Item item)
{
    u32 story = VarGet(VAR_ASHEN_STORY);

    switch (item)
    {
    case ITEM_GO_GOGGLES:      return TRUE;
    case ITEM_MON_TOOLS:       return FlagGet(FLAG_RECEIVED_MON_TOOLS);
    case ITEM_TOWN_MAP:
    case ITEM_FIELD_JOURNAL:
    case ITEM_BOX_LINK:        return story >= 3;
    case ITEM_FIELD_STILL:     return CheckBagHasItem(ITEM_FIELD_STILL, 1) || story >= 11;
    case ITEM_DECRYPTION_KEYCARD: return (VarGet(VAR_ASHEN_ARCHIVE) >> 8 & 7) != 0;
    case ITEM_REPEL_CENSER:    return story >= 4;
    case ITEM_OLD_ROD:         return FlagGet(FLAG_RECEIVED_OLD_ROD_SALTGATE);
    case ITEM_MACH_BIKE:       return story >= 7;
    case ITEM_MACHETE:         return FlagGet(FLAG_BADGE03_GET);
    case ITEM_DOWSING_MACHINE: return story >= 11;
    case ITEM_SLEDGEHAMMER:
    case ITEM_HAUL_GLOVES:
    case ITEM_MINERS_LINE:     return FlagGet(FLAG_BADGE04_GET);
    case ITEM_STORM_LANTERN:   return story >= 17;
    case ITEM_PRESS_CAMERA:    return (VarGet(VAR_ASHEN_SAFARI) >> 12) & 1;
    case ITEM_GOOD_ROD:        return FlagGet(FLAG_RECEIVED_GOOD_ROD);
    case ITEM_RAFT:            return FlagGet(FLAG_BADGE06_GET);
    case ITEM_SIGNAL_FLARE:    return FlagGet(FLAG_BADGE08_GET);
    case ITEM_SUPER_ROD:       return FlagGet(FLAG_RECEIVED_SUPER_ROD);
    case ITEM_GRAPPLE_WINCH:
    case ITEM_REBREATHER:      return FlagGet(FLAG_RECEIVED_DIVE_TOOLS);
    case ITEM_PIRATE_RADIO:    return (VarGet(VAR_ASHEN_RETURN) >> 12) & 1;
    case ITEM_CATCHING_CHARM:  return (VarGet(VAR_ASHEN_RETURN) >> 14) & 1;
    case ITEM_EXP_CHARM:       return CountVarBits(VAR_ASHEN_STRAYS, 8, 13) >= 5;
    case ITEM_OVAL_CHARM:      return (VarGet(VAR_ASHEN_TOGGLES) >> 3) & 1;
    case ITEM_SHINY_CHARM:     return FlagGet(FLAG_ASHEN_FINALE_DONE) || FlagGet(FLAG_ASHEN_PW_GOT_SHINY_CHARM);
    case ITEM_EXP_SHARE:       return FlagGet(FLAG_ASHEN_PW_GOT_EXP_SHARE);
    case ITEM_MEGA_RING:
    case ITEM_Z_POWER_RING:    return story >= 6;    // Wren, Rustline (data/scripts/ashen_gimmicks.inc)
    case ITEM_TERA_ORB:
    case ITEM_DYNAMAX_BAND:    return story >= 14;   // Wren, the Kiln
    default:                   return FALSE;
    }
}

static bool32 IsListedItem(enum Item item, u32 group)
{
    if (GetItemGroup(item) != group)
        return FALSE;
    // key items: only ones earned and not already in the bag (it holds one of each)
    if (group == ITEMS_KEY)
        return KeyItemEarned(item) && !CheckBagHasItem(item, 1);
    return TRUE;
}

// The name a list entry starts with: a TM / HM is listed by its move.
static const u8 *ItemSortName(enum Item item)
{
    enum Move move = GetItemTMHMMoveId(item);
    return move != MOVE_NONE ? GetMoveName(move) : GetItemName(item);
}

// A-Z order for the lists: case ignored, and a name that is the start of another comes first
// (StringCompare puts it last: EOS is 0xFF).
static u32 SortKey(u8 c)
{
    if (c >= CHAR_a && c <= CHAR_z)
        return c - CHAR_a + CHAR_A;
    if (c == EOS)
        return 0;
    return c;
}

static s32 CompareNames(const u8 *a, const u8 *b)
{
    while (*a != EOS && SortKey(*a) == SortKey(*b))
        a++, b++;
    return (s32)SortKey(*a) - (s32)SortKey(*b);
}

// VAR_0x800A = group. VAR_RESULT = how many items it lists (all letters).
void AshenMT_CountItems(void)
{
    u32 i, n = 0, group = gSpecialVar_0x800A;
    for (i = 1; i < ITEMS_COUNT; i++)
        n += IsListedItem(i, group);
    gSpecialVar_Result = n;
}

// VAR_0x800A = group, VAR_0x800B = letter or ITEM_LETTER_ALL. Pushes the items A-Z (TMs as "Focus Punch  TM01").
// VAR_RESULT = how many were pushed.
void AshenMT_PushItems(void)
{
    u32 i, j, n = 0, group = gSpecialVar_0x800A, letter = gSpecialVar_0x800B;
    u16 *ids = Alloc(sizeof(u16) * ITEMS_COUNT);
    u8 suffix[16];

    gSpecialVar_Result = 0;
    if (ids == NULL)
        return;
    for (i = 1; i < ITEMS_COUNT; i++)
    {
        if (!IsListedItem(i, group))
            continue;
        if (letter != ITEM_LETTER_ALL && FirstLetterIndex(ItemSortName(i)) != (s32)letter)
            continue;
        // insertion sort by name (lists are at most a few hundred long)
        for (j = n; j > 0 && CompareNames(ItemSortName(ids[j - 1]), ItemSortName(i)) > 0; j--)
            ids[j] = ids[j - 1];
        ids[j] = i;
        n++;
    }
    for (i = 0; i < n; i++)
    {
        if (GetItemTMHMMoveId(ids[i]) != MOVE_NONE)
        {
            u8 *end = StringCopy(suffix, COMPOUND_STRING("  "));
            StringCopy(end, GetItemName(ids[i]));
            PushEntry(ItemSortName(ids[i]), suffix, ids[i]);
        }
        else
        {
            PushEntry(GetItemName(ids[i]), NULL, ids[i]);
        }
    }
    Free(ids);
    gSpecialVar_Result = n;
}

// VAR_0x8006 = item. VAR_RESULT: 0 = no room in the bag, 1 = one only (key items, TMs), 2 = ask how many
// (VAR_0x8008 = the most that fits, up to 999; VAR_0x8007 = 1). VAR_0x8009 = the list entry to reopen on.
void AshenMT_PrepareItemCount(void)
{
    enum Item item = gSpecialVar_0x8006;
    u32 lo = 0, hi = MAX_BAG_ITEM_CAPACITY;

    gSpecialVar_0x8009 = item + PICK_OFFSET;
    gSpecialVar_0x8007 = 1;
    while (lo < hi) // the largest count that still fits
    {
        u32 mid = (lo + hi + 1) / 2;
        if (CheckBagHasSpace(item, mid))
            lo = mid;
        else
            hi = mid - 1;
    }
    gSpecialVar_0x8008 = lo;
    if (lo == 0)
        gSpecialVar_Result = 0;
    else if (GetItemPocket(item) == POCKET_KEY_ITEMS || GetItemPocket(item) == POCKET_TM_HM || lo == 1)
        gSpecialVar_Result = 1;
    else
        gSpecialVar_Result = 2;
}

// VAR_0x8006 = item, VAR_0x8007 = count. VAR_RESULT = TRUE if it went in.
// STR_VAR_1 = count, STR_VAR_2 = item name (plural when more than one).
void AshenMT_GiveItem(void)
{
    enum Item item = gSpecialVar_0x8006;
    u32 count = gSpecialVar_0x8007;

    if (count == 0)
        count = 1;
    gSpecialVar_Result = AddBagItem(item, count);
    ConvertIntToDecimalStringN(gStringVar1, count, STR_CONV_MODE_LEFT_ALIGN, 3);
    CopyItemNameHandlePlural(item, gStringVar2, count);
}

// ---------------------------------------------------------------------------
// Customize

void AshenMT_PushNatures(void)
{
    u32 i;
    for (i = 0; i < NUM_NATURES; i++)
        PushEntry(gNaturesInfo[i].name, NULL, i);
    gSpecialVar_Result = NUM_NATURES;
}

// VAR_0x8006 = nature (as a hidden nature, like a mint). STR_VAR_2 = nature name.
void AshenMT_SetNature(void)
{
    struct Pokemon *mon = SelectedMon();
    u32 nature = gSpecialVar_0x8006;

    SetMonData(mon, MON_DATA_HIDDEN_NATURE, &nature);
    CalculateMonStats(mon);
    BufferNickname();
    StringCopy(gStringVar2, gNaturesInfo[nature].name);
}

static const u8 sText_Shiny[] = _("shiny");
static const u8 sText_NotShiny[] = _("not shiny");
static const u8 sText_Male[] = _("male");
static const u8 sText_Female[] = _("female");

void AshenMT_ToggleShiny(void)
{
    struct Pokemon *mon = SelectedMon();
    u32 shiny = !GetMonData(mon, MON_DATA_IS_SHINY);

    SetMonData(mon, MON_DATA_IS_SHINY, &shiny);
    BufferNickname();
    StringCopy(gStringVar2, shiny ? sText_Shiny : sText_NotShiny);
}

void AshenMT_PushBalls(void)
{
    u32 i, count = 0;
    for (i = BALL_POKE; i < POKEBALL_COUNT; i++)
    {
        if (gPokeBalls[i].itemId != ITEM_NONE)
        {
            PushEntry(GetItemName(gPokeBalls[i].itemId), NULL, i);
            count++;
        }
    }
    gSpecialVar_Result = count;
}

// VAR_0x8006 = ball id. STR_VAR_2 = ball name.
void AshenMT_SetBall(void)
{
    u32 ball = gSpecialVar_0x8006;
    SetMonData(SelectedMon(), MON_DATA_POKEBALL, &ball);
    BufferNickname();
    StringCopy(gStringVar2, GetItemName(gPokeBalls[ball].itemId));
}

// VAR_RESULT = FALSE if the species only has one gender. STR_VAR_2 = new gender.
// Keeps the nature, shininess and ability slot (UpdateMonPersonality keeps nature + shiny).
void AshenMT_ToggleGender(void)
{
    struct Pokemon *mon = SelectedMon();
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    u32 ratio = gSpeciesInfo[species].genderRatio;
    u32 target, personality, tries;

    BufferNickname();
    if (ratio == MON_MALE || ratio == MON_FEMALE || ratio == MON_GENDERLESS)
    {
        gSpecialVar_Result = FALSE;
        return;
    }

    target = (GetMonGender(mon) == MON_MALE) ? MON_FEMALE : MON_MALE;
    personality = GetMonData(mon, MON_DATA_PERSONALITY);
    for (tries = 0; tries < 10000; tries++)
    {
        // Only the low byte decides gender; keep the rest so little else changes.
        personality = (personality & 0xFFFFFF00) | (Random() & 0xFF);
        if (GetGenderFromSpeciesAndPersonality(species, personality) == target)
            break;
    }
    UpdateMonPersonality(&mon->box, personality);
    CalculateMonStats(mon);
    StringCopy(gStringVar2, target == MON_MALE ? sText_Male : sText_Female);
    gSpecialVar_Result = TRUE;
}

static bool32 IsBattleOnlyForm(enum Species species)
{
    return gSpeciesInfo[species].isMegaEvolution
        || gSpeciesInfo[species].isPrimalReversion
        || gSpeciesInfo[species].isUltraBurst
        || gSpeciesInfo[species].isGigantamax
        || gSpeciesInfo[species].isTeraForm
        || gSpeciesInfo[species].isTotem
        || !IsSpeciesEnabled(species);
}

// Switches to the next form (skipping battle-only ones). VAR_RESULT = FALSE if there is none.
void AshenMT_NextForm(void)
{
    struct Pokemon *mon = SelectedMon();
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    const u16 *forms = GetSpeciesFormTable(species);
    u32 count = 0, current = 0, i;

    BufferNickname();
    gSpecialVar_Result = FALSE;
    if (forms == NULL)
        return;
    while (forms[count] != FORM_SPECIES_END)
    {
        if (forms[count] == species)
            current = count;
        count++;
    }
    for (i = 1; i < count; i++)
    {
        enum Species next = forms[(current + i) % count];
        if (next != species && !IsBattleOnlyForm(next))
        {
            SetMonData(mon, MON_DATA_SPECIES, &next);
            CalculateMonStats(mon);
            GetSetPokedexFlag(SpeciesToNationalPokedexNum(next), FLAG_SET_SEEN);
            gSpecialVar_Result = TRUE;
            return;
        }
    }
}

// ---------------------------------------------------------------------------
// Friendship, PC box, Wonder Trade, time

// VAR_0x8006 = friendship
void AshenMT_SetFriendship(void)
{
    u32 friendship = gSpecialVar_0x8006;
    if (friendship > MAX_FRIENDSHIP)
        friendship = MAX_FRIENDSHIP;
    SetMonData(SelectedMon(), MON_DATA_FRIENDSHIP, &friendship);
    BufferNickname();
}

// VAR_RESULT = POKéMON in the current box. STR_VAR_1 = box name, STR_VAR_2 = count.
void AshenMT_CountBox(void)
{
    u32 box = StorageGetCurrentBox();
    u32 i, count = 0;

    for (i = 0; i < IN_BOX_COUNT; i++)
    {
        if (GetBoxMonDataAt(box, i, MON_DATA_SPECIES) != SPECIES_NONE)
            count++;
    }
    StringCopy(gStringVar1, GetBoxNamePtr(box));
    ConvertIntToDecimalStringN(gStringVar2, count, STR_CONV_MODE_LEFT_ALIGN, 2);
    gSpecialVar_Result = count;
}

void AshenMT_ReleaseBox(void)
{
    u32 box = StorageGetCurrentBox();
    u32 i;

    for (i = 0; i < IN_BOX_COUNT; i++)
    {
        if (GetBoxMonDataAt(box, i, MON_DATA_SPECIES) != SPECIES_NONE)
            ZeroBoxMonAt(box, i);
    }
}

// VAR_RESULT = FALSE if this is the last POKéMON that isn't an EGG. STR_VAR_1 = nickname.
void AshenMT_CheckWonderTrade(void)
{
    u32 i, others = 0;

    BufferNickname();
    for (i = 0; i < gPartiesCount[B_TRAINER_PLAYER]; i++)
    {
        if (i != gSpecialVar_0x8004
         && GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES) != SPECIES_NONE
         && !GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_IS_EGG))
            others++;
    }
    gSpecialVar_Result = (others > 0);
}

// Ashen Requiem: Wonder Trade by badge tier (round 14). Only first-stage species are drawn and they are evolved as far
// as the traded POKeMON's level allows (level evolutions at their level, stones / trade / others from 36), so a
// level 12 trade never hands over a GARCHOMP. Before the League: no legendary, mythical, Ultra Beast or Paradox
// POKeMON, and the base stat total is capped by badges (330 with none, +40 a badge). After it, anything goes.
static u32 WonderTradeBadges(void)
{
    u32 i, n = 0;
    for (i = FLAG_BADGE01_GET; i <= FLAG_BADGE08_GET; i++)
        n += FlagGet(i);
    n += FlagGet(FLAG_BADGE09_GET) + FlagGet(FLAG_BADGE10_GET);
    return n;
}

static void MarkEvolutionTargets(u8 *evolved)
{
    u32 s, i;
    for (s = 1; s < NUM_SPECIES; s++)
    {
        const struct Evolution *evo;
        if (!IsSpeciesEnabled(s))
            continue;
        evo = GetSpeciesEvolutions(s);
        if (evo == NULL)
            continue;
        for (i = 0; evo[i].method != EVOLUTIONS_END; i++)
        {
            u32 t = evo[i].targetSpecies;
            if (t != SPECIES_NONE && t < NUM_SPECIES && evo[i].method != EVO_NONE)
                evolved[t / 8] |= 1 << (t % 8);
        }
    }
}

static enum Species WonderTradeEvolve(enum Species species, u32 level)
{
    u32 step, i;
    for (step = 0; step < 3; step++)
    {
        const struct Evolution *evo = GetSpeciesEvolutions(species);
        enum Species next = SPECIES_NONE;
        if (evo == NULL)
            break;
        for (i = 0; evo[i].method != EVOLUTIONS_END; i++)
        {
            bool32 ok = FALSE;
            if (evo[i].method == EVO_LEVEL)
                ok = (evo[i].param != 0) ? (level >= evo[i].param) : (level >= 36);
            else if (evo[i].method == EVO_ITEM || evo[i].method == EVO_TRADE)
                ok = (level >= 36);
            if (ok && evo[i].targetSpecies != SPECIES_NONE && IsSpeciesEnabled(evo[i].targetSpecies))
            {
                next = evo[i].targetSpecies;
                break;
            }
        }
        if (next == SPECIES_NONE)
            break;
        species = next;
    }
    return species;
}

static bool32 WonderTradeFitsTier(enum Species species, u32 badges, bool32 champion)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    if (champion)
        return TRUE;
    if (info->isRestrictedLegendary || info->isSubLegendary || info->isMythical || info->isUltraBeast || info->isParadox)
        return FALSE;
    return GetSpeciesBaseStatTotal(species) <= 330 + 40 * badges;
}

// Swaps the selected POKéMON for a random one at the same level. STR_VAR_2 = what you got.
void AshenMT_DoWonderTrade(void)
{
    struct Pokemon *mon = SelectedMon();
    struct Pokemon newMon;
    u32 level = GetMonData(mon, MON_DATA_LEVEL);
    enum Species species = SPECIES_NONE;
    u32 tries;

    u8 *evolved = AllocZeroed(NUM_SPECIES / 8 + 1);
    u32 badges = WonderTradeBadges();
    bool32 champion = FlagGet(FLAG_IS_CHAMPION);

    MarkEvolutionTargets(evolved);
    for (tries = 0; tries < 3000; tries++)
    {
        enum Species candidate = 1 + Random() % (NUM_SPECIES - 1);
        u32 mono = AshenPW_MonoType(); // Ashen Requiem: password mono<type>
        bool32 loose = (tries >= 2900); // give up on the tier rules rather than loop forever
        if (!IsPickableSpecies(candidate))
            continue;
        if (!loose && (evolved[candidate / 8] & (1 << (candidate % 8))))
            continue; // only first stages are drawn; they grow into what the level allows
        candidate = WonderTradeEvolve(candidate, level);
        if (mono != TYPE_NONE && tries < 2990 && GetSpeciesType(candidate, 0) != mono && GetSpeciesType(candidate, 1) != mono)
            continue;
        if (!loose && !WonderTradeFitsTier(candidate, badges, champion))
            continue;
        species = candidate;
        break;
    }
    Free(evolved);
    if (species == SPECIES_NONE)
        species = SPECIES_ZIGZAGOON;

    CreateRandomMon(&newMon, species, level);
    AshenPW_ApplyObtainedIVs(&newMon); // Ashen Requiem: password fullivs / emptyivs
    *mon = newMon;
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_CAUGHT);
    StringCopy(gStringVar2, GetSpeciesName(species));
}

// VAR_0x8006 = TIME_MORNING / TIME_DAY / TIME_EVENING / TIME_NIGHT. Moves the clock forward to the middle
// of that part of the day (never backward, so day-based events don't rewind).
void AshenMT_SetTimeOfDay(void)
{
    static const u8 sHours[] =
    {
        [TIME_MORNING] = (MORNING_HOUR_BEGIN + MORNING_HOUR_END) / 2,
        [TIME_DAY]     = (DAY_HOUR_BEGIN + DAY_HOUR_END) / 2,
        [TIME_EVENING] = (EVENING_HOUR_BEGIN + EVENING_HOUR_END) / 2,
        [TIME_NIGHT]   = 0, // midnight
    };
    u32 hour = (gSpecialVar_0x8006 < ARRAY_COUNT(sHours)) ? sHours[gSpecialVar_0x8006] : 12;
    s32 days;

    RtcCalcLocalTime();
    days = gLocalTime.days;
    if (hour <= (u32)gLocalTime.hours)
        days++;
    RtcCalcLocalTimeOffset(days, hour, 0, 0);
    RtcCalcLocalTime();
    UpdateTimeOfDay(TRUE);
}

// Outdoors the new time only shows after a map load (day/night palettes, time-based NPCs and wild spawns), so the
// script reloads the map in place. Indoors nothing changes on screen, so it doesn't.
bool8 AshenMT_TimeNeedsRefresh(void)
{
    return MapHasNaturalLight(gMapHeader.mapType);
}

// Silent warp to where the player stands (keeps surfing/biking and facing direction). Use with waitstate.
void AshenMT_RefreshMapInPlace(void)
{
    SetWarpDestination(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum, WARP_ID_NONE,
                       gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y);
    StoreInitialPlayerAvatarState();
    DoDiveWarp();
}

// ---------------------------------------------------------------------------
// Info panel for the move / ability lists (DYN_MULTICHOICE_CB_ASHEN_INFO, hooked up in script_menu.c).
// Covers the message box while the list is open. Kind comes from VAR_0x8005.

#define INFO_WIDTH       28
#define INFO_HEIGHT      6
#define INFO_TEXT_WIDTH  (INFO_WIDTH * 8 - 8)

static EWRAM_DATA u8 sInfoWindowId = 0;
static EWRAM_DATA bool8 sInfoOpen = FALSE;

static const u8 sText_Physical[] = _("Physical");
static const u8 sText_Special[] = _("Special");
static const u8 sText_Status[] = _("Status");
static const u8 sText_MoveStats[] = _("{STR_VAR_1}  {STR_VAR_2}   Power {STR_VAR_3}");
static const u8 sText_AccPP[] = _("   Acc ");
static const u8 sText_PP[] = _("   PP ");
static const u8 sText_Dashes[] = _("---");
static const u8 sText_AnyAbilityInfo[] = _("Give it any ability in the game,\nchosen by its first letter.");

void AshenMT_InfoPanelInit(u8 listWindowId)
{
    struct WindowTemplate *list = &gWindows[listWindowId].window;
    struct WindowTemplate template = CreateWindowTemplate(0, 1, 13, INFO_WIDTH, INFO_HEIGHT, 15,
                                                         list->baseBlock + list->width * list->height);
    sInfoWindowId = AddWindow(&template);
    sInfoOpen = (sInfoWindowId != WINDOW_NONE);
    if (!sInfoOpen)
        return;
    SetStandardWindowBorderStyle(sInfoWindowId, FALSE);
    FillWindowPixelBuffer(sInfoWindowId, PIXEL_FILL(1));
    PutWindowTilemap(sInfoWindowId);
    CopyWindowToVram(sInfoWindowId, COPYWIN_FULL);
}

// Copies a description into gStringVar4 as one paragraph, word-wrapped to the panel width.
static void WrapDescription(const u8 *desc)
{
    u8 *str = gStringVar4;
    u32 i, lineStart = 0, lastSpace = 0xFFFF;

    StringCopy(str, desc);
    for (i = 0; str[i] != EOS; i++)
    {
        if (str[i] == CHAR_NEWLINE || str[i] == CHAR_PROMPT_SCROLL || str[i] == CHAR_PROMPT_CLEAR)
            str[i] = CHAR_SPACE;
    }
    for (i = 0; str[i] != EOS; i++)
    {
        if (str[i] == CHAR_SPACE)
        {
            u8 saved = str[i];
            s32 width;
            str[i] = EOS;
            width = GetStringWidth(FONT_NORMAL, &str[lineStart], 0);
            str[i] = saved;
            if (width > INFO_TEXT_WIDTH && lastSpace != 0xFFFF)
            {
                str[lastSpace] = CHAR_NEWLINE;
                lineStart = lastSpace + 1;
            }
            lastSpace = i;
        }
    }
    if (GetStringWidth(FONT_NORMAL, &str[lineStart], 0) > INFO_TEXT_WIDTH && lastSpace != 0xFFFF && lastSpace >= lineStart)
        str[lastSpace] = CHAR_NEWLINE;
}

static void PrintMoveInfo(enum Move move)
{
    u8 *end;
    u32 category = GetMoveCategory(move);
    u32 power = GetMovePower(move);
    u32 accuracy = GetMoveAccuracy(move);

    StringCopy(gStringVar1, gTypesInfo[GetMoveType(move)].name);
    StringCopy(gStringVar2, category == DAMAGE_CATEGORY_PHYSICAL ? sText_Physical
                          : category == DAMAGE_CATEGORY_SPECIAL ? sText_Special : sText_Status);
    if (power > 1)
        ConvertIntToDecimalStringN(gStringVar3, power, STR_CONV_MODE_LEFT_ALIGN, 3);
    else
        StringCopy(gStringVar3, sText_Dashes);
    end = StringExpandPlaceholders(gStringVar4, sText_MoveStats);
    end = StringCopy(end, sText_AccPP);
    if (accuracy != 0)
        end = ConvertIntToDecimalStringN(end, accuracy, STR_CONV_MODE_LEFT_ALIGN, 3);
    else
        end = StringCopy(end, sText_Dashes);
    end = StringCopy(end, sText_PP);
    ConvertIntToDecimalStringN(end, GetMovePP(move), STR_CONV_MODE_LEFT_ALIGN, 2);
    AddTextPrinterParameterized(sInfoWindowId, FONT_NARROW, gStringVar4, 4, 1, TEXT_SKIP_DRAW, NULL); // narrow: "Fighting  Physical ..." fits

    WrapDescription(GetMoveDescription(move));
    AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, gStringVar4, 4, 17, TEXT_SKIP_DRAW, NULL);
}

static void PrintAbilityInfo(enum Ability ability)
{
    AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, gAbilitiesInfo[ability].name, 4, 1, TEXT_SKIP_DRAW, NULL);
    WrapDescription(gAbilitiesInfo[ability].description);
    AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, gStringVar4, 4, 17, TEXT_SKIP_DRAW, NULL);
}

static void PrintItemInfo(enum Item item)
{
    enum Move move = GetItemTMHMMoveId(item);

    if (move != MOVE_NONE)
    {
        PrintMoveInfo(move);
        return;
    }
    AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, GetItemName(item), 4, 1, TEXT_SKIP_DRAW, NULL);
    WrapDescription(GetItemDescription(item));
    AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, gStringVar4, 4, 17, TEXT_SKIP_DRAW, NULL);
}

void AshenMT_InfoPanelShow(s32 itemId)
{
    u32 id;

    if (!sInfoOpen)
        return;
    FillWindowPixelBuffer(sInfoWindowId, PIXEL_FILL(1));
    if (itemId >= PICK_OFFSET)
    {
        id = itemId - PICK_OFFSET;
        switch (gSpecialVar_0x8005)
        {
        case PICK_MOVE:
            if (id < MOVES_COUNT)
                PrintMoveInfo(id);
            break;
        case PICK_ABILITY:
            if (id < ABILITIES_COUNT)
                PrintAbilityInfo(id);
            break;
        case PICK_ABILITY_SLOT:
            if (id < NUM_ABILITY_SLOTS)
                PrintAbilityInfo(GetSpeciesAbility(GetMonData(SelectedMon(), MON_DATA_SPECIES), id));
            else
                AddTextPrinterParameterized(sInfoWindowId, FONT_NORMAL, sText_AnyAbilityInfo, 4, 1, TEXT_SKIP_DRAW, NULL);
            break;
        case PICK_ITEM:
            if (id < ITEMS_COUNT)
                PrintItemInfo(id);
            break;
        }
    }
    CopyWindowToVram(sInfoWindowId, COPYWIN_GFX);
}

void AshenMT_InfoPanelDestroy(void)
{
    if (!sInfoOpen)
        return;
    ClearStdWindowAndFrameToTransparent(sInfoWindowId, TRUE);
    RemoveWindow(sInfoWindowId);
    sInfoOpen = FALSE;
}
