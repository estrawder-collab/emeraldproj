#ifndef GUARD_ASHEN_REMATCH_H
#define GUARD_ASHEN_REMATCH_H

extern u8 gAshenRematchLevel;
bool32 AshenRematchAvailable(void);
void AshenRematchArm(void);
void AshenRematchApplyToParty(struct Pokemon *party, u32 count);

#endif // GUARD_ASHEN_REMATCH_H
