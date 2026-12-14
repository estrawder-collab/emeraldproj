#!/usr/bin/env python3
"""Ashen Requiem: THUNDERSTORMS (round 21; re-runnable). About one hour in three, day or night, the rain on Floodgate Road
and over the Brineworks turns into a thunderstorm (special AshenThunderNow, src/ashen_field_embers.c; chosen on entering
the map). The field flashes with the vanilla thunderstorm, and the battle flashes too (ashen_battle_ash.c)."""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_strays as gs

gs.TAG = 'storm'
for M in ('FloodgateRoad', 'Brineworks'):
    b = ('%s_OnTransitionStorm::\n\tspecial AshenThunderNow\n\tgoto_if_eq VAR_RESULT, FALSE, %s_OnTransitionStormEnd\n'
         '\tsetweather WEATHER_RAIN_THUNDERSTORM\n%s_OnTransitionStormEnd::\n\treturn\n\n') % (M, M, M)
    gs.put_block(M, b)
    gs.add_transition(M, '%s_OnTransitionStorm' % M)
print('storms written')
