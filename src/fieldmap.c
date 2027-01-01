#include "global.h"
#include "battle_pyramid.h"
#include "bg.h"
#include "decompress.h"
#include "fieldmap.h"
#include "fldeff.h"
#include "fldeff_misc.h"
#include "frontier_util.h"
#include "menu.h"
#include "mirage_tower.h"
#include "overworld.h"
#include "palette.h"
#include "field_weather.h"
#include "task.h"
#include "pokenav.h"
#include "script.h"
#include "secret_base.h"
#include "trainer_hill.h"
#include "tv.h"
#include "constants/rgb.h"
#include "constants/layouts.h"
#include "constants/map_groups.h"
#include "constants/metatile_behaviors.h"
#include "constants/metatile_behaviors_frlg.h"
#include "wild_encounter.h"
#include "tilesets.h"
#include "event_data.h"

// Ashen Requiem: a connected map's strip is drawn with the current map's tilesets. Where the two maps' secondary
// tilesets differ, its secondary metatiles are swapped for look-alikes (tools/ashen/gen_border_subst.py).
struct AshenBorderSubst
{
    const struct Tileset *current;
    const struct Tileset *neighbour;
    const u16 (*pairs)[2];
    u16 count;
};
#include "data/ashen_border_subst.h"
#include "data/ashen_edge_extend.h"

struct AshenBorderRect
{
    s16 x, y, width, height;
    const struct AshenBorderSubst *subst;
};
static EWRAM_DATA struct AshenBorderRect sAshenBorderRects[4] = {0};
static EWRAM_DATA u8 sAshenBorderRectCount = 0;
static EWRAM_DATA const struct MapLayout *sAshenBorderLayout = NULL;

struct ConnectionFlags
{
    u8 south:1;
    u8 north:1;
    u8 west:1;
    u8 east:1;
};

EWRAM_DATA u16 ALIGNED(4) sBackupMapData[MAX_MAP_DATA_SIZE] = {0};
EWRAM_DATA struct MapHeader gMapHeader = {0};
EWRAM_DATA struct Camera gCamera = {0};
EWRAM_DATA static struct ConnectionFlags sMapConnectionFlags = {0};

COMMON_DATA struct BackupMapLayout gBackupMapLayout = {0};

static const struct ConnectionFlags sDummyConnectionFlags = {0};

static void InitMapLayoutData(const struct MapHeader *mapHeader);
static void InitBackupMapLayoutData(const u16 *map, u16 width, u16 height);
static void FillSouthConnection(struct MapHeader const *mapHeader, struct MapHeader const *connectedMapHeader, s32 offset);
static void FillNorthConnection(struct MapHeader const *mapHeader, struct MapHeader const *connectedMapHeader, s32 offset);
static void FillWestConnection(struct MapHeader const *mapHeader, struct MapHeader const *connectedMapHeader, s32 offset);
static void FillEastConnection(struct MapHeader const *mapHeader, struct MapHeader const *connectedMapHeader, s32 offset);
static void InitBackupMapLayoutConnections(const struct MapHeader *mapHeader);
static void LoadSavedMapView(void);
static bool8 SkipCopyingMetatileFromSavedMap(u16 *mapBlock, u16 mapWidth, u8 yMode);
static const struct MapConnection *GetIncomingConnection(enum Connection direction, s32 x, s32 y);
static bool8 IsPosInIncomingConnectingMap(enum Connection direction, s32 x, s32 y, const struct MapConnection *connection);
static bool8 IsCoordInIncomingConnectingMap(s32 coord, s32 srcMax, s32 destMax, s32 offset);

static inline u16 GetBorderBlockAt(int x, int y)
{
    const struct MapLayout *mapLayout = gMapHeader.mapLayout;

    if (mapLayout->isFrlg)
    {
        s32 xprime;
        s32 yprime;

        xprime = x - MAP_OFFSET;
        xprime += 8 * mapLayout->borderWidth;
        xprime %= mapLayout->borderWidth;

        yprime = y - MAP_OFFSET;
        yprime += 8 * mapLayout->borderHeight;
        yprime %= mapLayout->borderHeight;

        return mapLayout->border[xprime + yprime * mapLayout->borderWidth] | MAPGRID_COLLISION_MASK;
    }

    int i = (x + 1) & 1;
    i += ((y + 1) & 1) * 2;
    return gMapHeader.mapLayout->border[i] | MAPGRID_IMPASSABLE;
}

#define AreCoordsWithinMapGridBounds(x, y) (x >= 0 && x < gBackupMapLayout.width && y >= 0 && y < gBackupMapLayout.height)

#define GetMapGridBlockAt(x, y) (AreCoordsWithinMapGridBounds(x, y) ? gBackupMapLayout.map[x + gBackupMapLayout.width * y] : GetBorderBlockAt(x, y))

// Masks/shifts for metatile attributes
// This is the format of the data stored in each data/tilesets/*/*/metatile_attributes.bin file
static const u32 sMetatileAttrMasks[METATILE_ATTRIBUTE_COUNT] = {
    [METATILE_ATTRIBUTE_BEHAVIOR]       = METATILE_ATTR_BEHAVIOR_MASK_FRLG, // Bits 0-8
    [METATILE_ATTRIBUTE_TERRAIN]        = 0x00003e00, // Bits 9-13
    [METATILE_ATTRIBUTE_2]              = 0x0003c000, // Bits 14-17
    [METATILE_ATTRIBUTE_3]              = 0x00fc0000, // Bits 18-23
    [METATILE_ATTRIBUTE_ENCOUNTER_TYPE] = 0x07000000, // Bits 24-26
    [METATILE_ATTRIBUTE_5]              = 0x18000000, // Bits 27-28
    [METATILE_ATTRIBUTE_LAYER_TYPE]     = METATILE_ATTR_LAYER_MASK_FRLG, // Bits 29-30
    [METATILE_ATTRIBUTE_7]              = 0x80000000  // Bit  31
};

static const u8 sMetatileAttrShifts[METATILE_ATTRIBUTE_COUNT] = {
    [METATILE_ATTRIBUTE_BEHAVIOR]       = METATILE_ATTR_BEHAVIOR_SHIFT_FRLG,
    [METATILE_ATTRIBUTE_TERRAIN]        = 9,
    [METATILE_ATTRIBUTE_2]              = 14,
    [METATILE_ATTRIBUTE_3]              = 18,
    [METATILE_ATTRIBUTE_ENCOUNTER_TYPE] = 24,
    [METATILE_ATTRIBUTE_5]              = 27,
    [METATILE_ATTRIBUTE_LAYER_TYPE]     = METATILE_ATTR_LAYER_SHIFT_FRLG,
    [METATILE_ATTRIBUTE_7]              = 31
};

static const u32 sMetatileAttrMasksEmerald[METATILE_ATTRIBUTE_COUNT] = {

    [METATILE_ATTRIBUTE_BEHAVIOR]       = METATILE_ATTR_BEHAVIOR_MASK,
    [METATILE_ATTRIBUTE_TERRAIN]        = 0xFFFFFFFF,
    [METATILE_ATTRIBUTE_2]              = 0xFFFFFFFF,
    [METATILE_ATTRIBUTE_3]              = 0xFFFFFFFF,
    [METATILE_ATTRIBUTE_ENCOUNTER_TYPE] = 0xFFFFFFFF,
    [METATILE_ATTRIBUTE_5]              = 0xFFFFFFFF,
    [METATILE_ATTRIBUTE_LAYER_TYPE]     = METATILE_ATTR_LAYER_MASK,
    [METATILE_ATTRIBUTE_7]              = 0xFFFFFFFF
};

