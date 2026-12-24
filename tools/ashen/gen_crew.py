#!/usr/bin/env python3
"""Ashen Requiem: THE NIGHT CREW, a mid-game side quest (round 32; re-runnable; run after gen_halls.py and
gen_districts.py, then gen_journal.py for the LEDGER line).

Your dad was on the CORE's night maintenance crew. HALCYON's roster for the night of the ASHFALL says the night crew was
"not on site". FOREMAN BECK (RAILMEN'S HALL, Rustline East Yard) signed your dad's timesheet every night for nine
years and kept the real roster. From story 6 (you have your dad's ID) he asks you to find the other six and get their
signatures; they drink where they always drank, in the town halls:
  0 PERCY  gantry rigger    DOCKERS' HALL (Saltgate)        1 DOT     welder          THE BATHHOUSE (the Kiln)
  2 SAMSON pump man         THE LAST LANTERN (Lanternrow)   3 LUZ     electrician     THE PUMP SHED (Brineworks)
  4 OLLIE  night cook       THE VIGIL HOUSE (Old Quarter)   5 RENATA  crane operator  PYLON 9 LODGE (Skyway)
Each tells you something about your dad and signs. BECK pays per signature (Rare Candy x2, PP Up x2, Ability Capsule,
Rare Candy x3, Bottle Cap, Big Nugget); with all six he writes your dad's name in as the seventh and gives you the crew's
GURDURR (lv 30), which worked the gantry with him.
State: VAR_ASHEN_CREW (0x4063, aliases vanilla VAR_ROUTE104_STATE, only Route 104's own scripts use it): bits 0-5 signed,
8-13 paid, 14 done, 15 started, through the generic AshenBitTest / AshenBitSet / AshenBitCount specials.
Scripts in data/scripts/ashen_crew.inc; the people are objects in the halls' map.json (gen_halls keeps them).
"""
import json, os, re, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapedit as me
import gen_halls as gh

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
VAR = 'VAR_ASHEN_CREW'
CREW = [
    (0, 'SaltgateDocks_Hall', 'OBJ_EVENT_GFX_MAN_4', 'PERCY', 'the DOCKERS\' HALL in SALTGATE',
     'I rigged the gantry on the CORE night shift. Now I mend nets. Same knots.',
     ['BECK\'s roster? ...Your dad was on my gantry.', 'He tied the worst knots on the crew and laughed about it every single time.',
      'Give it here. I\'ll sign. In ink.']),
    (1, 'TheKiln_Hall', 'OBJ_EVENT_GFX_WOMAN_5', 'DOT', 'THE BATHHOUSE in THE KILN',
     'I welded the cooling lines. Every seam I ever made held. That\'s not why it went.',
     ['He brought me a flask every winter night. Said welders forget to drink. He wasn\'t wrong.',
      'Pen. Now.']),
    (2, 'Lanternrow_Hall', 'OBJ_EVENT_GFX_FAT_MAN', 'SAMSON', 'THE LAST LANTERN in LANTERNROW',
     'Night shift on the pumps, eleven years. I still wake at 02:00 for the pressure check.',
     ['At 02:51 the pressure jumped. Your dad was first to the valves. Before anyone called it.',
      'Sign? Gladly. Hand it over.']),
    (3, 'Brineworks_Hall', 'OBJ_EVENT_GFX_WOMAN_3', 'LUZ', 'THE PUMP SHED in the BRINEWORKS',
     'I wired the alarm panel. HALCYON had it switched to MAINTENANCE that week. I flagged it. Twice.',
     ['He\'s the one who told me to flag it the second time. "Paper trail," he said. "Always leave a paper trail."',
      'So here\'s some paper. Signed.']),
    (4, 'OldQuarter_Hall', 'OBJ_EVENT_GFX_MAN_2', 'OLLIE', 'THE VIGIL HOUSE in the OLD QUARTER',
     'I cooked for the night crew. Soup at midnight, tea at three. Nobody came up for the tea.',
     ['He came up for tea at 02:40, every night. That night he didn\'t.', 'I kept his cup warm until they told us.',
      'I\'ll sign. And I\'ll put the cup on the shelf here, where people can see it.']),
    (5, 'Skyway_Hall', 'OBJ_EVENT_GFX_WOMAN_4', 'RENATA', 'the PYLON 9 LODGE on the SKYWAY',
     'I ran the crane over the CORE\'s west side. I can see the stack from up here. I try not to look.',
     ['I saw him from the crane cab. He went back down the ladder at 03:05. Down. Not up.',
      'Sign it? Give it here. Make them read it.']),
]
REWARDS = ['ITEM_RARE_CANDY, 2', 'ITEM_PP_UP, 2', 'ITEM_ABILITY_CAPSULE', 'ITEM_RARE_CANDY, 3', 'ITEM_BOTTLE_CAP', 'ITEM_BIG_NUGGET']
BECK = ('Rustline_Hall', 'OBJ_EVENT_GFX_HIKER', 'LOCALID_CREW_BECK')


