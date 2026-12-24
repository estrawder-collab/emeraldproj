#!/usr/bin/env python3
"""Ashen Requiem: THE GIRL IN GREY, a side quest (round 21; re-runnable; after gen_names412.py / gen_vigil.py).

WATCHMAN CORDELL keeps the Old Quarter graveyard gate at night (from story 26). He's seen a girl in a grey coat with a
lantern, five nights running, in five places; she vanishes when anyone comes close and asks the same thing: "Have you
seen my name?" Once he's told you, she can be found after dark (evening or night): the OLD QUARTER forecourt, the dead
tree in HOLLOW WOOD, LANTERNROW under the cliff, the BRINEWORKS back streets and the OLD HIGHWAY. Each time she says a little more
and fades. She is LIDA, nine, the old Catacombs keeper's daughter: she was asleep in the Catacombs the night of the ASHFALL,
born at home and never registered, so HALCYON never counted her. The 412 had no room for a 413th.
With all five seen, a name scratched low on the wall of the Catacombs chapel (B2F 5,12) can be read, and she waits by
the altar one last time; her MIMIKYU, who wore her grey coat-rag to look like her, stays with you (lv 40, Spell Tag).
CORDELL then chalks her name in the gallery of names.
State: VAR_ASHEN_GHOST (0x4080): bits 0-4 seen, 13 the name read, 14 done, 15 started (AshenBitTest / Set / Count).
Each sighting is LOCALID_GHOST_<MAP> with FLAG_TEMP_17 (shown on transition: started, not yet seen, after dark).
Scripts between `@ >>> ghost` / `@ <<< ghost`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'ghost'
VAR, STORY, HIDE = 'VAR_ASHEN_GHOST', 26, 'FLAG_TEMP_17'
HOME, CORDELL_AT = 'OldQuarter', (9, 17)
GFX = 'OBJ_EVENT_GFX_LITTLE_GIRL'
SIGHTS = [
    (0, 'OldQuarter', (6, 21), 'the OLD QUARTER, outside the cathedral',
     ['GIRL: ...You can see me? Nobody looks this way at night.', 'Have you seen my name? It isn\'t on any of the graveyard stones. I looked at every one.']),
    (1, 'HollowWood', (21, 26), 'the dead tree in HOLLOW WOOD',
     ['GIRL: Mama brought me here for the bugs, before. She said the old tree was older than the CITY.', 'I\'m LIDA. Did you know that? Nobody wrote it down.']),
    (2, 'Lanternrow', (33, 14), 'LANTERNROW, under the north cliff',
     ['LIDA: Mama kept the Catacombs. The lamps, the keys, the names on the walls.', 'That night she let me sleep down there, where it was cool. She went up to see the light.']),
    (3, 'Brineworks', (6, 40), 'the BRINEWORKS back streets',
     ['LIDA: I was born in our kitchen. Mama said the forms could wait.', 'HALCYON counted everyone with a form. Four hundred and twelve. I didn\'t have one.']),
    (4, 'OldHighway', (56, 14), 'the OLD HIGHWAY',
     ['LIDA: I wrote my name, you know. On the wall, low down, where I could reach. In the chapel under the ossuary.', 'Will you go and read it? Then someone will have.']),
]


def lid(m):
    return 'LOCALID_GHOST_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper().replace('__', '_')


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def obj(m, l, x, y, script, gfx=GFX, move='MOVEMENT_TYPE_FACE_UP'):
    j = json.load(open('data/maps/%s/map.json' % m))
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != l]
    j['object_events'].append({'local_id': l, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
        'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
        'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': HIDE})
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


FADE = 'Common_Movement_AshenGhostFade'


def main():
    blocks = {}
    for i, m, target, where, lines in SIGHTS:
        L = lid(m)
        S, T = '%s_EventScript_Ghost' % m, '%s_Text_Ghost' % m
        gl.place(m, L, GFX, target, S)
        gs.set_flag(m, L, HIDE)
        j = json.load(open('data/maps/%s/map.json' % m))
        for o in j['object_events']:
            if o.get('local_id') == L:
                o['movement_type'] = 'MOVEMENT_TYPE_FACE_UP'
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        b = '%s_OnTransitionGhost::\n\tsetflag %s\n' % (m, HIDE)
        b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %s_OnTransitionGhostEnd\n' % (STORY, m)
        b += bit(15, None, '%s_OnTransitionGhostEnd' % m) + bit(i, '%s_OnTransitionGhostEnd' % m)
        b += '\tspecial AshenIsNightNow\n\tgoto_if_eq VAR_RESULT, FALSE, %s_OnTransitionGhostEnd\n' % m
        b += '\tclearflag %s\n%s_OnTransitionGhostEnd::\n\treturn\n\n' % (HIDE, m)
        b += S + '::\n\tlock\n\tdelay 20\n\tapplymovement %s, Common_Movement_FacePlayer\n\twaitmovement 0\n' % L
        b += '\tmsgbox %s, MSGBOX_DEFAULT\n\tclosemessage\n\tplayse SE_M_FAINT_ATTACK\n' % T
        b += '\tapplymovement %s, %s\n\twaitmovement 0\n\tremoveobject %s\n\tsetflag %s\n' % (L, FADE, L, HIDE)
        b += setbit(i)
        b += '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 5\n\tspecial AshenBitCount\n' % VAR
        b += '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n\tmsgbox %sGone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
        b += text(T, lines)
        b += text(T + 'Gone', [BLUE + 'She was there, and then she wasn\'t. Only the smell of lamp oil stays. ({STR_VAR_1} of 5)'])
        blocks.setdefault(m, '')
        blocks[m] += b
        gs.add_transition(m, '%s_OnTransitionGhost' % m)

    # ---- CORDELL ----
    P, T = '%s_EventScript_GhostCordell' % HOME, '%s_Text_GhostCordell' % HOME
    gl.place(HOME, 'LOCALID_GHOST_CORDELL', 'OBJ_EVENT_GFX_MAN_5', CORDELL_AT, P)
    b = P + '::\n\tlock\n\tfaceplayer\n\tgoto_if_lt VAR_ASHEN_STORY, %d, %sEarly\n' % (STORY, P)
    b += bit(14, P + 'Done') + bit(15, None, P + 'Intro')
    b += '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 5\n\tspecial AshenBitCount\n' % VAR
    b += '\tgoto_if_eq VAR_RESULT, 5, %sAll\n' % P
    b += '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n\tmsgbox %sCount, MSGBOX_DEFAULT\n' % T
    for i in range(5):
        b += '\tgoto_if_eq VAR_0x8006, %d, %sHint%d\n' % (i, P, i)
    b += '\trelease\n\tend\n\n'
    for i, m, target, where, lines in SIGHTS:
        b += P + 'Hint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (i, T, i)
        b += text(T + 'Hint%d' % i, ['CORDELL: Folk say she\'s been seen by %s, after dark.' % where])
    b += P + 'Intro::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % T + setbit(15) + '\trelease\n\tend\n\n'
    b += P + 'All::\n\tmsgbox %sAll, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Done::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Early::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Early', ['CORDELL: Night watch at the graveyard gate. Somebody has to.'])
    b += text(T + 'Intro', ['CORDELL: You walk about at night, don\'t you? Then maybe you\'ll see her too.',
                            'A girl. Grey coat, a little lantern. Nine or ten. Five nights now, five places.',
                            'I go to her and she\'s gone. But she always says the same thing first: "Have you seen my name?"',
                            'If you see her, listen. I\'m too old to be chasing ghosts, and too old not to wonder.'])
    b += text(T + 'Count', ['CORDELL: You\'ve seen her {STR_VAR_1} times? Then I\'m not losing my mind. Good.'])
    b += text(T + 'All', ['CORDELL: LIDA? The keeper\'s girl... I remember a little one with a lantern on the steps.',
                          'Her name on the chapel wall, under the ossuary? Then go read it. Somebody should.'])
    b += text(T + 'Done', ['CORDELL: I chalked her name up in the gallery, after the four hundred and twelve. LIDA. Four hundred and thirteen.',
                           'It\'s quiet at the gate now. I think she\'s resting.'])
    blocks.setdefault(HOME, '')
    blocks[HOME] += b

    # ---- the chapel (Catacombs B2F): the name on the wall, and LIDA by the altar ----
    C = 'Catacombs_B2F'
    j = json.load(open('data/maps/%s/map.json' % C))
    j['bg_events'] = [e for e in j['bg_events'] if e.get('script') != '%s_EventScript_GhostName' % C]
    j['bg_events'].append({'type': 'sign', 'x': 5, 'y': 12, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                           'script': '%s_EventScript_GhostName' % C})
    open('data/maps/%s/map.json' % C, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    obj(C, 'LOCALID_GHOST_LIDA', 5, 14, '%s_EventScript_GhostLida' % C, move='MOVEMENT_TYPE_FACE_UP')
    P, T = '%s_EventScript_Ghost' % C, '%s_Text_Ghost' % C
    b = '%s_OnTransitionGhost::\n\tsetflag %s\n' % (C, HIDE)
    b += bit(14, '%s_OnTransitionGhostEnd' % C) + bit(13, None, '%s_OnTransitionGhostEnd' % C)
    b += '\tclearflag %s\n%s_OnTransitionGhostEnd::\n\treturn\n\n' % (HIDE, C)
    b += P + 'Name::\n\tlockall\n'
    b += '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 5\n\tspecial AshenBitCount\n' % VAR
    b += '\tgoto_if_ne VAR_RESULT, 5, %sNameFaint\n' % P
    b += bit(13, P + 'NameRead')
    b += '\tmsgbox %sName, MSGBOX_DEFAULT\n' % T + setbit(13)
    b += '\tclearflag %s\n\taddobject LOCALID_GHOST_LIDA\n\tplayse SE_M_FAINT_ATTACK\n' % HIDE
    b += '\tapplymovement LOCALID_GHOST_LIDA, Common_Movement_AshenGhostAppear\n\twaitmovement 0\n'
    b += '\tmsgbox %sAppear, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
    b += P + 'NameRead::\n\tmsgbox %sName, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
    b += P + 'NameFaint::\n\tmsgbox %sFaint, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
    b += P + 'Lida::\n\tlock\n\tfaceplayer\n\tmsgbox %sLida, MSGBOX_DEFAULT\n' % T
    b += '\tspecialvar VAR_RESULT, CalculatePlayerPartyCount\n\tgoto_if_eq VAR_RESULT, PARTY_SIZE, %sLidaFull\n' % P
    b += '\tclosemessage\n\tplayse SE_M_FAINT_ATTACK\n\tapplymovement LOCALID_GHOST_LIDA, %s\n\twaitmovement 0\n' % FADE
    b += '\tremoveobject LOCALID_GHOST_LIDA\n\tsetflag %s\n' % HIDE + setbit(14)
    b += '\tgivemon SPECIES_MIMIKYU, 40, ITEM_SPELL_TAG\n\tplayfanfare MUS_OBTAIN_ITEM\n\tmessage %sGotMimikyu\n\twaitmessage\n\twaitfanfare\n' % T
    b += '\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'LidaFull::\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Faint', [BLUE + 'Scratched low on the wall, where a child could reach: a name, worn too faint to make out.'])
    b += text(T + 'Name', [BLUE + 'Scratched low on the wall, where a child could reach:', BLUE + 'LIDA, 9. I WAS HERE.'])
    b += text(T + 'Appear', [BLUE + 'A lantern flickers by the altar.'])
    b += text(T + 'Lida', ['LIDA: You read it. Out loud, even. Now somebody has.',
                           'I\'m not scared down here. I never was. I just didn\'t want to be nobody.',
                           'My MIMIKYU wore my old coat so it could look like me, so Mama wouldn\'t be sad. It\'s been waiting with me all this time.',
                           'Will you take it out into the light? It never liked the dark. Thank you, {PLAYER}.'])
    b += text(T + 'Full', ['LIDA: Your party\'s full... I\'ll wait. I\'m good at waiting.'])
    b += text(T + 'GotMimikyu', [BLUE + 'The lantern goes out. A small grey shape is left by the altar.', BLUE + '{PLAYER} received MIMIKYU!'])
    b += text(T + 'After', [BLUE + 'It holds a SPELL TAG, the kind the keepers tied to the Catacomb lamps.'])
    blocks[C] = b
    gs.add_transition(C, '%s_OnTransitionGhost' % C)
    for m, b in blocks.items():
        gs.put_block(m, b)
    # shared movements
    p = 'data/scripts/ashen_ghost.inc'
    s = '@ Ashen Requiem: the girl in grey (tools/ashen/gen_ghost.py)\n'
    s += FADE + ':\n\tset_invisible\n\tdelay_4\n\tset_visible\n\tdelay_4\n\tset_invisible\n\tdelay_8\n\tset_visible\n\tdelay_2\n\tset_invisible\n\tstep_end\n\n'
    s += 'Common_Movement_AshenGhostAppear:\n\tset_invisible\n\tdelay_8\n\tset_visible\n\tdelay_4\n\tset_invisible\n\tdelay_4\n\tset_visible\n\tstep_end\n'
    open(p, 'w').write(s)
    es = open('data/event_scripts.s').read()
    if 'ashen_ghost.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_shuttle.inc"\n', '\t.include "data/scripts/ashen_shuttle.inc"\n\t.include "data/scripts/ashen_ghost.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    print('ghost written')


if __name__ == '__main__':
    main()
