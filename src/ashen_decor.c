// Ashen Requiem: DECORATE THE FLAT (written by tools/ashen/gen_decor.py; edit the generator, not this file).
// VAR_ASHEN_DECOR: 2 bits per spot = chosen option. VAR_ASHEN_DECOR_OWNED: 3 bits per spot = options bought (0 is free).
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "money.h"
#include "string_util.h"
#include "constants/metatile_labels.h"

#define DECOR_SPOTS 4
#define DECOR_OPTIONS 3
#define DECOR_CELLS 4

struct AshenDecorOption
{
    u16 price;
    u8 count;
    bool8 solid;
    u8 x[DECOR_CELLS], y[DECOR_CELLS];
    u16 metatile[DECOR_CELLS];
};

static const struct AshenDecorOption sDecor[DECOR_SPOTS][DECOR_OPTIONS] = {
    { // CORNER
        {0, 4, TRUE, {8, 9, 8, 9}, {1, 1, 2, 2}, {0x290, 0x290, 0x298, 0x298}}, // TWO POTTED PLANTS
        {3000, 4, TRUE, {8, 9, 8, 9}, {1, 1, 2, 2}, {0x276, 0x277, 0x27E, 0x27F}}, // BOOKCASE
        {5000, 4, TRUE, {8, 9, 8, 9}, {1, 1, 2, 2}, {0x26A, 0x26B, 0x272, 0x273}}, // STEREO CABINET
    },
    { // TABLE
        {0, 4, TRUE, {2, 3, 2, 3}, {4, 4, 5, 5}, {0x248, 0x249, 0x250, 0x251}}, // TEA TABLE
        {2000, 4, TRUE, {2, 3, 2, 3}, {4, 4, 5, 5}, {0x2E1, 0x2E2, 0x23E, 0x23E}}, // MORE CHAIRS
        {500, 4, FALSE, {2, 3, 2, 3}, {4, 4, 5, 5}, {0x23E, 0x23E, 0x23E, 0x23E}}, // NO TABLE
    },
    { // NOOK
        {0, 2, FALSE, {1, 1}, {7, 8}, {0x223, 0x223}}, // NOTHING
        {4000, 2, TRUE, {1, 1}, {7, 8}, {0x2D3, 0x2DB}}, // BED
        {6000, 2, TRUE, {1, 1}, {7, 8}, {0x280, 0x288}}, // FRIDGE
    },
    { // WALL
        {0, 2, TRUE, {5, 5}, {0, 1}, {0x207, 0x20F}}, // WINDOW
        {1500, 2, TRUE, {5, 5}, {0, 1}, {0x206, 0x20E}}, // CURTAINS
        {2500, 2, TRUE, {5, 5}, {0, 1}, {0x205, 0x21F}}, // TAPESTRY
    },
};

static u32 Chosen(u32 spot)
{
    return (VarGet(VAR_ASHEN_DECOR) >> (spot * 2)) & 3;
}

static bool32 Owned(u32 spot, u32 option)
{
    return option == 0 || ((VarGet(VAR_ASHEN_DECOR_OWNED) >> (spot * 3 + option)) & 1);
}

// ON_LOAD of the flat: lay out the chosen furniture
void AshenDecorApply(void)
{
    u32 s, k, o;
    for (s = 0; s < DECOR_SPOTS; s++)
    {
        o = Chosen(s);
        if (o >= DECOR_OPTIONS)
            o = 0;
        for (k = 0; k < sDecor[s][o].count; k++)
            MapGridSetMetatileIdAt(sDecor[s][o].x[k] + MAP_OFFSET, sDecor[s][o].y[k] + MAP_OFFSET,
                                   sDecor[s][o].metatile[k] | (sDecor[s][o].solid ? MAPGRID_COLLISION_MASK : 0));
    }
}

// VAR_0x8004 = spot, VAR_0x8005 = option -> VAR_RESULT: 0 already there, 1 owned (swapped now), 2 can buy (price in
// VAR_0x8006 and STR_VAR_1), 3 too poor (price in STR_VAR_1)
void AshenDecorCheck(void)
{
    u32 s = gSpecialVar_0x8004, o = gSpecialVar_0x8005;
    if (s >= DECOR_SPOTS || o >= DECOR_OPTIONS)
    {
        gSpecialVar_Result = 0;
        return;
    }
    if (Chosen(s) == o)
        gSpecialVar_Result = 0;
    else if (Owned(s, o))
        gSpecialVar_Result = 1;
    else
    {
        gSpecialVar_0x8006 = sDecor[s][o].price;
        ConvertIntToDecimalStringN(gStringVar1, sDecor[s][o].price, STR_CONV_MODE_LEFT_ALIGN, 6);
        gSpecialVar_Result = IsEnoughMoney(&gSaveBlock1Ptr->money, sDecor[s][o].price) ? 2 : 3;
    }
}

// VAR_0x8004 = spot, VAR_0x8005 = option: pay if not owned, mark owned, choose it, lay it out now
void AshenDecorChoose(void)
{
    u32 s = gSpecialVar_0x8004, o = gSpecialVar_0x8005;
    if (s >= DECOR_SPOTS || o >= DECOR_OPTIONS)
        return;
    if (!Owned(s, o))
    {
        RemoveMoney(&gSaveBlock1Ptr->money, sDecor[s][o].price);
        VarSet(VAR_ASHEN_DECOR_OWNED, VarGet(VAR_ASHEN_DECOR_OWNED) | (1 << (s * 3 + o)));
    }
    VarSet(VAR_ASHEN_DECOR, (VarGet(VAR_ASHEN_DECOR) & ~(3 << (s * 2))) | (o << (s * 2)));
    AshenDecorApply();
}

// VAR_RESULT = how many options are bought in all (for the medal)
void AshenDecorOwnedCount(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_DECOR_OWNED);
    for (i = 0; i < 16; i++)
        n += (v >> i) & 1;
    gSpecialVar_Result = n;
}
