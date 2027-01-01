#include "global.h"
#include "option_menu.h"
#include "bg.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "main.h"
#include "menu.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "gba/m4a_internal.h"
#include "constants/rgb.h"
#include "event_data.h"
#include "list_menu.h"
#include "string_util.h"
#include "m4a.h"
#include "sound.h"
#include "constants/songs.h"

#define tMenuSelection data[0]
#define tTextSpeed data[1]
#define tBattleSceneOff data[2]
#define tBattleStyle data[3]
#define tSound data[4]
#define tButtonMode data[5]
#define tWindowFrameType data[6]
#define tGameSpeed data[7]
#define tBgmVolume data[8]
#define tSfxVolume data[9]
#define tScrollSpeed data[10] // shown order: 0 SLOW, 1 MID, 2 FAST
#define tArrowTask data[12]
#define tAutoRun data[13]
#define tAutosaveOff data[11]
#define tNickSkip data[14]
#define tDmgOff data[15]

enum
{
    MENUITEM_TEXTSPEED,
    MENUITEM_BATTLESCENE,
    MENUITEM_BATTLESTYLE,
    MENUITEM_SOUND,
    MENUITEM_BGMVOLUME,   // Ashen Requiem
    MENUITEM_SFXVOLUME,   // Ashen Requiem
    MENUITEM_BUTTONMODE,
    MENUITEM_AUTORUN,     // Ashen Requiem
    MENUITEM_AUTOSAVE,    // Ashen Requiem: save on arriving in a town
    MENUITEM_NICKNAMES,   // Ashen Requiem: ASK / SKIP the nickname prompt after a catch (round 33)
    MENUITEM_DAMAGE,      // Ashen Requiem: FIGHT menu shows damage (ON) or move power (OFF) (round 38)
    MENUITEM_FOLLOWER,    // Ashen Requiem: the lead POKeMON walks behind you (ON) or stays in its ball (OFF) (round 43)
    MENUITEM_NAMES,       // Ashen Requiem: names in capitals as written (UPPER) or with one capital (Title)
    MENUITEM_LEVELS,      // Ashen Requiem: level scaling FIXED / BADGES / TEAM (ashen_scaling.c)
    MENUITEM_FRAMETYPE,
    MENUITEM_SCROLLSPEED, // Ashen Requiem
    MENUITEM_GAMESPEED, // Ashen Requiem: replaces CANCEL (B leaves the menu)
    MENUITEM_COUNT,
    MENUITEM_CANCEL = MENUITEM_COUNT - 1, // last entry: the cursor wraps here
};

enum
{
    WIN_HEADER,
    WIN_OPTIONS
};

// Ashen Requiem: the list scrolls (7 of the 10 rows fit), so rows are placed relative to sOptionScroll
#define OPTION_ROWS_SHOWN 7
#define ROW_Y(item)       (((item) - sOptionScroll) * 16)
#define ROW_SHOWN(item)   ((item) >= sOptionScroll && (item) < sOptionScroll + OPTION_ROWS_SHOWN)
#define YPOS_TEXTSPEED    ROW_Y(MENUITEM_TEXTSPEED)
#define YPOS_BATTLESCENE  ROW_Y(MENUITEM_BATTLESCENE)
#define YPOS_BATTLESTYLE  ROW_Y(MENUITEM_BATTLESTYLE)
#define YPOS_SOUND        ROW_Y(MENUITEM_SOUND)
#define YPOS_BUTTONMODE   ROW_Y(MENUITEM_BUTTONMODE)
#define YPOS_FRAMETYPE    ROW_Y(MENUITEM_FRAMETYPE)
#define YPOS_GAMESPEED    ROW_Y(MENUITEM_GAMESPEED)
#define TAG_OPTION_SCROLL_ARROW 0x1EA0

static void Task_OptionMenuFadeIn(u8 taskId);
static void Task_OptionMenuProcessInput(u8 taskId);
static void Task_OptionMenuSave(u8 taskId);
static void Task_OptionMenuFadeOut(u8 taskId);
static void HighlightOptionMenuItem(u8 selection);
static u8 TextSpeed_ProcessInput(u8 selection);
static void TextSpeed_DrawChoices(u8 selection);
static u8 BattleScene_ProcessInput(u8 selection);
static void BattleScene_DrawChoices(u8 selection);
static u8 BattleStyle_ProcessInput(u8 selection);
static void BattleStyle_DrawChoices(u8 selection);
static u8 Sound_ProcessInput(u8 selection);
static void Sound_DrawChoices(u8 selection);
static u8 FrameType_ProcessInput(u8 selection);
static void FrameType_DrawChoices(u8 selection);
static u8 ButtonMode_ProcessInput(u8 selection);
static void ButtonMode_DrawChoices(u8 selection);
static u8 GameSpeed_ProcessInput(u8 selection);
static void GameSpeed_DrawChoices(u8 selection);
static void Volume_DrawChoices(u8 item, u8 volume);
static u8 Volume_ProcessInput(u8 volume, bool8 isBgm);
static u8 ScrollSpeed_ProcessInput(u8 selection);
static void ScrollSpeed_DrawChoices(u8 selection);
static void DrawAllOptionChoices(u8 taskId);
static void AutoRun_DrawChoices(u8 selection);
static void Autosave_DrawChoices(u8 selection);
static void Nicknames_DrawChoices(u8 selection);
static void Follower_DrawChoices(u8 selection);
static void Names_DrawChoices(u8 selection);
static void Levels_DrawChoices(u8 selection);
static u8 sAshenLevels; // VAR_ASHEN_SETTINGS bits 0-1
static u8 sAshenNamesTitle; // VAR_ASHEN_TOGGLES bit 4; applied as soon as it changes, so the menu shows it
static u8 sAshenFollowerOff; // the task's data[] is full: FLAG_FOLLOWERS_OFF is read on open, written on save
static void Damage_DrawChoices(u8 selection);
static void DrawHeaderText(void);
static void DrawOptionMenuTexts(void);
static void DrawBgWindowFrames(void);

EWRAM_DATA static bool8 sArrowPressed = FALSE;
EWRAM_DATA static u16 sOptionScroll = 0;

