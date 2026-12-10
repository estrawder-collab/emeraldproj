// Demon stat editor: a full-screen IV / EV / nature editor for the party.
// Ported from Emerald Imperium's Stat Editor (src/ui_stat_editor.c in iriv24's pokeemerald-expansion,
// release branch; graphics in graphics/ashen_stat_editor/ come from its graphics/ui_menu/), adapted for
// Ashen Requiem: no 510 EV total (MAX_TOTAL_EVS), a nature row (MON_DATA_HIDDEN_NATURE, like a mint),
// held D-pad repeats, SELECT = all IVs 31, eggs skipped when cycling the party with L/R.
//
// Script use: special ChoosePartyMon -> special OpenAshenStatEditor (waitstate is implicit).
// Starts on the slot in VAR_0x8004; VAR_RESULT = TRUE if the editor opened.
#include "global.h"
#include "ashen_stat_editor.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "scanline_effect.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

struct StatEditor
{
    MainCallback savedCallback;
    u8 gfxLoadState;
    u8 monPicSpriteId;
    u8 selectorSpriteId;
    u8 partyId;
    u8 selectorX;   // 0 = EV column, 1 = IV column
    u8 selectorY;   // 0-5 stat rows (HP, Atk, Def, SpA, SpD, Spe), 6 = nature
    u8 inputMode;
    u8 reloadDelay;
    u16 species;
    u16 evTotal;
    u32 editingValue;
};

#define INPUT_SELECT 0
#define INPUT_EDIT   1

#define ROW_NATURE   6
#define NUM_ROWS     7

#define COL_EVS      0
#define COL_IVS      1

enum
{
    WIN_TITLE,
    WIN_STATS,
    WIN_INFO,
};

static EWRAM_DATA struct StatEditor *sEditor = NULL;
static EWRAM_DATA u8 *sBg1TilemapBuffer = NULL;

static void Task_OpenWhenFaded(u8 taskId);
static void StatEditor_Init(MainCallback callback);
static void CB2_StatEditorSetup(void);
static void CB2_StatEditor(void);
static void VBlankCB_StatEditor(void);
static bool8 DoGfxSetup(void);
static bool8 InitBgs(void);
static bool8 LoadBgGraphics(void);
static void InitEditorWindows(void);
static void FadeAndBail(void);
static void Task_WaitFadeAndBail(u8 taskId);
static void Task_WaitFadeIn(u8 taskId);
static void Task_SelectInput(u8 taskId);
static void Task_EditInput(u8 taskId);
static void Task_TurnOff(u8 taskId);
static void Task_ReloadMon(u8 taskId);
static void FreeResources(void);
static void PrintTitleSelect(void);
static void PrintTitleEdit(void);
static void PrintMonStats(void);
static void DrawMonPic(void);
static void CreateSelector(void);
static void DestroySelector(void);
static void SpriteCB_Selector(struct Sprite *sprite);

static const struct BgTemplate sBgTemplates[] =
{
    { .bg = 0, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 1 }, // text
    { .bg = 1, .charBaseIndex = 3, .mapBaseIndex = 28, .priority = 2 }, // panels
    { .bg = 2, .charBaseIndex = 0, .mapBaseIndex = 26, .priority = 0 },
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_TITLE] = { .bg = 0, .tilemapLeft = 1,  .tilemapTop = 0,  .width = 30, .height = 2,  .paletteNum = 15, .baseBlock = 1 },
    [WIN_STATS] = { .bg = 0, .tilemapLeft = 11, .tilemapTop = 2,  .width = 18, .height = 17, .paletteNum = 15, .baseBlock = 1 + 60 },
    [WIN_INFO]  = { .bg = 0, .tilemapLeft = 1,  .tilemapTop = 11, .width = 8,  .height = 9,  .paletteNum = 15, .baseBlock = 1 + 60 + 306 },
    DUMMY_WIN_TEMPLATE
};

