#include "global.h"
#include "test/battle.h"
#include "battle_util.h"
#include "text.h"
#include "constants/characters.h"

// Ashen Requiem: the Cinderhall species' signature moves and abilities (docs/ashen_requiem/cinderhall_species.md).
// Every move is an existing effect under a new name and type; these tests hold each one to what its description says.

ASSUMPTIONS
{
    ASSUME(GetMoveEffect(MOVE_DIRGE) == EFFECT_RETALIATE);
    ASSUME(MoveHasAdditionalEffect(MOVE_REDACT, MOVE_EFFECT_EERIE_SPELL));
    ASSUME(MoveHasAdditionalEffect(MOVE_SCRAM, MOVE_EFFECT_CLEAR_SMOG));
    ASSUME(GetMoveEffect(MOVE_DERAIL) == EFFECT_HIT_SWITCH_TARGET);
    ASSUME(MoveHasAdditionalEffect(MOVE_COOLANT_LEAK, MOVE_EFFECT_TOXIC));
    ASSUME(GetMoveEffect(MOVE_KLAXON) == EFFECT_DOUBLE_POWER_ON_ARG_STATUS);
    ASSUME(GetMoveEffect(MOVE_STUBBLE_BURN) == EFFECT_ICE_SPINNER);
    ASSUME(GetMoveEffect(MOVE_ISOTOPE_VENT) == EFFECT_SUPER_EFFECTIVE_ON_ARG);
    ASSUME(MoveHasAdditionalEffect(MOVE_PACKET_LOSS, MOVE_EFFECT_TOPSY_TURVY));
    ASSUME(GetMoveEffect(MOVE_SLAG_BURST) == EFFECT_STONE_AXE);
    ASSUME(GetMoveCategory(MOVE_SCRATCH) == DAMAGE_CATEGORY_PHYSICAL);
    ASSUME(GetMoveCategory(MOVE_SWIFT) == DAMAGE_CATEGORY_SPECIAL);
}

TEST("Ashen signature: every signature move has a name, a description, a type and an animation")
{
    enum Move move;

    for (move = MOVE_DIRGE; move < MOVES_COUNT_ASHEN; move++)
    {
        EXPECT_NE(GetMoveName(move)[0], EOS);
        EXPECT_NE(GetMoveDescription(move)[0], EOS);
        EXPECT_NE(GetMoveType(move), TYPE_NONE);
        if (GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
            EXPECT_GT(GetMovePower(move), 0);
        EXPECT_GT(GetMovePP(move), 0);
        EXPECT(gMovesInfo[move].battleAnimScript != NULL);
        EXPECT_NE(GetMoveEffect(move), EFFECT_PLACEHOLDER);
    }
    EXPECT_EQ(MOVES_COUNT, MOVES_COUNT_ASHEN);
}

TEST("Ashen signature: the names and descriptions fit their screens")
{
    enum Move move;
    enum Ability ability;

    for (move = MOVE_DIRGE; move < MOVES_COUNT_ASHEN; move++)
    {
        // the tightest of the move-name screens is the Contest screen's 59 px (battle 64, summary and relearner 72)
        EXPECT_LE(GetStringWidth(FONT_NARROWER, GetMoveName(move), 0), 59);
        EXPECT_LE(GetStringWidth(FONT_NARROWER, GetMoveDescription(move), 0), 144);
    }
    for (ability = ABILITY_LEAD_LINED; ability < ABILITIES_COUNT_ASHEN; ability++)
    {
        EXPECT_LE(GetStringWidth(FONT_NORMAL, gAbilitiesInfo[ability].name, 0), 144);
        EXPECT_LE(GetStringWidth(FONT_SMALL_NARROWER, gAbilitiesInfo[ability].name, 0), 76);     // the ability pop-up
        EXPECT_LE(GetStringWidth(FONT_NARROWER, gAbilitiesInfo[ability].description, 0), 146);
    }
}

TEST("Ashen signature: the species that own a signature move learn it by level")
{
    static const struct { enum Species species; enum Move move; } sOwners[] =
    {
        { SPECIES_MOURNAVEN,  MOVE_DIRGE },
        { SPECIES_LAMENTALON, MOVE_DIRGE },
        { SPECIES_REDACRANE,  MOVE_REDACT },
        { SPECIES_HEARTHULK,  MOVE_SCRAM },
        { SPECIES_FERROCUR,   MOVE_DERAIL },
        { SPECIES_NEWTRON,    MOVE_COOLANT_LEAK },
        { SPECIES_KLAXOWL,    MOVE_KLAXON },
        { SPECIES_STRAWISP,   MOVE_STUBBLE_BURN },
        { SPECIES_STUBBLAZE,  MOVE_STUBBLE_BURN },
    };
    u32 i, j;

    for (i = 0; i < ARRAY_COUNT(sOwners); i++)
    {
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(sOwners[i].species);
        u32 level = 0;

        for (j = 0; learnset[j].move != LEVEL_UP_MOVE_END; j++)
        {
            if (learnset[j].move == sOwners[i].move)
                level = learnset[j].level;
        }
        EXPECT_GE(level, 20);     // none is a first-route move
        EXPECT_LE(level, 65);     // and none comes after the postgame's wild levels
    }
}

TEST("Ashen signature: the species that own a signature ability have it in a slot a wild one can roll")
{
    // slots 0 and 1 are the two a wild POKeMON gets; slot 2 is the hidden one
    EXPECT_EQ(GetSpeciesAbility(SPECIES_SLAGAPACE, 0), ABILITY_LEAD_LINED);
    EXPECT_EQ(GetSpeciesAbility(SPECIES_FURNAPACE, 0), ABILITY_LEAD_LINED);
    EXPECT_EQ(GetSpeciesAbility(SPECIES_NEWTRON, 1), ABILITY_LEAD_LINED);
    EXPECT_EQ(GetSpeciesAbility(SPECIES_HEARTHULK, 1), ABILITY_LEAD_LINED);
    EXPECT_EQ(GetSpeciesAbility(SPECIES_WEIRGEON, 1), ABILITY_LEAD_LINED);     // it lives in the CORE's cooling outflow
    EXPECT_EQ(GetSpeciesAbility(SPECIES_TOPIARCHIN, 1), ABILITY_BRAMBLE);
    EXPECT_EQ(GetSpeciesAbility(SPECIES_MAZEQUILL, 1), ABILITY_BRAMBLE);
    EXPECT_NE(gAbilitiesInfo[ABILITY_LEAD_LINED].name[0], EOS);
    EXPECT_NE(gAbilitiesInfo[ABILITY_BRAMBLE].name[0], EOS);
}

SINGLE_BATTLE_TEST("Ashen signature: DIRGE doubles in power the turn after an ally faints")
{
    s16 damage[2];
    GIVEN {
        PLAYER(SPECIES_WYNAUT) { HP(1); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); SEND_OUT(player, 1); }
        TURN { MOVE(player, MOVE_DIRGE); }
        TURN { MOVE(player, MOVE_DIRGE); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &damage[0]);
        HP_BAR(opponent, captureDamage: &damage[1]);
    } THEN {
        EXPECT_MUL_EQ(damage[1], Q_4_12(2.0), damage[0]);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: DIRGE and KLAXON are sound moves, so SOUNDPROOF stops them")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_DIRGE; }
    PARAMETRIZE { move = MOVE_KLAXON; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_ELECTRODE) { Ability(ABILITY_SOUNDPROOF); }
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_SOUNDPROOF);
        NONE_OF { HP_BAR(opponent); }
    }
}

