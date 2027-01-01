// Ashen Requiem: embers drift up out of the ground in the burn zone (AshenIsBurnZoneMap: withered or ash tint at full
// strength, outdoors). A handful at a time, anchored to the world so they scroll with the map; their colours are DNS
// lights (bit 15), so they still glow at night. Called every overworld frame from OverworldBasic (overworld.c).
#include "global.h"
#include "fieldmap.h"
#include "overworld.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"

bool32 AshenDecorHasRoom(void);
#include "constants/rgb.h"

u8 UpdateSpritePaletteWithTime(u8 paletteNum); // overworld.c

u32 AshenLoadDecorPalette(const struct SpritePalette *palette);
#define TAG_ASHEN_FIELD_EMBER 0x117B
#define MAX_FIELD_EMBERS 8

static const u32 sEmberGfx[] = {
    0x00000000, 0x00000000, 0x00003000, 0x00031300, 0x00003000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00001000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00003000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00005000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
};
#define L(c) ((c) | RGB_ALPHA)
static const u16 sEmberPal[16] = {RGB(0, 0, 0), L(RGB(31, 30, 22)), L(RGB(31, 21, 8)), L(RGB(27, 12, 4)), RGB(18, 7, 3),
                                  RGB(16, 15, 14)};
static const struct SpriteSheet sEmberSheet = {sEmberGfx, sizeof(sEmberGfx), TAG_ASHEN_FIELD_EMBER};
static const struct SpritePalette sEmberPalette = {sEmberPal, TAG_ASHEN_FIELD_EMBER};
static const struct OamData sEmberOam = {
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 1,
};
static void SpriteCB_FieldEmber(struct Sprite *sprite);
static const struct SpriteTemplate sEmberTemplate = {
    .tileTag = TAG_ASHEN_FIELD_EMBER,
    .paletteTag = TAG_ASHEN_FIELD_EMBER,
    .oam = &sEmberOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_FieldEmber,
};
#define sY     data[0] // 1/16 px, world
#define sSpeed data[1]
#define sPhase data[2]
#define sX     data[3]
#define sSway  data[4]
#define sLife  data[5]
#define sAge   data[6]

static u8 sSpawnTimer;

static void SpriteCB_FieldEmber(struct Sprite *sprite)
{
    u32 tile, t;
    sprite->sY -= sprite->sSpeed;
    sprite->sPhase = (sprite->sPhase + 2) & 0xFF;
    sprite->x = sprite->sX + Sin(sprite->sPhase, sprite->sSway);
    sprite->y = sprite->sY / 16;
    if (++sprite->sAge >= sprite->sLife)
    {
        DestroySprite(sprite);
        return;
    }
    t = (sprite->sAge * 4) / sprite->sLife;   // bright, orange, dim, ash
    tile = t == 0 ? ((sprite->sPhase & 0x10) ? 0 : 1) : t;
    sprite->oam.tileNum = sprite->sheetTileStart + tile;
}

void AshenFieldEmbersUpdate(void)
{
    u32 i, n = 0;
    u8 spriteId;
    struct Sprite *s;
    if (++sSpawnTimer < 16)
        return;
    sSpawnTimer = Random() % 8;
    if (!MapHasNaturalLight(gMapHeader.mapType) || !AshenIsBurnZoneMap())
        return;
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_FieldEmber)
            n++;
    if (n >= MAX_FIELD_EMBERS)
        return;
    if (GetSpriteTileStartByTag(TAG_ASHEN_FIELD_EMBER) == 0xFFFF && LoadSpriteSheet(&sEmberSheet) == 0)
        return;
    if (IndexOfSpritePaletteTag(TAG_ASHEN_FIELD_EMBER) == 0xFF)
    {
        if (AshenLoadDecorPalette(&sEmberPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_FIELD_EMBER));
    }
    if (!AshenDecorHasRoom())
        return;
    spriteId = CreateSpriteUnchecked(&sEmberTemplate, 0, 0, 3);
    if (spriteId == MAX_SPRITES)
        return;
    s = &gSprites[spriteId];
    s->coordOffsetEnabled = TRUE;
    s->sX = 8 + Random() % (DISPLAY_WIDTH - 16) - gSpriteCoordOffsetX;
    s->sY = (40 + Random() % (DISPLAY_HEIGHT - 40) - gSpriteCoordOffsetY) * 16;
    s->sSpeed = 4 + Random() % 8;
    s->sPhase = Random() & 0xFF;
    s->sSway = 2 + Random() % 5;
    s->sLife = 90 + Random() % 90;
    s->sAge = 0;
    SpriteCB_FieldEmber(s);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: RAIN RIPPLES. In rain, a ripple ring (the puddle-step field effect) opens now and then on a random
// water or puddle cell on screen. Called from OverworldBasic too.
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "field_effect.h"
#include "field_weather.h"
#include "metatile_behavior.h"
#include "constants/field_effects.h"
#include "constants/weather.h"

static u8 sRippleTimer;

void AshenRainRipplesUpdate(void)
{
    s16 x, y;
    u32 behavior, i, used = 0, tries;
    u8 w = gWeatherPtr->currWeather;
    if (w != WEATHER_RAIN && w != WEATHER_RAIN_THUNDERSTORM && w != WEATHER_DOWNPOUR)
        return;
    if (++sRippleTimer < (w == WEATHER_RAIN ? 6 : 3))
        return;
    sRippleTimer = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        used += gSprites[i].inUse;
    if (used > 48)
        return;
    for (tries = 0; tries < 4; tries++)
    {
        x = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - 7 + (s16)(Random() % 15);
        y = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - 4 + (s16)(Random() % 10);
        behavior = MapGridGetMetatileBehaviorAt(x, y);
        if (MetatileBehavior_IsSurfableWaterOrUnderwater(behavior) || MetatileBehavior_IsPuddle(behavior))
        {
            SetSpritePosToOffsetMapCoords(&x, &y, 8, 8 + (s16)(Random() % 6));
            gFieldEffectArguments[0] = x + (s16)(Random() % 8) - 4;
            gFieldEffectArguments[1] = y;
            gFieldEffectArguments[2] = 151;
            gFieldEffectArguments[3] = 3;
            FieldEffectStart(FLDEFF_RIPPLE);
            return;
        }
    }
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: FIREFLIES. At night (and from the evening in the hidden grottos), a few fireflies blink and wander over
// the places that stayed green: Saltgate, the Old Rail Bridge, Spire Road, the Spire, Hollow Wood, the postgame wilds and
// the grottos. Never in rain. Colours are DNS lights, so they glow. Called from OverworldBasic.
#include "rtc.h"
#include "constants/map_groups.h"

#define TAG_ASHEN_FIREFLY 0x117D
#define MAX_FIREFLIES 7

static const u32 sFireflyGfx[] = {
    // bright (core + halo), dim, off
    0x00000000, 0x00000000, 0x00002000, 0x00021200, 0x00002000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00003000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
};
static const u16 sFireflyPal[16] = {RGB(0, 0, 0), L(RGB(30, 31, 20)), L(RGB(19, 27, 8)), L(RGB(14, 20, 6))};
static const struct SpriteSheet sFireflySheet = {sFireflyGfx, sizeof(sFireflyGfx), TAG_ASHEN_FIREFLY};
static const struct SpritePalette sFireflyPalette = {sFireflyPal, TAG_ASHEN_FIREFLY};
static void SpriteCB_Firefly(struct Sprite *sprite);
static const struct SpriteTemplate sFireflyTemplate = {
    .tileTag = TAG_ASHEN_FIREFLY,
    .paletteTag = TAG_ASHEN_FIREFLY,
    .oam = &sEmberOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Firefly,
};
#define fX     data[0] // 1/16 px, world
#define fY     data[1]
#define fDX    data[2]
#define fDY    data[3]
#define fBlink data[4]
#define fLife  data[5]
#define fAge   data[6]

static u8 sFireflyTimer;

static void SpriteCB_Firefly(struct Sprite *sprite)
{
    u32 tile, b;
    if ((Random() & 31) == 0)
    {
        sprite->fDX = (s16)(Random() % 13) - 6;
        sprite->fDY = (s16)(Random() % 9) - 4;
    }
    sprite->fX += sprite->fDX;
    sprite->fY += sprite->fDY;
    sprite->x = sprite->fX / 16;
    sprite->y = sprite->fY / 16;
    if (++sprite->fAge >= sprite->fLife)
    {
        DestroySprite(sprite);
        return;
    }
    // a slow pulse: glow ~40 frames, dim, then dark ~30 frames; fades in and out at the ends of its life
    b = (sprite->fAge + sprite->fBlink) % 96;
    if (sprite->fAge < 12 || sprite->fLife - sprite->fAge < 12)
        tile = 1;
    else
        tile = b < 40 ? 0 : (b < 56 ? 1 : (b < 64 ? 2 : (b < 88 ? 2 : 1)));
    sprite->oam.tileNum = sprite->sheetTileStart + tile;
}

static bool32 AshenFireflyMap(void)
{
    u32 tod;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS) || !MapHasNaturalLight(gMapHeader.mapType))
        return FALSE;
    tod = GetTimeOfDay();
    switch (gSaveBlock1Ptr->location.mapNum)
    {
    case MAP_NUM(MAP_GROTTO_WITHERED_WALK):
    case MAP_NUM(MAP_GROTTO_HOLLOW_WOOD):
    case MAP_NUM(MAP_GROTTO_SPIRE_ROAD):
    case MAP_NUM(MAP_GROTTO_FLOODGATE_ROAD):
    case MAP_NUM(MAP_GROTTO_HOLLOW_ROAD):
    case MAP_NUM(MAP_GROTTO_PYLON_WALK):
    case MAP_NUM(MAP_GROTTO_OLD_RAIL_BRIDGE):
    case MAP_NUM(MAP_GROTTO_GLASSFIELDS):
    case MAP_NUM(MAP_GROTTO_OLD_HIGHWAY):
        return tod == TIME_EVENING || tod == TIME_NIGHT;
    case MAP_NUM(MAP_SALTGATE_DOCKS):
    case MAP_NUM(MAP_OLD_RAIL_BRIDGE):
    case MAP_NUM(MAP_SPIRE_ROAD):
    case MAP_NUM(MAP_HALCYON_SPIRE):
    case MAP_NUM(MAP_HOLLOW_WOOD):
    case MAP_NUM(MAP_NORTH_REACH):
    case MAP_NUM(MAP_MIREWOOD):
    case MAP_NUM(MAP_SPILLWAY):
    case MAP_NUM(MAP_HALCYON_NORTH_STRAND):
        return tod == TIME_NIGHT;
    }
    return FALSE;
}

