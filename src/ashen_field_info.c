// Ashen Requiem: BATTLE FIELD INFO. START in the battle's action menu swaps the bottom box for three lines: the field
// (weather, terrain, rooms, gravity, with turns left), then each side's screens, tailwind, safeguard, mist and hazards.
// START, A or B puts the menu back (battle_controller_player.c). No EWRAM data.
#include "global.h"
#include "ashen_zones.h"
#include "battle.h"
#include "battle_util.h"
#include "string_util.h"
#include "menu.h"
#include "text.h"
#include "window.h"
#include "constants/battle.h"

static u8 *Add(u8 *p, bool32 *first, const u8 *name, u32 turns)
{
    if (!*first)
    {
        *p++ = CHAR_COMMA;
        *p++ = CHAR_SPACE;
    }
    *first = FALSE;
    p = StringCopy(p, name);
    if (turns != 0)
    {
        *p++ = CHAR_SPACE;
        p = ConvertIntToDecimalStringN(p, turns, STR_CONV_MODE_LEFT_ALIGN, 2);
    }
    *p = EOS;
    return p;
}

static u8 *Field(u8 *p)
{
    bool32 first = TRUE;
    u32 w = gBattleWeather, d = gBattleStruct->weatherDuration;
    p = StringCopy(p, COMPOUND_STRING("FIELD: "));
    if (w & B_WEATHER_RAIN) p = Add(p, &first, COMPOUND_STRING("Rain"), d);
    else if (w & B_WEATHER_SUN) p = Add(p, &first, COMPOUND_STRING("Sun"), d);
    else if (w & B_WEATHER_SANDSTORM) p = Add(p, &first, COMPOUND_STRING("Sandstorm"), d);
    else if (w & B_WEATHER_HAIL) p = Add(p, &first, COMPOUND_STRING("Hail"), d);
    else if (w & B_WEATHER_SNOW) p = Add(p, &first, COMPOUND_STRING("Snow"), d);
    else if (w & B_WEATHER_FOG) p = Add(p, &first, COMPOUND_STRING("Fog"), d);
    else if (w & B_WEATHER_STRONG_WINDS) p = Add(p, &first, COMPOUND_STRING("Strong winds"), 0);
    switch (gFieldTimers.terrain)
    {
    case B_TERRAIN_GRASSY: p = Add(p, &first, COMPOUND_STRING("Grassy Terrain"), gFieldTimers.terrainTimer); break;
    case B_TERRAIN_MISTY: p = Add(p, &first, COMPOUND_STRING("Misty Terrain"), gFieldTimers.terrainTimer); break;
    case B_TERRAIN_ELECTRIC: p = Add(p, &first, COMPOUND_STRING("Electric Terrain"), gFieldTimers.terrainTimer); break;
    case B_TERRAIN_PSYCHIC: p = Add(p, &first, COMPOUND_STRING("Psychic Terrain"), gFieldTimers.terrainTimer); break;
    default: break;
    }
    if (gFieldStatuses & STATUS_FIELD_TRICK_ROOM) p = Add(p, &first, COMPOUND_STRING("Trick Room"), gFieldTimers.trickRoomTimer);
    if (gFieldStatuses & STATUS_FIELD_WONDER_ROOM) p = Add(p, &first, COMPOUND_STRING("Wonder Room"), gFieldTimers.wonderRoomTimer);
    if (gFieldStatuses & STATUS_FIELD_MAGIC_ROOM) p = Add(p, &first, COMPOUND_STRING("Magic Room"), gFieldTimers.magicRoomTimer);
    if (gFieldStatuses & STATUS_FIELD_GRAVITY) p = Add(p, &first, COMPOUND_STRING("Gravity"), gFieldTimers.gravityTimer);
    if (AshenBattleZoneName() != NULL) p = Add(p, &first, AshenBattleZoneName(), 0); // Ashen Requiem: contaminated zone
    if (first)
        p = StringCopy(p, COMPOUND_STRING("calm"));
    return p;
}

static u8 *Side(u8 *p, enum BattleSide side, const u8 *label)
{
    bool32 first = TRUE;
    u32 s = gSideStatuses[side];
    const struct SideTimer *t = &gSideTimers[side];
    p = StringCopy(p, label);
    if (s & SIDE_STATUS_REFLECT) p = Add(p, &first, COMPOUND_STRING("Reflect"), t->reflectTimer);
    if (s & SIDE_STATUS_LIGHTSCREEN) p = Add(p, &first, COMPOUND_STRING("Light Screen"), t->lightscreenTimer);
    if (s & SIDE_STATUS_AURORA_VEIL) p = Add(p, &first, COMPOUND_STRING("Aurora Veil"), t->auroraVeilTimer);
    if (s & SIDE_STATUS_TAILWIND) p = Add(p, &first, COMPOUND_STRING("Tailwind"), t->tailwindTimer);
    if (s & SIDE_STATUS_SAFEGUARD) p = Add(p, &first, COMPOUND_STRING("Safeguard"), t->safeguardTimer);
    if (s & SIDE_STATUS_MIST) p = Add(p, &first, COMPOUND_STRING("Mist"), t->mistTimer);
    if (IsHazardOnSide(side, HAZARDS_STEALTH_ROCK)) p = Add(p, &first, COMPOUND_STRING("Stealth Rock"), 0);
    if (IsHazardOnSide(side, HAZARDS_STEELSURGE)) p = Add(p, &first, COMPOUND_STRING("Steelsurge"), 0);
    if (IsHazardOnSide(side, HAZARDS_SPIKES))
    {
        p = Add(p, &first, COMPOUND_STRING("Spikes x"), 0);
        p = ConvertIntToDecimalStringN(p, t->spikesAmount, STR_CONV_MODE_LEFT_ALIGN, 1);
    }
    if (IsHazardOnSide(side, HAZARDS_TOXIC_SPIKES))
    {
        p = Add(p, &first, COMPOUND_STRING("Toxic Spikes x"), 0);
        p = ConvertIntToDecimalStringN(p, t->toxicSpikesAmount, STR_CONV_MODE_LEFT_ALIGN, 1);
    }
    if (IsHazardOnSide(side, HAZARDS_STICKY_WEB)) p = Add(p, &first, COMPOUND_STRING("Sticky Web"), 0);
    if (first)
        p = StringCopy(p, COMPOUND_STRING("nothing"));
    return p;
}

// draws the three lines over the bottom box (B_WIN_MSG covers the prompt and the action menu)
void AshenShowFieldInfo(void)
{
    static const u8 sColors[3] = {15, 1, 6};
    u8 line[96];
    FillWindowPixelBuffer(B_WIN_MSG, PIXEL_FILL(0xF));
    Field(line);
    AddTextPrinterParameterized4(B_WIN_MSG, FONT_SMALL_NARROW, 2, 0, 0, 0, sColors, TEXT_SKIP_DRAW, line);
    Side(line, B_SIDE_PLAYER, COMPOUND_STRING("YOU: "));
    AddTextPrinterParameterized4(B_WIN_MSG, FONT_SMALL_NARROW, 2, 10, 0, 0, sColors, TEXT_SKIP_DRAW, line);
    Side(line, B_SIDE_OPPONENT, COMPOUND_STRING("FOE: "));
    AddTextPrinterParameterized4(B_WIN_MSG, FONT_SMALL_NARROW, 2, 20, 0, 0, sColors, TEXT_SKIP_DRAW, line);
    PutWindowTilemap(B_WIN_MSG);
    CopyWindowToVram(B_WIN_MSG, COPYWIN_FULL);
}
