#!/usr/bin/env python3
"""Ashen Requiem: item description lines in pixels (FONT_NORMAL glyph widths from src/fonts.c, characters from
charmap.txt). The shop prints descriptions at x 3 in a 14-tile window (112 px), so a line may be at most 108 px;
the bag's window is wider. Prints every line over the limit:  python3 tools/ashen/check_desc_width.py [LIMIT]
"""
import re, sys

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 108


def widths():
    s = open('src/fonts.c').read()
    m = re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\};', s, re.S)
    return [int(v) for v in re.findall(r'\d+', m.group(1))]


def charmap():
    cm = {}
    for line in open('charmap.txt', encoding='utf-8'):
        m = re.match(r"'(.+)'\s*=\s*([0-9A-Fa-f]{2})\s*$", line.strip())
        if m:
            key = "'" if m.group(1) == "\\'" else m.group(1)   # charmap.txt writes the apostrophe as '\''
            if key not in cm:
                cm[key] = int(m.group(2), 16)
    return cm


W, CM = widths(), charmap()


def width(text):
    total, i = 0, 0
    while i < len(text):
        if text[i] == '{':
            j = text.index('}', i)
            if text[i + 1:j] == 'PKMN': total += 2 * W[CM.get('P', 0)]
            i = j + 1
            continue
        c = CM.get(text[i])
        if c is None and text[i:i + 2] in CM: c = CM[text[i:i + 2]]
        total += W[c] if c is not None and c < len(W) else 6
        i += 1
    return total


def lines():
    s = open('src/data/items.h').read()
    for m in re.finditer(r'\[(ITEM_\w+)\] =\s*\{.*?\.description = COMPOUND_STRING\((.*?)\),', s, re.S):
        text = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2)))
        for ln in re.split(r'\\n|\\l|\\p', text):
            yield m.group(1), ln


if __name__ == '__main__':
    bad = [(it, ln, width(ln)) for it, ln in lines() if width(ln) > LIMIT]
    for it, ln, w in bad:
        print('%-28s %3d px  %s' % (it, w, ln))
    print(len(bad), 'line(s) over', LIMIT, 'px')
