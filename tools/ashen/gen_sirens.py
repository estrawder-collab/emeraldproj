#!/usr/bin/env python3
"""Ashen Requiem: THE SIRENS, a mid-game side quest (round 15; re-runnable; run after gen_vigil.py and
gen_window_lights.py, since it places things the same way and avoids theirs).

At 03:12 the sirens never sounded. SIRENWRIGHT TAMSIN kept the city's warning sirens for
HALCYON until the night she was told to take the evening off. She waits in the Skyway (from story 27) with a coil of
cable. Six dead sirens stand in six towns, each a pole with a horn and a junction box whose cables were cut
(OBJ_EVENT_GFX_VAR_C = OBJ_EVENT_GFX_ASHEN_SIREN until spliced, then OBJ_EVENT_GFX_ASHEN_SIREN_ON with its red beacon
blinking; set in the map's ON_TRANSITION and swapped with removeobject/addobject):
  0 RUSTLINE  1 GARDENSHADE  2 THE KILN  3 LANTERNROW  4 BRINEWORKS  5 OLD QUARTER
TAMSIN pays once per siren (Cell Battery, Magnet, PP Up, Max Elixir x2, Thunder Stone, Ability Capsule) and with all
six sounds them once, for the 412: LIGHT CLAY + Rare Candy x3.
State: VAR_ASHEN_SIRENS (0x405F, the unused vanilla VAR_EVER_GRANDE_CITY_STATE): bits 0-5 spliced, 8-13 paid, 14 done,
15 started (specials AshenSirenTest / Set / Found / NextReward in src/ashen_letters.c).
Scripts sit between `@ >>> sirens` / `@ <<< sirens`.
"""
import json, os, re, sys
sys.path.insert(0, 'tools/ashen')
from PIL import Image
import check_reach as cr
import gen_letters as gl
import gen_strays as gs
import gen_flames as gf

text, BLUE = gl.text, gl.BLUE
TAG = 'sirens'
gs.TAG = TAG
VAR = 'VAR_ASHEN_SIRENS'
PLACES = [
    (0, 'Rustline', (22, 16), 'the rail yard', 'RUSTLINE'),
    (1, 'Gardenshade', (18, 14), 'the garden gate', 'GARDENSHADE'),
    (2, 'TheKiln', (22, 13), 'the foundry road', 'THE KILN'),
    (3, 'Lanternrow', (31, 12), 'the high street', 'LANTERNROW'),
    (4, 'Brineworks', (34, 24), 'the harbour wall', 'the BRINEWORKS'),
    (5, 'OldQuarter', (12, 20), 'the churchyard', 'the OLD QUARTER'),
]
REWARDS = ['ITEM_CELL_BATTERY', 'ITEM_MAGNET', 'ITEM_PP_UP', 'ITEM_MAX_ELIXIR, 2', 'ITEM_THUNDER_STONE', 'ITEM_ABILITY_CAPSULE']
HOME = 'Skyway'
TAMSIN = ('OBJ_EVENT_GFX_WOMAN_3', (20, 12))
GFXVAR = 'VAR_OBJ_GFX_ID_C'

# ---- the siren sprite (16x32, gen_flames' palette) ------------------------------------------------------------------
P = {'.': 0, 'o': gf.OUTL, 'i': gf.IRON, 'h': gf.IRONHI, 'b': gf.BRASSD, 'B': gf.BRASS, 'w': gf.WAX,
     'r': gf.EMB, 'R': gf.ORA, 'C': gf.CORE, 'd': gf.EMBD, 'x': gf.WICK}
SIREN = [
    '................',
    '.......ooo......',
    '......oBBBo.....',   # beacon (B = lamp glass, recoloured per frame)
    '......oBBBo.....',
    '.......ooo......',
    '..oo...oho......',
    '.oBBo..oho......',
    'oBbBBo.oho......',
    'oBbbBBoohoo.....',
    'oBbbbBBBhiBo....',
    'oBbbBBoohoo.....',
    'oBbBBo.oho......',
    '.oBBo..oho......',
    '..oo...oho......',
    '.......oho......',
    '.......ohio.....',
    '.......ohiiooo..',
    '.......ohiiiiio.',
    '.......ohioxxio.',
    '.......ohioxxio.',
    '.......ohioxxio.',
    '.......ohiiiiio.',
    '.......ohiooooo.',
    '.......oho......',
    '.......oho......',
    '.......oho......',
    '.......oho......',
    '.......oho......',
    '.......oho......',
    '.....oohiioo....',
    '....ohhhiiiio...',
    '.....oooooooo...',
]
BEACON = {0: ('i', 'h'), 1: ('R', 'C'), 2: ('d', 'r')}   # dead, lit, dim