void AshenFirefliesUpdate(void)
{
    u32 i, n = 0;
    u8 spriteId, w;
    struct Sprite *s;
    if (++sFireflyTimer < 24)
        return;
    sFireflyTimer = Random() % 16;
    w = gWeatherPtr->currWeather;
    if (w == WEATHER_RAIN || w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR || !AshenFireflyMap())
        return;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Firefly)
            n++;
    }
    if (n >= MAX_FIREFLIES)
        return;
    if (GetSpriteTileStartByTag(TAG_ASHEN_FIREFLY) == 0xFFFF && LoadSpriteSheet(&sFireflySheet) == 0)
        return;
    if (IndexOfSpritePaletteTag(TAG_ASHEN_FIREFLY) == 0xFF)
    {
        if (AshenLoadDecorPalette(&sFireflyPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_FIREFLY));
    }
    if (!AshenDecorHasRoom())
        return;
    spriteId = CreateSpriteUnchecked(&sFireflyTemplate, 0, 0, 3);
    if (spriteId == MAX_SPRITES)
        return;
    s = &gSprites[spriteId];
    s->coordOffsetEnabled = TRUE;
    s->fX = (8 + Random() % (DISPLAY_WIDTH - 16) - gSpriteCoordOffsetX) * 16;
    s->fY = (16 + Random() % (DISPLAY_HEIGHT - 32) - gSpriteCoordOffsetY) * 16;
    s->fDX = (s16)(Random() % 13) - 6;
    s->fDY = (s16)(Random() % 9) - 4;
    s->fBlink = Random() % 96;
    s->fLife = 240 + Random() % 240;
    s->fAge = 0;
    SpriteCB_Firefly(s);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: SHINY GLINT. A shiny POKeMON walking about in the overworld (OBJ_EVENT_MON_SHINY) catches the light
// every second or so: a small four-point star twinkles somewhere on it. Called from OverworldBasic.
#include "constants/event_objects.h"
#define TAG_ASHEN_GLINT 0x117E

static const u32 sGlintGfx[] = {
    // small, big, cross
    0x00000000, 0x00000000, 0x00000000, 0x00010000, 0x00121000, 0x00010000, 0x00000000, 0x00000000,
    0x00000000, 0x00010000, 0x00020000, 0x01232100, 0x00020000, 0x00010000, 0x00000000, 0x00000000,
    0x00010000, 0x00020000, 0x00030000, 0x12333210, 0x00030000, 0x00020000, 0x00010000, 0x00000000,
};
static const u16 sGlintPal[16] = {RGB(0, 0, 0), L(RGB(24, 26, 31)), L(RGB(30, 30, 31)), L(RGB(31, 31, 26))};
static const struct SpriteSheet sGlintSheet = {sGlintGfx, sizeof(sGlintGfx), TAG_ASHEN_GLINT};
static const struct SpritePalette sGlintPalette = {sGlintPal, TAG_ASHEN_GLINT};
static const union AnimCmd sGlintAnim[] = {
    ANIMCMD_FRAME(0, 4), ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(2, 6), ANIMCMD_FRAME(1, 4), ANIMCMD_FRAME(0, 4), ANIMCMD_END,
};
static const union AnimCmd *const sGlintAnims[] = {sGlintAnim};
static const struct OamData sGlintOam = {
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 1,
};
static void SpriteCB_Glint(struct Sprite *sprite)
{
    if (sprite->animEnded)
        DestroySprite(sprite);
}
static const struct SpriteTemplate sGlintTemplate = {
    .tileTag = TAG_ASHEN_GLINT,
    .paletteTag = TAG_ASHEN_GLINT,
    .oam = &sGlintOam,
    .anims = sGlintAnims,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Glint,
};

static u8 sGlintTimer;

void AshenShinyGlintUpdate(void)
{
    u32 i;
    if (++sGlintTimer < 20)
        return;
    sGlintTimer = 0;
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        struct ObjectEvent *obj = &gObjectEvents[i];
        struct Sprite *os;
        u8 spriteId;
        if (!obj->active || obj->invisible || (obj->graphicsId & (OBJ_EVENT_MON | OBJ_EVENT_MON_SHINY)) != (OBJ_EVENT_MON | OBJ_EVENT_MON_SHINY))
            continue;
        if (obj->spriteId >= MAX_SPRITES || (Random() % 3) != 0)
            continue;
        os = &gSprites[obj->spriteId];
        if (os->invisible)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_GLINT) == 0xFFFF && LoadSpriteSheet(&sGlintSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_GLINT) == 0xFF && AshenLoadDecorPalette(&sGlintPalette) == 0xFF)
            return;
        if (!AshenDecorHasRoom())
            return;
        spriteId = CreateSpriteUnchecked(&sGlintTemplate, os->x + os->x2 - 8 + (s16)(Random() % 16),
                                os->y + os->y2 - 12 + (s16)(Random() % 14), 0);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
    }
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: the GEIGER COUNTER is a toggle (bag / SELECT, like the EXP. SHARE; VAR_ASHEN_TOGGLES bit 0). While it's
// on, every hidden item still in the ground near the player shows as a small radiation badge that twinkles now and then.
// Called from OverworldBasic.
#include "event_data.h"
#include "item.h"
#include "constants/items.h"
#include "constants/event_bg.h"
#include "constants/flags.h"
#include "constants/vars.h"

#define TAG_ASHEN_GEIGER 0x117F
#define MAX_GEIGER_MARKS 10

