#!/usr/bin/env python3
"""Drive the real mGBA (Qt, 0.10.2) on the virtual screen :77.
  mg.py start [STATE.ss0]      (re)start X, the window manager and mGBA with play/AshenRequiem.gba (+ optional savestate)
  mg.py script PATH [reset]    Tools > Scripting... > File > Load script... > PATH   ("reset" = File > Reset first)
  mg.py tap KEY [KEY...]       0.15 s holds on the game window ("w:2" waits 2 s)
  mg.py hold KEY+KEY SECONDS   hold keys together
  mg.py chord MS KEY KEY KEY   press the keys MS milliseconds apart, hold 0.4 s, release
  mg.py shot NAME              screenshot of the whole screen -> shots/NAME.png ; "game NAME" crops the game window
  mg.py stop
keys: A=x B=z L=a R=s START=Return SELECT=BackSpace, arrows Up/Down/Left/Right"""
import os, subprocess, sys, time
os.environ['DISPLAY'] = ':77'; os.environ['SDL_AUDIODRIVER'] = 'dummy'
HERE = os.environ.get('REALEMU_DIR', '/home/claude/mons/realemu')
def sh(*a, check=False): return subprocess.run(a, capture_output=True, text=True, check=check).stdout.strip()
def xd(*a): return sh('xdotool', *[str(x) for x in a])
def running(name): return subprocess.run(['pgrep', '-f', name], capture_output=True).returncode == 0
def up():
    if not running('Xvfb :77'):
        subprocess.Popen(['nohup', 'Xvfb', ':77', '-screen', '0', '1280x800x24', '-nolisten', 'tcp'], stdout=open('/tmp/xvfb77.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); time.sleep(1.5)
    if not running('openbox'):
        subprocess.Popen(['nohup', 'openbox'], stdout=open('/tmp/openbox77.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); time.sleep(1)
def win(pat):
    for _ in range(40):
        w = xd('search', '--onlyvisible', '--name', pat).split()
        if w: return w[0]
        time.sleep(0.25)
    raise SystemExit('no window ' + pat)
def game(): return win('^mGBA')
def focus_game(): xd('windowactivate', '--sync', game()); time.sleep(0.3)
def start(state=None):
    up(); subprocess.run(['pkill', '-x', 'mgba-qt']); time.sleep(1)
    exe = os.environ.get('MGBA_BIN', '/usr/games/mgba-qt')             # MGBA_BIN = another build (0.11.0 from source)
    env = dict(os.environ)
    if exe != '/usr/games/mgba-qt': env['LD_LIBRARY_PATH'] = os.path.dirname(os.path.dirname(exe))
    scripts = sum((['--script', f] for f in os.environ.get('MGBA_SCRIPTS', '').split('|') if f), [])
    cmd = ['nohup', exe, '-2'] + sum((['-C', o] for o in os.environ.get('MGBA_OPTS', '').split() if o), []) + scripts + (['-t', state] if state else []) + [HERE + '/play/AshenRequiem.gba']
    subprocess.Popen(cmd, env=env, stdout=open('/tmp/mgba.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True)
    time.sleep(4); xd('windowmove', game(), 792, 20); time.sleep(0.5); focus_game()
def arrange():
    s = win('^Scripting$'); xd('windowsize', s, 770, 700); xd('windowmove', s, 0, 20); time.sleep(0.6); focus_game()
def script(path, reset=False):
    if os.environ.get('MGBA_SCRIPTS'): arrange(); return          # already loaded with --script (0.11+)
    if not xd('search', '--onlyvisible', '--name', '^Scripting$'):
        focus_game()
        xd('mousemove', 1019, 30, 'click', 1); time.sleep(0.8)            # Tools (the game window always sits at 792,20)
        xd('mousemove', 1059, 154, 'click', 1); time.sleep(1.5)           # Scripting...
    s = win('^Scripting$'); xd('windowsize', s, 770, 700); xd('windowmove', s, 0, 20); time.sleep(0.6); xd('windowactivate', '--sync', s); time.sleep(0.3)
    if reset: xd('mousemove', 20, 30, 'click', 1); time.sleep(0.6); xd('mousemove', 50, 106, 'click', 1); time.sleep(0.8)
    xd('mousemove', 20, 30, 'click', 1); time.sleep(0.6); xd('mousemove', 73, 54, 'click', 1); time.sleep(1.5)
    xd('type', '--delay', 12, path); time.sleep(0.3); xd('key', 'Return'); time.sleep(1.5); focus_game()
def tap(keys):
    for k in keys:
        if k.startswith('w:'): time.sleep(float(k[2:])); continue
        xd('keydown', k); time.sleep(0.15); xd('keyup', k); time.sleep(0.35)
def hold(keys, secs):
    ks = keys.split('+')
    for k in ks: xd('keydown', k)
    time.sleep(float(secs))
    for k in reversed(ks): xd('keyup', k)
def chord(ms, ks):
    for k in ks: xd('keydown', k); time.sleep(int(ms) / 1000)
    time.sleep(0.4)
    for k in reversed(ks): xd('keyup', k)
def shot(name, crop=False):
    p = '%s/shots/%s.png' % (HERE, name); sh('import', '-window', 'root', p)
    if crop:
        from PIL import Image
        Image.open(p).crop((792, 42, 792 + 480, 42 + 320)).save(p)
    print(p)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'start': start(a[1] if len(a) > 1 else None)
    elif a[0] == 'script': script(a[1], len(a) > 2)
    elif a[0] == 'tap': focus_game() if 0 else None; tap(a[1:])
    elif a[0] == 'hold': hold(a[1], a[2])
    elif a[0] == 'chord': chord(a[1], a[2:])
    elif a[0] == 'shot': shot(a[1])
    elif a[0] == 'game': shot(a[1], True)
    elif a[0] == 'focus': focus_game()
    elif a[0] == 'stop': subprocess.run(['pkill', '-x', 'mgba-qt'])
