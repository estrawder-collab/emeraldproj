// Ashen Requiem: WASTELAND ITEMS (Jan 2027, the owner's wasteland plan). Items 908-913.
// Held (battle code marked "Ashen Requiem" next to each):
//   LEAD-LINED VEST       no weather chip (sand, hail), no radiation / acid rain zones, no CORE SHARD sear; Poison moves
//                         -20%; Speed -10% (battle_end_turn.c, ashen_zones.c, battle_hold_effects.c, battle_util.c,
//                         battle_main.c)
//   OVERCLOCKED CAPACITOR Electric / Steel moves x1.25, 1/16 max HP recoil after such a hit (battle_util.c
//                         GetAshenRadioModifier, battle_hold_effects.c TryAshenCapacitor)
//   SPORE FILTER          immune to powders; cures sleep or poison once, then it's spent (like a Chesto / Pecha)
//   CONTRABAND INHIBITOR  the holder's ability is off (GetBattlerAbilityInternal); Def and Sp.Def x1.2
// Bag: FILTERED RATIONS (60 HP, 100 for a Poison or Steel type, here) and DECON SPRAY (poison, burn, confusion).
// No EWRAM data here.
#include "global.h"
#include "pokemon.h"
#include "constants/items.h"

// the HP a FILTERED RATIONS restores to this POKeMON (other items keep their amount)
u32 AshenRationsHeal(struct Pokemon *mon, enum Item item, u32 amount)
{
    enum Species species;
    if (item != ITEM_FILTERED_RATIONS)
        return amount;
    species = GetMonData(mon, MON_DATA_SPECIES);
    if (gSpeciesInfo[species].types[0] == TYPE_POISON || gSpeciesInfo[species].types[1] == TYPE_POISON
     || gSpeciesInfo[species].types[0] == TYPE_STEEL || gSpeciesInfo[species].types[1] == TYPE_STEEL)
        return 100;
    return amount;
}
