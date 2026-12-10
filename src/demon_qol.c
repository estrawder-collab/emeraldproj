// Demon QoL additions for Emerald Imperium (by Demon_Quingar91)
// Nuzlocke mode, EXP multiplier, Mon Tools (friendship / release box), hidden item markers.
#include "global.h"
#include "field_effect.h"
#include "constants/field_effects.h"
#include "battle.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "fieldmap.h"
#include "main.h"
#include "overworld.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "sprite.h"
#include "task.h"
#include "demon_qol.h"
#include "constants/abilities.h"
#include "constants/moves.h"
#include "constants/battle.h"
#include "constants/event_bg.h"
#include "constants/event_objects.h"
#include "constants/region_map_sections.h"
#include "daycare.h"
#include "battle_setup.h"
#include "data.h"
#include "item.h"
#include "menu.h"
#include "region_map.h"
#include "list_menu.h"
#include "malloc.h"
#include "battle_util.h"
#include "party_menu.h"
#include "random.h"
#include "script.h"
#include "sound.h"
#include "string_util.h"
#include "strings.h"
#include "text.h"
#include "window.h"
#include "constants/songs.h"
#include "constants/trainers.h"
#include "money.h"
#include "constants/flags.h"
#include "fake_rtc.h"
#include "rtc.h"
#include "pokeball.h"
#include "battle_message.h"
#include "battle_interface.h"
#include "battle_script_commands.h"
#include "battle_scripts.h"
#include "evolution_scene.h"
#include "script_pokemon_util.h"
#include "constants/items.h"
#include "constants/vars.h"


extern void Task_OpenStatEditorFromLMenu(u8 taskId);

// ---------------------------------------------------------------- Nuzlocke
// Area flags: map sections 0x00-0x54 use FLAG_UNUSED_0x267..0x2BB,
// 0x55/0x56 and 0xC4-0xD9 use FLAG_UNUSED_0x4C1 onwards.
static u16 Demon_AreaFlag(u8 mapsec)
{
    if (mapsec <= 0x54)
        return 0x267 + mapsec;
    if (mapsec == 0x55 || mapsec == 0x56)
        return 0x4C1 + (mapsec - 0x55);
    if (mapsec >= 0xC4 && mapsec <= 0xD9)
        return 0x4C3 + (mapsec - 0xC4);
    return 0;
}

bool32 Demon_NuzlockeOn(void)
{
    return FlagGet(FLAG_DEMON_NUZLOCKE);
}

bool32 Demon_IsMonDead(struct Pokemon *mon)
{
    return mon->box.unused_1E;
}

bool32 Demon_IsBoxMonDead(struct BoxPokemon *boxMon)
{
    return boxMon->unused_1E;
}

void Demon_ClearNuzlockeAreas(void)
{
    u32 i;
    for (i = 0x267; i <= 0x2BB; i++)
        FlagClear(i);
    for (i = 0x4C1; i <= 0x4D8; i++)
        FlagClear(i);
}

// Toggles the mode; returns TRUE if it is now on
bool32 Demon_ToggleNuzlocke(void)
{
    if (FlagGet(FLAG_DEMON_NUZLOCKE))
    {
        FlagClear(FLAG_DEMON_NUZLOCKE);
        FlagClear(B_FLAG_NO_CATCHING);
        return FALSE;
    }
    FlagSet(FLAG_DEMON_NUZLOCKE);
    Demon_ClearNuzlockeAreas();
    return TRUE;
}

static bool32 Demon_PlayerOwnsFamily(u16 species)
{
    u16 family = GetEggSpecies(species);
    u32 i, box, pos;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        u16 s = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES);
        if (s != SPECIES_NONE && !GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG) && GetEggSpecies(s) == family)
            return TRUE;
    }
    for (box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (pos = 0; pos < IN_BOX_COUNT; pos++)
        {
            struct BoxPokemon *bm = GetBoxedMonPtr(box, pos);
            u16 s = GetBoxMonData(bm, MON_DATA_SPECIES);
            if (s != SPECIES_NONE && !GetBoxMonData(bm, MON_DATA_IS_EGG) && GetEggSpecies(s) == family)
                return TRUE;
        }
    }
    return FALSE;
}

// Called when any battle is about to start
void Demon_NuzlockeBattleStart(void)
{
    gDemonDexPageShown = FALSE;
    bool32 block = FALSE;

    if (Demon_NuzlockeOn() && !(gBattleTypeFlags & BATTLE_TYPE_TRAINER))
    {
        u16 flag = Demon_AreaFlag(gMapHeader.regionMapSectionId);
        bool32 shiny = IsMonShiny(&gEnemyParty[0]);           // shiny clause

        if (!shiny)
        {
            if (flag != 0 && FlagGet(flag))                     // already caught here
                block = TRUE;
            else if (Demon_PlayerOwnsFamily(GetMonData(&gEnemyParty[0], MON_DATA_SPECIES)))
                block = TRUE;                                    // dupes clause
        }
    }
    if (block)
        FlagSet(B_FLAG_NO_CATCHING);
    else
        FlagClear(B_FLAG_NO_CATCHING);
}

// Called when any battle ends (before returning to the overworld)
static void Demon_AutoHealAfterBattle(void);
static void Demon_NuzlockeBattleEndInner(void);
void Demon_NuzlockeBattleEnd(void)
{
    Demon_NuzlockeBattleEndInner();
    Demon_AutoHealAfterBattle();
}

static void Demon_NuzlockeBattleEndInner(void)
{
    u32 i;

    if (!Demon_NuzlockeOn())
        return;

    if (gBattleOutcome == B_OUTCOME_CAUGHT)
    {
        u16 flag = Demon_AreaFlag(gMapHeader.regionMapSectionId);
        if (flag != 0)
            FlagSet(flag);
    }
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gPlayerParty[i];
        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE
         && !GetMonData(mon, MON_DATA_IS_EGG)
         && GetMonData(mon, MON_DATA_HP) == 0)
            mon->box.unused_1E = TRUE;
    }
    FlagClear(B_FLAG_NO_CATCHING);
}

// Items can't be used on dead Pokemon (or on fainted ones mid-battle) while the mode is on
bool32 Demon_NuzlockeBlocksItem(struct Pokemon *mon)
{
    if (!Demon_NuzlockeOn())
        return FALSE;
    if (Demon_IsMonDead(mon))
        return TRUE;
    if (gMain.inBattle && GetMonData(mon, MON_DATA_HP) == 0)
        return TRUE;
    return FALSE;
}

// ---------------------------------------------------------------- EXP multiplier
u32 Demon_CycleExpMultiplier(void)
{
    u32 m = VarGet(VAR_DEMON_EXP_MULT);
    m = (m == 2) ? 3 : (m == 3) ? 5 : (m == 5) ? 1 : 2;
    VarSet(VAR_DEMON_EXP_MULT, m);
    return m;
}

void Demon_ApplyExpMultiplier(s32 *expAmount)
{
    u32 m = VarGet(VAR_DEMON_EXP_MULT);
    if (m >= 2 && m <= 5)
        *expAmount *= m;
}

// ---------------------------------------------------------------- script helpers
void Demon_ScriptCycleExp(void)
{
    gSpecialVar_Result = Demon_CycleExpMultiplier();
}

void Demon_ScriptSetFriendship(void)
{
    u32 val = gSpecialVar_0x8005;
    if (gSpecialVar_0x8004 < PARTY_SIZE)
        SetMonData(&gPlayerParty[gSpecialVar_0x8004], MON_DATA_FRIENDSHIP, &val);
}

void Demon_ScriptReleaseBox(void)
{
    u32 box = StorageGetCurrentBox(), pos, n = 0;
    for (pos = 0; pos < IN_BOX_COUNT; pos++)
    {
        if (GetBoxMonDataAt(box, pos, MON_DATA_SPECIES) != SPECIES_NONE)
        {
            ZeroBoxMonAt(box, pos);
            n++;
        }
    }
    gSpecialVar_Result = n;
}

void Demon_ScriptCountCurrentBox(void)
{
    u32 box = StorageGetCurrentBox(), pos, n = 0;
    for (pos = 0; pos < IN_BOX_COUNT; pos++)
        if (GetBoxMonDataAt(box, pos, MON_DATA_SPECIES) != SPECIES_NONE)
            n++;
    gSpecialVar_Result = n;
    gSpecialVar_0x8006 = box + 1;
}

void Demon_ScriptOpenStatEditor(void)
{
    gSpecialVar_0x8004 = 0;
    CreateTask(Task_OpenStatEditorFromLMenu, 0);
}

// ---------------------------------------------------------------- hidden item markers
#define MAX_MARKERS 8
EWRAM_DATA static u8 sMarkerSprite[MAX_MARKERS] = {0};
EWRAM_DATA static u16 sMarkerFlag[MAX_MARKERS] = {0};
EWRAM_DATA static u8 sMarkerCount = 0;
EWRAM_DATA static u8 sMarkerMapGroup = 0;
EWRAM_DATA static u8 sMarkerMapNum = 0;
EWRAM_DATA static u8 sMarkerTimer = 0;

static void SpriteCB_DemonMarker(struct Sprite *sprite)
{
    // keep the ball on its map tile while the camera moves
    s16 x, y;
    SetSpritePosToMapCoords(sprite->data[0], sprite->data[1], &x, &y);
    sprite->x = x + 8;
    sprite->y = y - 2; // the ball art sits low in its frame; this centers it on the tile
    // OAM coordinates wrap around (9-bit X, 8-bit Y), so far-away markers would reappear
    // on the wrong tile. Hide anything that isn't near the screen.
    x = sprite->x + gSpriteCoordOffsetX;
    y = sprite->y + gSpriteCoordOffsetY;
    sprite->invisible = (x < -32 || x > DISPLAY_WIDTH + 32 || y < -32 || y > DISPLAY_HEIGHT + 32);
}

static void Demon_DestroyMarkers(void)
{
    u32 i;
    for (i = 0; i < sMarkerCount; i++)
    {
        struct Sprite *s = &gSprites[sMarkerSprite[i]];
        if (sMarkerSprite[i] < MAX_SPRITES && s->inUse && s->callback == SpriteCB_DemonMarker)
            DestroySprite(s);
    }
    sMarkerCount = 0;
}

