#!/usr/bin/env python3
"""Ashen Requiem: townsfolk in ash-worn colours (re-runnable).

The four shared NPC palettes (npc_1..4) get ash variants (npc_N_ash.pal): clothes and hair lose most of their colour and
lean warm-grey, skin keeps its tone. event_object_movement.c's AshenObjectPalette hands out the ash variant for the NPC_1-4
tags whenever AshenIsBurnZoneMap() (fieldmap.c: a withered/ash map at 160+ strength, so not after the SEAL, when the burn
zone's people get their colour back, and not in Saltgate / the Spire / Old Rail Bridge). The cast, the player, Pokemon and
the other palette tags are untouched, so the people who matter stand out.
"""
import colorsys

for n in (1, 2, 3, 4):
    src = 'graphics/object_events/palettes/npc_%d.pal' % n
    l = open(src).read().replace('\r', '').split('\n')
    cnt = int(l[2])
    cols = [tuple(int(x) for x in l[3 + i].split()) for i in range(cnt)]
    out = []
    for i, c in enumerate(cols):
        if i == 0 or i == 15:
            out.append(c); continue
        h, s, v = colorsys.rgb_to_hsv(*(x / 255 for x in c))
        if i <= 4:
            s *= 0.85
        else:
            dh = ((0.08 - h + 0.5) % 1) - 0.5
            h, s, v = h + dh * 0.25, s * 0.5, v * 0.9
        out.append(tuple(max(0, min(255, round(x * 255))) for x in colorsys.hsv_to_rgb(h % 1, s, v)))
    open(src.replace('.pal', '_ash.pal'), 'w', newline='\r\n').write(
        'JASC-PAL\n0100\n%d\n' % cnt + ''.join('%d %d %d\n' % c for c in out))
print('wrote npc_1..4_ash.pal')