static const u8 sMetatileAttrShiftsEmerald[METATILE_ATTRIBUTE_COUNT] = {

    [METATILE_ATTRIBUTE_BEHAVIOR]       = METATILE_ATTR_BEHAVIOR_SHIFT,
    [METATILE_ATTRIBUTE_TERRAIN]        = 0,
    [METATILE_ATTRIBUTE_2]              = 0,
    [METATILE_ATTRIBUTE_3]              = 0,
    [METATILE_ATTRIBUTE_ENCOUNTER_TYPE] = 0,
    [METATILE_ATTRIBUTE_5]              = 0,
    [METATILE_ATTRIBUTE_LAYER_TYPE]     = METATILE_ATTR_LAYER_SHIFT,
    [METATILE_ATTRIBUTE_7]              = 0
};

const struct MapHeader *const GetMapHeaderFromConnection(const struct MapConnection *connection)
{
    return Overworld_GetMapHeaderByGroupAndId(connection->mapGroup, connection->mapNum);
}

void InitMap(void)
{
    InitMapLayoutData(&gMapHeader);
    SetOccupiedSecretBaseEntranceMetatiles(gMapHeader.events);
    RunOnLoadMapScript();
}

void InitMapFromSavedGame(void)
{
    InitMapLayoutData(&gMapHeader);
    InitSecretBaseAppearance(FALSE);
    SetOccupiedSecretBaseEntranceMetatiles(gMapHeader.events);
    LoadSavedMapView();
    RunOnLoadMapScript();
    UpdateTVScreensOnMap(gBackupMapLayout.width, gBackupMapLayout.height);
}

void InitBattlePyramidMap(bool8 setPlayerPosition)
{
    CpuFastFill16(MAPGRID_UNDEFINED, sBackupMapData, sizeof(sBackupMapData));
    GenerateBattlePyramidFloorLayout(sBackupMapData, setPlayerPosition);
    sAshenBorderRectCount = 0;
}

void InitTrainerHillMap(void)
{
    CpuFastFill16(MAPGRID_UNDEFINED, sBackupMapData, sizeof(sBackupMapData));
    GenerateTrainerHillFloorLayout(sBackupMapData);
    sAshenBorderRectCount = 0;
}

static void InitMapLayoutData(const struct MapHeader *mapHeader)
{
    const struct MapLayout *mapLayout = mapHeader->mapLayout;
    CpuFastFill16(MAPGRID_UNDEFINED, sBackupMapData, sizeof(sBackupMapData));

    gBackupMapLayout.map = sBackupMapData;
    gBackupMapLayout.width = mapLayout->width + MAP_OFFSET_W;
    gBackupMapLayout.height = mapLayout->height + MAP_OFFSET_H;

    if (gBackupMapLayout.width * gBackupMapLayout.height > MAX_MAP_DATA_SIZE)
        return;

    InitBackupMapLayoutData(mapLayout->map, mapLayout->width, mapLayout->height);
    InitBackupMapLayoutConnections(mapHeader);
}

static void InitBackupMapLayoutData(const u16 *map, u16 width, u16 height)
{
    u16 *dest;
    s32 y;
    dest = gBackupMapLayout.map;
    dest += gBackupMapLayout.width * MAP_OFFSET + MAP_OFFSET;
    for (y = 0; y < height; y++)
    {
        CpuCopy16(map, dest, width * 2);
        dest += width + MAP_OFFSET_W;
        map += width;
    }
}

static void InitBackupMapLayoutConnections(const struct MapHeader *mapHeader)
{
    s32 count, i, offset;
    const struct MapConnection *connection;
    const struct MapHeader *cMap;

    sAshenBorderRectCount = 0;
    sAshenBorderLayout = mapHeader->mapLayout;
    if (!mapHeader->connections)
        return;

    count = mapHeader->connections->count;
    connection = mapHeader->connections->connections;
    sMapConnectionFlags = sDummyConnectionFlags;
    for (i = 0; i < count; i++, connection++)
    {
        cMap = GetMapHeaderFromConnection(connection);
        offset = connection->offset;
        switch (connection->direction)
        {
        case CONNECTION_SOUTH:
            FillSouthConnection(mapHeader, cMap, offset);
            sMapConnectionFlags.south = TRUE;
            break;
        case CONNECTION_NORTH:
            FillNorthConnection(mapHeader, cMap, offset);
            sMapConnectionFlags.north = TRUE;
            break;
        case CONNECTION_WEST:
            FillWestConnection(mapHeader, cMap, offset);
            sMapConnectionFlags.west = TRUE;
            break;
        case CONNECTION_EAST:
            FillEastConnection(mapHeader, cMap, offset);
            sMapConnectionFlags.east = TRUE;
            break;
        }
    }
}

static void FillConnection(s32 x, s32 y, const struct MapHeader *connectedMapHeader, s32 x2, s32 y2, s32 width, s32 height)
{
    s32 i;
    const u16 *src;
    u16 *dest;
    s32 mapWidth;

    if (sAshenBorderLayout != NULL && sAshenBorderRectCount < ARRAY_COUNT(sAshenBorderRects)
     && connectedMapHeader->mapLayout->secondaryTileset != sAshenBorderLayout->secondaryTileset)
    {
        for (i = 0; i < (s32)ARRAY_COUNT(sAshenBorderSubst); i++)
        {
            if (sAshenBorderSubst[i].current == sAshenBorderLayout->secondaryTileset
             && sAshenBorderSubst[i].neighbour == connectedMapHeader->mapLayout->secondaryTileset)
            {
                struct AshenBorderRect *r = &sAshenBorderRects[sAshenBorderRectCount++];
                r->x = x;
                r->y = y;
                r->width = width;
                r->height = height;
                r->subst = &sAshenBorderSubst[i];
                break;
            }
        }
    }

    mapWidth = connectedMapHeader->mapLayout->width;
    src = &connectedMapHeader->mapLayout->map[mapWidth * y2 + x2];
    dest = &gBackupMapLayout.map[gBackupMapLayout.width * y + x];

    for (i = 0; i < height; i++)
    {
        CpuCopy16(src, dest, width * 2);
        dest += gBackupMapLayout.width;
        src += mapWidth;
    }
}

static void FillSouthConnection(const struct MapHeader *mapHeader, const struct MapHeader *connectedMapHeader, s32 offset)
{
    s32 x, y;
    s32 x2;
    s32 width;
    s32 cWidth;

    if (!connectedMapHeader)
        return;

    cWidth = connectedMapHeader->mapLayout->width;
    x = offset + MAP_OFFSET;
    y = mapHeader->mapLayout->height + MAP_OFFSET;
    if (x < 0)
    {
        x2 = -x;
        x += cWidth;
        if (x < gBackupMapLayout.width)
            width = x;
        else
            width = gBackupMapLayout.width;
        x = 0;
    }
    else
    {
        x2 = 0;
        if (x + cWidth < gBackupMapLayout.width)
            width = cWidth;
        else
            width = gBackupMapLayout.width - x;
    }

    FillConnection(x, y, connectedMapHeader, x2, /*y2*/ 0, width, /*height*/ MAP_OFFSET);
}

static void FillNorthConnection(const struct MapHeader *mapHeader, const struct MapHeader *connectedMapHeader, s32 offset)
{
    s32 x;
    s32 x2, y2;
    s32 width;
    s32 cWidth, cHeight;

    if (!connectedMapHeader)
        return;

    cWidth = connectedMapHeader->mapLayout->width;
    cHeight = connectedMapHeader->mapLayout->height;
    x = offset + MAP_OFFSET;
    y2 = cHeight - MAP_OFFSET;
    if (x < 0)
    {
        x2 = -x;
        x += cWidth;
        if (x < gBackupMapLayout.width)
            width = x;
        else
            width = gBackupMapLayout.width;
        x = 0;
    }
    else
    {
        x2 = 0;
        if (x + cWidth < gBackupMapLayout.width)
            width = cWidth;
        else
            width = gBackupMapLayout.width - x;
    }

    FillConnection(x, /*y*/ 0, connectedMapHeader, x2, y2, width, /*height*/ MAP_OFFSET);
}

