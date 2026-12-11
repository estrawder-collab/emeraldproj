#include "global.h"
#include "party_menu.h"
#include "test/battle.h"

// Ashen Requiem: radioactive items (Core Shard, Rad Stim, Rad Tonic, Ash Candy)

ASSUMPTIONS
{
    ASSUME(GetItemHoldEffect(ITEM_DIM_CORE_SHARD) == HOLD_EFFECT_ASHEN_CORE_SHARD);
    ASSUME(GetItemHoldEffect(ITEM_MOLTEN_RAD_STIM) == HOLD_EFFECT_ASHEN_RAD_STIM);
    ASSUME(GetItemHoldEffect(ITEM_DIM_RAD_TONIC) == HOLD_EFFECT_ASHEN_RAD_TONIC);
}

SINGLE_BATTLE_TEST("Ashen: Core Shards boost damage by 20, 35 and 50 percent", s16 damage)
{
    enum Item item;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_DIM_CORE_SHARD; }
    PARAMETRIZE { item = ITEM_GLOWING_CORE_SHARD; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.2), results[1].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.35), results[2].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[3].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen: Core Shards burn 1/16, 1/10 and 1/6 max HP at the end of the turn")
{
    enum Item item;
    s16 burn;
    PARAMETRIZE { item = ITEM_DIM_CORE_SHARD; burn = 10; }
    PARAMETRIZE { item = ITEM_GLOWING_CORE_SHARD; burn = 16; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; burn = 26; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MON_HIT, player);
        HP_BAR(player, damage: burn);
    }
}

SINGLE_BATTLE_TEST("Ashen: Magic Guard blocks the Core Shard's burn")
{
    GIVEN {
        PLAYER(SPECIES_CLEFABLE) { Ability(ABILITY_MAGIC_GUARD); MaxHP(160); HP(160); Item(ITEM_MOLTEN_CORE_SHARD); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        NONE_OF { HP_BAR(player); }
    }
}

SINGLE_BATTLE_TEST("Ashen: Rad Stims raise Attack and Sp. Atk on entry for HP, then are used up")
{
    enum Item item;
    s16 cost;
    u32 stages;
    PARAMETRIZE { item = ITEM_DIM_RAD_STIM; cost = 20; stages = 1; }
    PARAMETRIZE { item = ITEM_GLOWING_RAD_STIM; cost = 40; stages = 2; }
    PARAMETRIZE { item = ITEM_MOLTEN_RAD_STIM; cost = 53; stages = 3; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        HP_BAR(player, damage: cost);
        MESSAGE("Wobbuffet was scorched by the radiation!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + stages);
        EXPECT_EQ(player->statStages[STAT_SPATK], DEFAULT_STAT_STAGE + stages);
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Stim never knocks out its holder")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(10); Item(ITEM_MOLTEN_RAD_STIM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        HP_BAR(player, damage: 9);
    } THEN {
        EXPECT_EQ(player->hp, 1);
    }
}

SINGLE_BATTLE_TEST("Ashen: Rad Tonics heal at half HP, then badly poison the holder")
{
    enum Item item;
    s16 heal;
    PARAMETRIZE { item = ITEM_DIM_RAD_TONIC; heal = 64; }
    PARAMETRIZE { item = ITEM_GLOWING_RAD_TONIC; heal = 96; }
    PARAMETRIZE { item = ITEM_MOLTEN_RAD_TONIC; heal = 160; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(80); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        HP_BAR(player, damage: -min(heal, 80));
        STATUS_ICON(player, badPoison: TRUE);
    } THEN {
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Tonic still heals a POKeMON that can't be poisoned")
{
    GIVEN {
        ASSUME(GetSpeciesType(SPECIES_GRIMER, 0) == TYPE_POISON);
        PLAYER(SPECIES_GRIMER) { MaxHP(160); HP(80); Item(ITEM_DIM_RAD_TONIC); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        HP_BAR(player, damage: -64);
        NONE_OF { STATUS_ICON(player, badPoison: TRUE); }
    }
}

TEST("Ashen: Ash Candies scar exactly one IV by 4, 8 or 12")
{
    static const u16 items[] = {ITEM_DIM_ASH_CANDY, ITEM_GLOWING_ASH_CANDY, ITEM_MOLTEN_ASH_CANDY};
    static const u8 penalties[] = {4, 8, 12};
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 t, st, scarred, total;
    u32 iv = 31;

    for (t = 0; t < ARRAY_COUNT(items); t++)
    {
        CreateMon(mon, SPECIES_WOBBUFFET, 50, 0, OTID_STRUCT_PLAYER_ID);
        for (st = 0; st < NUM_STATS; st++)
            SetMonData(mon, MON_DATA_HP_IV + st, &iv);
        scarred = AshenApplyAshCandyScar(mon, items[t]);
        EXPECT_NE(scarred, 0);
        total = 0;
        for (st = 0; st < NUM_STATS; st++)
            total += GetMonData(mon, MON_DATA_HP_IV + st);
        EXPECT_EQ(total, 31 * NUM_STATS - penalties[t]);
        EXPECT_EQ(GetMonData(mon, MON_DATA_HP_IV + scarred - 1), 31 - penalties[t]);
    }
    EXPECT_EQ(AshenApplyAshCandyScar(mon, ITEM_RARE_CANDY), 0);
}
