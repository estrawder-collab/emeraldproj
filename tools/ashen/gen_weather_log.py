#!/usr/bin/env python3
"""Ashen Requiem: THE WEATHER LOG, a mid-game side quest (Jan 2027; re-runnable; after the other placers, then
gen_journal.py and check_text.py).

FORECASTER AUDRA read the wind for HALCYON. At 03:12 the wind blew the smoke east, over the city. HALCYON's log says
it blew west, out to sea, and the evacuation was signed off on that line. Her six weather stations still stand around the
road ring, each logger holding its card from that night, but the loggers only wake in their own weather:
  0 OLD RAIL BRIDGE  any time          3 FLOODGATE ROAD  rain
  1 WITHERED WALK    any time          4 BRINEWORKS      a thunderstorm (about one hour in three)
  2 GLASSFIELDS      a dust storm      5 SPIRE ROAD      after dark
(special AshenWeatherLogCheck, VAR_0x8004 = station -> VAR_RESULT). A new mechanic: come back in the right weather.
AUDRA stands by SIGNAL BOX 3 on the OLD RAIL BRIDGE and pays per card (Heat Rock, Smooth Rock, Damp Rock, Icy Rock,
Rare Candy x2, Ability Capsule); all six: CASTFORM lv 30.
State: VAR_ASHEN_WEATHER (0x40A2, aliases the vanilla-only VAR_SEAFLOOR_CAVERN_STATE): read 0-5, paid 8-13, done 14,
started 15 (AshenBitTest / Set / Count). The stations are OBJ_EVENT_GFX_ASHEN_GAUGE (an alias of the FireRed-only
OBJ_EVENT_GFX_TRAINER_TIPS, so no graphics id moves), anemometer cups turning, on gen_flames' palette.
Scripts between `@ >>> weather` / `@ <<< weather`; AUDRA's in data/scripts/ashen_weather.inc.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import gen_letters as gl
import gen_strays as gs
import gen_flames as gf

text, BLUE = gl.text, gl.BLUE
TAG = 'weather'
gs.TAG = TAG
VAR = 'VAR_ASHEN_WEATHER'
AUDRA = ('OldRailBridge', 'OBJ_EVENT_GFX_WOMAN_5', (9, 81))
# i, map, target, place name, reading on the card, line when the weather is wrong (None = any weather)
STATIONS = [
    (0, 'OldRailBridge', (12, 46), 'the OLD RAIL BRIDGE', '03:12. WIND EAST, 22 KM/H. ASH: HEAVY, FALLING ON THE CITY SIDE.', None),
    (1, 'WitheredWalk', (30, 6), 'WITHERED WALK', '03:20. WIND EAST. SOOT ON THE COLLECTOR, 4 MM. CROPS COVERED.', None),
    (2, 'Glassfields', (27, 12), 'the GLASSFIELDS', '03:31. DUST AND ASH TOGETHER. SEEN 20 M. WIND EAST, RISING.',
     'The logger only wakes when its dust sensor trips. Storms blow up over the GLASSFIELDS by day, about one hour in three.'),
    (3, 'FloodgateRoad', (38, 8), 'FLOODGATE ROAD', '03:40. RAIN, GREY. ACID READING 4.1. RUNOFF TO THE CANAL.',
     'The rain gauge is dry. It only logs while it rains.'),
    (4, 'Brineworks', (37, 27), 'the BRINEWORKS', '03:52. LIGHTNING, NINE STRIKES ON THE TOWER. WIND EAST, 40 KM/H.',
     'This logger counts lightning. It wakes in a thunderstorm; they roll in over the BRINEWORKS about one hour in three.'),
    (5, 'SpireRoad', (30, 12), 'SPIRE ROAD', '04:10. SKY CAMERA: THE EAST ORANGE TO THE CLOUDS. GLOW SEEN 30 KM OFF.',
     'A sky camera, lens shut. It only opens after dark.'),
]
REWARDS = ['ITEM_HEAT_ROCK', 'ITEM_SMOOTH_ROCK', 'ITEM_DAMP_ROCK', 'ITEM_ICY_ROCK', 'ITEM_RARE_CANDY, 2',
           'ITEM_ABILITY_CAPSULE']
EXACT = {'Brineworks': (37, 21)}   # a crowded town: the placer only finds road cells, so stand it by the east trees
GFX, ALIAS = 'OBJ_EVENT_GFX_ASHEN_GAUGE', 'OBJ_EVENT_GFX_TRAINER_TIPS'

# ---- the station sprite (16x32, two frames: the cups turn) -----------------------------------------------------------
P = {'.': 0, 'o': gf.OUTL, 'i': gf.IRON, 'h': gf.IRONHI, 'b': gf.BRASSD, 'B': gf.BRASS, 'w': gf.WAX, 'W': gf.WHITE,
     'd': gf.WAXD, 'r': gf.EMB, 'R': gf.ORA}
A = [
    '................', '.oo.........oo..', 'oBBo.......oBBo.', 'obBo...o...obBo.', '.ooiiiohoiiioo..',
    '.......oho......', '.......oho......', '......obBBo.....', '.......oho......', '.......oho......',
    '.......oho......', '....ooooho......', '...ohhhohio.....', '...owWWohio.....', '...owWdohio.....',
    '...owddohio.....', '...owddohio.....', '...ohhhohio.....', '....ooooho......', '.......ohoooo...',
    '.......ohiiiio..', '.......ohiRrio..', '.......ohiiiio..', '.......ohoooo...', '.......oho......',
    '.......oho......', '.......oho......', '.......oho......', '.......oho......', '.....oohiioo....',
    '....ohhhiiiio...', '.....oooooooo...',
]
B = list(A)
B[0:7] = ['.......oo.......', '......oBBo......', '......obBo......', '...ooiiohiioo...', '..oBBo.oho.oBBo.',
          '..obBo.oho.obBo.', '...oo..oho..oo..']


def write_art():
    s = Image.new('P', (32, 32), 0)
    s.putpalette([v for c in gf.PAL for v in c])
    for k, rows in enumerate((A, B)):
        for y, r in enumerate(rows):
            assert len(r) == 16
            for x, c in enumerate(r):
                s.putpixel((16 * k + x, y), P[c])
    s.save('graphics/object_events/pics/misc/ashen_gauge.png')


def wire_code():
    sub = gf.sub_once
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if GFX not in s:
        a = '#define OBJ_EVENT_GFX_ASHEN_ROBE       OBJ_EVENT_GFX_RED_VS_SEEKER\n'
        s = sub(s, a, '#define %s      %s  // Ashen Requiem: THE WEATHER LOG\n' % (GFX, ALIAS) + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics.h'; s = open(p).read()
    if 'gObjectEventPic_AshenGauge' not in s:
        a = 'const u32 gObjectEventPic_AshenFlame[]'
        s = sub(s, a, 'const u32 gObjectEventPic_AshenGauge[] = INCGFX_U32("graphics/object_events/pics/misc/ashen_gauge.png", ".4bpp", "-mwidth 2 -mheight 4");\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_pic_tables.h'; s = open(p).read()
    if 'sPicTable_AshenGauge' not in s:
        a = 'static const struct SpriteFrameImage sPicTable_CuttableTree[] = {'
        s = sub(s, a, 'static const struct SpriteFrameImage sPicTable_AshenGauge[] = {\n    overworld_ascending_frames(gObjectEventPic_AshenGauge, 2, 4),\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_anims.h'; s = open(p).read()
    if 'sAnimTable_AshenGauge' not in s:
        a = 'static const union AnimCmd *const sAnimTable_Inanimate[] = {'
        s = sub(s, a, '// Ashen Requiem: the weather stations (tools/ashen/gen_weather_log.py): the cups turn\n'
                'static const union AnimCmd sAnim_AshenGauge[] =\n{\n    ANIMCMD_FRAME(0, 18),\n    ANIMCMD_FRAME(1, 18),\n    ANIMCMD_JUMP(0),\n};\n\n'
                'static const union AnimCmd *const sAnimTable_AshenGauge[] = {\n    sAnim_AshenGauge,\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info.h'; s = open(p).read()
    if 'gObjectEventGraphicsInfo_AshenGauge' not in s:
        s = s.rstrip('\n') + ('\n\n// Ashen Requiem: THE WEATHER LOG (tools/ashen/gen_weather_log.py)\n'
            'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenGauge = {\n'
            '    .tileTag = TAG_NONE,\n    .paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_FLAME,\n'
            '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n    .size = 256,\n    .width = 16,\n    .height = 32,\n'
            '    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_S,\n    .inanimate = TRUE,\n'
            '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_16x32,\n'
            '    .subspriteTables = sOamTables_16x32,\n    .anims = sAnimTable_AshenGauge,\n    .images = sPicTable_AshenGauge,\n};\n')
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'; s = open(p).read()
    if '[%s]' % GFX not in s:
        a = 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenFlame;\n'
        s = sub(s, a, a + 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenGauge;\n', p)
        a = '    [OBJ_EVENT_GFX_ASHEN_ROBE] = &gObjectEventGraphicsInfo_AshenRobe,\n'
        s = sub(s, a, '    [%s] = &gObjectEventGraphicsInfo_AshenGauge,\n' % GFX + a, p)
        open(p, 'w').write(s)


C = '''
// Ashen Requiem: THE WEATHER LOG (tools/ashen/gen_weather_log.py). VAR_0x8004 = station -> VAR_RESULT = TRUE when its
// logger wakes in the current weather: 2 dust storm, 3 rain, 4 thunderstorm, 5 after dark, else any time.
void AshenWeatherLogCheck(void)
{
    u32 w = GetCurrentWeather(), tod = GetTimeOfDay();
    switch (gSpecialVar_0x8004)
    {
    case 2: gSpecialVar_Result = (w == WEATHER_SANDSTORM); break;
    case 3: gSpecialVar_Result = (w == WEATHER_RAIN || w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR); break;
    case 4: gSpecialVar_Result = (w == WEATHER_RAIN_THUNDERSTORM || w == WEATHER_DOWNPOUR); break;
    case 5: gSpecialVar_Result = (tod == TIME_EVENING || tod == TIME_NIGHT); break;
    default: gSpecialVar_Result = TRUE; break;
    }
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    if VAR not in s:
        a = '#define VAR_SEAFLOOR_CAVERN_STATE                        0x40A2\n'
        assert a in s, 'VAR_SEAFLOOR_CAVERN_STATE line'
        s = s.replace(a, a + '#define VAR_ASHEN_WEATHER                                0x40A2 // Ashen Requiem: THE WEATHER LOG (read 0-5, paid 8-13, done 14, started 15; only Seafloor Cavern used it)\n')
        open(p, 'w').write(s)
    p = 'src/ashen_field_embers.c'; s = open(p).read()
    s = re.sub(r'\n// Ashen Requiem: THE WEATHER LOG .*?\n}\n', '\n', s, flags=re.S)
    a = '// special: VAR_RESULT = TRUE when TEXT SPEED is INSTANT'
    assert a in s
    s = s.replace(a, C.lstrip('\n') + '\n' + a, 1)
    open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenWeatherLogCheck' not in s:
        a = '\tdef_special AshenBitCount\n'
        s = s.replace(a, a + '\tdef_special AshenWeatherLogCheck\n', 1); open(p, 'w').write(s)
    p = 'data/event_scripts.s'; s = open(p).read()
    inc = '\t.include "data/scripts/ashen_weather.inc"\n'
    if inc not in s:
        a = '\t.include "data/scripts/ashen_recipes.inc"\n'
        assert a in s
        s = s.replace(a, a + inc); open(p, 'w').write(s)
    p = 'tools/ashen/gen_journal.py'; s = open(p).read()
    if 'THE WEATHER LOG' not in s:
        a = "        ('THE LOST RECIPES',"
        assert a in s
        s = s.replace(a, "        ('THE WEATHER LOG', 'goto_if_eq VAR_ASHEN_WEATHER, 0,', ['{STR_VAR_1} of AUDRA\\'s 6 weather cards read.'], 'setvar VAR_0x8004, 27\\n\\tspecial AshenLedgerCount\\n\\tbuffernumberstring STR_VAR_1, VAR_RESULT'),\n" + a, 1)
        b = '    case 26: r = AshenLedgerBits(VarGet(VAR_ASHEN_RECIPES) >> 8, 6); break;\n'
        assert b in s
        s = s.replace(b, b + '    case 27: r = AshenLedgerBits(VarGet(VAR_ASHEN_WEATHER), 6); break;\n', 1)
        open(p, 'w').write(s)
    p = 'src/ashen_quest_marks.c'; s = open(p).read()
    if 'LOCALID_WEATHER_AUDRA' not in s:
        a = '    {MAP_SALTGATE_DOCKS_HALL, LOCALID_SKETCH_WYNNE,  MARK_SKETCH,     VAR_ASHEN_SKETCHES},\n'
        assert a in s
        s = s.replace(a, a + '    {MAP_OLD_RAIL_BRIDGE,     LOCALID_WEATHER_AUDRA, MARK_FOUND_PAID, VAR_ASHEN_WEATHER},\n', 1)
        open(p, 'w').write(s)


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def lid(m):
    return 'LOCALID_WEATHER_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def main():
    write_art()
    wire_code()
    plumbing()
    blocks = {}
    for i, m, target, place, card, wrong in STATIONS:
        L, S, T = lid(m), '%s_EventScript_WeatherStation' % m, '%s_Text_WeatherStation' % m
        gl.place(m, L, GFX, target, S)
        if m in EXACT:
            pj = 'data/maps/%s/map.json' % m; j = json.load(open(pj))
            for o in j['object_events']:
                if o.get('local_id') == L:
                    o['x'], o['y'] = EXACT[m]
            open(pj, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        b = S + '::\n\tlock\n' + bit(15, None, S + 'Idle') + bit(i, S + 'Again')
        b += '\tsetvar VAR_0x8004, %d\n\tspecial AshenWeatherLogCheck\n\tgoto_if_eq VAR_RESULT, FALSE, %sAsleep\n' % (i, S)
        b += '\tplayse SE_PIN\n\tmsgbox %sWake, MSGBOX_DEFAULT\n' % T + setbit(i)
        b += '\tplayse SE_SUCCESS\n\tmsgbox %sCard, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
        b += '%sAgain::\n\tmsgbox %sCard, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        b += '%sAsleep::\n\tmsgbox %sAsleep, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        b += '%sIdle::\n\tmsgbox %sIdle, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        b += text(T + 'Idle', [BLUE + 'A HALCYON weather station. The cups turn in the wind. A plate on the logger reads: '
                              'NO OPERATOR ASSIGNED.'])
        b += text(T + 'Wake', [BLUE + 'The logger clicks awake. A card feeds out of the slot, printed the night of the ASHFALL.'])
        b += text(T + 'Card', [BLUE + 'STATION %d - %s. "%s"' % (i + 1, place.upper().replace('THE ', ''), card)])
        b += text(T + 'Asleep', [BLUE + (wrong or 'The logger is asleep.')])
        blocks[m] = b
    for m, b in blocks.items():
        gs.put_block(m, b)

    # AUDRA on the OLD RAIL BRIDGE
    m, gfx, target = AUDRA
    gl.place(m, 'LOCALID_WEATHER_AUDRA', gfx, target, 'OldRailBridge_EventScript_WeatherAudra')
    gs.put_block(m, (blocks.get(m, '') + 'OldRailBridge_EventScript_WeatherAudra::\n\tlock\n\tfaceplayer\n'
                     '\tgoto EventScript_AshenWeatherAudra\n\tend\n\n'))
    S, T = 'EventScript_AshenWeatherAudra', 'AshenWeather_Text'
    s = '@ Ashen Requiem: THE WEATHER LOG (tools/ashen/gen_weather_log.py). %s: read 0-5, paid 8-13, done 14, started 15.\n\n' % VAR
    s += S + '::\n' + bit(14, S + 'Done') + bit(15, S + 'Pay')
    s += setbit(15) + '\tmsgbox %sIntro, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'Pay::\n\tsetvar VAR_0x8009, 0\n'
    for i in range(6):
        s += bit(i, None, S + 'Skip%d' % i) + bit(8 + i, S + 'Skip%d' % i)
        s += setbit(8 + i) + '\tsetvar VAR_0x8009, 1\n\tmsgbox %sGot%d, MSGBOX_DEFAULT\n\tgiveitem %s\n' % (T, i, REWARDS[i])
        s += S + 'Skip%d::\n' % i
    s += '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n' % VAR
    s += '\tgoto_if_eq VAR_RESULT, 6, %sAll\n' % S
    s += '\tgoto_if_eq VAR_0x8009, 1, %sPaidSome\n' % S
    s += '\tmsgbox %sHint, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'PaidSome::\n\tmsgbox %sMore, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'All::\n\tmsgbox %sAll, MSGBOX_DEFAULT\n\tgivemon SPECIES_CASTFORM_NORMAL, 30, ITEM_MYSTIC_WATER\n' % T
    s += '\tgoto_if_eq VAR_RESULT, MON_CANT_GIVE, %sNoRoom\n' % S
    s += setbit(14) + '\tplayfanfare MUS_OBTAIN_ITEM\n\tmessage %sGotCastform\n\twaitmessage\n\twaitfanfare\n' % T
    s += '\tmsgbox %sAfterAll, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'NoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += S + 'Done::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    s += text(T + 'Intro', [
        'AUDRA: You look like someone who gets about. I read the wind for HALCYON, once. SIGNAL BOX 3 was my office.',
        'AUDRA: The night of the ASHFALL the wind blew east, over the city. HALCYON\'s log says west, out to sea. They signed '
        'off the evacuation on that one line.',
        'AUDRA: My six weather stations still stand around the road, and every logger kept its card from that night. '
        'But they\'re stubborn old things. Each one only wakes in its own weather.',
        'AUDRA: The one up this bridge and the one on WITHERED WALK wake for anyone. The rest... you\'ll see. Bring me the cards.'])
    for i, m, target, place, card, wrong in STATIONS:
        s += text(T + 'Got%d' % i, ['AUDRA: Station %d, %s. "%s"' % (i + 1, place, card.split('.')[0] + '." That\'s my card.'),
                                    'AUDRA: Here. It\'s the least I can give you for standing out in it.'])
    s += text(T + 'Hint', ['AUDRA: No new cards? The GLASSFIELDS logger wants a dust storm, FLOODGATE ROAD wants rain, '
                           'the BRINEWORKS wants thunder and the SPIRE ROAD camera only opens after dark.'])
    s += text(T + 'More', ['AUDRA: Keep going. Every card says the same thing so far. East.'])
    s += text(T + 'All', ['AUDRA: All six. Every one of them says east. The ash came down on the city, and HALCYON wrote '
                          'west so nobody had to knock on doors.',
                          'AUDRA: The PRESS will have these by tonight. And you should have her. She lived in the station up '
                          'the bridge. She knows the sky better than I do.'])
    s += text(T + 'GotCastform', [BLUE + 'AUDRA\'s CASTFORM joined you!'])
    s += text(T + 'AfterAll', ['AUDRA: She changes with the weather. Keep her out of the ash if you can.'])
    s += text(T + 'NoRoom', ['AUDRA: Your team is full. Make room and come back for her.'])
    s += text(T + 'Done', ['AUDRA: The PRESS ran the cards on the front page: WIND EAST. First honest forecast in eight years.'])
    open('data/scripts/ashen_weather.inc', 'w').write(s)
    print('weather log written')


if __name__ == '__main__':
    main()
