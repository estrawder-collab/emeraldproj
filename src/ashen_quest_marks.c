// Ashen Requiem: QUEST MARKERS (round 23). A small parchment "!" bobs over a side-quest giver who has something waiting
// for you: a find not yet paid for (strays, prints, panels, dolls, candles, sirens, clocks, players, exhibits, safari
// photos), a returning line caught but not yet reported, or the last reward of a finished round. Recomputed every 16
// frames from the quest vars (tag 0x1186); not a decor sprite, so the decor budget leaves it alone.
// No EWRAM data (file sorts before ashen_harness.c).
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "fieldmap.h"
#include "overworld.h"
#include "sprite.h"
#include "constants/event_objects.h"
#include "constants/map_event_ids.h"
#include "constants/maps.h"
#include "constants/rgb.h"
#include "constants/vars.h"

u32 AshenLoadDecorPalette(const struct SpritePalette *palette); // ashen_field_embers.c
bool32 AshenDecorHasRoom(void);

static u32 CountUsedSprites(void)
{
    u32 i, n = 0;
    for (i = 0; i < MAX_SPRITES; i++)
        n += gSprites[i].inUse;
    return n;
}
bool32 AshenReturnHasUnpaid(void); // ashen_letters.c
u8 UpdateSpritePaletteWithTime(u8 paletteNum); // overworld.c

#define TAG_ASHEN_QUEST_MARK 0x1186

enum { MARK_FOUND_PAID, MARK_INES, MARK_RETURN, MARK_SKETCH, MARK_MURAL };
bool32 AshenSketchReady(void); // ashen_newcomers.c
bool32 AshenMuralReady(void); // ashen_mural.c

struct AshenQuestGiver {
    u16 map;
    u8 localId;
    u8 kind;
    u16 var;
};

static const struct AshenQuestGiver sAshenQuestGivers[] = {
    {MAP_SALTGATE_DOCKS,      LOCALID_STRAY_BRIGID,  MARK_FOUND_PAID, VAR_ASHEN_STRAYS},
    {MAP_LANTERNROW,          LOCALID_PHOTO_INES,    MARK_INES,       VAR_ASHEN_PHOTOS},
    {MAP_LANTERNROW,          LOCALID_BAND_PIM,      MARK_FOUND_PAID, VAR_ASHEN_BAND},
    {MAP_OLD_QUARTER,         LOCALID_GLASS_ODILE,   MARK_FOUND_PAID, VAR_ASHEN_GLASS},
    {MAP_OLD_QUARTER_HALL,         LOCALID_VIGIL_MERE,    MARK_FOUND_PAID, VAR_ASHEN_VIGIL},
    {MAP_OLD_QUARTER_HALL,         LOCALID_CLOCKS_IVO,    MARK_FOUND_PAID, VAR_ASHEN_CLOCKS},
    {MAP_GARDENSHADE_HALL,         LOCALID_TOY_HARTE,     MARK_FOUND_PAID, VAR_ASHEN_TOYS},
    {MAP_SKYWAY_HALL,              LOCALID_SIREN_TAMSIN,  MARK_FOUND_PAID, VAR_ASHEN_SIRENS},
    {MAP_HALCYON_SPIRE_MUSEUM, LOCALID_EXHIBIT_TOMAS, MARK_FOUND_PAID, VAR_ASHEN_EXHIBITS},
    {MAP_RUSTLINE_HALL,            LOCALID_RETURN_ODALYS, MARK_RETURN,     VAR_ASHEN_RETURN},
    {MAP_RUSTLINE_HALL,       LOCALID_CREW_BECK,     MARK_FOUND_PAID, VAR_ASHEN_CREW},
    {MAP_SALTGATE_DOCKS_HALL, LOCALID_SKETCH_WYNNE,  MARK_SKETCH,     VAR_ASHEN_SKETCHES},
    {MAP_OLD_RAIL_BRIDGE,     LOCALID_WEATHER_AUDRA, MARK_FOUND_PAID, VAR_ASHEN_WEATHER},
    {MAP_RUSTLINE_EAST_YARD,  LOCALID_MURAL_LUCE,    MARK_MURAL,      VAR_ASHEN_MURAL},
};

// bits 0-5 found, 8-13 paid, 14 done: something to collect when a find isn't paid, or all six are in without the prize
static bool32 FoundPaidWaiting(u16 v)
{
    u32 found = v & 0x3F, paid = (v >> 8) & 0x3F;
    if (found & ~paid)
        return TRUE;
    return found == 0x3F && !(v & 0x4000);
}