def text(label, pages, blue=False):
    out = gh.text_block(label, pages)
    return out.replace('.string "', '.string "' + BLUE, 1) if blue else out


def bit(b, op='Test'):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBit%s\n' % (VAR, b, op)


def free_spot(hall):
    """a plain floor cell of the hall, away from everyone, that keeps the room connected"""
    j = json.load(open('data/maps/%s/map.json' % hall)); L = me.Layout(j['layout'])
    W, H = L.meta['width'], L.meta['height']
    taken = {(o['x'], o['y']) for o in j['object_events']}
    free = {(x, y) for y in range(2, H) for x in range(W) if not L.get(x, y)[1]} - taken
    import gen_hall_styles as hs                                   # round 33: each hall has its own floor
    fl = hs.KITS[hall]().floor if hall in hs.KITS else gh.FLOOR
    plain = {c for c in free if L.get(*c)[0] in fl and c[1] < H - 1 and 0 < c[0] < W - 1}
    mat = (j['warp_events'][0]['x'], j['warp_events'][0]['y'])

    def reach(block):
        seen = {mat}; q = deque([mat])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c = (x + dx, y + dy)
                if c in free and c not in block and c not in seen: seen.add(c); q.append(c)
        return seen
    best = None
    for c in sorted(plain, key=lambda c: (-min([abs(c[0] - a) + abs(c[1] - b) for a, b in taken] or [9]), c[1], c[0])):
        if abs(c[0] - mat[0]) < 3 and c[1] >= H - 3: continue
        r = reach({c})
        if (free - {c}) - r: continue
        if not any((c[0] + dx, c[1] + dy) in r for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): continue
        best = c; break
    assert best, hall
    return best


