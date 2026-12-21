// Ashen Requiem: DAMAGE PREVIEW (round 38). The FIGHT menu's type box shows the damage range of the move under the cursor
// against the foe (as % of its max HP), worked out by the game's own damage formula through AI_CalcDamage: real abilities
// and held items on both sides (the AI's own view hides unrevealed ones), no crit, lowest and highest roll. Nothing in the
// battle changes: the AI's ability / hold-effect slots are put back afterwards.
#include "global.h"
#include "battle.h"
#include "battle_ai_util.h"
#include "battle_util.h"
#include "constants/battle.h"

bool32 AshenEstimateDamage(enum BattlerId atk, enum BattlerId def, enum Move move, u32 *outMin, u32 *outMax)
{
    enum Ability savedAbilities[MAX_BATTLERS_COUNT];
    enum HoldEffect savedHold[MAX_BATTLERS_COUNT];
    struct SimulatedDamage dmg;
    struct AiCalcValues aiCalc = {0};
    u32 b;

    if (gAiLogicData == NULL || gBattleStruct == NULL)
        return FALSE;
    for (b = 0; b < MAX_BATTLERS_COUNT; b++)
    {
        savedAbilities[b] = gAiLogicData->abilities[b];
        savedHold[b] = gAiLogicData->holdEffects[b];
    }
    for (b = 0; b < gBattlersCount; b++)
    {
        gAiLogicData->abilities[b] = GetBattlerAbility(b);
        gAiLogicData->holdEffects[b] = GetBattlerHoldEffect(b);
    }
    aiCalc.move = move;
    aiCalc.weather = AI_GetWeather();
    aiCalc.terrain = gFieldTimers.terrain;
    dmg = AI_CalcDamage(&aiCalc, atk, def);
    for (b = 0; b < MAX_BATTLERS_COUNT; b++)
    {
        gAiLogicData->abilities[b] = savedAbilities[b];
        gAiLogicData->holdEffects[b] = savedHold[b];
    }
    *outMin = dmg.minimum;
    *outMax = dmg.maximum;
    return TRUE;
}
