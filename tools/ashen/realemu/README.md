# The bug reporter in the real emulators

`AshenReport.lua` is checked in the programs testers use, on a virtual screen, driven by key presses:

    python3 tools/ashen/realemu/kitcheck.py "/path/Bug Reporter/AshenReport.lua" [mgba|bizhawk|both]

It files reports with the controller combo, the keyboard key and `report()`, and reads the report texts: the title screen
is marked "no game yet"; in the field the combo leaves "Script: none" whichever button goes down first; a plain SELECT
still works afterwards; in a wild battle the combo with L first (run) or R first (throw a ball) leaves the action menu up.

## Setting up (Ubuntu 24.04, as root; about ten minutes)

    apt-get install -y --no-install-recommends mgba-qt xdotool openbox x11-utils x11-xserver-utils xvfb imagemagick \
        libgl1-mesa-dri mono-complete libgdiplus libsdl2-2.0-0
    mkdir -p $REALEMU_DIR/{play,fixtures,shots,bizhawk/v2111}      # REALEMU_DIR defaults to /home/claude/mons/realemu
    # BizHawk: the official Linux build, e.g.
    #   https://github.com/TASEmulators/BizHawk/releases/download/2.11.1/BizHawk-2.11.1-linux-x64.tar.gz
    # unpacked (strip the top folder) into $REALEMU_DIR/bizhawk/v2111; start it once, exit, then set "SoundEnabled": false
    # and "SkipSuperuserPrivsCheck": true in its config.ini (bz_first.sh DIR does this as the user `tester` for versions
    # that stop at a root notice: BZ_USER=tester BZ_DIR=... for kitcheck.py).
    cp pokeemerald-release.gba $REALEMU_DIR/play/AshenRequiem.gba
    cp SAVE.sav $REALEMU_DIR/play/dale.sav        # a save standing in the field with nothing in front of the player
    cp GRASS.sav $REALEMU_DIR/play/grass.sav      # a save standing in tall grass (for mkfix.py)

mGBA 0.10.2 is the Ubuntu package. A newer mGBA is built from its source (tag 0.11.0: `cmake .. -DBUILD_QT=ON
-DBUILD_SDL=ON -DUSE_FFMPEG=OFF -DUSE_LIBZIP=OFF -DUSE_MINIZIP=OFF -DUSE_LUA=5.4`; set `displayDriver=0` under `[General]`
in ~/.config/mgba/qt.ini) and run with `MGBA_BIN=.../qt/mgba-qt MGBA_SCRIPTS=/path/AshenReport.lua MGBA_HAS_KEYS=1`.

## What the scripts know

- Keys. mGBA: A = x, B = z, L = a, R = s, START = Return, SELECT = BackSpace. BizHawk: A = x, B = z, L = w, R = e,
  START = Return, SELECT = space. A bare `xdotool key` is too short for either: keys are held 0.15 s.
- `mg.py start [STATE.ss0]`, `mg.py script FILE` (Tools > Scripting... > File > Load script...), `mg.py chord MS KEY KEY KEY`,
  `mg.py game NAME` (screenshot of the game picture). `bz.py` is the same for BizHawk (`start [LUA [STATE]]`).
- The wild-battle checks need a savestate of a wild battle at the action menu, made by the reporter itself in that
  emulator version: `fixtures/wild_menu.ss0` (mGBA) and `fixtures/wild_menu.State` (BizHawk). They belong to one ROM build;
  without them those two checks are skipped. `mkfix.py LUA [mgba|bizhawk|both]` makes them for the ROM in play/: it
  starts from `play/grass.sav` (a save standing in tall grass with wild POKeMON about: the story-23 test save on Hollow
  Road), walks until one starts a battle, presses A once at "You encountered a wild ...", waits for the action menu
  and keeps the savestate of the report it files there. The report's battle text must still read "What will / X do?":
  a few seconds later another string is in that buffer, so the report is taken as soon as the menu is up. Move the
  old fixtures away before a new ROM is checked (a savestate of another build does not belong to this one).
- Stop the programs with `pkill -x mgba-qt` / `pkill -x mono`. A `pkill -f` pattern also matches the shell that runs it.

## What the real programs taught (Dec 2026)

- The controller combo presses the buttons in the game too (SELECT uses a registered item, L runs from a wild battle, R
  throws a ball, R in the party menu heals). The reporter undoes that: see the comment above `trail()` in
  report_template.lua.
- mGBA 0.10: a script cannot read the keyboard (0.11 can: `input:isKeyActive(C.KEY.INSERT)`). The frontend puts the held
  keys back at every frame end, so a key is hidden from the game by clearing it in the `keysRead` callback each frame. A
  savestate may only be loaded in the `frame` callback, never inside `keysRead`.
- BizHawk: `joypad.getimmediate()` shows a button that the script forces off as up, so a release is read from the host
  keys (`input.get()`). A button first seen after frame N was already part of frame N's input. `debug.getinfo` gives no
  path; the working folder is the script's own. The Lua Console reopens with "Settings > Autoload with EmuHawk" and
  reloads the script with "File > Recent Scripts > Autoload Script" (both checked on 2.11.1).
- BizHawk 2.9.1, run as the user `tester` (`BZ_USER=tester BZ_DIR=$REALEMU_DIR/bizhawk/v291`), passes all six checks
  with the Build 47 kit's reporter file (25 Dec 2026, evening: title, field with SELECT first and with a slow R first,
  a plain SELECT afterwards, and the wild battle with L first and with R first). A savestate made by 2.11.1 does not
  belong to 2.9.1: move `fixtures/` aside and let `mkfix.py` make that version's own wild-battle fixture first.
- BizHawk 2.8 does not start on Mono 6.8 (the newest Mono here), so it was not checked.
