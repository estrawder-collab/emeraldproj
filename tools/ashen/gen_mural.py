#!/usr/bin/env python3
"""Ashen Requiem: THE COLOR WALL, a mid-game side quest (Jan 2027; re-runnable; after gen_districts.py / gen_halls.py,
then gen_journal.py and check_text.py).

LUCE painted shop signs before the ASHFALL. In RUSTLINE's EAST YARD she is painting the rusted boxcar (x 15-18, rows
6-9) the way the city looked. The ash gives her grey, brown, black and white; the other six colours she can't mix from
memory any more, so she matches them from a POKeMON in your party of that Pokedex body colour (a new mechanic: the
colour the game files each species under). Any order, several in one visit. She pays an evolution stone per colour
(RED Fire, YELLOW Thunder, GREEN Leaf, BLUE Water, PINK Moon, PURPLE Dusk); all six: KECLEON lv 30. Pink is the late
one (MUNNA on the OLD HIGHWAY, badge 5 on).
State: VAR_ASHEN_MURAL (0x40D2, aliases VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE, which only vanilla Slateport / Mauville
scripts use; FireRed's name is the plain VAR_0x40D2): painted 0-5, done 14, started 15. Specials AshenMuralFind /
Missing / Painted (src/ashen_mural.c); the wall is bg signs on the car's bottom row (16-18, 9), read facing north.
Scripts between `@ >>> mural` / `@ <<< mural` in the yard's scripts.inc; LUCE's in data/scripts/ashen_mural.inc.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'mural'
gs.TAG = TAG
VAR = 'VAR_ASHEN_MURAL'
M = 'Rustline_EastYard'
LUCE = ('OBJ_EVENT_GFX_ARTIST', (15, 10))
WALL = [(16, 9), (17, 9), (18, 9)]
COLORS = ['RED', 'YELLOW', 'GREEN', 'BLUE', 'PINK', 'PURPLE']
REWARDS = ['ITEM_FIRE_STONE', 'ITEM_THUNDER_STONE', 'ITEM_LEAF_STONE', 'ITEM_WATER_STONE', 'ITEM_MOON_STONE',
           'ITEM_DUSK_STONE']
# where to look for the first colour still missing
HINTS = ['RED: every MAGIKARP in the canal is red, and the FURNACE TUNNELS under the KILN run hot with red ones.',
         'YELLOW: little yellow sparks crawl the girders of the OLD RAIL BRIDGE.',
         'GREEN: the lily pads on WITHERED WALK\'s pond aren\'t all lily pads.',
         'BLUE: the bollards on the SALTGATE quay walk off when nobody\'s looking. Blue ones.',
         'PINK: there\'s a pink dreamer out on the OLD HIGHWAY, past the GLASSFIELDS. Pink is the rare one.',
         'PURPLE: the SALTGATE gutters grow purple sludge that moves. Go and look, if you can stand the smell.']


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    if VAR not in s:
        a = '#define VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE               0x40D2\n'
        assert a in s, 'VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE line'
        s = s.replace(a, a + '#define VAR_ASHEN_MURAL                                  0x40D2 // Ashen Requiem: THE COLOR WALL (painted 0-5, done 14, started 15; only vanilla Slateport / Mauville used it)\n')
        open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenMuralFind' not in s:
        a = '\tdef_special AshenWeatherLogCheck\n'
        assert a in s
        s = s.replace(a, a + '\tdef_special AshenMuralFind\n\tdef_special AshenMuralMissing\n\tdef_special AshenMuralPainted\n', 1)
        open(p, 'w').write(s)
    p = 'data/event_scripts.s'; s = open(p).read()
    inc = '\t.include "data/scripts/ashen_mural.inc"\n'
    if inc not in s:
        a = '\t.include "data/scripts/ashen_weather.inc"\n'
        assert a in s
        s = s.replace(a, a + inc); open(p, 'w').write(s)
    p = 'tools/ashen/gen_journal.py'; s = open(p).read()
    if 'THE COLOR WALL' not in s:
        a = "        ('THE WEATHER LOG',"
        assert a in s
        s = s.replace(a, "        ('THE COLOR WALL', 'goto_if_eq VAR_ASHEN_MURAL, 0,', ['{STR_VAR_1} of LUCE\\'s 6 colors painted.'], 'setvar VAR_0x8004, 28\\n\\tspecial AshenLedgerCount\\n\\tbuffernumberstring STR_VAR_1, VAR_RESULT'),\n" + a, 1)
        b = '    case 27: r = AshenLedgerBits(VarGet(VAR_ASHEN_WEATHER), 6); break;\n'
        assert b in s
        s = s.replace(b, b + '    case 28: r = AshenLedgerBits(VarGet(VAR_ASHEN_MURAL), 6); break;\n', 1)
        open(p, 'w').write(s)
    p = 'src/ashen_quest_marks.c'; s = open(p).read()
    if 'LOCALID_MURAL_LUCE' not in s:
        s = s.replace('enum { MARK_FOUND_PAID, MARK_INES, MARK_RETURN, MARK_SKETCH };',
                      'enum { MARK_FOUND_PAID, MARK_INES, MARK_RETURN, MARK_SKETCH, MARK_MURAL };', 1)
        s = s.replace('bool32 AshenSketchReady(void); // ashen_newcomers.c\n',
                      'bool32 AshenSketchReady(void); // ashen_newcomers.c\nbool32 AshenMuralReady(void); // ashen_mural.c\n', 1)
        a = '    {MAP_OLD_RAIL_BRIDGE,     LOCALID_WEATHER_AUDRA, MARK_FOUND_PAID, VAR_ASHEN_WEATHER},\n'
        assert a in s
        s = s.replace(a, a + '    {MAP_RUSTLINE_EAST_YARD,  LOCALID_MURAL_LUCE,    MARK_MURAL,      VAR_ASHEN_MURAL},\n', 1)
        a = '    case MARK_SKETCH:\n        return AshenSketchReady();\n'
        assert a in s
        s = s.replace(a, a + '    case MARK_MURAL:\n        return AshenMuralReady();\n', 1)
        open(p, 'w').write(s)


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def place_people():
    gfx, (x, y) = LUCE
    gl.place(M, 'LOCALID_MURAL_LUCE', gfx, (x, y), '%s_EventScript_MuralLuce' % M)
    pj = 'data/maps/%s/map.json' % M
    j = json.load(open(pj))
    for o in j['object_events']:
        if o.get('local_id') == 'LOCALID_MURAL_LUCE':
            o['x'], o['y'] = x, y
            o['movement_type'] = 'MOVEMENT_TYPE_FACE_UP'
            o['movement_range_x'] = o['movement_range_y'] = 0
    j['bg_events'] = [b for b in j['bg_events'] if b.get('script') != '%s_EventScript_MuralWall' % M]
    for wx, wy in WALL:
        j['bg_events'].append({'type': 'sign', 'x': wx, 'y': wy, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                               'script': '%s_EventScript_MuralWall' % M})
    open(pj, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def main():
    plumbing()
    place_people()
    W, TW = '%s_EventScript_MuralWall' % M, '%s_Text_MuralWall' % M
    b = '%s_EventScript_MuralLuce::\n\tlock\n\tfaceplayer\n\tgoto EventScript_AshenMuralLuce\n\tend\n\n' % M
    b += W + '::\n\tlockall\n' + bit(14, W + 'Done') + bit(15, None, W + 'Rust')
    b += '\tspecial AshenMuralPainted\n\tmsgbox %sPrimed, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % TW
    b += W + 'Rust::\n\tmsgbox %sRust, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % TW
    b += W + 'Done::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % TW
    b += text(TW + 'Rust', [BLUE + 'A rusted boxcar. Someone has scrubbed one side back to bare metal.'])
    b += text(TW + 'Primed', [BLUE + 'The side of the boxcar is primed grey. Chalk lines show a street of shops, a tram, '
                              'a fountain and a sky.', BLUE + 'Colors on the wall so far: {STR_VAR_2}.'])
    b += text(TW + 'Done', [BLUE + 'The boxcar is a street again: red awnings, a yellow tram, green trees along a blue canal, '
                            'pink blossom on the fountain and a purple evening sky.',
                            BLUE + 'Painted in a corner, small: CINDERHALL, THE NIGHT BEFORE. LUCE.'])
    gs.put_block(M, b)

    S, T = 'EventScript_AshenMuralLuce', 'AshenMural_Text'
    s = '@ Ashen Requiem: THE COLOR WALL (tools/ashen/gen_mural.py). %s: painted 0-5, done 14, started 15.\n\n' % VAR
    s += S + '::\n' + bit(14, S + 'Done') + bit(15, S + 'Look')
    s += setbit(15) + '\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % T
    s += S + 'Look::\n\tsetvar VAR_0x8009, 0\n'
    s += S + 'Next::\n\tspecial AshenMuralFind\n'
    for i in range(6):
        s += '\tgoto_if_eq VAR_RESULT, %d, %sPaint%d\n' % (i, S, i)
    s += '\tgoto %sNone\n\tend\n\n' % S
    for i in range(6):
        s += S + 'Paint%d::\n\tmsgbox %sSaw, MSGBOX_DEFAULT\n' % (i, T)
        s += setbit(i) + '\tplayse SE_SUCCESS\n\tmsgbox %sPaint%d, MSGBOX_DEFAULT\n' % (T, i)
        s += '\tsetvar VAR_0x8009, 1\n\tgiveitem %s\n\tgoto %sNext\n\tend\n\n' % (REWARDS[i], S)
    s += S + 'None::\n\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n' % VAR
    s += '\tgoto_if_eq VAR_RESULT, 6, %sAll\n' % S
    s += '\tgoto_if_eq VAR_0x8009, 1, %sMore\n' % S
    s += '\tspecial AshenMuralMissing\n\tmsgbox %sNeed, MSGBOX_DEFAULT\n' % T
    # the hint for the first colour still missing
    s += '\tsetvar VAR_0x8004, 0\n'
    for i in range(6):
        s += bit(i, None, S + 'Hint%d' % i)
    s += '\trelease\n\tend\n\n'
    for i in range(6):
        s += S + 'Hint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (i, T, i)
    s += S + 'More::\n\tspecial AshenMuralMissing\n\tmsgbox %sMore, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'All::\n\tmsgbox %sAll, MSGBOX_DEFAULT\n\tgivemon SPECIES_KECLEON, 30, ITEM_SILK_SCARF\n' % T
    s += '\tgoto_if_eq VAR_RESULT, MON_CANT_GIVE, %sNoRoom\n' % S
    s += setbit(14) + '\tplayfanfare MUS_OBTAIN_ITEM\n\tmessage %sGotKecleon\n\twaitmessage\n\twaitfanfare\n' % T
    s += '\tmsgbox %sAfterAll, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'NoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'Done::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += text(T + 'Intro', [
        'LUCE: Mind the wet primer. I painted shop signs, before the ASHFALL. Half the awnings in CINDERHALL were mine.',
        'LUCE: I\'m putting the city back on this car the way it looked the night before. Grey, brown, black and white I '
        'can have for free. The ash gives me those.',
        'LUCE: The other colors I\'ve lost. I can\'t mix them from memory any more. I need to see them. RED, YELLOW, GREEN, '
        'BLUE, PINK and PURPLE.',
        'LUCE: Bring me a POKéMON in a color I\'m missing. Keep it in your party and let me look at it. I\'ll pay in stones. '
        'I\'ve got a whole box of them nobody wants.'])
    s += text(T + 'Saw', ['LUCE: Hold still... Look at that {STR_VAR_1}. That\'s {STR_VAR_2}. That\'s exactly it.'])
    for i, c in enumerate(COLORS):
        s += text(T + 'Paint%d' % i, [BLUE + 'LUCE mixes a pot of %s and paints it onto the boxcar.' % c,
                                      'LUCE: There. Take this for your trouble.'])
    s += text(T + 'Need', ['LUCE: Nobody in your party I haven\'t painted already. I still need {STR_VAR_2}.'])
    for i, h in enumerate(HINTS):
        s += text(T + 'Hint%d' % i, ['LUCE: ' + h])
    s += text(T + 'More', ['LUCE: That\'s all you\'ve brought me today. Still missing: {STR_VAR_2}.'])
    s += text(T + 'All', ['LUCE: Six colors. Stand back, look at it. That\'s the street I grew up on. The tram ran on '
                          'time, and the fountain had blossom in it every spring.',
                          'LUCE: I\'ve got one more thing for you. It lived in my shop and changed color to match '
                          'whatever sign I was painting. It\'s been grey for eight years. Maybe you can change that.'])
    s += text(T + 'GotKecleon', [BLUE + 'LUCE\'s KECLEON joined you!'])
    s += text(T + 'AfterAll', ['LUCE: Now go and find the real colors. They\'re out there, under the ash.'])
    s += text(T + 'NoRoom', ['LUCE: Your party is full. Make room and come back. It\'ll wait. It\'s good at blending in.'])
    s += text(T + 'Done', ['LUCE: People from the yard come and stand in front of it. Some of them cry. That\'s a good '
                           'review, in my trade.'])
    open('data/scripts/ashen_mural.inc', 'w').write(s)
    print('color wall written')


if __name__ == '__main__':
    main()
