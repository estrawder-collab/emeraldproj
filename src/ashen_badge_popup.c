// Ashen Requiem: shows the badge the player has just won above the message box while the gym fanfare plays.
// special AshenShowBadgePopup (VAR_0x8004 = badge 1-10), special AshenHideBadgePopup.
// Art: tools/ashen/gen_badges.py -> graphics/ashen_badges/badges_big.png (32x32 per badge, stacked).
#include "global.h"
#include "decompress.h"
#include "event_data.h"
#include "sprite.h"
#include "palette.h"

#define TAG_ASHEN_BADGE 0x4A11
#define ASHEN_BADGE_COUNT 10

void AshenShowBadgePopup(void);
void AshenHideBadgePopup(void);

static const u32 sBadgesGfx[] = INCGFX_U32("graphics/ashen_badges/badges_big.png", ".4bpp");
static const u16 sBadgesPal[] = INCGFX_U16("graphics/ashen_badges/badges_big.png", ".gbapal");

static const struct OamData sBadgeOam =
{
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(32x32),
    .size = SPRITE_SIZE(32x32),
    .priority = 0,
};

static void SpriteCB_BadgeBob(struct Sprite *sprite)
{
    // a slow bob, two pixels up and down
    sprite->data[0]++;
    sprite->y2 = (sprite->data[0] / 16) % 4 == 1 ? -1 : (sprite->data[0] / 16) % 4 == 2 ? -2 : (sprite->data[0] / 16) % 4 == 3 ? -1 : 0;
}

static const struct SpriteTemplate sBadgeTemplate =
{
    .tileTag = TAG_ASHEN_BADGE,
    .paletteTag = TAG_ASHEN_BADGE,
    .oam = &sBadgeOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_BadgeBob,
};

void AshenHideBadgePopup(void)
{
    u32 i;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].template == &sBadgeTemplate)
            DestroySprite(&gSprites[i]);
    }
    FreeSpriteTilesByTag(TAG_ASHEN_BADGE);
    FreeSpritePaletteByTag(TAG_ASHEN_BADGE);
}

void AshenShowBadgePopup(void)
{
    u32 badge = gSpecialVar_0x8004;
    struct SpriteSheet sheet;
    struct SpritePalette pal = {sBadgesPal, TAG_ASHEN_BADGE};

    if (badge < 1 || badge > ASHEN_BADGE_COUNT)
        return;
    AshenHideBadgePopup();
    sheet.data = sBadgesGfx + (badge - 1) * (32 * 32 / 2) / 4;
    sheet.size = 32 * 32 / 2;
    sheet.tag = TAG_ASHEN_BADGE;
    LoadSpriteSheet(&sheet);
    LoadSpritePalette(&pal);
    CreateSprite(&sBadgeTemplate, DISPLAY_WIDTH / 2, 60, 0);
}
