#!/usr/bin/env python3
"""Ashen Requiem: the trainer-spotted ! / ? / heart / !! / X bubbles (graphics/field_effects/pics/emotion_*.png, emote_x.png).

Vanilla: white halo, black frame, white fill, black glyph, on May's / NPC_1's palette. Ours: own palette
(graphics/object_events/palettes/ashen_emote.pal, OBJ_EVENT_PAL_TAG_ASHEN_EMOTE 0x1179; trainer_see.c's two templates
point at it): soot halo, charcoal frame, parchment fill, ember glyph with a dark-ember drop shadow, heart in ember red.
Pixels are read from git REV, so a re-run starts from the vanilla art. Also does the C plumbing (idempotent).
"""
import io, os, subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REV = 'c54e470b'
NAMES = ['emotion_exclamation', 'emotion_question', 'emotion_heart', 'emotion_double_exclamation', 'emote_x']
HALO, FRAME, FILL, GLYPH, SHADE, HEART, HEART_HI = 11, 15, 14, 12, 13, 5, 6
PAL = [(115, 197, 164), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (200, 64, 44), (246, 140, 96), (0, 0, 0),
       (0, 0, 0), (0, 0, 0), (0, 0, 0), (92, 80, 72), (226, 104, 40), (150, 62, 30), (238, 224, 194), (40, 30, 26)]
PALFILE = os.path.join(ROOT, 'graphics/object_events/palettes/ashen_emote.pal')


def vanilla(path):
    return Image.open(io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'show', '%s:%s' % (REV, path)])))


def recolor(im):
    w, h = im.size
    px = [[im.getpixel((x, y)) for x in range(w)] for y in range(h)]
    # outside = transparent cells reachable from the border
    out = set()
    st = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while st:
        x, y = st.pop()
        if (x, y) in out or not (0 <= x < w and 0 <= y < h) or px[y][x] != 0:
            continue
        out.add((x, y))
        st += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    nb = lambda x, y: [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    nb8 = lambda x, y: [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
    halo = {(x, y) for y in range(h) for x in range(w) if px[y][x] == 14 and any(p in out or not (0 <= p[0] < w and 0 <= p[1] < h) for p in nb8(x, y))}
    frame = {(x, y) for y in range(h) for x in range(w) if px[y][x] == 15 and any(p in halo for p in nb(x, y))}
    new = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            v = px[y][x]
            if (x, y) in halo:
                new[y][x] = HALO
            elif (x, y) in frame:
                new[y][x] = FRAME
            elif v == 15:
                new[y][x] = GLYPH
            elif v == 14:
                new[y][x] = FILL
            elif v == 5:
                new[y][x] = HEART
            else:
                new[y][x] = v
    # drop shadow one pixel right/down of the glyph on the fill; a highlight on the heart's top-left
    for y in range(h):
        for x in range(w):
            g = lambda xx, yy: 0 <= xx < w and 0 <= yy < h and new[yy][xx] == GLYPH
            if new[y][x] == FILL and (g(x - 1, y) or g(x, y - 1)) and not g(x + 1, y) and not g(x, y + 1):
                new[y][x] = SHADE
    o = Image.new('P', (w, h), 0)
    o.putpalette([v for c in PAL for v in c])
    for y in range(h):
        for x in range(w):
            o.putpixel((x, y), new[y][x])
    return o


def sub(path, old, new):
    s = open(path).read()
    if new in s:
        return
    assert old in s, (path, old)
    open(path, 'w').write(s.replace(old, new, 1))


def plumbing():
    with open(PALFILE, 'w') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in PAL))
    sub(os.path.join(ROOT, 'include/constants/event_objects.h'),
        '#define OBJ_EVENT_PAL_TAG_ASHEN_RAFT     0x1178 // Ashen Requiem (gen_raft_sprite.py)\n',
        '#define OBJ_EVENT_PAL_TAG_ASHEN_RAFT     0x1178 // Ashen Requiem (gen_raft_sprite.py)\n'
        '#define OBJ_EVENT_PAL_TAG_ASHEN_EMOTE    0x1179 // Ashen Requiem (gen_emotes.py)\n')
    sub(os.path.join(ROOT, 'src/data/object_events/object_event_graphics.h'),
        'const u16 gObjectEventPal_AshenClerk[]',
        'const u16 gObjectEventPal_AshenEmote[] = INCGFX_U16("graphics/object_events/palettes/ashen_emote.pal", ".gbapal");\n'
        'const u16 gObjectEventPal_AshenClerk[]')
    sub(os.path.join(ROOT, 'src/event_object_movement.c'),
        '    {gObjectEventPal_AshenNurse, OBJ_EVENT_PAL_TAG_ASHEN_NURSE},\n',
        '    {gObjectEventPal_AshenNurse, OBJ_EVENT_PAL_TAG_ASHEN_NURSE},\n'
        '    {gObjectEventPal_AshenEmote, OBJ_EVENT_PAL_TAG_ASHEN_EMOTE},\n')
    p = os.path.join(ROOT, 'src/trainer_see.c')
    s = open(p).read()
    for tmpl, old in (('sSpriteTemplate_ExclamationQuestionMark', 'OBJ_EVENT_PAL_TAG_MAY'), ('sSpriteTemplate_HeartIcon', 'OBJ_EVENT_PAL_TAG_NPC_1')):
        i = s.index('static const struct SpriteTemplate %s =' % tmpl)
        j = s.index('};', i)
        s = s[:i] + s[i:j].replace('.paletteTag = %s,' % old, '.paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_EMOTE, // Ashen Requiem') + s[j:]
    open(p, 'w').write(s)


def main(preview=None):
    plumbing()
    ims = []
    for n in NAMES:
        path = 'graphics/field_effects/pics/%s.png' % n
        o = recolor(vanilla(path))
        o.save(os.path.join(ROOT, path))
        ims.append(o)
    if preview:
        bg = Image.new('RGB', (16 * len(ims) + 8, 24), (150, 140, 120))
        for i, o in enumerate(ims):
            rgb = o.convert('RGBA')
            rgb.putdata([(r, g, b, 0 if (r, g, b) == PAL[0] else 255) for r, g, b, a in rgb.get_flattened_data()])
            bg.paste(rgb, (4 + 16 * i, 4), rgb)
        bg.resize((bg.width * 8, bg.height * 8), Image.NEAREST).save(preview)
    print('emotes done')


if __name__ == '__main__':
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
