#include "global.h"
#include "test/battle.h"
#include "battle_ai_util.h"

// Ashen Requiem: AI scoring for the Cinderhall signature moves and the Core Shard (owner's final systems checklist).

AI_SINGLE_BATTLE_TEST("Ashen AI: PACKET LOSS is picked to flip the player's boosts")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_NASTY_PLOT, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_PORYGON_Z) { Moves(MOVE_HEX, MOVE_PACKET_LOSS); }
    } WHEN {
        TURN { MOVE(player, MOVE_NASTY_PLOT); }
        TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_PACKET_LOSS); }
    }
}

AI_SINGLE_BATTLE_TEST("Ashen AI: a Core Shard holder at a quarter HP switches out")
{
    u32 hp;
    PARAMETRIZE { hp = 20; }
    PARAMETRIZE { hp = 200; }
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_SMART_SWITCHING);
        PLAYER(SPECIES_ZIGZAGOON) { Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_ZIGZAGOON) { HP(hp); MaxHP(200); Item(ITEM_DIM_CORE_SHARD); Moves(MOVE_SCRATCH); }
        OPPONENT(SPECIES_HARIYAMA) { Moves(MOVE_ROCK_SMASH); }
    } WHEN {
        if (hp == 20)
            TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_SWITCH(opponent, 1); }
        else
            TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_SCRATCH); }
    }
}

AI_SINGLE_BATTLE_TEST("Ashen AI: a Core Shard is not Tricked onto a Steel type")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT);
        PLAYER(SPECIES_SKARMORY) { Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_ALAKAZAM) { Item(ITEM_DIM_CORE_SHARD); Moves(MOVE_TRICK, MOVE_CONFUSION); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_CONFUSION); }
    }
}