static void Demon_CreateMarkers(void)
{
    const struct MapEvents *events = gMapHeader.events;
    u32 i;

    sMarkerCount = 0;
    sMarkerMapGroup = gSaveBlock1Ptr->location.mapGroup;
    sMarkerMapNum = gSaveBlock1Ptr->location.mapNum;
    if (events == NULL)
        return;
    for (i = 0; i < events->bgEventCount && sMarkerCount < MAX_MARKERS; i++)
    {
        const struct BgEvent *ev = &events->bgEvents[i];
        u16 flag;
        u8 spriteId;
        if (ev->kind != BG_EVENT_HIDDEN_ITEM)
            continue;
        flag = ev->bgUnion.hiddenItem.hiddenItemId + FLAG_HIDDEN_ITEMS_START;
        if (FlagGet(flag))
            continue;
        spriteId = CreateObjectGraphicsSprite(OBJ_EVENT_GFX_ITEM_BALL, SpriteCB_DemonMarker, 0, 0, 0);
        if (spriteId == MAX_SPRITES)
            break;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].oam.priority = 2;
        gSprites[spriteId].data[0] = ev->x + MAP_OFFSET;
        gSprites[spriteId].data[1] = ev->y + MAP_OFFSET;
        SpriteCB_DemonMarker(&gSprites[spriteId]);
        sMarkerSprite[sMarkerCount] = spriteId;
        sMarkerFlag[sMarkerCount] = flag;
        sMarkerCount++;
    }
}

// Runs every overworld frame
void Demon_UpdateItemMarkers(void)
{
    u32 i;
    bool32 rebuild = FALSE;

    if (!FlagGet(FLAG_DEMON_ITEM_MARKERS))
    {
        if (sMarkerCount)
            Demon_DestroyMarkers();
        return;
    }
    if (sMarkerMapGroup != gSaveBlock1Ptr->location.mapGroup || sMarkerMapNum != gSaveBlock1Ptr->location.mapNum)
        rebuild = TRUE;
    if (++sMarkerTimer >= 16)
    {
        sMarkerTimer = 0;
        for (i = 0; i < sMarkerCount; i++)
        {
            struct Sprite *s = &gSprites[sMarkerSprite[i]];
            // sprites get wiped by battles/menus; picked-up items must disappear
            if (!s->inUse || s->callback != SpriteCB_DemonMarker || FlagGet(sMarkerFlag[i]))
                rebuild = TRUE;
        }
        if (sMarkerCount == 0)
            rebuild = TRUE;
    }
    if (rebuild)
    {
        Demon_DestroyMarkers();
        Demon_CreateMarkers();
    }

    // a little shine on one on-screen marker at a time, taking turns
    // (timed off the frame counter so no extra RAM is needed)
    if (sMarkerCount != 0 && (gMain.vblankCounter1 % 40) == 0)
    {
        u32 tries, next = gMain.vblankCounter1 / 40;
        for (tries = 0; tries < sMarkerCount; tries++)
        {
            struct Sprite *s = &gSprites[sMarkerSprite[(next + tries) % sMarkerCount]];
            if (s->inUse && s->callback == SpriteCB_DemonMarker && !s->invisible)
            {
                gFieldEffectArguments[0] = s->data[0] - MAP_OFFSET;
                gFieldEffectArguments[1] = s->data[1] - MAP_OFFSET;
                gFieldEffectArguments[2] = 1; // in front of the ball
                FieldEffectStart(FLDEFF_SPARKLE);
                break;
            }
        }
    }
}

// Itemfinder use: toggle the markers on/off; returns TRUE if they are now on
bool32 Demon_ToggleItemMarkers(void)
{
    if (FlagGet(FLAG_DEMON_ITEM_MARKERS))
    {
        FlagClear(FLAG_DEMON_ITEM_MARKERS);
        return FALSE;
    }
    FlagSet(FLAG_DEMON_ITEM_MARKERS);
    return TRUE;
}

void Demon_ScriptMaxMoney(void)
{
    SetMoney(&gSaveBlock1Ptr->money, MAX_MONEY);
}

// "Demon" cheat code: switches on every Imperium code (DexAll, CaughtAll, EZCatch, Mega,
// ShinyS, MaxMoney, ShinyR); entering it again switches the toggles back off.
// CaughtAll, Mega and MaxMoney are one-time effects and are not undone.
bool32 Demon_ToggleDemonCode(void)
{
    u32 i;

    if (FlagGet(FLAG_DEMON_CODE))
    {
        FlagClear(FLAG_DEMON_CODE);
        FlagClear(FLAG_DEXALL);
        FlagClear(FLAG_EZ_CATCH);
        FlagClear(FLAG_SHINY_STARTERS);
        FlagClear(FLAG_SHINY_ROAMERS);
        return FALSE;
    }
    FlagSet(FLAG_DEMON_CODE);
    if (!CheckBagHasItem(ITEM_ITEMFINDER, 1))
        AddBagItem(ITEM_ITEMFINDER, 1); // older saves: hand over the Itemfinder
    FlagSet(FLAG_DEXALL);
    FlagSet(FLAG_EZ_CATCH);
    FlagSet(FLAG_SHINY_STARTERS);
    FlagSet(FLAG_SHINY_ROAMERS);
    for (i = 0; i < NATIONAL_DEX_COUNT; i++)
    {
        GetSetPokedexFlag(i + 1, FLAG_SET_SEEN);
        GetSetPokedexFlag(i + 1, FLAG_SET_CAUGHT);
    }
    SetMoney(&gSaveBlock1Ptr->money, MAX_MONEY);
    FlagSet(FLAG_SYS_STAT_EDITOR_GET); // unlocks Mon Tools / Stat Editor in the L menu (stays unlocked)
    return TRUE;
}

// ---------------------------------------------------------------- item description when finding an item
// VAR_0x8006 = item id. Description lines after the first scroll so they fit the message box.
// Re-wraps text written for the narrow Bag window to `width` characters per line.
// boxStyle: line 2 onward scrolls like a message box; otherwise plain newlines.
static bool32 Demon_WrapText(u8 *dst, const u8 *desc, u32 width, bool32 boxStyle)
{
    u8 flat[200];
    u32 n = 0, i, lineStart, lastSpace, lines = 0;

    *dst = EOS;
    if (desc == NULL || *desc == EOS)
        return FALSE;
    while (*desc != EOS && n < sizeof(flat) - 1)
    {
        u8 c = *desc++;
        if (c == CHAR_NEWLINE || c == CHAR_PROMPT_SCROLL || c == CHAR_PROMPT_CLEAR)
            c = CHAR_SPACE;
        flat[n++] = c;
    }
    flat[n] = EOS;

    lineStart = 0;
    while (lineStart < n)
    {
        u32 end = lineStart + width;
        if (end >= n)
        {
            end = n;
        }
        else
        {
            lastSpace = end;
            while (lastSpace > lineStart && flat[lastSpace] != CHAR_SPACE)
                lastSpace--;
            if (lastSpace > lineStart)
                end = lastSpace;
        }
        if (lines > 0)
            *dst++ = (lines == 1 || !boxStyle) ? CHAR_NEWLINE : CHAR_PROMPT_SCROLL;
        for (i = lineStart; i < end; i++)
            *dst++ = flat[i];
        lines++;
        lineStart = end;
        while (lineStart < n && flat[lineStart] == CHAR_SPACE)
            lineStart++;
    }
    *dst = EOS;
    return TRUE;
}

void Demon_ScriptBufferItemDesc(void)
{
    gSpecialVar_Result = Demon_WrapText(gStringVar4, ItemId_GetDescription(gSpecialVar_0x8006), 34, TRUE);
}

// ---------------------------------------------------------------- Team Preview
#define tWindowId data[0]

static void Task_DemonTeamPreview(u8 taskId)
{
    if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        u8 windowId = gTasks[taskId].tWindowId;
        PlaySE(SE_SELECT);
        ClearStdWindowAndFrameToTransparent(windowId, TRUE);
        RemoveWindow(windowId);
        DestroyTask(taskId);
        ScriptContext_Enable();
    }
}

// VAR_RESULT in: 0 = first opponent, 2 = second opponent. VAR_RESULT out: 1 if a preview is shown (then waitstate)
void Demon_ScriptTeamPreview(void)
{
    u16 trainerId = (gSpecialVar_Result == 2) ? gTrainerBattleOpponent_B : gTrainerBattleOpponent_A;
    const struct TrainerMon *party;
    struct WindowTemplate template;
    u8 windowId, taskId, buf[32];
    u32 i, size;

    gSpecialVar_Result = 0;
    if (trainerId == TRAINER_NONE || trainerId >= TRAINERS_COUNT)
        return;
    party = GetTrainerPartyFromId(trainerId);
    size = GetTrainerPartySizeFromId(trainerId);
    if (party == NULL || size == 0)
        return;
    if (size > PARTY_SIZE)
        size = PARTY_SIZE;

    template = CreateWindowTemplate(0, 2, 1, 26, 8, 15, 0x64);
    windowId = AddWindow(&template);
    DrawStdWindowFrame(windowId, FALSE);
    FillWindowPixelBuffer(windowId, PIXEL_FILL(1));

    StringCopy(gStringVar1, GetTrainerNameFromId(trainerId));
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("{STR_VAR_1}'s team:"));
    AddTextPrinterParameterized(windowId, FONT_NORMAL, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    for (i = 0; i < size; i++)
    {
        u8 *end = StringCopy(buf, GetSpeciesName(party[i].species));
        end = StringCopy(end, COMPOUND_STRING(" Lv"));
        ConvertIntToDecimalStringN(end, party[i].lvl, STR_CONV_MODE_LEFT_ALIGN, 3);
        AddTextPrinterParameterized(windowId, FONT_NARROW, buf, (i % 2) * 104, 17 + (i / 2) * 14, TEXT_SKIP_DRAW, NULL);
    }
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_FULL);

    taskId = CreateTask(Task_DemonTeamPreview, 80);
    gTasks[taskId].tWindowId = windowId;
    gSpecialVar_Result = 1;
}

#undef tWindowId

