// Ashen Requiem: AUTOSAVE. Arriving in one of our nine towns (an outdoor TOWN/CITY map of our group whose map section
// differs from the last outdoor map's) arms a save; it runs once the player stands still with nothing else going on
// (no script, menu, fade or movement), the same full save as START > SAVE, and a small "SAVED" badge shows at the top
// right ("SAVING..." while the flash is written, which holds the game for a second or two like START > SAVE, then
// "SAVED"). Coming back out of a building in the same town doesn't count, the same town
// saves again only after 5 minutes of play (so pacing over its edge doesn't), leaving the town before the save
// ran cancels it, and the first map after power-on (continue / new game) never saves. OPTION > AUTOSAVE turns it off
// (SaveBlock2 ashenAutosaveOff, old saves read ON). Nothing before the POKeDEX (story 3), and never over another file.
// No EWRAM data: this file sorts before ashen_harness.c.
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "main.h"
#include "new_game.h"
#include "overworld.h"
#include "palette.h"
#include "save.h"
#include "script.h"
#include "sprite.h"
#include "constants/game_stat.h"
#include "constants/maps.h"
#include "constants/rgb.h"
#include "constants/vars.h"
#include "data/ashen_autosave_gfx.h"

#define TAG_ASHEN_AUTOSAVE  0x1187
#define AUTOSAVE_SETTLE     20      // frames of standing still before the save
#define BADGE_FRAMES        120
#define AUTOSAVE_SAME_TOWN_MINUTES 5

static bool8 sAutoKnown;            // an outdoor map has loaded since power-on
static u8 sAutoLastSec;             // map section of the last outdoor map
static bool8 sAutoPending;
static u8 sAutoSettle;
static u8 sAutoStage;               // 1 = SAVING badge shown, save on the next frames
static u8 sSavedSec;                // the town saved last, and when (play-time minutes + 1; 0 = never)
static u32 sSavedAt;
static u8 sBadgeSpriteId;          // checked against the template before use

static bool32 IsOurTown(void)
{
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS))
        return FALSE;
    return gMapHeader.mapType == MAP_TYPE_TOWN || gMapHeader.mapType == MAP_TYPE_CITY;
}

// overworld.c: both map-load paths (warp and connection crossing)
void AshenAutosaveOnMapLoad(void)
{
    u8 sec;

    if (!IsMapTypeOutdoors(gMapHeader.mapType))
        return;
    sec = gMapHeader.regionMapSectionId;
    if (!sAutoKnown)
    {
        sAutoKnown = TRUE;
        sAutoPending = FALSE;
    }
    else if (sec != sAutoLastSec)
    {
        sAutoPending = IsOurTown();
        sAutoSettle = 0;
    }
    sAutoLastSec = sec;
}

static const struct SpriteSheet sBadgeSheet = {sAshenAutosaveGfx, sizeof(sAshenAutosaveGfx), TAG_ASHEN_AUTOSAVE};
static const struct SpritePalette sBadgePalette = {sAshenAutosavePal, TAG_ASHEN_AUTOSAVE};
static const struct OamData sBadgeOam = {
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(64x32),
    .size = SPRITE_SIZE(64x32),
    .priority = 0,
};
static void SpriteCB_AutosaveBadge(struct Sprite *sprite);
static const struct SpriteTemplate sBadgeTemplate = {
    .tileTag = TAG_ASHEN_AUTOSAVE,
    .paletteTag = TAG_ASHEN_AUTOSAVE,
    .oam = &sBadgeOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_AutosaveBadge,
};

#define bTimer  data[0]
#define bSaved  data[1]
#define bTile   data[2]

static void DestroyBadge(struct Sprite *sprite)
{
    DestroySprite(sprite);
    FreeSpriteTilesByTag(TAG_ASHEN_AUTOSAVE);
    FreeSpritePaletteByTag(TAG_ASHEN_AUTOSAVE);
    sBadgeSpriteId = MAX_SPRITES;
}

static void SpriteCB_AutosaveBadge(struct Sprite *sprite)
{
    // a menu or a battle took the screen: go now
    if (gMain.callback2 != CB2_Overworld)
    {
        DestroyBadge(sprite);
        return;
    }
    if (!sprite->bSaved)
    {
        // slide in from the right and hold until the save is done
        sprite->x2 = sprite->bTimer < 8 ? (8 - sprite->bTimer) * 8 : 0;
        if (sprite->bTimer < 8)
            sprite->bTimer++;
        return;
    }
    sprite->bTimer++;
    if (sprite->bTimer > BADGE_FRAMES - 8)
        sprite->x2 = (sprite->bTimer - (BADGE_FRAMES - 8)) * 8;
    else
        sprite->x2 = 0;
    if (sprite->bTimer >= BADGE_FRAMES)
        DestroyBadge(sprite);
}

