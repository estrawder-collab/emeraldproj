#include "global.h"
#include "test/battle.h"

// Ashen Requiem: the Cinderhall forms' abilities (owner's implementation spec, Jan 2027).

SINGLE_BATTLE_TEST("Ashen ability: FALLOUT AURA chips non-Poison / non-Steel POKeMON by 1/8 while weather is up")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); }
        OPPONENT(SPECIES_WOBBUFFET) { Ability(ABILITY_FALLOUT_AURA); }
    } WHEN {
        TURN { MOVE(player, MOVE_SUNNY_DAY); }
    } SCENE {
        MESSAGE("The fallout burns Wobbuffet!");
        HP_BAR(player, damage: 20);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: FALLOUT AURA does nothing with no weather or terrain and spares Steel types")
{
    GIVEN {
        PLAYER(SPECIES_MAGNEMITE);
        OPPONENT(SPECIES_WOBBUFFET) { Ability(ABILITY_FALLOUT_AURA); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_SUNNY_DAY); }
    } SCENE {
        NONE_OF { MESSAGE("The fallout burns Magnemite!"); }
    }
}

SINGLE_BATTLE_TEST("Ashen ability: MYCELIAL NETWORK heals 1/8 at the end of a turn in Grassy Terrain")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Ability(ABILITY_MYCELIAL_NETWORK); HP(1); MaxHP(160); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_GRASSY_TERRAIN); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_MYCELIAL_NETWORK);
        HP_BAR(player, damage: -20);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: SLAG SCATTER lays Stealth Rock on the attacker's side when hit by a physical move")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_SCRATCH; }
    PARAMETRIZE { move = MOVE_SWIFT; }
    GIVEN {
        PLAYER(SPECIES_SKARMORY) { Ability(ABILITY_SLAG_SCATTER); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        if (move == MOVE_SCRATCH) {
            ABILITY_POPUP(player, ABILITY_SLAG_SCATTER);
            MESSAGE("Pointed stones float in the air on the opposing side!");
        } else {
            NONE_OF { ABILITY_POPUP(player, ABILITY_SLAG_SCATTER); }
        }
    }
}

SINGLE_BATTLE_TEST("Ashen ability: BIT ROT stops the target's Leftovers until it switches out")
{
    PASSES_RANDOMLY(50, 100, RNG_STENCH);
    GIVEN {
        PLAYER(SPECIES_PORYGON_Z) { Ability(ABILITY_BIT_ROT); }
        OPPONENT(SPECIES_WOBBUFFET) { Item(ITEM_LEFTOVERS); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_BIT_ROT);
        MESSAGE("The opposing Wobbuffet's held item was corrupted!");
        NONE_OF { MESSAGE("The opposing Wobbuffet restored a little HP using its Leftovers!"); }
    }
}