static void FillWestConnection(const struct MapHeader *mapHeader, const struct MapHeader *connectedMapHeader, s32 offset)
{
    s32 y;
    s32 x2, y2;
    s32 height;
    s32 cWidth, cHeight;

    if (!connectedMapHeader)
        return;

    cWidth = connectedMapHeader->mapLayout->width;
    cHeight = connectedMapHeader->mapLayout->height;
    y = offset + MAP_OFFSET;
    x2 = cWidth - MAP_OFFSET;
    if (y < 0)
    {
        y2 = -y;
        if (y + cHeight < gBackupMapLayout.height)
            height = y + cHeight;
        else
            height = gBackupMapLayout.height;
        y = 0;
    }
    else
    {
        y2 = 0;
        if (y + cHeight < gBackupMapLayout.height)
            height = cHeight;
        else
            height = gBackupMapLayout.height - y;
    }

    FillConnection(/*x*/ 0, y, connectedMapHeader, x2, y2, /*width*/ MAP_OFFSET, height);
}

static void FillEastConnection(const struct MapHeader *mapHeader, const struct MapHeader *connectedMapHeader, s32 offset)
{
    s32 x, y;
    s32 y2;
    s32 height;
    s32 cHeight;
    if (!connectedMapHeader)
        return;

    cHeight = connectedMapHeader->mapLayout->height;
    x = mapHeader->mapLayout->width + MAP_OFFSET;
    y = offset + MAP_OFFSET;
    if (y < 0)
    {
        y2 = -y;
        if (y + cHeight < gBackupMapLayout.height)
            height = y + cHeight;
        else
            height = gBackupMapLayout.height;
        y = 0;
    }
    else
    {
        y2 = 0;
        if (y + cHeight < gBackupMapLayout.height)
            height = cHeight;
        else
            height = gBackupMapLayout.height - y;
    }

    FillConnection(x, y, connectedMapHeader, /*x2*/ 0, y2, /*width*/ MAP_OFFSET + 1, height);
}

u8 MapGridGetElevationAt(s32 x, s32 y)
{
    u16 block = GetMapGridBlockAt(x, y);

    if (block == MAPGRID_UNDEFINED)
        return 0;

    return UNPACK_ELEVATION(block);
}

u8 MapGridGetCollisionAt(s32 x, s32 y)
{
    u16 block = GetMapGridBlockAt(x, y);

    if (block == MAPGRID_UNDEFINED)
        return 1;

    return UNPACK_COLLISION(block);
}

u32 GetNumTilesInPrimary(struct MapLayout const *mapLayout)
{
    return mapLayout->isFrlg ? NUM_TILES_IN_PRIMARY_FRLG : NUM_TILES_IN_PRIMARY;
}

u32 GetNumMetatilesInPrimary(struct MapLayout const *mapLayout)
{
    return mapLayout->isFrlg ? NUM_METATILES_IN_PRIMARY_FRLG : NUM_METATILES_IN_PRIMARY;
}

u32 GetNumPalsInPrimary(struct MapLayout const *mapLayout)
{
    return mapLayout->isFrlg ? NUM_PALS_IN_PRIMARY_FRLG : NUM_PALS_IN_PRIMARY;
}

// Ashen Requiem: the look-alike for a cell in a connected map's strip (see gen_border_subst.py)
static u32 AshenBorderMetatile(s32 x, s32 y, u32 metatileId)
{
    s32 i, lo, hi, mid;

    if (metatileId < NUM_METATILES_IN_PRIMARY)
        return metatileId;
    for (i = sAshenBorderRectCount - 1; i >= 0; i--)
    {
        const struct AshenBorderRect *r = &sAshenBorderRects[i];
        if (x < r->x || y < r->y || x >= r->x + r->width || y >= r->y + r->height)
            continue;
        lo = 0;
        hi = r->subst->count - 1;
        while (lo <= hi)
        {
            mid = (lo + hi) / 2;
            if (r->subst->pairs[mid][0] == metatileId)
                return r->subst->pairs[mid][1];
            if (r->subst->pairs[mid][0] < metatileId)
                lo = mid + 1;
            else
                hi = mid - 1;
        }
        return metatileId;
    }
    return metatileId;
}

// Ashen Requiem: past an edge whose vanilla connection we cut, keep drawing the edge (gen_edge_extend.py) instead of
// the border block, so a beach or a river doesn't stop in a straight line against open sea or a wall of trees.
// Visual only: those cells stay MAPGRID_UNDEFINED, so collision there is unchanged (blocked).
static u32 AshenEdgeMetatile(s32 x, s32 y)
{
    const struct MapLayout *layout = gMapHeader.mapLayout;
    s32 mx = x - MAP_OFFSET, my = y - MAP_OFFSET;
    s32 w = layout->width, h = layout->height;
    u32 i, side, k, pos;

    if (my < 0 || my >= h)
    {
        side = (my < 0) ? ASHEN_EDGE_UP : ASHEN_EDGE_DOWN;
        k = (my < 0) ? -my - 1 : my - h;
        pos = (mx < 0) ? 0 : (mx >= w ? w - 1 : mx);
    }
    else if (mx < 0 || mx >= w)
    {
        side = (mx < 0) ? ASHEN_EDGE_LEFT : ASHEN_EDGE_RIGHT;
        k = (mx < 0) ? -mx - 1 : mx - w;
        pos = my;
    }
    else
    {
        return MAPGRID_UNDEFINED;
    }
    if (k >= ASHEN_EDGE_DEPTH)
        return MAPGRID_UNDEFINED;
    for (i = 0; i < ARRAY_COUNT(sAshenEdgeStrips); i++)
    {
        const struct AshenEdgeStrip *strip = &sAshenEdgeStrips[i];
        if (strip->layoutId == gMapHeader.mapLayoutId && strip->side == side && pos < strip->length)
            return strip->cells[pos * ASHEN_EDGE_DEPTH + k];
    }
    return MAPGRID_UNDEFINED;
}

u32 MapGridGetMetatileIdAt(s32 x, s32 y)
{
    s32 block = GetMapGridBlockAt(x, y);

    if (block == MAPGRID_UNDEFINED)
    {
        u32 edge = AshenEdgeMetatile(x, y);
        if (edge != MAPGRID_UNDEFINED)
            return edge;
        return GetBorderBlockAt(x, y) & MAPGRID_METATILE_ID_MASK;
    }

    if (sAshenBorderRectCount != 0
     && (x < MAP_OFFSET || y < MAP_OFFSET
      || x >= gBackupMapLayout.width - (MAP_OFFSET_W - MAP_OFFSET) || y >= gBackupMapLayout.height - (MAP_OFFSET_H - MAP_OFFSET)))
        return AshenBorderMetatile(x, y, UNPACK_METATILE(block));

    return UNPACK_METATILE(block);
}

u32 MapGridGetMetatileAttributeAt(s16 x, s16 y, u8 attributeType)
{
    u16 metatileId = MapGridGetMetatileIdAt(x, y);
    return GetAttributeByMetatileIdAndMapLayout(metatileId, attributeType, gMapHeader.mapLayout->isFrlg);
}

u32 MapGridGetMetatileBehaviorAt(s32 x, s32 y)
{
    return MapGridGetMetatileAttributeAt(x, y, METATILE_ATTRIBUTE_BEHAVIOR);
}

u8 MapGridGetMetatileLayerTypeAt(s32 x, s32 y)
{
    return MapGridGetMetatileAttributeAt(x, y, METATILE_ATTRIBUTE_LAYER_TYPE);
}

