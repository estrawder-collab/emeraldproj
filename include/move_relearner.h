#ifndef GUARD_MOVE_RELEARNER_H
#define GUARD_MOVE_RELEARNER_H

#include "constants/move_relearner.h"

void TeachMoveRelearnerMove(void);
void MoveRelearnerShowHideHearts(s32 move);
void MoveRelearnerShowHideCategoryIcon(s32);
void CB2_InitLearnMove(void);
bool32 CanBoxMonRelearnMoves(struct BoxPokemon *boxMon, enum MoveRelearnerStates state);
bool32 HasMoveToRelearn(struct BoxPokemon *boxMon, enum MoveRelearnerStates state);

extern enum MoveRelearnerStates gMoveRelearnerState;
extern enum RelearnMode gRelearnMode;
extern bool8 gAshenRelearnAll;
extern u8 gAshenRelearnFilter, gAshenRelearnType, gAshenRelearnOrder;
u32 AshenFilterAndSortMoveList(u16 *moves, u32 numMoves);
enum { ASHEN_RELEARN_SHOW_ALL, ASHEN_RELEARN_SHOW_TYPE, ASHEN_RELEARN_SHOW_PHYSICAL, ASHEN_RELEARN_SHOW_SPECIAL,
       ASHEN_RELEARN_SHOW_STATUS, ASHEN_RELEARN_SHOW_CONTACT, ASHEN_RELEARN_SHOW_NO_CONTACT };
enum { ASHEN_RELEARN_ORDER_NAME, ASHEN_RELEARN_ORDER_POWER, ASHEN_RELEARN_ORDER_TYPE };
u32 AshenCountAllLearnableMoves(struct BoxPokemon *boxMon);

#endif //GUARD_MOVE_RELEARNER_H
