// Ashen Requiem: GEIGER HOTSPOTS and the DISTILLATION RIG (tools/ashen/gen_hotspots.py places the hotspots and writes
// src/data/ashen_hotspots.h + data/scripts/ashen_hotspots.inc). No EWRAM data here.
//
// A hotspot is a bg sign on a burn-zone map. Dug with the GEIGER COUNTER in the bag it gives Ash Candy (50%), a Rad Stim or
// Rad Tonic (30%) or stirs up a wild POKeMON from the map holding a Core Shard (20%), by the map's tier (Dim / Glowing /
// Molten). Spent hotspots are daily flags (FLAG_DAILY_ASHEN_NODE_01-12, back every day); once a day a storm (ash,
// downpour, thunderstorm, sandstorm) on the map brings that map's spent ones back too (FLAG_DAILY_ASHEN_NODE_STORM).
#include "global.h"
#include "event_data.h"
#include "field_weather.h"
#include "item.h"
#include "list_menu.h"
#include "malloc.h"
#include "script_menu.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "script_pokemon_util.h"
#include "string_util.h"
#include "wild_encounter.h"
#include "pokedex.h"
#include "constants/event_bg.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/weather.h"

struct AshenHotspot { u8 mapGroup, mapNum; u8 x, y; u8 tier; };
#include "data/ashen_hotspots.h"

static const u16 sCandy[3] = { ITEM_DIM_ASH_CANDY, ITEM_GLOWING_ASH_CANDY, ITEM_MOLTEN_ASH_CANDY };
static const u16 sStim[3] = { ITEM_DIM_RAD_STIM, ITEM_GLOWING_RAD_STIM, ITEM_MOLTEN_RAD_STIM };
static const u16 sTonic[3] = { ITEM_DIM_RAD_TONIC, ITEM_GLOWING_RAD_TONIC, ITEM_MOLTEN_RAD_TONIC };
static const u16 sShard[3] = { ITEM_DIM_CORE_SHARD, ITEM_GLOWING_CORE_SHARD, ITEM_MOLTEN_CORE_SHARD };

static bool32 StormNow(void)
{
    switch (GetCurrentWeather())
    {
    case WEATHER_VOLCANIC_ASH:
    case WEATHER_DOWNPOUR:
    case WEATHER_RAIN_THUNDERSTORM:
    case WEATHER_SANDSTORM:
        return TRUE;
    default:
        return FALSE;
    }
}

static bool32 OnThisMap(u32 i)
{
    return sAshenHotspots[i].mapGroup == gSaveBlock1Ptr->location.mapGroup
        && sAshenHotspots[i].mapNum == gSaveBlock1Ptr->location.mapNum;
}

// the Geiger shows it (ashen_field_embers.c): not dug today, or a storm can bring it back
bool32 AshenHotspotLive(u32 i)
{
    if (i >= ARRAY_COUNT(sAshenHotspots))
        return FALSE;
    if (!FlagGet(FLAG_DAILY_ASHEN_NODE_01 + i))
        return TRUE;
    return OnThisMap(i) && StormNow() && !FlagGet(FLAG_DAILY_ASHEN_NODE_STORM);
}

// index of the hotspot at map cell (x, y) of this map, or -1
s32 AshenHotspotAt(s16 x, s16 y)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sAshenHotspots); i++)
    {
        if (OnThisMap(i) && sAshenHotspots[i].x == x && sAshenHotspots[i].y == y)
            return i;
    }
    return -1;
}

// VAR_0x8004 = hotspot. VAR_RESULT = TRUE if it can be dug now (a storm refill happens here, once a day)
void AshenHotspotCheck(void)
{
    u32 i = gSpecialVar_0x8004, j;
    gSpecialVar_Result = FALSE;
    if (i >= ARRAY_COUNT(sAshenHotspots))
        return;
    if (!FlagGet(FLAG_DAILY_ASHEN_NODE_01 + i))
    {
        gSpecialVar_Result = TRUE;
        return;
    }
    if (OnThisMap(i) && StormNow() && !FlagGet(FLAG_DAILY_ASHEN_NODE_STORM))
    {
        FlagSet(FLAG_DAILY_ASHEN_NODE_STORM);
        for (j = 0; j < ARRAY_COUNT(sAshenHotspots); j++)
        {
            if (OnThisMap(j))
                FlagClear(FLAG_DAILY_ASHEN_NODE_01 + j);
        }
        gSpecialVar_Result = 2;   // the storm brought it back
    }
}

