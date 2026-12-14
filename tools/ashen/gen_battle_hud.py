#!/usr/bin/env python3
"""Ashen Requiem: battle HP boxes in ash and ember (re-runnable from git REV).

The healthboxes, EXP bar and party ball tray all draw with one sprite palette (ball_status_bar.png's, TAG_HEALTHBOX_PAL),
the HP bar with another (ball_display.png's, TAG_HEALTHBAR_PAL). Only palette entries change, so every picture that
shares a palette gets the same new one (the .4bpp tiles only carry indices).
Vanilla: cream panel, green frame, cyan EXP bar. Now: parchment panel, charcoal-brown frame, ochre trim, slate-blue EXP bar.
Entry 11 is also the healthbox's male symbol (TEXT_DYNAMIC_COLOR_2; 10 = female), so it stays a cool colour: as ember
(round 4) male and female looked the same.
The HP bar keeps green / yellow / red (that is the readable part); its frame turns charcoal.
"""
import io, subprocess
from PIL import Image

REV = 'dc9e39d3'
G = 'graphics/battle_interface/%s.png'
BOX = {2: (238, 228, 206), 3: (208, 192, 166), 4: (190, 148, 94), 5: (132, 114, 104), 6: (88, 72, 66),
       7: (36, 26, 24), 8: (62, 48, 46), 9: (255, 196, 90), 11: (96, 150, 206)}
BAR = {5: (58, 44, 42), 6: (98, 80, 72)}
BOX_FILES = ['ball_status_bar', 'healthbox_singles_player', 'healthbox_singles_opponent', 'healthbox_singles_opponent_large',
             'healthbox_doubles_player', 'healthbox_doubles_opponent', 'healthbox_safari', 'expbar', 'misc', 'misc_frameend',
             'healthbox_doubles_player_frameend', 'healthbox_doubles_player_frameend_bar',
             'healthbox_doubles_opponent_frameend', 'healthbox_doubles_opponent_frameend_bar']
BAR_FILES = ['ball_display', 'hpbar', 'hpbar_anim']


def redo(name, table, ref):
    im = Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (REV, G % name)], capture_output=True,
                                              check=True).stdout))
    if im.mode != 'P': return
    pal = im.getpalette()
    if pal[:48] != ref: return  # a picture on another palette: leave it
    for i, c in table.items(): pal[i * 3:i * 3 + 3] = c
    im.putpalette(pal); im.save(G % name)


def ref_pal(name):
    im = Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (REV, G % name)], capture_output=True,
                                              check=True).stdout))
    return im.getpalette()[:48]


if __name__ == '__main__':
    rb, rh = ref_pal('ball_status_bar'), ref_pal('ball_display')
    for f in BOX_FILES: redo(f, BOX, rb)
    for f in BAR_FILES: redo(f, BAR, rh)
    print('battle HUD palettes written')