void MapGridSetMetatileIdAt(s32 x, s32 y, u16 metatile)
{
    if (AreCoordsWithinMapGridBounds(x, y))
    {
        // Elevation is ignored in the argument, but copy metatile ID and collision
        gBackupMapLayout.map[x + y * gBackupMapLayout.width] &= MAPGRID_ELEVATION_MASK;
        gBackupMapLayout.map[x + y * gBackupMapLayout.width] |= metatile & ~MAPGRID_ELEVATION_MASK;
    }
}

void MapGridSetMetatileEntryAt(s32 x, s32 y, u16 metatile)
{
    if (AreCoordsWithinMapGridBounds(x, y))
    {
        gBackupMapLayout.map[x + gBackupMapLayout.width * y] = metatile;
    }
}

u32 ExtractMetatileAttribute(u32 attributes, u8 attributeType, bool32 isFrlg)
{
    if (attributeType >= METATILE_ATTRIBUTE_COUNT) // Check for METATILE_ATTRIBUTES_ALL
        return attributes;

    if (isFrlg)
        return (attributes & sMetatileAttrMasks[attributeType]) >> sMetatileAttrShifts[attributeType];

    return (attributes & sMetatileAttrMasksEmerald[attributeType]) >> sMetatileAttrShiftsEmerald[attributeType];
}

static u32 GetAttributeByMetatileIdAndMapLayoutFrlg(u16 metatile, u8 attributeType)
{
    u32 attribute;
    if (metatile < GetNumMetatilesInPrimary(gMapHeader.mapLayout))
    {
        const u32 *attributes = (const u32*)gMapHeader.mapLayout->primaryTileset->metatileAttributes;
        attribute = attributes[metatile];
    }
    else if (metatile < NUM_METATILES_TOTAL)
    {
        const u32 *attributes = (const u32*) gMapHeader.mapLayout->secondaryTileset->metatileAttributes;
        metatile -= GetNumMetatilesInPrimary(gMapHeader.mapLayout);
        attribute = attributes[metatile];
    }
    else
    {
        return MB_INVALID;
    }

    return ExtractMetatileAttribute(attribute, attributeType, TRUE);
}

u32 GetAttributeByMetatileIdAndMapLayout(u16 metatile, u8 attributeType, bool32 isFrlg)
{
    u32 attribute;

    if (isFrlg)
        return GetAttributeByMetatileIdAndMapLayoutFrlg(metatile, attributeType);

    if (metatile < GetNumMetatilesInPrimary(gMapHeader.mapLayout))
    {
        const u16 *attributes = (const u16*)gMapHeader.mapLayout->primaryTileset->metatileAttributes;
        attribute = attributes[metatile];
    }
    else if (metatile < NUM_METATILES_TOTAL)
    {
        const u16 *attributes = (const u16*)gMapHeader.mapLayout->secondaryTileset->metatileAttributes;
        metatile -= GetNumMetatilesInPrimary(gMapHeader.mapLayout);
        attribute = attributes[metatile];
    }
    else
    {
        return MB_INVALID;
    }

    return ExtractMetatileAttribute(attribute, attributeType, FALSE);
}

void SaveMapView(void)
{
    s32 i, j;
    s32 x, y;
    u16 *mapView;
    s32 width;
    mapView = gSaveBlock1Ptr->mapView;
    width = gBackupMapLayout.width;
    x = gSaveBlock1Ptr->pos.x;
    y = gSaveBlock1Ptr->pos.y;
    for (i = y; i < y + MAP_OFFSET_H; i++)
    {
        for (j = x; j < x + MAP_OFFSET_W; j++)
            *mapView++ = sBackupMapData[width * i + j];
    }
}

static bool32 SavedMapViewIsEmpty(void)
{
    u16 i;
    u32 marker = 0;

#ifndef UBFIX
    for (i = 0; i < sizeof(gSaveBlock1Ptr->mapView); i++)
        marker |= gSaveBlock1Ptr->mapView[i];
#else
    for (i = 0; i < ARRAY_COUNT(gSaveBlock1Ptr->mapView); i++)
        marker |= gSaveBlock1Ptr->mapView[i];
#endif


    if (marker == 0)
        return TRUE;
    else
        return FALSE;
}

static void ClearSavedMapView(void)
{
    CpuFill16(0, gSaveBlock1Ptr->mapView, sizeof(gSaveBlock1Ptr->mapView));
}

static void LoadSavedMapView(void)
{
    u8 yMode;
    s32 i, j;
    s32 x, y;
    u16 *mapView;
    s32 width;
    mapView = gSaveBlock1Ptr->mapView;
    if (SavedMapViewIsEmpty())
        return;

    width = gBackupMapLayout.width;
    x = gSaveBlock1Ptr->pos.x;
    y = gSaveBlock1Ptr->pos.y;
    for (i = y; i < y + MAP_OFFSET_H; i++)
    {
        if (i == y && i != 0)
            yMode = 0;
        else if (i == y + MAP_OFFSET_H - 1 && i != gMapHeader.mapLayout->height - 1)
            yMode = 1;
        else
            yMode = 0xFF;

        for (j = x; j < x + MAP_OFFSET_W; j++)
        {
            if (!SkipCopyingMetatileFromSavedMap(&sBackupMapData[j + width * i], width, yMode))
                sBackupMapData[j + width * i] = *mapView;
            mapView++;
        }
    }
    for (j = x; j < x + MAP_OFFSET_W; j++)
    {
        if (y != 0)
            FixLongGrassMetatilesWindowTop(j, y - 1);
        if (i < gMapHeader.mapLayout->height - 1)
            FixLongGrassMetatilesWindowBottom(j, y + MAP_OFFSET_H - 1);
    }
    ClearSavedMapView();
}

static void MoveMapViewToBackup(enum Connection direction)
{
    s32 width;
    s32 x0, y0;
    s32 x2, y2;
    s32 x, y;
    s32 i, j;

    u16 *mapView = gSaveBlock1Ptr->mapView;
    
    width = gBackupMapLayout.width;
    i = 0;
    j = 0;
    x0 = gSaveBlock1Ptr->pos.x;
    y0 = gSaveBlock1Ptr->pos.y;
    x2 = MAP_OFFSET_W;
    y2 = MAP_OFFSET_H;

    switch (direction)
    {
    case CONNECTION_NORTH:
        y0++;
        y2 = MAP_OFFSET_H - 1;
        break;
    case CONNECTION_SOUTH:
        j = 1;
        y2 = MAP_OFFSET_H - 1;
        break;
    case CONNECTION_WEST:
        x0++;
        x2 = MAP_OFFSET_W - 1;
        break;
    case CONNECTION_EAST:
        i = 1;
        x2 = MAP_OFFSET_W - 1;
        break;
    default:
        break;
    }

    for (y = 0; y < y2; y++)
    {
        for (x = 0; x < x2; x++)
        {
            sBackupMapData[x + x0 + width * (y + y0)] = mapView[i + x + MAP_OFFSET_W * (j + y)];
        }
    }

    ClearSavedMapView();
}

enum Connection GetMapBorderIdAt(s32 x, s32 y)
{
    if (GetMapGridBlockAt(x, y) == MAPGRID_UNDEFINED)
        return CONNECTION_INVALID;

    if (x >= (gBackupMapLayout.width - (MAP_OFFSET + 1)))
    {
        if (!sMapConnectionFlags.east)
            return CONNECTION_INVALID;

        return CONNECTION_EAST;
    }
    else if (x < MAP_OFFSET)
    {
        if (!sMapConnectionFlags.west)
            return CONNECTION_INVALID;

        return CONNECTION_WEST;
    }
    else if (y >= (gBackupMapLayout.height - MAP_OFFSET))
    {
        if (!sMapConnectionFlags.south)
            return CONNECTION_INVALID;

        return CONNECTION_SOUTH;
    }
    else if (y < MAP_OFFSET)
    {
        if (!sMapConnectionFlags.north)
            return CONNECTION_INVALID;

        return CONNECTION_NORTH;
    }
    else
    {
        return CONNECTION_NONE;
    }
}