static const u32 sBgTiles[] = INCBIN_U32("graphics/ashen_stat_editor/background_tileset.4bpp.lz");
static const u32 sBgTilemap[] = INCBIN_U32("graphics/ashen_stat_editor/background_tileset.bin.lz");
static const u16 sBgPalette[] = INCBIN_U16("graphics/ashen_stat_editor/background_pal.gbapal");
static const u16 sSelectorPal[] = INCBIN_U16("graphics/ashen_stat_editor/selector.gbapal");
static const u32 sSelectorGfx[] = INCBIN_U32("graphics/ashen_stat_editor/selector.4bpp.lz");
static const u8 sAButtonGfx[] = INCBIN_U8("graphics/ashen_stat_editor/a_button.4bpp");
static const u8 sBButtonGfx[] = INCBIN_U8("graphics/ashen_stat_editor/b_button.4bpp");
static const u8 sRButtonGfx[] = INCBIN_U8("graphics/ashen_stat_editor/r_button.4bpp");
static const u8 sDPadButtonGfx[] = INCBIN_U8("graphics/ashen_stat_editor/dpad_button.4bpp");

enum { FONT_WHITE, FONT_RED, FONT_BLUE, FONT_GREEN };
static const u8 sFontColors[][3] =
{
    [FONT_WHITE] = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_WHITE, TEXT_COLOR_DARK_GRAY},
    [FONT_RED]   = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_RED, TEXT_COLOR_RED},
    [FONT_BLUE]  = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_BLUE, TEXT_COLOR_BLUE},
    [FONT_GREEN] = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_GREEN, TEXT_COLOR_GREEN},
};

static const u8 sGenderColors[2][3] =
{
    {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_BLUE, TEXT_COLOR_BLUE},
    {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_LIGHT_RED, TEXT_COLOR_RED},
};

#define TAG_SELECTOR 30004

static const struct OamData sOamData_Selector =
{
    .size = SPRITE_SIZE(32x32),
    .shape = SPRITE_SHAPE(32x32),
    .priority = 0,
};

static const struct CompressedSpriteSheet sSpriteSheet_Selector = { sSelectorGfx, 32 * 32 * 4 / 2, TAG_SELECTOR };
static const struct SpritePalette sSpritePal_Selector = { sSelectorPal, TAG_SELECTOR };

