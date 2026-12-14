#!/usr/bin/env python3
"""Ashen Requiem: summary screen layout beyond the palette swap (re-runnable from git REV).

  - The CONTEST MOVES page is gone (C_HIDE_CONTEST_DATA TRUE: contests don't exist in Cinderhall; also hides contest data
    in the move relearner).
  - The SKILLS page cycles STATS -> IVs -> EVs with A (P_SUMMARY_SCREEN_IV_EV_INFO TRUE).
  - Page titles: POKeMON INFO -> FIELD FILE, POKeMON SKILLS -> CONDITION, BATTLE MOVES -> MOVES.
  - The info page's "TRAINER MEMO" label reads FIELD NOTES (letters copied from the sheet's own labels in
    graphics/summary_screen/tiles.png: 6-px cells, rows PROFILE y64, DESCRIPTION y104, TRAINER MEMO y112).
"""
import io, os, re, subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
REV = 'c54e470b'
SHEET = 'graphics/summary_screen/tiles.png'
SRC = {'F': (20, 64), 'I': (26, 64), 'E': (38, 64), 'L': (32, 64), 'O': (14, 64), 'D': (2, 104), 'N': (62, 104),
       'T': (44, 104), 'S': (14, 104)}


def sub(path, old, new):
    s = open(path).read()
    if new in s: return
    assert old in s, (path, old)
    open(path, 'w').write(s.replace(old, new, 1))


def main():
    sub('include/config/contest.h', '#define C_HIDE_CONTEST_DATA         FALSE', '#define C_HIDE_CONTEST_DATA         TRUE ')
    sub('include/config/summary_screen.h', '#define P_SUMMARY_SCREEN_IV_EV_INFO      FALSE', '#define P_SUMMARY_SCREEN_IV_EV_INFO      TRUE ')
    s = open('src/strings.c').read()
    s = re.sub(r'const u8 gText_PkmnSkills\[\] = _\("[^"]*"\);', 'const u8 gText_PkmnSkills[] = _("CONDITION");', s)
    s = re.sub(r'const u8 gText_BattleMoves\[\] = _\("[^"]*"\);', 'const u8 gText_BattleMoves[] = _("MOVES");', s)
    open('src/strings.c', 'w').write(s)
    # "POKeMON INFO" lives in pokemon_summary_screen.c or strings.c under another name
    for p in ('src/strings.c', 'src/pokemon_summary_screen.c'):
        t = open(p).read()
        t2 = re.sub(r'(const u8 gText_PkmnInfo\[\] = _\()"[^"]*"\);', r'\1"FIELD FILE");', t)
        if t2 != t: open(p, 'w').write(t2)
    im = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', '%s:%s' % (REV, SHEET)])))
    px = im.load()
    bg = px[0, 113]          # the label strip's own background (left margin)
    cells = {k: [[px[x + i, y + j] for i in range(6)] for j in range(8)] for k, (x, y) in SRC.items()}
    for y in range(112, 120):
        for x in range(2, 76):
            px[x, y] = bg
    for n, ch in enumerate('FIELD NOTES'):
        if ch == ' ': continue
        for j in range(8):
            for i in range(6):
                px[2 + 6 * n + i, 112 + j] = cells[ch][j][i]
    im.save(SHEET)
    print('summary style written')


if __name__ == '__main__':
    main()