enum Connection GetPostCameraMoveMapBorderId(s32 x, s32 y)
{
    return GetMapBorderIdAt(gSaveBlock1Ptr->pos.x + MAP_OFFSET + x, gSaveBlock1Ptr->pos.y + MAP_OFFSET + y);
}

bool32 CanCameraMoveInDirection(enum Direction direction)
{
    s32 x, y;
    x = gSaveBlock1Ptr->pos.x + MAP_OFFSET + gDirectionToVectors[direction].x;
    y = gSaveBlock1Ptr->pos.y + MAP_OFFSET + gDirectionToVectors[direction].y;

    if (GetMapBorderIdAt(x, y) == CONNECTION_INVALID)
        return FALSE;

    return TRUE;
}

static void SetPositionFromConnection(const struct MapConnection *connection, enum Connection direction, s32 x, s32 y)
{
    struct MapHeader const *mapHeader = GetMapHeaderFromConnection(connection);

    switch (direction)
    {
    case CONNECTION_EAST:
        gSaveBlock1Ptr->pos.x = -x;
        gSaveBlock1Ptr->pos.y -= connection->offset;
        break;
    case CONNECTION_WEST:
        gSaveBlock1Ptr->pos.x = mapHeader->mapLayout->width;
        gSaveBlock1Ptr->pos.y -= connection->offset;
        break;
    case CONNECTION_SOUTH:
        gSaveBlock1Ptr->pos.x -= connection->offset;
        gSaveBlock1Ptr->pos.y = -y;
        break;
    case CONNECTION_NORTH:
        gSaveBlock1Ptr->pos.x -= connection->offset;
        gSaveBlock1Ptr->pos.y = mapHeader->mapLayout->height;
        break;
    default:
        errorf("invalid direction: %d", direction);
        break;
    }
}

bool8 CameraMove(s32 x, s32 y)
{
    enum Connection direction;
    const struct MapConnection *connection;
    s32 old_x, old_y;
    gCamera.active = FALSE;
    direction = GetPostCameraMoveMapBorderId(x, y);
    if (direction == CONNECTION_NONE || direction == CONNECTION_INVALID)
    {
        gSaveBlock1Ptr->pos.x += x;
        gSaveBlock1Ptr->pos.y += y;
    }
    else
    {
        SaveMapView();
        ClearMirageTowerPulseBlendEffect();
        old_x = gSaveBlock1Ptr->pos.x;
        old_y = gSaveBlock1Ptr->pos.y;
        connection = GetIncomingConnection(direction, gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y);
        assertf(connection)
        {
            return gCamera.active;
        }

        SetPositionFromConnection(connection, direction, x, y);
        LoadMapFromCameraTransition(connection->mapGroup, connection->mapNum);
        gCamera.active = TRUE;
        gCamera.x = old_x - gSaveBlock1Ptr->pos.x;
        gCamera.y = old_y - gSaveBlock1Ptr->pos.y;
        gSaveBlock1Ptr->pos.x += x;
        gSaveBlock1Ptr->pos.y += y;
        MoveMapViewToBackup(direction);
    }

    return gCamera.active;
}

static const struct MapConnection *GetIncomingConnection(enum Connection direction, s32 x, s32 y)
{
    s32 count;
    s32 i;
    const struct MapConnection *connection;
    const struct MapConnections *connections = gMapHeader.connections;

#ifdef UBFIX // UB: Multiple possible null dereferences
    if (connections == NULL || connections->connections == NULL)
        return NULL;
#endif
    count = connections->count;
    connection = connections->connections;
    for (i = 0; i < count; i++, connection++)
    {
        if (connection->direction == direction && IsPosInIncomingConnectingMap(direction, x, y, connection) == TRUE)
            return connection;
    }
    return NULL;
}

static bool8 IsPosInIncomingConnectingMap(enum Connection direction, s32 x, s32 y, const struct MapConnection *connection)
{
    struct MapHeader const *mapHeader;
    mapHeader = GetMapHeaderFromConnection(connection);
    switch (direction)
    {
    case CONNECTION_SOUTH:
    case CONNECTION_NORTH:
        return IsCoordInIncomingConnectingMap(x, gMapHeader.mapLayout->width, mapHeader->mapLayout->width, connection->offset);
    case CONNECTION_WEST:
    case CONNECTION_EAST:
        return IsCoordInIncomingConnectingMap(y, gMapHeader.mapLayout->height, mapHeader->mapLayout->height, connection->offset);
    default:
        return FALSE;
    }
}

static bool8 IsCoordInIncomingConnectingMap(s32 coord, s32 srcMax, s32 destMax, s32 offset)
{
    s32 min, max;

    if (offset < 0)
        min = 0;
    else
        min = offset;

    if (destMax + offset < srcMax)
        max = destMax + offset;
    else
        max = srcMax;

    if (min <= coord && coord <= max)
        return TRUE;

    return FALSE;
}

static s32 IsCoordInConnectingMap(s32 coord, s32 max)
{
    if (coord >= 0 && coord < max)
        return TRUE;

    return FALSE;
}

static s32 IsPosInConnectingMap(const struct MapConnection *connection, s32 x, s32 y)
{
    struct MapHeader const *mapHeader;
    mapHeader = GetMapHeaderFromConnection(connection);
    switch (connection->direction)
    {
    case CONNECTION_SOUTH:
    case CONNECTION_NORTH:
        return IsCoordInConnectingMap(x - connection->offset, mapHeader->mapLayout->width);
    case CONNECTION_WEST:
    case CONNECTION_EAST:
        return IsCoordInConnectingMap(y - connection->offset, mapHeader->mapLayout->height);
    }
    return FALSE;
}

const struct MapConnection *GetMapConnectionAtPos(s16 x, s16 y)
{
    s32 count;
    const struct MapConnection *connection;
    s32 i;
    enum Connection direction;
    if (!gMapHeader.connections)
    {
        return NULL;
    }

    count = gMapHeader.connections->count;
    connection = gMapHeader.connections->connections;
    for (i = 0; i < count; i++, connection++)
    {
        direction = connection->direction;
        if (direction == CONNECTION_DIVE || direction == CONNECTION_EMERGE)
            continue;
        else if (direction == CONNECTION_NORTH && y > MAP_OFFSET - 1)
            continue;
        else if (direction == CONNECTION_SOUTH && y < gMapHeader.mapLayout->height + MAP_OFFSET)
            continue;
        else if (direction == CONNECTION_WEST && x > MAP_OFFSET - 1)
            continue;
        else if (direction == CONNECTION_EAST && x < gMapHeader.mapLayout->width + MAP_OFFSET)
            continue;

        if (IsPosInConnectingMap(connection, x - MAP_OFFSET, y - MAP_OFFSET) == TRUE)
            return connection;
    }
    return NULL;
}

void SetCameraFocusCoords(u16 x, u16 y)
{
    gSaveBlock1Ptr->pos.x = x - MAP_OFFSET;
    gSaveBlock1Ptr->pos.y = y - MAP_OFFSET;
}

void GetCameraFocusCoords(u16 *x, u16 *y)
{
    *x = gSaveBlock1Ptr->pos.x + MAP_OFFSET;
    *y = gSaveBlock1Ptr->pos.y + MAP_OFFSET;
}

static void UNUSED SetCameraCoords(u16 x, u16 y)
{
    gSaveBlock1Ptr->pos.x = x;
    gSaveBlock1Ptr->pos.y = y;
}

