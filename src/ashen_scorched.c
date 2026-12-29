// Ashen Requiem: SCORCHED POKeMON. On a burn-zone map (AshenIsBurnZoneMap), about one overworld wild POKeMON in 40 is
// SCORCHED: the ash has hardened it. You can tell from afar (embers flicker off it now and then). In battle it's
// introduced as scorched, has three perfect IVs (the rest at least 15), its hidden ability when the species has one, and
// holds a Charcoal, a Dim Ash Candy, a Dim Core Shard or a Rare Candy. Whether an OWE is scorched is worked out from its
// spawn (map, spawn cell, slot, species, level), so the overworld and the battle always agree. No EWRAM data.
#include "global.h"
#include "event_object_movement.h"
#include "battle.h"
#include "fieldmap.h"
#include "pokemon.h"
#include "random.h"
#include "sprite.h"
#include "wild_encounter_ow.h"
#include "constants/abilities.h"
#include "constants/event_objects.h"
#include "constants/items.h"
#include "constants/rgb.h"

#ifndef ASHEN_SCORCHED_ONE_IN
#define ASHEN_SCORCHED_ONE_IN 40
#endif

u32 AshenLoadDecorPalette(const struct SpritePalette *palette); // ashen_field_embers.c
bool32 AshenDecorHasRoom(void); // ashen_field_embers.c
bool8 gAshenScorchedBattle;
static u32 sScorchedPid;

// the intro line asks: is the wild POKeMON in front of us the scorched one we made?
bool32 AshenIsScorchedFoe(void)
{
    return gAshenScorchedBattle && GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_PERSONALITY) == sScorchedPid;
}

bool32 AshenOweIsScorched(struct ObjectEvent *owe)
{
    u32 h;
    if (!IS_OW_MON_OBJ(owe) || !IsOverworldWildEncounter(owe, OWE_ANY) || !AshenIsBurnZoneMap())
        return FALSE;
    h = owe->initialCoords.x * 0x9E37 + owe->initialCoords.y * 0x85EB + owe->localId * 0xC2B3
      + OW_SPECIES(owe) * 0x27D5 + owe->trainerRange_berryTreeId * 0x1657 + gSaveBlock1Ptr->location.mapNum * 0x3C6F;
    h ^= h >> 13;
    h *= 0x5BD1E995;
    h ^= h >> 15;
    return (h % ASHEN_SCORCHED_ONE_IN) == 0;
}

static const u16 sScorchedItems[] = {ITEM_CHARCOAL, ITEM_DIM_ASH_CANDY, ITEM_DIM_CORE_SHARD, ITEM_RARE_CANDY};

void AshenMakeScorched(struct Pokemon *mon)
{
    u32 i, k, iv, abilityNum = 2;
    u16 item = sScorchedItems[Random() % ARRAY_COUNT(sScorchedItems)];
    u8 perfect = 0;
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);

    while (__builtin_popcount(perfect) < 3)
        perfect |= 1 << (Random() % NUM_STATS);
    for (i = 0; i < NUM_STATS; i++)
    {
        k = MON_DATA_HP_IV + i;
        iv = GetMonData(mon, k);
        if (perfect & (1 << i))
            iv = MAX_PER_STAT_IVS;
        else if (iv < 15)
            iv = 15;
        SetMonData(mon, k, &iv);
    }
    if (GetAbilityBySpecies(species, 2) != ABILITY_NONE)
        SetMonData(mon, MON_DATA_ABILITY_NUM, &abilityNum);
    SetMonData(mon, MON_DATA_HELD_ITEM, &item);
    CalculateMonStats(mon);
    sScorchedPid = GetMonData(mon, MON_DATA_PERSONALITY);
}

// ---------------------------------------------------------------------------------------------------------------------
// the overworld tell: an ember flickers off a scorched OWE every second or so (shares the shiny glint's tile shapes)
#define TAG_ASHEN_SCORCH 0x1181
#define L(c) ((c) | RGB_ALPHA)
static const u32 sScorchGfx[] = {
    0x00000000, 0x00000000, 0x00000000, 0x00010000, 0x00121000, 0x00010000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00010000, 0x00121000, 0x01232100, 0x00121000, 0x00010000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00020000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
};
static const u16 sScorchPal[16] = {RGB(0, 0, 0), L(RGB(26, 8, 2)), L(RGB(31, 18, 4)), L(RGB(31, 29, 14))};
static const struct SpriteSheet sScorchSheet = {sScorchGfx, sizeof(sScorchGfx), TAG_ASHEN_SCORCH};
static const struct SpritePalette sScorchPalette = {sScorchPal, TAG_ASHEN_SCORCH};
static const union AnimCmd sScorchAnim[] = {
    ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(2, 6), ANIMCMD_END,
};
static const union AnimCmd *const sScorchAnims[] = {sScorchAnim};
static const struct OamData sScorchOam = {
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 1,
};
static void SpriteCB_Scorch(struct Sprite *sprite)
{
    sprite->y2 -= (sprite->data[0]++ & 3) == 0;
    if (sprite->animEnded)
        DestroySprite(sprite);
}
static const struct SpriteTemplate sScorchTemplate = {
    .tileTag = TAG_ASHEN_SCORCH,
    .paletteTag = TAG_ASHEN_SCORCH,
    .oam = &sScorchOam,
    .anims = sScorchAnims,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Scorch,
};

static u8 sScorchTimer;

void AshenScorchedGlintUpdate(void)
{
    u32 i;
    if (++sScorchTimer < 16)
        return;
    sScorchTimer = 0;
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        struct ObjectEvent *obj = &gObjectEvents[i];
        struct Sprite *os;
        u8 spriteId;
        if (!obj->active || obj->invisible || obj->spriteId >= MAX_SPRITES || !AshenOweIsScorched(obj))
            continue;
        os = &gSprites[obj->spriteId];
        if (os->invisible || (Random() % 2) != 0)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_SCORCH) == 0xFFFF && LoadSpriteSheet(&sScorchSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_SCORCH) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sScorchPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_SCORCH));
        }
        if (!AshenDecorHasRoom())
            return;
        spriteId = CreateSpriteUnchecked(&sScorchTemplate, os->x + os->x2 - 8 + (s16)(Random() % 16),
                                os->y + os->y2 - 8 + (s16)(Random() % 12), 0);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
    }
}
