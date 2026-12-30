#include "global.h"
#include "test/battle.h"

// Ashen Requiem: the Cinderhall battle forms (tools/ashen/species/gimmick_forms/forms.py): four Mega Evolutions with
// their stones and four Gigantamax forms with their G-Max moves.

SINGLE_BATTLE_TEST("Ashen forms: each Cinderhall Mega Stone Mega Evolves its species")
{
    u32 species, item, mega;
    PARAMETRIZE { species = SPECIES_LAMENTALON;  item = ITEM_LAMENTALONITE;  mega = SPECIES_LAMENTALON_MEGA; }
    PARAMETRIZE { species = SPECIES_CHARBROCK;   item = ITEM_CHARBROCKITE;   mega = SPECIES_CHARBROCK_MEGA; }
    PARAMETRIZE { species = SPECIES_TREADNOUGHT; item = ITEM_TREADNOUGHTITE; mega = SPECIES_TREADNOUGHT_MEGA; }
    PARAMETRIZE { species = SPECIES_PHAROPOD;    item = ITEM_PHAROPODITE;    mega = SPECIES_PHAROPOD_MEGA; }
    GIVEN {
        PLAYER(species) { Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE, gimmick: GIMMICK_MEGA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MEGA_EVOLUTION, player);
    } THEN {
        EXPECT_EQ(player->species, mega);
        EXPECT_EQ(player->ability, gSpeciesInfo[mega].abilities[0]);
    }
}

SINGLE_BATTLE_TEST("Ashen forms: each Cinderhall Gigantamax form uses its own G-Max move")
{
    u32 species, move, gmax;
    PARAMETRIZE { species = SPECIES_HEARTHULK; move = MOVE_ROCK_SLIDE;   gmax = MOVE_G_MAX_ASHFALL; }
    PARAMETRIZE { species = SPECIES_KLAXOWL;   move = MOVE_PSYCHIC;      gmax = MOVE_G_MAX_SIREN; }
    PARAMETRIZE { species = SPECIES_OHMERON;   move = MOVE_THUNDERBOLT;  gmax = MOVE_G_MAX_LIVE_WIRE; }
    PARAMETRIZE { species = SPECIES_WEIRGEON;  move = MOVE_SURF;         gmax = MOVE_G_MAX_FLOODGATE; }
    GIVEN {
        PLAYER(species) { GigantamaxFactor(TRUE); Moves(move); }
        OPPONENT(SPECIES_SNORLAX);
    } WHEN {
        TURN { MOVE(player, move, gimmick: GIMMICK_DYNAMAX); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, gmax, player);
    } THEN {
        EXPECT(gSpeciesInfo[player->species].isGigantamax);
    }
}

SINGLE_BATTLE_TEST("Ashen forms: G-Max Ashfall traps the foe, G-Max Floodgate slows it")
{
    u32 species, move;
    PARAMETRIZE { species = SPECIES_HEARTHULK; move = MOVE_ROCK_SLIDE; }
    PARAMETRIZE { species = SPECIES_WEIRGEON;  move = MOVE_SURF; }
    GIVEN {
        PLAYER(species) { GigantamaxFactor(TRUE); Moves(move); }
        OPPONENT(SPECIES_SNORLAX);
    } WHEN {
        TURN { MOVE(player, move, gimmick: GIMMICK_DYNAMAX); }
    } THEN {
        if (species == SPECIES_HEARTHULK)
            EXPECT(opponent->volatiles.wrapped);
        else
            EXPECT_LT(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

TEST("Ashen forms: every form shares its base's Pokedex number and has its own pictures")
{
    static const u16 forms[][2] = {
        {SPECIES_LAMENTALON, SPECIES_LAMENTALON_MEGA}, {SPECIES_CHARBROCK, SPECIES_CHARBROCK_MEGA},
        {SPECIES_TREADNOUGHT, SPECIES_TREADNOUGHT_MEGA}, {SPECIES_PHAROPOD, SPECIES_PHAROPOD_MEGA},
        {SPECIES_HEARTHULK, SPECIES_HEARTHULK_GMAX}, {SPECIES_KLAXOWL, SPECIES_KLAXOWL_GMAX},
        {SPECIES_OHMERON, SPECIES_OHMERON_GMAX}, {SPECIES_WEIRGEON, SPECIES_WEIRGEON_GMAX},
    };
    u32 i;
    for (i = 0; i < ARRAY_COUNT(forms); i++)
    {
        EXPECT_EQ((u32)gSpeciesInfo[forms[i][1]].natDexNum, (u32)gSpeciesInfo[forms[i][0]].natDexNum);
        EXPECT_NE(gSpeciesInfo[forms[i][1]].frontPic, gSpeciesInfo[forms[i][0]].frontPic);
        EXPECT_NE(gSpeciesInfo[forms[i][1]].backPic, gSpeciesInfo[forms[i][0]].backPic);
        EXPECT_EQ(gSpeciesInfo[forms[i][1]].formChangeTable, gSpeciesInfo[forms[i][0]].formChangeTable);
        EXPECT_EQ((u32)gSpeciesInfo[forms[i][1]].isMegaEvolution, (u32)(i < 4));
        EXPECT_EQ((u32)gSpeciesInfo[forms[i][1]].isGigantamax, (u32)(i >= 4));
    }
}
