#!/usr/bin/env python3
"""Run a bug reporter file in the REAL emulators (mGBA 0.10.2 Qt and BizHawk 2.11.1) on the virtual screen and check
what it writes.   kitcheck.py LUA_FILE [mgba|bizhawk|both]
The Lua file must sit beside an AshenReports folder (as in the kit). Uses play/AshenRequiem.gba, play/dale.sav (a save one
step from a trainer on the Old Rail Bridge) and fixtures/wild_menu.ss0 / .State (a wild battle at the action menu)."""
import glob, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mg, bz
HERE = os.environ.get('REALEMU_DIR', '/home/claude/mons/realemu')
lua = os.path.abspath(sys.argv[1]); which = sys.argv[2] if len(sys.argv) > 2 else 'both'
OUT = os.path.join(os.path.dirname(lua), 'AshenReports')
fails = []
def clean():
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(OUT + '/report_*'): os.remove(f)
    open(OUT + '/all_reports.txt', 'w').close()
def reports(): return sorted(glob.glob(OUT + '/report_*.txt'))
def last(n_expected, what):
    r = reports()
    if len(r) != n_expected:
        fails.append('%s: %d reports, expected %d' % (what, len(r), n_expected)); print('  FAIL', fails[-1]); return ''
    t = open(r[-1], encoding='utf-8', errors='replace').read()
    base = r[-1][:-4]
    for ext in ('.png',):
        if not os.path.exists(base + ext): fails.append(what + ': no ' + ext)
    if not (os.path.exists(base + '.ss0') or os.path.exists(base + '.State')): fails.append(what + ': no savestate')
    return t
def want(t, what, *subs, no=()):
    ok = all(s in t for s in subs) and not any(s in t for s in no)
    print('  %s %s' % ('ok  ' if ok else 'FAIL', what))
    if not ok:
        fails.append(what + ': wanted %r, not %r' % (subs, no)); print('\n'.join('      ' + l for l in t.splitlines()[:12]))

def run_mgba():
    print('== mGBA (%s), the real program' % os.environ.get('MGBA_BIN', '0.10.2 package')); clean()
    shutil.copy(HERE + '/play/dale.sav', HERE + '/play/AshenRequiem.sav')
    mg.start(); mg.script(lua); time.sleep(6)                      # the intro is playing by now
    mg.chord(60, ['a', 's', 'BackSpace']); time.sleep(2.5)
    want(last(1, 'mgba title'), 'combo on the intro / title: marked as "no game yet"', 'matches this ROM', 'No game is being played yet')
    mg.tap(['x', 'w:3.5'] * 9)          # A until we are in the field (nothing is in front of us there)
    mg.chord(80, ['BackSpace', 'a', 's']); time.sleep(2.5)       # SELECT first
    want(last(2, 'mgba field'), 'combo in the field, SELECT first: the game did not react', 'CB2_Overworld', 'Old Rail Bridge', 'Script: none', 'Chandelure')
    mg.chord(250, ['s', 'BackSpace', 'a']); time.sleep(2.5)      # slow, R first
    want(last(3, 'mgba field slow'), 'slow combo (0.5 s), R first: the game did not react', 'CB2_Overworld', 'Script: none')
    mg.tap(['BackSpace', 'w:2.5'])                                # a plain SELECT must still reach the game
    s = mg.win('^Scripting$'); mg.xd('windowactivate', '--sync', s); time.sleep(0.4); mg.xd('mousemove', 440, 676, 'click', 1); time.sleep(0.3)
    mg.xd('type', '--delay', 20, 'report()'); mg.xd('key', 'Return'); time.sleep(2.5); mg.focus_game()
    want(last(4, 'mgba select'), 'a plain SELECT afterwards works, and report() typed in the box files a report', 'Script: running', 'registered to SELECT')
    mg.tap(['x', 'w:1', 'x', 'w:1'])
    n = 4
    if os.environ.get('MGBA_HAS_KEYS'):                           # 0.11+: scripts can read the keyboard
        mg.tap(['Insert', 'w:2.5']); n = 5
        want(last(5, 'mgba key'), 'the keyboard key (Insert) files a report', 'CB2_Overworld', 'Script: none')
        mg.xd('keydown', 'F13'); time.sleep(0.15); mg.xd('keyup', 'F13'); time.sleep(2.5); n = 6
        want(last(6, 'mgba key F13'), 'the keyboard key (F13) files a report', 'CB2_Overworld')
    fx = HERE + '/fixtures/wild_menu.ss0'
    if os.path.exists(fx):
        mg.start(fx); mg.script(lua); time.sleep(2)
        mg.chord(120, ['a', 's', 'BackSpace']); time.sleep(4)    # L first: the old reporter ran from the battle here
        want(last(n + 1, 'mgba wild'), 'combo in a wild battle, L first: still at the action menu', 'BattleMainCB2', 'wild', 'What will', no=('slipped away',))
        mg.chord(60, ['s', 'a', 'BackSpace']); time.sleep(4)     # R first: would throw the ball
        want(last(n + 2, 'mgba wild 2'), 'again, R first: no ball thrown', 'BattleMainCB2', 'What will', no=('slipped away', 'used'))
    subprocess.run(['pkill', '-x', 'mgba-qt'])

def run_bizhawk():
    print('== BizHawk (%s), the real program' % os.path.basename(bz.BH)); clean()
    os.makedirs(bz.BH + '/GBA/SaveRAM', exist_ok=True); shutil.copy(HERE + '/play/dale.sav', bz.BH + '/GBA/SaveRAM/AshenRequiem.SaveRAM')
    bz.start(lua); time.sleep(10)
    bz.tap(['Insert', 'w:2.5'])
    want(last(1, 'bizhawk title'), 'keyboard key on the intro / title: marked as "no game yet"', 'matches this ROM', 'No game is being played yet')
    bz.tap(['x', 'w:4'] * 9)
    bz.chord(80, ['space', 'w', 'e']); time.sleep(3)
    want(last(2, 'bizhawk field'), 'combo in the field, SELECT first: the game did not react', 'CB2_Overworld', 'Old Rail Bridge', 'Script: none', 'Chandelure')
    bz.chord(250, ['e', 'space', 'w']); time.sleep(3)
    want(last(3, 'bizhawk field slow'), 'slow combo (0.5 s), R first: the game did not react', 'CB2_Overworld', 'Script: none')
    bz.tap(['space', 'w:2.5', 'Insert', 'w:2.5'])
    want(last(4, 'bizhawk select'), 'a plain SELECT afterwards works, and the keyboard key files a report', 'Script: running', 'registered to SELECT')
    fx = HERE + '/fixtures/wild_menu.State'
    if os.path.exists(fx):
        bz.start(lua, fx); time.sleep(10)
        bz.chord(120, ['w', 'e', 'space']); time.sleep(4)
        want(last(5, 'bizhawk wild'), 'combo in a wild battle, L first: still at the action menu', 'BattleMainCB2', 'wild', 'What will', no=('slipped away',))
        bz.chord(60, ['e', 'w', 'space']); time.sleep(4)
        want(last(6, 'bizhawk wild 2'), 'again, R first: no ball thrown', 'BattleMainCB2', 'What will', no=('slipped away', 'used'))
    subprocess.run(['pkill', '-x', 'mono'])

if which in ('mgba', 'both'): run_mgba()
if which in ('bizhawk', 'both'): run_bizhawk()
print('RESULT:', 'all checks passed' if not fails else '%d FAILED: %s' % (len(fails), fails))