// Frames in selector.png: tile 0 = both arrows, 16 = left arrow only (at max), 32 = right arrow only (at zero)
enum { SELECTOR_BOTH, SELECTOR_AT_ZERO, SELECTOR_AT_MAX };
static const union AnimCmd sAnim_SelectorBoth[]   = { ANIMCMD_FRAME(0, 32),  ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_SelectorAtZero[] = { ANIMCMD_FRAME(32, 32), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_SelectorAtMax[]  = { ANIMCMD_FRAME(16, 32), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims_Selector[] =
{
    [SELECTOR_BOTH]    = sAnim_SelectorBoth,
    [SELECTOR_AT_ZERO] = sAnim_SelectorAtZero,
    [SELECTOR_AT_MAX]  = sAnim_SelectorAtMax,
};

static const struct SpriteTemplate sSpriteTemplate_Selector =
{
    .tileTag = TAG_SELECTOR,
    .paletteTag = TAG_SELECTOR,
    .oam = &sOamData_Selector,
    .anims = sAnims_Selector,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Selector,
};

// Row order on screen: HP, Attack, Defense, Sp. Atk, Sp. Def, Speed
static const u8 sRowToStat[NUM_STATS] = { STAT_HP, STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED };
static const u16 sRowActual[NUM_STATS] = { MON_DATA_MAX_HP, MON_DATA_ATK, MON_DATA_DEF, MON_DATA_SPATK, MON_DATA_SPDEF, MON_DATA_SPEED };
static const u16 sRowEv[NUM_STATS] = { MON_DATA_HP_EV, MON_DATA_ATK_EV, MON_DATA_DEF_EV, MON_DATA_SPATK_EV, MON_DATA_SPDEF_EV, MON_DATA_SPEED_EV };
static const u16 sRowIv[NUM_STATS] = { MON_DATA_HP_IV, MON_DATA_ATK_IV, MON_DATA_DEF_IV, MON_DATA_SPATK_IV, MON_DATA_SPDEF_IV, MON_DATA_SPEED_IV };

static const u8 sText_Title[] = _("Stat Editor");
static const u8 sText_HP[] = _("HP");
static const u8 sText_Attack[] = _("Attack");
static const u8 sText_Defense[] = _("Defense");
static const u8 sText_SpAtk[] = _("Sp. Atk");
static const u8 sText_SpDef[] = _("Sp. Def");
static const u8 sText_Speed[] = _("Speed");
static const u8 sText_Total[] = _("Total");
static const u8 sText_Stat[] = _("Stat");
static const u8 sText_Actual[] = _("Actual");
static const u8 sText_EV[] = _("EV");
static const u8 sText_IV[] = _("IV");
static const u8 sText_Level[] = _("Lv.{CLEAR 1}{STR_VAR_1}");
static const u8 sText_CycleParty[] = _("Cycle Party");
static const u8 sText_Edit[] = _("Edit Stats");
static const u8 sText_Change[] = _("Change Stat");
static const u8 sText_Back[] = _("Back");
static const u8 sText_NatureArrows[] = _("{LEFT_ARROW}{STR_VAR_2}{RIGHT_ARROW}");

static const u8 *const sRowLabels[NUM_STATS] = { sText_HP, sText_Attack, sText_Defense, sText_SpAtk, sText_SpDef, sText_Speed };
static const u8 sRowLabelX[NUM_STATS] = { 24, 12, 12, 10, 12, 16 };

#define ROW_HEIGHT    16
#define ACTUAL_X      60
#define EV_X          (ACTUAL_X + 32)
#define IV_X          (ACTUAL_X + 64)
#define FIRST_ROW_Y   26
#define BUTTON_Y      4

static struct Pokemon *EditedMon(void)
{
    return &gParties[B_TRAINER_PLAYER][sEditor->partyId];
}

// ---------------------------------------------------------------------------
// Entry point (special with waitstate)

static void Task_ResumeScript(u8 taskId)
{
    ScriptContext_Enable();
    DestroyTask(taskId);
}

void OpenAshenStatEditor(void)
{
    gSpecialVar_Result = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE
     || GetMonData(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004], MON_DATA_IS_EGG))
    {
        // The special's implicit waitstate runs after we return, so resume the script a frame later.
        CreateTask(Task_ResumeScript, 10);
        return;
    }
    LockPlayerFieldControls();
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    CreateTask(Task_OpenWhenFaded, 10);
}

static void Task_OpenWhenFaded(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        StatEditor_Init(CB2_ReturnToFieldContinueScriptPlayMapMusic);
        DestroyTask(taskId);
    }
}

static void StatEditor_Init(MainCallback callback)
{
    if ((sEditor = AllocZeroed(sizeof(*sEditor))) == NULL)
    {
        SetMainCallback2(callback);
        return;
    }
    sEditor->savedCallback = callback;
    sEditor->selectorSpriteId = SPRITE_NONE;
    sEditor->monPicSpriteId = SPRITE_NONE;
    sEditor->partyId = gSpecialVar_0x8004;
    gSpecialVar_Result = TRUE;
    gMain.state = 0;
    SetMainCallback2(CB2_StatEditorSetup);
}

// ---------------------------------------------------------------------------
// Setup / teardown (same steps as Imperium's)

static void CB2_StatEditorSetup(void)
{
    while (!DoGfxSetup())
        ;
}