// ---------------------------------------------------------------- Wonder Trade
static bool32 Demon_IsWonderTradeSpecies(u16 s)
{
    const struct SpeciesInfo *info;
    if (s == SPECIES_NONE || s >= NUM_SPECIES || s == SPECIES_EGG || !IsSpeciesEnabled(s))
        return FALSE;
    if (GetFormIdFromFormSpeciesId(s) != 0)
        return FALSE;
    info = &gSpeciesInfo[s];
    if (info->isLegendary || info->isMythical || info->isUltraBeast || info->isParadox || info->isTotem
     || info->isMegaEvolution || info->isPrimalReversion || info->isUltraBurst || info->isGigantamax
     || info->isTeraForm || info->cannotBeTraded)
        return FALSE;
    return TRUE;
}

// VAR_0x8004 = party slot. Trades it for a random species at the same level.
void Demon_ScriptWonderTrade(void)
{
    struct Pokemon *mon;
    u16 species;
    u8 level;
    u32 tries = 0;
    static const u8 sOtName[] = _("Wonder");

    gSpecialVar_Result = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE)
        return;
    mon = &gPlayerParty[gSpecialVar_0x8004];
    if (GetMonData(mon, MON_DATA_IS_EGG) || GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE)
        return;
    level = GetMonData(mon, MON_DATA_LEVEL);
    GetMonNickname(mon, gStringVar1);

    do
    {
        species = (Random() % (NUM_SPECIES - 1)) + 1;
    } while (!Demon_IsWonderTradeSpecies(species) && ++tries < 5000);
    if (tries >= 5000)
        species = SPECIES_PIKACHU;

    CreateMon(mon, species, level, USE_RANDOM_IVS, FALSE, 0, OT_ID_RANDOM_NO_SHINY, 0);
    SetMonData(mon, MON_DATA_OT_NAME, sOtName);
    {
        u8 metLocation = METLOC_IN_GAME_TRADE;
        SetMonData(mon, MON_DATA_MET_LOCATION, &metLocation);
    }
    CalculateMonStats(mon);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_CAUGHT);
    StringCopy(gStringVar2, GetSpeciesName(species));
    gSpecialVar_Result = TRUE;
}

// ---------------------------------------------------------------- Ability chooser
// VAR_0x8004 = party slot. Buffers the species' abilities into STR_VAR_1..3,
// stores their slot numbers in VAR_0x8005..0x8007 and returns the count in VAR_RESULT.
void Demon_ScriptBufferAbilities(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 species = GetMonData(mon, MON_DATA_SPECIES);
    u8 cantRandomize = GetMonData(mon, MON_DATA_CANT_RANDOMIZE_ABILITY);
    u16 current = GetMonAbility(mon);
    u8 *bufs[3] = {gStringVar1, gStringVar2, gStringVar3};
    u16 *slots[3] = {&gSpecialVar_0x8005, &gSpecialVar_0x8006, &gSpecialVar_0x8007};
    u16 seen[NUM_ABILITY_SLOTS];
    u32 slot, i, count = 0;

    for (slot = 0; slot < NUM_ABILITY_SLOTS; slot++)
    {
        u16 ability;
        bool32 dupe = FALSE;
        u8 *end;
        if (slot != 0 && gSpeciesInfo[species].abilities[slot] == ABILITY_NONE)
            continue;
        ability = GetAbilityBySpecies(species, slot, cantRandomize);
        for (i = 0; i < count; i++)
            if (seen[i] == ability)
                dupe = TRUE;
        if (dupe || ability == ABILITY_NONE)
            continue;
        seen[count] = ability;
        end = StringCopy(bufs[count], gAbilitiesInfo[ability].name);
        if (slot >= NUM_NORMAL_ABILITY_SLOTS)
            end = StringCopy(end, COMPOUND_STRING(" (H)"));
        if (ability == current)
            end = StringCopy(end, COMPOUND_STRING(" (now)"));
        *slots[count] = slot;
        count++;
    }
    gSpecialVar_Result = count;
}

// VAR_RESULT = menu index chosen. Sets the ability and buffers nickname / ability name.
void Demon_ScriptSetAbility(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 *slots[3] = {&gSpecialVar_0x8005, &gSpecialVar_0x8006, &gSpecialVar_0x8007};
    u8 abilityNum;

    if (gSpecialVar_Result >= 3)
        return;
    abilityNum = *slots[gSpecialVar_Result];
    SetMonData(mon, MON_DATA_ABILITY_NUM, &abilityNum);
    GetMonNickname(mon, gStringVar1);
    StringCopy(gStringVar2, gAbilitiesInfo[GetMonAbility(mon)].name);
}

// ---------------------------------------------------------------- custom ("any") abilities
// Battle-side ability for a battler: the party mon's custom ability while it is still the same species
u16 Demon_GetBattlerAbility(u32 battler)
{
    struct Pokemon *party = (GetBattlerSide(battler) == B_SIDE_PLAYER) ? gPlayerParty : gEnemyParty;
    struct Pokemon *mon = &party[gBattlerPartyIndexes[battler]];
    u16 custom = GetMonData(mon, MON_DATA_DEMON_ABILITY);

    if (custom != ABILITY_NONE && custom < ABILITIES_COUNT
     && GetMonData(mon, MON_DATA_SPECIES) == gBattleMons[battler].species)
        return custom;
    return GetAbilityBySpecies(gBattleMons[battler].species, gBattleMons[battler].abilityNum, gBattleMons[battler].cantRandomizeAbility);
}

// Picking one of the species' own abilities clears any custom one
void Demon_ScriptClearCustomAbility(void)
{
    u16 none = ABILITY_NONE;
    SetMonData(&gPlayerParty[gSpecialVar_0x8004], MON_DATA_DEMON_ABILITY, &none);
}

#define tListTaskId data[0]
#define tWindowId   data[1]
#define DEMON_OTHER_ABILITY 0xFFFE
EWRAM_DATA static struct ListMenuItem *sAbilityItems = NULL;
EWRAM_DATA static u8 sAbilityDescWindow = 0;
EWRAM_DATA static u8 sListMode = 0;
EWRAM_DATA static u8 *sFormLabels = NULL;
EWRAM_DATA static u8 sListScroll = 0;
EWRAM_DATA static u8 sListRow = 0;
EWRAM_DATA static u8 sSuggestedNature = 0;
static u32 Demon_SuggestNature(struct Pokemon *mon);
EWRAM_DATA static u8 sSuggestReason = 0;
enum { DEMON_LIST_SPECIES_ABILITY, DEMON_LIST_ANY_ABILITY, DEMON_LIST_NATURE, DEMON_LIST_BALL, DEMON_LIST_FORM, DEMON_LIST_LETTER, DEMON_LIST_SPECIES, DEMON_LIST_MOVE_LETTER, DEMON_LIST_MOVE, DEMON_LIST_ITEM_LETTER, DEMON_LIST_ITEM, DEMON_LIST_FIELD };
static bool32 Demon_IsAddableItem(u16 item);
static void Demon_FieldCursor(s32 id);
EWRAM_DATA static u8 sListWidth = 0;
static bool32 Demon_IsTeachableAnyMove(u16 move);

// Like StringCompare, but a shorter name sorts before a longer one ("Acid" before "Acid Spray")
static s32 Demon_NameCompare(const u8 *a, const u8 *b)
{
    while (*a == *b)
    {
        if (*a == EOS)
            return 0;
        a++;
        b++;
    }
    if (*a == EOS)
        return -1;
    if (*b == EOS)
        return 1;
    return *a - *b;
}
#define sAbilityListIsFull (sListMode == DEMON_LIST_ANY_ABILITY)
static bool32 Demon_IsPickableForm(u16 species);
static bool32 Demon_IsAddableSpecies(u16 species)
{
    return Demon_IsPickableForm(species) && species != SPECIES_EGG && gSpeciesInfo[species].baseHP != 0
        && gSpeciesInfo[species].speciesName[0] >= CHAR_A && gSpeciesInfo[species].speciesName[0] <= CHAR_Z;
}

static void Demon_PickerCursor(s32 id);
static bool32 Demon_PickerApply(s32 id);
static bool32 Demon_IsPickableForm(u16 species);
static bool32 Demon_IsAddableSpecies(u16 species);

// Shows the highlighted ability's name and description in the box at the bottom
static void Demon_AbilityListCursor(s32 id, bool8 onInit, struct ListMenu *list)
{
    if (!onInit)
        PlaySE(SE_SELECT);
    FillWindowPixelBuffer(sAbilityDescWindow, PIXEL_FILL(1));
    if (sListMode >= DEMON_LIST_NATURE)
        Demon_PickerCursor(id);
    else if (id == DEMON_OTHER_ABILITY)
    {
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, COMPOUND_STRING("Other ability..."), 0, 1, TEXT_SKIP_DRAW, NULL);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, COMPOUND_STRING("Choose from every ability in the game."), 0, 17, TEXT_SKIP_DRAW, NULL);
    }
    else if (id > 0 && id < ABILITIES_COUNT)
    {
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, gAbilitiesInfo[id].name, 0, 1, TEXT_SKIP_DRAW, NULL);
        if (gAbilitiesInfo[id].description != NULL)
            AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gAbilitiesInfo[id].description, 0, 17, TEXT_SKIP_DRAW, NULL);
    }
    CopyWindowToVram(sAbilityDescWindow, COPYWIN_GFX);
}