static struct Sprite *GetBadge(void)
{
    if (sBadgeSpriteId < MAX_SPRITES && gSprites[sBadgeSpriteId].inUse
     && gSprites[sBadgeSpriteId].template == &sBadgeTemplate)
        return &gSprites[sBadgeSpriteId];
    return NULL;
}

// "SAVING..." (frame 0), slid in from the right
static void ShowBadge(void)
{
    struct Sprite *sprite = GetBadge();
    u8 id;

    if (sprite != NULL)
        DestroyBadge(sprite);
    if (LoadSpriteSheet(&sBadgeSheet) == 0)
        return;
    LoadSpritePalette(&sBadgePalette);
    // the pill is 58 px wide in the top 16 rows; x/y are the 64x32 sprite's centre
    id = CreateSprite(&sBadgeTemplate, DISPLAY_WIDTH - 61 + 32, 3 + 16, 0);
    if (id >= MAX_SPRITES)
    {
        FreeSpriteTilesByTag(TAG_ASHEN_AUTOSAVE);
        FreeSpritePaletteByTag(TAG_ASHEN_AUTOSAVE);
        return;
    }
    sBadgeSpriteId = id;
    gSprites[id].bTile = gSprites[id].oam.tileNum;
    gSprites[id].bTimer = 8;    // the save holds the game straight after, so no slide-in
}

// "SAVED" (frame 1) for two seconds, or gone at once if the save failed
static void FinishBadge(bool32 ok)
{
    struct Sprite *sprite = GetBadge();

    if (sprite == NULL)
        return;
    if (!ok)
    {
        DestroyBadge(sprite);
        return;
    }
    sprite->oam.tileNum = sprite->bTile + 32;   // 64x32 = 32 tiles per frame
    sprite->bSaved = TRUE;
    sprite->bTimer = 0;
    sprite->x2 = 0;
}

static bool32 SafeToSaveNow(void)
{
    if (gMain.callback2 != CB2_Overworld)
        return FALSE;
    if (ArePlayerFieldControlsLocked() || ScriptContext_IsEnabled())
        return FALSE;
    if (gPaletteFade.active)
        return FALSE;
    if (!IsPlayerStandingStill())
        return FALSE;
    return TRUE;
}

// overworld.c OverworldBasic
void AshenAutosaveUpdate(void)
{
    bool32 ok;

    if (sAutoStage != 0)
    {
        // the badge needs a couple of frames to reach the screen before the save holds the game
        if (++sAutoStage < 3)
            return;
        sAutoStage = 0;
        SaveMapView();
        IncrementGameStat(GAME_STAT_SAVED_GAME);
        ok = (TrySavingData(SAVE_NORMAL) == SAVE_STATUS_OK);
        FinishBadge(ok);
        UnlockPlayerFieldControls();
        return;
    }
    if (!sAutoPending)
        return;
    if (gSaveBlock2Ptr->ashenAutosaveOff || VarGet(VAR_ASHEN_STORY) < 3 || gDifferentSaveFile)
    {
        sAutoPending = FALSE;
        return;
    }
    if (!SafeToSaveNow())
    {
        sAutoSettle = 0;
        return;
    }
    if (++sAutoSettle < AUTOSAVE_SETTLE)
        return;

    sAutoPending = FALSE;
    sAutoSettle = 0;
    // stepping back and forth over a town's edge doesn't save every time: the same town again only after 5 minutes
    {
        u32 now = gSaveBlock2Ptr->playTimeHours * 60 + gSaveBlock2Ptr->playTimeMinutes + 1;
        if (sSavedAt != 0 && sSavedSec == gMapHeader.regionMapSectionId && now < sSavedAt + AUTOSAVE_SAME_TOWN_MINUTES)
            return;
        sSavedAt = now;
        sSavedSec = gMapHeader.regionMapSectionId;
    }
    LockPlayerFieldControls();      // stand still through the save
    ShowBadge();
    sAutoStage = 1;
}

// harness / tests: is a save waiting?
bool32 AshenAutosavePending(void)
{
    return sAutoPending || sAutoStage != 0;
}
