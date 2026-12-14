// Ashen Requiem: STAT STAGES on the battle HUD. A 64x8 strip (two 32x8 sprites) follows each battler's healthbox, above
// the player's boxes and below the opponent's, and lists up to three changed stats, biggest change first, as
// "AT+2" style tags: green when raised, red when lowered. Drawn straight into its own sprite tiles whenever the stages
// change; hidden with the healthbox (move animations hide it) or while nothing has changed.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "decompress.h"
#include "sprite.h"
#include "constants/battle.h"
#include "constants/pokemon.h"
#include "constants/rgb.h"
#include "constants/items.h"
#include "item.h"
#include "pokedex.h"
#include "pokemon.h"

#define TAG_STAT_STAGE_TILES 0xD7A0 // + battler
#define TAG_STAT_STAGE_PAL   0xD7AF
#define STRIP_W 64
#define ENTRIES 3

enum { C_CLEAR, C_BOX, C_UP, C_DOWN, C_EDGE };

static const u16 sStatStagePal[16] = {
    RGB(0, 0, 0), RGB(6, 4, 4), RGB(14, 28, 13), RGB(31, 14, 11), RGB(13, 10, 9), RGB(31, 25, 10),
    RGB(30, 28, 22), RGB(29, 9, 6), RGB(4, 3, 3),
};

// 3x5 glyphs, rows top to bottom, bit 2 = left column
static const u8 sGlyphs[][5] = {
    ['A' - 'A'] = {2, 5, 7, 5, 5},
    ['C' - 'A'] = {3, 4, 4, 4, 3},
    ['D' - 'A'] = {6, 5, 5, 5, 6},
    ['E' - 'A'] = {7, 4, 6, 4, 7},
    ['F' - 'A'] = {7, 4, 6, 4, 4},
    ['H' - 'A'] = {5, 5, 7, 5, 5},
    ['K' - 'A'] = {5, 5, 6, 5, 5},
    ['P' - 'A'] = {6, 5, 6, 4, 4},
    ['S' - 'A'] = {3, 4, 2, 1, 6},
    ['T' - 'A'] = {7, 2, 2, 2, 2},
    ['V' - 'A'] = {5, 5, 5, 5, 2},
};
static const u8 sDigits[7][5] = {
    {0}, {2, 6, 2, 2, 7}, {6, 1, 2, 4, 7}, {6, 1, 2, 1, 6}, {5, 5, 7, 1, 1}, {7, 4, 6, 1, 6}, {3, 4, 6, 5, 2},
};
static const u8 sUp[5] = {2, 7, 7, 2, 2}, sDown[5] = {2, 2, 7, 7, 2};
static const u8 sNum[10][5] = {
    {7, 5, 5, 5, 7}, {2, 6, 2, 2, 7}, {6, 1, 2, 4, 7}, {6, 1, 2, 1, 6}, {5, 5, 7, 1, 1},
    {7, 4, 6, 1, 6}, {3, 4, 6, 5, 2}, {7, 1, 2, 2, 2}, {2, 5, 2, 5, 2}, {2, 5, 3, 1, 6},
};
static const u8 sPercent[5] = {5, 1, 2, 4, 5};
static const u8 sGlyphH[5] = {5, 5, 7, 5, 5};

// STAT_ATK .. STAT_EVASION
static const u8 sLabels[NUM_BATTLE_STATS][2] = {
    [STAT_ATK] = "AT", [STAT_DEF] = "DF", [STAT_SPEED] = "SP", [STAT_SPATK] = "SA", [STAT_SPDEF] = "SD",
    [STAT_ACC] = "AC", [STAT_EVASION] = "EV",
};

#define sBattler   data[0]
#define sHealthbox data[1]
#define sPartner   data[2]
#define sSig       data[3]
#define sSig2      data[4]
#define sHasAny    data[5]

static void PutGlyph(u8 *pix, s32 x, const u8 *g, u8 color)
{
    s32 r, c;
    for (r = 0; r < 5; r++)
        for (c = 0; c < 3; c++)
            if (g[r] & (4 >> c))
                pix[(r + 2) * STRIP_W + x + c] = color;
}