static const u8 gText_Option[]             = _("OPTION");
static const u8 gText_TextSpeedSlow[]      = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}SLOW");
static const u8 gText_TextSpeedMid[]       = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}MID");
static const u8 gText_TextSpeedFast[]      = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}FAST");
static const u8 gText_TextSpeedInstant[]   = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}INSTANT");
static const u8 gText_RunHoldB[]           = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}HOLD B");
static const u8 gText_RunAlways[]          = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}ALWAYS");
static const u8 gText_BattleSceneOn[]      = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}ON");
static const u8 gText_BattleSceneOff[]     = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}OFF");
static const u8 gText_BattleStyleShift[]   = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}SHIFT");
static const u8 gText_BattleStyleSet[]     = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}SET");
static const u8 gText_SoundMono[]          = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}MONO");
static const u8 gText_SoundStereo[]        = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}STEREO");
static const u8 gText_FrameType[]          = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}TYPE");
static const u8 gText_FrameTypeNumber[]    = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}");
static const u8 gText_ButtonTypeNormal[]   = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}NORMAL");
static const u8 gText_ButtonTypeLR[]       = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}LR");
static const u8 gText_ButtonTypeLEqualsA[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}L=A");
static const u8 gText_GameSpeed1[]         = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}1x");
static const u8 gText_GameSpeed2[]         = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}2x");
static const u8 gText_GameSpeed3[]         = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}3x");

static const u16 sOptionMenuText_Pal[] = INCGFX_U16("graphics/interface/option_menu_text.pal", ".gbapal");
// note: this is only used in the Japanese release
static const u8 sEqualSignGfx[] = INCGFX_U8("graphics/interface/option_menu_equals_sign.png", ".4bpp");

static const u8 *const sOptionMenuItemsNames[MENUITEM_COUNT] =
{
    [MENUITEM_TEXTSPEED]   = COMPOUND_STRING("TEXT SPEED"),
    [MENUITEM_BATTLESCENE] = COMPOUND_STRING("BATTLE SCENE"),
    [MENUITEM_BATTLESTYLE] = COMPOUND_STRING("BATTLE STYLE"),
    [MENUITEM_SOUND]       = COMPOUND_STRING("SOUND"),
    [MENUITEM_BGMVOLUME]   = COMPOUND_STRING("MUSIC VOLUME"),
    [MENUITEM_SFXVOLUME]   = COMPOUND_STRING("SFX VOLUME"),
    [MENUITEM_BUTTONMODE]  = COMPOUND_STRING("BUTTON MODE"),
    [MENUITEM_AUTORUN]     = COMPOUND_STRING("RUNNING"),
    [MENUITEM_AUTOSAVE]    = COMPOUND_STRING("AUTOSAVE"),
    [MENUITEM_NICKNAMES]   = COMPOUND_STRING("NICKNAMES"),
    [MENUITEM_DAMAGE]      = COMPOUND_STRING("DAMAGE"),
    [MENUITEM_FOLLOWER]    = COMPOUND_STRING("FOLLOWER"),
    [MENUITEM_NAMES]       = COMPOUND_STRING("NAMES"),
    [MENUITEM_LEVELS]      = COMPOUND_STRING("LEVELS"),
    [MENUITEM_FRAMETYPE]   = COMPOUND_STRING("FRAME"),
    [MENUITEM_SCROLLSPEED] = COMPOUND_STRING("SCROLL SPEED"),
    [MENUITEM_GAMESPEED]   = COMPOUND_STRING("GAME SPEED"),
};

static const struct WindowTemplate sOptionMenuWinTemplates[] =
{
    [WIN_HEADER] = {
        .bg = 1,
        .tilemapLeft = 2,
        .tilemapTop = 1,
        .width = 26,
        .height = 2,
        .paletteNum = 1,
        .baseBlock = 2
    },
    [WIN_OPTIONS] = {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 5,
        .width = 26,
        .height = 14,
        .paletteNum = 1,
        .baseBlock = 0x36
    },
    DUMMY_WIN_TEMPLATE
};

static const struct BgTemplate sOptionMenuBgTemplates[] =
{
    {
        .bg = 1,
        .charBaseIndex = 1,
        .mapBaseIndex = 30,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0
    },
    {
        .bg = 0,
        .charBaseIndex = 1,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 1,
        .baseTile = 0
    }
};

static const u16 sOptionMenuBg_Pal[] = {RGB(14, 12, 10)}; // Ashen Requiem: warm ash (was light blue)