static void Task_DemonAbilityList(u8 taskId)
{
    s32 input = ListMenu_ProcessInput(gTasks[taskId].tListTaskId);
    u16 ability;

    if (input == LIST_NOTHING_CHOSEN)
        return;
    ability = (input == LIST_CANCEL) ? ABILITY_NONE : input;
    if (sListMode >= DEMON_LIST_NATURE)
        ability = 0;
    PlaySE(SE_SELECT);
    DestroyListMenuTask(gTasks[taskId].tListTaskId, NULL, NULL);
    ClearStdWindowAndFrameToTransparent(gTasks[taskId].tWindowId, TRUE);
    RemoveWindow(gTasks[taskId].tWindowId);
    ClearStdWindowAndFrameToTransparent(sAbilityDescWindow, TRUE);
    RemoveWindow(sAbilityDescWindow);
    Free(sAbilityItems);
    sAbilityItems = NULL;
    if (sListMode >= DEMON_LIST_NATURE)
    {
        gSpecialVar_Result = (input != LIST_CANCEL && Demon_PickerApply(input)) ? 1 : 0;
        TRY_FREE_AND_SET_NULL(sFormLabels);
        DestroyTask(taskId);
        ScriptContext_Enable();
        return;
    }
    if (sAbilityListIsFull && ability != ABILITY_NONE)
    {
        // any ability: stored as the custom ability
        struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
        SetMonData(mon, MON_DATA_DEMON_ABILITY, &ability);
        GetMonNickname(mon, gStringVar1);
        StringCopy(gStringVar2, gAbilitiesInfo[ability].name);
    }
    else if (!sAbilityListIsFull && ability != ABILITY_NONE && ability != DEMON_OTHER_ABILITY)
    {
        // one of the species' own abilities: set its slot and drop any custom ability
        struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
        u16 species = GetMonData(mon, MON_DATA_SPECIES);
        u8 cantRandomize = GetMonData(mon, MON_DATA_CANT_RANDOMIZE_ABILITY);
        u16 none = ABILITY_NONE;
        u8 slot;
        for (slot = 0; slot < NUM_ABILITY_SLOTS; slot++)
        {
            if ((slot == 0 || gSpeciesInfo[species].abilities[slot] != ABILITY_NONE)
             && GetAbilityBySpecies(species, slot, cantRandomize) == ability)
            {
                SetMonData(mon, MON_DATA_ABILITY_NUM, &slot);
                break;
            }
        }
        SetMonData(mon, MON_DATA_DEMON_ABILITY, &none);
        GetMonNickname(mon, gStringVar1);
        StringCopy(gStringVar2, gAbilitiesInfo[GetMonAbility(mon)].name);
    }
    gSpecialVar_Result = ability;
    DestroyTask(taskId);
    ScriptContext_Enable();
}

static void Demon_OpenAbilityList(u32 count, u32 maxShowed)
{
    struct ListMenuTemplate list = {0};
    struct WindowTemplate template;
    u8 taskId, windowId;

    u32 width = sListWidth ? sListWidth : 13;
    u32 descBase = 0x64 + width * maxShowed * 2;   // keep the two windows' tiles apart

    if (descBase < 0x100)
        descBase = 0x100;
    sListWidth = 0;
    template = CreateWindowTemplate(0, 1, 1, width, maxShowed * 2, 15, 0x64);
    windowId = AddWindow(&template);
    DrawStdWindowFrame(windowId, FALSE);
    FillWindowPixelBuffer(windowId, PIXEL_FILL(1));

    template = CreateWindowTemplate(0, 1, 13, 28, 6, 15, descBase);
    sAbilityDescWindow = AddWindow(&template);
    DrawStdWindowFrame(sAbilityDescWindow, FALSE);
    FillWindowPixelBuffer(sAbilityDescWindow, PIXEL_FILL(1));
    PutWindowTilemap(sAbilityDescWindow);

    list.items = sAbilityItems;
    list.moveCursorFunc = Demon_AbilityListCursor;
    list.totalItems = count;
    list.maxShowed = maxShowed;
    list.windowId = windowId;
    list.header_X = 0;
    list.item_X = 8;
    list.cursor_X = 0;
    list.upText_Y = 1;
    list.cursorPal = 2;
    list.fillValue = 1;
    list.cursorShadowPal = 3;
    list.lettersSpacing = 0;
    list.itemVerticalPadding = 0;
    list.scrollMultiple = LIST_MULTIPLE_SCROLL_DPAD;
    list.fontId = FONT_NORMAL;
    list.cursorKind = CURSOR_BLACK_ARROW;

    taskId = CreateTask(Task_DemonAbilityList, 80);
    gTasks[taskId].tWindowId = windowId;
    gTasks[taskId].tListTaskId = ListMenuInit(&list, sListScroll, sListRow);
    sListScroll = sListRow = 0;
    CopyWindowToVram(windowId, COPYWIN_FULL);
}

// The Pokemon's own abilities + "Other ability..." (use waitstate after).
// VAR_RESULT = ability chosen (already applied), DEMON_OTHER_ABILITY, or 0 for cancel.
void Demon_ScriptChooseSpeciesAbility(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 species = GetMonData(mon, MON_DATA_SPECIES);
    u8 cantRandomize = GetMonData(mon, MON_DATA_CANT_RANDOMIZE_ABILITY);
    u16 *slots[3] = {&gSpecialVar_0x8005, &gSpecialVar_0x8006, &gSpecialVar_0x8007};
    const u8 *names[3] = {gStringVar1, gStringVar2, gStringVar3};
    u32 i, count;

    Demon_ScriptBufferAbilities();
    count = gSpecialVar_Result;
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * 4);
    if (sAbilityItems == NULL)
    {
        gSpecialVar_Result = ABILITY_NONE;
        return;
    }
    for (i = 0; i < count; i++)
    {
        sAbilityItems[i].name = names[i];
        sAbilityItems[i].id = GetAbilityBySpecies(species, *slots[i], cantRandomize);
    }
    sAbilityItems[count].name = COMPOUND_STRING("Other ability...");
    sAbilityItems[count].id = DEMON_OTHER_ABILITY;
    sListMode = DEMON_LIST_SPECIES_ABILITY;
    Demon_OpenAbilityList(count + 1, count + 1);
}

// Alphabetical list of every ability (use waitstate after). VAR_RESULT = chosen ability or 0.
void Demon_ScriptChooseAnyAbility(void)
{
    u32 i, j, n = 0;

    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * ABILITIES_COUNT);
    if (sAbilityItems == NULL)
    {
        gSpecialVar_Result = ABILITY_NONE;
        return;
    }
    for (i = 1; i < ABILITIES_COUNT; i++)
    {
        const u8 *name = gAbilitiesInfo[i].name;
        if (name[0] == EOS || name[0] == CHAR_HYPHEN)
            continue;
        // insertion sort by name
        for (j = n; j > 0 && Demon_NameCompare(sAbilityItems[j - 1].name, name) > 0; j--)
            sAbilityItems[j] = sAbilityItems[j - 1];
        sAbilityItems[j].name = name;
        sAbilityItems[j].id = i;
        n++;
    }
    sListMode = DEMON_LIST_ANY_ABILITY;
    Demon_OpenAbilityList(n, 5);
}

// ---------------------------------------------------------------- Customize: nature / ball / form pickers
static bool32 Demon_IsPickableForm(u16 species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];
    return species != SPECIES_NONE && species < NUM_SPECIES && info->speciesName[0] != EOS
        && !info->isMegaEvolution && !info->isPrimalReversion && !info->isUltraBurst
        && !info->isGigantamax && !info->isTeraForm && !info->isTotem;
}

static void Demon_PickerCursor(s32 id)
{
    u8 *buf = gStringVar4;
    if (sListMode == DEMON_LIST_NATURE)
    {
        const struct NatureInfo *n = &gNaturesInfo[id];
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, n->name, 0, 1, TEXT_SKIP_DRAW, NULL);
        if (n->statUp == n->statDown)
            StringCopy(buf, COMPOUND_STRING("Neutral: no stat changes."));
        else
        {
            buf = StringCopy(buf, COMPOUND_STRING("Raises "));
            buf = StringCopy(buf, gStatNamesTable[n->statUp]);
            buf = StringCopy(buf, COMPOUND_STRING(", lowers "));
            buf = StringCopy(buf, gStatNamesTable[n->statDown]);
            StringCopy(buf, COMPOUND_STRING("."));
        }
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 17, TEXT_SKIP_DRAW, NULL);
        if (id == sSuggestedNature)
        {
            const u8 *const reasons[] = {
                COMPOUND_STRING("Best pick: fast physical attacker."),
                COMPOUND_STRING("Best pick: fast special attacker."),
                COMPOUND_STRING("Best pick: bulky physical attacker."),
                COMPOUND_STRING("Best pick: bulky special attacker."),
                COMPOUND_STRING("Best pick: slow physical (Trick Room)."),
                COMPOUND_STRING("Best pick: slow special (Trick Room)."),
                COMPOUND_STRING("Best pick: physical wall."),
                COMPOUND_STRING("Best pick: special wall."),
                COMPOUND_STRING("Best pick: its ability boosts Speed."),
                COMPOUND_STRING("Best pick: its ability boosts Speed."),
                COMPOUND_STRING("Best pick: Body Press uses Defense."),
                COMPOUND_STRING("Best pick: it knows a Trick Room move."),
                COMPOUND_STRING("Best pick: it knows a Trick Room move."),
            };
            AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, reasons[sSuggestReason], 0, 33, TEXT_SKIP_DRAW, NULL);
        }
    }
    else if (sListMode == DEMON_LIST_BALL)
    {
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, ItemId_GetName(id), 0, 1, TEXT_SKIP_DRAW, NULL);
        Demon_WrapText(gStringVar4, ItemId_GetDescription(id), 44, FALSE);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 17, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_LETTER)
    {
        u32 i, n = 0;
        for (i = 1; i < NUM_SPECIES; i++)
            if (Demon_IsAddableSpecies(i) && gSpeciesInfo[i].speciesName[0] == CHAR_A + id)
                n++;
        ConvertIntToDecimalStringN(gStringVar4, n, STR_CONV_MODE_LEFT_ALIGN, 4);
        StringAppend(gStringVar4, COMPOUND_STRING(" Pokémon start with this letter."));
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_MOVE_LETTER)
    {
        u32 i, n = 0;
        for (i = 1; i < MOVES_COUNT; i++)
            if (Demon_IsTeachableAnyMove(i) && gMovesInfo[i].name[0] == CHAR_A + id)
                n++;
        ConvertIntToDecimalStringN(gStringVar4, n, STR_CONV_MODE_LEFT_ALIGN, 4);
        StringAppend(gStringVar4, COMPOUND_STRING(" moves start with this letter."));
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_ITEM_LETTER)
    {
        u32 i, n = 0;
        for (i = 1; i < ITEMS_COUNT; i++)
            if (Demon_IsAddableItem(i) && ItemId_GetName(i)[0] == CHAR_A + id)
                n++;
        ConvertIntToDecimalStringN(gStringVar4, n, STR_CONV_MODE_LEFT_ALIGN, 4);
        StringAppend(gStringVar4, COMPOUND_STRING(" items start with this letter."));
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_ITEM)
    {
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, ItemId_GetName(id), 0, 1, TEXT_SKIP_DRAW, NULL);
        Demon_WrapText(gStringVar4, ItemId_GetDescription(id), 44, FALSE);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 17, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_FIELD)
    {
        Demon_FieldCursor(id);
    }
    else if (sListMode == DEMON_LIST_MOVE)
    {
        const struct MoveInfo *m = &gMovesInfo[id];
        buf = StringCopy(buf, m->name);
        buf = StringCopy(buf, COMPOUND_STRING("  "));
        buf = StringCopy(buf, gTypesInfo[m->type].name);
        buf = StringCopy(buf, m->category == DAMAGE_CATEGORY_PHYSICAL ? COMPOUND_STRING(" Phys")
                            : m->category == DAMAGE_CATEGORY_SPECIAL ? COMPOUND_STRING(" Spec") : COMPOUND_STRING(" Status"));
        if (m->power > 1)
        {
            buf = StringCopy(buf, COMPOUND_STRING(" Pow "));
            buf = ConvertIntToDecimalStringN(buf, m->power, STR_CONV_MODE_LEFT_ALIGN, 3);
        }
        buf = StringCopy(buf, COMPOUND_STRING(" Acc "));
        if (m->accuracy == 0)
            buf = StringCopy(buf, COMPOUND_STRING("-"));
        else
            buf = ConvertIntToDecimalStringN(buf, m->accuracy, STR_CONV_MODE_LEFT_ALIGN, 3);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, m->description, 0, 17, TEXT_SKIP_DRAW, NULL);
    }
    else if (sListMode == DEMON_LIST_FORM || sListMode == DEMON_LIST_SPECIES)
    {
        const struct SpeciesInfo *info = &gSpeciesInfo[id];
        u32 i;
        buf = StringCopy(buf, info->speciesName);
        buf = StringCopy(buf, COMPOUND_STRING("  No."));
        buf = ConvertIntToDecimalStringN(buf, info->natDexNum, STR_CONV_MODE_LEADING_ZEROS, 4);
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, gStringVar4, 0, 1, TEXT_SKIP_DRAW, NULL);
        buf = gStringVar4;
        buf = StringCopy(buf, gTypesInfo[info->types[0]].name);
        if (info->types[1] != info->types[0])
        {
            buf = StringCopy(buf, COMPOUND_STRING(" / "));
            buf = StringCopy(buf, gTypesInfo[info->types[1]].name);
        }
        buf = StringCopy(buf, COMPOUND_STRING(" type\n"));
        for (i = 0; i < NUM_ABILITY_SLOTS; i++)
        {
            if (info->abilities[i] == ABILITY_NONE || (i > 0 && info->abilities[i] == info->abilities[i - 1]))
                continue;
            if (i > 0)
                buf = StringCopy(buf, COMPOUND_STRING(", "));
            buf = StringCopy(buf, gAbilitiesInfo[info->abilities[i]].name);
        }
        AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, gStringVar4, 0, 17, TEXT_SKIP_DRAW, NULL);
    }
}