SINGLE_BATTLE_TEST("Ashen ability: MELTDOWN CORE lays Stealth Rock on the foe's side on entry")
{
    GIVEN {
        PLAYER(SPECIES_WEEZING) { Ability(ABILITY_MELTDOWN_CORE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { }
    } SCENE {
        MESSAGE("Pointed stones float in the air on the opposing side!");
    }
}

SINGLE_BATTLE_TEST("Ashen ability: MELTDOWN CORE suppresses other abilities like Neutralizing Gas")
{
    GIVEN {
        PLAYER(SPECIES_WEEZING) { Ability(ABILITY_MELTDOWN_CORE); }
        OPPONENT(SPECIES_GYARADOS) { Ability(ABILITY_INTIMIDATE); }
    } WHEN {
        TURN { }
    } SCENE {
        NONE_OF { ABILITY_POPUP(opponent, ABILITY_INTIMIDATE); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: VIGIL PYRE hits twice, the second hit at 35%")
{
    s16 first, second;
    GIVEN {
        PLAYER(SPECIES_MAROWAK) { Ability(ABILITY_VIGIL_PYRE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &first);
        HP_BAR(opponent, captureDamage: &second);
    } THEN {
        EXPECT_MUL_EQ(first, Q_4_12(0.35), second);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: the Cinderhall forms carry their abilities")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { }
    } THEN {
        EXPECT_EQ(GetSpeciesAbility(SPECIES_WEEZING_CINDERHALL, 1), ABILITY_FALLOUT_AURA);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_PARASECT_CINDERHALL, 2), ABILITY_MYCELIAL_NETWORK);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_SKARMORY_CINDERHALL, 2), ABILITY_SLAG_SCATTER);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_LANTURN_CINDERHALL, 2), ABILITY_CHERENKOV_GLOW);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_CHINCHOU_CINDERHALL, 2), ABILITY_CHERENKOV_GLOW);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_PORYGON_Z_CINDERHALL, 2), ABILITY_BIT_ROT);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_WEEZING_CINDERHALL_MEGA, 0), ABILITY_MELTDOWN_CORE);
        EXPECT_EQ(GetSpeciesAbility(SPECIES_MAROWAK_CINDERHALL_MEGA, 0), ABILITY_VIGIL_PYRE);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: ILLUMINATE raises the holder's accuracy by 20%")
{
    PASSES_RANDOMLY(72, 100, RNG_ACCURACY);
    GIVEN {
        ASSUME(GetMoveAccuracy(MOVE_HYPNOSIS) == 60);
        PLAYER(SPECIES_STARYU) { Ability(ABILITY_ILLUMINATE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_HYPNOSIS); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HYPNOSIS, player);
    }
}

SINGLE_BATTLE_TEST("Ashen move: CINDER TOLL strikes twice with a Thick Club, the second hit at half power", s16 first, s16 second)
{
    PARAMETRIZE { }
    GIVEN {
        PLAYER(SPECIES_MAROWAK_CINDERHALL) { Item(ITEM_THICK_CLUB); }
        OPPONENT(SPECIES_UMBREON);
    } WHEN {
        TURN { MOVE(player, MOVE_CINDER_TOLL); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].first);
        HP_BAR(opponent, captureDamage: &results[i].second);
    } THEN {
        EXPECT_MUL_EQ(results[i].second, UQ_4_12(2.0), results[i].first);
    }
}

SINGLE_BATTLE_TEST("Ashen move: CINDER TOLL strikes once with no item")
{
    GIVEN {
        PLAYER(SPECIES_MAROWAK_CINDERHALL);
        OPPONENT(SPECIES_UMBREON);
    } WHEN {
        TURN { MOVE(player, MOVE_CINDER_TOLL); }
    } SCENE {
        HP_BAR(opponent);
        NOT HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: ASHFALL VEIL starts a sandstorm and powers up Ghost moves in it", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_PRESSURE; }
    PARAMETRIZE { ability = ABILITY_ASHFALL_VEIL; }
    GIVEN {
        PLAYER(SPECIES_GENGAR) { Ability(ability); }
        OPPONENT(SPECIES_TYRANITAR) { Ability(ABILITY_SAND_STREAM); }
    } WHEN {
        TURN { MOVE(player, MOVE_SHADOW_BALL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHADOW_BALL, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, UQ_4_12(1.2), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: HYDRO TURBINE ignores entry hazards")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_EMPOLEON) { Ability(ABILITY_HYDRO_TURBINE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_STEALTH_ROCK); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        NOT HP_BAR(player);
    }
}

SINGLE_BATTLE_TEST("Ashen ability: HYDRO TURBINE powers up Water moves in rain", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_TORRENT; }
    PARAMETRIZE { ability = ABILITY_HYDRO_TURBINE; }
    GIVEN {
        PLAYER(SPECIES_EMPOLEON) { Ability(ability); }
        OPPONENT(SPECIES_SNORLAX);
    } WHEN {
        TURN { MOVE(opponent, MOVE_RAIN_DANCE); MOVE(player, MOVE_SURF); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SURF, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, UQ_4_12(1.3), results[1].damage);
    }
}
