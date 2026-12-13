#!/usr/bin/env python3
"""Ashen Requiem: the main cast's own sprites (re-runnable; run from the repo root, after the map generators).

WREN, CORIN, ILSE, MARA, MAELIS and AUREL used vanilla characters as they were. Each now has
  - a battle picture TRAINER_PIC_ASHEN_<NAME> (graphics/trainers/front_pics/ashen_<name>.png): the base picture's
    pixels in a new palette (rules below, by hue), and
  - an overworld sprite OBJ_EVENT_GFX_ASHEN_<NAME>: the base sprite's frames (same pic table) on its own palette
    OBJ_EVENT_PAL_TAG_ASHEN_<NAME> (graphics/object_events/palettes/ashen_<name>.pal = the shared NPC palette with the
    character's clothes and hair entries replaced).
Then every map object, trainer and Circuit entry of the character is pointed at the new graphics.
  WREN   rust-orange work jacket and cap, auburn hair, brown work trousers (OW base: Picnicker)
  CORIN  ash-grey cap, ember-red shirt (Youngster)
  ILSE   Lantern Press ink-navy robe, lantern-gold headband (Expert F)
  MARA   Halcyon white and teal (Anabel)
  MAELIS ash-grey Covenant robe with crimson, black hair (Channeler / Hex Maniac)
  AUREL  charcoal suit with gold, pale hair, teal tie (Steven)
"""
import colorsys, glob, json, re
from PIL import Image

