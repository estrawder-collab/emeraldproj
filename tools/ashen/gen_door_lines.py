"""gen_door_lines.py: every locked/boarded door in a town says something of its own (they all shared one line per town).
Run from repo root, AFTER the town generators (gen_brineworks, gen_oldquarter, gen_halcyonspire, gen_skyway, gen_saltgate,
...), which write the shared LockedDoor/BoardedDoor sign scripts. Re-runnable: points each door's sign at
<Map>_EventScript_DoorLine<N> and rewrites the scripts/texts between `@ >>> door lines` / `@ <<< door lines`.
Text: pages split on '|', wrapped at 33 characters; narration is blue, as the house style says.
"""
import json, re

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
DOORS = {
    'Brineworks': {
        (13, 20): 'A chalk tally on the door counts the days since the taps ran clean.|It stops at 212.',
        (25, 27): 'A paper sign: NIGHT SCHOOL MOVED TO THE PUMP SHED. BRING YOUR OWN CANDLE.',
        (34, 10): 'TIDE RATS is sprayed across the boards. Someone painted PIPE KINGS over it.|Then someone gave up.',
        (11, 27): 'Locked. Through the letterbox, a radio crackles with the LANTERN PRESS night broadcast.',
        (35, 19): 'Locked. A row of buckets waits on the step, each one labelled with a family name.',
        (11, 42): 'A HALCYON notice: CONDEMNED. UNSAFE WATER SUPPLY.|The family\'s washing still hangs in the window.',
        (24, 38): 'The door is locked. Somebody inside is filling buckets.',
    },
    'OldQuarter': {
        (23, 21): 'The door is locked. Candles burn in every window.',
        (29, 21): 'The door is scorched black. Dried lilies hang from the handle, and a name is scratched into the wood.',
    },
    'HalcyonSpire': {
        (40, 6): 'HALCYON REDEVELOPMENT OFFICE. By appointment only.|A keycard reader blinks red.',
        (41, 12): 'A brass plate: RESIDENCE, HALCYON SENIOR STAFF.|Nobody answers. The lawn is perfect.',
        (20, 24): 'HOTEL ASCENT. Fully booked for the investors\' summit.',
        # (31, 23) the GILDED CLUB: gen_postgame_circuit.py owns its sign (the ASHEN CIRCUIT from story 39)
        (37, 23): 'Locked. A HALCYON welcome basket sits on the step, still in its wrapping.',
        (55, 15): 'A beach house, shuttered for the season. The shutters look like they have never been opened.',
        (12, 32): 'HARBOR UTILITIES. MAINTENANCE ACCESS.|The lock is new. Something hums behind the door.',
    },
    'Skyway': {
        (29, 4): 'The pylon home is wired shut. A note on the door: GONE TO MY SISTER\'S IN LANTERNROW. FEED THE BIRDS.',
        (36, 3): 'Wired shut. Scratched into the frame: THE CARS STILL RUN IN MY DREAMS.',
    },
    'Gardenshade': {
        (4, 17): 'The door is boarded shut. A HALCYON notice reads: PROPERTY ACQUIRED.',
        (23, 19): 'Boarded shut. Seed packets are still pinned to the door: sunflowers, beans, squash.|Nothing grew.',
    },
    'Glassfields': {
        (30, 106): 'The door is boarded shut. Ash has drifted against it.',
        (29, 18): 'Boarded shut. A survey stake is driven into the step, flagged in HALCYON orange.',
    },
    'SaltgateDocks': {
        (12, 19): 'The door is boarded shut. Ash has piled against it.',
        (13, 25): 'Boarded shut. Faded paint over the lintel: NET MENDING, ASK INSIDE.',
    },
}


def wrap(text, width=33):
    pages = []
    for page in text.split('|'):
        lines, cur = [], ''
        for w in page.split():
            if cur and len(cur) + 1 + len(w) > width:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w).strip()
        lines.append(cur)
        pages.append(lines)
    out = []
    for pi, lines in enumerate(pages):
        for li, l in enumerate(lines):
            last = pi == len(pages) - 1 and li == len(lines) - 1
            end = '$' if last else ('\\p' if li == len(lines) - 1 else ('\\n' if li == 0 else '\\l'))
            out.append('\t.string "%s%s%s"' % (BLUE if pi == 0 and li == 0 else '', l, end))
    return out


for m, doors in DOORS.items():
    p = 'data/maps/%s/map.json' % m
    d = json.load(open(p))
    names = {}
    for i, pos in enumerate(sorted(doors, key=lambda q: (q[1], q[0]))):
        names[pos] = '%s_EventScript_DoorLine%d' % (m, i + 1)
    seen = set()
    for b in d['bg_events']:
        if b['type'] == 'sign' and (b['x'], b['y']) in doors:
            b['script'] = names[(b['x'], b['y'])]
            seen.add((b['x'], b['y']))
    missing = set(doors) - seen
    assert not missing, (m, missing)
    open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

    block = ['@ >>> door lines (tools/ashen/gen_door_lines.py)']
    for pos, name in sorted(names.items(), key=lambda kv: kv[1]):
        t = name.replace('_EventScript_', '_Text_')
        block += ['%s::' % name, '\tmsgbox %s, MSGBOX_SIGN' % t, '\tend', '']
    for pos, name in sorted(names.items(), key=lambda kv: kv[1]):
        t = name.replace('_EventScript_', '_Text_')
        block += ['%s:' % t] + wrap(doors[pos]) + ['']
    block.append('@ <<< door lines')
    sp = 'data/maps/%s/scripts.inc' % m
    s = open(sp).read()
    s = re.sub(r'\n?@ >>> door lines.*?@ <<< door lines\n?', '\n', s, flags=re.S)
    s = s.rstrip('\n') + '\n\n' + '\n'.join(block) + '\n'
    open(sp, 'w').write(s)
    print(m, len(doors), 'doors')
