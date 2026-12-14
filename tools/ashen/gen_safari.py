#!/usr/bin/env python3
"""Ashen Requiem: THE PHOTO SAFARI (round 22; re-runnable; after gen_photos.py, which writes Ines's own script).

From story 17 INES (Lanternrow, the Press photo desk) lends you the PRESS CAMERA (ITEM_PRESS_CAMERA 897, key item,
registerable). The PRESS wants pictures of the POKeMON coming back: twelve species, one per stretch of road. Using the
camera snaps the wild POKeMON you face (else the nearest on screen; src/ashen_photos.c AshenCameraSnap). INES pays for
each new photo (Rare Candy / PP Up / Ultra Ball x3, by turns) and with all twelve gives Wide Lens, Scope Lens and an
Ability Patch. A call at the top of her script (Lanternrow_EventScript_InesSafari) does the camera and the payments, then
her own BEFORE quest goes on.
Writes src/data/ashen_safari.h and data/scripts/ashen_safari.inc; Lanternrow block `@ >>> safari`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'safari'
LIST = [('LITLEO', 'SALTGATE DOCKS'), ('PAWNIARD', 'the OLD RAIL BRIDGE'), ('ELEKID', 'the OLD RAIL BRIDGE'),
        ('COTTONEE', 'the WITHERED WALK'), ('HIPPOPOTAS', 'the GLASSFIELDS'), ('ROLYCOLY', 'the GLASSFIELDS'),
        ('SIGILYPH', 'the OLD HIGHWAY'), ('GOTHITA', 'the OLD HIGHWAY'), ('EMOLGA', 'FLOODGATE ROAD'),
        ('DRIFBLIM', 'HOLLOW ROAD'), ('RUFFLET', 'PYLON WALK'), ('TOGETIC', 'SPIRE ROAD')]
PAY = ['ITEM_RARE_CANDY', 'ITEM_PP_UP', 'ITEM_ULTRA_BALL, 3']
M = 'Lanternrow'
P, T = '%s_EventScript_InesSafari' % M, '%s_Text_InesSafari' % M


def main():
    h = ['// Ashen Requiem: the photo safari list (tools/ashen/gen_safari.py)', 'static const struct AshenSafariEntry sAshenSafari[] = {']
    h += ['    {SPECIES_%s, COMPOUND_STRING("%s")},' % (s, w) for s, w in LIST]
    h += ['};']
    open('src/data/ashen_safari.h', 'w').write('\n'.join(h) + '\n')

    s = '@ Ashen Requiem: the PRESS CAMERA (tools/ashen/gen_safari.py)\n\n'
    s += 'EventScript_AshenCamera::\n\tlockall\n\tplayse SE_CLICK\n\twaitse\n\tspecial AshenCameraSnap\n'
    for k, lab in ((0, 'Nothing'), (1, 'New'), (2, 'Other'), (3, 'Again')):
        s += '\tgoto_if_eq VAR_RESULT, %d, AshenCamera_%s\n' % (k, lab)
    s += '\treleaseall\n\tend\n\n'
    for lab in ('Nothing', 'New', 'Other', 'Again'):
        s += 'AshenCamera_%s::\n' % lab
        if lab == 'New':
            s += '\tplayse SE_M_DETECT\n'
        s += '\tmsgbox AshenCamera_Text_%s, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % lab
    s += text('AshenCamera_Text_Nothing', [BLUE + 'Click. Just ash and empty road. There\'s no wild POKeMON close enough to photograph.'])
    s += text('AshenCamera_Text_New', [BLUE + 'Click! A clear shot of {STR_VAR_1}. One for INES\'s list!'])
    s += text('AshenCamera_Text_Other', [BLUE + 'Click! A nice photo of {STR_VAR_1}.'])
    s += text('AshenCamera_Text_Again', [BLUE + 'Click! Another {STR_VAR_1}. INES already has that one.'])
    open('data/scripts/ashen_safari.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    if 'ashen_safari.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_shuttle.inc"\n', '\t.include "data/scripts/ashen_shuttle.inc"\n\t.include "data/scripts/ashen_safari.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)

    def bit(var, b, t=None, f=None):
        r = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (var, b)
        if t: r += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
        if f: r += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
        return r

    b = P + '::\n\tgoto_if_lt VAR_ASHEN_STORY, 17, %sRet\n' % P
    b += bit('VAR_ASHEN_SAFARI', 12, None, P + 'Give')
    b += bit('VAR_ASHEN_SAFARI', 13, P + 'Ret')
    b += '\tsetvar VAR_0x800A, 0\n'
    b += P + 'Loop::\n\tspecial AshenSafariNextUnpaid\n\tgoto_if_eq VAR_RESULT, 0xFF, %sCount\n' % P
    b += '\taddvar VAR_0x800A, 1\n\tcopyvar VAR_0x8009, VAR_RESULT\n\tmsgbox %sPaid, MSGBOX_DEFAULT\n' % T
    for i in range(len(LIST)):
        b += '\tgoto_if_eq VAR_0x8009, %d, %sPay%d\n' % (i, P, i % 3)
    b += '\tgoto %sLoop\n\n' % P
    for k, item in enumerate(PAY):
        b += P + 'Pay%d::\n\tgiveitem %s\n\tgoto %sLoop\n\n' % (k, item, P)
    b += P + 'Count::\n\tgoto_if_eq VAR_0x800A, 0, %sRet\n\tspecial AshenSafariCount\n\tgoto_if_eq VAR_RESULT, %d, %sAll\n' % (P, len(LIST), P)
    b += '\tbuffernumberstring STR_VAR_3, VAR_RESULT\n\tmsgbox %sCount, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Ret::\n\treturn\n\n'
    b += P + 'All::\n\tmsgbox %sAll, MSGBOX_DEFAULT\n\tgiveitem ITEM_WIDE_LENS\n\tgiveitem ITEM_SCOPE_LENS\n\tgiveitem ITEM_ABILITY_PATCH\n' % T
    b += '\tsetvar VAR_0x8005, VAR_ASHEN_SAFARI\n\tsetvar VAR_0x8004, 13\n\tspecial AshenBitSet\n'
    b += '\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Give::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n\tgiveitem ITEM_PRESS_CAMERA\n' % T
    b += '\tsetvar VAR_0x8005, VAR_ASHEN_SAFARI\n\tsetvar VAR_0x8004, 12\n\tspecial AshenBitSet\n'
    b += '\tspecial AshenSafariCount\n\tmsgbox %sHow, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Intro', ['INES: Before you go: the PRESS wants pictures of the POKeMON coming back to the roads. Proof the city\'s alive.',
                            'I can\'t be everywhere. Take my spare camera.'])
    b += text(T + 'How', ['INES: Twelve on my list, one or two for every stretch of road. Face a wild POKeMON and use the camera, from the BAG or SELECT.',
                          'Start with {STR_VAR_1}, on {STR_VAR_2}. I pay for every new one.'])
    b += text(T + 'Paid', ['INES: A {STR_VAR_1}! Sharp, too. Here, for the PRESS archive.'])
    b += text(T + 'Count', ['INES: {STR_VAR_3} of twelve on the wall. Still missing: {STR_VAR_1}, out on {STR_VAR_2}.'])
    b += text(T + 'All', ['INES: All twelve! The whole road, alive again, on one wall. This is going on the front page.',
                          'The PRESS can spare these. Keep the camera.'])
    b += text(T + 'After', ['INES: Keep shooting. Somebody has to remember this part too.'])
    gs.put_block(M, b)
    # call it at the top of Ines's own script
    p = 'data/maps/%s/scripts.inc' % M
    src = open(p).read()
    hook = '%s_EventScript_Ines::\n\tlock\n\tfaceplayer\n' % M
    if hook + '\tcall %s\n' % P not in src:
        assert hook in src
        src = src.replace(hook, hook + '\tcall %s\n' % P, 1)
        open(p, 'w').write(src)
    print('safari written')


if __name__ == '__main__':
    main()