static bool32 GiverHasSomething(const struct AshenQuestGiver *g)
{
    switch (g->kind)
    {
    case MARK_FOUND_PAID:
        return FoundPaidWaiting(VarGet(g->var));
    case MARK_INES:
    {
        u16 taken = VarGet(VAR_ASHEN_SAFARI), paid = VarGet(VAR_ASHEN_SAFARI_PAID);
        if (FoundPaidWaiting(VarGet(g->var)))
            return TRUE;
        if ((taken & 0x1000) && ((taken & 0xFFF) & ~(paid & 0xFFF)))
            return TRUE;
        return (taken & 0x1000) && (taken & 0xFFF) == 0xFFF && !(taken & 0x2000);
    }
    case MARK_RETURN:
        return AshenReturnHasUnpaid();
    case MARK_SKETCH:
        return AshenSketchReady();
    case MARK_MURAL:
        return AshenMuralReady();
    }
    return FALSE;
}

// 8x16: parchment bubble with an ember "!", dark outline
static const u32 sMarkGfx[] = {
    0x00111110, 0x01222221, 0x01223221, 0x01223221, 0x01223221, 0x01223221, 0x01222221, 0x01223221,
    0x01222221, 0x00111110, 0x00011000, 0x00010000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
};
static const u16 sMarkPal[16] = {RGB(0, 0, 0), RGB(6, 4, 4), RGB(30, 28, 22), RGB(29, 11, 4)};
static const struct SpriteSheet sMarkSheet = {sMarkGfx, sizeof(sMarkGfx), TAG_ASHEN_QUEST_MARK};
static const struct SpritePalette sMarkPalette = {sMarkPal, TAG_ASHEN_QUEST_MARK};
static const struct OamData sMarkOam = {
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(8x16),
    .size = SPRITE_SIZE(8x16),
    .priority = 1,
};
static void SpriteCB_QuestMark(struct Sprite *sprite);
static const struct SpriteTemplate sMarkTemplate = {
    .tileTag = TAG_ASHEN_QUEST_MARK,
    .paletteTag = TAG_ASHEN_QUEST_MARK,
    .oam = &sMarkOam,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_QuestMark,
};

#define mGiver  data[0]
#define mObj    data[1]
#define mLive   data[2]
#define mTimer  data[3]

static u8 sQuestMarkTimer;
static u16 sQuestMarkWanted; // bit per giver: on this map and has something

static void SpriteCB_QuestMark(struct Sprite *sprite)
{
    struct ObjectEvent *obj = &gObjectEvents[sprite->mObj];
    struct Sprite *os;
    if (!(sQuestMarkWanted & (1 << sprite->mGiver)) || !obj->active || obj->spriteId >= MAX_SPRITES)
    {
        DestroySprite(sprite);
        return;
    }
    os = &gSprites[obj->spriteId];
    sprite->x = os->x;
    sprite->y = os->y - 18;
    sprite->x2 = os->x2;
    sprite->y2 = os->y2 + ((++sprite->mTimer >> 4) & 1);
    sprite->invisible = os->invisible;
}

void AshenQuestMarksUpdate(void)
{
    u32 i, k;
    u8 objIds[ARRAY_COUNT(sAshenQuestGivers)];
    if (++sQuestMarkTimer < 16)
        return;
    sQuestMarkTimer = 0;
    sQuestMarkWanted = 0;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALTGATE_DOCKS))
        return;
    for (k = 0; k < ARRAY_COUNT(sAshenQuestGivers); k++)
    {
        const struct AshenQuestGiver *g = &sAshenQuestGivers[k];
        if (MAP_NUM(g->map) != gSaveBlock1Ptr->location.mapNum)
            continue;
        objIds[k] = GetObjectEventIdByLocalIdAndMap(g->localId, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup);
        if (objIds[k] < OBJECT_EVENTS_COUNT && GiverHasSomething(g))
            sQuestMarkWanted |= 1 << k;
    }
    for (k = 0; k < ARRAY_COUNT(sAshenQuestGivers); k++)
    {
        u8 spriteId;
        if (!(sQuestMarkWanted & (1 << k)))
            continue;
        for (i = 0; i < MAX_SPRITES; i++)
            if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_QuestMark && gSprites[i].mGiver == (s16)k)
                break;
        if (i < MAX_SPRITES)
            continue;
        if (GetSpriteTileStartByTag(TAG_ASHEN_QUEST_MARK) == 0xFFFF && LoadSpriteSheet(&sMarkSheet) == 0)
            return;
        if (IndexOfSpritePaletteTag(TAG_ASHEN_QUEST_MARK) == 0xFF)
        {
            if (AshenLoadDecorPalette(&sMarkPalette) == 0xFF)
                return;
            UpdateSpritePaletteWithTime(IndexOfSpritePaletteTag(TAG_ASHEN_QUEST_MARK));
        }
        if (CountUsedSprites() > 58) // it means something: not a decor sprite, but leaves room for the game's own
            return;
        spriteId = CreateSpriteUnchecked(&sMarkTemplate, 0, 0, 1);
        if (spriteId == MAX_SPRITES)
            return;
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        gSprites[spriteId].mGiver = k;
        gSprites[spriteId].mObj = objIds[k];
        SpriteCB_QuestMark(&gSprites[spriteId]);
    }
}
