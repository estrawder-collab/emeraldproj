// Demon QoL additions for Emerald Imperium (by Demon_Quingar91)
// Nuzlocke mode, EXP multiplier, Mon Tools (friendship / release box), hidden item markers.
#include "global.h"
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
#include "constants/battle.h"
#include "constants/event_bg.h"
#include "constants/event_objects.h"
#include "constants/region_map_sections.h"
#include "daycare.h"
#include "money.h"
#include "constants/flags.h"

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
void Demon_NuzlockeBattleEnd(void)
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
    SetSpritePosToMapCoords(sprite->data[0], sprite->data[1], &sprite->x, &sprite->y);
    sprite->x += 8;
    sprite->y += 8;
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
// ShinyS, MaxMoney, ShinyR) plus Nuzlocke; entering it again switches the toggles back off.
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
        if (Demon_NuzlockeOn())
            Demon_ToggleNuzlocke();
        return FALSE;
    }
    FlagSet(FLAG_DEMON_CODE);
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
    if (!Demon_NuzlockeOn())
        Demon_ToggleNuzlocke();
    return TRUE;
}