static void MainCB2(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

void CB2_InitOptionMenu(void)
{
    switch (gMain.state)
    {
    default:
    case 0:
        SetVBlankCallback(NULL);
        gMain.state++;
        break;
    case 1:
        DmaClearLarge16(3, (void *)(VRAM), VRAM_SIZE, 0x1000);
        DmaClear32(3, OAM, OAM_SIZE);
        DmaClear16(3, PLTT, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sOptionMenuBgTemplates, ARRAY_COUNT(sOptionMenuBgTemplates));
        ChangeBgX(0, 0, BG_COORD_SET);
        ChangeBgY(0, 0, BG_COORD_SET);
        ChangeBgX(1, 0, BG_COORD_SET);
        ChangeBgY(1, 0, BG_COORD_SET);
        ChangeBgX(2, 0, BG_COORD_SET);
        ChangeBgY(2, 0, BG_COORD_SET);
        ChangeBgX(3, 0, BG_COORD_SET);
        ChangeBgY(3, 0, BG_COORD_SET);
        InitWindows(sOptionMenuWinTemplates);
        DeactivateAllTextPrinters();
        SetGpuReg(REG_OFFSET_WIN0H, 0);
        SetGpuReg(REG_OFFSET_WIN0V, 0);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0 | WININ_WIN0_OBJ);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_BG1 | WINOUT_WIN01_OBJ | WINOUT_WIN01_CLR);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG0 | BLDCNT_EFFECT_DARKEN);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 4);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        ShowBg(0);
        ShowBg(1);
        gMain.state++;
        break;
    case 2:
        ResetPaletteFade();
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        gMain.state++;
        break;
    case 3:
        LoadBgTiles(1, GetWindowFrameTilesPal(gSaveBlock2Ptr->optionsWindowFrameType)->tiles, 0x120, 0x1A2);
        gMain.state++;
        break;
    case 4:
        LoadPalette(sOptionMenuBg_Pal, BG_PLTT_ID(0), sizeof(sOptionMenuBg_Pal));
        LoadPalette(GetWindowFrameTilesPal(gSaveBlock2Ptr->optionsWindowFrameType)->pal, BG_PLTT_ID(7), PLTT_SIZE_4BPP);
        gMain.state++;
        break;
    case 5:
        LoadPalette(sOptionMenuText_Pal, BG_PLTT_ID(1), sizeof(sOptionMenuText_Pal));
        gMain.state++;
        break;
    case 6:
        PutWindowTilemap(WIN_HEADER);
        DrawHeaderText();
        gMain.state++;
        break;
    case 7:
        gMain.state++;
        break;
    case 8:
        sOptionScroll = 0;
        PutWindowTilemap(WIN_OPTIONS);
        DrawOptionMenuTexts();
        gMain.state++;
        [[fallthrough]];
    case 9:
        DrawBgWindowFrames();
        gMain.state++;
        break;
    case 10:
    {
        u8 taskId = CreateTask(Task_OptionMenuFadeIn, 0);

        gTasks[taskId].tMenuSelection = 0;
        gTasks[taskId].tTextSpeed = gSaveBlock2Ptr->optionsTextSpeed;
        gTasks[taskId].tBattleSceneOff = gSaveBlock2Ptr->optionsBattleSceneOff;
        gTasks[taskId].tBattleStyle = gSaveBlock2Ptr->optionsBattleStyle;
        gTasks[taskId].tSound = gSaveBlock2Ptr->optionsSound;
        gTasks[taskId].tButtonMode = gSaveBlock2Ptr->optionsButtonMode;
        gTasks[taskId].tWindowFrameType = gSaveBlock2Ptr->optionsWindowFrameType;
        gTasks[taskId].tGameSpeed = VarGet(VAR_ASHEN_GAME_SPEED) > 2 ? 0 : VarGet(VAR_ASHEN_GAME_SPEED);
        gTasks[taskId].tBgmVolume = 100 - min(gSaveBlock2Ptr->ashenBgmQuiet, 100);
        gTasks[taskId].tSfxVolume = 100 - min(gSaveBlock2Ptr->ashenSfxQuiet, 100);
        gTasks[taskId].tAutoRun = gSaveBlock2Ptr->ashenAutoRun;
        gTasks[taskId].tAutosaveOff = gSaveBlock2Ptr->ashenAutosaveOff;
        gTasks[taskId].tNickSkip = gSaveBlock2Ptr->ashenNicknameSkip;
        gTasks[taskId].tDmgOff = gSaveBlock2Ptr->ashenDmgPreviewOff;
        sAshenFollowerOff = FlagGet(FLAG_FOLLOWERS_OFF) ? 1 : 0;
        sAshenNamesTitle = (VarGet(VAR_ASHEN_TOGGLES) & (1 << 4)) ? 1 : 0;
        sAshenLevels = VarGet(VAR_ASHEN_SETTINGS) & 3;
        if (sAshenLevels > 2)
            sAshenLevels = 0;
        switch (gSaveBlock2Ptr->ashenScrollSpeed)
        {
        case 1:  gTasks[taskId].tScrollSpeed = 0; break; // SLOW
        case 2:  gTasks[taskId].tScrollSpeed = 2; break; // FAST
        default: gTasks[taskId].tScrollSpeed = 1; break; // MID
        }
        gTasks[taskId].tArrowTask = AddScrollIndicatorArrowPairParameterized(SCROLL_ARROW_UP, DISPLAY_WIDTH / 2, 36, 156,
                                        MENUITEM_COUNT - OPTION_ROWS_SHOWN, TAG_OPTION_SCROLL_ARROW, TAG_OPTION_SCROLL_ARROW, &sOptionScroll);

        DrawAllOptionChoices(taskId);
        HighlightOptionMenuItem(gTasks[taskId].tMenuSelection);

        CopyWindowToVram(WIN_OPTIONS, COPYWIN_FULL);
        gMain.state++;
        break;
    }
    case 11:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB);
        SetMainCallback2(MainCB2);
        return;
    }
}

static void Task_OptionMenuFadeIn(u8 taskId)
{
    if (!gPaletteFade.active)
        gTasks[taskId].func = Task_OptionMenuProcessInput;
}