static void CB2_StatEditor(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_StatEditor(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static bool8 DoGfxSetup(void)
{
    switch (gMain.state)
    {
    case 0:
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        SetVBlankHBlankCallbacksToNull();
        ResetVramOamAndBgCntRegs();
        ClearScheduledBgCopiesToVram();
        gMain.state++;
        break;
    case 1:
        ScanlineEffect_Stop();
        FreeAllSpritePalettes();
        ResetPaletteFade();
        ResetSpriteData();
        ResetAllPicSprites();
        ResetTasks();
        gMain.state++;
        break;
    case 2:
        if (!InitBgs())
        {
            FadeAndBail();
            return TRUE;
        }
        sEditor->gfxLoadState = 0;
        gMain.state++;
        break;
    case 3:
        if (LoadBgGraphics())
            gMain.state++;
        break;
    case 4:
        LoadCompressedSpriteSheet(&sSpriteSheet_Selector);
        LoadSpritePalette(&sSpritePal_Selector);
        sEditor->species = GetMonData(EditedMon(), MON_DATA_SPECIES);
        DrawMonPic();
        gMain.state++;
        break;
    case 5:
        InitEditorWindows();
        sEditor->inputMode = INPUT_SELECT;
        PrintTitleSelect();
        PrintMonStats();
        CreateSelector();
        gMain.state++;
        break;
    case 6:
        CreateTask(Task_WaitFadeIn, 0);
        BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
        gMain.state++;
        break;
    case 7:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        gMain.state++;
        break;
    default:
        SetVBlankCallback(VBlankCB_StatEditor);
        SetMainCallback2(CB2_StatEditor);
        return TRUE;
    }
    return FALSE;
}

static bool8 InitBgs(void)
{
    ResetAllBgsCoordinates();
    sBg1TilemapBuffer = Alloc(0x800);
    if (sBg1TilemapBuffer == NULL)
        return FALSE;
    memset(sBg1TilemapBuffer, 0, 0x800);
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
    SetBgTilemapBuffer(1, sBg1TilemapBuffer);
    ScheduleBgCopyTilemapToVram(1);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
    ShowBg(2);
    return TRUE;
}

static bool8 LoadBgGraphics(void)
{
    switch (sEditor->gfxLoadState)
    {
    case 0:
        ResetTempTileDataBuffers();
        DecompressAndCopyTileDataToVram(1, sBgTiles, 0, 0, 0);
        sEditor->gfxLoadState++;
        break;
    case 1:
        if (FreeTempTileDataBuffersIfPossible() != TRUE)
        {
            DecompressDataWithHeaderWram(sBgTilemap, sBg1TilemapBuffer);
            sEditor->gfxLoadState++;
        }
        break;
    case 2:
        LoadPalette(sBgPalette, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        LoadPalette(gStandardMenuPalette, BG_PLTT_ID(15), PLTT_SIZE_4BPP); // text colors
        sEditor->gfxLoadState++;
        break;
    default:
        sEditor->gfxLoadState = 0;
        return TRUE;
    }
    return FALSE;
}

static void InitEditorWindows(void)
{
    InitWindows(sWindowTemplates);
    DeactivateAllTextPrinters();
    ScheduleBgCopyTilemapToVram(0);
    FillWindowPixelBuffer(WIN_TITLE, PIXEL_FILL(0));
    PutWindowTilemap(WIN_TITLE);
    CopyWindowToVram(WIN_TITLE, COPYWIN_FULL);
    ScheduleBgCopyTilemapToVram(2);
}

static void FreeResources(void)
{
    DestroySelector();
    if (sEditor->monPicSpriteId != SPRITE_NONE)
        FreeAndDestroyMonPicSprite(sEditor->monPicSpriteId);
    TRY_FREE_AND_SET_NULL(sEditor);
    TRY_FREE_AND_SET_NULL(sBg1TilemapBuffer);
    FreeAllWindowBuffers();
}

static void FadeAndBail(void)
{
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    CreateTask(Task_WaitFadeAndBail, 0);
    SetVBlankCallback(VBlankCB_StatEditor);
    SetMainCallback2(CB2_StatEditor);
}

static void Task_WaitFadeAndBail(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SetMainCallback2(sEditor->savedCallback);
        FreeResources();
        DestroyTask(taskId);
    }
}

static void Task_WaitFadeIn(u8 taskId)
{
    if (!gPaletteFade.active)
        gTasks[taskId].func = Task_SelectInput;
}

static void Task_TurnOff(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SetMainCallback2(sEditor->savedCallback);
        FreeResources();
        DestroyTask(taskId);
    }
}

// ---------------------------------------------------------------------------
// Drawing

#define MON_PIC_X  40
#define MON_PIC_Y  56

static void DrawMonPic(void)
{
    struct Pokemon *mon = EditedMon();
    // OBJ palette slot 15 keeps the picture clear of the selector's palette (slot 0).
    sEditor->monPicSpriteId = CreateMonPicSprite_Affine(sEditor->species,
                                                        GetMonData(mon, MON_DATA_IS_SHINY),
                                                        GetMonData(mon, MON_DATA_PERSONALITY),
                                                        MON_PIC_AFFINE_FRONT, MON_PIC_X, MON_PIC_Y, 15, TAG_NONE);
    if (sEditor->monPicSpriteId != SPRITE_NONE)
        gSprites[sEditor->monPicSpriteId].oam.priority = 0;
}

static void PrintTitle(const u8 *firstGfx, const u8 *firstText, const u8 *secondGfx, const u8 *secondText)
{
    FillWindowPixelBuffer(WIN_TITLE, PIXEL_FILL(0));
    AddTextPrinterParameterized4(WIN_TITLE, FONT_NORMAL, 1, 0, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_Title);
    BlitBitmapToWindow(WIN_TITLE, firstGfx, 75, BUTTON_Y, 24, 8);
    AddTextPrinterParameterized4(WIN_TITLE, FONT_NARROW, 102, 0, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, firstText);
    BlitBitmapToWindow(WIN_TITLE, secondGfx, 160, BUTTON_Y, 8, 8);
    AddTextPrinterParameterized4(WIN_TITLE, FONT_NARROW, 172, 0, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, secondText);
    PutWindowTilemap(WIN_TITLE);
    CopyWindowToVram(WIN_TITLE, COPYWIN_FULL);
}

static void PrintTitleSelect(void)
{
    PrintTitle(sRButtonGfx, sText_CycleParty, sAButtonGfx, sText_Edit);
}

static void PrintTitleEdit(void)
{
    PrintTitle(sDPadButtonGfx, sText_Change, sBButtonGfx, sText_Back);
}

static void PrintNumber(u8 windowId, u8 font, u32 value, u32 digits, u32 x, u32 y)
{
    ConvertIntToDecimalStringN(gStringVar2, value, STR_CONV_MODE_RIGHT_ALIGN, digits);
    AddTextPrinterParameterized4(windowId, font, x, y, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, gStringVar2);
}

static void PrintMonStats(void)
{
    struct Pokemon *mon = EditedMon();
    u32 i, y, value, color;
    u32 actualTotal = 0, ivTotal = 0;
    u8 nature = GetMonData(mon, MON_DATA_HIDDEN_NATURE);
    u8 gender = GetMonGender(mon);
    u8 symbol[4];

    FillWindowPixelBuffer(WIN_STATS, PIXEL_FILL(0));
    FillWindowPixelBuffer(WIN_INFO, PIXEL_FILL(0));
    sEditor->evTotal = 0;

    AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, 18, 7, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_Stat);
    AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, ACTUAL_X - 6, 7, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_Actual);
    AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, EV_X + 4, 7, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_EV);
    AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, IV_X + 5, 7, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_IV);

    for (i = 0; i < NUM_STATS; i++)
    {
        y = FIRST_ROW_Y + ROW_HEIGHT * i;

        // Nature: the raised stat's label is red, the lowered one's blue (like the summary screen)
        color = FONT_WHITE;
        if (gNaturesInfo[nature].statUp != gNaturesInfo[nature].statDown)
        {
            if (gNaturesInfo[nature].statUp == sRowToStat[i])
                color = FONT_RED;
            else if (gNaturesInfo[nature].statDown == sRowToStat[i])
                color = FONT_BLUE;
        }
        AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, sRowLabelX[i], y, 0, 0, sFontColors[color], TEXT_SKIP_DRAW, sRowLabels[i]);

        value = GetMonData(mon, sRowActual[i]);
        actualTotal += value;
        PrintNumber(WIN_STATS, FONT_NORMAL, value, 3, ACTUAL_X, y);

        value = GetMonData(mon, sRowEv[i]);
        sEditor->evTotal += value;
        PrintNumber(WIN_STATS, FONT_NORMAL, value, 3, EV_X, y);

        value = GetMonData(mon, sRowIv[i]);
        ivTotal += value;
        PrintNumber(WIN_STATS, FONT_NORMAL, value, 3, IV_X, y);
    }

    y = FIRST_ROW_Y + ROW_HEIGHT * NUM_STATS;
    AddTextPrinterParameterized4(WIN_STATS, FONT_NARROW, 16, y, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, sText_Total);
    PrintNumber(WIN_STATS, FONT_NORMAL, actualTotal, 4, ACTUAL_X - 6, y);
    PrintNumber(WIN_STATS, FONT_NARROW, sEditor->evTotal, 4, EV_X - 2, y); // can pass 999: no 510 total here
    PrintNumber(WIN_STATS, FONT_NORMAL, ivTotal, 3, IV_X, y);

    // Left panel: name, level + gender, ability, nature
    AddTextPrinterParameterized4(WIN_INFO, FONT_NARROW, 4, 2, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, GetSpeciesName(sEditor->species));

    ConvertIntToDecimalStringN(gStringVar1, GetMonData(mon, MON_DATA_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 3);
    StringExpandPlaceholders(gStringVar2, sText_Level);
    AddTextPrinterParameterized4(WIN_INFO, FONT_SMALL_NARROW, 4, 18, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, gStringVar2);
    if (gender != MON_GENDERLESS)
    {
        StringCopy(symbol, gender == MON_FEMALE ? gText_FemaleSymbol : gText_MaleSymbol);
        AddTextPrinterParameterized4(WIN_INFO, FONT_NORMAL, 49, 19, 0, 0, sGenderColors[gender == MON_FEMALE], TEXT_SKIP_DRAW, symbol);
    }

    AddTextPrinterParameterized4(WIN_INFO, FONT_SMALL_NARROW, 4, 34, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW,
                                 gAbilitiesInfo[GetMonAbility(mon)].name);

    if (sEditor->selectorY == ROW_NATURE)
    {
        // Selected: arrows around the nature, green while it is being changed
        StringCopy(gStringVar2, gNaturesInfo[nature].name);
        StringExpandPlaceholders(gStringVar3, sText_NatureArrows);
        AddTextPrinterParameterized4(WIN_INFO, FONT_SMALL_NARROW, 0, 50, 0, 0,
                                     sFontColors[sEditor->inputMode == INPUT_EDIT ? FONT_GREEN : FONT_WHITE], TEXT_SKIP_DRAW, gStringVar3);
    }
    else
    {
        AddTextPrinterParameterized4(WIN_INFO, FONT_SMALL_NARROW, 4, 50, 0, 0, sFontColors[FONT_WHITE], TEXT_SKIP_DRAW, gNaturesInfo[nature].name);
    }

    PutWindowTilemap(WIN_INFO);
    CopyWindowToVram(WIN_INFO, COPYWIN_FULL);
    PutWindowTilemap(WIN_STATS);
    CopyWindowToVram(WIN_STATS, COPYWIN_FULL);
}

