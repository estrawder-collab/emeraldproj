// Ashen Requiem: REBUILD OLD CINDERHALL (round 22; tools/ashen/gen_rebuild.py writes the scripts). After the Requiem the
// old town can be brought back in four stages paid for with donations (money, or valuables at their full price): the SEAL
// ending rebuilds it (streets cleared, yards green, people home), the BURN ending raises a Covenant shrine (braziers, the
// pilgrim road, the faithful, the shrine). Old Cinderhall's OnLoad / OnTransition draw each stage reached.
// VAR_ASHEN_REBUILD: bits 0-12 donated (in units of ¥100), bits 13-15 the stages already rewarded. No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "item.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/vars.h"

static const u16 sStageUnits[] = {100, 300, 600, 1000};   // cumulative: ¥10,000 / 30,000 / 60,000 / 100,000
static const u16 sValuables[] = {
    ITEM_NUGGET, ITEM_BIG_NUGGET, ITEM_PEARL, ITEM_BIG_PEARL, ITEM_PEARL_STRING, ITEM_STARDUST, ITEM_STAR_PIECE,
    ITEM_COMET_SHARD, ITEM_TINY_MUSHROOM, ITEM_BIG_MUSHROOM, ITEM_BALM_MUSHROOM, ITEM_RARE_BONE, ITEM_RELIC_COPPER,
    ITEM_RELIC_SILVER, ITEM_RELIC_GOLD, ITEM_RELIC_VASE, ITEM_RELIC_BAND, ITEM_RELIC_STATUE, ITEM_RELIC_CROWN,
};

static u32 Units(void)
{
    return VarGet(VAR_ASHEN_REBUILD) & 0x1FFF;
}

static u32 Rewarded(void)
{
    return VarGet(VAR_ASHEN_REBUILD) >> 13;
}

static u32 StageOf(u32 units)
{
    u32 s = 0;
    while (s < ARRAY_COUNT(sStageUnits) && units >= sStageUnits[s])
        s++;
    return s;
}

static void AddUnits(u32 n)
{
    u32 u = Units() + n;
    if (u > 0x1FFF)
        u = 0x1FFF;
    VarSet(VAR_ASHEN_REBUILD, (Rewarded() << 13) | u);
}

static void BufferYen(u8 *dst, u32 units)
{
    u8 *p = ConvertIntToDecimalStringN(dst, units * 100, STR_CONV_MODE_LEFT_ALIGN, 7);
    (void)p;
}

// special: VAR_RESULT = stage reached (0-4), VAR_0x8005 = stages rewarded, VAR_0x8006 = the next stage (1-4),
// STR_VAR_3 = money still needed for it
void AshenRebuildStage(void)
{
    u32 units = Units(), s = StageOf(units);
    gSpecialVar_Result = s;
    gSpecialVar_0x8005 = Rewarded();
    gSpecialVar_0x8006 = s + 1;
    if (s < ARRAY_COUNT(sStageUnits))
        BufferYen(gStringVar3, sStageUnits[s] - units);   // STR_VAR_3: the money box prints through STR_VAR_1
}

// special: VAR_0x8004 = units of ¥100 donated
void AshenRebuildAdd(void)
{
    AddUnits(gSpecialVar_0x8004);
}

// special: one more stage rewarded
void AshenRebuildMarkRewarded(void)
{
    u32 r = Rewarded();
    if (r < 7)
        VarSet(VAR_ASHEN_REBUILD, ((r + 1) << 13) | Units());
}

static u32 ValuablesUnits(void)
{
    u32 i, total = 0;
    for (i = 0; i < ARRAY_COUNT(sValuables); i++)
    {
        u32 n = CountTotalItemQuantityInBag(sValuables[i]);
        total += n * GetItemPrice(sValuables[i]);
    }
    return total / 100;
}

// special: VAR_RESULT = what the valuables in the BAG are worth (units of ¥100, 0 = none), STR_VAR_2 = in money
void AshenRebuildValuables(void)
{
    u32 u = ValuablesUnits();
    gSpecialVar_Result = u;
    BufferYen(gStringVar2, u);
}

// special: give them all
void AshenRebuildDonateValuables(void)
{
    u32 i, u = ValuablesUnits();
    for (i = 0; i < ARRAY_COUNT(sValuables); i++)
    {
        u32 n = CountTotalItemQuantityInBag(sValuables[i]);
        if (n)
            RemoveBagItem(sValuables[i], n);
    }
    AddUnits(u);
}
