// Ashen Requiem: the field's weather inside battles, outdoors only. RAIN (rain, thunderstorm, downpour on the map):
// streaks slant down across the scene. FOG: dithered mist drifts sideways and the scene goes hazy. Otherwise, on a
// burn-zone map (AshenIsBurnZoneMap): ash flakes drift down and a few embers drift up. SNOW / SANDSTORM, on the map or
// raised in battle (Snow Warning, Sand Stream, the moves): flakes tumble down / grit blows across, and go when it ends. Sprites sit at priority 3, behind
// the POKeMON, over the scene background. Also the time of day on outdoor battle scenes: warm at evening, dark blue-grey
// at night. No EWRAM data here (this file links before ashen_harness.c); the state is IWRAM.
#include "global.h"
#include "battle.h"
#include "field_weather.h"
#include "fieldmap.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "random.h"
#include "rtc.h"
#include "sprite.h"
#include "battle_anim.h"
#include "gpu_regs.h"
#include "sound.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/weather.h"

#define ASH_TAG      0xD7B1
#define MAX_PARTS    14

enum { KIND_ASH, KIND_EMBER, KIND_RAIN, KIND_MIST, KIND_SNOW, KIND_SAND };
enum { MODE_NONE, MODE_ASH, MODE_RAIN, MODE_FOG, MODE_SNOW, MODE_SAND };

#define MAX_WX 10
static bool8 sAshChecked;
static u8 sWxMode;          // the snow / sand set now on screen (MODE_NONE if none)
static u8 sWxCount;
static u8 sWxIds[MAX_WX];
static u16 sFlashTimer;     // LIGHTNING: frames to the next strike
static u8 sFlashStep;       // 0 none, else the step of the strike now on screen

// LIGHTNING (round 21): in a thunderstorm on the map (outdoors), a strike now and then brightens the battle scene (BG3 and
// the backdrop, by the hardware brightness effect) with a double flash and a thunderclap. Only while no animation runs
// and nothing else uses the blend registers; it gives them back as it found them.
#define FLASH_BLDCNT (BLDCNT_TGT1_BG3 | BLDCNT_TGT1_BD | BLDCNT_EFFECT_LIGHTEN)
static const u8 sFlashY[] = {12, 16, 6, 2, 0, 9, 13, 11, 9, 7, 5, 4, 3, 2, 1, 1};

static void UpdateLightning(void)
{
    if (sFlashStep != 0)
    {
        if (GetGpuReg(REG_OFFSET_BLDCNT) != FLASH_BLDCNT || gAnimScriptActive)
        {
            if (GetGpuReg(REG_OFFSET_BLDCNT) == FLASH_BLDCNT)
            {
                SetGpuReg(REG_OFFSET_BLDCNT, 0);
                SetGpuReg(REG_OFFSET_BLDY, 0);
            }
            sFlashStep = 0;
            return;
        }
        if (sFlashStep > ARRAY_COUNT(sFlashY))
        {
            SetGpuReg(REG_OFFSET_BLDCNT, 0);
            SetGpuReg(REG_OFFSET_BLDY, 0);
            sFlashStep = 0;
            return;
        }
        SetGpuReg(REG_OFFSET_BLDY, sFlashY[sFlashStep - 1]);
        sFlashStep++;
        return;
    }
    if (GetCurrentWeather() != WEATHER_RAIN_THUNDERSTORM || !MapHasNaturalLight(gMapHeader.mapType))
        return;
    if (sFlashTimer == 0)
        sFlashTimer = 120 + Random() % 240;
    if (--sFlashTimer != 0)
        return;
    if (gAnimScriptActive || gPaletteFade.active || GetGpuReg(REG_OFFSET_BLDCNT) != 0)
    {
        sFlashTimer = 30;
        return;
    }
    SetGpuReg(REG_OFFSET_BLDCNT, FLASH_BLDCNT);
    SetGpuReg(REG_OFFSET_BLDY, sFlashY[0]);
    sFlashStep = 2;
    PlaySE((Random() & 1) ? SE_THUNDER : SE_THUNDER2);
    sFlashTimer = 240 + Random() % 360;
}

static const u16 sAshPal[16] = {
    RGB(0, 0, 0), RGB(25, 24, 23), RGB(18, 18, 17), RGB(31, 21, 7), RGB(31, 28, 17),
    RGB(22, 25, 28), RGB(15, 18, 22), RGB(27, 27, 26), RGB(23, 23, 23),
    RGB(31, 31, 31), RGB(21, 25, 30), RGB(31, 29, 22), RGB(19, 14, 8), RGB(9, 11, 16),
};