static void Task_OptionMenuProcessInput(u8 taskId)
{
    if (JOY_NEW(B_BUTTON | START_BUTTON))
    {
        gTasks[taskId].func = Task_OptionMenuSave;
    }
    else if (JOY_REPEAT(DPAD_UP | DPAD_DOWN))
    {
        // Ashen Requiem: holding repeats, a fresh press at either end wraps round
        s16 sel = gTasks[taskId].tMenuSelection;
        u16 oldScroll = sOptionScroll;

        if (JOY_REPEAT(DPAD_UP))
        {
            if (sel > 0)
                sel--;
            else if (JOY_NEW(DPAD_UP))
                sel = MENUITEM_CANCEL;
        }
        else
        {
            if (sel < MENUITEM_CANCEL)
                sel++;
            else if (JOY_NEW(DPAD_DOWN))
                sel = 0;
        }
        gTasks[taskId].tMenuSelection = sel;
        if (sel < sOptionScroll)
            sOptionScroll = sel;
        else if (sel >= sOptionScroll + OPTION_ROWS_SHOWN)
            sOptionScroll = sel - OPTION_ROWS_SHOWN + 1;
        if (oldScroll != sOptionScroll)
        {
            DrawOptionMenuTexts();
            DrawAllOptionChoices(taskId);
        }
        HighlightOptionMenuItem(sel);
    }
    else
    {
        u8 previousOption;

        switch (gTasks[taskId].tMenuSelection)
        {
        case MENUITEM_TEXTSPEED:
            previousOption = gTasks[taskId].tTextSpeed;
            gTasks[taskId].tTextSpeed = TextSpeed_ProcessInput(gTasks[taskId].tTextSpeed);

            if (previousOption != gTasks[taskId].tTextSpeed)
                TextSpeed_DrawChoices(gTasks[taskId].tTextSpeed);
            break;
        case MENUITEM_BATTLESCENE:
            previousOption = gTasks[taskId].tBattleSceneOff;
            gTasks[taskId].tBattleSceneOff = BattleScene_ProcessInput(gTasks[taskId].tBattleSceneOff);

            if (previousOption != gTasks[taskId].tBattleSceneOff)
                BattleScene_DrawChoices(gTasks[taskId].tBattleSceneOff);
            break;
        case MENUITEM_BATTLESTYLE:
            previousOption = gTasks[taskId].tBattleStyle;
            gTasks[taskId].tBattleStyle = BattleStyle_ProcessInput(gTasks[taskId].tBattleStyle);

            if (previousOption != gTasks[taskId].tBattleStyle)
                BattleStyle_DrawChoices(gTasks[taskId].tBattleStyle);
            break;
        case MENUITEM_SOUND:
            previousOption = gTasks[taskId].tSound;
            gTasks[taskId].tSound = Sound_ProcessInput(gTasks[taskId].tSound);

            if (previousOption != gTasks[taskId].tSound)
                Sound_DrawChoices(gTasks[taskId].tSound);
            break;
        case MENUITEM_BUTTONMODE:
            previousOption = gTasks[taskId].tButtonMode;
            gTasks[taskId].tButtonMode = ButtonMode_ProcessInput(gTasks[taskId].tButtonMode);

            if (previousOption != gTasks[taskId].tButtonMode)
                ButtonMode_DrawChoices(gTasks[taskId].tButtonMode);
            break;
        case MENUITEM_BGMVOLUME:
            previousOption = gTasks[taskId].tBgmVolume;
            gTasks[taskId].tBgmVolume = Volume_ProcessInput(gTasks[taskId].tBgmVolume, TRUE);

            if (previousOption != gTasks[taskId].tBgmVolume)
                Volume_DrawChoices(MENUITEM_BGMVOLUME, gTasks[taskId].tBgmVolume);
            break;
        case MENUITEM_SFXVOLUME:
            previousOption = gTasks[taskId].tSfxVolume;
            gTasks[taskId].tSfxVolume = Volume_ProcessInput(gTasks[taskId].tSfxVolume, FALSE);

            if (previousOption != gTasks[taskId].tSfxVolume)
                Volume_DrawChoices(MENUITEM_SFXVOLUME, gTasks[taskId].tSfxVolume);
            break;
        case MENUITEM_AUTORUN:
            previousOption = gTasks[taskId].tAutoRun;
            gTasks[taskId].tAutoRun = BattleScene_ProcessInput(gTasks[taskId].tAutoRun);

            if (previousOption != gTasks[taskId].tAutoRun)
                AutoRun_DrawChoices(gTasks[taskId].tAutoRun);
            break;
        case MENUITEM_AUTOSAVE:
            previousOption = gTasks[taskId].tAutosaveOff;
            gTasks[taskId].tAutosaveOff = BattleScene_ProcessInput(gTasks[taskId].tAutosaveOff);

            if (previousOption != gTasks[taskId].tAutosaveOff)
                Autosave_DrawChoices(gTasks[taskId].tAutosaveOff);
            break;
        case MENUITEM_NICKNAMES:
            previousOption = gTasks[taskId].tNickSkip;
            gTasks[taskId].tNickSkip = BattleScene_ProcessInput(gTasks[taskId].tNickSkip);

            if (previousOption != gTasks[taskId].tNickSkip)
                Nicknames_DrawChoices(gTasks[taskId].tNickSkip);
            break;
        case MENUITEM_DAMAGE:
            previousOption = gTasks[taskId].tDmgOff;
            gTasks[taskId].tDmgOff = BattleScene_ProcessInput(gTasks[taskId].tDmgOff);

            if (previousOption != gTasks[taskId].tDmgOff)
                Damage_DrawChoices(gTasks[taskId].tDmgOff);
            break;
        case MENUITEM_FOLLOWER:
            previousOption = sAshenFollowerOff;
            sAshenFollowerOff = BattleScene_ProcessInput(sAshenFollowerOff);

            if (previousOption != sAshenFollowerOff)
                Follower_DrawChoices(sAshenFollowerOff);
            break;
        case MENUITEM_NAMES:
            previousOption = sAshenNamesTitle;
            sAshenNamesTitle = BattleScene_ProcessInput(sAshenNamesTitle);

            if (previousOption != sAshenNamesTitle)
            {
                if (sAshenNamesTitle)
                    VarSet(VAR_ASHEN_TOGGLES, VarGet(VAR_ASHEN_TOGGLES) | (1 << 4));
                else
                    VarSet(VAR_ASHEN_TOGGLES, VarGet(VAR_ASHEN_TOGGLES) & ~(1 << 4));
                DrawHeaderText();
                DrawOptionMenuTexts();
                DrawAllOptionChoices(taskId);
            }
            break;
        case MENUITEM_LEVELS:
            previousOption = sAshenLevels;
            sAshenLevels = ScrollSpeed_ProcessInput(sAshenLevels);

            if (previousOption != sAshenLevels)
                Levels_DrawChoices(sAshenLevels);
            break;
        case MENUITEM_SCROLLSPEED:
            previousOption = gTasks[taskId].tScrollSpeed;
            gTasks[taskId].tScrollSpeed = ScrollSpeed_ProcessInput(gTasks[taskId].tScrollSpeed);

            if (previousOption != gTasks[taskId].tScrollSpeed)
                ScrollSpeed_DrawChoices(gTasks[taskId].tScrollSpeed);
            break;
        case MENUITEM_GAMESPEED:
            previousOption = gTasks[taskId].tGameSpeed;
            gTasks[taskId].tGameSpeed = GameSpeed_ProcessInput(gTasks[taskId].tGameSpeed);

            if (previousOption != gTasks[taskId].tGameSpeed)
                GameSpeed_DrawChoices(gTasks[taskId].tGameSpeed);
            break;
        case MENUITEM_FRAMETYPE:
            previousOption = gTasks[taskId].tWindowFrameType;
            gTasks[taskId].tWindowFrameType = FrameType_ProcessInput(gTasks[taskId].tWindowFrameType);

            if (previousOption != gTasks[taskId].tWindowFrameType)
                FrameType_DrawChoices(gTasks[taskId].tWindowFrameType);
            break;
        default:
            return;
        }

        if (sArrowPressed)
        {
            sArrowPressed = FALSE;
            CopyWindowToVram(WIN_OPTIONS, COPYWIN_GFX);
        }
    }
}

