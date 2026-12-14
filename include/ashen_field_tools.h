#ifndef GUARD_ASHEN_FIELD_TOOLS_H
#define GUARD_ASHEN_FIELD_TOOLS_H

bool32 AshenHasWaterfallTool(void);
bool32 AshenHasDiveTool(void);
bool32 AshenHasFlashTool(void);

extern bool8 gAshenFlyTool;  // the SIGNAL FLARE opened the fly map: no POKeMON cut-in, B goes back to the field
void CB2_AshenOpenFlyMapWithFlare(void);
bool32 AshenCanUseSignalFlare(void);

u32 AshenCountBadges(void);  // the 8 gym badges plus the story badges 9 and 10

#endif // GUARD_ASHEN_FIELD_TOOLS_H
