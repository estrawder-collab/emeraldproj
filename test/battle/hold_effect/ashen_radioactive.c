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

SINGLE_BATTLE_TEST("Ashen: Core Shards boost special moves by 20, 35 and 50 percent", s16 damage)
{
    enum Item item;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_DIM_CORE_SHARD; }
    PARAMETRIZE { item = ITEM_GLOWING_CORE_SHARD; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; }
    GIVEN {
        ASSUME(GetMoveCategory(MOVE_SWIFT) == DAMAGE_CATEGORY_SPECIAL);
        PLAYER(SPECIES_GRIMER) { Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SWIFT); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.2), results[1].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.35), results[2].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[3].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen: Core Shards boost physical Fire and Poison moves but not other physical moves", s16 damage)
{
    enum Item item;
    enum Move move;
    PARAMETRIZE { item = ITEM_NONE; move = MOVE_POISON_JAB; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; move = MOVE_POISON_JAB; }
    PARAMETRIZE { item = ITEM_NONE; move = MOVE_SCRATCH; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; move = MOVE_SCRATCH; }
    GIVEN {
        PLAYER(SPECIES_GRIMER) { Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
        EXPECT_EQ(results[2].damage, results[3].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen: Core Shards sear the holder and the foe for 1/16, 1/12 and 1/8 max HP at the end of the turn")
{
    enum Item item;
    s16 burn;
    PARAMETRIZE { item = ITEM_DIM_CORE_SHARD; burn = 10; }
    PARAMETRIZE { item = ITEM_GLOWING_CORE_SHARD; burn = 13; }
    PARAMETRIZE { item = ITEM_MOLTEN_CORE_SHARD; burn = 20; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); }
    } WHEN {
        TURN {}
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MON_HIT, player);
        HP_BAR(player, damage: burn);
        MESSAGE("The opposing Wobbuffet was hurt by the radiation!");
        HP_BAR(opponent, damage: burn);
    }
}

SINGLE_BATTLE_TEST("Ashen: the Core Shard's radiation spares Poison and Steel types and Magic Guard")
{
    enum Species species;
    enum Ability ability;
    PARAMETRIZE { species = SPECIES_GRIMER; ability = ABILITY_STENCH; }
    PARAMETRIZE { species = SPECIES_MAGNEMITE; ability = ABILITY_STURDY; }
    PARAMETRIZE { species = SPECIES_CLEFABLE; ability = ABILITY_MAGIC_GUARD; }
    GIVEN {
        PLAYER(species) { Ability(ability); MaxHP(160); HP(160); Item(ITEM_MOLTEN_CORE_SHARD); }
        OPPONENT(species) { Ability(ability); MaxHP(160); HP(160); }
    } WHEN {
        TURN {}
    } SCENE {
        NONE_OF { HP_BAR(player); HP_BAR(opponent); }
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Stim waits until its holder is at half HP")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(160); Item(ITEM_DIM_RAD_STIM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        NONE_OF { ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player); }
    } THEN {
        EXPECT_EQ(player->item, ITEM_DIM_RAD_STIM);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Stim powers the move 20 or 30 percent at half HP", s16 damage)
{
    enum Item item;
    PARAMETRIZE { item = ITEM_NONE; }
    PARAMETRIZE { item = ITEM_DIM_RAD_STIM; }
    PARAMETRIZE { item = ITEM_GLOWING_RAD_STIM; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(80); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.2), results[1].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.3), results[2].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Stim raises Attack, Sp. Atk and Speed, is used up and poisons its holder")
{
    enum Item item;
    u32 stages;
    PARAMETRIZE { item = ITEM_DIM_RAD_STIM; stages = 1; }
    PARAMETRIZE { item = ITEM_MOLTEN_RAD_STIM; stages = 2; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(80); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        STATUS_ICON(player, poison: TRUE);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + stages);
        EXPECT_EQ(player->statStages[STAT_SPATK], DEFAULT_STAT_STAGE + stages);
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + stages);
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Stim costs 1/4 max HP instead when its holder can't be poisoned")
{
    GIVEN {
        PLAYER(SPECIES_GRIMER) { MaxHP(160); HP(80); Item(ITEM_DIM_RAD_STIM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        HP_BAR(player, damage: 40);
        MESSAGE("Grimer was scorched by the radiation!");
    }
}

SINGLE_BATTLE_TEST("Ashen: Rad Tonics heal at a quarter HP, cure status and lower Defense and Sp. Def")
{
    enum Item item;
    s16 heal;
    PARAMETRIZE { item = ITEM_DIM_RAD_TONIC; heal = 56; }
    PARAMETRIZE { item = ITEM_GLOWING_RAD_TONIC; heal = 80; }
    PARAMETRIZE { item = ITEM_MOLTEN_RAD_TONIC; heal = 104; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(40); Status1(STATUS1_PARALYSIS); Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        HP_BAR(player, damage: -heal);
    } THEN {
        EXPECT_EQ(player->status1, STATUS1_NONE);
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen: a Rad Tonic waits until a quarter HP")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(160); HP(80); Item(ITEM_DIM_RAD_TONIC); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        NONE_OF { HP_BAR(player); }
    } THEN {
        EXPECT_EQ(player->item, ITEM_DIM_RAD_TONIC);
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
