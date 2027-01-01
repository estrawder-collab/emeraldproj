#include "global.h"
#include "test/battle.h"
#include "battle_util.h"

// Ashen Requiem: the RUSTBREAKER dealers' six bootleg tutor moves (MOVE BURNER, tools/ashen/gen_factions.py).

ASSUMPTIONS
{
    ASSUME(GetMoveEffect(MOVE_JURY_RIG) == EFFECT_TIDY_UP);
    ASSUME(MoveHasAdditionalEffect(MOVE_ACID_WASH, MOVE_EFFECT_CLEAR_SMOG));
    ASSUME(GetMoveEffect(MOVE_BLACKOUT_PULSE) == EFFECT_ICE_SPINNER);
    ASSUME(GetMoveEffect(MOVE_SCAVENGE) == EFFECT_STEAL_ITEM);
    ASSUME(GetMoveEffect(MOVE_PURGE_PROTOCOL) == EFFECT_ICE_SPINNER);
    ASSUME(MoveHasAdditionalEffect(MOVE_DATA_WIPE, MOVE_EFFECT_GASTRO_ACID));
}

SINGLE_BATTLE_TEST("Ashen bootleg: JURY-RIG raises Defense by 2 and clears only the user's own hazards")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SPIKES); MOVE(opponent, MOVE_SPIKES); }
        TURN { MOVE(player, MOVE_JURY_RIG); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 2);
        EXPECT(!IsHazardOnSide(B_SIDE_PLAYER, HAZARDS_SPIKES));
        EXPECT(IsHazardOnSide(B_SIDE_OPPONENT, HAZARDS_SPIKES));
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: ACID WASH hits Steel super-effectively and strips only the boosts")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_MAGNEMITE);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWORDS_DANCE); MOVE(player, MOVE_TICKLE); }
        TURN { MOVE(player, MOVE_ACID_WASH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ACID_WASH, player);
        MESSAGE("It's super effective!");
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponent->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: BLACKOUT PULSE doubles against a foe holding an item", s16 damage)
{
    enum Item item = ITEM_NONE;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_LEFTOVERS; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(item); }
    } WHEN {
        TURN { MOVE(player, MOVE_BLACKOUT_PULSE); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, UQ_4_12(2.0), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: BLACKOUT PULSE ends any terrain")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_ELECTRIC_TERRAIN); MOVE(player, MOVE_BLACKOUT_PULSE); }
    } THEN {
        EXPECT_EQ((u32)gFieldTimers.terrain, (u32)B_TERRAIN_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: SCAVENGE takes the foe's item")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(ITEM_LEFTOVERS); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCAVENGE); }
    } THEN {
        EXPECT_EQ(player->item, ITEM_LEFTOVERS);
        EXPECT_EQ(opponent->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: PURGE PROTOCOL is 1.5x on a Grass-type on top of type matchups", s16 damage)
{
    bool32 cursed = FALSE;
    PARAMETRIZE { cursed = FALSE; }
    PARAMETRIZE { cursed = TRUE; }
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_FORESTS_CURSE) == EFFECT_THIRD_TYPE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        if (cursed)
            TURN { MOVE(player, MOVE_FORESTS_CURSE); }
        TURN { MOVE(player, MOVE_PURGE_PROTOCOL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PURGE_PROTOCOL, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, UQ_4_12(3.0), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: PURGE PROTOCOL burns off Grassy and Misty Terrain only")
{
    enum Move terrainMove;
    u32 left;
    PARAMETRIZE { terrainMove = MOVE_GRASSY_TERRAIN; left = B_TERRAIN_NONE; }
    PARAMETRIZE { terrainMove = MOVE_MISTY_TERRAIN; left = B_TERRAIN_NONE; }
    PARAMETRIZE { terrainMove = MOVE_ELECTRIC_TERRAIN; left = B_TERRAIN_ELECTRIC; }
    PARAMETRIZE { terrainMove = MOVE_PSYCHIC_TERRAIN; left = B_TERRAIN_PSYCHIC; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, terrainMove); MOVE(player, MOVE_PURGE_PROTOCOL); }
    } THEN {
        EXPECT_EQ((u32)gFieldTimers.terrain, left);
    }
}

SINGLE_BATTLE_TEST("Ashen bootleg: DATA WIPE erases the foe's stat changes and suppresses its Ability")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWORDS_DANCE); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_DATA_WIPE); }
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT(gBattleMons[B_POSITION_OPPONENT_LEFT].volatiles.gastroAcid);
    }
}
