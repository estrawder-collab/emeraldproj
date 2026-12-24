"""Drive the headless harness (hl.c) step by step from Python, deciding each step from the live position.

    from hl_drive import D, num
    d = D('pokeemerald.gba', 'game.sav', hl='./hl')     # HL_MAP is set to the repo's pokeemerald.map
    d.c('boot', 'adv')                                  # any hl.c commands; returns their output lines
    d.goto('HalcyonSpire_1F', 17, 2)                    # path.py route from where the player stands; battles and
                                                        # scripts on the way are cleared with advw, then it re-plans
    d.goto('TheCore', 13, 6, adj=True)                  # stand next to a person and face them
    print(d.var(), d.pos())                             # VAR_ASHEN_STORY, (map name, x, y, free, battle)
    d.close()

    d.answer(False)                                     # tap through text, answer NO at the next YES/NO box
    d.talk('U'); d.fight(); d.raft('L')                 # checked talk, battles to the end, board the RAFT

The follower POKeMON is switched off (FLAG_FOLLOWERS_OFF) unless nofollow=False: a big one blocks doors and A presses.

Warp/stair tiles can't be path targets: go to the tile in front and `press U 20`. The Dec 2026 story playthrough
(new game -> Requiem) used this for the Spire floors, the Core and the League.
"""
import json, os, re, subprocess, tempfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_J = json.load(open(REPO + '/data/maps/map_groups.json'))
GRP = [_J[g] for g in _J['group_order']]
def num(m): return GRP[75].index(m) if m in GRP[75] else next(g.index(m) for g in GRP if m in g)

class D:
    def __init__(s, rom, sav, hl='./hl', log='hl_drive.log', nofollow=True, mapfile=None):
        s.dir = tempfile.mkdtemp(); s.fifo = os.path.join(s.dir, 'cmds'); os.mkfifo(s.fifo)
        env = dict(os.environ, HL_MAP=mapfile or REPO + '/pokeemerald.map')
        if nofollow: env['HL_NOFOLLOW'] = '1'     # no follower POKeMON: a big one stands in doorways and eats A presses
        s.p = subprocess.Popen([hl, rom, sav, s.fifo], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                               env=env, bufsize=1)
        s.w = open(s.fifo, 'w'); s.log = open(log, 'a')
    def c(s, *lines):
        out = []
        for l in lines:
            s.w.write(l + '\nwait 1\npos\n'); s.w.flush()
            while True:
                r = s.p.stdout.readline()
                if not r: raise SystemExit('hl stopped')
                r = r.rstrip('\n')
                if r.startswith('GBA'): continue
                s.log.write(r + '\n'); s.log.flush()
                if r.startswith('pos '): s.last = r; break
                out.append(r)
        return out
    def pos(s):
        s.c('wait 1')
        g, n, x, y, f, b = map(int, re.match(r'pos (\d+)/(\d+) (-?\d+),(-?\d+) free=(\d) battle=(\d)', s.last).groups())
        # during the credits the save block holds no real location: report it as CREDITS instead of indexing garbage
        name = GRP[g][n] if g < len(GRP) and n < len(GRP[g]) else 'CREDITS'
        return name, x, y, f, b
    def var(s, v='0x408B'):
        return int([l for l in s.c('getvar ' + v) if l.startswith('var')][-1].split('=')[1])
    def goto(s, m, tx, ty, adj=False, extra=(), tries=6):
        for _ in range(tries):
            cm, x, y, f, b = s.pos()
            if cm != m: print('  not on', m, 'but', cm, x, y); return False
            if not f or b: s.c('advw', 'adv'); continue
            if (x, y) == (tx, ty) and not adj: return True
            a = ['python3', 'tools/ashen/path.py', m, str(x), str(y), str(tx), str(ty)] + list(extra) + (['adj'] if adj else [])
            out = subprocess.run(a, cwd=REPO, capture_output=True, text=True).stdout.split()
            if not out or out[0] != 'walk': print('  no path', m, x, y, tx, ty); return False
            if len(out) > 1 and not out[1].startswith('F'): s.c('walk ' + out[1])
            face = [o for o in out[1:] if o.startswith('F')]
            cm, x2, y2, f, b = s.pos()
            if f and not b and ((adj and abs(x2 - tx) + abs(y2 - ty) == 1) or (not adj and (x2, y2) == (tx, ty))):
                if face: s.c('face %s' % face[0][1])
                return True
            s.c('advw', 'adv')
        print('  goto failed', m, tx, ty, s.pos()); return False
    def sym(s, name):
        for l in subprocess.run(['arm-none-eabi-nm', REPO + '/pokeemerald.elf'], capture_output=True, text=True).stdout.splitlines():
            if l.endswith(' ' + name): return int(l.split()[0], 16)
    def menu_open(s):
        """True while a YES/NO box is waiting for input (Task_HandleYesNoInput is running)."""
        if not hasattr(s, '_yn'): s._yn, s._tasks = s.sym('Task_HandleYesNoInput') | 1, s.sym('gTasks')
        w = [int(v, 16) for v in [l for l in s.c('mem 0x%x 160' % s._tasks) if l.startswith('mem')][-1].split()[1:]]
        return any(w[i * 10] == s._yn and w[i * 10 + 1] & 0xFF for i in range(16))
    def answer(s, yes, taps=80):
        """Tap A through the text until a YES/NO box opens, then answer it. Returns False if none opened."""
        for _ in range(taps):
            if s.menu_open():
                s.c('wait 30'); s.c('tap A' if yes else 'press D 4', *([] if yes else ['wait 15', 'tap A'])); s.c('wait 20')
                return True
            s.c('tap A', 'wait 10')
        return False
    def talk(s, d):
        """Face D (U/D/L/R) and press A; True if a script or battle started."""
        return any(l.endswith(' ok') for l in s.c('talk ' + d))
    def fight(s, rounds=15):
        """Clear text and battles (advw) until the player is free again; True if they are."""
        for _ in range(rounds):
            m, x, y, f, b = s.pos()
            if f and not b: return True
            s.c('advw', 'wait 30')
        return False
    def raft(s, d, taps=60):
        """Board the RAFT on the water in direction D: talk, YES, wait until the player is on the water."""
        m, x0, y0, f, b = s.pos()
        dx, dy = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}[d]
        if not s.talk(d): return False   # no YES/NO since round 33: the RAFT goes straight in
        for _ in range(taps):
            m, x, y, f, b = s.pos()
            if (x, y) == (x0 + dx, y0 + dy) and f: return True
            s.c('tap A' if not f else 'wait 1', 'wait 20')      # 'pushed off on the RAFT' waits for A
        return False
    def close(s):
        s.w.close(); s.p.wait(); os.unlink(s.fifo); os.rmdir(s.dir)