// VAR_0x8004 = hotspot. Marks it dug and rolls: VAR_RESULT 0 = Ash Candy, 1 = Rad Stim / Tonic (item VAR_0x8005, count
// VAR_0x8006), 2 = a wild POKeMON is set up for dowildbattle
void AshenSuspicionAdd(u32 n);

void AshenHotspotRoll(void)
{
    u32 i = gSpecialVar_0x8004, tier, roll;
    const struct WildPokemonInfo *land = NULL;
    u16 header;

    if (i >= ARRAY_COUNT(sAshenHotspots))
        i = 0;
    tier = sAshenHotspots[i].tier;
    FlagSet(FLAG_DAILY_ASHEN_NODE_01 + i);
    AshenSuspicionAdd(4); // Ashen Requiem: illegal salvage goes on your HALCYON file (ashen_suspicion.c)
    roll = Random() % 10;
    header = GetCurrentMapWildMonHeaderId();
    if (header != HEADER_NONE)
        land = gWildMonHeaders[header].encounterTypes[0].landMonsInfo;
    if (roll >= 8 && land != NULL)
    {
        const struct WildPokemon *mon = &land->wildPokemon[Random() % 12];
        u32 level = mon->maxLevel + 3;
        CreateScriptedWildMon(mon->species, level > 100 ? 100 : level, sShard[tier]);
        gSpecialVar_Result = 2;
        return;
    }
    if (roll >= 5)
    {
        gSpecialVar_Result = 1;
        gSpecialVar_0x8005 = (Random() & 1) ? sStim[tier] : sTonic[tier];
        gSpecialVar_0x8006 = 1;
        return;
    }
    gSpecialVar_Result = 0;
    gSpecialVar_0x8005 = sCandy[tier];
    gSpecialVar_0x8006 = 1 + (Random() & 1);
}

// ---------------------------------------------------------------------------------------------------------------------
// GEIGER reading (shown when the counter is switched on): Manhattan distance to the nearest uncollected hidden item or
// live hotspot on this map, 0xFF for none within 8 tiles.
u32 AshenGeigerNearest(s16 px, s16 py)
{
    const struct MapEvents *ev = gMapHeader.events;
    u32 i, best = 0xFF;
    for (i = 0; i < ev->bgEventCount; i++)
    {
        const struct BgEvent *bg = &ev->bgEvents[i];
        s32 d;
        bool32 live = FALSE;
        if (bg->kind == BG_EVENT_HIDDEN_ITEM)
            live = !FlagGet(bg->bgUnion.hiddenItem.hiddenItemId + FLAG_HIDDEN_ITEMS_START);
        else
        {
            s32 h = AshenHotspotAt(bg->x, bg->y);
            live = (h >= 0 && AshenHotspotLive(h));
        }
        if (!live)
            continue;
        d = (bg->x > px ? bg->x - px : px - bg->x) + (bg->y > py ? bg->y - py : py - bg->y);
        if (d <= 8 && (u32)d < best)
            best = d;
    }
    return best;
}

// ---------------------------------------------------------------------------------------------------------------------
// DISTILLATION RIG. Recipes by tier t (Dim / Glowing / Molten Ash Candy):
//   RAD STIM   = 2 Ash Candy (t) + 1 Tamato Berry
//   RAD TONIC  = 3 Ash Candy (t) + 1 Fresh Water
//   CORE SHARD = 5 Ash Candy (t) + 1 Hard Stone
//   CATALYST   = 3 Molten Ash Candy + 1 Core Shard (any tier): a party POKeMON with a Gigantamax form gets the factor
static const struct { u8 candies; u16 other; } sRecipes[3] = {
    { 2, ITEM_TAMATO_BERRY }, { 3, ITEM_FRESH_WATER }, { 5, ITEM_HARD_STONE },
};
static const u8 *const sTierNames[3] = { COMPOUND_STRING("DIM"), COMPOUND_STRING("GLOWING"), COMPOUND_STRING("MOLTEN") };
static const u8 *const sRecipeNames[3] = { COMPOUND_STRING("RAD STIM"), COMPOUND_STRING("RAD TONIC"), COMPOUND_STRING("CORE SHARD") };

