#!/usr/bin/env python3
"""Ashen Requiem: clinic medics, shop clerks and the starter-choice screen in our colours (re-runnable from git REV).

NURSE and MART_EMPLOYEE overworld sprites get palettes of their own (OBJ_EVENT_PAL_TAG_ASHEN_NURSE 0x1176 /
_CLERK 0x1177, made from npc_1.pal), so every clinic and mart of ours shows them:
  medic  auburn hair, sage-green clinic scrubs (the Lantern Press runs the clinics).
  clerk  dark hair, brown shop apron.
The starter screen (graphics/starter_choose/tiles.png, two palettes): the bag is ILSE's ink-navy case with a brass
clasp, the grass is dry, ash-dulled straw like the burn zone.
"""
import io, subprocess
from PIL import Image

REV = '716f1639'
NPC = 'graphics/object_events/palettes/npc_1.pal'
PEOPLE = {
    'NURSE': ('Nurse', 'ashen_nurse', 0x1176, {5: (176, 98, 66), 6: (128, 64, 44), 7: (80, 38, 26),
                                               8: (172, 210, 186), 9: (110, 160, 136), 10: (52, 92, 78)}),
    'CLERK': ('MartEmployee', 'ashen_clerk', 0x1177, {8: (176, 124, 82), 9: (128, 86, 56), 10: (72, 46, 30),
                                                       11: (112, 92, 72), 12: (78, 62, 48), 13: (44, 34, 26)}),
}


def git_bytes(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout
def readpal(t):
    l = t.replace('\r', '').split('\n'); return [tuple(int(x) for x in l[3 + i].split()) for i in range(int(l[2]))]
def writepal(p, cols):
    open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def people():
    base = readpal(git_bytes(NPC).decode())
    ev = open('include/constants/event_objects.h').read()
    gr = open('src/data/object_events/object_event_graphics.h').read()
    mv = open('src/event_object_movement.c').read()
    gi = open('src/data/object_events/object_event_graphics_info.h').read()
    for key, (sym, pal, tag, m) in PEOPLE.items():
        cols = list(base)
        for i, c in m.items(): cols[i] = c
        writepal('graphics/object_events/palettes/%s.pal' % pal, cols)
        T = 'OBJ_EVENT_PAL_TAG_ASHEN_%s' % key
        camel = 'Ashen' + key.capitalize()
        if T not in ev:
            a = '#define OBJ_EVENT_PAL_TAG_ASHEN_AUREL    0x1175 // Ashen Requiem (gen_cast_sprites.py)\n'
            assert a in ev
            ev = ev.replace(a, a + '#define %-32s 0x%X // Ashen Requiem (gen_clinic_people.py)\n' % (T, tag))
        if 'gObjectEventPal_%s[]' % camel not in gr:
            a = 'const u16 gObjectEventPal_AshenAurel[]'
            i = gr.index(a); j = gr.index('\n', i) + 1
            gr = gr[:j] + 'const u16 gObjectEventPal_%s[] = INCGFX_U16("graphics/object_events/palettes/%s.pal", ".gbapal");\n' % (camel, pal) + gr[j:]
        if '{gObjectEventPal_%s, %s},' % (camel, T) not in mv:
            a = '    {gObjectEventPal_AshenAurel, OBJ_EVENT_PAL_TAG_ASHEN_AUREL},\n'
            assert a in mv
            mv = mv.replace(a, a + '    {gObjectEventPal_%s, %s},\n' % (camel, T))
        i = gi.index('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = {' % sym)
        j = gi.index('};', i)
        blk = gi[i:j]
        import re
        blk = re.sub(r'\.paletteTag = \w+,', '.paletteTag = %s,' % T, blk, count=1)
        gi = gi[:i] + blk + gi[j:]
    open('include/constants/event_objects.h', 'w').write(ev)
    open('src/data/object_events/object_event_graphics.h', 'w').write(gr)
    open('src/event_object_movement.c', 'w').write(mv)
    open('src/data/object_events/object_event_graphics_info.h', 'w').write(gi)


def lerp(a, b, t): return tuple(int(round(a[k] + (b[k] - a[k]) * t)) for k in range(3))


def starter_screen():
    p = 'graphics/starter_choose/tiles.png'
    im = Image.open(io.BytesIO(git_bytes(p)))
    pal = im.getpalette()[:96]
    cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(32)]
    # the bag: tan leather 1-6 -> ink navy, strap browns 6/8 -> dark navy; folder blues 9/10/14 -> ember report folder
    bag = {1: (150, 168, 214), 2: (112, 132, 184), 3: (86, 104, 156), 4: (66, 82, 128), 5: (48, 60, 100), 6: (36, 44, 76),
           8: (24, 28, 50), 9: (226, 132, 60), 10: (130, 64, 30), 14: (180, 96, 44), 7: (58, 74, 96)}
    for i, c in bag.items(): cols[i] = c
    # the grass: greens -> dry straw dulled with ash
    for i in range(16, 32):
        c = cols[i]
        if c == (255, 255, 0): continue
        lum = (0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) / 255
        cols[i] = lerp((60, 50, 36), (226, 206, 150), min(1, lum * 1.05))
    flat = []
    for c in cols: flat += list(c)
    im.putpalette(flat)          # 32 entries, like vanilla: a 256-entry palette overwrote BG palette 14 (the label text)
    im.save(p)


if __name__ == '__main__':
    people(); starter_screen(); print('clinic people + starter screen written')