static void Task_OptionMenuSave(u8 taskId)
{
    gSaveBlock2Ptr->optionsTextSpeed = gTasks[taskId].tTextSpeed;
    gSaveBlock2Ptr->optionsBattleSceneOff = gTasks[taskId].tBattleSceneOff;
    gSaveBlock2Ptr->optionsBattleStyle = gTasks[taskId].tBattleStyle;
    gSaveBlock2Ptr->optionsSound = gTasks[taskId].tSound;
    gSaveBlock2Ptr->optionsButtonMode = gTasks[taskId].tButtonMode;
    gSaveBlock2Ptr->optionsWindowFrameType = gTasks[taskId].tWindowFrameType;
    VarSet(VAR_ASHEN_GAME_SPEED, gTasks[taskId].tGameSpeed);
    gSaveBlock2Ptr->ashenAutoRun = gTasks[taskId].tAutoRun;
    gSaveBlock2Ptr->ashenAutosaveOff = gTasks[taskId].tAutosaveOff;
    gSaveBlock2Ptr->ashenNicknameSkip = gTasks[taskId].tNickSkip;
    gSaveBlock2Ptr->ashenDmgPreviewOff = gTasks[taskId].tDmgOff;
    if (sAshenNamesTitle)
        VarSet(VAR_ASHEN_TOGGLES, VarGet(VAR_ASHEN_TOGGLES) | (1 << 4));
    else
        VarSet(VAR_ASHEN_TOGGLES, VarGet(VAR_ASHEN_TOGGLES) & ~(1 << 4));
    VarSet(VAR_ASHEN_SETTINGS, (VarGet(VAR_ASHEN_SETTINGS) & ~3) | sAshenLevels);
    if (sAshenFollowerOff)
        FlagSet(FLAG_FOLLOWERS_OFF);
    else
        FlagClear(FLAG_FOLLOWERS_OFF);
    gSaveBlock2Ptr->ashenBgmQuiet = 100 - gTasks[taskId].tBgmVolume;
    gSaveBlock2Ptr->ashenSfxQuiet = 100 - gTasks[taskId].tSfxVolume;
    switch (gTasks[taskId].tScrollSpeed)
    {
    case 0:  gSaveBlock2Ptr->ashenScrollSpeed = 1; break;
    case 2:  gSaveBlock2Ptr->ashenScrollSpeed = 2; break;
    default: gSaveBlock2Ptr->ashenScrollSpeed = 0; break;
    }
    AshenApplySoundVolume();
    if (gTasks[taskId].tArrowTask != TASK_NONE)
    {
        RemoveScrollIndicatorArrowPair(gTasks[taskId].tArrowTask);
        gTasks[taskId].tArrowTask = TASK_NONE;
    }

    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_OptionMenuFadeOut;
}

static void Task_OptionMenuFadeOut(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        DestroyTask(taskId);
        FreeAllWindowBuffers();
        SetMainCallback2(gMain.savedCallback);
    }
}

static void HighlightOptionMenuItem(u8 index)
{
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(16, DISPLAY_WIDTH - 16));
    index -= sOptionScroll;
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(index * 16 + 40, index * 16 + 56));
}

static void DrawOptionMenuChoiceFont(const u8 *text, u8 x, s16 y, u8 style, u8 font);

static void DrawOptionMenuChoice(const u8 *text, u8 x, s16 y, u8 style)
{
    DrawOptionMenuChoiceFont(text, x, y, style, FONT_NORMAL);
}

static void DrawOptionMenuChoiceFont(const u8 *text, u8 x, s16 y, u8 style, u8 font)
{
    u8 dst[16];
    u16 i;

    // Ashen Requiem: rows scrolled out of view aren't drawn
    if (y < 0 || y >= OPTION_ROWS_SHOWN * 16)
        return;

    for (i = 0; *text != EOS && i < ARRAY_COUNT(dst) - 1; i++)
        dst[i] = *(text++);

    if (style != 0)
    {
        dst[2] = TEXT_COLOR_RED;
        dst[5] = TEXT_COLOR_LIGHT_RED;
    }

    dst[i] = EOS;
    AddTextPrinterParameterized(WIN_OPTIONS, font, dst, x, y + 1, TEXT_SKIP_DRAW, NULL);
}

static u8 TextSpeed_ProcessInput(u8 selection)
{
    // Ashen Requiem: four speeds (INST = the whole box at once)
    if (JOY_NEW(DPAD_RIGHT))
    {
        if (selection < OPTIONS_TEXT_SPEED_INSTANT)
            selection++;
        else
            selection = 0;

        sArrowPressed = TRUE;
    }
    if (JOY_NEW(DPAD_LEFT))
    {
        if (selection != 0)
            selection--;
        else
            selection = OPTIONS_TEXT_SPEED_INSTANT;

        sArrowPressed = TRUE;
    }
    return selection;
}

static void TextSpeed_DrawChoices(u8 selection)
{
    static const u8 *const labels[] = {gText_TextSpeedSlow, gText_TextSpeedMid, gText_TextSpeedFast, gText_TextSpeedInstant};
    u8 styles[4] = {0, 0, 0, 0};
    s32 i, total = 0, x = 104, gap;

    if (selection > OPTIONS_TEXT_SPEED_INSTANT)
        selection = OPTIONS_TEXT_SPEED_FAST;
    styles[selection] = 1;
    // Ashen Requiem: four speeds in the narrow font, spread evenly over the choice column (104-198)
    if (!ROW_SHOWN(MENUITEM_TEXTSPEED))
        return;
    FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(1), 104, YPOS_TEXTSPEED, 104, 16);
    for (i = 0; i < 4; i++)
        total += GetStringWidth(FONT_NARROW, labels[i], 0);
    gap = (198 - 104 - total) / 3;
    for (i = 0; i < 4; i++)
    {
        DrawOptionMenuChoiceFont(labels[i], x, YPOS_TEXTSPEED, styles[i], FONT_NARROW);
        x += GetStringWidth(FONT_NARROW, labels[i], 0) + gap;
    }
}

