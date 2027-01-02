#include "global.h"
#include "test/test.h"
#include "pokemon.h"
#include "move.h"
#include "constants/moves.h"

// Ashen Requiem: PP Max doubles a move's PP; each PP Up adds a third of the base.
TEST("Ashen PP Max doubles a move's PP")
{
    u32 base = GetMovePP(MOVE_TACKLE);
    EXPECT_EQ(CalculatePPWithBonus(MOVE_TACKLE, 0, 0), base);
    EXPECT_EQ(CalculatePPWithBonus(MOVE_TACKLE, 1, 0), base + base / 3);
    EXPECT_EQ(CalculatePPWithBonus(MOVE_TACKLE, 3, 0), base * 2);
    EXPECT_EQ(CalculatePPWithBonus(MOVE_TACKLE, 3 << 6, 3), base * 2);
    EXPECT_LE(CalculatePPWithBonus(MOVE_SPLASH, 3, 0), 127);
}
