"""Small shared helpers for the Ashen Requiem generators (text wrapping, flag slots, map files)."""
import json, re

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'


def rd(p): return open(p).read()
def wj(p, d): open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')


def wrap(text, width=33):
    """Script text -> the body of a .string list. '|' starts a new box (\\p); straight double quotes become curly ones;
    {STR_VAR_n}/{PLAYER} count as 7 characters, other {...} codes as none."""
    parts = text.split('"')
    text = ''.join(p + ('“' if i % 2 == 0 else '”') if i < len(parts) - 1 else p for i, p in enumerate(parts))
    out, paras = [], text.split('|')
    for pi, para in enumerate(paras):
        lines, cur = [], ''
        for w in para.split(' '):
            plain = re.sub(r'\{[^}]*\}', 'XXXXXXX' if (w.startswith('{STR') or w.startswith('{PLAYER')) else '', w)
            if cur and len(re.sub(r'\{[^}]*\}', '', cur)) + 1 + len(plain) > width:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        for li, l in enumerate(lines):
            end = ('\\p' if pi < len(paras) - 1 else '$') if li == len(lines) - 1 else ('\\n' if li == 0 else '\\l')
            out.append('\t.string "%s%s"\n' % (l, end))
    return ''.join(out)


def textblock(label, text):
    return '%s:\n%s\n' % (label, wrap(text))


def claim_flags(names, comment):
    """Give each name the system-range slot listed with it ({name: 0x8xx}); idempotent."""
    fh = rd('include/constants/flags.h')
    for name, v in names.items():
        fh = re.sub(r'#define FLAG_UNUSED_0x%X\s+\(SYSTEM_FLAGS \+ 0x%X\) // Unused Flag' % (v, v - 0x860),
                    '#define %s (SYSTEM_FLAGS + 0x%X) // Ashen Requiem: %s' % (name, v - 0x860, comment), fh)
    open('include/constants/flags.h', 'w').write(fh)
    fh = rd('include/constants/flags.h')
    for name in names: assert name in fh, name


def replace_block(path, tag, body):
    """Put body between `@ >>> tag` / `@ <<< tag` at the end of a scripts.inc (replacing an older block)."""
    s = rd(path)
    s = re.sub(r'\n?@ >>> %s[^\n]*\n.*?@ <<< %s\n' % (re.escape(tag), re.escape(tag)), '\n', s, flags=re.S)
    s = s.rstrip('\n') + '\n\n@ >>> %s\n%s@ <<< %s\n' % (tag, body, tag)
    open(path, 'w').write(s)
