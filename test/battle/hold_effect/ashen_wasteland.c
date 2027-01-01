#include "global.h"
#include "test/battle.h"

// Ashen Requiem: wasteland held items (src/ashen_wasteland_items.c)

ASSUMPTIONS
{
    ASSUME(GetItemHoldEffect(ITEM_LEAD_LINED_VEST) == HOLD_EFFECT_ASHEN_LEAD_VEST);
    ASSUME(GetItemHoldEffect(ITEM_OVERCLOCKED_CAPACITOR) == HOLD_EFFECT_ASHEN_CAPACITOR);
    ASSUME(GetItemHoldEffect(ITEM_SPORE_FILTER) == HOLD_EFFECT_ASHEN_SPORE_FILTER);
    ASSUME(GetItemHoldEffect(ITEM_CONTRABAND_INHIBITOR) == HOLD_EFFECT_ASHEN_INHIBITOR);
}

SINGLE_BATTLE_TEST("Ashen: Lead-Lined Vest keeps off sandstorm damage")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Item(ITEM_LEAD_LINED_VEST); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SANDSTORM); }
    } SCENE {
        HP_BAR(opponent);
        NOT HP_BAR(player);
    }
}

SINGLE_BATTLE_TEST("Ashen: Lead-Lined Vest cuts Poison damage by 20 percent", s16 damage)
{
    enum Item item;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_LEAD_LINED_VEST; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(item); }
    } WHEN {
        TURN { MOVE(player, MOVE_POISON_JAB); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(0.8), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen: Overclock Cell costs 1/16 HP after an Electric move")
{
    s16 damage[1];
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Item(ITEM_OVERCLOCKED_CAPACITOR); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_THUNDER_SHOCK); }
    } SCENE {
        HP_BAR(opponent);
        HP_BAR(player, captureDamage: &damage[0]);
    } THEN {
        EXPECT_EQ(damage[0], player->maxHP / 16);
    }
}

SINGLE_BATTLE_TEST("Ashen: Overclock Cell does nothing for other types")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Item(ITEM_OVERCLOCKED_CAPACITOR); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        HP_BAR(opponent);
        NOT HP_BAR(player);
    }
}

SINGLE_BATTLE_TEST("Ashen: Spore Filter blocks powder moves")
{
    GIVEN {
        ASSUME(IsPowderMove(MOVE_SLEEP_POWDER));
        PLAYER(SPECIES_WOBBUFFET) { Item(ITEM_SPORE_FILTER); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SLEEP_POWDER); }
    } SCENE {
        NOT STATUS_ICON(player, sleep: TRUE);
    }
}

SINGLE_BATTLE_TEST("Ashen: Spore Filter cures poison once and is used up")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Item(ITEM_SPORE_FILTER); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_TOXIC); }
    } SCENE {
        STATUS_ICON(player, badPoison: TRUE);
        STATUS_ICON(player, none: TRUE);
    } THEN {
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen: Inhibitor Seal shuts off the holder's ability")
{
    GIVEN {
        ASSUME(GetSpeciesAbility(SPECIES_GYARADOS, 0) == ABILITY_INTIMIDATE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_GYARADOS) { Ability(ABILITY_INTIMIDATE); Item(ITEM_CONTRABAND_INHIBITOR); }
    } WHEN {
        TURN { }
    } SCENE {
        NOT ABILITY_POPUP(opponent, ABILITY_INTIMIDATE);
    }
}

SINGLE_BATTLE_TEST("Ashen: Inhibitor Seal raises Defense by 20 percent", s16 damage)
{
    enum Item item;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_CONTRABAND_INHIBITOR; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(item); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(1.2), results[0].damage);
    }
}