def frame(k, spliced):
    img = Image.new('P', (16, 32), 0)
    px = img.load()
    for y, row in enumerate(SIREN):
        for x, ch in enumerate(row):
            if ch == 'B' and y in (2, 3):
                a, b = BEACON[k]
                ch = b if (y == 2 and x == 8) else a
            if ch == 'x' and spliced:
                ch = 'i'                       # box shut, cables in
            elif ch == 'x':
                ch = 'r' if (x + y) % 2 else 'x'   # cut cable ends
            px[x, y] = P[ch]
    return img


def write_art():
    s = Image.new('P', (48, 32), 0)
    s.putpalette([v for c in gf.PAL for v in c])
    s.paste(frame(0, False), (0, 0))
    s.paste(frame(1, True), (16, 0))
    s.paste(frame(2, True), (32, 0))
    s.save('graphics/object_events/pics/misc/ashen_siren.png')


def wire_code():
    sub = gf.sub_once
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_SIREN' not in s:
        s = sub(s, '    NUM_OBJ_EVENT_GFX,\n};', '    OBJ_EVENT_GFX_ASHEN_SIREN,\n    OBJ_EVENT_GFX_ASHEN_SIREN_ON,\n    NUM_OBJ_EVENT_GFX,\n};', p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics.h'; s = open(p).read()
    if 'gObjectEventPic_AshenSiren' not in s:
        a = 'const u32 gObjectEventPic_AshenFlame[]'
        s = sub(s, a, 'const u32 gObjectEventPic_AshenSiren[] = INCGFX_U32("graphics/object_events/pics/misc/ashen_siren.png", ".4bpp", "-mwidth 2 -mheight 4");\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_pic_tables.h'; s = open(p).read()
    if 'sPicTable_AshenSiren' not in s:
        a = 'static const struct SpriteFrameImage sPicTable_CuttableTree[] = {'
        s = sub(s, a, 'static const struct SpriteFrameImage sPicTable_AshenSiren[] = {\n    overworld_ascending_frames(gObjectEventPic_AshenSiren, 2, 4),\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_anims.h'; s = open(p).read()
    if 'sAnimTable_AshenSiren' not in s:
        a = 'static const union AnimCmd *const sAnimTable_Inanimate[] = {'
        s = sub(s, a, '// Ashen Requiem: the sirens (tools/ashen/gen_sirens.py): dead, then a blinking beacon\n'
                'static const union AnimCmd sAnim_AshenSirenDead[] =\n{\n    ANIMCMD_FRAME(0, 32),\n    ANIMCMD_JUMP(0),\n};\n\n'
                'static const union AnimCmd sAnim_AshenSirenOn[] =\n{\n    ANIMCMD_FRAME(1, 24),\n    ANIMCMD_FRAME(2, 24),\n    ANIMCMD_JUMP(0),\n};\n\n'
                'static const union AnimCmd *const sAnimTable_AshenSiren[] = {\n    sAnim_AshenSirenDead,\n};\n\n'
                'static const union AnimCmd *const sAnimTable_AshenSirenOn[] = {\n    sAnim_AshenSirenOn,\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info.h'; s = open(p).read()
    if 'gObjectEventGraphicsInfo_AshenSiren' not in s:
        add = '\n// Ashen Requiem: the sirens (tools/ashen/gen_sirens.py)\n'
        for n, anims in (('Siren', 'sAnimTable_AshenSiren'), ('SirenOn', 'sAnimTable_AshenSirenOn')):
            add += ('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Ashen%s = {\n'
                    '    .tileTag = TAG_NONE,\n    .paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_FLAME,\n'
                    '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n    .size = 256,\n    .width = 16,\n    .height = 32,\n'
                    '    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_S,\n    .inanimate = TRUE,\n'
                    '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_16x32,\n'
                    '    .subspriteTables = sOamTables_16x32,\n    .anims = %s,\n    .images = sPicTable_AshenSiren,\n};\n\n') % (n, anims)
        s = s.rstrip('\n') + '\n' + add
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_SIREN' not in s:
        a = 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenFlame;\n'
        s = sub(s, a, a + 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenSiren;\n'
                'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenSirenOn;\n', p)
        a = '    [OBJ_EVENT_GFX_ASHEN_FLAME] = &gObjectEventGraphicsInfo_AshenFlame,\n'
        s = sub(s, a, a + '    [OBJ_EVENT_GFX_ASHEN_SIREN] = &gObjectEventGraphicsInfo_AshenSiren,\n'
                '    [OBJ_EVENT_GFX_ASHEN_SIREN_ON] = &gObjectEventGraphicsInfo_AshenSirenOn,\n', p)
        open(p, 'w').write(s)


C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE SIRENS (tools/ashen/gen_sirens.py). VAR_ASHEN_SIRENS: bits 0-5 spliced, 8-13 paid, 14 done,
// 15 started.
#define ASHEN_SIREN_COUNT 6

static u32 CountSirens(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_SIREN_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenSirenTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_SIRENS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenSirenSet(void)
{
    VarSet(VAR_ASHEN_SIRENS, VarGet(VAR_ASHEN_SIRENS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = sirens spliced, VAR_0x8005 = the first one still dead (ASHEN_SIREN_COUNT if none)
void AshenSirenFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_SIRENS);
    gSpecialVar_Result = CountSirens(v, 0);
    for (i = 0; i < ASHEN_SIREN_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first siren spliced but not paid for (marked paid now), ASHEN_SIREN_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenSirenNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_SIRENS);
    for (i = 0; i < ASHEN_SIREN_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_SIRENS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountSirens(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_EVER_GRANDE_CITY_STATE\s+0x405F // Unused Var',
               '#define VAR_ASHEN_SIRENS                                 0x405F // Ashen Requiem: THE SIRENS (spliced 0-5, paid 8-13, done 14, started 15)', s)
    assert 'VAR_ASHEN_SIRENS' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE SIRENS .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenSirenTest' not in s:
        s = s.replace('\tdef_special AshenVigilNextReward\n', '\tdef_special AshenVigilNextReward\n' + ''.join(
            '\tdef_special AshenSiren%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenSirenTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenSirenTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def lid_of(m): return 'LOCALID_SIREN_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def make_static(m, lid):
    j = json.load(open('data/maps/%s/map.json' % m))
    for o in j['object_events']:
        if o.get('local_id') == lid:
            o['movement_type'] = 'MOVEMENT_TYPE_NONE'
            o['graphics_id'] = 'OBJ_EVENT_GFX_VAR_C'
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    cr._maps[m] = j


def main():
    write_art()
    wire_code()
    plumbing()
    for i, m, target, what, town in PLACES:
        S, T, lid = '%s_EventScript_Siren' % m, '%s_Text_Siren' % m, lid_of(m)
        gl.place(m, lid, 'OBJ_EVENT_GFX_ASHEN_SIREN', target, S)
        make_static(m, lid)
        gs.add_transition(m, '%s_OnTransitionSiren' % m)
        blk = '%s_OnTransitionSiren::\n\tsetvar %s, OBJ_EVENT_GFX_ASHEN_SIREN\n' % (m, GFXVAR) + \
              bit_test(i, if_false='%s_OnTransitionSirenEnd' % m) + \
              '\tsetvar %s, OBJ_EVENT_GFX_ASHEN_SIREN_ON\n%s_OnTransitionSirenEnd::\n\treturn\n\n' % (GFXVAR, m)
        blk += '%(S)s::\n\tlock\n' % {'S': S}
        blk += bit_test(i, if_true='%sOn' % S)
        blk += '\tmsgbox %(T)sDead, MSGBOX_DEFAULT\n' % {'T': T}
        blk += bit_test(15, if_false='%sNoCable' % S)
        blk += '''	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sEnd
	setvar VAR_0x8004, %(i)d
	special AshenSirenSet
	setvar %(V)s, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject %(lid)s
	addobject %(lid)s
	playse SE_PIN
	waitse
	msgbox %(T)sSpliced, MSGBOX_DEFAULT
	release
	end

%(S)sNoCable::
	msgbox %(T)sNoCable, MSGBOX_DEFAULT
%(S)sEnd::
	release
	end

%(S)sOn::
	msgbox %(T)sOn, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid, 'V': GFXVAR}
        blk += text(T + 'Dead', [BLUE + 'A HALCYON civil-defence siren on a rusted pole. Its junction box hangs open. Someone cut the cables, neatly, with bolt cutters.'])
        blk += text(T + 'NoCable', [BLUE + 'You\'d need cable to fix it.'])
        blk += text(T + 'Ask', ['Splice TAMSIN\'s cable into the junction box?'])
        blk += text(T + 'Spliced', [BLUE + 'You twist the new cable onto the old terminals and shut the box. Up on the horn, the red beacon starts to blink.'])
        blk += text(T + 'On', [BLUE + 'The siren\'s beacon blinks red over %s. It\'s waiting.' % what])
        gs.put_block(m, blk)
    # ---- SIRENWRIGHT TAMSIN in the Skyway
    m = HOME
    gfx, target = TAMSIN
    S, T = '%s_EventScript_Tamsin' % m, '%s_Text_Tamsin' % m
    gl.place(m, 'LOCALID_SIREN_TAMSIN', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += bit_test(15, if_false='%sIntro' % S)
    blk += '''%(S)sLoop::
	special AshenSirenNextReward
	goto_if_eq VAR_RESULT, 6, %(S)sCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
''' % {'S': S}
    for i in range(6): blk += '\tgoto_if_eq VAR_RESULT, %d, %sThank%d\n' % (i, S, i)
    blk += '\tend\n\n'
    for i in range(6):
        blk += '%sThank%d::\n\tmsgbox %sThank%d, MSGBOX_DEFAULT\n\tgoto %sPay\n\n' % (S, i, T, i, S)
    blk += '%sPay::\n' % S
    for k in range(1, 7): blk += '\tgoto_if_eq VAR_0x8009, %d, %sPay%d\n' % (k, S, k)
    blk += '\tend\n\n'
    for k in range(1, 7):
        blk += '%sPay%d::\n\tgiveitem %s\n' % (S, k, REWARDS[k - 1])
        blk += ('\tgoto %sLoop\n\n' % S) if k < 6 else ('\tgoto %sFinal\n\n' % S)
    blk += '''%(S)sIntro::
	goto_if_lt VAR_ASHEN_STORY, 27, %(S)sEarly
	msgbox %(T)sIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotCable
	waitmessage
	waitfanfare
	msgbox %(T)sIntro2, MSGBOX_DEFAULT
	release
	end

%(S)sEarly::
	msgbox %(T)sEarly, MSGBOX_DEFAULT
	release
	end

%(S)sFinal::
	msgbox %(T)sFinal, MSGBOX_DEFAULT
	closemessage
	playse SE_M_SCREECH
	delay 20
	waitse
	playse SE_M_SCREECH
	waitse
	delay 30
	msgbox %(T)sAfterSound, MSGBOX_DEFAULT
	giveitem ITEM_LIGHT_CLAY
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_0x8004, 14
	special AshenSirenSet
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sCount::
	goto_if_eq VAR_0x8005, 6, %(S)sFinal
	special AshenSirenFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Early', ['A woman with a coil of cable over one shoulder is watching the pylons.',
                              'Sorry. Not in the mood to talk. Come back when you\'ve seen a bit more of what HALCYON did.'])
    blk += text(T + 'Intro', ['SIRENWRIGHT TAMSIN. I kept CINDERHALL\'s warning sirens for HALCYON. Every one of them, every week, for eleven years.',
                              'The night of the ASHFALL I was told to take the evening off. "Routine maintenance." The sirens never sounded.',
                              'I went round after. Every junction box cut. Neatly. Bolt cutters. Someone made sure.',
                              'I can\'t face the towns. Not yet. But you can. Take this cable. Six sirens. Splice them back in.'])
    blk += text(T + 'GotCable', [BLUE + 'You received a coil of siren cable!'])
    blk += text(T + 'Intro2', ['SIRENWRIGHT TAMSIN: RUSTLINE, GARDENSHADE, THE KILN, LANTERNROW, the BRINEWORKS, the OLD QUARTER. Come back and tell me.'])
    thanks = ['SIRENWRIGHT TAMSIN: RUSTLINE. The rail yard had the loudest horn in the city. You could hear it in SALTGATE.',
              'SIRENWRIGHT TAMSIN: GARDENSHADE. The gardeners used to set their watches by its Monday test.',
              'SIRENWRIGHT TAMSIN: THE KILN. The foundry shift was right under it. Sixty people.',
              'SIRENWRIGHT TAMSIN: LANTERNROW. The PRESS printed the siren timetable every week. Nobody printed the last one.',
              'SIRENWRIGHT TAMSIN: The BRINEWORKS. The harbour crews would have had time to get the boats out.',
              'SIRENWRIGHT TAMSIN: The OLD QUARTER. The cathedral bells rang instead. Somebody had the sense to.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'SIRENWRIGHT TAMSIN: Here. Spare parts, mostly. Take them.'])
    blk += text(T + 'Count', ['SIRENWRIGHT TAMSIN: {STR_VAR_1} of the six are live again.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['SIRENWRIGHT TAMSIN: The one in %s is still dead.' % PLACES[k][4]])
    blk += text(T + 'Final', ['SIRENWRIGHT TAMSIN: All six live. Then they get to do what they were built for. Once.',
                              'Eight years late. For the four hundred and twelve.'])
    blk += text(T + 'AfterSound', [BLUE + 'All across CINDERHALL the sirens wail together, rising and falling, for a full minute. Then silence.',
                                   'SIRENWRIGHT TAMSIN: ...There. Now everybody heard it.'])
    blk += text(T + 'Bye', ['SIRENWRIGHT TAMSIN: The clay\'s from the junction boxes. It holds a charge for ages. Use it.'])
    blk += text(T + 'Done', ['SIRENWRIGHT TAMSIN: I test them every Monday again. Folk stop and listen. Some of them cry.'])
    gs.put_block(m, blk)
    print('sirens written')


if __name__ == '__main__':
    main()
