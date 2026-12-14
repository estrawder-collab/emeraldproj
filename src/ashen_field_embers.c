// Ashen Requiem: embers drift up out of the ground in the burn zone (AshenIsBurnZoneMap: withered or ash tint at full
// strength, outdoors). A handful at a time, anchored to the world so they scroll with the map; their colours are DNS
// lights (bit 15), so they still glow at night. Called every overworld frame from OverworldBasic (overworld.c).
#include "global.h"
#include "fieldmap.h"
#include "overworld.h"
#include "random.h"
#include "sprite.h"
#include "trig.h"
#include "constants/rgb.h"

u8 UpdateSpritePaletteWithTime(u8 paletteNum); // overworld.c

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
        if (LoadSpritePalette(&sEmberPalette) == 0xFF)
            return;
        UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_FIELD_EMBER));
    }
    spriteId = CreateSprite(&sEmberTemplate, 0, 0, 3);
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
