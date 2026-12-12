// Ashen Requiem: photosensitivity notice, shown once on power-on before the copyright screen.
// The intro's 03:12 scene ends in a bright white-out flash (Task_AshenFlash_*, intro.c).
#include "global.h"
#include "bg.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "intro.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"

#define NOTICE_MIN_FRAMES   60    // ignore buttons for the first second
#define NOTICE_AUTO_FRAMES  600   // carry on by itself after ten seconds

static u16 sNoticeTimer;

static const struct BgTemplate sNoticeBgTemplates[] =
{
    {
        .bg = 0,
        .charBaseIndex = 2,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0,
    },
};

static const struct WindowTemplate sNoticeWindows[] =
{
    {
        .bg = 0,
        .tilemapLeft = 0,
        .tilemapTop = 0,
        .width = 30,
        .height = 20,
        .paletteNum = 15,
        .baseBlock = 1,
    },
    DUMMY_WIN_TEMPLATE
};

static const u8 sNoticeTitle[] = _("PHOTOSENSITIVITY WARNING");
static const u8 sNoticeBody[] = _(
    "A very small number of people may\n"
    "have seizures when they see\n"
    "flashing lights. This game's\n"
    "opening scene ends in a bright\n"
    "white flash. If you or your family\n"
    "have epilepsy, ask a doctor first.\n"
    "Stop if you feel dizzy or unwell.");
static const u8 sNoticePrompt[] = _("Press A to continue");

static const u8 sColorTitle[]  = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_RED, TEXT_COLOR_DARK_GRAY};
static const u8 sColorBody[]   = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_WHITE, TEXT_COLOR_DARK_GRAY};
static const u8 sColorPrompt[] = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_GRAY, TEXT_COLOR_DARK_GRAY};

static void VBlankCB_AshenNotice(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_AshenPhotosensitivityNotice(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankCallback(NULL);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        SetGpuReg(REG_OFFSET_BG0HOFS, 0);
        SetGpuReg(REG_OFFSET_BG0VOFS, 0);
        DmaFill16(3, 0, VRAM, VRAM_SIZE);
        DmaFill32(3, 0, OAM, OAM_SIZE);
        DmaFill16(3, 0, PLTT, PLTT_SIZE);
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        ResetPaletteFade();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sNoticeBgTemplates, ARRAY_COUNT(sNoticeBgTemplates));
        DeactivateAllTextPrinters();
        InitWindows(sNoticeWindows);
        LoadPalette(gStandardMenuPalette, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
        gPlttBufferUnfaded[0] = RGB(2, 2, 3);
        gPlttBufferFaded[0] = RGB(2, 2, 3);
        FillWindowPixelBuffer(0, PIXEL_FILL(0));
        AddTextPrinterParameterized3(0, FONT_NORMAL,
            (30 * 8 - GetStringWidth(FONT_NORMAL, sNoticeTitle, 0)) / 2, 6, sColorTitle, TEXT_SKIP_DRAW, sNoticeTitle);
        AddTextPrinterParameterized3(0, FONT_NORMAL, 16, 28, sColorBody, TEXT_SKIP_DRAW, sNoticeBody);
        AddTextPrinterParameterized3(0, FONT_SMALL,
            (30 * 8 - GetStringWidth(FONT_SMALL, sNoticePrompt, 0)) / 2, 144, sColorPrompt, TEXT_SKIP_DRAW, sNoticePrompt);
        PutWindowTilemap(0);
        CopyWindowToVram(0, COPYWIN_FULL);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB_AshenNotice);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);
        ShowBg(0);
        sNoticeTimer = 0;
        gMain.state++;
        break;
    case 1:
        UpdatePaletteFade();
        if (!gPaletteFade.active)
            gMain.state++;
        break;
    case 2:
        sNoticeTimer++;
        if ((sNoticeTimer >= NOTICE_MIN_FRAMES && (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON)))
         || sNoticeTimer >= NOTICE_AUTO_FRAMES)
        {
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
            gMain.state++;
        }
        break;
    case 3:
        UpdatePaletteFade();
        if (!gPaletteFade.active)
        {
            FreeAllWindowBuffers();
            SetVBlankCallback(NULL);
            gMain.state = 0;
            SetMainCallback2(CB2_InitCopyrightScreenAfterBootup);
        }
        break;
    }
}
