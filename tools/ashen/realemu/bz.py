#!/usr/bin/env python3
"""Drive the real BizHawk (2.11.1 under Mono) on the virtual screen :77.
  bz.py start [LUA [STATE]]   start with play/AshenRequiem.gba, optional --lua= and --load-state=
  bz.py tap KEY...            0.15 s holds ("w:2" waits)       keys: A=x B=z L=w R=e START=Return SELECT=space, arrows, Insert
  bz.py hold KEY+KEY SECONDS
  bz.py chord MS KEY KEY KEY  press MS milliseconds apart, hold 0.4 s, release
  bz.py shot NAME / game NAME (game = just the game picture, 240x160 x2)
  bz.py out [N]               last N lines of BizHawk's console output
  bz.py stop"""
import os, subprocess, sys, time
os.environ['DISPLAY'] = ':77'; os.environ['SDL_AUDIODRIVER'] = 'dummy'
HERE = os.environ.get('REALEMU_DIR', '/home/claude/mons/realemu'); BH = os.environ.get('BZ_DIR', HERE + '/bizhawk/v2111')
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout.strip()
def xd(*a): return sh('xdotool', *[str(x) for x in a])
def running(name): return subprocess.run(['pgrep', '-f', name], capture_output=True).returncode == 0
def up():
    if not running('Xvfb :77'):
        subprocess.Popen(['nohup', 'Xvfb', ':77', '-screen', '0', '1280x800x24', '-nolisten', 'tcp'], stdout=open('/tmp/xvfb77.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); time.sleep(1.5)
    if not running('openbox'):
        subprocess.Popen(['nohup', 'openbox'], stdout=open('/tmp/openbox77.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); time.sleep(1)
def win(pat='BizHawk$', tries=240):
    for _ in range(tries):
        w = xd('search', '--onlyvisible', '--name', pat).split()
        if w: return w[0]
        time.sleep(0.25)
    raise SystemExit('no window ' + pat)
def focus(): xd('windowactivate', '--sync', win()); time.sleep(0.3)
def start(lua=None, state=None):
    up(); subprocess.run(['pkill', '-x', 'mono']); time.sleep(1.5); os.makedirs(BH + '/GBA/SaveRAM', exist_ok=True)
    env = dict(os.environ, LD_LIBRARY_PATH='%s/dll:%s:/usr/lib/x86_64-linux-gnu' % (BH, BH), MONO_CRASH_NOFILE='1', MONO_WINFORMS_XIM_STYLE='disabled')
    cmd = ['mono', 'EmuHawk.exe'] + (['--lua=' + lua] if lua else []) + (['--load-state=' + state] if state else []) + [HERE + '/play/AshenRequiem.gba']
    if os.environ.get('BZ_USER'):       # run as an ordinary user (older versions stop at a root notice)
        sh('xhost', '+SI:localuser:' + os.environ['BZ_USER']); subprocess.run(['chmod', '-R', 'a+rwX', HERE])
        env['HOME'] = '/home/' + os.environ['BZ_USER']
        cmd = ['runuser', '-u', os.environ['BZ_USER'], '--', 'env'] + ['%s=%s' % (k, env[k]) for k in ('DISPLAY', 'SDL_AUDIODRIVER', 'LD_LIBRARY_PATH', 'MONO_CRASH_NOFILE', 'MONO_WINFORMS_XIM_STYLE', 'HOME')] + cmd
    subprocess.Popen(['nohup'] + cmd, cwd=BH, env=env, stdout=open('/tmp/bh_out.txt', 'w'), stderr=open('/tmp/bh_err.txt', 'w'), start_new_session=True)
    w = win('Gameboy Advance. - BizHawk$'); time.sleep(6); xd('windowmove', w, 24, 42); time.sleep(0.5); focus()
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
        g = sh('xdotool', 'getwindowgeometry', win()); x, y = [int(v) for v in g.split('Position: ')[1].split(' ')[0].split(',')]
        Image.open(p).crop((x - 1, y + 7, x - 1 + 720, y + 7 + 480)).resize((480, 320), 0).save(p)
    print(p)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'start': start(*a[1:3])
    elif a[0] == 'tap': tap(a[1:])
    elif a[0] == 'hold': hold(a[1], a[2])
    elif a[0] == 'chord': chord(a[1], a[2:])
    elif a[0] == 'shot': shot(a[1])
    elif a[0] == 'game': shot(a[1], True)
    elif a[0] == 'focus': focus()
    elif a[0] == 'out': print('\n'.join(open('/tmp/bh_out.txt', errors='replace').read().splitlines()[-int(a[1] if len(a) > 1 else 12):]))
    elif a[0] == 'stop': subprocess.run(['pkill', '-x', 'mono'])
