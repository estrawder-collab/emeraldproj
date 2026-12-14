// Ashen Requiem: THE WEIGH-IN, a daily fishing contest on Floodgate Road's pier (tools/ashen/gen_fishing.py writes the
// weighmaster's scripts). Each day names one of the canal's fish and a weight to beat; bring a heavier one of that
// species (any form) and win the day's prize. Weight = the species' weight scaled by the same size roll Emerald's
// Lotad/Seedot contests use (personality + IVs), 0.29x to 1.7x.
// VAR_ASHEN_FISH (0x4059): bits 0-14 = heaviest winning fish in hectograms, bit 15 = has won a weigh-in.
// No EWRAM data here: this file links before ashen_harness.c.
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "rtc.h"
#include "string_util.h"
#include "strings.h"
#include "constants/characters.h"
#include "constants/party_menu.h"
#include "constants/species.h"
#include "constants/vars.h"

static const u16 sAshenFishOfTheDay[] = {
    SPECIES_MAGIKARP, SPECIES_CHINCHOU, SPECIES_BARBOACH, SPECIES_BASCULIN,
    SPECIES_WHISCASH, SPECIES_LANTURN, SPECIES_GYARADOS, SPECIES_EELEKTROSS,
};

// sBigMonSizeTable from pokemon_size_record.c: {base, divisor, start}
static const s32 sSizeTable[][3] = {
    {  290,   1,      0 }, {  300,   1,     10 }, {  400,   2,    110 }, {  500,   4,    310 },
    {  600,  20,    710 }, {  700,  50,   2710 }, {  800, 100,   7710 }, {  900, 150,  17710 },
    { 1000, 150,  32710 }, { 1100, 100,  47710 }, { 1200,  50,  57710 }, { 1300,  20,  62710 },
    { 1400,   5,  64710 }, { 1500,   2,  65210 }, { 1600,   1,  65410 }, { 1700,   1,  65510 },
};

static u32 SizeHash(struct Pokemon *mon)
{
    u32 personality = GetMonData(mon, MON_DATA_PERSONALITY) & 0xFFFF;
    u32 hp = GetMonData(mon, MON_DATA_HP_IV) & 0xF, atk = GetMonData(mon, MON_DATA_ATK_IV) & 0xF;
    u32 def = GetMonData(mon, MON_DATA_DEF_IV) & 0xF, spe = GetMonData(mon, MON_DATA_SPEED_IV) & 0xF;
    u32 spa = GetMonData(mon, MON_DATA_SPATK_IV) & 0xF, spd = GetMonData(mon, MON_DATA_SPDEF_IV) & 0xF;
    u32 hi = (((atk ^ def) * hp) ^ (personality & 0xFF)) & 0xFF;
    u32 lo = (((spa ^ spd) * spe) ^ (personality >> 8)) & 0xFF;
    return (hi << 8) | lo;
}

// size factor in thousandths (1000 = average)
static u32 SizeFactor(u32 hash)
{
    u32 i;
    for (i = 1; i < ARRAY_COUNT(sSizeTable); i++)
        if ((s32)hash < sSizeTable[i][2])
            break;
    i--;
    return sSizeTable[i][0] + ((s32)hash - sSizeTable[i][2]) / sSizeTable[i][1];
}

static void BufferWeight(u8 *dst, u32 hg)
{
    dst = ConvertIntToDecimalStringN(dst, hg / 10, STR_CONV_MODE_LEFT_ALIGN, 5);
    *dst++ = CHAR_PERIOD;
    dst = ConvertIntToDecimalStringN(dst, hg % 10, STR_CONV_MODE_LEFT_ALIGN, 1);
    *dst++ = CHAR_SPACE;
    *dst++ = CHAR_k;
    *dst++ = CHAR_g;
    *dst = EOS;
}

static u32 Today(void)
{
    RtcCalcLocalTime();
    return gLocalTime.days;
}

static u32 TargetWeight(u32 day, u32 species)
{
    return GetSpeciesWeight(species) * (1050 + (day * 37) % 101) / 1000;
}

// VAR_RESULT = today's species; STR_VAR_1 = its name, STR_VAR_2 = the weight to beat
void AshenFishToday(void)
{
    u32 day = Today(), species = sAshenFishOfTheDay[day % ARRAY_COUNT(sAshenFishOfTheDay)];
    gSpecialVar_Result = species;
    StringCopy(gStringVar1, GetSpeciesName(species));
    BufferWeight(gStringVar2, TargetWeight(day, species));
}

// VAR_0x8004 = party slot (ChoosePartyMon). VAR_RESULT: 0 nothing / an egg, 1 not today's fish, 2 too light, 3 beat it.
// STR_VAR_2 = its weight; VAR_0x8005 = TRUE if it's a new record (wins only).
void AshenFishWeigh(void)
{
    u32 day = Today(), today = sAshenFishOfTheDay[day % ARRAY_COUNT(sAshenFishOfTheDay)];
    struct Pokemon *mon;
    u32 species, hg, record;

    gSpecialVar_0x8005 = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE)
    {
        gSpecialVar_Result = 0;
        return;
    }
    mon = &gPlayerParty[gSpecialVar_0x8004];
    species = GetMonData(mon, MON_DATA_SPECIES);
    if (species == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
    {
        gSpecialVar_Result = 0;
        return;
    }
    if (GET_BASE_SPECIES_ID(species) != GET_BASE_SPECIES_ID(today))
    {
        gSpecialVar_Result = 1;
        return;
    }
    hg = GetSpeciesWeight(species) * SizeFactor(SizeHash(mon)) / 1000;
    if (hg == 0)
        hg = 1;
    BufferWeight(gStringVar2, hg);
    if (hg <= TargetWeight(day, today))
    {
        gSpecialVar_Result = 2;
        return;
    }
    gSpecialVar_Result = 3;
    record = VarGet(VAR_ASHEN_FISH);
    if (hg > (record & 0x7FFF))
    {
        record = (record & 0x8000) | min(hg, 0x7FFF);
        gSpecialVar_0x8005 = TRUE;
    }
    VarSet(VAR_ASHEN_FISH, record | 0x8000);
}

// VAR_RESULT = the record in hectograms (0 if none); STR_VAR_3 = it as text
void AshenFishRecord(void)
{
    gSpecialVar_Result = VarGet(VAR_ASHEN_FISH) & 0x7FFF;
    BufferWeight(gStringVar3, gSpecialVar_Result);
}

// VAR_RESULT = today's prize (0-7)
void AshenFishPrize(void)
{
    gSpecialVar_Result = (Today() * 5 + 3) % 8;
}
