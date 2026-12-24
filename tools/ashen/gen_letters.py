#!/usr/bin/env python3
"""Ashen Requiem: THE LAST POST, a mid-game side quest (re-runnable; run after the town generators and gen_static.py).

HAL, the courier, drove the last mail van out of CINDERHALL the night of the ASHFALL and went off the OLD HIGHWAY. His widow
GALE (postmistress) stands by the road there (from story 15, when the highway opens) and hands you his satchel: seven
letters posted the evening before, never delivered, and one more. Each recipient is a new person in a town of the burn
zone, placed automatically like the Static (reachable open floor, clear of warps/signs/people/trainer sight):
  0 MRS. ODELL, Lanternrow   1 MAE, Brineworks docks   2 BROTHER AMMON, Old Quarter   3 SIGNALMAN PIKE, the Skyway
  4 SMITH TOVE, The Kiln     5 OLD ROWAN, Gardenshade  6 CONDUCTOR AMSEL, Rustline
Each letter gives an item; with all seven delivered the last letter, addressed to the player's family in OLD CINDERHALL,
is opened (EventScript_AshenLettersDone, data/scripts/ashen_letters.inc): your mom's note. Leftovers + Rare Candy x5.
State: FLAG_ASHEN_LETTERS_STARTED / _DONE (0x91C / 0x91D), VAR_ASHEN_LETTERS bits (src/ashen_letters.c specials).
Objects are LOCALID_LETTER_<MAP>; scripts sit between `@ >>> last post` / `@ <<< last post`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr

W = 33
BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'


def text(label, paras):
    out = []
    for n, para in enumerate(paras):
        pre = ''
        if para.startswith(BLUE):                  # the colour code isn't printed, so it isn't wrapped either
            pre, para = BLUE, para[len(BLUE):]
        q = para.split('"')                        # straight quotes have no glyph: curly ones do
        para = ''.join(part + ('' if k == len(q) - 1 else ('“' if k % 2 == 0 else '”')) for k, part in enumerate(q))
        words, lines, cur = para.split(' '), [], ''
        for w in words:
            if len(cur) + len(w) + (1 if cur else 0) > W:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        lines[0] = pre + lines[0]
        for i, l in enumerate(lines):
            end = '$' if n == len(paras) - 1 and i == len(lines) - 1 else ('\\p' if i == len(lines) - 1 else ('\\n' if i == 0 else '\\l'))
            out.append('\t.string "%s%s"\n' % (l, end))
    return '%s:\n%s\n' % (label, ''.join(out))


# index, map, name, gfx, target, envelope, reaction paragraphs, after line, reward
PEOPLE = [
    (0, 'Lanternrow', 'MRS. ODELL', 'OBJ_EVENT_GFX_WOMAN_3', (20, 12),
     'To MRS. ODELL, LANTERNROW. From her son TOMAS, CORE maintenance.',
     ['ODELL: Tomas... that\'s his writing. "Home Thursday, Ma. They have us on doubles till the vents are fixed. Save me some pie."',
      'He never came home that Thursday. Eight years I\'ve been saving him pie.'],
     'ODELL: I\'m framing it. Above the stove, where he\'d have seen it.', 'ITEM_RARE_CANDY'),
    (1, 'Brineworks', 'MAE', 'OBJ_EVENT_GFX_WOMAN_4', (24, 24),
     'To MAE, BRINEWORKS docks. From JORAN, CORE welding crew.',
     ['MAE: "Night shift again. The foremen say the alarm panel is down for maintenance. Don\'t wait up."',
      'Down for maintenance. That week, of all weeks.'],
     'MAE: I\'ll show the twins. They should know what he was told.', 'ITEM_PP_UP'),
    (2, 'OldQuarter', 'BROTHER AMMON', 'OBJ_EVENT_GFX_EXPERT_M', (20, 12),
     'To BROTHER AMMON, OLD QUARTER. From a HALCYON clerk who signed only "E."',
     ['AMMON: A confession. "Brother, they had us shred the inspection reports this week. I didn\'t ask why. Forgive me."',
      'Dated the day before the ASHFALL. Whoever E. was, they knew something.'],
     'AMMON: I will pray for E., and keep this where HALCYON cannot reach it.', 'ITEM_ABILITY_CAPSULE'),
    (3, 'Skyway', 'SIGNALMAN PIKE', 'OBJ_EVENT_GFX_MAN_3', (24, 13),
     'To SIGNALMAN PIKE, the SKYWAY. From the rail office: REVISED ROTA.',
     ['PIKE: My overtime rota? Ha! "Double shift on the express line, 03:00 to 07:00."',
      'If this had reached me, I\'d have been on the line when it went. HAL\'s crash saved my life and I never knew.'],
     'PIKE: I owe HAL\'s widow a drink. Several.', 'ITEM_BIG_NUGGET'),
    (4, 'TheKiln', 'SMITH TOVE', 'OBJ_EVENT_GFX_HIKER', (16, 16),
     'To TOVE, the KILN foundry. From your apprentice BRIN.',
     ['TOVE: Brin\'s drawing of a new bellows. "Can we build it Monday, boss?"',
      'We\'ll build it this Monday, kid. Your design.'],
     'TOVE: The bellows go in next week. Brin\'s name goes on the side.', 'ITEM_BOTTLE_CAP'),
    (5, 'Gardenshade', 'OLD ROWAN', 'OBJ_EVENT_GFX_MAN_5', (20, 15),
     'To ROWAN, GARDENSHADE. From his sister in the OLD CINDERHALL allotments.',
     ['ROWAN: Seeds! She sent me seeds. Her blue tomatoes. "Plant them by the south wall, they like the sun."',
      'The packet\'s still sealed. Some seeds keep.'],
     'ROWAN: FERN says the soil by the south wall is clean enough now. We\'ll see what comes up.', 'ITEM_MAX_REVIVE'),
    (6, 'Rustline', 'CONDUCTOR AMSEL', 'OBJ_EVENT_GFX_GENTLEMAN', (20, 16),
     'To CONDUCTOR AMSEL, RUSTLINE. From CORE SHUTTLE operations.',
     ['AMSEL: "Shuttle service suspended after the 02:30 run. Do not take passengers to the CORE platform."',
      'They knew at half past two. And this sat in a satchel on the highway for eight years.'],
     'AMSEL: I\'m taking this to the LANTERN PRESS. People should see the time on it.', 'ITEM_PP_MAX'),
]
WHERE = {0: 'LANTERNROW', 1: 'the BRINEWORKS docks', 2: 'the OLD QUARTER', 3: 'the SKYWAY', 4: 'the KILN',
         5: 'GARDENSHADE', 6: 'RUSTLINE'}
GALE = ('OldHighway', 'POSTMISTRESS GALE', 'OBJ_EVENT_GFX_WOMAN_5', (48, 13))


def place(m, lid, gfx, target, script, ok_beh=('MB_NORMAL',)):
    j = cr.map_json(m)
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
    cr._maps[m] = j
    cr.check(m)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    goodxy = {(x, y): z for (x, y, z) in good}
    busy = {(e['x'], e['y']) for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) +
            (j.get('bg_events') or []) + j['object_events']}
    sight = set()
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE': continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, n + 1): sight.add((o['x'] + dx * k, o['y'] + dy * k))
    tx, ty = target
    best = None
    for strict in (True, False):
        for (x, y), z in goodxy.items():
            if not (2 <= x < L.W - 2 and 2 <= y < L.H - 2) or (x, y) in sight: continue
            if beh[(x, y)] not in ok_beh or L.get(x, y)[2] in (0, 15): continue
            if any(abs(x - bx) <= 2 and abs(y - by) <= 2 for (bx, by) in busy): continue
            nb = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
            if strict and not all(p in goodxy for p in nb): continue
            if not strict and sum((x + dx, y + dy) in goodxy for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 3: continue
            d = (x - tx) ** 2 + (y - ty) ** 2
            if best is None or d < best[0]: best = (d, x, y, L.get(x, y)[2])
        if best: break
    assert best, m
    _, x, y, z = best
    j['object_events'].append({'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': z,
        'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': '0'})
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    cr._maps[m] = j
    print('%-12s %-24s at %d,%d' % (m, lid, x, y))


def put_block(m, blk):
    p = 'data/maps/%s/scripts.inc' % m
    s = open(p).read()
    s = re.sub(r'\n*@ >>> last post[^\n]*\n.*?@ <<< last post\n', '\n', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n\n@ >>> last post (tools/ashen/gen_letters.py)\n' + blk + '@ <<< last post\n')


def lid_of(m): return 'LOCALID_LETTER_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def main():
    for i, m, name, gfx, target, env, react, after, reward in PEOPLE:
        S = '%s_EventScript_Letter' % m
        T = '%s_Text_Letter' % m
        place(m, lid_of(m), gfx, target, S)
        blk = '''%(S)s::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, %(S)sPlain
	setvar VAR_0x8004, %(i)d
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, %(S)sAfter
	msgbox %(T)sHand, MSGBOX_DEFAULT
	msgbox %(T)sRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem %(R)s
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

%(S)sPlain::
	msgbox %(T)sPlain, MSGBOX_DEFAULT
	release
	end

%(S)sAfter::
	msgbox %(T)sAfter, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'R': reward}
        blk += text(T + 'Hand', [BLUE + 'You hand over the letter. ' + env])
        blk += text(T + 'Read', react)
        blk += text(T + 'After', [after])
        blk += text(T + 'Plain', ['%s: The post stopped coming the night of the ASHFALL. I still check, out of habit.' % name])
        put_block(m, blk)
    # Gale on the Old Highway
    m, name, gfx, target = GALE
    S, T = '%s_EventScript_Gale' % m, '%s_Text_Gale' % m
    place(m, 'LOCALID_LETTER_GALE', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_LETTERS_DONE, %(S)sDone
	goto_if_set FLAG_ASHEN_LETTERS_STARTED, %(S)sCount
	msgbox %(T)sIntro, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_LETTERS_STARTED
	playfanfare MUS_OBTAIN_ITEM
	msgbox %(T)sGot, MSGBOX_DEFAULT
	waitfanfare
	msgbox %(T)sGo, MSGBOX_DEFAULT
	release
	end

%(S)sCount::
	special AshenLetterCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(7):
        blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(7):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['GALE: This is where my HAL went off the road. Last mail van out of CINDERHALL, the night of the ASHFALL.',
                              'I come out here every year. This time I found his satchel, wedged under what\'s left of the seat.',
                              'Eight letters, posted the evening before. Nobody ever got them.',
                              'My knees won\'t take me to every town. Would you carry them? The names are on the envelopes.'])
    blk += text(T + 'Got', [BLUE + 'You were handed HAL\'s mail satchel.'])
    blk += text(T + 'Go', ['GALE: Seven of them go to people still in the burn zone. The eighth... read the address and you\'ll see.',
                           'HAL always said a letter isn\'t finished until somebody reads it.'])
    blk += text(T + 'Count', ['GALE: {STR_VAR_1} of the seven delivered.'])
    for k in range(7):
        blk += text(T + 'Hint%d' % k, ['GALE: There\'s still one for %s, to %s.' % (WHERE[k], PEOPLE[k][2])])
    blk += text(T + 'Done', ['GALE: All of them read, at last. Thank you. HAL\'s round is finished.'])
    put_block(m, blk)
    # the last letter
    p = 'data/scripts/ashen_letters.inc'
    s = '''@ Ashen Requiem: THE LAST POST, the last letter (tools/ashen/gen_letters.py).
EventScript_AshenLettersDone::
	msgbox AshenLetters_Text_LastIntro, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox AshenLetters_Text_LastAddress, MSGBOX_DEFAULT
	msgbox AshenLetters_Text_LastLetter, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_LETTERS_DONE
	giveitem ITEM_LEFTOVERS
	giveitem ITEM_RARE_CANDY, 5
	release
	end

'''
    s += text('AshenLetters_Text_LastIntro', [BLUE + 'That was the seventh. Only one letter is left in HAL\'s satchel.'])
    s += text('AshenLetters_Text_LastAddress', [BLUE + 'It\'s addressed to the {STR_VAR_1} family, OLD CINDERHALL. There\'s no house left to take it to. You open it.'])
    s += text('AshenLetters_Text_LastLetter', ['"Running late again. The vents are acting up and nobody upstairs will listen.',
                                               'Tell the little one I\'ll make it up on Sunday. Pancakes, the big ones.',
                                               'Love, always."',
                                               BLUE + 'It was posted the evening before the ASHFALL.'])
    open(p, 'w').write(s)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/scripts/ashen_letters.inc"\n'
    if inc not in es:
        a = '\t.include "data/scripts/ashen_passwords.inc"\n'
        assert a in es
        es = es.replace(a, a + inc)
        open('data/event_scripts.s', 'w').write(es)
    print('the last post written')


if __name__ == '__main__':
    main()
