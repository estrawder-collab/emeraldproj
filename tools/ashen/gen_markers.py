#!/usr/bin/env python3
"""Ashen Requiem: THE SURVEY STAKES, a mid-game side quest (re-runnable; run after the other placers and gen_radio.py).

SURVEYOR RAINE quit HALCYON's Renewal survey team the day she saw what they filed. Her old crew hammered six survey stakes
around the road ring, each tagged with the radiation they measured. HALCYON's report called all six SAFE. Raine wants the
real numbers, but the stakes only make sense in order: each tag ends with a riddle pointing at the next stake.
A new mechanic: no item to carry, no person to find, just riddles to follow. Each stake is a bg sign on a solid bit of
scenery (read facing north), placed automatically near its landmark:
  1 OLD HIGHWAY     the far east end of the road         4 HOLLOW ROAD     the shore of the dead lake
  2 FLOODGATE ROAD  the old pier into the canal          5 PYLON WALK      under the first pylon
  3 BRINEWORKS      the foot of the Purification Tower   6 SPIRE ROAD      the pond where pilgrims wash
Raine (Lanternrow, from story 17) gives the first riddle. Reading stake k when you're on stake k copies its tag and gives
the next riddle; earlier or later stakes say so. With all six, Raine pays out (PP Max, Bottle Cap x2, Ability Capsule).
State: VAR_ASHEN_INQUIRY's free bits 8-11 = step (0 not started, k = next stake k, 7 = all read, 8 = paid); specials
AshenStakeGet / AshenStakeSet (VAR_0x8004). Scripts between `@ >>> stakes` / `@ <<< stakes`.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, wj
from mapedit import Layout
from reach import reachable
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text = gl.text
TAG = 'stakes'
gs.TAG = TAG

RAINE = ('Lanternrow', 'OBJ_EVENT_GFX_WOMAN_2', (20, 18))
# (map, landmark target, riddle that points here, tag reading)
STAKES = [
    ('OldHighway', (92, 9), 'Where the OLD HIGHWAY runs out of road, as far east as it goes.', '4.1 mSv/h'),
    ('FloodgateRoad', (44, 11), 'Where the old pier pokes out into the FLOODGATE ROAD canal.', '2.7 mSv/h'),
    ('Brineworks', (12, 9), 'At the foot of the tower that was meant to clean the BRINEWORKS water.', '3.3 mSv/h'),
    ('HollowRoad', (26, 9), 'On the shore of the lake on HOLLOW ROAD where nothing lives any more.', '1.9 mSv/h'),
    ('PylonWalk', (3, 5), 'Under the first pylon on PYLON WALK, where the power line starts.', '2.2 mSv/h'),
    ('SpireRoad', (25, 64), 'Beside the pond on SPIRE ROAD where pilgrims stop to wash.', '1.4 mSv/h'),
]


def place_stake(i, m, target):
    p = 'data/maps/%s/map.json' % m
    d = json.load(open(p))
    script = '%s_EventScript_Stake%d' % (m, i + 1)
    d['bg_events'] = [b for b in d['bg_events'] if b.get('script') != script]
    L = Layout(d['layout'])
    _, beh = cr.layout(cr.map_json(m)['layout'])
    busy = set()
    for k in ('object_events', 'warp_events', 'coord_events', 'bg_events'):
        for e in d[k]:
            busy.add((e['x'], e['y']))
    starts = [(w['x'], w['y'] + 1) for w in d['warp_events'] if w['y'] + 1 < L.H] + \
             [(x, y) for y in range(L.H) for x in (0, L.W - 1)] + [(x, y) for x in range(L.W) for y in (0, L.H - 1)]
    starts = [s for s in starts if L.get(*s)[1] == 0 and L.get(*s)[2] != 1]
    R = reachable(d['layout'], starts)
    best = None
    fx, fy = target
    for y in range(1, L.H - 1):
        for x in range(L.W):
            if (x, y) in busy or (x, y + 1) in busy or (x, y + 1) not in R:
                continue
            mt, col, el = L.get(x, y)
            if not col or el == 1 or 'DOOR' in beh[(x, y)] or 'WATER' in beh[(x, y)]:
                continue
            dist = abs(x - fx) + abs(y - fy)
            if best is None or dist < best[0]:
                best = (dist, x, y)
    _, x, y = best
    d['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0,
                           'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH', 'script': script})
    wj(p, d)
    print('%-14s stake %d at %d,%d (landmark %d,%d)' % (m, i + 1, x, y, fx, fy))
    return script


def plumbing():
    p = 'src/ashen_letters.c'
    s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE SURVEY STAKES .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    s = s.rstrip('\n') + '''

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE SURVEY STAKES (tools/ashen/gen_markers.py). VAR_ASHEN_INQUIRY bits 8-11 = step.
void AshenStakeGet(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF;
}

// VAR_0x8004 = new step
void AshenStakeSet(void)
{
    VarSet(VAR_ASHEN_INQUIRY, (VarGet(VAR_ASHEN_INQUIRY) & ~0x0F00) | ((gSpecialVar_0x8004 & 0xF) << 8));
}
'''
    open(p, 'w').write(s)
    p = 'data/specials.inc'
    s = open(p).read()
    if 'AshenStakeGet' not in s:
        s = s.replace('\tdef_special AshenRadioParts\n', '\tdef_special AshenRadioParts\n\tdef_special AshenStakeGet\n\tdef_special AshenStakeSet\n', 1)
        assert 'AshenStakeGet' in s
        open(p, 'w').write(s)


def main():
    plumbing()
    blocks = {}
    # Raine
    m, gfx, target = RAINE
    S, T = '%s_EventScript_StakeRaine' % m, '%s_Text_StakeRaine' % m
    gl.place(m, 'LOCALID_STAKES_RAINE', gfx, target, S)
    b = '%s::\n\tlock\n\tfaceplayer\n\tgoto_if_lt VAR_ASHEN_STORY, 17, %sEarly\n\tspecial AshenStakeGet\n' % (S, S)
    b += '\tgoto_if_eq VAR_RESULT, 0, %sIntro\n\tgoto_if_eq VAR_RESULT, 7, %sPay\n\tgoto_if_ge VAR_RESULT, 8, %sDone\n' % (S, S, S)
    for k in range(1, 7):
        b += '\tgoto_if_eq VAR_RESULT, %d, %sHint%d\n' % (k, S, k)
    b += '\trelease\n\tend\n\n'
    b += '%sEarly::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += '%sIntro::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n\tsetvar VAR_0x8004, 1\n\tspecial AshenStakeSet\n' % (S, T)
    b += '\tmsgbox %sHint1, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    for k in range(1, 7):
        b += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    b += '%sPay::\n\tmsgbox %sPay, MSGBOX_DEFAULT\n\tgiveitem ITEM_PP_MAX\n\tgiveitem ITEM_BOTTLE_CAP, 2\n' % (S, T)
    b += '\tgiveitem ITEM_ABILITY_CAPSULE\n\tsetvar VAR_0x8004, 8\n\tspecial AshenStakeSet\n\tmsgbox %sPaid, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += text(T + 'Early', ['RAINE: I used to measure things for HALCYON. Now I mostly measure how long it\'s been since I slept.'])
    b += text(T + 'Intro', [
        'RAINE: You work with the PRESS? Then hear this. I was on HALCYON\'s Renewal survey. Six stakes around the road, '
        'each one tagged with what we measured.',
        'HALCYON filed all six as SAFE. I want the real tags. But my old crew were careful: each stake only tells you '
        'where the next one is. Read them in order.'])
    for k in range(1, 7):
        b += text(T + 'Hint%d' % k, ['RAINE: The %s stake: "%s"' % (['first', 'second', 'third', 'fourth', 'fifth', 'sixth'][k - 1], STAKES[k - 1][2])])
    b += text(T + 'Pay', ['RAINE: All six. ' + ', '.join(s[3] for s in STAKES) + '.',
                          'Every one of them over the limit. Every one of them filed SAFE. The PRESS gets this tonight. '
                          'Take these. I don\'t need HALCYON\'s pay any more.'])
    b += text(T + 'Paid', ['RAINE: If anyone ever asks you who measured the city, tell them: people who stayed.'])
    b += text(T + 'Done', ['RAINE: The PRESS ran the numbers on the front page. HALCYON hasn\'t said a word. That says plenty.'])
    blocks[m] = b
    # stakes
    for i, (m, target, riddle, reading) in enumerate(STAKES):
        script = place_stake(i, m, target)
        k = i + 1
        T = '%s_Text_Stake%d' % (m, k)
        nxt = STAKES[i + 1][2] if i + 1 < len(STAKES) else 'That was the last. Take the tags back to RAINE in LANTERNROW.'
        b = '%s::\n\tlockall\n\tspecial AshenStakeGet\n' % script
        b += '\tgoto_if_eq VAR_RESULT, 0, %sIdle\n\tgoto_if_lt VAR_RESULT, %d, %sEarly\n\tgoto_if_gt VAR_RESULT, %d, %sDone\n' % (script, k, script, k, script)
        b += '\tplayse SE_RG_CARD_FLIP\n\tmsgbox %sRead, MSGBOX_DEFAULT\n\tsetvar VAR_0x8004, %d\n\tspecial AshenStakeSet\n\treleaseall\n\tend\n\n' % (T, k + 1)
        b += '%sIdle::\n\tmsgbox %sIdle, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % (script, T)
        b += '%sEarly::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % (script, T)
        b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % (script, T)
        b += text(T + 'Read', [BLUE + 'A HALCYON survey stake. The tag reads: SITE %d. %s. Someone has stamped SAFE over it.' % (k, reading),
                               BLUE + 'Scratched underneath: "%s"' % nxt,
                               BLUE + 'You copy the tag down for RAINE.'])
        b += text(T + 'Idle', [BLUE + 'A HALCYON survey stake, half buried in ash. The tag is just numbers.'])
        b += text(T + 'Early', [BLUE + 'A HALCYON survey stake. Without the earlier tags, this one makes no sense yet.'])
        b += text(T + 'Done', [BLUE + 'SITE %d. %s. You already copied it down.' % (k, reading)])
        blocks[m] = blocks.get(m, '') + b
    for m, b in blocks.items():
        gs.put_block(m, b)
    print('survey stakes: RAINE + %d stakes' % len(STAKES))


if __name__ == '__main__':
    main()