static const u32 sGeigerGfx[] = {
    0x00000000, 0x11100000, 0x55511000, 0x25551100, 0x22555100, 0x22251510, 0x22211510, 0x12111110,
    0x00000000, 0x00000111, 0x00011221, 0x00112111, 0x00121111, 0x01221111, 0x01222112, 0x01222221,
    0x12111110, 0x22211210, 0x22221210, 0x22222100, 0x22221100, 0x22211000, 0x11100000, 0x00000000,
    0x01222221, 0x01222112, 0x01221111, 0x00121111, 0x00112111, 0x00011221, 0x00000111, 0x00000000,
    0x00000000, 0x11100000, 0x55511000, 0x25551100, 0x22555100, 0x22251510, 0x22211510, 0x12111110,
    0x00000000, 0x00060111, 0x00041221, 0x06444611, 0x00141111, 0x01261111, 0x01222112, 0x01222221,
    0x12111110, 0x22211210, 0x22221210, 0x22222100, 0x22221100, 0x22211000, 0x11100000, 0x00000000,
    0x01222221, 0x01222112, 0x01221111, 0x00121111, 0x00112111, 0x00011221, 0x00000111, 0x00000000,
    0x00000000, 0x11100000, 0x55511000, 0x25551100, 0x22555100, 0x22251510, 0x22211510, 0x12111110,
    0x00060000, 0x00040111, 0x00041221, 0x64444461, 0x00141111, 0x01241111, 0x01262112, 0x01222221,
    0x12111110, 0x22211210, 0x22221210, 0x22222100, 0x22221100, 0x22211000, 0x11100000, 0x00000000,
    0x01222221, 0x01222112, 0x01221111, 0x00121111, 0x00112111, 0x00011221, 0x00000111, 0x00000000,
    0x00000000, 0x11100000, 0x55511000, 0x25551100, 0x22555100, 0x22251510, 0x22211510, 0x12111110,
    0x00000000, 0x00000111, 0x00011221, 0x00112111, 0x00121111, 0x01221111, 0x01222112, 0x01222221,
    0x12111110, 0x22261210, 0x22241210, 0x26444600, 0x22241100, 0x22261000, 0x11100000, 0x00000000,
    0x01222221, 0x01222112, 0x01221111, 0x00121111, 0x00112111, 0x00011221, 0x00000111, 0x00000000,
};

static const u16 sGeigerPal[16] = {RGB(0, 0, 0), RGB(6, 6, 4), L(RGB(31, 26, 4)), RGB(20, 16, 2), L(RGB(31, 31, 27)),
                                   L(RGB(31, 31, 17)), L(RGB(31, 29, 18))};
static const struct SpriteSheet sGeigerSheet = {sGeigerGfx, sizeof(sGeigerGfx), TAG_ASHEN_GEIGER};
static const struct SpritePalette sGeigerPalette = {sGeigerPal, TAG_ASHEN_GEIGER};
static const struct OamData sGeigerOam = {
    .shape = SPRITE_SHAPE(16x16),
    .size = SPRITE_SIZE(16x16),
    .priority = 2,
};
static const union AnimCmd sGeigerAnim[] = {
    ANIMCMD_FRAME(0, 60), ANIMCMD_FRAME(4, 4), ANIMCMD_FRAME(8, 6), ANIMCMD_FRAME(4, 4),
    ANIMCMD_FRAME(0, 45), ANIMCMD_FRAME(12, 5), ANIMCMD_JUMP(0),
};
static const union AnimCmd *const sGeigerAnims[] = {sGeigerAnim};
static void SpriteCB_GeigerMark(struct Sprite *sprite);
static const struct SpriteTemplate sGeigerTemplate = {
    .tileTag = TAG_ASHEN_GEIGER,
    .paletteTag = TAG_ASHEN_GEIGER,
    .oam = &sGeigerOam,
    .anims = sGeigerAnims,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_GeigerMark,
};
#define gEvent  data[0]
#define gMapNum data[1]
#define gMapGrp data[2]
#define gCellX  data[3]
#define gCellY  data[4]

bool32 AshenGeigerOn(void)
{
    return (VarGet(VAR_ASHEN_TOGGLES) & 1) && CheckBagHasItem(ITEM_DOWSING_MACHINE, 1);
}

s32 AshenHotspotAt(s16 x, s16 y);
bool32 AshenHotspotLive(u32 i);
static bool32 GeigerEventLive(u32 i)
{
    const struct MapEvents *ev = gMapHeader.events;
    s32 h;
    if (i >= ev->bgEventCount)
        return FALSE;
    if (ev->bgEvents[i].kind == BG_EVENT_HIDDEN_ITEM)
        return !FlagGet(ev->bgEvents[i].bgUnion.hiddenItem.hiddenItemId + FLAG_HIDDEN_ITEMS_START);
    h = AshenHotspotAt(ev->bgEvents[i].x, ev->bgEvents[i].y);   // Ashen Requiem: Geiger hotspots (ashen_hotspots.c)
    return h >= 0 && AshenHotspotLive(h);
}

static void SpriteCB_GeigerMark(struct Sprite *sprite)
{
    s16 px, py;
    if (!AshenGeigerOn() || sprite->gMapNum != gSaveBlock1Ptr->location.mapNum
     || sprite->gMapGrp != gSaveBlock1Ptr->location.mapGroup || !GeigerEventLive(sprite->gEvent))
    {
        DestroySprite(sprite);
        return;
    }
    PlayerGetDestCoords(&px, &py);
    if (sprite->gCellX - px > 9 || px - sprite->gCellX > 9 || sprite->gCellY - py > 7 || py - sprite->gCellY > 7)
        DestroySprite(sprite);
}

static u8 sGeigerTimer;

void AshenGeigerUpdate(void)
{
    const struct MapEvents *ev;
    s16 px, py, x, y;
    u32 i, j, n = 0;
    u8 spriteId;
    if (++sGeigerTimer < 8)
        return;
    sGeigerTimer = 0;
    if (!AshenGeigerOn())
        return;
    for (j = 0; j < MAX_SPRITES; j++)
    {
        if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_GeigerMark)
            n++;
    }
    if (n >= MAX_GEIGER_MARKS)
        return;
    ev = gMapHeader.events;
    PlayerGetDestCoords(&px, &py);
    for (i = 0; i < ev->bgEventCount && n < MAX_GEIGER_MARKS; i++)
    {
        if (!GeigerEventLive(i))
            continue;
        x = ev->bgEvents[i].x + MAP_OFFSET;
        y = ev->bgEvents[i].y + MAP_OFFSET;
        if (x - px > 8 || px - x > 8 || y - py > 6 || py - y > 6)
            continue;
        for (j = 0; j < MAX_SPRITES; j++)
        {
            if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_GeigerMark && gSprites[j].gEvent == (s16)i)
                break;
        }
        if (j < MAX_SPRITES)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_GEIGER) == 0xFFFF && LoadSpriteSheet(&sGeigerSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_GEIGER) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sGeigerPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_GEIGER));
        }
        {
            s16 sx = x, sy = y;
            SetSpritePosToOffsetMapCoords(&sx, &sy, 8, 8);
            if (!AshenDecorHasRoom())
                return;
            spriteId = CreateSpriteUnchecked(&sGeigerTemplate, sx, sy, 0xFE);
        }
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].gEvent = i;
        gSprites[spriteId].gMapNum = gSaveBlock1Ptr->location.mapNum;
        gSprites[spriteId].gMapGrp = gSaveBlock1Ptr->location.mapGroup;
        gSprites[spriteId].gCellX = x;
        gSprites[spriteId].gCellY = y;
        StartSpriteAnimIfDifferent(&gSprites[spriteId], 0);
        gSprites[spriteId].animCmdIndex = (i * 3) % 5;   // not all in step
        n++;
    }
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: MOONLIGHT ON THE WATER. At night, on outdoor water near the player, short glints of moonlight flare and
// fade (a thin bright dash that widens, then dims). Not in rain or fog. DNS light colours, so they stay bright at night.
// Called from OverworldBasic.
#define TAG_ASHEN_MOONGLINT 0x1180
#define MAX_MOONGLINTS 6

