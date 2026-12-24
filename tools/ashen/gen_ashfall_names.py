#!/usr/bin/env python3
"""Ashen Requiem: the night the CORE went up is THE ASHFALL (Dec 2026).

03:12 is the TIME the safety override engaged; it used to stand in for the day too ("the night of 03:12", "since 03:12").
Now the day has a name: townsfolk say the ASHFALL, HALCYON's people and papers say the INCIDENT, the COVENANT says the
KINDLING. 03:12 stays wherever it means the time (the control log, the bells rung at 03:12, clocks stopped at 03:12).

Re-runnable (every rule is a no-op once applied). It edits
  * every labelled .string block of data/maps/*/scripts.inc and data/scripts/*.inc (changed blocks are rewrapped on the
    message box with check_text.rewrap),
  * the same text in the generators under tools/ashen/ (so a generator re-run keeps the new words),
  * the POKeDEX notes (then run gen_dex_entries.py) and the FIELD JOURNAL's item description.
  python3 tools/ashen/gen_ashfall_names.py [--dry]
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_text as ct

A, I, K = 'the ASHFALL', 'the INCIDENT', 'the KINDLING'

# 03:12 as a day -> the ASHFALL (time uses are "at 03:12" / a bare 03:12 and are left alone)
GENERIC = [
    (r'\b([Tt])he night of 03:12', r'\1he night of ' + A),
    (r'\b([Ss]ince|[Bb]efore|[Aa]fter|outran) 03:12', r'\1 ' + A),
    (r"\bwhat they called 03:12", 'what they called ' + A),
    (r'\b(week|day|evening|morning|month|winter) (before|after|of) 03:12', r'\1 \2 ' + A),
    (r'\b(fires|heat|smoke|shockwave|Survivors|survivors) of 03:12', r'\1 of ' + A),
    (r'\bknew 03:12 was', 'knew %s was' % A),
]

# label -> [(old, new)] on the block's text with line breaks read as spaces
LABELS = {
    # HALCYON's word
    'HalcyonBreakwater_Text_QuentIntro': [('The night of %s I was told to put' % A, 'The night of %s I was told to put' % I),
                                          ('The night of 03:12 I was told to put', 'The night of %s I was told to put' % I)],
    'OldRailBridge_Text_AdvocateIntro': [("HALCYON's report on 03:12 says “an unforeseeable fire.”",
                                          "HALCYON's report calls the ASHFALL “the INCIDENT.” “An unforeseeable "
                                          "fire,” it says.")],
    'ThaneResidence_Text_HollisIntro': [('the morning of the accident', 'the morning of ' + I)],
    'TheCore_Text_IlseConfession': [('The night of the CORE, AUREL', 'The night of the ASHFALL, AUREL'),
                                    ("He said there'd been an accident.", "He said there'd been an INCIDENT.")],
    # the COVENANT's word
    'Lanternrow_Text_HeraldPreaches': [('...and when the last lantern burns out, the fire',
                                        '...the KINDLING was only the first spark. When the last lantern burns out, '
                                        'the fire')],
    'PurificationTower_3F_Text_MaelisToPlayer': [('VESPER showed you the night. I can show',
                                                  'VESPER showed you the night we call the KINDLING. I can show')],
    'Catacombs_B2F_Text_MaelisWelcome': [('VESPER showed you the night. Now', 'VESPER showed you the KINDLING. Now')],
    'Relay_Inside_Text_KindleIntro': [('The fire took the city.', 'The KINDLING took the city.')],
    'OldCinderhall_Text_EmbryIntro': [("I kept this town's fire for eight years,",
                                       "I have kept this town's fire since the KINDLING,")],
    # other names the text used for that night
    'HalcyonSpire_Museum_Text_Survivor': [('the night of the CORE', 'the night of ' + A)],
    'HalcyonSpire_Roof_Text_MaraPost': [('since the night of the CORE', 'since the night of ' + A)],
    'HollowRoad_Text_Mourner': [('on the night of the CORE', 'on the night of ' + A)],
    'Lanternrow_Text_LanternSeller': [('on the night of the CORE', 'on the night of ' + A)],
    'Lanternrow_Press_Text_EditorReads': [('since the night of the CORE itself', 'since %s itself' % A)],
    'Skyway_Text_LookoutAfter': [('since the night of the CORE', 'since the night of ' + A)],
    'Skyway_Clinic_Text_OldPilot': [('The night of the CORE,', 'The night of the ASHFALL,')],
    'Skyway_Hangar_Text_SkyeStory': [('The night of the CORE,', 'The night of the ASHFALL,')],
    'Lanternrow_Gym_Text_VesperAfterReading': [('That was eight years ago, the night the CORE died.',
                                                'That was eight years ago: the ASHFALL, the night the CORE died.')],
    'Glassfields_Text_HeidiIntro': [('since the fire turned', 'since %s turned' % A)],
    'Lanternrow_Gym_Text_CliffordIntro': [('since before the fire', 'since before ' + A)],
    'OldQuarter_Text_BarterVancePitch': [('reliquary since the fire.', 'reliquary since %s.' % A)],
    'SaltgateDocks_Text_Band0Before': [('the winter after the fire', 'the winter after ' + A)],
    'SaltgateDocks_PlayerFlat_Text_TownMap': [('CINDERHALL, before the burn.', 'CINDERHALL, before %s.' % A)],
    'AshenJournal_Text_Ch3N3': [('six months before the disaster.', 'six months before %s.' % A)],
}

# text in the generators that isn't one of the generic patterns (phrases may sit on one source line only)
TOOL_PAIRS = [(o, n) for v in LABELS.values() for o, n in v] + [
]

# dex notes (one sentence each, wrapped by gen_dex_entries.py)
DEX_PAIRS = [
    ('After the burn, SHROODLE', 'After the ASHFALL, SHROODLE'),
    ('stayed after the fire.', 'stayed after the ASHFALL.'),
    ('left the plains after the fire.', 'left the plains after the ASHFALL.'),
    ('for a week after the fire,', 'for a week after the ASHFALL,'),
    ('the city before the fire.', 'the city before the ASHFALL.'),
    ('before the disaster, filtering', 'before the ASHFALL, filtering'),
]


def wrap33(text):
    """the house wrap (ashenlib.wrap): 33 characters a line, {PLAYER}/{STR_VAR_n} = 7, other {...} codes none, \\p kept;
    also never wider than the box in pixels"""
    body = text[:-1] if text.endswith('$') else text
    out = []
    for page in body.split('\\p'):
        words = re.findall(r'(?:\{[^}]*\}|[^ {])+', re.sub(r'\\[nl]', ' ', page))
        lines, cur = [], ''
        n = lambda t: len(re.sub(r'\{(PLAYER|RIVAL|STR_VAR_\d)\}', 'XXXXXXX', re.sub(r'\{(?!PLAYER|RIVAL|STR_VAR)[^}]*\}', '', t)))
        for w in words:
            t = (cur + ' ' + w) if cur else w
            if cur and (n(t) > 33 or ct.width(t) > ct.BOX - 4): lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        out.append(''.join(l + ('' if k == len(lines) - 1 else ('\\n' if k == 0 else '\\l')) for k, l in enumerate(lines)))
    return '\\p'.join(out) + ('$' if text.endswith('$') else '')


def flat(pieces):
    return ''.join(pieces)


def edit_text(label, text):
    body = re.sub(r'\\[nl]', ' ', text).replace('\\p', '\x02')     # \x02 = page break while matching
    new = body
    if '03:12' in new:
        for pat, rep in GENERIC:
            new = re.sub(pat, rep, new)
    for old, rep in LABELS.get(label, []):
        if old in new:
            new = new.replace(old, rep)
    return None if new == body else new.replace('\x02', '\\p')


def do_scripts(dry, only=None):
    changed = []
    for f in sorted(glob.glob('data/maps/*/scripts.inc')) + sorted(glob.glob('data/scripts/*.inc')):
        bl = ct.blocks(f)
        todo = []
        for b in bl:
            label, first, pieces, term, nums = b
            new = flat(pieces) if only is not None and label in only else edit_text(label, flat(pieces))
            if new is not None and term:
                todo.append((b, wrap33(new)))
                changed.append((f, label))
        if todo and not dry:
            src = open(f, encoding='utf-8').read().split('\n')
            for (label, first, pieces, term, nums), new in sorted(todo, key=lambda t: -t[0][1]):
                segs = [s for s in re.findall(r'.*?(?:\\n|\\l|\\p|\$|$)', new) if s]
                lead = re.match(r'^(\s*)', src[nums[0] - 1]).group(1)
                src[nums[0] - 1:nums[-1]] = ['%s.string "%s"' % (lead, s) for s in segs]
            open(f, 'w', encoding='utf-8').write('\n'.join(src))
    seen = {l for _, l in changed}
    missing = [l for l in LABELS if l not in seen]
    return changed, missing


def do_tools(dry):
    out = []
    for f in sorted(glob.glob('tools/ashen/*.py')):
        if f.endswith('gen_ashfall_names.py'): continue
        s = open(f, encoding='utf-8').read()
        n = s
        for pat, rep in GENERIC:
            n = re.sub(pat, rep, n)
        for old, rep in TOOL_PAIRS + DEX_PAIRS:
            n = n.replace(old, rep)
        if n != s:
            out.append(f)
            if not dry: open(f, 'w', encoding='utf-8').write(n)
    return out


def do_item(dry):
    f = 'src/data/items.h'
    s = open(f, encoding='utf-8').read()
    n = s.replace('"found about 03:12,\\n"\n            "kept in one place."', '"learned about the\\n"\n            "ASHFALL, kept here."')
    if n != s and not dry: open(f, 'w', encoding='utf-8').write(n)
    return n != s


def main():
    dry = '--dry' in sys.argv
    changed, missing = do_scripts(dry)
    for f, l in changed: print('script ', f, l)
    for l in missing: print('NOT FOUND (already done?)', l)
    for f in do_tools(dry): print('tool   ', f)
    print('item   ', do_item(dry))


if __name__ == '__main__':
    main()
