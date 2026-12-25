#!/usr/bin/env python3
"""Make the wild-battle fixtures for kitcheck.py in the REAL emulators, for the ROM in play/AshenRequiem.gba:
start from play/grass.sav (a save standing in tall grass with wild POKeMON about), walk until one starts a battle, reach
the action menu, file a report with the reporter itself and keep that report's savestate.
    mkfix.py LUA_FILE [mgba|bizhawk|both]
The Lua file must sit beside an AshenReports folder. Writes fixtures/wild_menu.ss0 (mGBA) and fixtures/wild_menu.State."""
import glob, os, shutil, subprocess, sys, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mg, bz
HERE = os.environ.get('REALEMU_DIR', '/home/claude/mons/realemu')
lua = os.path.abspath(sys.argv[1]); which = sys.argv[2] if len(sys.argv) > 2 else 'both'
OUT = os.path.join(os.path.dirname(lua), 'AshenReports')
def clean():
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(OUT + '/report_*'): os.remove(f)
    open(OUT + '/all_reports.txt', 'w').close()
def newest():
    r = sorted(glob.glob(OUT + '/report_*.txt'))
    return (r[-1][:-4], open(r[-1], encoding='utf-8', errors='replace').read()) if r else (None, '')
def hunt(step, report, ext, dst):
    seen = 0
    for i, key in zip(range(90), itertools.cycle(['Left', 'Left', 'Down', 'Down', 'Right', 'Right', 'Up', 'Up'])):
        step(key)
        if i % 4 != 3: continue
        report(); base, t = newest()
        n = len(glob.glob(OUT + '/report_*.txt'))
        if n == seen: print('  no new report after step', i); continue
        seen = n
        where = 'battle' if 'BattleMainCB2' in t else 'field' if 'CB2_Overworld' in t else '?'
        print('  step %d: %s%s' % (i, where, ', action menu' if 'What will' in t else ''), flush=True)
        if where == 'battle':
            for k in range(12):                       # "You encountered a wild X!" waits for A; then the action menu
                if 'What will' in t: break
                if 'encountered a wild' in t or 'appeared' in t: step('x'); time.sleep(12)     # one A, then the send-out
                else: time.sleep(3)                                                             # between the two: just wait
                report(); base, t = newest()
            if 'What will' in t and os.path.exists(base + ext):
                shutil.copy(base + ext, dst); print('  kept', dst, os.path.getsize(dst), 'bytes'); return True
            print('  battle, but no action menu in the report:'); print(t[:600]); return False
    print('  no wild battle in 90 steps'); return False
def mgba():
    print('== mGBA: making fixtures/wild_menu.ss0'); clean()
    shutil.copy(HERE + '/play/grass.sav', HERE + '/play/AshenRequiem.sav')
    mg.start(); mg.script(lua); time.sleep(6)
    mg.tap(['x', 'w:3.5'] * 9)
    def step(key): mg.hold(key, 0.30); time.sleep(0.25)
    def report():
        s = mg.win('^Scripting$'); mg.xd('windowactivate', '--sync', s); time.sleep(0.4); mg.xd('mousemove', 440, 676, 'click', 1); time.sleep(0.3)
        mg.xd('type', '--delay', 20, 'report()'); mg.xd('key', 'Return'); time.sleep(2.5); mg.focus_game()
    ok = hunt(step, report, '.ss0', HERE + '/fixtures/wild_menu.ss0')
    mg.shot('mkfix_mgba', True); subprocess.run(['pkill', '-x', 'mgba-qt']); return ok
def bizhawk():
    print('== BizHawk: making fixtures/wild_menu.State'); clean()
    os.makedirs(bz.BH + '/GBA/SaveRAM', exist_ok=True); shutil.copy(HERE + '/play/grass.sav', bz.BH + '/GBA/SaveRAM/AshenRequiem.SaveRAM')
    bz.start(lua); time.sleep(10)
    bz.tap(['x', 'w:4'] * 9)
    def step(key): bz.hold(key, 0.30); time.sleep(0.25)
    def report(): bz.tap(['Insert', 'w:2.5'])
    ok = hunt(step, report, '.State', HERE + '/fixtures/wild_menu.State')
    bz.shot('mkfix_bizhawk', True); subprocess.run(['pkill', '-x', 'mono']); return ok
os.makedirs(HERE + '/fixtures', exist_ok=True)
res = {}
if which in ('mgba', 'both'): res['mgba'] = mgba()
if which in ('bizhawk', 'both'): res['bizhawk'] = bizhawk()
print('RESULT:', res)