static u8 BattleScene_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        selection ^= 1;
        sArrowPressed = TRUE;
    }

    return selection;
}

static void BattleScene_DrawChoices(u8 selection)
{
    u8 styles[2];

    styles[0] = 0;
    styles[1] = 0;
    styles[selection] = 1;

    DrawOptionMenuChoice(gText_BattleSceneOn, 104, YPOS_BATTLESCENE, styles[0]);
    DrawOptionMenuChoice(gText_BattleSceneOff, GetStringRightAlignXOffset(FONT_NORMAL, gText_BattleSceneOff, 198), YPOS_BATTLESCENE, styles[1]);
}

static u8 BattleStyle_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        selection ^= 1;
        sArrowPressed = TRUE;
    }

    return selection;
}

static void BattleStyle_DrawChoices(u8 selection)
{
    u8 styles[2];

    styles[0] = 0;
    styles[1] = 0;
    styles[selection] = 1;

    DrawOptionMenuChoice(gText_BattleStyleShift, 104, YPOS_BATTLESTYLE, styles[0]);
    DrawOptionMenuChoice(gText_BattleStyleSet, GetStringRightAlignXOffset(FONT_NORMAL, gText_BattleStyleSet, 198), YPOS_BATTLESTYLE, styles[1]);
}

static u8 Sound_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        selection ^= 1;
        SetPokemonCryStereo(selection);
        sArrowPressed = TRUE;
    }

    return selection;
}

static void Sound_DrawChoices(u8 selection)
{
    u8 styles[2];

    styles[0] = 0;
    styles[1] = 0;
    styles[selection] = 1;

    DrawOptionMenuChoice(gText_SoundMono, 104, YPOS_SOUND, styles[0]);
    DrawOptionMenuChoice(gText_SoundStereo, GetStringRightAlignXOffset(FONT_NORMAL, gText_SoundStereo, 198), YPOS_SOUND, styles[1]);
}

static u8 FrameType_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_RIGHT))
    {
        if (selection < WINDOW_FRAMES_COUNT - 1)
            selection++;
        else
            selection = 0;

        LoadBgTiles(1, GetWindowFrameTilesPal(selection)->tiles, 0x120, 0x1A2);
        LoadPalette(GetWindowFrameTilesPal(selection)->pal, BG_PLTT_ID(7), PLTT_SIZE_4BPP);
        sArrowPressed = TRUE;
    }
    if (JOY_NEW(DPAD_LEFT))
    {
        if (selection != 0)
            selection--;
        else
            selection = WINDOW_FRAMES_COUNT - 1;

        LoadBgTiles(1, GetWindowFrameTilesPal(selection)->tiles, 0x120, 0x1A2);
        LoadPalette(GetWindowFrameTilesPal(selection)->pal, BG_PLTT_ID(7), PLTT_SIZE_4BPP);
        sArrowPressed = TRUE;
    }
    return selection;
}

static void FrameType_DrawChoices(u8 selection)
{
    u8 text[16] = {EOS};
    u8 n = selection + 1;
    u16 i;

    for (i = 0; gText_FrameTypeNumber[i] != EOS && i <= 5; i++)
        text[i] = gText_FrameTypeNumber[i];

    // Convert a number to decimal string
    if (n / 10 != 0)
    {
        text[i] = n / 10 + CHAR_0;
        i++;
        text[i] = n % 10 + CHAR_0;
        i++;
    }
    else
    {
        text[i] = n % 10 + CHAR_0;
        i++;
        text[i] = CHAR_SPACER;
        i++;
    }

    text[i] = EOS;

    DrawOptionMenuChoice(gText_FrameType, 104, YPOS_FRAMETYPE, 0);
    DrawOptionMenuChoice(text, 128, YPOS_FRAMETYPE, 1);
}

static u8 ButtonMode_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_RIGHT))
    {
        if (selection <= 1)
            selection++;
        else
            selection = 0;

        sArrowPressed = TRUE;
    }
    if (JOY_NEW(DPAD_LEFT))
    {
        if (selection != 0)
            selection--;
        else
            selection = 2;

        sArrowPressed = TRUE;
    }
    return selection;
}

static void ButtonMode_DrawChoices(u8 selection)
{
    s32 widthNormal, widthLR, widthLA, xLR;
    u8 styles[3];

    styles[0] = 0;
    styles[1] = 0;
    styles[2] = 0;
    styles[selection] = 1;

    DrawOptionMenuChoice(gText_ButtonTypeNormal, 104, YPOS_BUTTONMODE, styles[0]);

    widthNormal = GetStringWidth(FONT_NORMAL, gText_ButtonTypeNormal, 0);
    widthLR = GetStringWidth(FONT_NORMAL, gText_ButtonTypeLR, 0);
    widthLA = GetStringWidth(FONT_NORMAL, gText_ButtonTypeLEqualsA, 0);

    widthLR -= 94;
    xLR = (widthNormal - widthLR - widthLA) / 2 + 104;
    DrawOptionMenuChoice(gText_ButtonTypeLR, xLR, YPOS_BUTTONMODE, styles[1]);

    DrawOptionMenuChoice(gText_ButtonTypeLEqualsA, GetStringRightAlignXOffset(FONT_NORMAL, gText_ButtonTypeLEqualsA, 198), YPOS_BUTTONMODE, styles[2]);
}

// Ashen Requiem: GAME SPEED (logic runs 1x / 2x / 3x in the overworld and in battle; the music keeps its tempo)
static u8 GameSpeed_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_RIGHT))
    {
        selection = selection < 2 ? selection + 1 : 0;
        sArrowPressed = TRUE;
    }
    if (JOY_NEW(DPAD_LEFT))
    {
        selection = selection > 0 ? selection - 1 : 2;
        sArrowPressed = TRUE;
    }
    return selection;
}