static bool32 HasAnyShard(void)
{
    return CheckBagHasItem(ITEM_DIM_CORE_SHARD, 1) || CheckBagHasItem(ITEM_GLOWING_CORE_SHARD, 1)
        || CheckBagHasItem(ITEM_MOLTEN_CORE_SHARD, 1);
}

// recipe id r = recipe * 3 + tier (0-8), 9 = catalyst. VAR_RESULT = TRUE if the bag has what it takes
static bool32 CanMake(u32 r)
{
    if (r == 9)
        return CheckBagHasItem(ITEM_MOLTEN_ASH_CANDY, 3) && HasAnyShard();
    return CheckBagHasItem(sCandy[r % 3], sRecipes[r / 3].candies) && CheckBagHasItem(sRecipes[r / 3].other, 1);
}

// pushes every recipe the bag can make onto the dynamic multichoice list (ids 0-9); VAR_RESULT = how many
static void AshenDynPush(const u8 *text, u32 id)
{
    struct ListMenuItem item;
    u8 *buffer = Alloc(StringLength(text) + 1);
    if (buffer == NULL)
        return;
    StringCopy(buffer, text);
    item.name = buffer;
    item.id = id;
    MultichoiceDynamic_PushElement(item);
}
void AshenRigPushRecipes(void)
{
    u32 r, n = 0;
    for (r = 0; r < 10; r++)
    {
        u8 *s = gStringVar4;
        if (!CanMake(r))
            continue;
        if (r == 9)
            StringCopy(s, COMPOUND_STRING("G-MAX CATALYST"));
        else
        {
            s = StringCopy(s, sRecipeNames[r / 3]);
            s = StringCopy(s, COMPOUND_STRING(" ("));
            s = StringCopy(s, sTierNames[r % 3]);
            StringCopy(s, COMPOUND_STRING(")"));
        }
        AshenDynPush(gStringVar4, r);
        n++;
    }
    gSpecialVar_Result = n;
}

// VAR_0x8004 = recipe id (0-8): takes the ingredients, gives the product in VAR_0x8005 (the script gives it)
void AshenRigMake(void)
{
    u32 r = gSpecialVar_0x8004;
    gSpecialVar_Result = FALSE;
    if (r >= 9 || !CanMake(r))
        return;
    RemoveBagItem(sCandy[r % 3], sRecipes[r / 3].candies);
    RemoveBagItem(sRecipes[r / 3].other, 1);
    gSpecialVar_0x8005 = (r / 3 == 0) ? sStim[r % 3] : (r / 3 == 1) ? sTonic[r % 3] : sShard[r % 3];
    AshenSuspicionAdd(3); // Ashen Requiem: unlicensed distilling (ashen_suspicion.c)
    gSpecialVar_Result = TRUE;
}

// VAR_0x8004 = party slot (from ChoosePartyMon). VAR_RESULT: TRUE = factor given (ingredients used),
// FALSE = no Gigantamax form or already has it
void TryInfusePartyMonGigantamax(void)
{
    struct Pokemon *mon;
    bool8 on = TRUE;
    gSpecialVar_Result = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE || !CanMake(9))
        return;
    mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    if (GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG)
     || !DoesSpeciesHaveFormChangeMethod(GetMonData(mon, MON_DATA_SPECIES), FORM_CHANGE_BATTLE_GIGANTAMAX)
     || GetMonData(mon, MON_DATA_GIGANTAMAX_FACTOR))
        return;
    SetMonData(mon, MON_DATA_GIGANTAMAX_FACTOR, &on);
    RemoveBagItem(ITEM_MOLTEN_ASH_CANDY, 3);
    if (CheckBagHasItem(ITEM_DIM_CORE_SHARD, 1))
        RemoveBagItem(ITEM_DIM_CORE_SHARD, 1);
    else if (CheckBagHasItem(ITEM_GLOWING_CORE_SHARD, 1))
        RemoveBagItem(ITEM_GLOWING_CORE_SHARD, 1);
    else
        RemoveBagItem(ITEM_MOLTEN_CORE_SHARD, 1);
    gSpecialVar_Result = TRUE;
}

