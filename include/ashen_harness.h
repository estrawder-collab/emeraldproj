#ifndef GUARD_ASHEN_HARNESS_H
#define GUARD_ASHEN_HARNESS_H

#define ASHEN_HARNESS_MAGIC 0x41534854 // "ASHT"

enum AshenHarnessCmd
{
    ASHEN_HARNESS_NONE,
    ASHEN_HARNESS_WARP,
    ASHEN_HARNESS_GIVEMON,
    ASHEN_HARNESS_HEAL,
    ASHEN_HARNESS_CREDITS,
    ASHEN_HARNESS_GIVEITEM,
    ASHEN_HARNESS_WILD,      // wild battle with .species at .level (result: 1 = shiny forced when .item == 1)
    ASHEN_HARNESS_SAVE,      // write the save (result = TrySavingData's status)
    ASHEN_HARNESS_COUNTITEM, // result = how many of .item are in the bag (255 max)
    ASHEN_HARNESS_PLAYBGM,   // play song .species as the BGM (music previews)
    ASHEN_HARNESS_SCRIPT,    // run script .item of sAshenHarnessScripts (0 MON TOOLS, 1 FIELD JOURNAL, 2 RADIO)
};

// Layout is read by tools/ashen/ashen_test.lua: keep the offsets.
struct AshenHarness
{
    u32 magic;      // 0
    u8 cmd;         // 4
    s8 mapGroup;    // 5
    s8 mapNum;      // 6
    u8 level;       // 7
    s16 x;          // 8
    s16 y;          // 10
    u16 species;    // 12
    u16 item;       // 14
    u16 done;       // 16 (counts finished commands)
    u8 result;      // 18
    u8 free;        // 19 (1 while the player can move, set every overworld frame)
    u32 frame;      // 20 (overworld frame counter)
};

extern struct AshenHarness gAshenHarness;
void AshenHarness_Poll(void);

#endif // GUARD_ASHEN_HARNESS_H