// ---------------------------------------------------------------------------
// Selector (the < > arrows around the EV or IV being edited)

static void CreateSelector(void)
{
    if (sEditor->selectorSpriteId == SPRITE_NONE)
        sEditor->selectorSpriteId = CreateSprite(&sSpriteTemplate_Selector, 188, 50, 0);
    gSprites[sEditor->selectorSpriteId].invisible = FALSE;
    StartSpriteAnim(&gSprites[sEditor->selectorSpriteId], SELECTOR_BOTH);
}

static void DestroySelector(void)
{
    if (sEditor->selectorSpriteId != SPRITE_NONE)
        DestroySprite(&gSprites[sEditor->selectorSpriteId]);
    sEditor->selectorSpriteId = SPRITE_NONE;
}

static void SpriteCB_Selector(struct Sprite *sprite)
{
    if (sEditor->selectorY == ROW_NATURE) // the nature row draws its own arrows as text
    {
        sprite->invisible = TRUE;
        return;
    }

    if (sEditor->inputMode == INPUT_EDIT)
    {
        // blink while editing
        if (sprite->data[0] == 32)
            sprite->invisible = TRUE;
        if (sprite->data[0] >= 48)
        {
            sprite->invisible = FALSE;
            sprite->data[0] = 0;
        }
        sprite->data[0]++;
    }
    else
    {
        sprite->invisible = FALSE;
        sprite->data[0] = 0;
    }

    sprite->x = (sEditor->selectorX == COL_EVS) ? 188 : 220;
    sprite->y = 50 + ROW_HEIGHT * sEditor->selectorY;
}