static bool32 Demon_PickerApply(s32 id)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    if (sListMode < DEMON_LIST_LETTER)
        GetMonNickname(mon, gStringVar1);
    if (sListMode == DEMON_LIST_NATURE)
    {
        u8 nature = id;
        SetMonData(mon, MON_DATA_HIDDEN_NATURE, &nature);
        CalculateMonStats(mon);
        StringCopy(gStringVar2, gNaturesInfo[nature].name);
    }
    else if (sListMode == DEMON_LIST_BALL)
    {
        u8 ball = ItemIdToBallId(id);
        SetMonData(mon, MON_DATA_POKEBALL, &ball);
        StringCopy(gStringVar2, ItemId_GetName(id));
    }
    else if (sListMode == DEMON_LIST_LETTER || sListMode == DEMON_LIST_SPECIES || sListMode == DEMON_LIST_MOVE_LETTER
          || sListMode == DEMON_LIST_ITEM_LETTER || sListMode == DEMON_LIST_ITEM || sListMode == DEMON_LIST_FIELD)
    {
        gSpecialVar_0x8006 = id;
    }
    else if (sListMode == DEMON_LIST_MOVE)
    {
        gSpecialVar_0x8009 = id;
    }
    else
    {
        u16 species = id;
        SetMonData(mon, MON_DATA_SPECIES, &species);
        CalculateMonStats(mon);
        GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_SEEN);
        StringCopy(gStringVar2, gSpeciesInfo[species].speciesName);
        UpdateFollowingPokemon();
    }
    return TRUE;
}

// Picks a nature from base stats, the moves the Pokemon knows and its ability:
// raise the main attacking stat (or Speed when the mon is fast), lower the unused attacking stat.
// Walls raise their better defense, slow hitters / Trick Room users drop Speed.
static u32 Demon_SuggestNature(struct Pokemon *mon)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[GetMonData(mon, MON_DATA_SPECIES)];
    u16 ability = GetMonAbility(mon);
    u32 i, physMoves = 0, specMoves = 0, phys = info->baseAttack, spec = info->baseSpAttack, attack, bulk;
    bool32 physical, trickRoom = FALSE, bodyPress = FALSE, speedAbility;

    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        u16 move = GetMonData(mon, MON_DATA_MOVE1 + i);
        if (move == MOVE_NONE)
            continue;
        if (move == MOVE_TRICK_ROOM || move == MOVE_GYRO_BALL)
            trickRoom = TRUE;
        if (move == MOVE_BODY_PRESS)
        {
            bodyPress = TRUE;
            continue;
        }
        if (move == MOVE_FOUL_PLAY || gMovesInfo[move].power == 0)
            continue;
        if (gMovesInfo[move].category == DAMAGE_CATEGORY_PHYSICAL)
            physMoves++;
        else if (gMovesInfo[move].category == DAMAGE_CATEGORY_SPECIAL)
            specMoves++;
    }
    switch (ability)
    {
    case ABILITY_HUGE_POWER:
    case ABILITY_PURE_POWER:
        phys *= 2;
        break;
    case ABILITY_GUTS: case ABILITY_HUSTLE: case ABILITY_TOUGH_CLAWS: case ABILITY_IRON_FIST:
    case ABILITY_STRONG_JAW: case ABILITY_SHARPNESS: case ABILITY_GORILLA_TACTICS:
        phys += 30;
        break;
    case ABILITY_SOLAR_POWER: case ABILITY_MEGA_LAUNCHER: case ABILITY_PUNK_ROCK:
        spec += 30;
        break;
    }
    phys += 20 * physMoves;
    spec += 20 * specMoves;
    if (physMoves == 0 && specMoves > 0)
        physical = FALSE;
    else if (specMoves == 0 && physMoves > 0)
        physical = TRUE;
    else
        physical = phys >= spec;
    attack = physical ? info->baseAttack : info->baseSpAttack;
    bulk = (info->baseDefense > info->baseSpDefense) ? info->baseDefense : info->baseSpDefense;
    speedAbility = (ability == ABILITY_SPEED_BOOST || ability == ABILITY_SWIFT_SWIM || ability == ABILITY_CHLOROPHYLL
                 || ability == ABILITY_SAND_RUSH || ability == ABILITY_SLUSH_RUSH || ability == ABILITY_SURGE_SURFER
                 || ability == ABILITY_UNBURDEN);

    // Body Press with no other physical moves: Defense is the attacking stat
    if (bodyPress && physMoves == 0)
    {
        sSuggestReason = 10;
        return NATURE_BOLD;
    }
    // Mostly status moves (or weak attacks) on a bulky mon
    if (bulk >= 90 && (attack < 75 || physMoves + specMoves <= 1))
    {
        bool32 def = info->baseDefense >= info->baseSpDefense;
        sSuggestReason = def ? 6 : 7;
        if (physical && physMoves > 0)
            return def ? NATURE_IMPISH : NATURE_CAREFUL; // keep Attack, drop Sp. Atk
        return def ? NATURE_BOLD : NATURE_CALM;          // keep Sp. Atk, drop Attack
    }
    if (trickRoom || (info->baseSpeed <= 35 && attack >= 90))
    {
        sSuggestReason = trickRoom ? (physical ? 11 : 12) : (physical ? 4 : 5);
        return physical ? NATURE_BRAVE : NATURE_QUIET;
    }
    if (speedAbility)
    {
        sSuggestReason = physical ? 8 : 9;
        return physical ? NATURE_ADAMANT : NATURE_MODEST;
    }
    if (info->baseSpeed >= 80)
    {
        sSuggestReason = physical ? 0 : 1;
        return physical ? NATURE_JOLLY : NATURE_TIMID;
    }
    sSuggestReason = physical ? 2 : 3;
    return physical ? NATURE_ADAMANT : NATURE_MODEST;
}

// VAR_RESULT after waitstate: 1 changed, 0 cancelled
void Demon_ScriptChooseNature(void)
{
    u32 i, cur = GetMonData(&gPlayerParty[gSpecialVar_0x8004], MON_DATA_HIDDEN_NATURE);
    u32 best = Demon_SuggestNature(&gPlayerParty[gSpecialVar_0x8004]);
    sSuggestedNature = best;
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * NUM_NATURES);
    sFormLabels = Alloc(NUM_NATURES * 20);
    if (sAbilityItems == NULL || sFormLabels == NULL)
    {
        TRY_FREE_AND_SET_NULL(sAbilityItems);
        TRY_FREE_AND_SET_NULL(sFormLabels);
        gSpecialVar_Result = 0;
        return;
    }
    for (i = 0; i < NUM_NATURES; i++)
    {
        u8 *label = StringCopy(&sFormLabels[i * 20], gNaturesInfo[i].name);
        if (i == best)
            StringCopy(label, COMPOUND_STRING(" (best)"));
        else if (i == cur)
            StringCopy(label, COMPOUND_STRING(" (now)"));
        sAbilityItems[i].name = &sFormLabels[i * 20];
        sAbilityItems[i].id = i;
    }
    // open with the cursor on the suggested nature
    if (best < 5)
        sListRow = best;
    else
    {
        sListScroll = (best - 2 > NUM_NATURES - 5) ? NUM_NATURES - 5 : best - 2;
        sListRow = best - sListScroll;
    }
    sListMode = DEMON_LIST_NATURE;
    Demon_OpenAbilityList(NUM_NATURES, 5);
}

void Demon_ScriptChooseBall(void)
{
    u32 i, n = 0;
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * POKEBALL_COUNT);
    if (sAbilityItems == NULL) { gSpecialVar_Result = 0; ScriptContext_Enable(); return; }
    for (i = 1; i < ITEMS_COUNT && n < POKEBALL_COUNT; i++)
    {
        if (ItemId_GetPocket(i) != POCKET_POKE_BALLS || ItemIdToBallId(i) == BALL_STRANGE)
            continue;
        sAbilityItems[n].name = ItemId_GetName(i);
        sAbilityItems[n].id = i;
        n++;
    }
    sListMode = DEMON_LIST_BALL;
    Demon_OpenAbilityList(n, 5);
}

