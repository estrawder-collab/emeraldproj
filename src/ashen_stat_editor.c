// Ashen Requiem: the Demon stat editor. A field window that edits one party Pokemon's IVs, EVs and nature
// (the nature goes in as a hidden nature, like a mint). EVs have no 510 total: MAX_TOTAL_EVS is 252 x 6 here. Opened by `special OpenAshenStatEditor` with the party
// slot in VAR_0x8004 (from ChoosePartyMon). Sets VAR_RESULT to TRUE if the changes were saved.
//
// Controls: Up/Down pick a row, A switches between the IV and EV column, Left/Right change the value (IV by 1,
// EV by 4; on the nature row they cycle natures), L/R set 0 / the max, SELECT maxes all six IVs,
// B saves and closes, START closes without saving.

#include "global.h"
#include "ashen_stat_editor.h"
#include "event_data.h"
#include "main.h"
#include "menu.h"
#include "pokemon.h"
#include "script.h"
#include "sound.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/songs.h"

#define ROW_NATURE  NUM_STATS
#define NUM_ROWS    (NUM_STATS + 1)
#define COL_IV      0
#define COL_EV      1
#define LINE_HEIGHT 14
#define EV_STEP     4

struct AshenStatEditor
{
    u8 windowId;
    u8 row;
    u8 col;
    u8 nature;
    u8 iv[NUM_STATS];
    u8 ev[NUM_STATS];
};

static EWRAM_DATA struct AshenStatEditor sEditor = {0};

// Rows are shown in the summary screen's order: HP, Atk, Def, SpA, SpD, Spe.
static const u16 sIvData[NUM_STATS] = {MON_DATA_HP_IV, MON_DATA_ATK_IV, MON_DATA_DEF_IV, MON_DATA_SPATK_IV, MON_DATA_SPDEF_IV, MON_DATA_SPEED_IV};
static const u16 sEvData[NUM_STATS] = {MON_DATA_HP_EV, MON_DATA_ATK_EV, MON_DATA_DEF_EV, MON_DATA_SPATK_EV, MON_DATA_SPDEF_EV, MON_DATA_SPEED_EV};

static const u8 sText_HP[] = _("HP");
static const u8 sText_Atk[] = _("Atk");
static const u8 sText_Def[] = _("Def");
static const u8 sText_SpA[] = _("SpA");
static const u8 sText_SpD[] = _("SpD");
static const u8 sText_Spe[] = _("Spe");
static const u8 *const sRowLabels[NUM_STATS] = {sText_HP, sText_Atk, sText_Def, sText_SpA, sText_SpD, sText_Spe};
// Indexed by enum Stat (HP, Atk, Def, Speed, SpAtk, SpDef), for the nature's +/- line.
static const u8 *const sStatEnumLabels[NUM_STATS] = {sText_HP, sText_Atk, sText_Def, sText_Spe, sText_SpA, sText_SpD};

static const u8 sText_IV[] = _("IV");
static const u8 sText_EV[] = _("EV");
static const u8 sText_Nature[] = _("Nature");
static const u8 sText_Cursor[] = _("▶");
static const u8 sText_EvTotal[] = _("EVs ");
static const u8 sText_Slash[] = _("/");
static const u8 sText_Plus[] = _("+");
static const u8 sText_Minus[] = _(" -");
static const u8 sText_Neutral[] = _("neutral");
static const u8 sText_Help[] = _("A:IV/EV L/R:0/Max SEL:31s B:Save");

static const struct WindowTemplate sEditorWindowTemplate =
{
    .bg = 0,
    .tilemapLeft = 3,
    .tilemapTop = 2,
    .width = 24,
    .height = 16,
    .paletteNum = 15,
    .baseBlock = 8, // ends at 8 + 384 = 392, below the field message box's tiles
};

static struct Pokemon *GetEditedMon(void)
{
    return &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
}

static u32 GetEvTotal(void)
{
    u32 i, total = 0;
    for (i = 0; i < NUM_STATS; i++)
        total += sEditor.ev[i];
    return total;
}

static u32 GetEvMax(u32 stat)
{
    u32 room = MAX_TOTAL_EVS - (GetEvTotal() - sEditor.ev[stat]);
    return min(room, MAX_PER_STAT_EVS);
}

static void Print(const u8 *str, u32 x, u32 y)
{
    AddTextPrinterParameterized(sEditor.windowId, FONT_SMALL, str, x, y, TEXT_SKIP_DRAW, NULL);
}

