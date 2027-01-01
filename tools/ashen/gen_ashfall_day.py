#!/usr/bin/env python3
"""Ashen Requiem: THE ASHFALL VIGIL (1 Jan 2027; re-runnable).

Once a year, on the real 12 March (03/12: the clocks stopped at 03:12), the city keeps the night of the ASHFALL:
- memorial candles burn by the SALTGATE fountain, the OLD QUARTER forecourt, the LANTERNROW crater and OLD CINDERHALL's
  plaques (OBJ_EVENT_GFX_ASHEN_CANDLE objects, hidden by a per-map FLAG_TEMP set on transition unless it's the day);
- CANDLE-WARDEN MARTA stands by the SALTGATE fountain and gives a SACRED ASH once a year;
- the PRESS NEWSBOYS cry the memorial edition instead of the swarm report (data/scripts/ashen_news.inc);
- twelve townsfolk say a word for the day first.
The date check is src/ashen_ashfall_day.c (special AshenAshfallDay; the cartridge clock's date, not the save's clock).
Scripts between `@ >>> ashfall` / `@ <<< ashfall`; townsfolk hooks are two lines tagged `@ ashfall` after their label.
Run check_text.py after it. Harness: poke gAshenAshfallForce 1 to make any day the day.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'ashfall'
CANDLE = 'OBJ_EVENT_GFX_ASHEN_CANDLE'

CANDLES = {
    'SaltgateDocks': [(23, 23), (26, 23), (23, 25), (26, 25)],
    'OldQuarter':    [(13, 9), (14, 9), (22, 9), (23, 9)],
    'Lanternrow':    [(32, 14), (37, 14), (33, 12), (35, 12)],
    'OldCinderhall': [(14, 8), (17, 8), (14, 9), (17, 9)],
}
WARDEN_MAP, WARDEN_AT, WARDEN_GFX = 'SaltgateDocks', (24, 27), 'OBJ_EVENT_GFX_OLD_WOMAN'

# map, NPC name as in the script labels (<Map>_EventScript_<Name>), the day's line
FOLK = [
    ('SaltgateDocks', 'Dockworker', 'DOCKWORKER: Every ship in the harbour sounds its horn at 03:12 tonight. One long blast. You can hear it all the way up the rail bridge.'),
    ('Rustline', 'OldWoman', 'OLD WOMAN: The shuttle whistle used to blow at midnight. Tonight we stand on the platform at 03:12 and nobody says a word.'),
    ('Gardenshade', 'Gardener', 'GARDENER: We plant something every year today. Something has to come up out of all that ash.'),
    ('TheKiln', 'OldMan', 'OLD MAN: The foundry\'s dark tonight. Nobody works the night shift on ASHFALL night. Not since.'),
    ('Lanternrow', 'LanternSeller', 'LANTERN SELLER: Sold out by noon, same as every year. Everyone puts a lantern in the window on ASHFALL night.'),
    ('Brineworks', 'OldHand', 'OLD HAND: The plant stops its pumps for a minute tonight. Every year. The quiet is louder than the noise ever was.'),
    ('OldQuarter', 'Tf2Bellringer', 'BELL-RINGER: It\'s today. I\'ll ring them at 03:12 tonight, same as every year. Stand in the street with us, if you\'re up.'),
    ('OldQuarter', 'Nun', 'SISTER: Four hundred and twelve candles in the forecourt tonight, one for every name. Nobody has to say why they came.'),
    ('HollowRoad', 'Mourner', 'MOURNER: It\'s today. The night of the ASHFALL. I\'ll walk on to the OLD QUARTER and light my candle.'),
    ('Skyway', 'Boy', 'BOY: Mom says I was a baby that night. We tie a white rag to the pylon every year, so the ones who didn\'t come home can find it.'),
    ('HalcyonSpire', 'OldCoupleM', 'We come up from the KILN for this every year. HALCYON never marked the day. So we do.'),
    ('TheCore', 'Survivor', 'SURVIVOR: I come up here on the day. I read the names until the sun comes up.'),
]


def free_temp_flag(m):
    used = set()
    for p in ('data/maps/%s/map.json' % m, 'data/maps/%s/scripts.inc' % m):
        s = open(p).read()
        s = re.sub(r'@ >>> ashfall.*?@ <<< ashfall\n?', '', s, flags=re.S)
        if p.endswith('.json'):
            j = json.loads(s)
            s = json.dumps([o for o in j['object_events'] if not o.get('local_id', '').startswith('LOCALID_ASHFALL_')])
        used |= {int(x, 16) for x in re.findall(r'FLAG_TEMP_([0-9A-F]+)\b', s)}
    for f in list(range(0x11, 0x20)):
        if f not in used:
            return 'FLAG_TEMP_%X' % f
    raise SystemExit('no free FLAG_TEMP on ' + m)


def up(m):
    return re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def entry_label(m, name, s):
    """the NPC's entry script: the label whose body leads to <name>_Burn / <name>Burn, or the plain label"""
    base = '%s_EventScript_%s' % (m, name)
    for child in (base + '_Burn', base + 'Burn', base + '_Burn2'):
        for mm in re.finditer(r'^(\w+)::\n((?:\t[^\n]*\n)+)', s, re.M):
            if mm.group(1) != child and re.search(r'\b%s\b' % re.escape(child), mm.group(2)):
                return mm.group(1)
    if re.search(r'^%s::\n' % re.escape(base), s, re.M):
        return base
    raise SystemExit('no script for %s %s' % (m, name))