// ---------------------------------------------------------------------------
// Editing

static u16 SelectedField(void)
{
    u32 row = sEditor->selectorY;
    return (sEditor->selectorX == COL_EVS) ? sRowEv[row] : sRowIv[row];
}

static u32 SelectedMax(void)
{
    u32 others, max;

    if (sEditor->selectorX == COL_IVS)
        return MAX_PER_STAT_IVS;

    others = sEditor->evTotal - GetMonData(EditedMon(), SelectedField());
    max = (MAX_TOTAL_EVS > others) ? MAX_TOTAL_EVS - others : 0;
    return (max < MAX_PER_STAT_EVS) ? max : MAX_PER_STAT_EVS;
}

static void UpdateSelectorArrows(void)
{
    u32 anim = SELECTOR_BOTH;
    if (sEditor->editingValue >= SelectedMax())
        anim = SELECTOR_AT_MAX;
    else if (sEditor->editingValue == 0)
        anim = SELECTOR_AT_ZERO;
    StartSpriteAnim(&gSprites[sEditor->selectorSpriteId], anim);
}

// Recalculate stats after an edit, keeping the same amount of HP missing (as Imperium does).
static void RecalcKeepingDamage(struct Pokemon *mon, u32 hp, u32 hpLost)
{
    s32 newHp;
    u32 value;

    CalculateMonStats(mon);
    if (hp != 0)
    {
        newHp = (s32)GetMonData(mon, MON_DATA_MAX_HP) - (s32)hpLost;
        if (newHp < 1)
            newHp = 1;
        value = newHp;
        SetMonData(mon, MON_DATA_HP, &value);
    }
}