// VAR_RESULT: 2 = no other forms (no list opened, don't waitstate)
void Demon_ScriptChooseForm(void)
{
    u16 species = GetMonData(&gPlayerParty[gSpecialVar_0x8004], MON_DATA_SPECIES);
    const u16 *table = GetSpeciesFormTable(species);
    u32 i, n = 0, total = 0;

    if (table != NULL)
        for (i = 0; table[i] != FORM_SPECIES_END; i++)
            if (Demon_IsPickableForm(table[i]))
                total++;
    if (total < 2)
    {
        gSpecialVar_Result = 2;
        return;
    }
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * total);
    sFormLabels = Alloc(total * 16);
    if (sAbilityItems == NULL || sFormLabels == NULL)
    {
        TRY_FREE_AND_SET_NULL(sAbilityItems);
        TRY_FREE_AND_SET_NULL(sFormLabels);
        gSpecialVar_Result = 2;
        return;
    }
    for (i = 0; table[i] != FORM_SPECIES_END; i++)
    {
        u8 *label;
        if (!Demon_IsPickableForm(table[i]))
            continue;
        label = &sFormLabels[n * 16];
        label = StringCopy(label, gSpeciesInfo[table[i]].speciesName);
        *label++ = CHAR_SPACE;
        ConvertIntToDecimalStringN(label, n + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        sAbilityItems[n].name = &sFormLabels[n * 16];
        sAbilityItems[n].id = table[i];
        n++;
    }
    sListMode = DEMON_LIST_FORM;
    gSpecialVar_Result = 1;
    Demon_OpenAbilityList(n, 5);
}

// ---------------------------------------------------------------- Add Mon
// First letter list. VAR_RESULT 1 = picked (VAR_0x8006 = letter index), 0 = cancel
void Demon_ScriptChooseLetter(void)
{
    u32 i;
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * 26);
    sFormLabels = Alloc(26 * 2);
    if (sAbilityItems == NULL || sFormLabels == NULL)
    {
        TRY_FREE_AND_SET_NULL(sAbilityItems);
        TRY_FREE_AND_SET_NULL(sFormLabels);
        gSpecialVar_Result = 0;
        return;
    }
    for (i = 0; i < 26; i++)
    {
        sFormLabels[i * 2] = CHAR_A + i;
        sFormLabels[i * 2 + 1] = EOS;
        sAbilityItems[i].name = &sFormLabels[i * 2];
        sAbilityItems[i].id = i;
    }
    sListMode = gSpecialVar_0x8007 == 2 ? DEMON_LIST_ITEM_LETTER : gSpecialVar_0x8007 ? DEMON_LIST_MOVE_LETTER : DEMON_LIST_LETTER;
    gSpecialVar_0x8007 = 0;
    Demon_OpenAbilityList(26, 5);
}

// ---------------------------------------------------------------- Teach any move
static bool32 Demon_IsTeachableAnyMove(u16 move)
{
    return move != MOVE_NONE && move < MOVES_COUNT && move != MOVE_STRUGGLE
        && gMovesInfo[move].name[0] >= CHAR_A && gMovesInfo[move].name[0] <= CHAR_Z;
}

// Moves starting with letter VAR_0x8006, alphabetical. VAR_RESULT 1 = picked (VAR_0x8009 = move), 0 = cancel
void Demon_ScriptChooseAnyMove(void)
{
    u32 i, j, n = 0, total = 0;
    u8 letter = CHAR_A + gSpecialVar_0x8006;

    for (i = 1; i < MOVES_COUNT; i++)
        if (Demon_IsTeachableAnyMove(i) && gMovesInfo[i].name[0] == letter)
            total++;
    if (total == 0)
    {
        gSpecialVar_Result = 0;
        return;
    }
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * total);
    if (sAbilityItems == NULL)
    {
        gSpecialVar_Result = 0;
        return;
    }
    for (i = 1; i < MOVES_COUNT; i++)
    {
        const u8 *name = gMovesInfo[i].name;
        if (!Demon_IsTeachableAnyMove(i) || name[0] != letter)
            continue;
        for (j = n; j > 0 && Demon_NameCompare(sAbilityItems[j - 1].name, name) > 0; j--)
            sAbilityItems[j] = sAbilityItems[j - 1];
        sAbilityItems[j].name = name;
        sAbilityItems[j].id = i;
        n++;
    }
    sListMode = DEMON_LIST_MOVE;
    gSpecialVar_Result = 1;
    Demon_OpenAbilityList(n, 5);
}

// Teaches move VAR_0x8009 to party mon VAR_0x8004.
// VAR_RESULT: 0 learned, 1 already knows it, 2 no free slot (pick one, then Demon_ScriptReplaceMove)
void Demon_ScriptTryTeachMove(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 move = gSpecialVar_0x8009;
    u32 i;

    GetMonNickname(mon, gStringVar1);
    StringCopy(gStringVar2, gMovesInfo[move].name);
    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        if (GetMonData(mon, MON_DATA_MOVE1 + i) == move)
        {
            gSpecialVar_Result = 1;
            return;
        }
    }
    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        if (GetMonData(mon, MON_DATA_MOVE1 + i) == MOVE_NONE)
        {
            SetMonMoveSlot(mon, move, i);
            gSpecialVar_Result = 0;
            return;
        }
    }
    gSpecialVar_Result = 2;
}

// Replaces move slot VAR_0x8005 of party mon VAR_0x8004 with VAR_0x8009; STR_VAR_3 = forgotten move
void Demon_ScriptReplaceMove(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    StringCopy(gStringVar3, gMovesInfo[GetMonData(mon, MON_DATA_MOVE1 + gSpecialVar_0x8005)].name);
    SetMonMoveSlot(mon, gSpecialVar_0x8009, gSpecialVar_0x8005);
    GetMonNickname(mon, gStringVar1);
    StringCopy(gStringVar2, gMovesInfo[gSpecialVar_0x8009].name);
}

// Species starting with letter VAR_0x8006, alphabetical. VAR_RESULT 1 = picked (VAR_0x8006 = species)
void Demon_ScriptChooseAddSpecies(void)
{
    u32 i, j, n = 0, total = 0;
    u8 letter = CHAR_A + gSpecialVar_0x8006;

    for (i = 1; i < NUM_SPECIES; i++)
        if (Demon_IsAddableSpecies(i) && gSpeciesInfo[i].speciesName[0] == letter)
            total++;
    if (total == 0)
    {
        gSpecialVar_Result = 0;
        return;
    }
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * total);
    if (sAbilityItems == NULL)
    {
        gSpecialVar_Result = 0;
        return;
    }
    for (i = 1; i < NUM_SPECIES; i++)
    {
        const u8 *name = gSpeciesInfo[i].speciesName;
        if (!Demon_IsAddableSpecies(i) || name[0] != letter)
            continue;
        for (j = n; j > 0 && Demon_NameCompare(sAbilityItems[j - 1].name, name) > 0; j--)
            sAbilityItems[j] = sAbilityItems[j - 1];
        sAbilityItems[j].name = name;
        sAbilityItems[j].id = i;
        n++;
    }
    sListMode = DEMON_LIST_SPECIES;
    gSpecialVar_Result = 1;
    Demon_OpenAbilityList(n, 5);
}
#undef tListTaskId
#undef tWindowId

// Level picker: VAR_0x8005 = starting level; VAR_RESULT = chosen level, 0 = cancel (use waitstate)
#define tLevel  data[0]
#define tWin    data[1]
#define tMax    data[2]
#define tIsQty  data[3]
static void Demon_DrawLevel(u8 taskId)
{
    u8 *buf = StringCopy(gStringVar4, gTasks[taskId].tIsQty ? COMPOUND_STRING("x ") : COMPOUND_STRING("Lv. "));
    ConvertIntToDecimalStringN(buf, gTasks[taskId].tLevel, STR_CONV_MODE_LEFT_ALIGN, 3);
    FillWindowPixelBuffer(gTasks[taskId].tWin, PIXEL_FILL(1));
    AddTextPrinterParameterized(gTasks[taskId].tWin, FONT_NORMAL, gStringVar4, 4, 1, TEXT_SKIP_DRAW, NULL);
    CopyWindowToVram(gTasks[taskId].tWin, COPYWIN_GFX);
}

static void Task_DemonLevelPicker(u8 taskId)
{
    s16 lv = gTasks[taskId].tLevel;
    if (JOY_REPEAT(DPAD_UP))
        lv++;
    else if (JOY_REPEAT(DPAD_DOWN))
        lv--;
    else if (JOY_REPEAT(DPAD_RIGHT))
        lv += 10;
    else if (JOY_REPEAT(DPAD_LEFT))
        lv -= 10;
    else if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        PlaySE(SE_SELECT);
        gSpecialVar_Result = JOY_NEW(A_BUTTON) ? gTasks[taskId].tLevel : 0;
        ClearStdWindowAndFrameToTransparent(gTasks[taskId].tWin, TRUE);
        RemoveWindow(gTasks[taskId].tWin);
        DestroyTask(taskId);
        ScriptContext_Enable();
        return;
    }
    if (lv < 1)
        lv = 1;
    if (lv > gTasks[taskId].tMax)
        lv = gTasks[taskId].tMax;
    if (lv != gTasks[taskId].tLevel)
    {
        PlaySE(SE_SELECT);
        gTasks[taskId].tLevel = lv;
        Demon_DrawLevel(taskId);
    }
}

void Demon_ScriptPickLevel(void)
{
    struct WindowTemplate template = CreateWindowTemplate(0, 22, 1, 7, 2, 15, 0x64);
    u8 taskId = CreateTask(Task_DemonLevelPicker, 80);
    gTasks[taskId].tWin = AddWindow(&template);
    gTasks[taskId].tLevel = (gSpecialVar_0x8005 >= 1 && gSpecialVar_0x8005 <= MAX_LEVEL) ? gSpecialVar_0x8005 : 50;
    gTasks[taskId].tMax = MAX_LEVEL;
    gTasks[taskId].tIsQty = FALSE;
    DrawStdWindowFrame(gTasks[taskId].tWin, FALSE);
    PutWindowTilemap(gTasks[taskId].tWin);
    Demon_DrawLevel(taskId);
    CopyWindowToVram(gTasks[taskId].tWin, COPYWIN_FULL);
}

