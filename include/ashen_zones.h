#ifndef GUARD_ASHEN_ZONES_H
#define GUARD_ASHEN_ZONES_H

// Ashen Requiem: contaminated zones (src/ashen_zones.c)
enum { ASHEN_ZONE_NONE, ASHEN_ZONE_RADIATION, ASHEN_ZONE_ACID_RAIN };

extern u8 gAshenZoneForce;
void AshenBattleZoneInit(void);
u32 AshenBattleZoneActive(void);
bool32 AshenZoneHurts(enum BattlerId battler, enum Ability ability, enum HoldEffect holdEffect);
const u8 *AshenBattleZoneName(void);

#endif // GUARD_ASHEN_ZONES_H
