#!/usr/bin/env python3
"""FLAMES: candles and brazier flames that flicker (round 14).

Two animated object graphics on their own palette (OBJ_EVENT_PAL_TAG_ASHEN_FLAME 0x117A):
  OBJ_EVENT_GFX_ASHEN_CANDLE  a wax candle on a brass dish, its flame flickering (16x16, 4 frames)
  OBJ_EVENT_GFX_ASHEN_FLAME   a flame drawn over the iron brazier of every gym entrance (gen_gym_statues.py), the same
                              outline as the brazier's painted flame, so the painted one never shows (16x16, 4 frames)
Both use sAnimTable_AshenFlame (two loops of uneven frame lengths); the spawn code starts loop (x ^ y) & 1, so
neighbouring flames don't flicker in step (event_object_movement.c, `Ashen Requiem: flames`).

Placed:
  - every gym brazier (the top cell of each statue in tools/ashen/gym_statues.json's layouts)
  - the Old Quarter cathedral: six candles, one per acolyte. Each stays dark (FLAG_TEMP_11-16) until its acolyte is
    beaten; the acolyte's after-battle script lights it (clearflag + addobject) before the room brightens.
  - the Catacombs: candles among the graves on both floors.
Re-runnable: objects with these graphics are removed first; script blocks sit between `@ >>> flames` / `@ <<< flames`.

    python3 tools/ashen/gen_flames.py [--preview out.png]
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from mapedit import Layout

PALTAG = 0x117A
PAL = [(115, 197, 164), (40, 24, 20), (60, 54, 52), (110, 100, 92), (120, 84, 40), (184, 136, 64), (196, 176, 150),
       (236, 224, 196), (30, 24, 20), (150, 48, 24), (220, 98, 34), (248, 150, 48), (252, 204, 92), (255, 240, 180),
       (170, 60, 30), (255, 255, 248)]
OUTL, IRON, IRONHI, BRASSD, BRASS, WAXD, WAX, WICK, EMBD, EMB, ORA, AMB, CORE, EMB2, WHITE = range(1, 16)

# the brazier's painted flame (gen_gym_statues.FLAME): rows 1-8 of the cell
STATIC = [
    '.......e........',
    '......ee...e....',
    '....e.edc.ee....',
    '....eedcceed....',
    '...eedccccdee...',
    '...edccccccde...',
    '...edcccccccde..',
    '...eddcccccdde..',
]


def flame_pixels(cx, base, height, width, sway, seed, cover=()):
    """A teardrop flame standing on row `base`, `height` rows tall; returns {(x, y): colour}."""
    rnd = random.Random(seed)
    px = {}
    for k in range(height):
        y = base - k
        t = k / max(1, height - 1)                       # 0 at the base, 1 at the tip
        half = width * (1 - t ** 1.6) * (0.75 + 0.25 * (1 - t)) + (0.6 if k == 0 else 0)
        c = cx + sway * t * t
        for x in range(int(c - half - 1), int(c + half + 2)):
            d = abs(x + 0.5 - (c + 0.5)) / max(0.6, half)
            if d > 1.0:
                continue
            if t > 0.8 and rnd.random() < 0.35:
                continue
            core = (1 - d) * (1 - t * 0.9)
            col = CORE if core > 0.62 else AMB if core > 0.42 else ORA if core > 0.22 else EMB if d < 0.9 else EMBD
            px[(x, y)] = col
    for (x, y) in cover:                                 # always cover the painted flame
        if (x, y) not in px:
            px[(x, y)] = EMB
    return px


CANDLE_FLAMES = [  # rows 0-5 above the wick (7,6), columns 6-8
    ['...', '.e.', '.a.', 'oco', 'aca', 'oco'],
    ['e..', '.o.', 'oa.', 'oco', 'aca', 'oce'],
    ['...', '...', '.o.', 'oao', 'aca', 'oco'],
    ['..e', '.o.', '.ao', 'oco', 'aca', 'eco'],
]


def candle_frame(i):
    """frames 0-3 lit, frame 4 unlit (just the wick)"""
    im = Image.new('P', (16, 16), 0)
    im.putpalette([v for c in PAL for v in c])
    p = im.load()
    for x in range(3, 13):                               # brass dish rows 13-15
        p[x, 13] = BRASS if 4 <= x <= 11 else BRASSD
    for x in range(4, 12):
        p[x, 14] = BRASSD
    for x in range(5, 11):
        p[x, 15] = OUTL
    p[3, 13] = OUTL; p[12, 13] = OUTL; p[3, 14] = OUTL; p[12, 14] = OUTL; p[4, 15] = OUTL; p[11, 15] = OUTL
    for y in range(7, 13):                               # wax rows 7-12, x 6-9
        p[5, y] = OUTL; p[10, y] = OUTL
        for x in range(6, 10):
            p[x, y] = WAX if x < 8 else WAXD
    for x in range(6, 10):
        p[x, 7] = WAX
    p[7, 8] = WAXD                                       # a drip
    p[6, 9] = WAXD
    p[7, 6] = WICK
    if i == 4:
        p[7, 5] = WICK
        return im
    rows = CANDLE_FLAMES[i]
    col = {'c': CORE, 'a': AMB, 'o': ORA, 'e': EMB, 'd': EMBD}
    for y, row in enumerate(rows):
        for k, ch in enumerate(row):
            if ch in col:
                p[6 + k, y] = col[ch]
    p[7, 6] = WICK if i % 2 else EMBD
    return im


def brazier_frame(i):
    im = Image.new('P', (16, 16), 0)
    im.putpalette([v for c in PAL for v in c])
    p = im.load()
    cover = [(x, y + 1) for y, row in enumerate(STATIC) for x, ch in enumerate(row) if ch != '.']
    sway = [0, -1.5, 1.2, -0.5][i]
    height = [9, 10, 8, 10][i]
    width = [4.2, 3.9, 4.4, 4.0][i]
    for (x, y), c in flame_pixels(8.2, 8, height, width, sway, 90 + i, cover).items():
        if 0 <= x < 16 and 0 <= y < 9:
            p[x, y] = c
    return im


def sheet(frames):
    s = Image.new('P', (16 * len(frames), 16), 0)
    s.putpalette([v for c in PAL for v in c])
    for i, f in enumerate(frames):
        s.paste(f, (16 * i, 0))
    return s


def write_art():
    os.makedirs('graphics/object_events/pics/misc', exist_ok=True)
    sheet([candle_frame(i) for i in range(5)]).save('graphics/object_events/pics/misc/ashen_candle.png')
    sheet([brazier_frame(i) for i in range(4)]).save('graphics/object_events/pics/misc/ashen_flame.png')
    with open('graphics/object_events/palettes/ashen_flame.pal', 'w') as f:
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in PAL))


def sub_once(s, a, b, path):
    assert s.count(a) == 1, (path, a[:60])
    return s.replace(a, b)


def wire_code():
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_CANDLE' not in s:
        s = sub_once(s, '    NUM_OBJ_EVENT_GFX,\n};', '    OBJ_EVENT_GFX_ASHEN_CANDLE,\n    OBJ_EVENT_GFX_ASHEN_FLAME,\n    OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT,\n    NUM_OBJ_EVENT_GFX,\n};', p)
        a = '#define OBJ_EVENT_PAL_TAG_ASHEN_EMOTE    0x1179 // Ashen Requiem (gen_emotes.py)\n'
        s = sub_once(s, a, a + '#define OBJ_EVENT_PAL_TAG_ASHEN_FLAME    0x%04X // Ashen Requiem (gen_flames.py)\n' % PALTAG, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics.h'; s = open(p).read()
    if 'gObjectEventPic_AshenCandle' not in s:
        a = 'const u16 gObjectEventPal_AshenEmote[]'
        s = sub_once(s, a, 'const u16 gObjectEventPal_AshenFlame[] = INCGFX_U16("graphics/object_events/palettes/ashen_flame.pal", ".gbapal");\n'
                     'const u32 gObjectEventPic_AshenCandle[] = INCGFX_U32("graphics/object_events/pics/misc/ashen_candle.png", ".4bpp", "-mwidth 2 -mheight 2");\n'
                     'const u32 gObjectEventPic_AshenFlame[] = INCGFX_U32("graphics/object_events/pics/misc/ashen_flame.png", ".4bpp", "-mwidth 2 -mheight 2");\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_pic_tables.h'; s = open(p).read()
    if 'sPicTable_AshenCandle' not in s:
        a = 'static const struct SpriteFrameImage sPicTable_CuttableTree[] = {'
        s = sub_once(s, a, '// Ashen Requiem: flames (tools/ashen/gen_flames.py)\n'
                     'static const struct SpriteFrameImage sPicTable_AshenCandle[] = {\n    overworld_ascending_frames(gObjectEventPic_AshenCandle, 2, 2),\n};\n\n'
                     'static const struct SpriteFrameImage sPicTable_AshenFlame[] = {\n    overworld_ascending_frames(gObjectEventPic_AshenFlame, 2, 2),\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_anims.h'; s = open(p).read()
    if 'sAnimTable_AshenFlame' not in s:
        a = 'static const union AnimCmd *const sAnimTable_Inanimate[] = {'
        s = sub_once(s, a, '// Ashen Requiem: flames (tools/ashen/gen_flames.py): two loops of uneven lengths\n'
                     'static const union AnimCmd sAnim_AshenFlameA[] =\n{\n'
                     '    ANIMCMD_FRAME(0, 9),\n    ANIMCMD_FRAME(1, 6),\n    ANIMCMD_FRAME(0, 5),\n    ANIMCMD_FRAME(2, 8),\n'
                     '    ANIMCMD_FRAME(3, 4),\n    ANIMCMD_FRAME(0, 7),\n    ANIMCMD_FRAME(2, 5),\n    ANIMCMD_FRAME(1, 9),\n    ANIMCMD_JUMP(0),\n};\n\n'
                     'static const union AnimCmd sAnim_AshenFlameB[] =\n{\n'
                     '    ANIMCMD_FRAME(2, 7),\n    ANIMCMD_FRAME(0, 8),\n    ANIMCMD_FRAME(3, 5),\n    ANIMCMD_FRAME(1, 6),\n'
                     '    ANIMCMD_FRAME(0, 10),\n    ANIMCMD_FRAME(2, 4),\n    ANIMCMD_FRAME(1, 7),\n    ANIMCMD_JUMP(0),\n};\n\n'
                     'static const union AnimCmd *const sAnimTable_AshenFlame[] = {\n    sAnim_AshenFlameA,\n    sAnim_AshenFlameB,\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info.h'; s = open(p).read()
    if 'gObjectEventGraphicsInfo_AshenCandle' not in s:
        add = '\n// Ashen Requiem: flames (tools/ashen/gen_flames.py)\n'
        for n in ('Candle', 'Flame'):
            add += ('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Ashen%s = {\n'
                    '    .tileTag = TAG_NONE,\n    .paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_FLAME,\n'
                    '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n    .size = 128,\n    .width = 16,\n    .height = 16,\n'
                    '    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_NONE,\n    .inanimate = TRUE,\n'
                    '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_16x16,\n'
                    '    .subspriteTables = sOamTables_16x16,\n    .anims = sAnimTable_AshenFlame,\n    .images = sPicTable_Ashen%s,\n};\n\n') % (n, n)
        s = s.rstrip('\n') + '\n' + add
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_CANDLE' not in s:
        a = 'const struct ObjectEventGraphicsInfo *const gObjectEventGraphicsInfoPointers[NUM_OBJ_EVENT_GFX] = {\n'
        s = sub_once(s, a, 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenCandle;\n'
                     'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenFlame;\n\n' + a, p)
        a = '    [OBJ_EVENT_GFX_BOY_2] ='
        s = sub_once(s, a, '    [OBJ_EVENT_GFX_ASHEN_CANDLE] = &gObjectEventGraphicsInfo_AshenCandle,\n'
                     '    [OBJ_EVENT_GFX_ASHEN_FLAME] = &gObjectEventGraphicsInfo_AshenFlame,\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/event_object_movement.c'; s = open(p).read()
    if 'OBJ_EVENT_PAL_TAG_ASHEN_FLAME' not in s:
        a = '    {gObjectEventPal_AshenEmote, OBJ_EVENT_PAL_TAG_ASHEN_EMOTE},\n'
        s = sub_once(s, a, a + '    {gObjectEventPal_AshenFlame, OBJ_EVENT_PAL_TAG_ASHEN_FLAME},\n', p)
        a = ('    objectEvent->inanimate = graphicsInfo->inanimate;\n    if (!objectEvent->inanimate)\n'
             '        StartSpriteAnim(sprite, GetFaceDirectionAnimNum(objectEvent->facingDirection));\n')
        s = sub_once(s, a, a + '    else if (graphicsInfo->anims == sAnimTable_AshenFlame) // Ashen Requiem: flames, out of step\n'
                     '        StartSpriteAnim(sprite, (objectEvent->initialCoords.x ^ objectEvent->initialCoords.y) & 1);\n', p)
        a = ('        if (!objectEvent->inanimate && objectEvent->movementType != MOVEMENT_TYPE_PLAYER)\n'
             '            StartSpriteAnim(sprite, GetFaceDirectionAnimNum(objectEvent->facingDirection));\n')
        s = sub_once(s, a, a + '        else if (GetObjectEventGraphicsInfo(objectEvent->graphicsId)->anims == sAnimTable_AshenFlame) // Ashen Requiem: flames\n'
                     '            StartSpriteAnim(sprite, (objectEvent->initialCoords.x ^ objectEvent->initialCoords.y) & 1);\n', p)
        open(p, 'w').write(s)

    # the unlit candle (frame 4 of the candle sheet), for places waiting for a candle (gen_vigil.py)
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT' not in s:
        s = sub_once(s, '    OBJ_EVENT_GFX_ASHEN_FLAME,\n', '    OBJ_EVENT_GFX_ASHEN_FLAME,\n    OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT,\n', p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_anims.h'; s = open(p).read()
    if 'sAnimTable_AshenUnlit' not in s:
        a = 'static const union AnimCmd *const sAnimTable_AshenFlame[] = {'
        s = sub_once(s, a, 'static const union AnimCmd sAnim_AshenUnlit[] =\n{\n    ANIMCMD_FRAME(4, 16),\n    ANIMCMD_JUMP(0),\n};\n\n'
                     'static const union AnimCmd *const sAnimTable_AshenUnlit[] = {\n    sAnim_AshenUnlit,\n};\n\n' + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info.h'; s = open(p).read()
    if 'gObjectEventGraphicsInfo_AshenCandleUnlit' not in s:
        s = s.rstrip('\n') + '\n\n' + ('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenCandleUnlit = {\n'
                '    .tileTag = TAG_NONE,\n    .paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_FLAME,\n'
                '    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n    .size = 128,\n    .width = 16,\n    .height = 16,\n'
                '    .paletteSlot = PALSLOT_NPC_1,\n    .shadowSize = SHADOW_SIZE_NONE,\n    .inanimate = TRUE,\n'
                '    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_16x16,\n'
                '    .subspriteTables = sOamTables_16x16,\n    .anims = sAnimTable_AshenUnlit,\n    .images = sPicTable_AshenCandle,\n};\n')
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT' not in s:
        a = 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenFlame;\n'
        s = sub_once(s, a, a + 'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenCandleUnlit;\n', p)
        a = '    [OBJ_EVENT_GFX_ASHEN_FLAME] = &gObjectEventGraphicsInfo_AshenFlame,\n'
        s = sub_once(s, a, a + '    [OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT] = &gObjectEventGraphicsInfo_AshenCandleUnlit,\n', p)
        open(p, 'w').write(s)


# ---- placement ---------------------------------------------------------------------------------------------------
GFX = ('OBJ_EVENT_GFX_ASHEN_CANDLE', 'OBJ_EVENT_GFX_ASHEN_FLAME')  # placed by this script (not the vigil's)
CATHEDRAL = [  # acolyte trainer, its after-battle script, candle cell
    ('TRAINER_OLDQ_GYM_TAKAO', 'Takao', (2, 22)),
    ('TRAINER_OLDQ_GYM_JOCELYN', 'Jocelyn', (8, 22)),
    ('TRAINER_OLDQ_GYM_LAURA', 'Laura', (4, 25)),
    ('TRAINER_OLDQ_GYM_CRISTIAN', 'Cristian', (7, 25)),
    ('TRAINER_OLDQ_GYM_LILITH', 'Lilith', (1, 4)),
    ('TRAINER_OLDQ_GYM_BRENDEN', 'Brenden', (6, 4)),
]
CATACOMBS = {
    'Catacombs_B1F': [(17, 5), (22, 5), (17, 8), (22, 8), (14, 16), (22, 16)],
    'Catacombs_B2F': [(16, 5), (21, 5), (11, 14), (14, 14), (17, 14), (11, 17), (14, 17), (17, 17)],
}


def obj(gfx, x, y, lid=None, flag='0'):
    o = {'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_NONE',
         'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
         'trainer_sight_or_berry_tree_id': '0', 'script': '0x0', 'flag': flag}
    if lid:
        o = {'local_id': lid, **o}
    return o


def load_map(m):
    return json.load(open('data/maps/%s/map.json' % m))


def save_map(m, j):
    json.dump(j, open('data/maps/%s/map.json' % m, 'w'), indent=2)
    open('data/maps/%s/map.json' % m, 'a').write('\n')


def strip(j):
    j['object_events'] = [o for o in j['object_events'] if o['graphics_id'] not in GFX]


def elevation_of(layout, x, y):
    return Layout(layout).get(x, y)[2]


def place():
    state = json.load(open('tools/ashen/gym_statues.json'))
    grp = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    n = 0
    for m in grp:
        j = load_map(m)
        if j['layout'] not in state:
            continue
        strip(j)
        L = Layout(j['layout'])
        st = state[j['layout']]
        top = st[min(st, key=int)]               # the vanilla top metatile has the lower id
        for y in range(L.H):
            for x in range(L.W):
                if L.get(x, y)[0] == top:
                    o = obj('OBJ_EVENT_GFX_ASHEN_FLAME', x, y)
                    j['object_events'].append(o)
                    n += 1
        save_map(m, j)
    print('brazier flames:', n)
    # cathedral
    j = load_map('OldQuarter_Gym'); strip(j)
    for i, (_, _, (x, y)) in enumerate(CATHEDRAL):
        j['object_events'].append(obj('OBJ_EVENT_GFX_ASHEN_CANDLE', x, y, 'LOCALID_OLDQ_GYM_CANDLE_%d' % (i + 1), 'FLAG_TEMP_%X' % (0x11 + i)))
    save_map('OldQuarter_Gym', j)
    for m, cells in CATACOMBS.items():
        j = load_map(m); strip(j)
        for (x, y) in cells:
            j['object_events'].append(obj('OBJ_EVENT_GFX_ASHEN_CANDLE', x, y))
        save_map(m, j)


def put_block(path, tag, body):
    s = open(path).read()
    s = re.sub(r'\n@ >>> %s\n.*?@ <<< %s\n' % (tag, tag), '\n', s, flags=re.S)
    open(path, 'w').write(s.rstrip('\n') + '\n\n@ >>> %s\n%s@ <<< %s\n' % (tag, body, tag))


def scripts():
    p = 'data/maps/OldQuarter_Gym/scripts.inc'; s = open(p).read()
    a = 'OldQuarter_Gym_OnTransition:\n\tcall OldQuarter_Gym_EventScript_SetFlashLevel\n'
    if 'OldQuarter_Gym_EventScript_SetCandles' not in s:
        s = sub_once(s, a, 'OldQuarter_Gym_OnTransition:\n\tcall OldQuarter_Gym_EventScript_SetCandles\n'
                     '\tcall OldQuarter_Gym_EventScript_SetFlashLevel\n', p)
    for i, (_, name, _) in enumerate(CATHEDRAL):
        a = 'OldQuarter_Gym_EventScript_%sLit::\n' % name
        b = a + '\tcall OldQuarter_Gym_EventScript_LightCandle%d\n' % (i + 1)
        if b not in s:
            s = sub_once(s, a, b, p)
    open(p, 'w').write(s)
    body = 'OldQuarter_Gym_EventScript_SetCandles::\n'
    for i, (tr, _, _) in enumerate(CATHEDRAL):
        body += ('\tsetflag FLAG_TEMP_%X\n\tgoto_if_not_defeated %s, OldQuarter_Gym_EventScript_CandleSet%d\n'
                 '\tclearflag FLAG_TEMP_%X\nOldQuarter_Gym_EventScript_CandleSet%d::\n') % (0x11 + i, tr, i + 1, 0x11 + i, i + 1)
    body += '\treturn\n\n'
    for i in range(len(CATHEDRAL)):
        body += ('OldQuarter_Gym_EventScript_LightCandle%d::\n\tgoto_if_unset FLAG_TEMP_%X, OldQuarter_Gym_EventScript_CandleLit\n'
                 '\tclearflag FLAG_TEMP_%X\n\taddobject LOCALID_OLDQ_GYM_CANDLE_%d\n\treturn\n\n') % (i + 1, 0x11 + i, 0x11 + i, i + 1)
    body += 'OldQuarter_Gym_EventScript_CandleLit::\n\treturn\n'
    put_block(p, 'flames', body)


def preview(out):
    frames = [candle_frame(i) for i in range(4)] + [brazier_frame(i) for i in range(4)]
    big = Image.new('RGB', (8 * 20, 20), (30, 26, 24))
    for i, f in enumerate(frames):
        rgba = f.convert('RGBA'); px = rgba.load(); fp = f.load()
        for y in range(16):
            for x in range(16):
                if fp[x, y] == 0:
                    px[x, y] = (0, 0, 0, 0)
        big.paste(rgba, (i * 20 + 2, 2), rgba)
    big.resize((big.width * 6, big.height * 6), Image.NEAREST).save(out)


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    if '--preview' in sys.argv:
        preview(sys.argv[sys.argv.index('--preview') + 1]); sys.exit()
    write_art(); wire_code(); place(); scripts()