static void DrawStrip(struct Sprite *sprite)
{
    u8 pix[8 * STRIP_W];
    u8 tiles[8 * 32] ALIGNED(4);
    u32 order[NUM_BATTLE_STATS], n = 0, i, j, x;
    const struct BattlePokemon *mon = &gBattleMons[sprite->sBattler];

    memset(pix, C_CLEAR, sizeof(pix));
    for (i = STAT_ATK; i < NUM_BATTLE_STATS; i++)
        if (mon->statStages[i] != DEFAULT_STAT_STAGE)
            order[n++] = i;
    // biggest change first (stable)
    for (i = 1; i < n; i++)
    {
        u32 k = order[i];
        s32 m = mon->statStages[k] - DEFAULT_STAT_STAGE;
        m = m < 0 ? -m : m;
        for (j = i; j > 0; j--)
        {
            s32 p = mon->statStages[order[j - 1]] - DEFAULT_STAT_STAGE;
            if ((p < 0 ? -p : p) >= m)
                break;
            order[j] = order[j - 1];
        }
        order[j] = k;
    }
    if (n > ENTRIES)
        n = ENTRIES;
    sprite->sHasAny = (n > 0);
    // the foe's strip hangs from the right end of its box (the last-ball tab sits at the left)
    x = (n > 0 && !IsOnPlayerSide(sprite->sBattler)) ? STRIP_W - (n * 21 - 4) : 0;
    for (i = 0; i < n; i++)
    {
        u32 s = order[i];
        s32 d = mon->statStages[s] - DEFAULT_STAT_STAGE;
        u8 col = d > 0 ? C_UP : C_DOWN;
        u32 w = 17, xx, yy;
        // dark plate with a lighter rim
        for (yy = 0; yy < 8; yy++)
            for (xx = 0; xx < w; xx++)
                if (!((yy == 0 || yy == 7) && (xx == 0 || xx == w - 1)))
                    pix[yy * STRIP_W + x + xx] = (yy == 0 || yy == 7 || xx == 0 || xx == w - 1) ? C_EDGE : C_BOX;
        PutGlyph(pix, x + 2, sGlyphs[sLabels[s][0] - 'A'], col);
        PutGlyph(pix, x + 5, sGlyphs[sLabels[s][1] - 'A'], col);
        PutGlyph(pix, x + 9, d > 0 ? sUp : sDown, col);
        PutGlyph(pix, x + 13, sDigits[d < 0 ? -d : d], col);
        x += w + 4;
    }
    // to 4bpp: 8 tiles in a row (two 32x8 sprites)
    for (i = 0; i < 8; i++)
        for (j = 0; j < 8; j++)
            for (x = 0; x < 4; x++)
                tiles[i * 32 + j * 4 + x] = pix[j * STRIP_W + i * 8 + x * 2] | (pix[j * STRIP_W + i * 8 + x * 2 + 1] << 4);
    CpuCopy16(tiles, (void *)(OBJ_VRAM0 + sprite->sheetTileStart * TILE_SIZE_4BPP), sizeof(tiles));
}

static void SpriteCB_StatStagePartner(struct Sprite *sprite)
{
}

static void CreateCatchSprites(u32 battler, u8 healthboxSpriteId);

static void SpriteCB_StatStages(struct Sprite *sprite)
{
    struct Sprite *hb = &gSprites[sprite->sHealthbox];
    struct Sprite *partner = &gSprites[sprite->sPartner];
    u32 battler = sprite->sBattler, i, sig = 0, sig2 = 0;
    const struct BattlePokemon *mon = &gBattleMons[battler];

    for (i = STAT_ATK; i < NUM_BATTLE_STATS; i++)
    {
        if (i < STAT_ATK + 4)
            sig |= (mon->statStages[i] & 0xF) << ((i - STAT_ATK) * 4);
        else
            sig2 |= (mon->statStages[i] & 0xF) << ((i - STAT_ATK - 4) * 4);
    }
    if ((u16)sig != (u16)sprite->sSig || (u16)sig2 != (u16)sprite->sSig2)
    {
        sprite->sSig = sig;
        sprite->sSig2 = sig2;
        DrawStrip(sprite);
    }
    sprite->x = hb->x - 32 + 16 + (IsOnPlayerSide(battler) ? 0 : 24);
    sprite->y = IsOnPlayerSide(battler) ? hb->y - 16 - 5 : hb->y + 16 + 5;
    sprite->x2 = hb->x2;
    sprite->y2 = hb->y2;
    sprite->invisible = hb->invisible || !sprite->sHasAny || !IsBattlerAlive(battler);
    partner->x = sprite->x + 32;
    partner->y = sprite->y;
    partner->x2 = sprite->x2;
    partner->y2 = sprite->y2;
    partner->invisible = sprite->invisible;
}