void GetCameraCoords(u16 *x, u16 *y)
{
    *x = gSaveBlock1Ptr->pos.x;
    *y = gSaveBlock1Ptr->pos.y;
}

void MapGridSetMetatileImpassabilityAt(s32 x, s32 y, bool32 impassable)
{
    if (AreCoordsWithinMapGridBounds(x, y))
    {
        if (impassable)
            gBackupMapLayout.map[x + gBackupMapLayout.width * y] |= MAPGRID_COLLISION_MASK;
        else
            gBackupMapLayout.map[x + gBackupMapLayout.width * y] &= ~MAPGRID_COLLISION_MASK;
    }
}

static bool8 SkipCopyingMetatileFromSavedMap(u16 *mapBlock, u16 mapWidth, u8 yMode)
{
    if (yMode == 0xFF)
        return FALSE;

    if (yMode == 0)
        mapBlock -= mapWidth;
    else
        mapBlock += mapWidth;

    if (IsLargeBreakableDecoration(UNPACK_METATILE(*mapBlock), yMode) == TRUE)
        return TRUE;
    return FALSE;
}

// Ashen Requiem: compressed map tiles are decompressed straight into VRAM. The vanilla path first needs a 16 KB block
// of heap for the decompressed copy, and when the heap can't provide it the load silently does nothing, so the new map
// keeps the previous map's tiles (Rustline's rail cars drawn with the mart's furniture, Old Rail Bridge's scorch drawn
// with Rustline's car parts after crossing a connection).
static bool32 DecompressTilesetDirectToVram(struct Tileset const *tileset, u16 numTiles, u16 offset)
{
    u32 dest;

    if (GetDecompressedDataSize(tileset->tiles) > numTiles * TILE_SIZE_4BPP)
        return FALSE;   // would spill past this tileset's part of VRAM: let the vanilla path cut it to size
    dest = BG_CHAR_ADDR(GetBgAttribute(2, BG_ATTR_CHARBASEINDEX))
         + (GetBgAttribute(2, BG_ATTR_BASETILE) + offset) * TILE_SIZE_4BPP;
    DecompressDataWithHeaderVram(tileset->tiles, (void *)dest);
    // A tileset with fewer tiles than its part of VRAM (gTileset_Building has 502 of 512) leaves the rest as it was, and
    // some metatiles point there. After CONTINUE that was the main menu's graphics: magenta blocks in Fern's lab.
    {
        u32 size = GetDecompressedDataSize(tileset->tiles);
        if (size < numTiles * TILE_SIZE_4BPP)
            CpuFill32(0, (void *)(dest + size), numTiles * TILE_SIZE_4BPP - size);
    }
    return TRUE;
}

static void CopyTilesetToVram(struct Tileset const *tileset, u16 numTiles, u16 offset)
{
    if (tileset)
    {
        if (!tileset->isCompressed)
            LoadBgTiles(2, tileset->tiles, numTiles * 32, offset);
        else if (!DecompressTilesetDirectToVram(tileset, numTiles, offset))
            DecompressAndCopyTileDataToVram(2, tileset->tiles, numTiles * 32, offset, 0);
    }
}

static void CopyTilesetToVramUsingHeap(struct Tileset const *tileset, u16 numTiles, u16 offset)
{
    if (tileset)
    {
        if (!tileset->isCompressed)
            LoadBgTiles(2, tileset->tiles, numTiles * 32, offset);
        else if (!DecompressTilesetDirectToVram(tileset, numTiles, offset))
            DecompressAndLoadBgGfxUsingHeap(2, tileset->tiles, numTiles * 32, offset, 0);
    }
}

// Below two are dummied functions from FRLG, used to tint the overworld palettes for the Quest Log
static void ApplyGlobalTintToPaletteEntries(u16 offset, u16 size)
{

}

static void UNUSED ApplyGlobalTintToPaletteSlot(u8 slot, u8 count)
{

}

// Ashen Requiem: per-map palette tints. "Withered" fades greens to dry brown and darkens a little; "memory" is the
// sepia-grey of Vesper's flashback; "ash" is the grey the burn zone turns after the BURN ending. Object (NPC) palettes
// are untouched. Preview the same math with
// ASHEN_TINT=sat,r,g,b (e.g. 200,250,205,170) in tools/ashen/render_map.py.
// Every write of tileset colors into gPlttBufferUnfaded must call AshenTintBgPalettes.
enum { ASHEN_TINT_WITHERED, ASHEN_TINT_MEMORY, ASHEN_TINT_ASH, ASHEN_TINT_MIRE, ASHEN_TINT_EMBER, ASHEN_TINT_STORM, ASHEN_TINT_MEMORIAL, ASHEN_TINT_SALT, ASHEN_TINT_LAMPLIT, ASHEN_TINT_NONE };
struct AshenTint
{
    s16 sat;        // 0 keeps colors, 256 is full grey
    s16 r, g, b;    // channel multipliers out of 256
};

static const struct AshenTint sAshenTints[] =
{
    [ASHEN_TINT_WITHERED] = {200, 250, 205, 170}, // dry brown, a little darker
    [ASHEN_TINT_MEMORY]   = {256, 240, 228, 200}, // sepia-grey flashback
    [ASHEN_TINT_ASH]      = {236, 226, 214, 204}, // burnt-out grey (BURN ending)
    [ASHEN_TINT_MIRE]     = {140, 236, 236, 150}, // swamp murk, olive water (Mirewood after the SEAL)
    [ASHEN_TINT_EMBER]    = {170, 256, 176, 130}, // fire-lit stone (the Meridian after the BURN)
    [ASHEN_TINT_STORM]    = {150, 186, 200, 256}, // storm light (the Meridian after the SEAL)
    [ASHEN_TINT_MEMORIAL] = {220, 256, 222, 160}, // old bronze (the Hall of Fame: a memorial, not a trophy room)
    [ASHEN_TINT_SALT]     = {90, 248, 238, 222},  // salt-faded harbour (Saltgate: far from the Core, not untouched)
    [ASHEN_TINT_LAMPLIT]  = {40, 236, 206, 164},  // indoors after dark: lamplight (evening at half strength)
    [ASHEN_TINT_NONE]     = {0, 256, 256, 256},
};

// How strongly a map takes its tint, out of 256. The towns on the edge of the burn zone take part of it, so walking
// into the withered maps is a gradient rather than a switch (Saltgate 0 -> Old Rail Bridge -> Rustline -> full).
// After the Requiem choice the burn zone changes: the BURN ending leaves it grey ash, the SEAL ending lets it green
// back to half the withered tint.
static u32 AshenEndingTint(u32 *strength)
{
    if (FlagGet(FLAG_REQUIEM_BURN))
        return ASHEN_TINT_ASH;
    if (FlagGet(FLAG_REQUIEM_SEAL))
        *strength /= 2;
    return ASHEN_TINT_WITHERED;
}

