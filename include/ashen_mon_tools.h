#ifndef GUARD_ASHEN_MON_TOOLS_H
#define GUARD_ASHEN_MON_TOOLS_H

void AshenMT_PushNames(void);
void AshenMT_TakePick(void);
void AshenMT_BufferMon(void);
void AshenMT_PushAbilitySlots(void);
void AshenMT_SetAbilitySlot(void);
void AshenMT_SetAnyAbility(void);
void AshenMT_TeachMove(void);
void AshenMT_ChooseMoveToReplace(void);
void AshenMT_ReplaceMove(void);
void AshenMT_SetRelearnAll(void);
void AshenMT_GiveMon(void);
void AshenMT_SetLevel(void);
void AshenMT_ChooseLevel(void);
void AshenMT_ChooseItemCount(void);
void AshenMT_CountItems(void);
void AshenMT_PushItems(void);
void AshenMT_PrepareItemCount(void);
void AshenMT_GiveItem(void);
void AshenMT_PushNatures(void);
void AshenMT_SetNature(void);
void AshenMT_ToggleShiny(void);
void AshenMT_PushBalls(void);
void AshenMT_SetBall(void);
void AshenMT_ToggleGender(void);
void AshenMT_NextForm(void);
void AshenMT_SetFriendship(void);
void AshenMT_CountBox(void);
void AshenMT_ReleaseBox(void);
void AshenMT_CheckWonderTrade(void);
void AshenMT_DoWonderTrade(void);
void AshenMT_SetTimeOfDay(void);
bool8 AshenMT_TimeNeedsRefresh(void);
void AshenMT_RefreshMapInPlace(void);

void AshenMT_InfoPanelInit(u8 listWindowId);
void AshenMT_InfoPanelShow(s32 itemId);
void AshenMT_InfoPanelDestroy(void);

#endif // GUARD_ASHEN_MON_TOOLS_H