static const struct OamData sOam_StatStages = {
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(32x8),
    .size = SPRITE_SIZE(32x8),
    .priority = 1,
};

static const u8 sBlankTiles[8 * 32] = {0};

void AshenCreateStatStageSprites(u32 battler, u8 healthboxSpriteId)
{
    struct SpriteSheet sheet = {sBlankTiles, sizeof(sBlankTiles), TAG_STAT_STAGE_TILES + battler};
    struct SpritePalette pal = {sStatStagePal, TAG_STAT_STAGE_PAL};
    struct SpriteTemplate tmpl = {
        .tileTag = TAG_STAT_STAGE_TILES + battler,
        .paletteTag = TAG_STAT_STAGE_PAL,
        .oam = &sOam_StatStages,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCB_StatStages,
    };
    u8 a, b;

    if (GetSpriteTileStartByTag(TAG_STAT_STAGE_TILES + battler) == 0xFFFF)
        LoadSpriteSheet(&sheet);
    if (IndexOfSpritePaletteTag(TAG_STAT_STAGE_PAL) == 0xFF && LoadSpritePalette(&pal) == 0xFF)
        return;
    a = CreateSprite(&tmpl, 0, 0, 0);
    if (a == MAX_SPRITES)
        return;
    tmpl.callback = SpriteCB_StatStagePartner;
    b = CreateSprite(&tmpl, 0, 0, 0);
    if (b == MAX_SPRITES)
    {
        DestroySprite(&gSprites[a]);
        return;
    }
    gSprites[b].oam.tileNum += 4;
    gSprites[a].sBattler = battler;
    gSprites[a].sHealthbox = healthboxSpriteId;
    gSprites[a].sPartner = b;
    gSprites[a].sSig = -1;
    gSprites[a].sSig2 = -1;
    gSprites[a].invisible = TRUE;
    gSprites[b].invisible = TRUE;
    if (!(gBattleTypeFlags & (BATTLE_TYPE_TRAINER | BATTLE_TYPE_LINK | BATTLE_TYPE_SAFARI))
        && GetBattlerPosition(battler) == B_POSITION_OPPONENT_LEFT)
        CreateCatchSprites(battler, healthboxSpriteId);
}

// ---------------------------------------------------------------------------------------------------------------------
// CATCH ODDS: in a wild battle, a strip under the first foe's box (below its stat tags) reads "CATCH 34%": the chance
// that the ball on the R tab (the last one thrown) catches it right now.
#define TAG_CATCH_TILES 0xD7A8
u32 AshenCatchChance(u32 battler, u32 ball);
extern u16 gBallToDisplay;

#define sCatchPct data[3]
#define sCatchTimer data[4]

// CAUGHT MARKER (round 23): a small ember-and-parchment ball after the plate when this species is already caught,
// shown even without a ball in the bag. 'O' outline, 'R' ember top, 'W' parchment bottom.
static const char sOwnedBall[7][8] = {
    "..OOO..", ".ORRRO.", "ORRRRRO", "OOOWOOO", "OWWWWWO", ".OWWWO.", "..OOO..",
};

#define C_WHITE 6
#define C_BALL  7
#define C_DARK  8
#define NO_PCT  0xFF

