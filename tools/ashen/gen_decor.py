#!/usr/bin/env python3
"""Ashen Requiem: DECORATE THE FLAT (round 18; re-runnable).

The DECOR CATALOGUE on the player's dresser in the Saltgate flat (bg sign 2,1, read facing north) lets you buy and swap
furniture in four spots. Option 0 of every spot is what the room starts with (free); the others cost money once, then
can be swapped back and forth for nothing. SaltgateDocks_PlayerFlat's ON_LOAD runs `special AshenDecorApply`
(src/ashen_decor.c, tables written here), which sets the chosen metatiles (with collision) each time the room loads.
State: VAR_ASHEN_DECOR (0x406C, was VAR_ROUTE113_STATE) = 2 bits per spot (chosen option), VAR_ASHEN_DECOR_OWNED
(0x406D, was VAR_ROUTE114_STATE) = 3 bits per spot (options bought). `--preview out.png` renders every option.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
M = 'SaltgateDocks_PlayerFlat'
# spot: name, cells [(x, y)], options [(name, price, [metatile per cell], solid)]
SPOTS = [
    ('CORNER', [(8, 1), (9, 1), (8, 2), (9, 2)], [
        ('TWO POTTED PLANTS', 0, [0x290, 0x290, 0x298, 0x298], True),
        ('BOOKCASE', 3000, [0x276, 0x277, 0x27e, 0x27f], True),
        ('STEREO CABINET', 5000, [0x26a, 0x26b, 0x272, 0x273], True),
    ]),
    ('TABLE', [(2, 4), (3, 4), (2, 5), (3, 5)], [
        ('TEA TABLE', 0, [0x248, 0x249, 0x250, 0x251], True),
        ('MORE CHAIRS', 2000, [0x2e1, 0x2e2, 0x23e, 0x23e], True),
        ('NO TABLE', 500, [0x23e, 0x23e, 0x23e, 0x23e], False),
    ]),
    ('NOOK', [(1, 7), (1, 8)], [
        ('NOTHING', 0, [0x223, 0x223], False),
        ('BED', 4000, [0x2d3, 0x2db], True),
        ('FRIDGE', 6000, [0x280, 0x288], True),
    ]),
    ('WALL', [(5, 0), (5, 1)], [
        ('WINDOW', 0, [0x207, 0x20f], True),
        ('CURTAINS', 1500, [0x206, 0x20e], True),
        ('TAPESTRY', 2500, [0x205, 0x21f], True),
    ]),
]

C_HEAD = '''// Ashen Requiem: DECORATE THE FLAT (written by tools/ashen/gen_decor.py; edit the generator, not this file).
// VAR_ASHEN_DECOR: 2 bits per spot = chosen option. VAR_ASHEN_DECOR_OWNED: 3 bits per spot = options bought (0 is free).
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "money.h"
#include "string_util.h"
#include "constants/metatile_labels.h"

#define DECOR_SPOTS %(n)d
#define DECOR_OPTIONS 3
#define DECOR_CELLS 4

struct AshenDecorOption
{
    u16 price;
    u8 count;
    bool8 solid;
    u8 x[DECOR_CELLS], y[DECOR_CELLS];
    u16 metatile[DECOR_CELLS];
};

static const struct AshenDecorOption sDecor[DECOR_SPOTS][DECOR_OPTIONS] = {
'''

C_TAIL = '''};

static u32 Chosen(u32 spot)
{
    return (VarGet(VAR_ASHEN_DECOR) >> (spot * 2)) & 3;
}

static bool32 Owned(u32 spot, u32 option)
{
    return option == 0 || ((VarGet(VAR_ASHEN_DECOR_OWNED) >> (spot * 3 + option)) & 1);
}

// ON_LOAD of the flat: lay out the chosen furniture
void AshenDecorApply(void)
{
    u32 s, k, o;
    for (s = 0; s < DECOR_SPOTS; s++)
    {
        o = Chosen(s);
        if (o >= DECOR_OPTIONS)
            o = 0;
        for (k = 0; k < sDecor[s][o].count; k++)
            MapGridSetMetatileIdAt(sDecor[s][o].x[k] + MAP_OFFSET, sDecor[s][o].y[k] + MAP_OFFSET,
                                   sDecor[s][o].metatile[k] | (sDecor[s][o].solid ? MAPGRID_COLLISION_MASK : 0));
    }
}

// VAR_0x8004 = spot, VAR_0x8005 = option -> VAR_RESULT: 0 already there, 1 owned (swapped now), 2 can buy (price in
// VAR_0x8006 and STR_VAR_1), 3 too poor (price in STR_VAR_1)
void AshenDecorCheck(void)
{
    u32 s = gSpecialVar_0x8004, o = gSpecialVar_0x8005;
    if (s >= DECOR_SPOTS || o >= DECOR_OPTIONS)
    {
        gSpecialVar_Result = 0;
        return;
    }
    if (Chosen(s) == o)
        gSpecialVar_Result = 0;
    else if (Owned(s, o))
        gSpecialVar_Result = 1;
    else
    {
        gSpecialVar_0x8006 = sDecor[s][o].price;
        ConvertIntToDecimalStringN(gStringVar1, sDecor[s][o].price, STR_CONV_MODE_LEFT_ALIGN, 6);
        gSpecialVar_Result = IsEnoughMoney(&gSaveBlock1Ptr->money, sDecor[s][o].price) ? 2 : 3;
    }
}

// VAR_0x8004 = spot, VAR_0x8005 = option: pay if not owned, mark owned, choose it, lay it out now
void AshenDecorChoose(void)
{
    u32 s = gSpecialVar_0x8004, o = gSpecialVar_0x8005;
    if (s >= DECOR_SPOTS || o >= DECOR_OPTIONS)
        return;
    if (!Owned(s, o))
    {
        RemoveMoney(&gSaveBlock1Ptr->money, sDecor[s][o].price);
        VarSet(VAR_ASHEN_DECOR_OWNED, VarGet(VAR_ASHEN_DECOR_OWNED) | (1 << (s * 3 + o)));
    }
    VarSet(VAR_ASHEN_DECOR, (VarGet(VAR_ASHEN_DECOR) & ~(3 << (s * 2))) | (o << (s * 2)));
    AshenDecorApply();
}

// VAR_RESULT = how many options are bought in all (for the medal)
void AshenDecorOwnedCount(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_DECOR_OWNED);
    for (i = 0; i < 16; i++)
        n += (v >> i) & 1;
    gSpecialVar_Result = n;
}
'''


def write_c():
    rows = []
    for name, cells, opts in SPOTS:
        r = '    { // %s\n' % name
        for oname, price, mts, solid in opts:
            xs = ', '.join(str(x) for x, _ in cells); ys = ', '.join(str(y) for _, y in cells)
            r += '        {%d, %d, %s, {%s}, {%s}, {%s}}, // %s\n' % (price, len(cells), 'TRUE' if solid else 'FALSE', xs, ys,
                                                                    ', '.join('0x%03X' % m for m in mts), oname)
        rows.append(r + '    },\n')
    open('src/ashen_decor.c', 'w').write(C_HEAD % {'n': len(SPOTS)} + ''.join(rows) + C_TAIL)


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE113_STATE\s+0x406C // Unused Var',
               '#define VAR_ASHEN_DECOR                                  0x406C // Ashen Requiem: flat decor (2 bits per spot)', s)
    s = re.sub(r'#define VAR_ROUTE114_STATE\s+0x406D // Unused Var',
               '#define VAR_ASHEN_DECOR_OWNED                            0x406D // Ashen Requiem: flat decor bought (3 bits per spot)', s)
    assert 'VAR_ASHEN_DECOR_OWNED' in s; open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenDecorApply' not in s:
        s = s.replace('\tdef_special AshenFossilCount\n', '\tdef_special AshenFossilCount\n' + ''.join(
            '\tdef_special AshenDecor%s\n' % n for n in ('Apply', 'Check', 'Choose', 'OwnedCount')), 1)
        assert 'AshenDecorApply' in s
    open(p, 'w').write(s)


def write_script():
    p = 'data/maps/%s/scripts.inc' % M
    s = open(p).read()
    s = re.sub(r'\n*@ >>> decor[^\n]*\n.*?@ <<< decor\n', '\n', s, flags=re.S)
    if 'MAP_SCRIPT_ON_LOAD' not in s:
        s = s.replace('%s_MapScripts::\n' % M, '%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, %s_OnLoadDecor\n' % (M, M), 1)
    S, T = '%s_EventScript_Decor' % M, '%s_Text_Decor' % M
    b = '%s_OnLoadDecor::\n\tspecial AshenDecorApply\n\tend\n\n' % M
    b += '''%(S)s::
	lockall
	msgbox %(T)sIntro, MSGBOX_DEFAULT
%(S)sSpots::
	message %(T)sWhich
	waitmessage
''' % {'S': S, 'T': T}
    for i, (name, _, _) in enumerate(SPOTS):
        b += '\tdynmultipush %sSpot%d, %d\n' % (T, i, i)
    b += '\tdynmultipush %sDone, %d\n' % (T, len(SPOTS))
    b += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n'
    for i in range(len(SPOTS)):
        b += '\tgoto_if_eq VAR_RESULT, %d, %sSpot%d\n' % (i, S, i)
    b += '\tgoto %sEnd\n\n' % S
    for i, (name, cells, opts) in enumerate(SPOTS):
        b += '%sSpot%d::\n\tsetvar VAR_0x8004, %d\n\tmessage %sPick\n\twaitmessage\n' % (S, i, i, T)
        for k, (oname, price, _, _) in enumerate(opts):
            b += '\tdynmultipush %sOpt%d_%d, %d\n' % (T, i, k, k)
        b += '\tdynmultipush %sBack, %d\n' % (T, len(opts))
        b += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n'
        b += '\tgoto_if_ge VAR_RESULT, %d, %sSpots\n\tcopyvar VAR_0x8005, VAR_RESULT\n\tgoto %sTry\n\n' % (len(opts), S, S)
    b += '''%(S)sTry::
	special AshenDecorCheck
	goto_if_eq VAR_RESULT, 0, %(S)sAlready
	goto_if_eq VAR_RESULT, 1, %(S)sSwap
	goto_if_eq VAR_RESULT, 3, %(S)sPoor
	msgbox %(T)sBuy, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sSpots
	playse SE_SHOP
	goto %(S)sSwap

%(S)sSwap::
	fadescreen FADE_TO_BLACK
	special AshenDecorChoose
	special DrawWholeMapView
	playse SE_M_STRENGTH
	fadescreen FADE_FROM_BLACK
	msgbox %(T)sMoved, MSGBOX_DEFAULT
	goto %(S)sSpots

%(S)sAlready::
	msgbox %(T)sAlready, MSGBOX_DEFAULT
	goto %(S)sSpots

%(S)sPoor::
	msgbox %(T)sPoor, MSGBOX_DEFAULT
	goto %(S)sSpots

%(S)sEnd::
	releaseall
	end

''' % {'S': S, 'T': T}
    b += text(T + 'Intro', [BLUE + 'A DECOR CATALOGUE, dog-eared. The landlady has circled "We deliver!" in pencil and written "ask me first" next to it.'])
    b += text(T + 'Which', ['Change which spot?'])
    b += text(T + 'Pick', ['Put what there?'])
    b += text(T + 'Buy', ['That one costs ¥{STR_VAR_1}. Order it?'])
    b += text(T + 'Moved', [BLUE + 'You shift things around. The room looks a little more like yours.'])
    b += text(T + 'Already', ['That\'s already there.'])
    b += text(T + 'Poor', ['That one costs ¥{STR_VAR_1}. You can\'t afford it yet.'])
    for i, (name, cells, opts) in enumerate(SPOTS):
        b += '%sSpot%d:\n\t.string "%s$"\n\n' % (T, i, name)
        for k, (oname, price, _, _) in enumerate(opts):
            b += '%sOpt%d_%d:\n\t.string "%s$"\n\n' % (T, i, k, oname)
    b += '%sDone:\n\t.string "DONE$"\n\n%sBack:\n\t.string "BACK$"\n\n' % (T, T)
    s = s.rstrip('\n') + '\n\n@ >>> decor (tools/ashen/gen_decor.py)\n' + b + '@ <<< decor\n'
    open(p, 'w').write(s)
    # the catalogue sign
    import json
    jp = 'data/maps/%s/map.json' % M
    j = json.load(open(jp))
    j['bg_events'] = [e for e in j.get('bg_events') or [] if e.get('script') != S]
    j['bg_events'].append({'type': 'sign', 'x': 2, 'y': 1, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                           'script': S})
    open(jp, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def preview(out):
    import struct, shutil, os
    from PIL import Image
    p = 'data/layouts/%s/map.bin' % M
    orig = open(p, 'rb').read()
    ims = []
    try:
        for k in range(3):
            v = list(struct.unpack('<%dH' % (len(orig) // 2), orig))
            for name, cells, opts in SPOTS:
                oname, price, mts, solid = opts[k]
                for (x, y), mt in zip(cells, mts):
                    v[y * 10 + x] = (v[y * 10 + x] & 0xF000) | mt | (0xC00 if solid else 0)
            open(p, 'wb').write(struct.pack('<%dH' % len(v), *v))
            tmp = out + '.%d.png' % k
            os.system('python3 tools/ashen/render_map.py . LAYOUT_SALTGATE_DOCKS_PLAYER_FLAT %s 3 >/dev/null' % tmp)
            ims.append(Image.open(tmp))
    finally:
        open(p, 'wb').write(orig)
    W = Image.new('RGB', (sum(i.width for i in ims) + 8 * len(ims), ims[0].height))
    x = 0
    for im in ims:
        W.paste(im, (x, 0)); x += im.width + 8
    W.save(out)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        preview(sys.argv[2])
    else:
        plumbing(); write_c(); write_script()
        print('decor written')