static const u32 sMoonGlintGfx[] = {
    // 0 a dot, 1 a short dash, 2 a long dash with a bright core
    0x00000000, 0x00000000, 0x00000000, 0x00020000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00222000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x03221230, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
};
static const u16 sMoonGlintPal[16] = {RGB(0, 0, 0), L(RGB(31, 31, 31)), L(RGB(24, 28, 31)), L(RGB(16, 21, 27))};
static const struct SpriteSheet sMoonGlintSheet = {sMoonGlintGfx, sizeof(sMoonGlintGfx), TAG_ASHEN_MOONGLINT};
static const struct SpritePalette sMoonGlintPalette = {sMoonGlintPal, TAG_ASHEN_MOONGLINT};
static void SpriteCB_MoonGlint(struct Sprite *sprite);
static const struct SpriteTemplate sMoonGlintTemplate = {
    .tileTag = TAG_ASHEN_MOONGLINT,
    .paletteTag = TAG_ASHEN_MOONGLINT,
    .oam = &sEmberOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_MoonGlint,
};
#define mAge  data[0]
#define mLife data[1]

static u8 sMoonGlintTimer;

static void SpriteCB_MoonGlint(struct Sprite *sprite)
{
    u32 t, tile;
    if (++sprite->mAge >= sprite->mLife)
    {
        DestroySprite(sprite);
        return;
    }
    t = sprite->mAge * 8 / sprite->mLife;   // 0-7
    tile = (t == 0 || t == 7) ? 0 : ((t == 1 || t == 6) ? 1 : 2);
    sprite->oam.tileNum = sprite->sheetTileStart + tile;
}

void AshenMoonGlintsUpdate(void)
{
    u32 i, n = 0, tries;
    s16 x, y;
    u8 spriteId, w;
    struct Sprite *s;
    if (++sMoonGlintTimer < 10)
        return;
    sMoonGlintTimer = Random() % 6;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS) || !MapHasNaturalLight(gMapHeader.mapType)
     || GetTimeOfDay() != TIME_NIGHT)
        return;
    w = gWeatherPtr->currWeather;
    if (w == WEATHER_RAIN || w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR
     || w == WEATHER_FOG_HORIZONTAL || w == WEATHER_FOG_DIAGONAL || w == WEATHER_UNDERWATER_BUBBLES)
        return;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse)
        {
            n += 0x100;
            if (gSprites[i].callback == SpriteCB_MoonGlint)
                n++;
        }
    }
    if ((n & 0xFF) >= MAX_MOONGLINTS || (n >> 8) > 48)
        return;
    for (tries = 0; tries < 4; tries++)
    {
        x = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - 7 + (s16)(Random() % 15);
        y = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - 5 + (s16)(Random() % 11);
        if (MetatileBehavior_IsSurfableWaterOrUnderwater(MapGridGetMetatileBehaviorAt(x, y)))
            break;
    }
    if (tries == 4)
        return;
    if (GetSpriteTileStartByTag(TAG_ASHEN_MOONGLINT) == 0xFFFF && LoadSpriteSheet(&sMoonGlintSheet) == 0)
        return;
    if (IndexOfSpritePaletteTag(TAG_ASHEN_MOONGLINT) == 0xFF)
    {
        if (AshenLoadDecorPalette(&sMoonGlintPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_MOONGLINT));
    }
    SetSpritePosToOffsetMapCoords(&x, &y, 8, 8);
    spriteId = CreateSpriteUnchecked(&sMoonGlintTemplate, x + (s16)(Random() % 10) - 5, y + (s16)(Random() % 10) - 5, 4);
    if (spriteId == MAX_SPRITES)
        return;
    s = &gSprites[spriteId];
    s->coordOffsetEnabled = TRUE;
    s->mAge = 0;
    s->mLife = 36 + Random() % 30;
    SpriteCB_MoonGlint(s);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: CHIMNEY SMOKE. Lived-in houses puff grey smoke from their roofs; shut houses light their fires as the city
// recovers (src/data/ashen_chimneys.h by tools/ashen/gen_chimneys.py: minStory 0 / 23 / 39). Puffs grow, drift up and away
// with the wind and fade. Called from OverworldBasic.
struct AshenChimney { u8 mapNum, x, y, minStory; };
#include "data/ashen_chimneys.h"

#define TAG_ASHEN_SMOKE 0x1182
#define MAX_SMOKE 14

static const u32 sSmokeGfx[] = {
    // 16x16 frames (4 tiles each): wisp, small puff, big puff, thinning puff
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x21000000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000012,
    0x32000000, 0x32000000, 0x21000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000023, 0x00000023, 0x00000012, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x10000000, 0x21100000, 0x32100000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000001, 0x00000112, 0x00000123,
    0x33210000, 0x33210000, 0x32100000, 0x21100000, 0x10000000, 0x00000000, 0x00000000, 0x00000000,
    0x00001233, 0x00001233, 0x00000123, 0x00000112, 0x00000001, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x11100000, 0x22110000, 0x22211000, 0x33221000,
    0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000111, 0x00001122, 0x00011222, 0x00012233,
    0x33221000, 0x33221000, 0x33221000, 0x22211000, 0x22110000, 0x11100000, 0x00000000, 0x00000000,
    0x00012233, 0x00012233, 0x00012233, 0x00011222, 0x00001122, 0x00000111, 0x00000000, 0x00000000,
    0x00000000, 0x00000000, 0x01000000, 0x10100000, 0x01010000, 0x10101000, 0x02010100, 0x20201010,
    0x00000000, 0x00000000, 0x00000001, 0x00001010, 0x00010101, 0x00101010, 0x00010102, 0x00101020,
    0x02010100, 0x20201010, 0x02010100, 0x20101000, 0x01010100, 0x10101000, 0x01010000, 0x10000000,
    0x01010202, 0x00101020, 0x01010202, 0x00101020, 0x00010101, 0x00001010, 0x00000101, 0x00000010,
};
static const u16 sSmokePal[16] = {RGB(0, 0, 0), RGB(15, 14, 14), RGB(20, 19, 18), RGB(25, 24, 23)};
static const struct SpriteSheet sSmokeSheet = {sSmokeGfx, sizeof(sSmokeGfx), TAG_ASHEN_SMOKE};
static const struct SpritePalette sSmokePalette = {sSmokePal, TAG_ASHEN_SMOKE};
static const struct OamData sSmokeOam = {
    .shape = SPRITE_SHAPE(16x16),
    .size = SPRITE_SIZE(16x16),
    .priority = 1,
};
static void SpriteCB_Smoke(struct Sprite *sprite);
static const struct SpriteTemplate sSmokeTemplate = {
    .tileTag = TAG_ASHEN_SMOKE,
    .paletteTag = TAG_ASHEN_SMOKE,
    .oam = &sSmokeOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Smoke,
};
#define kAge  data[0]
#define kLife data[1]
#define kFX   data[2] // 1/16 px offsets
#define kFY   data[3]

static u8 sSmokeTimer;

static void SpriteCB_Smoke(struct Sprite *sprite)
{
    u32 t;
    if (++sprite->kAge >= sprite->kLife)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->kFY -= 6;
    sprite->kFX += 3 + (sprite->kAge > 30 ? 2 : 0);
    sprite->x2 = sprite->kFX / 16;
    sprite->y2 = sprite->kFY / 16;
    t = sprite->kAge * 4 / sprite->kLife;
    sprite->oam.tileNum = sprite->sheetTileStart + t * 4;
}

void AshenChimneySmokeUpdate(void)
{
    u32 i, n = 0, used = 0, story;
    s16 px, py;
    if (++sSmokeTimer < 20)
        return;
    sSmokeTimer = 0;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS) || !MapHasNaturalLight(gMapHeader.mapType))
        return;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse)
        {
            used++;
            if (gSprites[i].callback == SpriteCB_Smoke)
                n++;
        }
    }
    if (n >= MAX_SMOKE || used > 46)
        return;
    story = VarGet(VAR_ASHEN_STORY);
    px = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - MAP_OFFSET;
    py = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - MAP_OFFSET;
    for (i = 0; i < ARRAY_COUNT(sAshenChimneys) && n < MAX_SMOKE; i++)
    {
        const struct AshenChimney *c = &sAshenChimneys[i];
        s16 x, y;
        u8 spriteId;
        if (c->mapNum != gSaveBlock1Ptr->location.mapNum || story < c->minStory)
            continue;
        if (c->x < px - 9 || c->x > px + 9 || c->y < py - 7 || c->y > py + 6)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_SMOKE) == 0xFFFF && LoadSpriteSheet(&sSmokeSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_SMOKE) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sSmokePalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_SMOKE));
        }
        x = c->x + MAP_OFFSET;
        y = c->y + MAP_OFFSET;
        SetSpritePosToOffsetMapCoords(&x, &y, 4 + (Random() % 3), 0);
        spriteId = CreateSpriteUnchecked(&sSmokeTemplate, x, y, 2);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].kLife = 60 + Random() % 30;
        n++;
    }
}

