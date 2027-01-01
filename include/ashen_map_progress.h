#ifndef GUARD_ASHEN_MAP_PROGRESS_H
#define GUARD_ASHEN_MAP_PROGRESS_H

bool32 AshenMapProgress(u16 mapsec, u16 *counts);   // caught/total pairs: trainers, items, species
bool32 AshenBufferMapProgressLines(u16 mapsec, u8 *caughtLine, u8 *trainersLine, u8 *itemsLine);
void AshenPrintMapProgressWindow(u8 win, const u8 *name, const u8 *caught, const u8 *trainers, const u8 *items);

#endif // GUARD_ASHEN_MAP_PROGRESS_H
