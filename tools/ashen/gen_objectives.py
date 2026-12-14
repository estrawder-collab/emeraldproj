#!/usr/bin/env python3
"""Ashen Requiem: CURRENT OBJECTIVE (round 21; re-runnable). The start menu's field notes get a second box at the bottom
left that says where the story goes next (by VAR_ASHEN_STORY; after the Requiem, the first postgame boss still standing,
then the side stories). Writes src/data/ashen_objectives.h; each line is wrapped to 148 px of FONT_NARROW (the box is 19
tiles wide), two lines at most. Read by ShowAshenObjectiveWindow (start_menu.c)."""
import re

STORY = [
    'Step off the ferry at SALTGATE DOCKS.',
    'Meet ILSE at the end of the SALTGATE pier.',
    'Go home to your flat in SALTGATE.',
    'Beat DEX HARROW in SALTGATE\'s gym.',
    'Go north over the OLD RAIL BRIDGE to RUSTLINE.',
    'Search the wrecked CORE SHUTTLE car in RUSTLINE.',
    'Beat NADIA in RUSTLINE\'s gym.',
    'Meet WREN at RUSTLINE\'s west checkpoint.',
    'Follow the WITHERED WALK west to GARDENSHADE.',
    'Beat FERN in GARDENSHADE\'s gym.',
    'Pick up the soil report at OKONKWO\'s lab in GARDENSHADE.',
    'Go back to RUSTLINE\'s north gate.',
    'Cross the GLASSFIELDS to THE KILN.',
    'Find VOSS in the FURNACE TUNNELS.',
    'Beat BRAM in THE KILN\'s foundry.',
    'Take the OLD HIGHWAY north to LANTERNROW.',
    'Bring the burn manifest to the LANTERN PRESS.',
    'Beat VESPER in LANTERNROW\'s gym.',
    'Stay for VESPER\'s reading.',
    'Talk to VESPER.',
    'Take FLOODGATE ROAD west to the BRINEWORKS.',
    'Climb the PURIFICATION TOWER.',
    'Beat JUNO and TAL in the BRINEWORKS gym.',
    'Take HOLLOW ROAD south to the OLD QUARTER.',
    'Go down into the CATACOMBS under the ossuary.',
    'Beat OSRIC in the OLD QUARTER cathedral.',
    'Take PYLON WALK east to the SKYWAY.',
    'Board the Director\'s car at the SKYWAY station.',
    'Find out who pulled you from the wreck.',
    'Beat SKYE aboard the parked express.',
    'Take SPIRE ROAD east to HALCYON SPIRE.',
    'Get into the SPIRE\'s lobby while WREN draws the guard.',
    'Climb the SPIRE to the Director\'s office.',
    'Go up to the SPIRE\'s roof garden.',
    'Ride the CORE LIFT from the SPIRE district.',
    'Go down into THE CORE and find ILSE.',
    'Take THE CORE\'s south path to the LEAGUE.',
    'Find WREN outside the SPIRE clinic.',
    'Go to THE CORE. MAELIS is waiting.',
]
# postgame: the six the Lantern Press editor counts, in his order
POST = [
    ('FLAG_ASHEN_REACH_CALLOWAY_BEATEN', 'CALLOWAY fled to NORTH REACH, past the BRINEWORKS.'),
    ('FLAG_ASHEN_MIRE_BOSS_BEATEN', 'Go through GARDENSHADE\'s tunnel to MIREWOOD.'),
    ('FLAG_ASHEN_CINDER_BOSS_BEATEN', 'Walk north from the SPIRE into OLD CINDERHALL.'),
    ('FLAG_ASHEN_RELAY_BOSS_BEATEN', 'The SPIRE harbor door leads into the HALCYON RELAY.'),
    ('FLAG_ASHEN_BEAT_MERIDIAN_AUREL', 'Climb THE MERIDIAN behind the MUSEUM to AUREL.'),
    ('FLAG_ASHEN_UNDERTOW_BOSS_BEATEN', 'Raft to the sea cave east of the SPIRE: THE UNDERTOW.'),
]
FINALE = 'All six faced. Go to the LANTERN PRESS.'
DONE = 'The city is yours. Side stories wait in the FIELD JOURNAL.'
LIMIT = 148


def narrow():
    s = open('src/fonts.c').read()
    m = re.search(r'gFontNarrowLatinGlyphWidths\[\] = \{(.*?)\};', s, re.S)
    return [int(v) for v in re.findall(r'\d+', m.group(1))]


def charmap():
    cm = {}
    for line in open('charmap.txt', encoding='utf-8'):
        m = re.match(r"'(.+)'\s*=\s*([0-9A-Fa-f]{2})\s*$", line.strip())
        if m and m.group(1) not in cm:
            cm[m.group(1)] = int(m.group(2), 16)
    return cm


W, CM = narrow(), charmap()


def width(t):
    return sum(W[CM[c]] if c in CM and CM[c] < len(W) else 6 for c in t)


def wrap(t):
    lines, cur = [], ''
    for w in t.split(' '):
        nxt = (cur + ' ' + w) if cur else w
        if width(nxt) > LIMIT:
            lines.append(cur); cur = w
        else:
            cur = nxt
    lines.append(cur)
    assert len(lines) <= 2, (t, lines)
    return '\\n'.join(lines)


def main():
    out = ['// Ashen Requiem: the current objective (tools/ashen/gen_objectives.py). Story steps by VAR_ASHEN_STORY,',
           '// then the six postgame bosses (flag, text), then the finale and the closing line.',
           'static const u8 *const sAshenObjectives[] = {']
    for i, t in enumerate(STORY):
        out.append('    [%d] = COMPOUND_STRING("%s"),' % (i, wrap(t)))
    out.append('};')
    out.append('static const struct { u16 flag; const u8 *text; } sAshenPostObjectives[] = {')
    for f, t in POST:
        out.append('    {%s, COMPOUND_STRING("%s")},' % (f, wrap(t)))
    out.append('};')
    out.append('static const u8 sAshenObjectiveFinale[] = _("%s");' % wrap(FINALE))
    out.append('static const u8 sAshenObjectiveDone[] = _("%s");' % wrap(DONE))
    open('src/data/ashen_objectives.h', 'w').write('\n'.join(out) + '\n')
    print(len(STORY), 'objectives written')


if __name__ == '__main__':
    main()