// THE GLASSFIELDS DUST STORMS: VAR_RESULT = TRUE when a dust storm blows this hour (daytime only, about one hour in three)
void AshenDustStormNow(void)
{
    u32 h;
    RtcCalcLocalTime();
    h = (u32)(gLocalTime.days * 24 + gLocalTime.hours) * 2654435761u;
    gSpecialVar_Result = GetTimeOfDay() == TIME_DAY && ((h >> 28) % 3) == 0;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: the decor sprites above (embers, fireflies, glints, moonlight, smoke, scorch embers) never crowd the game
// out of sprite slots: CreateSprite asserts when they run out (weather, field effects and battles use it). Spawners use
// CreateSpriteUnchecked and spawn only with room to spare; here, every frame, when more than 50 slots are used, decor
// sprites go first. Called from OverworldBasic before the spawners.
static bool32 IsDecorTag(u16 tag)
{
    return tag >= 0x117B && tag <= 0x1185 && tag != 0x117F; // 0x117F = the Geiger marks, which mean something (and 0x1186, the quest marks)
}

void AshenDecorSpriteBudget(void)
{
    u32 i, used = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        used += gSprites[i].inUse;
    for (i = 0; i < MAX_SPRITES && used > 50; i++)
    {
        struct Sprite *sp = &gSprites[i];
        if (sp->inUse && sp->template != NULL && IsDecorTag(sp->template->tileTag))
        {
            DestroySprite(sp);
            used--;
        }
    }
}

// Every decor sprite goes (CreateSprite calls this when the slots have run out).
void AshenFreeDecorSprites(void)
{
    u32 i;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        struct Sprite *sp = &gSprites[i];
        if (sp->inUse && sp->template != NULL && IsDecorTag(sp->template->tileTag))
            DestroySprite(sp);
    }
}

// Ashen Requiem: decor sprites never take the last object palette slots. On a busy night map (follower, wild POKeMON,
// townsfolk, embers, moon glints, trainer pips...) all 16 slots filled up, and the next palette the game itself needed
// (a trainer walking up, the follower coming back, a person stepping into view) failed to load: the sprite then drew
// with slot 15's colours (black, washed out, or another sprite's). Decor palettes load only with 3 slots free, and
// LoadSpritePalette (sprite.c) frees them, least important first, when the game needs a slot.
static const u16 sAshenDecorPalTags[] = {
    0x1180, 0x117D, 0x1183, 0x1184, 0x1182, 0x117B, 0x1181, 0x117E, 0x1185, // glints, fireflies, leaves, shimmer, smoke, embers, scorch, shiny, neon
    0x1188, 0x1189, 0x1186, 0x117F,                                         // uncaught marks, trainer pips, quest marks, Geiger
};

bool32 AshenFreeDecorPalette(void)
{
    u32 k, i, idx;
    for (k = 0; k < ARRAY_COUNT(sAshenDecorPalTags); k++)
    {
        u16 tag = sAshenDecorPalTags[k];
        idx = IndexOfSpritePaletteTag(tag);
        if (idx == 0xFF)
            continue;
        for (i = 0; i < MAX_SPRITES; i++)
        {
            struct Sprite *sp = &gSprites[i];
            if (sp->inUse && sp->template != NULL && sp->template->paletteTag == tag && sp->oam.paletteNum == idx)
                DestroySprite(sp);
        }
        FreeSpritePaletteByTag(tag);
        return TRUE;
    }
    return FALSE;
}

u32 AshenLoadDecorPalette(const struct SpritePalette *palette)
{
    u32 i, freeSlots = 0;
    u32 idx = IndexOfSpritePaletteTag(palette->tag);
    if (idx != 0xFF)
        return idx;
    for (i = 0; i < 16; i++)
        freeSlots += GetSpritePaletteTagByPaletteNum(i) == TAG_NONE;
    if (freeSlots < 3)
        return 0xFF;
    return LoadSpritePalette(palette);
}

bool32 AshenDecorHasRoom(void)
{
    u32 i, used = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        used += gSprites[i].inUse;
    return used <= 46;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: FALLING LEAVES. By day (morning and afternoon), out of rain, leaves drift down and spin on the places that
// stayed green: Spire Road, Hollow Wood, the Old Rail Bridge, North Reach, Mirewood, the Spillway, the North Strand. Some
// are green, some turned brown. Called from OverworldBasic.
#define TAG_ASHEN_LEAF 0x1183
#define MAX_LEAVES 7

static const u32 sLeafGfx[] = {
    // green: flat, edge-on, flat (other way), end-on; then the same in brown
    0x00000000, 0x00011000, 0x00132100, 0x00133210, 0x00013310, 0x00001100, 0x00000010, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x01122110, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00011000, 0x00123100, 0x01233100, 0x01331000, 0x00110000, 0x01000000, 0x00000000,
    0x00001000, 0x00002000, 0x00003000, 0x00002000, 0x00001000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00044000, 0x00465400, 0x00466540, 0x00046640, 0x00004400, 0x00000040, 0x00000000,
    0x00000000, 0x00000000, 0x00000000, 0x04455440, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x00000000, 0x00044000, 0x00456400, 0x04566400, 0x04664000, 0x00440000, 0x04000000, 0x00000000,
    0x00004000, 0x00005000, 0x00006000, 0x00005000, 0x00004000, 0x00000000, 0x00000000, 0x00000000,
};
static const u16 sLeafPal[16] = {RGB(0, 0, 0), RGB(6, 12, 4), RGB(11, 20, 6), RGB(17, 26, 9),
                                 RGB(12, 7, 3), RGB(21, 13, 5), RGB(27, 19, 8)};
static const struct SpriteSheet sLeafSheet = {sLeafGfx, sizeof(sLeafGfx), TAG_ASHEN_LEAF};
static const struct SpritePalette sLeafPalette = {sLeafPal, TAG_ASHEN_LEAF};
static void SpriteCB_Leaf(struct Sprite *sprite);
static const struct SpriteTemplate sLeafTemplate = {
    .tileTag = TAG_ASHEN_LEAF,
    .paletteTag = TAG_ASHEN_LEAF,
    .oam = &sEmberOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Leaf,
};
#define lX     data[0] // 1/16 px, world
#define lY     data[1]
#define lPhase data[2]
#define lSway  data[3]
#define lLife  data[4]
#define lAge   data[5]
#define lSet   data[6] // 0 green, 4 brown
#define lFall  data[7]

static u8 sLeafTimer;

static void SpriteCB_Leaf(struct Sprite *sprite)
{
    if (++sprite->lAge >= sprite->lLife)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->lPhase = (sprite->lPhase + 3) & 0xFF;
    sprite->lY += sprite->lFall;
    sprite->lX += 4;   // a light wind from the west
    sprite->x = sprite->lX / 16 + Sin(sprite->lPhase, sprite->lSway);
    sprite->y = sprite->lY / 16;
    sprite->oam.tileNum = sprite->sheetTileStart + sprite->lSet + ((sprite->lAge / 8) & 3);
}

static bool32 AshenLeafMap(void)
{
    u32 tod;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS) || !MapHasNaturalLight(gMapHeader.mapType))
        return FALSE;
    tod = GetTimeOfDay();
    if (tod != TIME_MORNING && tod != TIME_DAY)
        return FALSE;
    switch (gSaveBlock1Ptr->location.mapNum)
    {
    case MAP_NUM(MAP_SPIRE_ROAD):
    case MAP_NUM(MAP_HOLLOW_WOOD):
    case MAP_NUM(MAP_OLD_RAIL_BRIDGE):
    case MAP_NUM(MAP_NORTH_REACH):
    case MAP_NUM(MAP_MIREWOOD):
    case MAP_NUM(MAP_SPILLWAY):
    case MAP_NUM(MAP_HALCYON_NORTH_STRAND):
        return TRUE;
    }
    return FALSE;
}