def put_person(hall, lid, gfx, script):
    p = 'data/maps/%s/map.json' % hall; j = json.load(open(p))
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
    gh.write_json(p, j)
    x, y = free_spot(hall)
    j = json.load(open(p))
    j['object_events'].append({'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3,
                               'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
                               'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                               'script': script, 'flag': '0'})
    gh.write_json(p, j)
    return x, y


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    if 'VAR_ASHEN_CREW' not in s:
        a = '#define VAR_ROUTE104_STATE                               0x4063\n'
        assert a in s
        s = s.replace(a, a + '#define VAR_ASHEN_CREW                                   0x4063 // Ashen Requiem: THE NIGHT CREW (signed 0-5, paid 8-13, done 14, started 15; only Route 104 used it)\n')
        open(p, 'w').write(s)
    p = 'data/event_scripts.s'; s = open(p).read()
    inc = '\t.include "data/scripts/ashen_crew.inc"\n'
    if inc not in s:
        a = '\t.include "data/scripts/ashen_boxlink.inc"\n'
        assert a in s
        s = s.replace(a, a + inc); open(p, 'w').write(s)
    p = 'src/ashen_quest_marks.c'; s = open(p).read()
    if 'LOCALID_CREW_BECK' not in s:
        a = '    {MAP_RUSTLINE_HALL,'
        i = s.index(a); j = s.index('\n', i) + 1
        s = s[:j] + '    {MAP_RUSTLINE_HALL,       LOCALID_CREW_BECK,     MARK_FOUND_PAID, VAR_ASHEN_CREW},\n' + s[j:]
        open(p, 'w').write(s)
    # the FIELD JOURNAL's LEDGER: a line and case 24
    p = 'tools/ashen/gen_journal.py'; s = open(p).read()
    if 'THE NIGHT CREW' not in s:
        a = "        ('THE LONG TRADE',"
        assert a in s
        s = s.replace(a, "        ('THE NIGHT CREW', 'goto_if_eq VAR_ASHEN_CREW, 0,', ['{STR_VAR_1} of the night crew\\'s 6 signatures on BECK\\'s roster.'], 'setvar VAR_0x8004, 24\\n\\tspecial AshenLedgerCount\\n\\tbuffernumberstring STR_VAR_1, VAR_RESULT'),\n" + a, 1)
        b = '    case 23: r = AshenLedgerBits(VarGet(VAR_ASHEN_WANTED), 7); break;\n'
        assert b in s
        s = s.replace(b, b + '    case 24: r = AshenLedgerBits(VarGet(VAR_ASHEN_CREW), 6); break;\n', 1)
        open(p, 'w').write(s)


def main():
    plumbing()
    sc = '@ Ashen Requiem: THE NIGHT CREW (tools/ashen/gen_crew.py). VAR_ASHEN_CREW: signed 0-5, paid 8-13, done 14, started 15.\n\n'
    for i, hall, gfx, name, where, before, memory in CREW:
        S, T = 'EventScript_AshenCrew%d' % i, 'AshenCrew_Text_%d' % i
        put_person(hall, 'LOCALID_CREW_%s' % name, gfx, S)
        sc += '%s::\n\tlock\n\tfaceplayer\n' % S
        sc += bit(i) + '\tgoto_if_eq VAR_RESULT, TRUE, %sDone\n' % S
        sc += bit(15) + '\tgoto_if_eq VAR_RESULT, TRUE, %sSign\n' % S
        sc += '\tmsgbox %sBefore, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
        sc += '%s::\n\tmsgbox %sAsk, MSGBOX_DEFAULT\n\tmsgbox %sMemory, MSGBOX_DEFAULT\n' % (S + 'Sign', T, T)
        sc += bit(i, 'Set') + '\tplayse SE_PIN\n\tmsgbox %sSigned, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
        sc += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        sc += text(T + 'Before', ['%s: %s' % (name, before)])
        sc += text(T + 'Ask', ['You show %s the roster BECK kept for the night of the ASHFALL, and your dad\'s ID.' % name], blue=True)
        sc += text(T + 'Memory', ['%s: %s' % (name, memory[0])] + memory[1:])
        sc += text(T + 'Signed', ['%s signed BECK\'s roster.' % name], blue=True)
        sc += text(T + 'Done', ['%s: Has BECK framed that roster yet? He should.' % name])
    # ---- FOREMAN BECK
    hall, gfx, lid = BECK
    put_person(hall, lid, gfx, 'EventScript_AshenCrewBeck')
    S, T = 'EventScript_AshenCrewBeck', 'AshenCrew_Text_Beck'
    sc += '%s::\n\tlock\n\tfaceplayer\n' % S
    sc += bit(14) + '\tgoto_if_eq VAR_RESULT, TRUE, %sDone\n' % S
    sc += '\tgoto_if_lt VAR_ASHEN_STORY, 6, %sEarly\n' % S
    sc += bit(15) + '\tgoto_if_eq VAR_RESULT, FALSE, %sIntro\n' % S
    sc += '%sLoop::\n' % S
    for i in range(6):
        sc += bit(i) + '\tgoto_if_eq VAR_RESULT, FALSE, %sNext%d\n' % (S, i)
        sc += bit(i + 8) + '\tgoto_if_eq VAR_RESULT, FALSE, %sThank%d\n' % (S, i)
        sc += '%sNext%d:\n' % (S, i)
    sc += '\tgoto %sCount\n\n' % S
    for i in range(6):
        sc += '%sThank%d::\n' % (S, i) + bit(i + 8, 'Set')
        sc += '\tmsgbox %sThank%d, MSGBOX_DEFAULT\n' % (T, i)
        sc += '\tgiveitem %s\n\tgoto %sLoop\n\n' % (REWARDS[i], S)
    sc += '''%(S)sCount::
	setvar VAR_0x8005, %(V)s
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 6, %(S)sFinal
	goto_if_eq VAR_RESULT, 0, %(S)sNone
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T, 'V': VAR}
    for k in range(6): sc += '\tgoto_if_eq VAR_0x8006, %d, %sHint%d\n' % (k, S, k)
    sc += '\trelease\n\tend\n\n'
    sc += '%sNone::\n\tmsgbox %sNone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    for k in range(6): sc += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    sc += '''%(S)sEarly::
	msgbox %(T)sEarly, MSGBOX_DEFAULT
	release
	end

%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sIntroNo
%(SET15)s	msgbox %(T)sIntroYes, MSGBOX_DEFAULT
	release
	end

%(S)sIntroNo::
	msgbox %(T)sIntroNo, MSGBOX_DEFAULT
	release
	end

%(S)sFinal::
	msgbox %(T)sFinal, MSGBOX_DEFAULT
	msgbox %(T)sFinalWrite, MSGBOX_DEFAULT
	msgbox %(T)sFinalAfter, MSGBOX_DEFAULT
	givemon SPECIES_GURDURR, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
%(SET14)s	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotGurdurr
	waitmessage
	waitfanfare
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sNoRoom::
	msgbox %(T)sNoRoom, MSGBOX_DEFAULT
	release
	end

%(S)sDone::
	msgbox %(T)sDone, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'SET15': bit(15, 'Set'), 'SET14': bit(14, 'Set')}
    sc += text(T + 'Early', ['BECK: I ran the night crew at the CORE. I don\'t talk about it. Not to strangers.'])
    sc += text(T + 'Intro', ['BECK: That ID you\'re carrying. I signed that man\'s timesheet every night for nine years.',
                             'Night crew, CORE maintenance. Seven of us on the gantry that night. Your dad, me, and five more.',
                             'HALCYON\'s roster says the night crew was "not on site". That\'s a lie, and every one of us knows it.',
                             'The others scattered after. Find them and get them to sign this. Seven names, in ink. Will you?'])
    sc += text(T + 'IntroYes', ['BECK: They drink where they always drank. The halls.',
                                'SALTGATE\'s docks, THE KILN, LANTERNROW, the BRINEWORKS, the OLD QUARTER and the SKYWAY.',
                                'Tell them BECK still has the roster. They\'ll know what that means.'])
    sc += text(T + 'IntroNo', ['BECK: ...Fair. It\'s a heavy sheet of paper.'])
    thanks = ['PERCY signed? Ha! Still writes like he ties knots.', 'DOT. She never forgave HALCYON for what they said about her seams.',
              'SAMSON. He tried to get back to the pumps that night. We had to hold him.', 'LUZ kept copies of everything. Of course she did.',
              'OLLIE. Still cooking for people, then. Good.', 'RENATA saw more than any of us. I\'m glad she wrote her name.']
    for i in range(6):
        sc += text(T + 'Thank%d' % i, ['BECK: ' + thanks[i], 'BECK: Here. From the crew fund. We never spent it.'])
    sc += text(T + 'Count', ['BECK: {STR_VAR_1} of the six have signed.'])
    sc += text(T + 'None', ['BECK: No signatures yet. They drink in the halls. Tell them BECK still has the roster.'])
    for k, c in enumerate(CREW):
        sc += text(T + 'Hint%d' % k, ['BECK: Still missing %s. Try %s.' % (c[3], c[4])])
    sc += text(T + 'Final', ['BECK: Six. All six.', 'BECK: And the seventh line...'])
    sc += text(T + 'FinalWrite', ['BECK writes your dad\'s name in, slowly, and underlines it twice.'], blue=True)
    sc += text(T + 'FinalAfter', ['BECK: There. The night crew was on site. All seven of us. Let HALCYON argue with the ink.',
                                  'BECK: One more thing. GURDURR here carried girders on the gantry with your dad. It\'s been waiting in the yard for eight years.',
                                  'BECK: I think it\'s been waiting for you.'])
    sc += text(T + 'GotGurdurr', ['The night crew\'s GURDURR joined you!'], blue=True)
    sc += text(T + 'Bye', ['BECK: Go on. Your dad would\'ve liked you. You\'re stubborn.'])
    sc += text(T + 'NoRoom', ['BECK: Your team\'s full. GURDURR can wait a bit longer. It\'s good at that.'])
    sc += text(T + 'Done', ['BECK: The roster\'s on the wall now. Seven names. People stop and read it.'])
    open('data/scripts/ashen_crew.inc', 'w').write(sc)
    print('the night crew written')


if __name__ == '__main__':
    main()