// How many of item VAR_0x8006 to add: VAR_RESULT = quantity, 0 = cancel (use waitstate)
void Demon_ScriptPickQuantity(void)
{
    struct WindowTemplate template = CreateWindowTemplate(0, 22, 1, 7, 2, 15, 0x64);
    u8 taskId = CreateTask(Task_DemonLevelPicker, 80);
    u8 pocket = ItemId_GetPocket(gSpecialVar_0x8006);
    gTasks[taskId].tWin = AddWindow(&template);
    gTasks[taskId].tLevel = 1;
    gTasks[taskId].tMax = (pocket == POCKET_KEY_ITEMS || pocket == POCKET_TM_HM) ? 1 : 99;
    gTasks[taskId].tIsQty = TRUE;
    DrawStdWindowFrame(gTasks[taskId].tWin, FALSE);
    PutWindowTilemap(gTasks[taskId].tWin);
    Demon_DrawLevel(taskId);
    CopyWindowToVram(gTasks[taskId].tWin, COPYWIN_FULL);
}
#undef tLevel
#undef tWin
#undef tMax
#undef tIsQty

// Creates species VAR_0x8006 at level VAR_0x8005 (perfect IVs) and gives it to the player.
// VAR_RESULT: 0 party (VAR_0x8004 = its slot), 1 sent to PC, 2 no room
void Demon_ScriptCreateMon(void)
{
    struct Pokemon *mon = AllocZeroed(sizeof(struct Pokemon));
    u16 species = gSpecialVar_0x8006;
    u32 nat = SpeciesToNationalPokedexNum(species);

    StringCopy(gStringVar1, gSpeciesInfo[species].speciesName);
    if (mon == NULL)
    {
        gSpecialVar_Result = 2;
        return;
    }
    CreateMon(mon, species, gSpecialVar_0x8005, MAX_PER_STAT_IVS, FALSE, 0, OT_ID_PLAYER_ID, 0);
    GetSetPokedexFlag(nat, FLAG_SET_SEEN);
    GetSetPokedexFlag(nat, FLAG_SET_CAUGHT);
    gSpecialVar_Result = GiveMonToPlayer(mon);
    Free(mon);
    if (gSpecialVar_Result == MON_GIVEN_TO_PARTY)
    {
        gSpecialVar_0x8004 = CalculatePlayerPartyCount() - 1;
        UpdateFollowingPokemon();
    }
}

// Buffers STR_VAR_1 = nickname, STR_VAR_2 = level and VAR_0x8005 = level for party mon VAR_0x8004
void Demon_ScriptBufferAddedMon(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    GetMonNickname(mon, gStringVar1);
    gSpecialVar_0x8005 = GetMonData(mon, MON_DATA_LEVEL);
    ConvertIntToDecimalStringN(gStringVar2, gSpecialVar_0x8005, STR_CONV_MODE_LEFT_ALIGN, 3);
}

// Sets party mon VAR_0x8004 to level VAR_0x8005
void Demon_ScriptSetLevel(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 species = GetMonData(mon, MON_DATA_SPECIES);
    u32 exp = gExperienceTables[gSpeciesInfo[species].growthRate][gSpecialVar_0x8005];
    SetMonData(mon, MON_DATA_EXP, &exp);
    CalculateMonStats(mon);
}

// VAR_0x8005 = relearnable move count for party mon VAR_0x8004
void Demon_ScriptCountRelearnable(void)
{
    gSpecialVar_0x8005 = GetNumberOfRelearnableMoves(&gPlayerParty[gSpecialVar_0x8004]);
}

// ---------------------------------------------------------------- Add Item
static bool32 Demon_IsAddableItem(u16 item)
{
    const u8 *name;
    if (item == ITEM_NONE || item >= ITEMS_COUNT)
        return FALSE;
    name = ItemId_GetName(item);
    return name[0] >= CHAR_A && name[0] <= CHAR_Z;
}

// Items starting with letter VAR_0x8006, alphabetical. VAR_RESULT 1 = list opened (then VAR_0x8006 = item), 0 = none
void Demon_ScriptChooseItem(void)
{
    u32 i, j, n = 0, total = 0;
    u8 letter = CHAR_A + gSpecialVar_0x8006;

    gSpecialVar_Result = 0;
    for (i = 1; i < ITEMS_COUNT; i++)
        if (Demon_IsAddableItem(i) && ItemId_GetName(i)[0] == letter)
            total++;
    if (total == 0)
        return;
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * total);
    if (sAbilityItems == NULL)
        return;
    for (i = 1; i < ITEMS_COUNT; i++)
    {
        const u8 *name = ItemId_GetName(i);
        if (!Demon_IsAddableItem(i) || name[0] != letter)
            continue;
        for (j = n; j > 0 && Demon_NameCompare(sAbilityItems[j - 1].name, name) > 0; j--)
            sAbilityItems[j] = sAbilityItems[j - 1];
        sAbilityItems[j].name = name;
        sAbilityItems[j].id = i;
        n++;
    }
    sListMode = DEMON_LIST_ITEM;
    gSpecialVar_Result = 1;
    Demon_OpenAbilityList(n, 5);
}

// Adds VAR_0x8005 of item VAR_0x8006 to the Bag. VAR_RESULT: TRUE if it fit
void Demon_ScriptAddItem(void)
{
    StringCopy(gStringVar1, ItemId_GetName(gSpecialVar_0x8006));
    ConvertIntToDecimalStringN(gStringVar2, gSpecialVar_0x8005, STR_CONV_MODE_LEFT_ALIGN, 3);
    gSpecialVar_Result = AddBagItem(gSpecialVar_0x8006, gSpecialVar_0x8005);
}

// ---------------------------------------------------------------- Customize: evolve / clone
// VAR_RESULT: 2 = can't evolve, 3 = one evolution (VAR_0x8006 = it), 1 = list opened (waitstate; then 1/0 + VAR_0x8006)
void Demon_ScriptChooseEvolution(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    const struct Evolution *evos = GetSpeciesEvolutions(GetMonData(mon, MON_DATA_SPECIES));
    u16 targets[16];
    u32 i, j, n = 0;

    GetMonNickname(mon, gStringVar1);
    gSpecialVar_Result = 2;
    if (evos == NULL)
        return;
    for (i = 0; evos[i].method != EVOLUTIONS_END && n < ARRAY_COUNT(targets); i++)
    {
        u16 t = evos[i].targetSpecies;
        if (t == SPECIES_NONE || t >= NUM_SPECIES || gSpeciesInfo[t].speciesName[0] == EOS)
            continue;
        for (j = 0; j < n && targets[j] != t; j++);
        if (j == n)
            targets[n++] = t;
    }
    if (n == 0)
        return;
    if (n == 1)
    {
        gSpecialVar_0x8006 = targets[0];
        gSpecialVar_Result = 3;
        return;
    }
    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * n);
    if (sAbilityItems == NULL)
        return;
    for (i = 0; i < n; i++)
    {
        sAbilityItems[i].name = gSpeciesInfo[targets[i]].speciesName;
        sAbilityItems[i].id = targets[i];
    }
    sListMode = DEMON_LIST_SPECIES;
    gSpecialVar_Result = 1;
    Demon_OpenAbilityList(n, n < 5 ? n : 5);
}

// Plays the real evolution scene for party mon VAR_0x8004 -> species VAR_0x8006 (fade out first, waitstate after)
void Demon_ScriptStartEvolution(void)
{
    gCB2_AfterEvolution = CB2_ReturnToFieldContinueScriptPlayMapMusic;
    BeginEvolutionScene(&gPlayerParty[gSpecialVar_0x8004], gSpecialVar_0x8006, FALSE, gSpecialVar_0x8004);
}

// Copies party mon VAR_0x8004. VAR_RESULT: 0 party, 1 PC, 2 no room
void Demon_ScriptCloneMon(void)
{
    struct Pokemon *copy = Alloc(sizeof(struct Pokemon));
    GetMonNickname(&gPlayerParty[gSpecialVar_0x8004], gStringVar1);
    gSpecialVar_Result = 2;
    if (copy == NULL)
        return;
    *copy = gPlayerParty[gSpecialVar_0x8004];
    gSpecialVar_Result = GiveMonToPlayer(copy);
    Free(copy);
}

// ---------------------------------------------------------------- Field menu (toggles with descriptions)
enum { FIELD_ENCOUNTERS, FIELD_TIME, FIELD_REMATCH, FIELD_AUTOHEAL, FIELD_NOCLIP, FIELD_SNAG, FIELD_COUNT };
#define FIELD_LABEL_LEN 28

static bool32 Demon_FieldState(u32 id)
{
    switch (id)
    {
    case FIELD_ENCOUNTERS: return !FlagGet(FLAG_STOP_ENCOUNTERS);
    case FIELD_REMATCH:    return FlagGet(FLAG_DEMON_REMATCH);
    case FIELD_AUTOHEAL:   return FlagGet(FLAG_DEMON_AUTOHEAL);
    case FIELD_NOCLIP:     return FlagGet(FLAG_DEMON_NOCLIP);
    case FIELD_SNAG:       return FlagGet(FLAG_DEMON_SNAG);
    }
    return FALSE;
}