void AshenLeavesUpdate(void)
{
    u32 i, n = 0;
    u8 spriteId, w;
    struct Sprite *s;
    if (++sLeafTimer < 18)
        return;
    sLeafTimer = Random() % 12;
    w = gWeatherPtr->currWeather;
    if (w == WEATHER_RAIN || w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR || !AshenLeafMap())
        return;
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Leaf)
            n++;
    if (n >= MAX_LEAVES)
        return;
    if (GetSpriteTileStartByTag(TAG_ASHEN_LEAF) == 0xFFFF && LoadSpriteSheet(&sLeafSheet) == 0)
        return;
    if (IndexOfSpritePaletteTag(TAG_ASHEN_LEAF) == 0xFF)
    {
        if (AshenLoadDecorPalette(&sLeafPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_LEAF));
    }
    if (!AshenDecorHasRoom())
        return;
    spriteId = CreateSpriteUnchecked(&sLeafTemplate, 0, 0, 3);
    if (spriteId == MAX_SPRITES)
        return;
    s = &gSprites[spriteId];
    s->coordOffsetEnabled = TRUE;
    s->lX = (Random() % (DISPLAY_WIDTH - 16) - 24 - gSpriteCoordOffsetX) * 16;
    s->lY = (-8 + (s16)(Random() % 72) - gSpriteCoordOffsetY) * 16;
    s->lPhase = Random() & 0xFF;
    s->lSway = 4 + Random() % 7;
    s->lFall = 6 + Random() % 6;
    s->lLife = 150 + Random() % 90;
    s->lSet = (Random() % 3) == 0 ? 4 : 0;
    s->lAge = 0;
    SpriteCB_Leaf(s);
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: HEAT SHIMMER. Thin wavering heat lines rise off the Kiln's foundry roof, its slag yard and its hot spring,
// off the Core's molten heart and the Furnace Tunnels' lava channel. Called from OverworldBasic.
#define TAG_ASHEN_SHIMMER 0x1184
#define MAX_SHIMMER 8

struct AshenHeatRect { u16 mapNum; u8 x0, y0, x1, y1; };
static const struct AshenHeatRect sAshenHeat[] = {
    {MAP_NUM(MAP_THE_KILN), 3, 6, 8, 9},        // Bram's foundry
    {MAP_NUM(MAP_THE_KILN), 2, 14, 11, 21},     // the slag yard
    {MAP_NUM(MAP_THE_KILN), 22, 3, 27, 7},      // the hot spring
    {MAP_NUM(MAP_THE_CORE), 15, 0, 24, 7},      // the molten core
    {MAP_NUM(MAP_FURNACE_TUNNELS), 10, 10, 25, 12},
};

static const u32 sShimmerGfx[] = {
    // 8x16, four phases of one wavering line (top tile, bottom tile)
    0x00030000, 0x00030000, 0x00300000, 0x00200000, 0x00000000, 0x00100000, 0x00100000, 0x00010000,
    0x00010000, 0x00000000, 0x00000100, 0x00000200, 0x00000200, 0x00000300, 0x00000000, 0x00003000,
    0x00300000, 0x00300000, 0x00300000, 0x00020000, 0x00000000, 0x00001000, 0x00000100, 0x00000100,
    0x00000100, 0x00000000, 0x00000100, 0x00002000, 0x00002000, 0x00030000, 0x00000000, 0x00300000,
    0x00030000, 0x00003000, 0x00000300, 0x00000200, 0x00000000, 0x00000100, 0x00000100, 0x00001000,
    0x00001000, 0x00000000, 0x00100000, 0x00200000, 0x00200000, 0x00300000, 0x00000000, 0x00030000,
    0x00000300, 0x00000300, 0x00000300, 0x00002000, 0x00000000, 0x00010000, 0x00100000, 0x00100000,
    0x00100000, 0x00000000, 0x00100000, 0x00020000, 0x00020000, 0x00003000, 0x00000000, 0x00000300,
};
static const u16 sShimmerPal[16] = {RGB(0, 0, 0), L(RGB(31, 29, 22)), L(RGB(31, 24, 15)), L(RGB(25, 17, 11))};
static const struct SpriteSheet sShimmerSheet = {sShimmerGfx, sizeof(sShimmerGfx), TAG_ASHEN_SHIMMER};
static const struct SpritePalette sShimmerPalette = {sShimmerPal, TAG_ASHEN_SHIMMER};
static const struct OamData sShimmerOam = {
    .shape = SPRITE_SHAPE(8x16),
    .size = SPRITE_SIZE(8x16),
    .priority = 1,
};
static void SpriteCB_Shimmer(struct Sprite *sprite);
static const struct SpriteTemplate sShimmerTemplate = {
    .tileTag = TAG_ASHEN_SHIMMER,
    .paletteTag = TAG_ASHEN_SHIMMER,
    .oam = &sShimmerOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Shimmer,
};
#define hAge  data[0]
#define hLife data[1]
#define hRise data[2] // 1/16 px

static u8 sShimmerTimer;

static void SpriteCB_Shimmer(struct Sprite *sprite)
{
    if (++sprite->hAge >= sprite->hLife)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->hRise += 5;
    sprite->y2 = -(sprite->hRise / 16);
    sprite->oam.tileNum = sprite->sheetTileStart + ((sprite->hAge / 5) & 3) * 2;
    // blink out now and then near the ends, so the lines come and go rather than pop
    sprite->invisible = (sprite->hAge < 6 || sprite->hLife - sprite->hAge < 8) && (sprite->hAge & 1);
}

void AshenHeatShimmerUpdate(void)
{
    u32 i, n = 0, k, m, tries;
    s16 px, py, x, y;
    u8 spriteId;
    if (++sShimmerTimer < 5)
        return;
    sShimmerTimer = Random() % 5;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS))
        return;
    for (k = 0; k < ARRAY_COUNT(sAshenHeat); k++)
        if (sAshenHeat[k].mapNum == gSaveBlock1Ptr->location.mapNum)
            break;
    if (k == ARRAY_COUNT(sAshenHeat))
        return;
    for (m = 0; k + m < ARRAY_COUNT(sAshenHeat) && sAshenHeat[k + m].mapNum == gSaveBlock1Ptr->location.mapNum; m++)
        ;
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Shimmer)
            n++;
    if (n >= MAX_SHIMMER)
        return;
    px = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - MAP_OFFSET;
    py = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - MAP_OFFSET;
    for (tries = 0; tries < 6; tries++)
    {
        const struct AshenHeatRect *r = &sAshenHeat[k + Random() % m];
        x = r->x0 + Random() % (r->x1 - r->x0 + 1);
        y = r->y0 + Random() % (r->y1 - r->y0 + 1);
        if (x >= px - 7 && x <= px + 7 && y >= py - 5 && y <= py + 5)
            break;
    }
    if (tries == 6)
        return;
    if (GetSpriteTileStartByTag(TAG_ASHEN_SHIMMER) == 0xFFFF && LoadSpriteSheet(&sShimmerSheet) == 0)
        return;
    if (IndexOfSpritePaletteTag(TAG_ASHEN_SHIMMER) == 0xFF)
    {
        if (AshenLoadDecorPalette(&sShimmerPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_SHIMMER));
    }
    if (!AshenDecorHasRoom())
        return;
    x += MAP_OFFSET;
    y += MAP_OFFSET;
    SetSpritePosToOffsetMapCoords(&x, &y, 2 + Random() % 12, 0);
    spriteId = CreateSpriteUnchecked(&sShimmerTemplate, x, y, 2);
    if (spriteId == MAX_SPRITES)
        return;
    gSprites[spriteId].coordOffsetEnabled = TRUE;
    gSprites[spriteId].hLife = 40 + Random() % 30;
}