G = 'graphics/'
CAST = {
    'WREN': dict(pic='school_kid_m', base_pic='SCHOOL_KID_M', ow='picnicker', owsym='Picnicker', owpal='npc_3', base_gfx='BOY_2',
                 rules=[(lambda h, s, v: 0.5 < h < 0.72 and v > 0.45, lambda h, s, v: (0.055, min(1, s * 1.1 + 0.1), v * 0.95)),
                        (lambda h, s, v: 0.5 < h < 0.72, lambda h, s, v: (0.03, 0.55, v * 1.1 + 0.08)),
                        (lambda h, s, v: 0.1 < h < 0.2 and s < 0.5, lambda h, s, v: (0.6, 0.15, v * 0.55))],
                 ow_map={8: (242, 152, 84), 9: (196, 94, 44), 10: (92, 36, 18), 11: (170, 80, 44), 12: (112, 44, 26), 13: (58, 20, 12),
                         5: (176, 140, 104), 6: (130, 96, 68), 7: (74, 50, 36)}),
    'CORIN': dict(pic='youngster', base_pic='YOUNGSTER', ow='camper', owsym='Camper', owpal='npc_3', base_gfx='YOUNGSTER',
                  rules=[(lambda h, s, v: 0.5 < h < 0.72, lambda h, s, v: (0.6, s * 0.12, v * 0.8)),
                         (lambda h, s, v: 0.11 < h < 0.2 and s > 0.4, lambda h, s, v: (0.995, 0.72, v * 0.82)),
                         (lambda h, s, v: 0.11 < h < 0.2, lambda h, s, v: (0.0, 0.5, v * 0.7))],
                  ow_map={8: (204, 204, 210), 9: (142, 142, 154), 10: (64, 64, 78), 5: (112, 112, 124), 6: (80, 80, 92), 7: (48, 48, 58)}),
    'ILSE': dict(pic='expert_f', base_pic='EXPERT_F', ow='old_woman', owsym='OldWoman', owpal='npc_3', base_gfx='EXPERT_F',
                 rules=[(lambda h, s, v: s < 0.12 and v > 0.55, lambda h, s, v: (0.62, 0.38, 0.22 + v * 0.5)),
                        (lambda h, s, v: (h > 0.93 or h < 0.03) and s > 0.4, lambda h, s, v: (0.12, 0.7, min(1, v * 1.05))),
                        (lambda h, s, v: 0.5 < h < 0.72, lambda h, s, v: (0.08, s * 0.5, v * 0.55))],
                 ow_map={5: (222, 222, 230), 6: (170, 170, 182), 7: (110, 110, 124), 8: (98, 118, 170), 9: (58, 72, 120), 10: (30, 38, 72),
                         11: (236, 232, 220), 12: (196, 190, 178)}),
    'MARA': dict(pic='salon_maiden_anabel', base_pic='SALON_MAIDEN_ANABEL', ow='woman_4', owsym='Woman4', owpal='npc_1',
                 base_gfx='ANABEL',
                 rules=[(lambda h, s, v: 0.7 < h < 0.92 and v > 0.7, lambda h, s, v: (0.5, s * 0.35, min(1, v * 1.05))),
                        (lambda h, s, v: 0.7 < h < 0.92, lambda h, s, v: (0.49, s * 0.9, v * 0.85))],
                 ow_map={11: (236, 232, 214), 12: (200, 192, 162), 13: (124, 118, 96), 5: (244, 250, 248), 6: (112, 200, 194), 7: (40, 104, 106)}),
    'MAELIS': dict(pic='channeler_frlg', base_pic='CHANNELER_FRLG', ow='woman_5', owsym='Woman5', owpal='npc_2', base_gfx='HEX_MANIAC',
                   rules=[(lambda h, s, v: 0.25 < h < 0.55, lambda h, s, v: (0.7, s * 0.25, v * 0.42)),
                          (lambda h, s, v: 0.7 < h < 0.95, lambda h, s, v: (0.0, s * 0.15 + 0.05, v * 0.75)),
                          (lambda h, s, v: s < 0.12 and v > 0.6, lambda h, s, v: (0.08, 0.06, v * 0.82))],
                   ow_map={11: (72, 66, 76), 12: (40, 36, 44), 13: (16, 12, 18), 8: (216, 208, 204), 9: (160, 152, 148), 10: (150, 52, 30),
                           5: (242, 142, 62), 6: (192, 92, 42), 7: (110, 50, 24)}),
    'AUREL': dict(pic='steven', base_pic='STEVEN', ow='devon_employee', owsym='DevonEmployee', owpal='npc_2', base_gfx='STEVEN',
                  rules=[(lambda h, s, v: 0.7 < h < 0.92, lambda h, s, v: (0.12, 0.68, min(1, v * 1.1))),
                         (lambda h, s, v: (h > 0.93 or h < 0.03) and s > 0.4, lambda h, s, v: (0.5, 0.6, v * 0.85)),
                         (lambda h, s, v: 0.5 < h < 0.7 and s < 0.35 and v > 0.5, lambda h, s, v: (0.1, 0.08, min(1, v * 1.05)))],
                  ow_map={11: (228, 228, 234), 12: (176, 176, 190), 13: (90, 90, 104), 8: (112, 112, 124), 9: (76, 76, 88), 10: (36, 36, 46),
                          5: (92, 202, 192), 6: (40, 150, 146), 7: (20, 80, 80)}),
}
SKIN = {1, 2, 3, 4}
# objects whose local id doesn't carry the name (the League's re-cast vanilla scenes)
EXTRA = {('EverGrandeCity_ChampionsRoom', 'LOCALID_CHAMPIONS_ROOM_WALLACE'): 'AUREL',
         ('EverGrandeCity_ChampionsRoom', 'LOCALID_CHAMPIONS_ROOM_RIVAL'): 'ILSE',
         ('EverGrandeCity_ChampionsRoom', 'LOCALID_CHAMPIONS_ROOM_BIRCH'): 'MARA',
         ('EverGrandeCity_HallOfFame', 'LOCALID_HALL_OF_FAME_WALLACE'): 'ILSE'}
PALTAG0 = 0x1170


def hsv(c): return colorsys.rgb_to_hsv(*(x / 255 for x in c))


