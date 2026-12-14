#!/usr/bin/env python3
"""Ashen Requiem: GLASSFIELDS DUST STORMS (round 20; re-runnable). By day, about one hour in three, a dust storm blows
through the Glassfields instead of the ash (special AshenDustStormNow, src/ashen_field_embers.c; the weather is chosen on
entering the map). A field sandstorm carries into battle, where Sand Stream's grit particles show it."""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_strays as gs

M = 'Glassfields'
gs.TAG = 'dust'
b = ('%s_OnTransitionDust::\n\tspecial AshenDustStormNow\n\tgoto_if_eq VAR_RESULT, FALSE, %s_OnTransitionDustEnd\n'
     '\tsetweather WEATHER_SANDSTORM\n%s_OnTransitionDustEnd::\n\treturn\n\n') % (M, M, M)
gs.put_block(M, b)
gs.add_transition(M, '%s_OnTransitionDust' % M)
print('dust storms written')
