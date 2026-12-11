#include "global.h"
#include "decompress.h"
#include "malloc.h"
#include "test/test.h"

extern const u32 gTilesetTiles_Rustline[];
extern const u32 gTilesetTiles_OldRailBridge[];

static const u32 sRawRustline[] = INCGFX_U32("data/tilesets/secondary/rustline/tiles.png", ".4bpp", "-num_tiles 512 -Wnum_tiles");
static const u32 sRawOldRailBridge[] = INCGFX_U32("data/tilesets/secondary/old_rail_bridge/tiles.png", ".4bpp", "-num_tiles 512 -Wnum_tiles");

static s32 FirstBadTile(const u32 *comp, const u32 *raw)
{
    u32 size = GetDecompressedDataSize(comp);
    u32 *buf = Alloc(size);
    s32 bad = -1;
    u32 i;
    DecompressDataWithHeaderWram(comp, buf);
    for (i = 0; i < size / 4; i++)
    {
        if (buf[i] != raw[i])
        {
            bad = i / 8;
            break;
        }
    }
    Free(buf);
    return bad;
}

TEST("Ashen: Rustline tiles decompress")
{
    EXPECT_EQ(GetDecompressedDataSize(gTilesetTiles_Rustline), 16384);
    EXPECT_EQ(FirstBadTile(gTilesetTiles_Rustline, sRawRustline), -1);
}

TEST("Ashen: Old Rail Bridge tiles decompress")
{
    EXPECT_EQ(GetDecompressedDataSize(gTilesetTiles_OldRailBridge), 16384);
    EXPECT_EQ(FirstBadTile(gTilesetTiles_OldRailBridge, sRawOldRailBridge), -1);
}

#include "bg.h"
#include "dma3.h"
#include "fieldmap.h"
#include "overworld.h"
#include "tileset_anims.h"
#include "task.h"
#include "constants/map_groups.h"

static const struct BgTemplate sAshenBg2Template[] =
{
    {.bg = 2, .charBaseIndex = 0, .mapBaseIndex = 28, .screenSize = 0, .paletteMode = 0, .priority = 2, .baseTile = 0},
};

static s32 FirstBadVramTile(const u32 *raw)
{
    const u32 *vram = (const u32 *)(BG_VRAM + 512 * 32);
    u32 i;
    for (i = 0; i < 16384 / 4; i++)
        if (vram[i] != raw[i] && !(i / 8 >= 96 && i / 8 < 160))   // Mauville flower animation slots
            return i / 8;
    return -1;
}

static s32 LoadMapTilesAndCheck(u16 group, u16 num, const u32 *raw, u32 frames)
{
    u32 i;
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sAshenBg2Template, 1);
    ShowBg(2);
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(group, num);
    CopyMapTilesetsToVram(gMapHeader.mapLayout);
    for (i = 0; i < 100000 && CheckForSpaceForDma3Request(-1) != 0; i++)
        ProcessDma3Requests();
    InitTilesetAnimations();
    for (i = 0; i < frames; i++)
    {
        UpdateTilesetAnimations();
        TransferTilesetAnimsBuffer();
        while (CheckForSpaceForDma3Request(-1) != 0)
            ProcessDma3Requests();
    }
    for (i = 0; i < 4; i++)
        RunTasks();
    return FirstBadVramTile(raw);
}

TEST("Ashen: Rustline tiles reach VRAM")
{
    EXPECT_EQ(LoadMapTilesAndCheck(MAP_GROUP(MAP_RUSTLINE), MAP_NUM(MAP_RUSTLINE), sRawRustline, 0), -1);
}

TEST("Ashen: Rustline tiles survive animations")
{
    EXPECT_EQ(LoadMapTilesAndCheck(MAP_GROUP(MAP_RUSTLINE), MAP_NUM(MAP_RUSTLINE), sRawRustline, 300), -1);
}

TEST("Ashen: Old Rail Bridge tiles reach VRAM")
{
    EXPECT_EQ(LoadMapTilesAndCheck(MAP_GROUP(MAP_OLD_RAIL_BRIDGE), MAP_NUM(MAP_OLD_RAIL_BRIDGE), sRawOldRailBridge, 300), -1);
}

// With most of the heap in use (as after a long play session), the tilesets must still load: a failed load leaves the
// previous map's tiles in VRAM, which is how Rustline showed mart furniture and Old Rail Bridge showed rail-car parts.
TEST("Ashen: Old Rail Bridge tiles load with a nearly full heap")
{
    // leave about 14 KB free: not enough for a 16 KB decompression buffer
    void *hog = Alloc(HEAP_SIZE - 0x3800 - 0x800);
    EXPECT_EQ(LoadMapTilesAndCheck(MAP_GROUP(MAP_OLD_RAIL_BRIDGE), MAP_NUM(MAP_OLD_RAIL_BRIDGE), sRawOldRailBridge, 0), -1);
    Free(hog);
}

// A connected map's strip is drawn with the current map's tilesets: Old Rail Bridge's burnt tree (metatile 568) seen
// from Saltgate Docks must come out as a Slateport-tileset look-alike (gen_border_subst.py), not as garbage.
TEST("Ashen: Old Rail Bridge strip uses look-alikes from Saltgate Docks")
{
    const struct MapLayout *bridge;
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_SALTGATE_DOCKS), MAP_NUM(MAP_SALTGATE_DOCKS));
    InitMap();
    bridge = Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_OLD_RAIL_BRIDGE), MAP_NUM(MAP_OLD_RAIL_BRIDGE))->mapLayout;
    // bridge cell (11, height - 2) sits at backup (MAP_OFFSET + 11, MAP_OFFSET - 2)
    EXPECT_EQ(bridge->map[bridge->width * (bridge->height - 2) + 11] & MAPGRID_METATILE_ID_MASK, 568);
    EXPECT_EQ(MapGridGetMetatileIdAt(MAP_OFFSET + 11, MAP_OFFSET - 2), 198);
    // Saltgate's own cells are untouched
    EXPECT_EQ(MapGridGetMetatileIdAt(MAP_OFFSET + 3, MAP_OFFSET + 3),
              gMapHeader.mapLayout->map[gMapHeader.mapLayout->width * 3 + 3] & MAPGRID_METATILE_ID_MASK);
}

TEST("Ashen: the docks' beach carries on past the bottom edge")
{
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_SALTGATE_DOCKS), MAP_NUM(MAP_SALTGATE_DOCKS));
    InitMap();
    // sand at the bottom edge (x 10, y 59): the cells past it are sand too, not the water border
    EXPECT_EQ(gMapHeader.mapLayout->map[gMapHeader.mapLayout->width * 59 + 10] & MAPGRID_METATILE_ID_MASK, 292);
    EXPECT_EQ(MapGridGetMetatileIdAt(MAP_OFFSET + 10, MAP_OFFSET + 60), 292);
    EXPECT_EQ(MapGridGetMetatileIdAt(MAP_OFFSET + 10, MAP_OFFSET + 64), 292);
    // still impassable: it's only drawn
    EXPECT_EQ(MapGridGetCollisionAt(MAP_OFFSET + 10, MAP_OFFSET + 60), 1);
    // water at the bottom-left corner stays water
    EXPECT_EQ(MapGridGetMetatileIdAt(MAP_OFFSET + 0, MAP_OFFSET + 61), 368);
}
