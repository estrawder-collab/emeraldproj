#include "global.h"
#include "test/battle.h"
#include "ashen_zones.h"

// Ashen Requiem: contaminated zones (src/ashen_zones.c)

SINGLE_BATTLE_TEST("Ashen zone: radiation hurts each non-immune POKeMON by 1/16 at the end of the turn")
{
    s16 dmgPlayer, dmgOpponent;
    GIVEN {
        gAshenZoneForce = 1 + ASHEN_ZONE_RADIATION;
        PLAYER(SPECIES_WOBBUFFET) { HP(160); MaxHP(160); }
        OPPONENT(SPECIES_WYNAUT) { HP(160); MaxHP(160); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        MESSAGE("The air here is thick with radiation!");
        MESSAGE("The radiation here burns Wobbuffet!");
        HP_BAR(player, captureDamage: &dmgPlayer);
        MESSAGE("The radiation here burns the opposing Wynaut!");
        HP_BAR(opponent, captureDamage: &dmgOpponent);
    } THEN {
        EXPECT_EQ(dmgPlayer, 10);
        EXPECT_EQ(dmgOpponent, 10);
        gAshenZoneForce = 0;
    }
}

SINGLE_BATTLE_TEST("Ashen zone: Poison, Steel and Magic Guard are immune to radiation")
{
    u32 species, ability;
    PARAMETRIZE { species = SPECIES_GRIMER; ability = ABILITY_STENCH; }
    PARAMETRIZE { species = SPECIES_MAGNEMITE; ability = ABILITY_STURDY; }
    PARAMETRIZE { species = SPECIES_CLEFAIRY; ability = ABILITY_MAGIC_GUARD; }
    GIVEN {
        gAshenZoneForce = 1 + ASHEN_ZONE_RADIATION;
        PLAYER(species) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); MOVE(opponent, MOVE_CELEBRATE); }
    } THEN {
        EXPECT_EQ(player->hp, player->maxHP);
        gAshenZoneForce = 0;
    }
}

SINGLE_BATTLE_TEST("Ashen zone: acid rain only hurts while it rains")
{
    bool32 rain;
    PARAMETRIZE { rain = FALSE; }
    PARAMETRIZE { rain = TRUE; }
    GIVEN {
        gAshenZoneForce = 1 + ASHEN_ZONE_ACID_RAIN;
        PLAYER(SPECIES_WOBBUFFET) { HP(160); MaxHP(160); }
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, rain ? MOVE_RAIN_DANCE : MOVE_CELEBRATE); }
    } THEN {
        if (rain)
            EXPECT_EQ(player->hp, 150);
        else
            EXPECT_EQ(player->hp, 160);
        gAshenZoneForce = 0;
    }
}