// tile 0 ash flake, 1 ember, 2 rain streak, 3 mist (dithered), 4 snowflake, 5 blown grit
static const u8 sAshPix[6][8][8] = {
    {
        {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,2,0,0,0,0}, {0,0,2,1,1,0,0,0},
        {0,0,0,1,1,2,0,0}, {0,0,0,0,2,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
    {
        {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,3,0,0,0,0}, {0,0,3,4,3,0,0,0},
        {0,0,0,3,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
    {
        {0,0,0,0,0,0,0,5}, {0,0,0,0,0,0,5,0}, {0,0,0,0,0,6,0,0}, {0,0,0,0,5,0,0,0},
        {0,0,0,6,0,0,0,0}, {0,0,5,0,0,0,0,0}, {0,6,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
    {
        {0,0,7,0,8,0,0,0}, {0,7,0,7,0,7,0,0}, {7,0,8,0,7,0,8,0}, {0,7,0,7,0,7,0,7},
        {8,0,7,0,8,0,7,0}, {0,7,0,7,0,7,0,0}, {0,0,8,0,7,0,0,0}, {0,0,0,7,0,0,0,0},
    },
    {
        {0,0,0,13,0,0,0,0}, {0,13,13,9,13,13,0,0}, {0,13,9,9,9,13,0,0}, {13,9,9,10,9,9,13,0},
        {0,13,9,9,9,13,0,0}, {0,13,13,9,13,13,0,0}, {0,0,0,13,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
    {
        {0,0,0,0,0,0,0,0}, {11,11,11,11,12,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,12,11,11,11,11,11},
        {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {11,11,12,0,0,0,12,11}, {0,0,0,0,0,0,0,0},
    },
};

static const struct OamData sAshOam = {
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 1,
};

#define sX      data[0]   // 4 bits of fraction
#define sY      data[1]
#define sKind   data[2]
#define sPhase  data[3]
#define sSpeed  data[4]

static void SpriteCB_Ash(struct Sprite *sprite);
static bool32 ParticleRoom(void);

static const union AnimCmd sAnim0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd sAnim2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_END };
static const union AnimCmd sAnim3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_END };
static const union AnimCmd sAnim4[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim5[] = { ANIMCMD_FRAME(5, 1), ANIMCMD_END };
static const union AnimCmd *const sAshAnims[] = { sAnim0, sAnim1, sAnim2, sAnim3, sAnim4, sAnim5 };

static const struct SpriteTemplate sAshTemplate = {
    .tileTag = ASH_TAG,
    .paletteTag = ASH_TAG,
    .oam = &sAshOam,
    .anims = sAshAnims,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Ash,
};

static void PlaceFlake(struct Sprite *sprite, bool32 anywhere)
{
    sprite->sX = (Random() % (DISPLAY_WIDTH + 32)) << 4;
    sprite->sPhase = Random() & 0xFF;
    switch (sprite->sKind)
    {
    case KIND_RAIN:
        sprite->sY = anywhere ? (Random() % 112) << 4 : (-8 - (Random() % 24)) << 4;
        sprite->sSpeed = 80 + Random() % 32;
        break;
    case KIND_SNOW:
        sprite->sY = anywhere ? (Random() % 112) << 4 : (-8 - (Random() % 16)) << 4;
        sprite->sSpeed = 8 + Random() % 10;
        break;
    case KIND_SAND:
        sprite->sX = anywhere ? (Random() % DISPLAY_WIDTH) << 4 : (DISPLAY_WIDTH + 8 + Random() % 24) << 4;
        sprite->sY = (Random() % 112) << 4;
        sprite->sSpeed = 56 + Random() % 40;
        break;
    case KIND_MIST:
        sprite->sX = anywhere ? (Random() % DISPLAY_WIDTH) << 4 : -8 << 4;
        sprite->sY = (8 + Random() % 96) << 4;
        sprite->sSpeed = 3 + Random() % 4;
        break;
    default:
        sprite->sY = anywhere ? (Random() % 112) << 4 : (sprite->sKind == KIND_EMBER ? 112 << 4 : -8 << 4);
        sprite->sSpeed = 6 + Random() % 8;
        break;
    }
}

static void SpriteCB_Ash(struct Sprite *sprite)
{
    s32 sway;
    sprite->sPhase += 2;
    sway = ((sprite->sPhase & 0x7F) < 64 ? (sprite->sPhase & 0x3F) : 63 - (sprite->sPhase & 0x3F)) - 32;
    switch (sprite->sKind)
    {
    case KIND_RAIN:
        sprite->sY += sprite->sSpeed;
        sprite->sX -= sprite->sSpeed / 2;
        break;
    case KIND_SNOW:
        sprite->sX += sway / 5;
        sprite->sY += sprite->sSpeed;
        break;
    case KIND_SAND:
        sprite->sX -= sprite->sSpeed;
        sprite->sY += sway / 10 + 2;
        break;
    case KIND_MIST:
        sprite->sX += sprite->sSpeed;
        sprite->sY += sway / 24;
        break;
    case KIND_EMBER:
        sprite->sX += sway / 8;
        sprite->sY -= sprite->sSpeed;
        sprite->invisible = ((sprite->sPhase >> 3) & 7) == 0;
        break;
    default:
        sprite->sX += sway / 8;
        sprite->sY += sprite->sSpeed;
        break;
    }
    if (sprite->sY > (116 << 4) || sprite->sY < (-34 << 4) || sprite->sX < (-10 << 4) || sprite->sX > ((DISPLAY_WIDTH + 34) << 4))
        PlaceFlake(sprite, FALSE);
    sprite->x = sprite->sX >> 4;
    sprite->y = sprite->sY >> 4;
}

// called from CB2_InitBattle: forget the last battle's sprites (the sprite data was reset)
void AshenBattleAshReset(void)
{
    sAshChecked = FALSE;
    sWxMode = MODE_NONE;
    sWxCount = 0;
    sFlashTimer = 0;
    if (sFlashStep != 0 && GetGpuReg(REG_OFFSET_BLDCNT) == FLASH_BLDCNT)
    {
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
    }
    sFlashStep = 0;
}

static u32 WeatherMode(void)
{
    if (!MapHasNaturalLight(gMapHeader.mapType))
        return MODE_NONE;
    switch (GetCurrentWeather())
    {
    case WEATHER_RAIN:
    case WEATHER_RAIN_THUNDERSTORM:
    case WEATHER_DOWNPOUR:
        return MODE_RAIN;
    case WEATHER_FOG_HORIZONTAL:
    case WEATHER_FOG_DIAGONAL:
        return MODE_FOG;
    case WEATHER_SNOW:
        return MODE_SNOW;
    case WEATHER_SANDSTORM:
        return MODE_SAND;
    }
    return AshenIsBurnZoneMap() ? MODE_ASH : MODE_NONE;
}

static bool32 LoadParticleGfx(void)
{
    u32 i, tile;
    struct SpriteSheet sheet;
    struct SpritePalette pal = {sAshPal, ASH_TAG};
    static u8 tiles[6 * TILE_SIZE_4BPP] ALIGNED(4);

    if (GetSpriteTileStartByTag(ASH_TAG) != 0xFFFF)
        return TRUE;
    for (tile = 0; tile < 6; tile++)
        for (i = 0; i < 32; i++)
            tiles[tile * 32 + i] = sAshPix[tile][i / 4][(i % 4) * 2] | (sAshPix[tile][i / 4][(i % 4) * 2 + 1] << 4);
    sheet.data = tiles;
    sheet.size = sizeof(tiles);
    sheet.tag = ASH_TAG;
    return LoadSpriteSheet(&sheet) != 0 && LoadSpritePalette(&pal) != 0xFF;
}

static void StartParticles(u32 mode)
{
    u32 i, n;

    if (!LoadParticleGfx())
        return;
    if (mode == MODE_SNOW || mode == MODE_SAND)
        n = MAX_WX, sWxMode = mode, sWxCount = 0;
    else
        n = (mode == MODE_RAIN) ? MAX_PARTS : (mode == MODE_FOG ? 12 : 10);
    for (i = 0; i < n; i++)
    {
        u8 id;
        if (!ParticleRoom())
            break;
        id = CreateSpriteUnchecked(&sAshTemplate, 0, 0, 255);
        u32 kind;
        if (id == MAX_SPRITES)
            continue;
        if (mode == MODE_RAIN)
            kind = KIND_RAIN;
        else if (mode == MODE_FOG)
            kind = KIND_MIST;
        else if (mode == MODE_SNOW)
            kind = KIND_SNOW;
        else if (mode == MODE_SAND)
            kind = KIND_SAND;
        else
            kind = (i < 3) ? KIND_EMBER : KIND_ASH;
        gSprites[id].sKind = kind;
        StartSpriteAnim(&gSprites[id], kind);
        PlaceFlake(&gSprites[id], TRUE);
        if (kind == KIND_SNOW || kind == KIND_SAND)
            sWxIds[sWxCount++] = id;
    }
}

static void StopWeatherParticles(void)
{
    u32 i;
    for (i = 0; i < sWxCount; i++)
        if (gSprites[sWxIds[i]].inUse && gSprites[sWxIds[i]].callback == SpriteCB_Ash)
            DestroySprite(&gSprites[sWxIds[i]]);
    sWxCount = 0;
    sWxMode = MODE_NONE;
}

// snow / sand raised in battle (or ended): follow gBattleWeather, outdoors or in
static void FollowBattleWeather(void)
{
    u32 want = MODE_NONE;
    if (gBattleWeather & B_WEATHER_SANDSTORM)
        want = MODE_SAND;
    else if (gBattleWeather & B_WEATHER_ICY_ANY)
        want = MODE_SNOW;
    if (want == sWxMode)
        return;
    StopWeatherParticles();
    if (want != MODE_NONE)
        StartParticles(want);
}

// battle animations, field effects and the HUD use CreateSprite, which stops the game when slots run out: keep 12 free
static void KeepSpriteSlotsFree(void)
{
    u32 i, used = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        used += gSprites[i].inUse;
    for (i = 0; i < MAX_SPRITES && used > 52; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Ash)
        {
            DestroySprite(&gSprites[i]);
            used--;
        }
    }
}

static bool32 ParticleRoom(void)
{
    u32 i, used = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        used += gSprites[i].inUse;
    return used < 44;
}

// every frame of BattleMainCB2
void AshenBattleAshUpdate(void)
{
    u32 mode;
    KeepSpriteSlotsFree();
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_FRONTIER))
        return;
    // back from the bag / party / summary screen: those freed every sprite, so start the particles again
    if (sAshChecked && GetSpriteTileStartByTag(ASH_TAG) == 0xFFFF && (sWxCount != 0 || WeatherMode() != MODE_NONE))
        AshenBattleAshReset();
    if (!sAshChecked)
    {
        sAshChecked = TRUE;
        mode = WeatherMode();
        if (mode == MODE_SNOW || mode == MODE_SAND)
            mode = MODE_NONE;   // the battle sets its own sand / snow from the map; FollowBattleWeather draws it
        if (mode != MODE_NONE)
            StartParticles(mode);
    }
    FollowBattleWeather();
    UpdateLightning();
}

// the battle scene's palettes (BG 2-4) by the time of day (and haze in fog), outdoors only
void AshenBattleTimeOfDay(void)
{
    u32 i, rm = 256, gm = 256, bm = 256, haze = 0;
    if (!MapHasNaturalLight(gMapHeader.mapType) || (gBattleTypeFlags & BATTLE_TYPE_LINK))
        return;
    switch (GetTimeOfDay())
    {
    case TIME_MORNING:
        rm = 248, gm = 210, bm = 200;   // pink-gold dawn
        break;
    case TIME_EVENING:
        rm = 256, gm = 180, bm = 132;   // ember dusk
        break;
    case TIME_NIGHT:
        rm = 132, gm = 146, bm = 196;
        break;
    default:
        break;
    }
    if (WeatherMode() == MODE_FOG)
        haze = 96;   // of 256, toward pale grey
    if (rm == 256 && gm == 256 && bm == 256 && haze == 0)
        return;
    for (i = BG_PLTT_ID(2); i < BG_PLTT_ID(5); i++)
    {
        u32 c = gPlttBufferUnfaded[i];
        u32 r = GET_R(c) * rm >> 8, g = GET_G(c) * gm >> 8, b = GET_B(c) * bm >> 8;
        r = (r * (256 - haze) + 24 * haze) >> 8;
        g = (g * (256 - haze) + 24 * haze) >> 8;
        b = (b * (256 - haze) + 23 * haze) >> 8;
        gPlttBufferUnfaded[i] = RGB2(r, g, b);
        gPlttBufferFaded[i] = gPlttBufferUnfaded[i];
    }
}
