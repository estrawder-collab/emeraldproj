// Ashen Requiem: the burn zone's weather inside battles. On an outdoor burn-zone map (AshenIsBurnZoneMap) ash flakes
// drift down and a few embers drift up across the battle scene, behind the POKeMON (sprite priority 3, over the scene
// background). Also the time of day on outdoor battle scenes: warm at evening, dark blue-grey at night.
// No EWRAM data here (this file links before ashen_harness.c); the state is IWRAM.
#include "global.h"
#include "battle.h"
#include "fieldmap.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "random.h"
#include "rtc.h"
#include "sprite.h"
#include "constants/rgb.h"

#define ASH_TAG      0xD7B1
#define ASH_COUNT    12
#define ASH_EMBERS   3

static u8 sAshSprites[ASH_COUNT];
static bool8 sAshOn;
static bool8 sAshChecked;

static const u16 sAshPal[16] = {
    RGB(0, 0, 0), RGB(25, 24, 23), RGB(18, 18, 17), RGB(31, 21, 7), RGB(31, 28, 17),
};

// tile 0: an ash flake (2x2 with a soft edge), tile 1: an ember (bright core)
static const u8 sAshPix[2][8][8] = {
    {
        {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,2,0,0,0,0}, {0,0,2,1,1,0,0,0},
        {0,0,0,1,1,2,0,0}, {0,0,0,0,2,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
    {
        {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,3,0,0,0,0}, {0,0,3,4,3,0,0,0},
        {0,0,0,3,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0}, {0,0,0,0,0,0,0,0},
    },
};

static const struct OamData sAshOam = {
    .shape = SPRITE_SHAPE(8x8),
    .size = SPRITE_SIZE(8x8),
    .priority = 3,
};

#define sX      data[0]   // 8.8 fixed point
#define sY      data[1]
#define sEmber  data[2]
#define sPhase  data[3]
#define sSpeed  data[4]

static void SpriteCB_Ash(struct Sprite *sprite);

static const union AnimCmd sAnimAsh[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnimEmber[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_END };
static const union AnimCmd *const sAshAnims[] = { sAnimAsh, sAnimEmber };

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
    sprite->sX = (Random() % DISPLAY_WIDTH) << 4;
    if (anywhere)
        sprite->sY = (Random() % 112) << 4;
    else
        sprite->sY = sprite->sEmber ? (112 << 4) : (-8 << 4);
    sprite->sSpeed = 6 + Random() % 8;
    sprite->sPhase = Random() & 0xFF;
}

static void SpriteCB_Ash(struct Sprite *sprite)
{
    s32 sway;
    sprite->sPhase += 2;
    sway = ((sprite->sPhase & 0x7F) < 64 ? (sprite->sPhase & 0x3F) : 63 - (sprite->sPhase & 0x3F)) - 32;
    sprite->sX += sway / 8;
    if (sprite->sEmber)
        sprite->sY -= sprite->sSpeed;
    else
        sprite->sY += sprite->sSpeed;
    if (sprite->sY > (116 << 4) || sprite->sY < (-12 << 4) || sprite->sX < (-8 << 4) || sprite->sX > ((DISPLAY_WIDTH + 8) << 4))
        PlaceFlake(sprite, FALSE);
    sprite->x = sprite->sX >> 4;
    sprite->y = sprite->sY >> 4;
    // embers flicker
    if (sprite->sEmber)
        sprite->invisible = ((sprite->sPhase >> 3) & 7) == 0;
}

// called from CB2_InitBattle: forget the last battle's sprites (the sprite data was reset)
void AshenBattleAshReset(void)
{
    sAshOn = FALSE;
    sAshChecked = FALSE;
}

static void StartAsh(void)
{
    u32 i, tile;
    struct SpriteSheet sheet;
    struct SpritePalette pal = {sAshPal, ASH_TAG};
    static u8 tiles[2 * TILE_SIZE_4BPP] ALIGNED(4);

    for (tile = 0; tile < 2; tile++)
        for (i = 0; i < 32; i++)
            tiles[tile * 32 + i] = sAshPix[tile][i / 4][(i % 4) * 2] | (sAshPix[tile][i / 4][(i % 4) * 2 + 1] << 4);
    sheet.data = tiles;
    sheet.size = sizeof(tiles);
    sheet.tag = ASH_TAG;
    if (LoadSpriteSheet(&sheet) == 0 || LoadSpritePalette(&pal) == 0xFF)
        return;
    for (i = 0; i < ASH_COUNT; i++)
    {
        u8 id = CreateSprite(&sAshTemplate, 0, 0, 0);
        sAshSprites[i] = id;
        if (id == MAX_SPRITES)
            continue;
        gSprites[id].sEmber = (i < ASH_EMBERS);
        if (gSprites[id].sEmber)
            StartSpriteAnim(&gSprites[id], 1);
        PlaceFlake(&gSprites[id], TRUE);
    }
    sAshOn = TRUE;
}

// every frame of BattleMainCB2
void AshenBattleAshUpdate(void)
{
    if (sAshChecked)
        return;
    sAshChecked = TRUE;
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_FRONTIER))
        return;
    if (!MapHasNaturalLight(gMapHeader.mapType) || !AshenIsBurnZoneMap())
        return;
    StartAsh();
}

// the battle scene's palettes (BG 2-4) by the time of day, outdoors only
void AshenBattleTimeOfDay(void)
{
    u32 i, rm, gm, bm;
    if (!MapHasNaturalLight(gMapHeader.mapType) || (gBattleTypeFlags & BATTLE_TYPE_LINK))
        return;
    switch (GetTimeOfDay())
    {
    case TIME_EVENING:
        rm = 256, gm = 212, bm = 176;
        break;
    case TIME_NIGHT:
        rm = 132, gm = 146, bm = 196;
        break;
    default:
        return;
    }
    for (i = BG_PLTT_ID(2); i < BG_PLTT_ID(5); i++)
    {
        u32 c = gPlttBufferUnfaded[i];
        gPlttBufferUnfaded[i] = RGB2(GET_R(c) * rm >> 8, GET_G(c) * gm >> 8, GET_B(c) * bm >> 8);
        gPlttBufferFaded[i] = gPlttBufferUnfaded[i];
    }
}