static void DrawEditor(void)
{
    u8 buf[32];
    u8 *end;
    u32 i, y;
    struct Pokemon *mon = GetEditedMon();

    FillWindowPixelBuffer(sEditor.windowId, PIXEL_FILL(1));

    GetMonData(mon, MON_DATA_NICKNAME, buf);
    StringGet_Nickname(buf);
    Print(buf, 8, 1);
    end = StringCopy(buf, sText_EvTotal);
    end = ConvertIntToDecimalStringN(end, GetEvTotal(), STR_CONV_MODE_LEFT_ALIGN, 4);
    end = StringCopy(end, sText_Slash);
    ConvertIntToDecimalStringN(end, MAX_TOTAL_EVS, STR_CONV_MODE_LEFT_ALIGN, 4);
    Print(buf, 110, 1);

    for (i = 0; i < NUM_STATS; i++)
    {
        y = 1 + (i + 1) * LINE_HEIGHT;
        Print(sRowLabels[i], 12, y);
        Print(sText_IV, 56, y);
        ConvertIntToDecimalStringN(buf, sEditor.iv[i], STR_CONV_MODE_RIGHT_ALIGN, 2);
        Print(buf, 72, y);
        Print(sText_EV, 108, y);
        ConvertIntToDecimalStringN(buf, sEditor.ev[i], STR_CONV_MODE_RIGHT_ALIGN, 3);
        Print(buf, 124, y);
        if (sEditor.row == i)
            Print(sText_Cursor, sEditor.col == COL_IV ? 46 : 98, y);
    }

    y = 1 + (ROW_NATURE + 1) * LINE_HEIGHT;
    Print(sText_Nature, 12, y);
    Print(gNaturesInfo[sEditor.nature].name, 56, y);
    if (gNaturesInfo[sEditor.nature].statUp != gNaturesInfo[sEditor.nature].statDown)
    {
        end = StringCopy(buf, sText_Plus);
        end = StringCopy(end, sStatEnumLabels[gNaturesInfo[sEditor.nature].statUp]);
        end = StringCopy(end, sText_Minus);
        StringCopy(end, sStatEnumLabels[gNaturesInfo[sEditor.nature].statDown]);
        Print(buf, 124, y);
    }
    else
    {
        Print(sText_Neutral, 124, y);
    }
    if (sEditor.row == ROW_NATURE)
        Print(sText_Cursor, 2, y);

    Print(sText_Help, 8, 1 + (NUM_ROWS + 1) * LINE_HEIGHT);
    CopyWindowToVram(sEditor.windowId, COPYWIN_FULL);
}

static void SaveEdits(void)
{
    u32 i, value;
    struct Pokemon *mon = GetEditedMon();

    for (i = 0; i < NUM_STATS; i++)
    {
        value = sEditor.iv[i];
        SetMonData(mon, sIvData[i], &value);
        value = sEditor.ev[i];
        SetMonData(mon, sEvData[i], &value);
    }
    value = sEditor.nature;
    SetMonData(mon, MON_DATA_HIDDEN_NATURE, &value);
    CalculateMonStats(mon);
}

static void CloseEditor(u8 taskId, bool32 saved)
{
    if (saved)
        SaveEdits();
    gSpecialVar_Result = saved;
    ClearStdWindowAndFrame(sEditor.windowId, TRUE);
    RemoveWindow(sEditor.windowId);
    DestroyTask(taskId);
    ScriptContext_Enable();
}

static void ChangeValue(s32 delta)
{
    u32 r = sEditor.row;
    s32 value;

    if (r == ROW_NATURE)
    {
        value = sEditor.nature + (delta > 0 ? 1 : -1);
        sEditor.nature = (value + NUM_NATURES) % NUM_NATURES;
        return;
    }
    if (sEditor.col == COL_IV)
    {
        value = sEditor.iv[r] + delta;
        sEditor.iv[r] = (value < 0) ? 0 : min(value, MAX_PER_STAT_IVS);
    }
    else
    {
        value = sEditor.ev[r] + delta * EV_STEP;
        sEditor.ev[r] = (value < 0) ? 0 : min((u32)value, GetEvMax(r));
    }
}

static void SetToLimit(bool32 toMax)
{
    u32 r = sEditor.row;

    if (r == ROW_NATURE)
        return;
    if (sEditor.col == COL_IV)
        sEditor.iv[r] = toMax ? MAX_PER_STAT_IVS : 0;
    else
        sEditor.ev[r] = toMax ? GetEvMax(r) : 0;
}

static void Task_AshenStatEditor(u8 taskId)
{
    bool32 redraw = TRUE;
    u32 i;

    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        CloseEditor(taskId, TRUE);
        return;
    }
    if (JOY_NEW(START_BUTTON))
    {
        PlaySE(SE_SELECT);
        CloseEditor(taskId, FALSE);
        return;
    }

    if (JOY_REPEAT(DPAD_UP))
        sEditor.row = (sEditor.row + NUM_ROWS - 1) % NUM_ROWS;
    else if (JOY_REPEAT(DPAD_DOWN))
        sEditor.row = (sEditor.row + 1) % NUM_ROWS;
    else if (JOY_REPEAT(DPAD_LEFT))
        ChangeValue(-1);
    else if (JOY_REPEAT(DPAD_RIGHT))
        ChangeValue(1);
    else if (JOY_NEW(A_BUTTON) && sEditor.row != ROW_NATURE)
        sEditor.col ^= 1;
    else if (JOY_NEW(L_BUTTON))
        SetToLimit(FALSE);
    else if (JOY_NEW(R_BUTTON))
        SetToLimit(TRUE);
    else if (JOY_NEW(SELECT_BUTTON))
    {
        for (i = 0; i < NUM_STATS; i++)
            sEditor.iv[i] = MAX_PER_STAT_IVS;
    }
    else
        redraw = FALSE;

    if (redraw)
    {
        PlaySE(SE_DEX_SCROLL);
        DrawEditor();
    }
}

void OpenAshenStatEditor(void)
{
    u32 i;
    struct Pokemon *mon = GetEditedMon();

    for (i = 0; i < NUM_STATS; i++)
    {
        sEditor.iv[i] = GetMonData(mon, sIvData[i], NULL);
        sEditor.ev[i] = GetMonData(mon, sEvData[i], NULL);
    }
    sEditor.nature = GetMonData(mon, MON_DATA_HIDDEN_NATURE, NULL);
    sEditor.row = 0;
    sEditor.col = COL_IV;
    sEditor.windowId = AddWindow(&sEditorWindowTemplate);
    DrawStdWindowFrame(sEditor.windowId, FALSE);
    DrawEditor();
    CreateTask(Task_AshenStatEditor, 80);
}