def main():
    blocks = {}
    flags = {m: free_temp_flag(m) for m in set(CANDLES) | {WARDEN_MAP}}
    # ---- candles ----
    for m, cells in CANDLES.items():
        j = json.load(open('data/maps/%s/map.json' % m))
        j['object_events'] = [o for o in j['object_events'] if not o.get('local_id', '').startswith('LOCALID_ASHFALL_CANDLE_')]
        L, beh = gl.cr.layout(j['layout'])
        for i, (x, y) in enumerate(cells):
            col, z = L.get(x, y)[1], L.get(x, y)[2]
            assert col == 0, (m, x, y, 'is not walkable')
            assert not any(o['x'] == x and o['y'] == y for o in j['object_events']), (m, x, y, 'has someone on it')
            j['object_events'].append({'local_id': 'LOCALID_ASHFALL_CANDLE_%s_%d' % (up(m), i + 1), 'graphics_id': CANDLE,
                'x': x, 'y': y, 'elevation': z if z not in (0, 15) else 3, 'movement_type': 'MOVEMENT_TYPE_NONE',
                'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
                'trainer_sight_or_berry_tree_id': '0', 'script': 'EventScript_AshenAshfallCandle', 'flag': flags[m]})
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        gl.cr._maps.pop(m, None)
    # ---- the candle-warden ----
    W, P, T = 'LOCALID_ASHFALL_WARDEN', '%s_EventScript_AshfallWarden' % WARDEN_MAP, '%s_Text_AshfallWarden' % WARDEN_MAP
    j = json.load(open('data/maps/%s/map.json' % WARDEN_MAP))
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != W]
    x, y = WARDEN_AT
    assert gl.cr.layout(j['layout'])[0].get(x, y)[1] == 0 and not any(o['x'] == x and o['y'] == y for o in j['object_events'])
    j['object_events'].append({'local_id': W, 'graphics_id': WARDEN_GFX, 'x': x, 'y': y, 'elevation': 3,
        'movement_type': 'MOVEMENT_TYPE_FACE_UP', 'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
        'trainer_sight_or_berry_tree_id': '0', 'script': P, 'flag': flags[WARDEN_MAP]})
    open('data/maps/%s/map.json' % WARDEN_MAP, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gl.cr._maps.pop(WARDEN_MAP, None)
    b = P + '::\n\tlock\n\tfaceplayer\n\tspecial AshenAshfallGiftDue\n\tgoto_if_eq VAR_RESULT, FALSE, %sGiven\n' % P
    b += '\tmsgbox %s, MSGBOX_DEFAULT\n\tgiveitem ITEM_SACRED_ASH\n\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n' % (T, P)
    b += '\tspecial AshenAshfallGiftMark\n\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Given::\n\tmsgbox %sGiven, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Full::\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T, ['CANDLE-WARDEN MARTA: You came down to the fountain. Good. Nobody should keep this night alone.',
                  'I light the candles every year: here, at the OLD QUARTER, by the crater in LANTERNROW, and up in OLD CINDERHALL once they let us back in.',
                  'Four hundred and twelve names. I knew nine of them. Take this, for the POKeMON who walked out of the ash with us.'])
    b += text(T + 'After', ['MARTA: SACRED ASH. They say it came from a bird that flies over burned places and brings them back.',
                            'Come again next year, if you\'re passing. I\'ll be here.'])
    b += text(T + 'Given', ['MARTA: The candles burn till morning. Go and see the others, if you can. Stand a minute at each.'])
    b += text(T + 'Full', ['MARTA: Your bag\'s too full to carry it. Make a little room and come back tonight.'])
    blocks.setdefault(WARDEN_MAP, '')
    blocks[WARDEN_MAP] += b
    # ---- transitions: candles (and the warden) show only on the day ----
    for m in sorted(flags):
        f = flags[m]
        b = '%s_OnTransitionAshfall::\n\tsetflag %s\n\tspecial AshenAshfallDay\n' % (m, f)
        b += '\tgoto_if_eq VAR_RESULT, FALSE, %s_OnTransitionAshfallEnd\n\tclearflag %s\n' % (m, f)
        b += '%s_OnTransitionAshfallEnd::\n\treturn\n\n' % m
        blocks.setdefault(m, '')
        blocks[m] = b + blocks[m]
        gs.add_transition(m, '%s_OnTransitionAshfall' % m)
    # ---- townsfolk: a word for the day ----
    for m, name, line in FOLK:
        p = 'data/maps/%s/scripts.inc' % m
        s = open(p).read()
        s = re.sub(r'\n\t[^\n]*@ ashfall(?=\n)', '', s)
        lab = entry_label(m, name, s)
        A = '%s_EventScript_%sAshfall' % (m, name)
        s = s.replace(lab + '::\n', lab + '::\n\tspecial AshenAshfallDay @ ashfall\n\tgoto_if_eq VAR_RESULT, TRUE, %s @ ashfall\n' % A, 1)
        open(p, 'w').write(s)
        b = A + '::\n\tmsgbox %s_Text_%sAshfall, MSGBOX_NPC\n\tend\n\n' % (m, name)
        b += text('%s_Text_%sAshfall' % (m, name), [line])
        blocks.setdefault(m, '')
        blocks[m] += b
    for m, b in blocks.items():
        gs.put_block(m, b)
    # ---- shared: the candle, and the newsboys' memorial edition ----
    sh = '@ Ashen Requiem: THE ASHFALL VIGIL (tools/ashen/gen_ashfall_day.py)\n\n'
    sh += 'EventScript_AshenAshfallCandle::\n\tmsgbox AshenAshfall_Text_Candle, MSGBOX_SIGN\n\tend\n\n'
    sh += text('AshenAshfall_Text_Candle', [BLUE + 'A candle in a jar, burning steadily. A card under it reads: FOR THE FOUR HUNDRED AND TWELVE.'])
    sh += 'AshenNews_Ashfall::\n\tmsgbox AshenNews_Text_Ashfall, MSGBOX_DEFAULT\n\tgoto AshenNews_Code\n\n'
    sh += text('AshenNews_Text_Ashfall', ['MEMORIAL EDITION! The LANTERN PRESS prints every name today, all four hundred and twelve, front to back!',
                                          'No price on it. Just take one and read it. That\'s all the PRESS asks.'])
    open('data/scripts/ashen_ashfall_day.inc', 'w').write(sh)
    es = open('data/event_scripts.s').read()
    if 'ashen_ashfall_day.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_news.inc"\n',
                        '\t.include "data/scripts/ashen_news.inc"\n\t.include "data/scripts/ashen_ashfall_day.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    n = open('data/scripts/ashen_news.inc').read()
    hook = '\tspecial AshenAshfallDay\n\tgoto_if_eq VAR_RESULT, TRUE, AshenNews_Ashfall\n'
    if hook not in n:
        n = n.replace('EventScript_AshenNewsboy::\n\tlock\n\tfaceplayer\n', 'EventScript_AshenNewsboy::\n\tlock\n\tfaceplayer\n' + hook, 1)
        assert hook in n
        open('data/scripts/ashen_news.inc', 'w').write(n)
    print('ashfall vigil written; flags', flags)


if __name__ == '__main__':
    main()