static u32 GetAshenTint(u32 *strength)
{
    u32 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    *strength = 256;
    switch (map)
    {
    case MAP_SALTGATE_DOCKS:
        return ASHEN_TINT_SALT;
    case MAP_OLD_RAIL_BRIDGE:
        *strength = 80;
        return AshenEndingTint(strength);
    case MAP_RUSTLINE:
    case MAP_RUSTLINE_EAST_YARD:
        *strength = 160;
        return AshenEndingTint(strength);
    case MAP_WITHERED_WALK:
    case MAP_GARDENSHADE:
    case MAP_GLASSFIELDS:
    case MAP_THE_KILN:
    case MAP_OLD_HIGHWAY:
    case MAP_LANTERNROW:
    case MAP_LANTERNROW_LOWER_TOWN:
    case MAP_FLOODGATE_ROAD:
    case MAP_BRINEWORKS:
    case MAP_HOLLOW_ROAD:
    case MAP_HOLLOW_WOOD:
    case MAP_OLD_QUARTER:
    case MAP_PYLON_WALK:
    case MAP_SKYWAY:
    case MAP_SPIRE_ROAD:
    case MAP_THE_CORE:
    case MAP_OLD_CINDERHALL:    // postgame: ash after the BURN, half after the SEAL
        return AshenEndingTint(strength);
    case MAP_CORE_MEMORY:
        return ASHEN_TINT_MEMORY;
    case MAP_EVER_GRANDE_CITY_HALL_OF_FAME:
        return ASHEN_TINT_MEMORIAL;
    case MAP_NORTH_REACH:   // postgame: ash after the BURN, clean after the SEAL
        if (FlagGet(FLAG_REQUIEM_BURN))
            return ASHEN_TINT_ASH;
        break;
    case MAP_MIREWOOD:      // postgame: ash after the BURN, still murky (clearing) after the SEAL
        if (FlagGet(FLAG_REQUIEM_BURN))
            return ASHEN_TINT_ASH;
        return ASHEN_TINT_MIRE;
    case MAP_MERIDIAN_1F:   // postgame finale: the mast is fire-lit after the BURN, storm-lit after the SEAL
    case MAP_MERIDIAN_2F:
    case MAP_MERIDIAN_3F:
    case MAP_MERIDIAN_4F:
    case MAP_MERIDIAN_ROOF:
        if (FlagGet(FLAG_REQUIEM_BURN))
            return ASHEN_TINT_EMBER;
        return ASHEN_TINT_STORM;
    }
    // Ashen Requiem: indoors after dark, rooms are lamplit (houses, clinics, marts, gyms; caves are UNDERGROUND)
    if (gMapHeader.mapType == MAP_TYPE_INDOOR && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_SALTGATE_DOCKS)
     && (gTimeOfDay == TIME_NIGHT || gTimeOfDay == TIME_EVENING))
    {
        *strength = gTimeOfDay == TIME_NIGHT ? 256 : 128;
        return ASHEN_TINT_LAMPLIT;
    }
    *strength = 0;
    return ASHEN_TINT_NONE;
}

// Ashen Requiem: a burn-zone map (withered or ash, at 160+ strength): its townsfolk wear ash-worn colours. Not after the
// SEAL (the tint halves), not on the edge towns.
bool32 AshenIsBurnZoneMap(void)
{
    u32 strength, id = GetAshenTint(&strength);
    return (id == ASHEN_TINT_WITHERED || id == ASHEN_TINT_ASH) && strength >= 160;
}

static void GetAshenTargetTint(struct AshenTint *out)
{
    u32 strength, id = GetAshenTint(&strength);
    const struct AshenTint *full = &sAshenTints[id], *none = &sAshenTints[ASHEN_TINT_NONE];
    out->sat = none->sat + (((full->sat - none->sat) * (s32)strength) >> 8);
    out->r = none->r + (((full->r - none->r) * (s32)strength) >> 8);
    out->g = none->g + (((full->g - none->g) * (s32)strength) >> 8);
    out->b = none->b + (((full->b - none->b) * (s32)strength) >> 8);
}

// Crossing a map connection blends from the old map's tint to the new one over ASHEN_TINT_FRAMES instead of snapping.
#define ASHEN_TINT_FRAMES 48
static EWRAM_DATA struct AshenTint sAshenTintFrom = {0};
static EWRAM_DATA struct AshenTint sAshenTintShown = {0};
static EWRAM_DATA bool8 sAshenTintBlending = FALSE;
static EWRAM_DATA bool8 sAshenTintShownValid = FALSE;

static void GetAshenTintNow(struct AshenTint *out)
{
    if (sAshenTintBlending)
        *out = sAshenTintShown;
    else
        GetAshenTargetTint(out);
}

static void Task_AshenTintBlend(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    struct AshenTint target;
    u32 location = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    s32 t;

    // a warp, a battle or a menu fade: stop and let the normal palette loads use the map's own tint
    if (!sAshenTintBlending || (u16)data[1] != location || gPaletteFade.active)
    {
        sAshenTintBlending = FALSE;
        DestroyTask(taskId);
        return;
    }
    t = ++data[0];
    GetAshenTargetTint(&target);
    if (t >= ASHEN_TINT_FRAMES)
    {
        sAshenTintBlending = FALSE;
        DestroyTask(taskId);
    }
    else
    {
        sAshenTintShown.sat = sAshenTintFrom.sat + (target.sat - sAshenTintFrom.sat) * t / ASHEN_TINT_FRAMES;
        sAshenTintShown.r = sAshenTintFrom.r + (target.r - sAshenTintFrom.r) * t / ASHEN_TINT_FRAMES;
        sAshenTintShown.g = sAshenTintFrom.g + (target.g - sAshenTintFrom.g) * t / ASHEN_TINT_FRAMES;
        sAshenTintShown.b = sAshenTintFrom.b + (target.b - sAshenTintFrom.b) * t / ASHEN_TINT_FRAMES;
    }
    ReloadPrimaryTilesetPaletteUnfaded(gMapHeader.mapLayout);
    LoadSecondaryTilesetPalette(gMapHeader.mapLayout, TRUE);
    ApplyWeatherColorMapToPals(0, NUM_PALS_TOTAL);
}

// Call before a connection crossing loads the new map's palettes: remembers the tint on screen and starts the blend.
void AshenTintBeginConnectionBlend(void)
{
    struct AshenTint before = sAshenTintShown;
    if (!sAshenTintBlending)
    {
        if (sAshenTintShownValid)
            before = sAshenTintShown;
        else
            GetAshenTargetTint(&before);
    }
    sAshenTintFrom = before;
    sAshenTintShown = before;
    sAshenTintBlending = TRUE;
    if (!FuncIsActiveTask(Task_AshenTintBlend))
        CreateTask(Task_AshenTintBlend, 80);
}

// Called once the new map is current, so the task knows which map it is blending into.
void AshenTintSetBlendMap(void)
{
    u8 taskId = FindTaskIdByFunc(Task_AshenTintBlend);
    if (taskId != TASK_NONE)
    {
        gTasks[taskId].data[0] = 0;
        gTasks[taskId].data[1] = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    }
}

static s32 AshenTintChannel(s32 c, s32 luma, s32 sat, s32 mult)
{
    c += ((luma - c) * sat) >> 8;
    c = (c * mult) >> 8;
    return c < 0 ? 0 : (c > 31 ? 31 : c);
}

// Tints BG palette slots [startPal, startPal + numPals) of gPlttBufferUnfaded (and gPlttBufferFaded if alsoFaded).
void AshenTintBgPalettes(u32 startPal, u32 numPals, bool32 alsoFaded)
{
    u32 i;
    struct AshenTint now;
    const struct AshenTint *tint = &now;
    GetAshenTintNow(&now);
    sAshenTintShown = now;
    sAshenTintShownValid = TRUE;
    if (now.sat == 0 && now.r == 256 && now.g == 256 && now.b == 256)
        return;
    for (i = BG_PLTT_ID(startPal); i < BG_PLTT_ID(startPal + numPals); i++)
    {
        u32 color = gPlttBufferUnfaded[i];
        s32 r = GET_R(color), g = GET_G(color), b = GET_B(color);
        s32 luma = (r * 77 + g * 151 + b * 28) >> 8;
        // Keep bit 15: it marks a DNS light colour (a lit window), see gen_window_lights.py.
        gPlttBufferUnfaded[i] = (color & RGB_ALPHA) | RGB2(AshenTintChannel(r, luma, tint->sat, tint->r),
                                     AshenTintChannel(g, luma, tint->sat, tint->g),
                                     AshenTintChannel(b, luma, tint->sat, tint->b));
        if (alsoFaded)
            gPlttBufferFaded[i] = gPlttBufferUnfaded[i];
    }
}