static void Demon_FieldCursor(s32 id)
{
    const u8 *const titles[FIELD_COUNT] = {
        [FIELD_ENCOUNTERS] = COMPOUND_STRING("Wild encounters"),
        [FIELD_TIME]       = COMPOUND_STRING("Time of day"),
        [FIELD_REMATCH]    = COMPOUND_STRING("Trainer rematches"),
        [FIELD_AUTOHEAL]   = COMPOUND_STRING("Auto-heal"),
        [FIELD_NOCLIP]     = COMPOUND_STRING("Walk through walls"),
        [FIELD_SNAG]       = COMPOUND_STRING("Catch trainers' Pokémon"),
    };
    const u8 *const descs[FIELD_COUNT] = {
        [FIELD_ENCOUNTERS] = COMPOUND_STRING("Wild Pokémon appear in grass, caves\nand water."),
        [FIELD_TIME]       = COMPOUND_STRING("Set the clock to morning, day,\nevening or night."),
        [FIELD_REMATCH]    = COMPOUND_STRING("Talk to a trainer you already beat to\nbattle again. Not for Gym Leaders."),
        [FIELD_AUTOHEAL]   = COMPOUND_STRING("Your party is fully healed after every\nbattle you don't lose."),
        [FIELD_NOCLIP]     = COMPOUND_STRING("Walk through walls, trees, water and\npeople. Turn it off when you're done."),
        [FIELD_SNAG]       = COMPOUND_STRING("Poké Balls work on a trainer's Pokémon.\nA caught one counts as knocked out."),
    };
    if (id < 0 || id >= FIELD_COUNT)
        return;
    AddTextPrinterParameterized(sAbilityDescWindow, FONT_NORMAL, titles[id], 0, 1, TEXT_SKIP_DRAW, NULL);
    AddTextPrinterParameterized(sAbilityDescWindow, FONT_NARROW, descs[id], 0, 17, TEXT_SKIP_DRAW, NULL);
}

// Opens the Field list with the cursor on VAR_0x8006 (waitstate). VAR_RESULT 1 = picked (VAR_0x8006), 0 = closed
void Demon_ScriptFieldMenu(void)
{
    const u8 *const names[FIELD_COUNT] = {
        [FIELD_ENCOUNTERS] = COMPOUND_STRING("Encounters: "),
        [FIELD_TIME]       = COMPOUND_STRING("Time of day"),
        [FIELD_REMATCH]    = COMPOUND_STRING("Rematches: "),
        [FIELD_AUTOHEAL]   = COMPOUND_STRING("Auto-heal: "),
        [FIELD_NOCLIP]     = COMPOUND_STRING("Wall walk: "),
        [FIELD_SNAG]       = COMPOUND_STRING("Catch trainers: "),
    };
    u32 i;

    sAbilityItems = Alloc(sizeof(struct ListMenuItem) * FIELD_COUNT);
    sFormLabels = Alloc(FIELD_COUNT * FIELD_LABEL_LEN);
    if (sAbilityItems == NULL || sFormLabels == NULL)
    {
        TRY_FREE_AND_SET_NULL(sAbilityItems);
        TRY_FREE_AND_SET_NULL(sFormLabels);
        gSpecialVar_Result = 0;
        ScriptContext_Enable();
        return;
    }
    for (i = 0; i < FIELD_COUNT; i++)
    {
        u8 *label = StringCopy(&sFormLabels[i * FIELD_LABEL_LEN], names[i]);
        if (i != FIELD_TIME)
            StringCopy(label, Demon_FieldState(i) ? COMPOUND_STRING("ON") : COMPOUND_STRING("OFF"));
        sAbilityItems[i].name = &sFormLabels[i * FIELD_LABEL_LEN];
        sAbilityItems[i].id = i;
    }
    if (gSpecialVar_0x8006 < FIELD_COUNT)
    {
        // same shape the list itself scrolls into: cursor near the middle unless at either end
        sListScroll = gSpecialVar_0x8006 > 2 ? gSpecialVar_0x8006 - 2 : 0;
        if (sListScroll > FIELD_COUNT - 5)
            sListScroll = FIELD_COUNT - 5;
        sListRow = gSpecialVar_0x8006 - sListScroll;
    }
    sListMode = DEMON_LIST_FIELD;
    sListWidth = 16;
    Demon_OpenAbilityList(FIELD_COUNT, 5);
}

// Flips the toggle VAR_0x8006 picked in the Field list
void Demon_ScriptFieldToggle(void)
{
    switch (gSpecialVar_0x8006)
    {
    case FIELD_ENCOUNTERS: FlagToggle(FLAG_STOP_ENCOUNTERS); break;
    case FIELD_REMATCH:    FlagToggle(FLAG_DEMON_REMATCH);   break;
    case FIELD_AUTOHEAL:   FlagToggle(FLAG_DEMON_AUTOHEAL);  break;
    case FIELD_NOCLIP:     FlagToggle(FLAG_DEMON_NOCLIP);    break;
    case FIELD_SNAG:       FlagToggle(FLAG_DEMON_SNAG);      break;
    }
}

// ---------------------------------------------------------------- Catch trainers' Pokemon
EWRAM_DATA bool8 gDemonDexPageShown = FALSE;
bool32 Demon_CanCatchTrainerMon(void)
{
    return FlagGet(FLAG_DEMON_SNAG)
        && !(gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_RECORDED_LINK | BATTLE_TYPE_FRONTIER
                               | BATTLE_TYPE_EREADER_TRAINER | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_SECRET_BASE
                               | BATTLE_TYPE_INGAME_PARTNER | BATTLE_TYPE_MULTI));
}

// Battle script native: the caught trainer's Pokemon is treated as knocked out, so the trainer
// sends out the next one (or loses). Waits for the ball animation, which removes the caught sprite.
void Demon_BS_TrainerCatch(void)
{
    NATIVE_ARGS();
    u32 battler = gBattlerTarget, i;
    u16 zero = 0;
    bool32 hasMore = FALSE;

    if (Demon_IsBallCaptureAnimActive())
        return;
    gBattleMons[battler].hp = 0;
    SetMonData(&gEnemyParty[gBattlerPartyIndexes[battler]], MON_DATA_HP, &zero);
    gHitMarker |= HITMARKER_FAINTED(battler);
    gBattleScripting.monCaught = FALSE;
    Demon_FreeLeftoverPicSprites();
    if (gDemonDexPageShown)
    {
        Demon_FreeCaughtMonDexView();
        gDemonDexPageShown = FALSE;
    }
    SetHealthboxSpriteInvisible(gHealthboxSpriteIds[battler]);
    if (gBattleResults.opponentFaintCounter < 255)
        gBattleResults.opponentFaintCounter++;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gEnemyParty[i], MON_DATA_SPECIES) != SPECIES_NONE
         && !GetMonData(&gEnemyParty[i], MON_DATA_IS_EGG)
         && GetMonData(&gEnemyParty[i], MON_DATA_HP) != 0)
            hasMore = TRUE;
    }
    if (hasMore)
        PlayBGM(GetBattleBGM());   // the catch jingle replaced the battle music
    gBattlescriptCurrInstr = cmd->nextInstr;
}

// Auto-heal toggle: called when a battle returns to the field
static void Demon_AutoHealAfterBattle(void)
{
    if (FlagGet(FLAG_DEMON_AUTOHEAL)
     && gBattleOutcome != B_OUTCOME_LOST && gBattleOutcome != B_OUTCOME_DREW
     && !FlagGet(FLAG_ENTERED_ELITE_4) && VarGet(VAR_HOT_HOUSE_STATE) == 0)
        HealPlayerParty();
}

// ---------------------------------------------------------------- Customize: toggles
void Demon_ScriptToggleShiny(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    bool32 shiny = !GetMonData(mon, MON_DATA_IS_SHINY);
    SetMonData(mon, MON_DATA_IS_SHINY, &shiny);
    GetMonNickname(mon, gStringVar1);
    StringCopy(gStringVar2, shiny ? COMPOUND_STRING("shiny") : COMPOUND_STRING("not shiny"));
    UpdateFollowingPokemon();
}

// VAR_RESULT: 1 = swapped, 0 = this species has only one gender
void Demon_ScriptToggleGender(void)
{
    struct Pokemon *mon = &gPlayerParty[gSpecialVar_0x8004];
    u16 species = GetMonData(mon, MON_DATA_SPECIES);
    u32 personality = GetMonData(mon, MON_DATA_PERSONALITY);
    u8 ratio = gSpeciesInfo[species].genderRatio;
    u8 gender = GetGenderFromSpeciesAndPersonality(species, personality);
    u32 b;

    GetMonNickname(mon, gStringVar1);
    gSpecialVar_Result = 0;
    if (ratio == MON_MALE || ratio == MON_FEMALE || ratio == MON_GENDERLESS)
        return;
    for (b = 0; b < 256; b++)
    {
        u32 p = (personality & ~0xFF) | b;
        if (GetGenderFromSpeciesAndPersonality(species, p) != gender)
        {
            UpdateMonPersonality(&mon->box, p);
            StringCopy(gStringVar2, gender == MON_MALE ? COMPOUND_STRING("female") : COMPOUND_STRING("male"));
            gSpecialVar_Result = 1;
            UpdateFollowingPokemon();
            return;
        }
    }
}

// ---------------------------------------------------------------- Field options
void Demon_ScriptToggleEncounters(void)
{
    if (FlagGet(FLAG_STOP_ENCOUNTERS))
    {
        FlagClear(FLAG_STOP_ENCOUNTERS);
        StringCopy(gStringVar1, COMPOUND_STRING("ON"));
    }
    else
    {
        FlagSet(FLAG_STOP_ENCOUNTERS);
        StringCopy(gStringVar1, COMPOUND_STRING("OFF"));
    }
}

void Demon_ScriptBufferEncounterState(void)
{
    StringCopy(gStringVar1, FlagGet(FLAG_STOP_ENCOUNTERS) ? COMPOUND_STRING("OFF") : COMPOUND_STRING("ON"));
}

// VAR_0x8005: 0 morning, 1 day, 2 evening, 3 night
void Demon_ScriptSetTimeOfDay(void)
{
    static const u8 hours[] = {MORNING_HOUR_BEGIN + 1, DAY_HOUR_BEGIN + 2, EVENING_HOUR_BEGIN, NIGHT_HOUR_BEGIN + 2};
    u32 i = gSpecialVar_0x8005 < 4 ? gSpecialVar_0x8005 : 1;
    FakeRtc_ManuallySetTime(hours[i] % 24, 0, 0);
}


// ---------------------------------------------------------------- Fly from Mon Tools
EWRAM_DATA bool8 gDemonFlyFromTools = FALSE;

// VAR_RESULT: 1 = fly map opened, 0 = no Feather Badge, 2 = can't fly from here
void Demon_ScriptOpenFlyMap(void)
{
    if (!FlagGet(FLAG_BADGE06_GET))
    {
        gSpecialVar_Result = 0;
        return;
    }
    if (!Overworld_MapTypeAllowsTeleportAndFly(gMapHeader.mapType))
    {
        gSpecialVar_Result = 2;
        return;
    }
    gDemonFlyFromTools = TRUE;
    gSpecialVar_Result = 1;
    SetMainCallback2(CB2_OpenFlyMap);
}