// FLOODGATE ROAD / BRINEWORKS STORMS: VAR_RESULT = TRUE when a thunderstorm rolls in this hour (about one hour in three,
// day or night); the map's rain becomes WEATHER_RAIN_THUNDERSTORM on entry, which flashes and carries into battle.
void AshenThunderNow(void)
{
    u32 h;
    RtcCalcLocalTime();
    h = (u32)(gLocalTime.days * 24 + gLocalTime.hours + 7) * 2246822519u;
    gSpecialVar_Result = ((h >> 27) % 3) == 0;
}

// special: VAR_RESULT = TRUE in the evening or at night (the girl in grey only walks then)
void AshenIsNightNow(void)
{
    u32 tod = GetTimeOfDay();
    gSpecialVar_Result = tod == TIME_EVENING || tod == TIME_NIGHT;
}





// Ashen Requiem: THE WEATHER LOG (tools/ashen/gen_weather_log.py). VAR_0x8004 = station -> VAR_RESULT = TRUE when its
// logger wakes in the current weather: 2 dust storm, 3 rain, 4 thunderstorm, 5 after dark, else any time.
void AshenWeatherLogCheck(void)
{
    u32 w = GetCurrentWeather(), tod = GetTimeOfDay();
    switch (gSpecialVar_0x8004)
    {
    case 2: gSpecialVar_Result = (w == WEATHER_SANDSTORM); break;
    case 3: gSpecialVar_Result = (w == WEATHER_RAIN || w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR); break;
    case 4: gSpecialVar_Result = (w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR); break;
    case 5: gSpecialVar_Result = (tod == TIME_EVENING || tod == TIME_NIGHT); break;
    default: gSpecialVar_Result = TRUE; break;
    }
}

// special: VAR_RESULT = TRUE when TEXT SPEED is INSTANT (the clinic then heals without the machine and jingle)
void AshenIsTextInstant(void)
{
    gSpecialVar_Result = gSaveBlock2Ptr->optionsTextSpeed == OPTIONS_TEXT_SPEED_INSTANT;
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: SPIRE NEON. HALCYON's mark on every clinic and mart roof glows teal in the evening and at night and
// stutters now and then; on the SPIRE tower a sprite of the mark covers the old store's POKe BALL all day (steel) and
// lights up after dark (src/data/ashen_neon.h, tools/ashen/gen_neon.py). Called from OverworldBasic.
#include "data/ashen_neon.h"
#define TAG_ASHEN_NEON 0x1185
static const u16 sNeonPal[16] = {RGB(0, 0, 0), L(RGB(6, 31, 27)), L(RGB(22, 31, 31)), L(RGB(31, 30, 21)), RGB(3, 11, 11),
                                 RGB(3, 5, 9), RGB(12, 15, 18), RGB(20, 23, 26), RGB(26, 25, 20)};
static const struct SpriteSheet sNeonSheet = {sNeonGfx, sizeof(sNeonGfx), TAG_ASHEN_NEON};
static const struct SpritePalette sNeonPalette = {sNeonPal, TAG_ASHEN_NEON};
static const struct OamData sNeonOam = {
    .shape = SPRITE_SHAPE(16x16),
    .size = SPRITE_SIZE(16x16),
    .priority = 1,
};
static void SpriteCB_Neon(struct Sprite *sprite);
static const struct SpriteTemplate sNeonTemplate = {
    .tileTag = TAG_ASHEN_NEON,
    .paletteTag = TAG_ASHEN_NEON,
    .oam = &sNeonOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Neon,
};
#define nSpot    data[0]
#define nFlicker data[1]
#define nMapNum  data[2]

static bool32 NeonNight(void)
{
    u32 tod = GetTimeOfDay();
    return tod == TIME_EVENING || tod == TIME_NIGHT;
}

static bool32 NeonSpotInView(const struct AshenNeonSpot *s)
{
    s16 px = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - MAP_OFFSET;
    s16 py = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - MAP_OFFSET;
    s16 x = s->px / 16, y = s->py / 16;
    return x >= px - 9 && x <= px + 9 && y >= py - 7 && y <= py + 7;
}

static void SpriteCB_Neon(struct Sprite *sprite)
{
    const struct AshenNeonSpot *s = &sAshenNeonSpots[sprite->nSpot];
    bool32 night = NeonNight();
    u32 frame;
    if (sprite->nMapNum != gSaveBlock1Ptr->location.mapNum || !NeonSpotInView(s) || (s->kind == 0 && !night))
    {
        DestroySprite(sprite);
        return;
    }
    // a stutter: a few on/off frames now and then
    if (sprite->nFlicker > 0)
        sprite->nFlicker--;
    else if ((Random() % 420) == 0)
        sprite->nFlicker = 14;
    if (s->kind == 0)
        frame = (sprite->nFlicker > 0 && (sprite->nFlicker & 4)) ? 1 : 0;
    else if (!night)
        frame = 2;
    else
        frame = (sprite->nFlicker > 0 && (sprite->nFlicker & 4)) ? 4 : 3;
    sprite->oam.tileNum = sprite->sheetTileStart + frame * 4;
}

static u8 sNeonTimer;

void AshenNeonUpdate(void)
{
    u32 i, k;
    bool32 night;
    if (++sNeonTimer < 8)
        return;
    sNeonTimer = 0;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS) || !MapHasNaturalLight(gMapHeader.mapType))
        return;
    night = NeonNight();
    for (k = 0; k < ARRAY_COUNT(sAshenNeonSpots); k++)
    {
        const struct AshenNeonSpot *s = &sAshenNeonSpots[k];
        s16 x, y;
        u8 spriteId;
        if (s->mapNum != gSaveBlock1Ptr->location.mapNum || (s->kind == 0 && !night) || !NeonSpotInView(s))
            continue;
        for (i = 0; i < MAX_SPRITES; i++)
            if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Neon && gSprites[i].nSpot == (s16)k)
                break;
        if (i < MAX_SPRITES)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_NEON) == 0xFFFF && LoadSpriteSheet(&sNeonSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_NEON) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sNeonPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_NEON));
        }
        if (!AshenDecorHasRoom())
            return;
        x = s->px / 16 + MAP_OFFSET;
        y = s->py / 16 + MAP_OFFSET;
        SetSpritePosToOffsetMapCoords(&x, &y, 8 + s->px % 16, 8 + s->py % 16);
        spriteId = CreateSpriteUnchecked(&sNeonTemplate, x, y, 3);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].nSpot = k;
        gSprites[spriteId].nMapNum = gSaveBlock1Ptr->location.mapNum;
        SpriteCB_Neon(&gSprites[spriteId]);
    }
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: NOT CAUGHT YET. An overworld wild POKeMON whose species isn't in the POKeDEX as caught carries a small
// cinder-ball mark over its head, bobbing gently, so the ones worth chasing stand out. Once the POKeDEX is in hand.
// Tag 0x1188: not a decor tag (the mark means something), but it spawns only while the decor budget has room.
// Called from OverworldBasic.
#include "pokedex.h"
#include "pokemon.h"
#include "wild_encounter_ow.h"

#define TAG_ASHEN_UNCAUGHT 0x1188
#define MAX_UNCAUGHT_MARKS 8

static const u32 sUncaughtGfx[] = {
    0x00111100, 0x01222210, 0x12222221, 0x11144111, 0x13311331, 0x13333331, 0x01333310, 0x00111100,
};
static const u16 sUncaughtPal[16] = {RGB(0, 0, 0), RGB(6, 5, 4), RGB(27, 12, 5), RGB(30, 29, 26), RGB(31, 31, 31)};
static const struct SpriteSheet sUncaughtSheet = {sUncaughtGfx, sizeof(sUncaughtGfx), TAG_ASHEN_UNCAUGHT};
static const struct SpritePalette sUncaughtPalette = {sUncaughtPal, TAG_ASHEN_UNCAUGHT};
static const struct OamData sUncaughtOam = {
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 1,
};
#define uObj  data[0]
#define uGfx  data[1]
#define uTime data[2]

static bool32 AshenUncaughtShouldMark(struct ObjectEvent *obj)
{
    u32 species;
    if (!obj->active || obj->invisible || obj->spriteId >= MAX_SPRITES || !(obj->graphicsId & OBJ_EVENT_MON)
     || !IsOverworldWildEncounter(obj, OWE_ANY))
        return FALSE;
    species = OW_SPECIES(obj);
    if (species == SPECIES_NONE || species >= NUM_SPECIES)
        return FALSE;
    return !GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT);
}