static void ApplyValue(u16 field, u32 value)
{
    struct Pokemon *mon = EditedMon();
    u32 hp = GetMonData(mon, MON_DATA_HP);
    u32 hpLost = GetMonData(mon, MON_DATA_MAX_HP) - hp;

    SetMonData(mon, field, &value);
    RecalcKeepingDamage(mon, hp, hpLost);
    PrintMonStats();
}

static void ChangeNature(s32 delta)
{
    s32 nature = GetMonData(EditedMon(), MON_DATA_HIDDEN_NATURE) + delta;
    if (nature < 0)
        nature = NUM_NATURES - 1;
    else if (nature >= NUM_NATURES)
        nature = 0;
    PlaySE(SE_SELECT);
    ApplyValue(MON_DATA_HIDDEN_NATURE, nature);
}

static void ChangeValue(s32 delta, bool32 toLimit)
{
    u32 max = SelectedMax();
    u32 value = sEditor->editingValue;

    if (delta > 0)
    {
        if (value >= max)
        {
            PlaySE(SE_FAILURE);
            return;
        }
        value = toLimit ? max : value + delta;
        if (value > max)
            value = max;
    }
    else
    {
        if (value == 0)
        {
            PlaySE(SE_FAILURE);
            return;
        }
        value = (toLimit || (u32)(-delta) > value) ? 0 : value + delta;
    }

    sEditor->editingValue = value;
    ApplyValue(SelectedField(), value);
    UpdateSelectorArrows();
}

static void SetAllIvsMax(void)
{
    struct Pokemon *mon = EditedMon();
    u32 i, hp = GetMonData(mon, MON_DATA_HP);
    u32 hpLost = GetMonData(mon, MON_DATA_MAX_HP) - hp;
    u32 value = MAX_PER_STAT_IVS;

    for (i = 0; i < NUM_STATS; i++)
        SetMonData(mon, sRowIv[i], &value);
    RecalcKeepingDamage(mon, hp, hpLost);
    PlaySE(SE_SELECT);
    PrintMonStats();
}

static bool32 CycleParty(s32 delta)
{
    u32 count = gPartiesCount[B_TRAINER_PLAYER];
    u32 i, id = sEditor->partyId;

    if (count == 0)
        return FALSE;
    for (i = 0; i < count; i++)
    {
        id = (id + count + delta) % count;
        if (!GetMonData(&gParties[B_TRAINER_PLAYER][id], MON_DATA_IS_EGG))
            break;
    }
    if (id == sEditor->partyId)
        return FALSE;
    sEditor->partyId = id;
    return TRUE;
}

static void StartReloadMon(u8 taskId)
{
    PlaySE(SE_SELECT);
    if (sEditor->monPicSpriteId != SPRITE_NONE)
    {
        FreeAndDestroyMonPicSprite(sEditor->monPicSpriteId);
        sEditor->monPicSpriteId = SPRITE_NONE;
    }
    sEditor->species = GetMonData(EditedMon(), MON_DATA_SPECIES);
    sEditor->reloadDelay = 0;
    gTasks[taskId].func = Task_ReloadMon;
}