static void DrawCatch(struct Sprite *sprite, u32 pct, bool32 owned)
{
    u8 pix[8 * STRIP_W];
    u8 tiles[8 * 32] ALIGNED(4);
    u32 i, j, x, w = 0;
    u8 col = pct >= 50 ? C_UP : (pct >= 15 ? C_EDGE + 1 : C_DOWN);
    memset(pix, C_CLEAR, sizeof(pix));
    if (pct != NO_PCT)
    {
        w = 4 * 5 + 3 + (pct >= 100 ? 3 : pct >= 10 ? 2 : 1) * 4 + 4 + 3;
        for (j = 0; j < 8; j++)
            for (i = 0; i < w; i++)
                if (!((j == 0 || j == 7) && (i == 0 || i == w - 1)))
                    pix[j * STRIP_W + i] = (j == 0 || j == 7 || i == 0 || i == w - 1) ? C_EDGE : C_BOX;
        x = 2;
        PutGlyph(pix, x, sGlyphs['C' - 'A'], col); x += 4;
        PutGlyph(pix, x, sGlyphs['A' - 'A'], col); x += 4;
        PutGlyph(pix, x, sGlyphs['T' - 'A'], col); x += 4;
        PutGlyph(pix, x, sGlyphs['C' - 'A'], col); x += 4;
        PutGlyph(pix, x, sGlyphH, col); x += 7;
        if (pct >= 100) { PutGlyph(pix, x, sNum[1], col); x += 4; }
        if (pct >= 10) { PutGlyph(pix, x, sNum[(pct / 10) % 10], col); x += 4; }
        PutGlyph(pix, x, sNum[pct % 10], col); x += 4;
        PutGlyph(pix, x, sPercent, col);
        w += 2;
    }
    if (owned)
    {
        for (j = 0; j < 7; j++)
            for (i = 0; i < 7; i++)
            {
                char c = sOwnedBall[j][i];
                if (c != '.')
                    pix[(j + 1) * STRIP_W + w + i] = c == 'O' ? C_DARK : c == 'R' ? C_BALL : C_WHITE;
            }
    }
    for (i = 0; i < 8; i++)
        for (j = 0; j < 8; j++)
            for (x = 0; x < 4; x++)
                tiles[i * 32 + j * 4 + x] = pix[j * STRIP_W + i * 8 + x * 2] | (pix[j * STRIP_W + i * 8 + x * 2 + 1] << 4);
    CpuCopy16(tiles, (void *)(OBJ_VRAM0 + sprite->sheetTileStart * TILE_SIZE_4BPP), sizeof(tiles));
}

static void SpriteCB_Catch(struct Sprite *sprite)
{
    struct Sprite *hb = &gSprites[sprite->sHealthbox];
    struct Sprite *partner = &gSprites[sprite->sPartner];
    u32 battler = sprite->sBattler;
    bool32 alive = IsBattlerAlive(battler);
    bool32 show = alive && gBallToDisplay != ITEM_NONE && CheckBagHasItem(gBallToDisplay, 1);

    if ((sprite->sCatchTimer++ & 7) == 0)
    {
        u32 pct = show ? AshenCatchChance(battler, gBallToDisplay) : NO_PCT;
        bool32 owned = alive && GetSetPokedexFlag(SpeciesToNationalPokedexNum(gBattleMons[battler].species), FLAG_GET_CAUGHT);
        u32 key;
        if (pct > 100)
            pct = NO_PCT;
        key = pct | (owned << 8);
        if (key != (u16)sprite->sCatchPct)
        {
            sprite->sCatchPct = key;
            DrawCatch(sprite, pct, owned);
        }
    }
    sprite->x = hb->x - 32 + 16 + 24;   // clear of the R ball tab, under the stat tags
    sprite->y = hb->y + 16 + 5 + 9;
    sprite->x2 = hb->x2;
    sprite->y2 = hb->y2;
    sprite->invisible = hb->invisible || !alive || (u16)sprite->sCatchPct == NO_PCT || (u16)sprite->sCatchPct == 0xFFFF;
    partner->x = sprite->x + 32;
    partner->y = sprite->y;
    partner->x2 = sprite->x2;
    partner->y2 = sprite->y2;
    partner->invisible = sprite->invisible;
}

static void CreateCatchSprites(u32 battler, u8 healthboxSpriteId)
{
    struct SpriteSheet sheet = {sBlankTiles, sizeof(sBlankTiles), TAG_CATCH_TILES};
    struct SpriteTemplate tmpl = {
        .tileTag = TAG_CATCH_TILES,
        .paletteTag = TAG_STAT_STAGE_PAL,
        .oam = &sOam_StatStages,
        .anims = gDummySpriteAnimTable,
        .images = NULL,
        .affineAnims = gDummySpriteAffineAnimTable,
        .callback = SpriteCB_Catch,
    };
    u8 a, b;
    if (GetSpriteTileStartByTag(TAG_CATCH_TILES) == 0xFFFF)
        LoadSpriteSheet(&sheet);
    a = CreateSprite(&tmpl, 0, 0, 0);
    if (a == MAX_SPRITES)
        return;
    tmpl.callback = SpriteCB_StatStagePartner;
    b = CreateSprite(&tmpl, 0, 0, 0);
    if (b == MAX_SPRITES)
    {
        DestroySprite(&gSprites[a]);
        return;
    }
    gSprites[b].oam.tileNum += 4;
    gSprites[a].sBattler = battler;
    gSprites[a].sHealthbox = healthboxSpriteId;
    gSprites[a].sPartner = b;
    gSprites[a].sCatchPct = 0xFFFF;
    gSprites[a].invisible = TRUE;
    gSprites[b].invisible = TRUE;
}