SINGLE_BATTLE_TEST("Ashen signature: REDACT cuts 3 PP from the target's last move")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); MOVE(player, MOVE_REDACT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_REDACT, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->pp[0], GetMovePP(MOVE_SCRATCH) - 4); // 1 for using Scratch, 3 redacted
    }
}

SINGLE_BATTLE_TEST("Ashen signature: REDACT is a slicing move, so REDACRANE's SHARPNESS boosts it", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_UNBURDEN; }
    PARAMETRIZE { ability = ABILITY_SHARPNESS; }
    GIVEN {
        PLAYER(SPECIES_REDACRANE) { Ability(ability); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_REDACT); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(1.5), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: SCRAM wipes the target's stat changes")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWORDS_DANCE); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_SCRAM); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWORDS_DANCE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRAM, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: DERAIL moves last and drags the target out")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(100); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_BULBASAUR) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_DERAIL); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DERAIL, player);
        HP_BAR(opponent);
        MESSAGE("The opposing Bulbasaur was dragged out!");
    }
}

SINGLE_BATTLE_TEST("Ashen signature: COOLANT LEAK badly poisons the target 30% of the time")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_COOLANT_LEAK); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_COOLANT_LEAK, player);
        HP_BAR(opponent);
        STATUS_ICON(opponent, badPoison: TRUE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: KLAXON hits a sleeping target twice as hard and wakes it", s16 damage)
{
    u32 status1;
    PARAMETRIZE { status1 = STATUS1_NONE; }
    PARAMETRIZE { status1 = STATUS1_SLEEP; }
    GIVEN {
        ASSUME(GetMoveEffectArg_Status(MOVE_KLAXON) == STATUS1_SLEEP);
        ASSUME(MoveHasAdditionalEffect(MOVE_KLAXON, MOVE_EFFECT_REMOVE_STATUS));
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Status1(status1); }
    } WHEN {
        TURN { MOVE(player, MOVE_KLAXON); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_KLAXON, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } THEN {
        EXPECT_EQ(opponent->status1, STATUS1_NONE);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: STUBBLE BURN burns every kind of terrain away")
{
    enum Move terrainMove;
    PARAMETRIZE { terrainMove = MOVE_GRASSY_TERRAIN; }      // FERN's gym
    PARAMETRIZE { terrainMove = MOVE_PSYCHIC_TERRAIN; }     // VESPER's
    PARAMETRIZE { terrainMove = MOVE_ELECTRIC_TERRAIN; }    // JUNO & TAL's
    PARAMETRIZE { terrainMove = MOVE_MISTY_TERRAIN; }       // MARA's
    GIVEN {
        ASSUME(GetMoveEffect(terrainMove) == EFFECT_TERRAIN);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, terrainMove); MOVE(player, MOVE_STUBBLE_BURN); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, terrainMove, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_STUBBLE_BURN, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ((u32)gFieldTimers.terrain, (u32)B_TERRAIN_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: BRAMBLE lays SPIKES on the attacker's side when hit by a physical move")
{
    enum Move move;

    PARAMETRIZE { move = MOVE_SCRATCH; }
    PARAMETRIZE { move = MOVE_SWIFT; }

    GIVEN {
        PLAYER(SPECIES_MAZEQUILL) { Ability(ABILITY_BRAMBLE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        if (move == MOVE_SCRATCH) {
            ABILITY_POPUP(player, ABILITY_BRAMBLE);
            MESSAGE("Spikes were scattered on the ground all around the opposing side!");
        } else {
            NONE_OF {
                ABILITY_POPUP(player, ABILITY_BRAMBLE);
                MESSAGE("Spikes were scattered on the ground all around the opposing side!");
            }
        }
    }
}

SINGLE_BATTLE_TEST("Ashen signature: BRAMBLE's SPIKES hurt the attacker's next POKeMON, and stop at three layers")
{
    GIVEN {
        PLAYER(SPECIES_TOPIARCHIN) { Ability(ABILITY_BRAMBLE); }
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT) { MaxHP(160); HP(160); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { MOVE(opponent, MOVE_SCRATCH); }
        TURN { SWITCH(opponent, 1); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_BRAMBLE);
        ABILITY_POPUP(player, ABILITY_BRAMBLE);
        ABILITY_POPUP(player, ABILITY_BRAMBLE);
        NONE_OF { ABILITY_POPUP(player, ABILITY_BRAMBLE); }     // the fourth hit: three layers is the most
        HP_BAR(opponent, damage: 40);                           // three layers: a quarter of 160
    }
}

SINGLE_BATTLE_TEST("Ashen signature: LEAD LINED takes no burn from a Core Shard", s16 damage)
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_IRON_FIST; }
    PARAMETRIZE { ability = ABILITY_LEAD_LINED; }
    GIVEN {
        PLAYER(SPECIES_HEARTHULK) { Ability(ability); MaxHP(160); HP(160); Item(ITEM_MOLTEN_CORE_SHARD); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_ROCK_THROW); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
        if (ability == ABILITY_LEAD_LINED) {
            NONE_OF { HP_BAR(player); }
        } else {
            HP_BAR(player, damage: 20);
        }
    } FINALLY {
        EXPECT_EQ(results[0].damage, results[1].damage);    // the ability changes nothing else
    }
}

SINGLE_BATTLE_TEST("Ashen signature: LEAD LINED pays nothing for a Rad Stim")
{
    GIVEN {
        PLAYER(SPECIES_SLAGAPACE) { Ability(ABILITY_LEAD_LINED); MaxHP(160); HP(80); Item(ITEM_MOLTEN_RAD_STIM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        NONE_OF { STATUS_ICON(player, poison: TRUE); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->status1, STATUS1_NONE);
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: LEAD LINED is healed by a Rad Tonic and keeps its defences")
{
    GIVEN {
        PLAYER(SPECIES_FURNAPACE) { Ability(ABILITY_LEAD_LINED); MaxHP(160); HP(40); Item(ITEM_GLOWING_RAD_TONIC); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        HP_BAR(player, damage: -80);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE);
        EXPECT_EQ(player->item, ITEM_NONE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: ISOTOPE VENT hits Steel super-effectively")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_REGISTEEL);
    } WHEN {
        TURN { MOVE(player, MOVE_ISOTOPE_VENT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ISOTOPE_VENT, player);
        HP_BAR(opponent);
        MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Ashen signature: ISOTOPE VENT badly poisons the target 30% of the time")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_ISOTOPE_VENT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ISOTOPE_VENT, player);
        HP_BAR(opponent);
        STATUS_ICON(opponent, badPoison: TRUE);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: PACKET LOSS flips the target's stat changes and taunts it")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SWORDS_DANCE); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_PACKET_LOSS); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWORDS_DANCE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PACKET_LOSS, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE - 2);
        EXPECT_NE((u32)opponent->volatiles.tauntTimer, 0);
        EXPECT_LE((u32)opponent->volatiles.tauntTimer, 2);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: PACKET LOSS flips the stat changes before it hits", s16 damage)
{
    enum Move boost;
    PARAMETRIZE { boost = MOVE_CELEBRATE; }
    PARAMETRIZE { boost = MOVE_AMNESIA; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(opponent, boost); MOVE(player, MOVE_PACKET_LOSS); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PACKET_LOSS, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_GT(results[1].damage, results[0].damage);
    }
}

SINGLE_BATTLE_TEST("Ashen signature: SLAG BURST leaves STEALTH ROCK on the target's side")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SLAG_BURST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SLAG_BURST, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT(IsHazardOnSide(B_SIDE_OPPONENT, HAZARDS_STEALTH_ROCK));
    }
}