static void GameSpeed_DrawChoices(u8 selection)
{
    u8 styles[3] = {0, 0, 0};
    styles[selection] = 1;
    DrawOptionMenuChoice(gText_GameSpeed1, 104, YPOS_GAMESPEED, styles[0]);
    DrawOptionMenuChoice(gText_GameSpeed2, 104 + 40, YPOS_GAMESPEED, styles[1]);
    DrawOptionMenuChoice(gText_GameSpeed3, 104 + 80, YPOS_GAMESPEED, styles[2]);
}

static void DrawHeaderText(void)
{
    FillWindowPixelBuffer(WIN_HEADER, PIXEL_FILL(1));
    AddTextPrinterParameterized(WIN_HEADER, FONT_NORMAL, gText_Option, 8, 1, TEXT_SKIP_DRAW, NULL);
    CopyWindowToVram(WIN_HEADER, COPYWIN_FULL);
}

static void DrawOptionMenuTexts(void)
{
    u8 i;

    FillWindowPixelBuffer(WIN_OPTIONS, PIXEL_FILL(1));
    for (i = 0; i < MENUITEM_COUNT; i++)
    {
        if (ROW_SHOWN(i))
            AddTextPrinterParameterized(WIN_OPTIONS, FONT_NORMAL, sOptionMenuItemsNames[i], 8, ROW_Y(i) + 1, TEXT_SKIP_DRAW, NULL);
    }
    CopyWindowToVram(WIN_OPTIONS, COPYWIN_FULL);
}

static void AutoRun_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_AUTORUN);

    styles[selection & 1] = 1;
    DrawOptionMenuChoice(gText_RunHoldB, 104, y, styles[0]);
    DrawOptionMenuChoice(gText_RunAlways, GetStringRightAlignXOffset(FONT_NORMAL, gText_RunAlways, 198), y, styles[1]);
}

// Ashen Requiem: AUTOSAVE ON / OFF (stored as "off", so old saves read ON)
static void Autosave_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_AUTOSAVE);

    styles[selection & 1] = 1;
    DrawOptionMenuChoice(gText_BattleSceneOn, 104, y, styles[0]);
    DrawOptionMenuChoice(gText_BattleSceneOff, GetStringRightAlignXOffset(FONT_NORMAL, gText_BattleSceneOff, 198), y, styles[1]);
}

// Ashen Requiem: NICKNAMES ASK / SKIP (round 33)
static void Nicknames_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_NICKNAMES);

    styles[selection & 1] = 1;
    DrawOptionMenuChoice(COMPOUND_STRING("{COLOR GREEN}{SHADOW LIGHT_GREEN}ASK"), 104, y, styles[0]);
    DrawOptionMenuChoice(COMPOUND_STRING("{COLOR GREEN}{SHADOW LIGHT_GREEN}SKIP"), GetStringRightAlignXOffset(FONT_NORMAL, COMPOUND_STRING("{COLOR GREEN}{SHADOW LIGHT_GREEN}SKIP"), 198), y, styles[1]);
}

// Ashen Requiem: DAMAGE ON / OFF (round 38): the FIGHT menu's type box shows the damage range (ON) or the move's power
static void Damage_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_DAMAGE);

    styles[selection & 1] = 1;
    DrawOptionMenuChoice(gText_BattleSceneOn, 104, y, styles[0]);
    DrawOptionMenuChoice(gText_BattleSceneOff, GetStringRightAlignXOffset(FONT_NORMAL, gText_BattleSceneOff, 198), y, styles[1]);
}

// Ashen Requiem: FOLLOWER ON / OFF (round 43): FLAG_FOLLOWERS_OFF (B_FLAG_FOLLOWERS_DISABLED), no script uses it
static void Follower_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_FOLLOWER);

    styles[selection & 1] = 1;
    DrawOptionMenuChoice(gText_BattleSceneOn, 104, y, styles[0]);
    DrawOptionMenuChoice(gText_BattleSceneOff, GetStringRightAlignXOffset(FONT_NORMAL, gText_BattleSceneOff, 198), y, styles[1]);
}

// Ashen Requiem: NAMES UPPER / Title. UPPER is drawn as written whatever the setting, so it always reads UPPER.
static void Names_DrawChoices(u8 selection)
{
    u8 styles[2] = {0, 0};
    s16 y = ROW_Y(MENUITEM_NAMES);
    static const u8 sUpper[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}UPPER");
    static const u8 sTitle[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}Title");

    styles[selection & 1] = 1;
    gAshenNameCaseSuspend = TRUE;
    DrawOptionMenuChoice(sUpper, 104, y, styles[0]);
    gAshenNameCaseSuspend = FALSE;
    DrawOptionMenuChoice(sTitle, GetStringRightAlignXOffset(FONT_NORMAL, sTitle, 198), y, styles[1]);
}

// Ashen Requiem: LEVELS FIXED / BADGES / TEAM in the narrow font, spread over the choice column (104-198)
static void Levels_DrawChoices(u8 selection)
{
    static const u8 sFixed[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}FIXED");
    static const u8 sBadges[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}BADGES");
    static const u8 sTeam[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}TEAM");
    const u8 *const labels[] = {sFixed, sBadges, sTeam};
    u8 styles[3] = {0, 0, 0};
    s32 i, total = 0, x = 104, gap;
    s16 y = ROW_Y(MENUITEM_LEVELS);

    if (!ROW_SHOWN(MENUITEM_LEVELS))
        return;
    styles[selection % 3] = 1;
    FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(1), 104, y, 104, 16);
    for (i = 0; i < 3; i++)
        total += GetStringWidth(FONT_NARROW, labels[i], 0);
    gap = (198 - 104 - total) / 2;
    for (i = 0; i < 3; i++)
    {
        DrawOptionMenuChoiceFont(labels[i], x, y, styles[i], FONT_NARROW);
        x += GetStringWidth(FONT_NARROW, labels[i], 0) + gap;
    }
}

