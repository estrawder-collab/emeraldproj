#!/usr/bin/env python3
"""Ashen Requiem: THE STOPPED CLOCKS, a mid-game side quest (round 19; re-runnable).

Every public clock in Cinderhall stopped at 03:12, when the pulse hit the mains. Nobody has wound them since: a stopped
clock is the one memorial nobody had to build. CLOCKMAKER IVO (Old Quarter, from story 26) thinks it's time they went
again. He gives you his winding key; the six town clocks hang on a wall by each clinic (or mart) door (bg signs, read facing
north): SALTGATE, RUSTLINE, THE KILN, LANTERNROW, BRINEWORKS, the SKYWAY. Before IVO asks, a clock just reads 3:12.
Winding one sets it going (it then shows the real time, AshenBufferClockTime); IVO pays once per clock (Quick Claw,
Rare Candy x2, PP Up x2, Metronome, Ability Capsule, Bottle Cap) and with all six gives you KLINK (lv 35), which he
built a home for out of an old clock case.
State: VAR_ASHEN_CLOCKS (0x4076): bits 0-5 wound, 8-13 paid, 14 done, 15 started (AshenBitTest / Set / Count with
VAR_0x8005 = the var). Scripts between `@ >>> clocks` / `@ <<< clocks`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs
import mapedit

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'clocks'
VAR = 'VAR_ASHEN_CLOCKS'
STORY = 26
HOME, IVO_TARGET = 'OldQuarter', (22, 10)
# index, map, door it hangs beside (the clinic), what it's on
CLOCKS = [
    (0, 'SaltgateDocks', 'SALTGATE_DOCKS_CLINIC', 'the harbour clock', 'SALTGATE'),
    (1, 'Rustline', 'RUSTLINE_CLINIC', 'the yard clock', 'RUSTLINE'),
    (2, 'TheKiln', 'THE_KILN_CLINIC', 'the foundry clock', 'THE KILN'),
    (3, 'Lanternrow', 'LANTERNROW_CLINIC', 'the square clock', 'LANTERNROW'),
    (4, 'Brineworks', 'BRINEWORKS_CLINIC', 'the pumping-station clock', 'the BRINEWORKS'),
    (5, 'Skyway', 'SKYWAY_CLINIC', 'the platform clock', 'the SKYWAY'),
]
REWARDS = ['ITEM_QUICK_CLAW', 'ITEM_RARE_CANDY, 2', 'ITEM_PP_UP, 2', 'ITEM_METRONOME', 'ITEM_ABILITY_CAPSULE', 'ITEM_BOTTLE_CAP']


def bit(var, b, label_true=None, label_false=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (var, b)
    if label_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % label_true
    if label_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % label_false
    return s


def setbit(var, b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (var, b)


def wall_spot(m, dest):
    j = json.load(open('data/maps/%s/map.json' % m))
    L = mapedit.Layout(j['layout'])
    doors = [w for w in j['warp_events'] if w['dest_map'] == 'MAP_' + dest]
    doors += [w for w in j['warp_events'] if w['dest_map'].endswith('_MART')]
    used = {(e['x'], e['y']) for e in j.get('bg_events', []) if 'Clock' not in e.get('script', '')}
    used |= {(e['x'], e['y']) for e in j['warp_events'] + j['object_events']}
    for door in doors:
        for dx in (-1, 1, -2, 2, -3, 3):
            x, y = door['x'] + dx, door['y']
            if (x, y) in used or L.get(x, y)[1] == 0:
                continue
            below = L.get(x, y + 1)
            if below[1] == 0 and (x, y + 1) not in used:
                return j, x, y
    raise SystemExit('no wall spot by the clinic on %s' % m)


def main():
    for i, m, dest, what, town in CLOCKS:
        j, x, y = wall_spot(m, dest)
        S = '%s_EventScript_Clock' % m
        j['bg_events'] = [b for b in j.get('bg_events', []) if b.get('script') != S]
        j['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0,
                               'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH', 'script': S})
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        T = '%s_Text_Clock' % m
        b = S + '::\n\tlockall\n'
        b += bit(VAR, i, S + 'Going')
        b += bit(VAR, 15, None, S + 'Stopped')
        b += '\tmsgbox %sWind, MSGBOX_DEFAULT\n\tplayse SE_BIKE_HOP\n\twaitse\n\tdelay 20\n\tplayse SE_BALL_TRAY_BALL\n\twaitse\n' % T
        b += setbit(VAR, i)
        b += '\tspecial AshenBufferClockTime\n\tmsgbox %sStarted, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
        b += S + 'Going::\n\tspecial AshenBufferClockTime\n\tmsgbox %sGoing, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
        b += S + 'Stopped::\n\tmsgbox %sStopped, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
        b += text(T + 'Stopped', [BLUE + 'On the wall hangs %s. Its hands are stopped at 3:12, rusted where they stand.' % what])
        b += text(T + 'Wind', [BLUE + 'The hands are stopped at 3:12. {PLAYER} fits IVO\'s winding key and turns it, slowly, until the spring takes.'])
        b += text(T + 'Started', [BLUE + 'Tick. Tick. Tick. %s of %s is going again. It reads {STR_VAR_1}.' % (what[0].upper() + what[1:], town)])
        b += text(T + 'Going', [BLUE + '%s of %s ticks away. It reads {STR_VAR_1}.' % (what[0].upper() + what[1:], town)])
        gs.put_block(m, b)
        print('%-14s clock at %d,%d' % (m, x, y))

    # ---- IVO ----
    lid = 'LOCALID_CLOCKS_IVO'
    gl.place(HOME, lid, 'OBJ_EVENT_GFX_OLD_MAN', IVO_TARGET, '%s_EventScript_ClockIvo' % HOME)
    P, T = '%s_EventScript_ClockIvo' % HOME, '%s_Text_ClockIvo' % HOME
    b = P + '::\n\tlock\n\tfaceplayer\n'
    b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sEarly\n' % (STORY, P)
    b += bit(VAR, 14, P + 'Done')
    b += bit(VAR, 15, None, P + 'Intro')
    for i in range(6):
        b += '\tcall %sPay%d\n' % (P, i)
    b += '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n' % VAR
    b += '\tgoto_if_eq VAR_RESULT, 6, %sAll\n' % P
    b += '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n\tmsgbox %sCount, MSGBOX_DEFAULT\n' % T
    for i in range(6):
        b += '\tgoto_if_eq VAR_0x8006, %d, %sHint%d\n' % (i, P, i)
    b += '\trelease\n\tend\n\n'
    b += P + 'Ret::\n\treturn\n\n'
    for i, m, dest, what, town in CLOCKS:
        b += P + 'Pay%d::\n' % i
        b += bit(VAR, i, None, P + 'Ret')
        b += bit(VAR, 8 + i, P + 'Ret')
        b += setbit(VAR, 8 + i)
        b += '\tmsgbox %sPaid%d, MSGBOX_DEFAULT\n\tgiveitem %s\n\treturn\n\n' % (T, i, REWARDS[i])
        b += P + 'Hint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (i, T, i)
        b += text(T + 'Paid%d' % i, ['IVO: %s of %s is going? I can hear it from here, I swear. Take this, for your trouble.' % (what[0].upper() + what[1:], town)])
        b += text(T + 'Hint%d' % i, ['IVO: Still stopped: %s, on a wall near the clinic in %s.' % (what, town)])
    b += P + 'Intro::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % T
    b += setbit(VAR, 15)
    b += '\tmsgbox %sKey, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'All::\n\tmsgbox %sAll, MSGBOX_DEFAULT\n' % T
    b += '\tspecialvar VAR_RESULT, CalculatePlayerPartyCount\n\tgoto_if_eq VAR_RESULT, PARTY_SIZE, %sNoRoom\n' % P
    b += '\tgivemon SPECIES_KLINK, 35\n\tplayfanfare MUS_OBTAIN_ITEM\n\tmessage %sGotKlink\n\twaitmessage\n\twaitfanfare\n' % T
    b += setbit(VAR, 14)
    b += '\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'NoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Done::\n\tspecial AshenBufferClockTime\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Early::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Early', ['IVO: Clockmaker. Was, anyway. Every clock in this city stopped at 3:12, and I\'ve not had the heart to touch one since.'])
    b += text(T + 'Intro', ['IVO: Every public clock in CINDERHALL stopped at 3:12. The pulse came down the mains and froze the lot.',
                            'Folk say leave them. A stopped clock\'s the one memorial nobody had to pay for.',
                            'But you know what I think? The dead didn\'t stop. Time didn\'t. Only we did.',
                            'Six town clocks, on the walls by the clinics: SALTGATE, RUSTLINE, THE KILN, LANTERNROW, the BRINEWORKS and the SKYWAY. Wind them for me?'])
    b += text(T + 'Key', [BLUE + '{PLAYER} received IVO\'s winding key.', 'IVO: Gentle with the springs. Eight years is a long sleep.'])
    b += text(T + 'Count', ['IVO: {STR_VAR_1} of six going. I listen at night. I think I can hear them.'])
    b += text(T + 'All', ['IVO: All six! Every clock in the city telling the same time again. I never thought I\'d hear it.',
                          'Here. I built a home for this one out of the old cathedral clock case. It\'s been waiting for the right hands.'])
    b += text(T + 'GotKlink', [BLUE + '{PLAYER} received KLINK!'])
    b += text(T + 'NoRoom', ['IVO: Your party\'s full. Make some room and come back, the little one isn\'t going anywhere.'])
    b += text(T + 'After', ['IVO: Look after it. It keeps better time than I do these days.'])
    b += text(T + 'Done', ['IVO: Hear that? {STR_VAR_1}, all over the city. Six clocks, one time.'])
    gs.put_block(HOME, b)
    print('clocks written')


if __name__ == '__main__':
    main()
