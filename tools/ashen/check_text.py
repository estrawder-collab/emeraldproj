#!/usr/bin/env python3
"""Ashen Requiem: check every script text the way the field message box shows it (round 34).

The box is 27 tiles (216 px) wide and two lines tall, FONT_NORMAL, printed from x 0. For every labelled .string block
of our maps' scripts.inc, data/scripts/*.inc and data/text/*.inc this prints:
  WIDE   a line wider than the box (the end of the line is cut off)
  THIRD  a third line started with \\n in the same box (it prints below the box and is never seen)
  NOEND  a block that runs into the next label without its '$' (the text runs on into whatever follows)
  EMPTY  an empty box (two \\p in a row, or a \\p right before '$')
Placeholders count at their longest likely width: {PLAYER} / {RIVAL} / {STR_VAR_n} 7 wide letters.
  python3 tools/ashen/check_text.py [--all] [--fix]
--all also checks vanilla maps; --fix rewraps the flagged blocks in place (words re-flowed on the box's pixel width,
\\n / \\l / \\p kept the way the game expects: line 1 \\n line 2 then \\l for every further line, \\p only where the
original had one).
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_desc_width as cw

BOX = 216
PH = 7 * cw.W[cw.CM['W']]      # a 7-letter name in wide capitals


def width(text):
    t = re.sub(r'\{(PLAYER|RIVAL|STR_VAR_\d)\}', '\x00', text)
    return cw.width(t.replace('\x00', '')) + t.count('\x00') * PH


def blocks(path):
    """(label, first line no, [string pieces], terminated) for every labelled .string block"""
    out, cur = [], None
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        m = re.match(r'^([A-Za-z_][\w]*)::?\s*$', line)
        if m:
            if cur: out.append(cur)
            cur = [m.group(1), n, [], False, []]
            continue
        s = re.match(r'^\s*\.string\s+"((?:[^"\\]|\\.)*)"\s*$', line)
        if s and cur is not None and not cur[3]:
            cur[2].append(s.group(1)); cur[4].append(n)
            if s.group(1).endswith('$'): cur[3] = True
        elif cur is not None and cur[2] and not cur[3] and line.strip() and not line.strip().startswith('@'):
            cur[3] = None          # something else came before the '$'
    if cur: out.append(cur)
    return [b for b in out if b[2]]


def check(text):
    """problems in one block of text"""
    probs, line, cur = [], 0, ''
    i, parts = 0, re.split(r'(\\n|\\l|\\p|\$)', text)
    boxlines = 0
    for p in parts:
        if p in ('\\n', '\\l', '\\p', '$'):
            if width(cur) > BOX: probs.append(('WIDE', '%d px: %s' % (width(cur), cur)))
            if p == '\\n':
                line += 1
                if line >= 2: probs.append(('THIRD', cur))
            elif p == '\\l':
                line = 1
            elif p == '\\p':
                if not cur.strip() and line == 0: probs.append(('EMPTY', '(page)'))
                line = 0
            cur = ''
        else:
            cur += p
    return probs


def files(all_maps=False):
    groups = json.load(open('data/maps/map_groups.json'))
    ours = groups['gMapGroup_AshenRequiem']
    maps = [m for g in groups['group_order'] for m in groups[g]] if all_maps else ours
    fs = ['data/maps/%s/scripts.inc' % m for m in maps]
    fs += sorted(glob.glob('data/scripts/*.inc')) + sorted(glob.glob('data/text/*.inc'))
    return [f for f in fs if os.path.exists(f)]


def rewrap(text):
    """re-flow a block on the box width; keeps \\p as page breaks"""
    body = text[:-1] if text.endswith('$') else text
    pages = body.split('\\p')
    out = []
    for page in pages:
        words = re.findall(r'(?:\{[^}]*\}|[^ {])+|\{[^}]*$', re.sub(r'\\[nl]', ' ', page))   # {COLOR BLUE} = one piece
        lines, cur = [], ''
        for w in words:
            if not w: continue
            t = (cur + ' ' + w) if cur else w
            if cur and width(t) > BOX - 4: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        s = ''
        for k, l in enumerate(lines):
            s += l + ('' if k == len(lines) - 1 else ('\\n' if k == 0 else '\\l'))
        out.append(s)
    return '\\p'.join(out) + ('$' if text.endswith('$') else '')


def fix_file(path, labels):
    src = open(path, encoding='utf-8').read().split('\n')
    for label, first, pieces, term, nums in sorted(labels, key=lambda b: -b[1]):
        text = ''.join(pieces)
        new = rewrap(text)
        segs = re.findall(r'.*?(?:\\n|\\l|\\p|\$|$)', new)
        segs = [s for s in segs if s]
        lead = re.match(r'^(\s*)', src[nums[0] - 1]).group(1)
        lines = ['%s.string "%s"' % (lead, s) for s in segs]
        src[nums[0] - 1:nums[-1]] = lines
    open(path, 'w', encoding='utf-8').write('\n'.join(src))


def fix_thirds(path):
    """a \\n that would start a third line becomes \\l (scroll), the way text_block writes it"""
    src = open(path, encoding='utf-8').read().split('\n')
    n = 0
    for label, first, pieces, term, nums in blocks(path):
        line = 0
        for piece, ln in zip(pieces, nums):
            for code in re.findall(r'\\n|\\l|\\p|\$', piece):
                if code == '\\n':
                    line += 1
                    if line >= 2 and piece.endswith('\\n'):
                        src[ln - 1] = src[ln - 1][::-1].replace('"n\\', '"l\\', 1)[::-1]; line = 1; n += 1
                elif code == '\\l': line = 1
                elif code == '\\p': line = 0
    open(path, 'w', encoding='utf-8').write('\n'.join(src))
    return n


def main():
    all_maps, fix = '--all' in sys.argv, '--fix' in sys.argv
    if '--fix-thirds' in sys.argv:
        tot = 0
        for f in files(all_maps):
            if 'frlg' in f: continue
            k = fix_thirds(f)
            if k: print('%3d  %s' % (k, f)); tot += k
        print(tot, 'third-line breaks turned into scrolls'); return
    total, tofix = 0, {}
    for f in files(all_maps):
        for b in blocks(f):
            label, first, pieces, term, nums = b
            text = ''.join(pieces)
            probs = check(text)
            if term is None or term is False: probs.append(('NOEND', text[:60]))
            for kind, info in probs:
                print('%-6s %s:%d %s  %s' % (kind, f, first, label, info))
                total += 1
            if any(k in ('WIDE', 'THIRD') for k, _ in probs) and term:
                tofix.setdefault(f, []).append(b)
    print(total, 'problem(s)')
    if fix:
        for f, bs in tofix.items(): fix_file(f, bs)
        print('rewrapped', sum(len(v) for v in tofix.values()), 'block(s) in', len(tofix), 'file(s)')


if __name__ == '__main__':
    main()