static void DrawAllOptionChoices(u8 taskId)
{
    TextSpeed_DrawChoices(gTasks[taskId].tTextSpeed);
    BattleScene_DrawChoices(gTasks[taskId].tBattleSceneOff);
    BattleStyle_DrawChoices(gTasks[taskId].tBattleStyle);
    Sound_DrawChoices(gTasks[taskId].tSound);
    Volume_DrawChoices(MENUITEM_BGMVOLUME, gTasks[taskId].tBgmVolume);
    Volume_DrawChoices(MENUITEM_SFXVOLUME, gTasks[taskId].tSfxVolume);
    ButtonMode_DrawChoices(gTasks[taskId].tButtonMode);
    AutoRun_DrawChoices(gTasks[taskId].tAutoRun);
    Autosave_DrawChoices(gTasks[taskId].tAutosaveOff);
    Nicknames_DrawChoices(gTasks[taskId].tNickSkip);
    Damage_DrawChoices(gTasks[taskId].tDmgOff);
    Follower_DrawChoices(sAshenFollowerOff);
    Names_DrawChoices(sAshenNamesTitle);
    Levels_DrawChoices(sAshenLevels);
    FrameType_DrawChoices(gTasks[taskId].tWindowFrameType);
    ScrollSpeed_DrawChoices(gTasks[taskId].tScrollSpeed);
    GameSpeed_DrawChoices(gTasks[taskId].tGameSpeed);
    CopyWindowToVram(WIN_OPTIONS, COPYWIN_GFX);
}

// Ashen Requiem: MUSIC / SFX VOLUME (0-100 in steps of 5; hold to slide). Music changes as you slide.
static u8 Volume_ProcessInput(u8 volume, bool8 isBgm)
{
    u8 old = volume;

    if (JOY_REPEAT(DPAD_RIGHT) && volume < 100)
        volume = min(volume + 5, 100);
    else if (JOY_REPEAT(DPAD_LEFT) && volume > 0)
        volume = volume >= 5 ? volume - 5 : 0;

    if (volume != old)
    {
        if (isBgm)
            gSaveBlock2Ptr->ashenBgmQuiet = 100 - volume;
        else
            gSaveBlock2Ptr->ashenSfxQuiet = 100 - volume;
        AshenApplySoundVolume();
        if (!isBgm)
            PlaySE(SE_SELECT);
        sArrowPressed = TRUE;
    }
    return volume;
}

#define VOLUME_BAR_X 104
#define VOLUME_BAR_W 60

static void Volume_DrawChoices(u8 item, u8 volume)
{
    static const u8 sPercent[] = _("{COLOR GREEN}{SHADOW LIGHT_GREEN}");
    u8 text[16];
    u8 *end;
    s16 y = ROW_Y(item);
    u32 filled = (VOLUME_BAR_W * volume) / 100;

    if (!ROW_SHOWN(item))
        return;
    FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(1), VOLUME_BAR_X, y, 208 - VOLUME_BAR_X, 16);
    // bar: dark outline, red fill, light grey empty
    FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(6), VOLUME_BAR_X, y + 5, VOLUME_BAR_W + 2, 7);
    FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(7), VOLUME_BAR_X + 1, y + 6, VOLUME_BAR_W, 5);
    if (filled != 0)
        FillWindowPixelRect(WIN_OPTIONS, PIXEL_FILL(4), VOLUME_BAR_X + 1, y + 6, filled, 5);
    end = StringCopy(text, sPercent);
    ConvertIntToDecimalStringN(end, volume, STR_CONV_MODE_LEFT_ALIGN, 3);
    DrawOptionMenuChoice(text, GetStringRightAlignXOffset(FONT_NORMAL, text, 198), y, 1);
}

// Ashen Requiem: SCROLL SPEED (how fast held directions repeat in menus)
static u8 ScrollSpeed_ProcessInput(u8 selection)
{
    if (JOY_NEW(DPAD_RIGHT))
    {
        selection = selection < 2 ? selection + 1 : 0;
        sArrowPressed = TRUE;
    }
    if (JOY_NEW(DPAD_LEFT))
    {
        selection = selection > 0 ? selection - 1 : 2;
        sArrowPressed = TRUE;
    }
    return selection;
}

static void ScrollSpeed_DrawChoices(u8 selection)
{
    u8 styles[3] = {0, 0, 0};
    s32 widthSlow, widthMid, widthFast, xMid;
    s16 y = ROW_Y(MENUITEM_SCROLLSPEED);

    styles[selection] = 1;
    DrawOptionMenuChoice(gText_TextSpeedSlow, 104, y, styles[0]);
    widthSlow = GetStringWidth(FONT_NORMAL, gText_TextSpeedSlow, 0);
    widthMid = GetStringWidth(FONT_NORMAL, gText_TextSpeedMid, 0) - 94;
    widthFast = GetStringWidth(FONT_NORMAL, gText_TextSpeedFast, 0);
    xMid = (widthSlow - widthMid - widthFast) / 2 + 104;
    DrawOptionMenuChoice(gText_TextSpeedMid, xMid, y, styles[1]);
    DrawOptionMenuChoice(gText_TextSpeedFast, GetStringRightAlignXOffset(FONT_NORMAL, gText_TextSpeedFast, 198), y, styles[2]);
}

#define TILE_TOP_CORNER_L 0x1A2
#define TILE_TOP_EDGE     0x1A3
#define TILE_TOP_CORNER_R 0x1A4
#define TILE_LEFT_EDGE    0x1A5
#define TILE_RIGHT_EDGE   0x1A7
#define TILE_BOT_CORNER_L 0x1A8
#define TILE_BOT_EDGE     0x1A9
#define TILE_BOT_CORNER_R 0x1AA

static void DrawBgWindowFrames(void)
{
    //                     bg, tile,              x, y, width, height, palNum
    // Draw title window frame
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_L,  1,  0,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_EDGE,      2,  0, 27,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_R, 28,  0,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_LEFT_EDGE,     1,  1,  1,  2,  7);
    FillBgTilemapBufferRect(1, TILE_RIGHT_EDGE,   28,  1,  1,  2,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_L,  1,  3,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_EDGE,      2,  3, 27,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_R, 28,  3,  1,  1,  7);

    // Draw options list window frame
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_L,  1,  4,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_EDGE,      2,  4, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_R, 28,  4,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_LEFT_EDGE,     1,  5,  1, 18,  7);
    FillBgTilemapBufferRect(1, TILE_RIGHT_EDGE,   28,  5,  1, 18,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_L,  1, 19,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_EDGE,      2, 19, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_R, 28, 19,  1,  1,  7);

    CopyBgTilemapBufferToVram(1);
}