def rgb(h, s, v): return tuple(max(0, min(255, int(round(x * 255)))) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def readpal(p):
    l = open(p).read().replace('\r', '').split('\n'); n = int(l[2])
    return [tuple(int(x) for x in l[3 + i].split()) for i in range(n)]


def writepal(p, cols):
    open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def camel(n): return n.capitalize()


def make_art():
    for n, d in CAST.items():
        pic = Image.open(G + 'trainers/front_pics/%s.png' % d['pic'])
        pp = pic.getpalette()[:48]
        pal = [tuple(pp[i * 3:i * 3 + 3]) for i in range(16)]
        used = set(pic.getdata())
        new = list(pal)
        for i, c in enumerate(pal):
            if i == 0 or i in SKIN or i not in used: continue
            h, s, v = hsv(c)
            for pred, f in d['rules']:
                if pred(h, s, v):
                    new[i] = rgb(*f(h, s, v)); break
        # (the battle pictures used to be these recolours; gen_cast_portraits.py now draws them from scratch)
        opal = readpal(G + 'object_events/palettes/%s.pal' % d['owpal'])
        for i, c in d['ow_map'].items():
            opal[i] = c
        writepal(G + 'object_events/palettes/ashen_%s.pal' % n.lower(), opal)


def sub_once(s, a, b, path):
    assert s.count(a) == 1, (path, a[:60])
    return s.replace(a, b)


def wire_code():
    names = list(CAST)
    # trainer pics
    p = 'include/constants/trainers.h'; s = open(p).read()
    if 'TRAINER_PIC_ASHEN_WREN' not in s:
        s = sub_once(s, '    TRAINER_PIC_COUNT,\n', ''.join('    TRAINER_PIC_ASHEN_%s,\n' % n for n in names) + '    TRAINER_PIC_COUNT,\n', p)
        open(p, 'w').write(s)
    p = 'src/data/graphics/trainers.h'; s = open(p).read()
    if 'gTrainerFrontPic_AshenWren' not in s:
        decl = ''.join('const u32 gTrainerFrontPic_Ashen%s[] = INCGFX_U32("graphics/trainers/front_pics/ashen_%s.png", ".4bpp.smol");\n'
                       'const u16 gTrainerPalette_Ashen%s[] = INCGFX_U16("graphics/trainers/front_pics/ashen_%s.png", ".gbapal");\n'
                       % (camel(n), n.lower(), camel(n), n.lower()) for n in names)
        a = 'const u32 gTrainerFrontPic_SalonMaidenAnabel[]'
        s = sub_once(s, a, '// Ashen Requiem: the cast (tools/ashen/gen_cast_sprites.py)\n' + decl + a, p)
        a = '    [TRAINER_PIC_SALON_MAIDEN_ANABEL] =\n'
        rows = ''.join('    [TRAINER_PIC_ASHEN_%s] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_Ashen%s, gTrainerPalette_Ashen%s),\n    },\n'
                       % (n, camel(n), camel(n)) for n in names)
        s = sub_once(s, a, rows + a, p)
        open(p, 'w').write(s)
    # overworld: gfx ids, palette tags, palettes, graphics infos, pointers
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_WREN' not in s:
        s = sub_once(s, '    NUM_OBJ_EVENT_GFX,\n};', ''.join('    OBJ_EVENT_GFX_ASHEN_%s,\n' % n for n in names) + '    NUM_OBJ_EVENT_GFX,\n};', p)
        tags = ''.join('#define OBJ_EVENT_PAL_TAG_ASHEN_%-8s 0x%04X // Ashen Requiem (gen_cast_sprites.py)\n' % (n, PALTAG0 + i) for i, n in enumerate(names))
        a = '// Used as a placeholder follower graphic\n'
        s = sub_once(s, a, tags + a, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics.h'; s = open(p).read()
    if 'gObjectEventPal_AshenWren' not in s:
        a = 'const u16 gObjectEventPal_Npc1[]'
        s = sub_once(s, a, ''.join('const u16 gObjectEventPal_Ashen%s[] = INCGFX_U16("graphics/object_events/palettes/ashen_%s.pal", ".gbapal");\n'
                                    % (camel(n), n.lower()) for n in names) + a, p)
        open(p, 'w').write(s)
    p = 'src/event_object_movement.c'; s = open(p).read()
    if 'OBJ_EVENT_PAL_TAG_ASHEN_WREN' not in s:
        a = '    {gObjectEventPal_Npc1,                  OBJ_EVENT_PAL_TAG_NPC_1},\n'
        s = sub_once(s, a, a + ''.join('    {gObjectEventPal_Ashen%s, OBJ_EVENT_PAL_TAG_ASHEN_%s},\n' % (camel(n), n) for n in names), p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info.h'; s = open(p).read()
    if 'gObjectEventGraphicsInfo_AshenWren' not in s:
        add = '\n// Ashen Requiem: the cast (tools/ashen/gen_cast_sprites.py): the base sprite\'s frames on the character\'s palette\n'
        for n in names:
            d = CAST[n]
            m = re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{\n(.*?)\n\};' % d['owsym'], s, re.S)
            body = re.sub(r'\.paletteTag = \w+,', '.paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_%s,' % n, m.group(1))
            body = re.sub(r'\.reflectionPaletteTag = \w+,', '.reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,', body)
            add += 'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Ashen%s = {\n%s\n};\n\n' % (camel(n), body)
        s = s.rstrip('\n') + '\n' + add
        open(p, 'w').write(s)
    # keep every cast struct in step with its base sprite (bases can change between runs)
    s = open(p).read()
    for n in names:
        d = CAST[n]
        m = re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{\n(.*?)\n\};' % d['owsym'], s, re.S)
        body = re.sub(r'\.paletteTag = \w+,', '.paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_%s,' % n, m.group(1))
        body = re.sub(r'\.reflectionPaletteTag = \w+,', '.reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,', body)
        s = re.sub(r'(const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Ashen%s = \{\n).*?(\n\};)' % camel(n),
                   lambda mm: mm.group(1) + body + mm.group(2), s, count=1, flags=re.S)
    open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics_info_pointers.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_WREN' not in s:
        decl = ''.join('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Ashen%s;\n' % camel(n) for n in names)
        a = 'const struct ObjectEventGraphicsInfo *const gObjectEventGraphicsInfoPointers[NUM_OBJ_EVENT_GFX] = {\n'
        s = sub_once(s, a, decl + '\n' + a, p)
        a = '    [OBJ_EVENT_GFX_BOY_2] ='
        s = sub_once(s, a, ''.join('    [OBJ_EVENT_GFX_ASHEN_%s] = &gObjectEventGraphicsInfo_Ashen%s,\n' % (n, camel(n)) for n in names) + a, p)
        open(p, 'w').write(s)


def wire_data():
    # map objects whose local id names the character (and the epilogue / scene copies)
    n_obj = 0
    for f in sorted(glob.glob('data/maps/*/map.json')):
        j = json.load(open(f)); ch = False
        for o in j.get('object_events', []):
            lid = str(o.get('local_id', '')).upper()
            extra = EXTRA.get((f.split('/')[2], lid))
            for n, d in CAST.items():
                if (n in lid or n == extra) and o['graphics_id'] in ('OBJ_EVENT_GFX_' + d['base_gfx'], 'OBJ_EVENT_GFX_ASHEN_' + n):
                    if o['graphics_id'] != 'OBJ_EVENT_GFX_ASHEN_' + n:
                        o['graphics_id'] = 'OBJ_EVENT_GFX_ASHEN_' + n; ch = True; n_obj += 1
        if ch:
            open(f, 'w').write(json.dumps(j, indent=2) + '\n')
    # trainers named after the character
    p = 'src/data/trainers.party'; s = open(p).read()
    pics = {'School Kid M': 'WREN', 'Youngster': 'CORIN', 'Expert F': 'ILSE', 'Salon Maiden Anabel': 'MARA', 'Channeler Frlg': 'MAELIS', 'Steven': 'AUREL'}
    n_tr = 0
    def fix(m):
        nonlocal n_tr
        name, pic = m.group(2), m.group(4)
        if name in CAST and pics.get(pic) == name:
            n_tr += 1
            return m.group(1) + 'Pic: Ashen %s' % name.capitalize()
        return m.group(0)
    s = re.sub(r'(=== \w+ ===\nName: (\w+)\nClass: (.*)\n)Pic: (.*)', fix, s)
    open(p, 'w').write(s)
    # Ashen Circuit foes
    p = 'src/data/ashen_circuit.h'; s = open(p).read()
    for n, d in CAST.items():
        s = re.sub(r'OBJ_EVENT_GFX_%s,(\s+// %s\b)' % (d['base_gfx'], n), r'OBJ_EVENT_GFX_ASHEN_%s,\1' % n, s)
    open(p, 'w').write(s)
    print('map objects', n_obj, 'trainers', n_tr)


if __name__ == '__main__':
    make_art()
    wire_code()
    wire_data()
    import subprocess, sys
    subprocess.run([sys.executable, 'tools/ashen/gen_cast_portraits.py'], check=True)