static void SpriteCB_UncaughtMark(struct Sprite *sprite)
{
    struct ObjectEvent *obj = &gObjectEvents[sprite->uObj];
    struct Sprite *os;
    if ((u16)sprite->uGfx != obj->graphicsId || !AshenUncaughtShouldMark(obj) || !FlagGet(FLAG_SYS_POKEDEX_GET))
    {
        DestroySprite(sprite);
        return;
    }
    os = &gSprites[obj->spriteId];
    sprite->invisible = os->invisible;
    sprite->x = os->x;
    sprite->y = os->y - GetObjectEventGraphicsInfo(obj->graphicsId)->height / 2 + 4;
    sprite->x2 = os->x2;
    sprite->y2 = os->y2 + ((++sprite->uTime & 32) ? -1 : 0);
}

static const struct SpriteTemplate sUncaughtTemplate = {
    .tileTag = TAG_ASHEN_UNCAUGHT,
    .paletteTag = TAG_ASHEN_UNCAUGHT,
    .oam = &sUncaughtOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_UncaughtMark,
};

static u8 sUncaughtTimer;

void AshenUncaughtMarkUpdate(void)
{
    u32 i, j, n = 0;
    u8 spriteId;
    if (++sUncaughtTimer < 8)
        return;
    sUncaughtTimer = 0;
    if (!FlagGet(FLAG_SYS_POKEDEX_GET))
        return;
    for (j = 0; j < MAX_SPRITES; j++)
    {
        if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_UncaughtMark)
            n++;
    }
    for (i = 0; i < OBJECT_EVENTS_COUNT && n < MAX_UNCAUGHT_MARKS; i++)
    {
        struct ObjectEvent *obj = &gObjectEvents[i];
        if (!AshenUncaughtShouldMark(obj))
            continue;
        for (j = 0; j < MAX_SPRITES; j++)
        {
            if (gSprites[j].inUse && gSprites[j].callback == SpriteCB_UncaughtMark && gSprites[j].uObj == (s16)i)
                break;
        }
        if (j < MAX_SPRITES)
            continue;
        if (!AshenDecorHasRoom())
            return;
        if (GetSpriteTileStartByTag(TAG_ASHEN_UNCAUGHT) == 0xFFFF && LoadSpriteSheet(&sUncaughtSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_UNCAUGHT) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sUncaughtPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_UNCAUGHT));
        }
        spriteId = CreateSpriteUnchecked(&sUncaughtTemplate, -32, -32, 0);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].uObj = i;
        gSprites[spriteId].uGfx = obj->graphicsId;
        gSprites[spriteId].uTime = i * 11;
        SpriteCB_UncaughtMark(&gSprites[spriteId]);
        n++;
    }
}

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: TRAINERS STILL STANDING (round 43). A trainer who would still battle you (sight trainer, flag not set)
// carries a small ember pip over their head, so a route's unbeaten trainers are easy to find. The trainerbattle is found
// the way trainer_see.c finds it (the script dry-run up to its first effect), so a script that branches on the story
// answers for the current state. Buried trainers stay hidden. Tag 0x1189: not a decor tag, but it spawns only while the
// decor budget has room. Called from OverworldBasic.
#include "battle_setup.h"
#include "battle_pyramid.h"
#include "script.h"
#include "trainer_hill.h"
#include "constants/script_commands.h"
#include "constants/trainer_types.h"

#define TAG_ASHEN_TRAINER_PIP 0x1189
#define MAX_TRAINER_PIPS 8

static const u32 sTrainerPipGfx[] = {
    0x00000000, 0x00011000, 0x00122100, 0x01233210, 0x01233210, 0x00122100, 0x00011000, 0x00000000,
};
static const u16 sTrainerPipPal[16] = {RGB(0, 0, 0), RGB(6, 4, 3), RGB(28, 11, 4), RGB(31, 25, 12)};
static const struct SpriteSheet sTrainerPipSheet = {sTrainerPipGfx, sizeof(sTrainerPipGfx), TAG_ASHEN_TRAINER_PIP};
static const struct SpritePalette sTrainerPipPalette = {sTrainerPipPal, TAG_ASHEN_TRAINER_PIP};

static bool32 AshenTrainerStillStanding(u32 objectEventId)
{
    struct ObjectEvent *obj = &gObjectEvents[objectEventId];
    const u8 *script;
    struct ScriptContext ctx;
    if (!obj->active || obj->invisible || obj->isPlayer || obj->spriteId >= MAX_SPRITES
     || (obj->trainerType != TRAINER_TYPE_NORMAL && obj->trainerType != TRAINER_TYPE_SEE_ALL_DIRECTIONS)
     || AshenIsOtherMapObject(obj) || InTrainerHill() || InBattlePyramid())
        return FALSE;
    script = GetObjectEventScriptPointerByObjectEventId(objectEventId);
    if (script == NULL)
        return FALSE;
    if (!RunScriptImmediatelyUntilEffect(SCREFF_V1 | SCREFF_SAVE | SCREFF_HARDWARE | SCREFF_TRAINERBATTLE, script, &ctx))
        return FALSE;
    if (*ctx.scriptPtr != SCR_OP_TRAINERBATTLE)
        return FALSE;
    return !GetTrainerFlagFromScriptPointer(ctx.scriptPtr);
}

static void SpriteCB_TrainerPip(struct Sprite *sprite)
{
    struct ObjectEvent *obj = &gObjectEvents[sprite->uObj];
    struct Sprite *os;
    // the pip only follows here; AshenTrainerPipUpdate re-checks the trainer's flag every 32 frames
    if ((u16)sprite->uGfx != obj->graphicsId || !obj->active || obj->invisible || obj->spriteId >= MAX_SPRITES)
    {
        DestroySprite(sprite);
        return;
    }
    os = &gSprites[obj->spriteId];
    sprite->invisible = os->invisible;
    sprite->x = os->x;
    sprite->y = os->y - GetObjectEventGraphicsInfo(obj->graphicsId)->height / 2 + 7;
    sprite->x2 = os->x2;
    sprite->y2 = os->y2 + ((++sprite->uTime & 32) ? -1 : 0);
}

static const struct SpriteTemplate sTrainerPipTemplate = {
    .tileTag = TAG_ASHEN_TRAINER_PIP,
    .paletteTag = TAG_ASHEN_TRAINER_PIP,
    .oam = &sUncaughtOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_TrainerPip,
};

static u8 sTrainerPipTimer;

void AshenTrainerPipUpdate(void)
{
    u32 i, j, n = 0;
    u8 spriteId;
    u8 want[OBJECT_EVENTS_COUNT];
    if (++sTrainerPipTimer < 32)
        return;
    sTrainerPipTimer = 0;
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
        want[i] = AshenTrainerStillStanding(i);
    for (j = 0; j < MAX_SPRITES; j++)
    {
        if (!gSprites[j].inUse || gSprites[j].callback != SpriteCB_TrainerPip)
            continue;
        if (!want[gSprites[j].uObj])
            DestroySprite(&gSprites[j]);
        else
            n++, want[gSprites[j].uObj] = 2;   // already marked
    }
    for (i = 0; i < OBJECT_EVENTS_COUNT && n < MAX_TRAINER_PIPS; i++)
    {
        if (want[i] != 1)
            continue;
        if (!AshenDecorHasRoom())
            return;
        if (GetSpriteTileStartByTag(TAG_ASHEN_TRAINER_PIP) == 0xFFFF && LoadSpriteSheet(&sTrainerPipSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_TRAINER_PIP) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sTrainerPipPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_TRAINER_PIP));
        }
        spriteId = CreateSpriteUnchecked(&sTrainerPipTemplate, -32, -32, 0);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].uObj = i;
        gSprites[spriteId].uGfx = gObjectEvents[i].graphicsId;
        gSprites[spriteId].uTime = i * 7;
        SpriteCB_TrainerPip(&gSprites[spriteId]);
        n++;
    }
}