static void LoadTilesetPalette(struct Tileset const *tileset, u16 destOffset, u16 size, bool8 skipFaded, u32 numPalsInPrimary)
{
    if (tileset)
    {
        if (tileset->isSecondary == FALSE)
        {
            if (skipFaded)
                CpuFastCopy(tileset->palettes, &gPlttBufferUnfaded[destOffset], size); // always word-aligned
            else
                LoadPaletteFast(tileset->palettes, destOffset, size);
            gPlttBufferFaded[destOffset] = gPlttBufferUnfaded[destOffset] = RGB_BLACK;
            ApplyGlobalTintToPaletteEntries(destOffset + 1, (size - 2) >> 1);
            AshenTintBgPalettes(destOffset / 16, size / PLTT_SIZE_4BPP, !skipFaded);
        }
        else if (tileset->isSecondary == TRUE)
        {
            // All 'gTilesetPalettes_' arrays should have ALIGNED(4) in them,
            // but we use SmartCopy here just in case they don't
            if (skipFaded)
                CpuCopy16(tileset->palettes[numPalsInPrimary], &gPlttBufferUnfaded[destOffset], size);
            else
                LoadPaletteFast(tileset->palettes[numPalsInPrimary], destOffset, size);
            AshenTintBgPalettes(destOffset / 16, size / PLTT_SIZE_4BPP, !skipFaded);
        }
        else
        {
            LoadPalette((const u16 *)tileset->palettes, destOffset, size);
            ApplyGlobalTintToPaletteEntries(destOffset, size >> 1);
        }
    }
}

void CopyPrimaryTilesetToVram(struct MapLayout const *mapLayout)
{
    CopyTilesetToVram(mapLayout->primaryTileset, GetNumTilesInPrimary(mapLayout), 0);
}

void CopySecondaryTilesetToVram(struct MapLayout const *mapLayout)
{
    CopyTilesetToVram(mapLayout->secondaryTileset, NUM_TILES_TOTAL - GetNumTilesInPrimary(mapLayout), GetNumTilesInPrimary(mapLayout));
}

// Ashen Requiem: crossing a map connection stages the new secondary tiles here instead of writing them straight to VRAM.
// AshenFinishConnectionSwap (after the whole view is redrawn) queues them for the same VBlank as the new tilemap and
// palettes, so the screen never shows the old view with the new tiles (a few frames of garbage at every border).
static EWRAM_DATA u32 sAshenStagedTiles[(NUM_TILES_TOTAL - NUM_TILES_IN_PRIMARY) * TILE_SIZE_4BPP / 4] = {0};
static EWRAM_DATA u16 sAshenStagedSize = 0;
static EWRAM_DATA u16 sAshenStagedOffset = 0;
static EWRAM_DATA bool8 sAshenSwapPending = FALSE;
static EWRAM_DATA bool8 sAshenSavedPlttTransfer = FALSE;

void CopySecondaryTilesetToVramUsingHeap(struct MapLayout const *mapLayout)
{
    struct Tileset const *tileset = mapLayout->secondaryTileset;
    u16 numTiles = NUM_TILES_TOTAL - GetNumTilesInPrimary(mapLayout);
    u16 offset = GetNumTilesInPrimary(mapLayout);

    if (sAshenSwapPending && tileset != NULL)
    {
        u32 size = tileset->isCompressed ? GetDecompressedDataSize(tileset->tiles) : numTiles * TILE_SIZE_4BPP;
        if (size > numTiles * TILE_SIZE_4BPP)
            size = numTiles * TILE_SIZE_4BPP;
        if (size <= sizeof(sAshenStagedTiles))
        {
            if (tileset->isCompressed)
                DecompressDataWithHeaderWram(tileset->tiles, sAshenStagedTiles);
            else
                CpuCopy32(tileset->tiles, sAshenStagedTiles, size);
            sAshenStagedSize = size;
            sAshenStagedOffset = offset;
            return;
        }
    }
    CopyTilesetToVramUsingHeap(tileset, numTiles, offset);
}

// Called as a connection is crossed: hold back palette transfers until the new view is ready.
void AshenBeginConnectionSwap(void)
{
    sAshenSwapPending = TRUE;
    sAshenStagedSize = 0;
    sAshenSavedPlttTransfer = gPaletteFade.bufferTransferDisabled;
    gPaletteFade.bufferTransferDisabled = TRUE;
}

// Called right after the whole view was redrawn with the new map: tiles, tilemap and palettes all land in the next VBlank.
void AshenFinishConnectionSwap(void)
{
    if (!sAshenSwapPending)
        return;
    sAshenSwapPending = FALSE;
    if (sAshenStagedSize != 0)
        LoadBgTiles(2, sAshenStagedTiles, sAshenStagedSize, sAshenStagedOffset);
    sAshenStagedSize = 0;
    gPaletteFade.bufferTransferDisabled = sAshenSavedPlttTransfer;
}

static void LoadPrimaryTilesetPalette(struct MapLayout const *mapLayout)
{
    LoadTilesetPalette(mapLayout->primaryTileset, 0, GetNumPalsInPrimary(mapLayout) * PLTT_SIZE_4BPP, FALSE, GetNumPalsInPrimary(mapLayout));
}

// Ashen Requiem: crossing a map connection only reloads the secondary palettes; reload the primary ones too so
// the withered tint switches on and off with the map.
void ReloadPrimaryTilesetPaletteUnfaded(struct MapLayout const *mapLayout)
{
    LoadTilesetPalette(mapLayout->primaryTileset, 0, GetNumPalsInPrimary(mapLayout) * PLTT_SIZE_4BPP, TRUE, GetNumPalsInPrimary(mapLayout));
}

void LoadSecondaryTilesetPalette(struct MapLayout const *mapLayout, bool8 skipFaded)
{
    LoadTilesetPalette(mapLayout->secondaryTileset, GetNumPalsInPrimary(mapLayout) * 16, (NUM_PALS_TOTAL - GetNumPalsInPrimary(mapLayout)) * PLTT_SIZE_4BPP, skipFaded, GetNumPalsInPrimary(mapLayout));
}

void CopyMapTilesetsToVram(struct MapLayout const *mapLayout)
{
    if (mapLayout)
    {
        CopyTilesetToVramUsingHeap(mapLayout->primaryTileset, GetNumTilesInPrimary(mapLayout), 0);
        CopyTilesetToVramUsingHeap(mapLayout->secondaryTileset, NUM_TILES_TOTAL - GetNumTilesInPrimary(mapLayout), GetNumTilesInPrimary(mapLayout));
    }
}

void LoadMapTilesetPalettes(struct MapLayout const *mapLayout)
{
    if (mapLayout)
    {
        LoadPrimaryTilesetPalette(mapLayout);
        LoadSecondaryTilesetPalette(mapLayout, FALSE);
    }
}

bool32 AreCoordsInsideMap(u8 mapGroup, u8 mapNum, s16 x, s16 y)
{
    const struct MapLayout *layout = Overworld_GetMapHeaderByGroupAndId(mapGroup, mapNum)->mapLayout;
    s32 width = layout->width;
    s32 height = layout->height;
    x -= MAP_OFFSET;
    y -= MAP_OFFSET;

    if (gMapHeader.mapLayoutId == LAYOUT_BATTLE_FRONTIER_BATTLE_PYRAMID_FLOOR)
    {
        width *= PYRAMID_FLOOR_SQUARES_WIDE;
        height *= PYRAMID_FLOOR_SQUARES_HIGH;
    }

    return (x >= 0 && x < width && y >= 0 && y < height);
}

bool32 AreCoordsInsidePlayerMap(s16 x, s16 y)
{
    return AreCoordsInsideMap(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum, x, y);
}
