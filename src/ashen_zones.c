// Ashen Requiem: CONTAMINATED ZONES (Jan 2027, the owner's systems list). A battle fought on one of these maps carries the
// zone in (AshenBattleZoneInit, from CB2_InitBattle); ENDTURN_ASHEN_ZONE (battle_end_turn.c) then takes 1/16 max HP from
// every POKeMON that isn't immune:
//   RADIATION: the Core, the Furnace Tunnels, the Sunken Intake, the Cooling Stack, Mirewood. Immune: Poison and Steel
//              types, LEAD LINED, MAGIC GUARD.
//   ACID RAIN: Floodgate Road and the Brineworks (outdoors), only while it rains in the battle. Immune: Poison and Steel
//              types, MAGIC GUARD, OVERCOAT, SAFETY GOGGLES, anyone underground / underwater.
// No EWRAM data here (IWRAM static).
#include "global.h"
#include "battle.h"
#include "battle_util.h"
#include "event_data.h"
#include "ashen_zones.h"
#include "constants/abilities.h"
#include "constants/hold_effects.h"
#include "constants/maps.h"

static u8 sAshenZone;
u8 gAshenZoneForce; // tests / harness: 1 + zone forces that zone on every battle

void AshenBattleZoneInit(void)
{
    u16 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    sAshenZone = ASHEN_ZONE_NONE;
    if (gAshenZoneForce != 0)
    {
        sAshenZone = gAshenZoneForce - 1;
        return;
    }
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_FRONTIER))
        return;
    switch (map)
    {
    case MAP_THE_CORE:
    case MAP_FURNACE_TUNNELS:
    case MAP_SUNKEN_INTAKE:
    case MAP_COOLING_STACK_BASE:
    case MAP_COOLING_STACK_TOP:
    case MAP_MIREWOOD:
        sAshenZone = ASHEN_ZONE_RADIATION;
        break;
    case MAP_FLOODGATE_ROAD:
    case MAP_BRINEWORKS:
        sAshenZone = ASHEN_ZONE_ACID_RAIN;
        break;
    }
}

u32 AshenBattleZoneActive(void)
{
    if (sAshenZone == ASHEN_ZONE_ACID_RAIN && !(gBattleWeather & B_WEATHER_RAIN))
        return ASHEN_ZONE_NONE;
    return sAshenZone;
}

const u8 *AshenBattleZoneName(void)
{
    switch (AshenBattleZoneActive())
    {
    case ASHEN_ZONE_RADIATION: return COMPOUND_STRING("RADIATION");
    case ASHEN_ZONE_ACID_RAIN: return COMPOUND_STRING("ACID RAIN");
    default:                   return NULL;
    }
}

bool32 AshenZoneHurts(enum BattlerId battler, enum Ability ability, enum HoldEffect holdEffect)
{
    if (IS_BATTLER_OF_TYPE(battler, TYPE_POISON) || IS_BATTLER_OF_TYPE(battler, TYPE_STEEL))
        return FALSE;
    if (IsAbilityAndRecord(battler, ability, ABILITY_MAGIC_GUARD))
        return FALSE;
    if (gBattleMons[battler].volatiles.semiInvulnerable == STATE_UNDERGROUND
     || gBattleMons[battler].volatiles.semiInvulnerable == STATE_UNDERWATER)
        return FALSE;
    if (holdEffect == HOLD_EFFECT_ASHEN_LEAD_VEST) // Ashen Requiem: the vest keeps out radiation and acid rain
        return FALSE;
    if (sAshenZone == ASHEN_ZONE_RADIATION)
        return ability != ABILITY_LEAD_LINED;
    return ability != ABILITY_OVERCOAT && holdEffect != HOLD_EFFECT_SAFETY_GOGGLES;
}