// Wait a few frames after switching POKéMON so the old picture's palette is gone (as Imperium does).
static void Task_ReloadMon(u8 taskId)
{
    if (++sEditor->reloadDelay >= 4)
    {
        DrawMonPic();
        PrintMonStats();
        gTasks[taskId].func = Task_SelectInput;
    }
}

// ---------------------------------------------------------------------------
// Input

static void Task_SelectInput(u8 taskId)
{
    if (JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        sEditor->inputMode = INPUT_EDIT;
        PrintTitleEdit();
        if (sEditor->selectorY == ROW_NATURE)
        {
            PrintMonStats();
        }
        else
        {
            sEditor->editingValue = GetMonData(EditedMon(), SelectedField());
            UpdateSelectorArrows();
        }
        gTasks[taskId].func = Task_EditInput;
        return;
    }
    if (JOY_NEW(B_BUTTON) || JOY_NEW(START_BUTTON))
    {
        PlaySE(SE_PC_OFF);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_TurnOff;
        return;
    }
    if (JOY_NEW(L_BUTTON) && CycleParty(-1))
    {
        StartReloadMon(taskId);
        return;
    }
    if (JOY_NEW(R_BUTTON) && CycleParty(1))
    {
        StartReloadMon(taskId);
        return;
    }
    if (JOY_NEW(SELECT_BUTTON))
    {
        SetAllIvsMax();
        return;
    }
    if (JOY_REPEAT(DPAD_LEFT) || JOY_REPEAT(DPAD_RIGHT))
    {
        if (sEditor->selectorY != ROW_NATURE)
        {
            sEditor->selectorX ^= 1;
            PlaySE(SE_DEX_SCROLL);
        }
    }
    else if (JOY_REPEAT(DPAD_UP) || JOY_REPEAT(DPAD_DOWN))
    {
        bool32 wasNature = (sEditor->selectorY == ROW_NATURE);
        if (JOY_REPEAT(DPAD_UP))
            sEditor->selectorY = (sEditor->selectorY == 0) ? NUM_ROWS - 1 : sEditor->selectorY - 1;
        else
            sEditor->selectorY = (sEditor->selectorY == NUM_ROWS - 1) ? 0 : sEditor->selectorY + 1;
        PlaySE(SE_DEX_SCROLL);
        if (wasNature || sEditor->selectorY == ROW_NATURE)
            PrintMonStats(); // add or remove the arrows around the nature
    }
}

static void Task_EditInput(u8 taskId)
{
    if (JOY_NEW(B_BUTTON) || JOY_NEW(A_BUTTON))
    {
        PlaySE(SE_SELECT);
        sEditor->inputMode = INPUT_SELECT;
        StartSpriteAnim(&gSprites[sEditor->selectorSpriteId], SELECTOR_BOTH);
        PrintTitleSelect();
        if (sEditor->selectorY == ROW_NATURE)
            PrintMonStats();
        gTasks[taskId].func = Task_SelectInput;
        return;
    }

    if (sEditor->selectorY == ROW_NATURE)
    {
        if (JOY_REPEAT(DPAD_LEFT) || JOY_REPEAT(DPAD_DOWN) || JOY_NEW(L_BUTTON))
            ChangeNature(-1);
        else if (JOY_REPEAT(DPAD_RIGHT) || JOY_REPEAT(DPAD_UP) || JOY_NEW(R_BUTTON))
            ChangeNature(1);
        return;
    }

    // Imperium's controls: Left/Right -1/+1 (hold to repeat), Up or R = max, Down or L = zero.
    if (JOY_REPEAT(DPAD_LEFT))
        ChangeValue(-1, FALSE);
    else if (JOY_REPEAT(DPAD_RIGHT))
        ChangeValue(1, FALSE);
    else if (JOY_NEW(DPAD_UP) || JOY_NEW(R_BUTTON))
        ChangeValue(1, TRUE);
    else if (JOY_NEW(DPAD_DOWN) || JOY_NEW(L_BUTTON))
        ChangeValue(-1, TRUE);
}