// ---------------------------------------------------------------------------------------------------------------------
// Generic checks from the owner's spec. VAR_0x8004 = species.
void CheckSpeciesCaught(void)
{
    gSpecialVar_Result = GetSetPokedexFlag(SpeciesToNationalPokedexNum(gSpecialVar_0x8004), FLAG_GET_CAUGHT) ? TRUE : FALSE;
}

// the exact form, in the party or any PC box
void CheckExactSpeciesOwned(void)
{
    u32 i, j, species = gSpecialVar_0x8004;
    gSpecialVar_Result = TRUE;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES) == species && !GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_IS_EGG))
            return;
    }
    for (i = 0; i < TOTAL_BOXES_COUNT; i++)
    {
        for (j = 0; j < IN_BOX_COUNT; j++)
        {
            struct BoxPokemon *box = GetBoxedMonPtr(i, j);
            if (GetBoxMonData(box, MON_DATA_SPECIES) == species && !GetBoxMonData(box, MON_DATA_IS_EGG))
                return;
        }
    }
    gSpecialVar_Result = FALSE;
}

// The eight CINDERHALL mutant lines (the owner's gameplay-loops spec). A form shares its base's Pokedex number, so the
// caught flag can't tell a Cinderhall WEEZING from a plain one: this counts the lines of which any Cinderhall form is
// owned (party or PC, not an egg). VAR_RESULT = 0-8.
static u32 AshenMutantLineOf(u32 species)
{
    switch (species)
    {
    case SPECIES_KOFFING_CINDERHALL: case SPECIES_WEEZING_CINDERHALL: case SPECIES_WEEZING_CINDERHALL_MEGA: return 1 << 0;
    case SPECIES_GRIMER_CINDERHALL: case SPECIES_MUK_CINDERHALL: case SPECIES_MUK_CINDERHALL_GMAX: return 1 << 1;
    case SPECIES_PARAS_CINDERHALL: case SPECIES_PARASECT_CINDERHALL: case SPECIES_PARASECT_CINDERHALL_GMAX: return 1 << 2;
    case SPECIES_ROOKIDEE_CINDERHALL: case SPECIES_SKARMORY_CINDERHALL: return 1 << 3;
    case SPECIES_TANGELA_CINDERHALL: case SPECIES_TANGROWTH_CINDERHALL: case SPECIES_TANGROWTH_CINDERHALL_GMAX: return 1 << 4;
    case SPECIES_CHINCHOU_CINDERHALL: case SPECIES_LANTURN_CINDERHALL: case SPECIES_LANTURN_CINDERHALL_GMAX: return 1 << 5;
    case SPECIES_CUBONE_CINDERHALL: case SPECIES_MAROWAK_CINDERHALL: case SPECIES_MAROWAK_CINDERHALL_MEGA: return 1 << 6;
    case SPECIES_PORYGON_CINDERHALL: case SPECIES_PORYGON2_CINDERHALL: case SPECIES_PORYGON_Z_CINDERHALL: return 1 << 7;
    }
    return 0;
}

void CountCinderhallMutantsCaught(void)
{
    u32 i, j, mask = 0, n = 0;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        if (!GetMonData(mon, MON_DATA_IS_EGG))
            mask |= AshenMutantLineOf(GetMonData(mon, MON_DATA_SPECIES));
    }
    for (i = 0; i < TOTAL_BOXES_COUNT; i++)
    {
        for (j = 0; j < IN_BOX_COUNT; j++)
        {
            struct BoxPokemon *box = GetBoxedMonPtr(i, j);
            if (!GetBoxMonData(box, MON_DATA_IS_EGG))
                mask |= AshenMutantLineOf(GetBoxMonData(box, MON_DATA_SPECIES));
        }
    }
    for (i = 0; i < 8; i++)
        n += (mask >> i) & 1;
    gSpecialVar_Result = n;
}
