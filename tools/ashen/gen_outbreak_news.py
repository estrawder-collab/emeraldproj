#!/usr/bin/env python3
"""Ashen Requiem: PRESS NEWSBOYS (round 20; re-runnable). One in Rustline, Lanternrow, the Brineworks, the Skyway and the
Spire shouts the day's MASS OUTBREAK (src/ashen_outbreak.c, special AshenOutbreakBuffer). Shared script
EventScript_AshenNewsboy in data/scripts/ashen_cafe.inc's sibling ashen_news.inc."""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
SPOTS = [('Rustline', (22, 15)), ('Lanternrow', (24, 9)), ('Brineworks', (22, 14)), ('Skyway', (18, 10)), ('HalcyonSpire', (16, 16))]


def main():
    for m, t in SPOTS:
        gl.place(m, 'LOCALID_NEWSBOY_' + gl.re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper(), 'OBJ_EVENT_GFX_BOY_2', t, 'EventScript_AshenNewsboy')
    s = '@ Ashen Requiem: PRESS NEWSBOYS (tools/ashen/gen_outbreak_news.py).\n\n'
    s += 'EventScript_AshenNewsboy::\n\tlock\n\tfaceplayer\n'
    # 1 Jan 2027: on 12 March the memorial edition (gen_ashfall_day.py writes AshenNews_Ashfall)
    s += '\tspecial AshenAshfallDay\n\tgoto_if_eq VAR_RESULT, TRUE, AshenNews_Ashfall\n'
    s += '\tspecial AshenOutbreakBuffer\n'
    s += '\tgoto_if_eq VAR_RESULT, FALSE, AshenNews_Quiet\n\tmsgbox AshenNews_Text_Swarm, MSGBOX_DEFAULT\n\tgoto AshenNews_Code\n\n'
    s += 'AshenNews_Quiet::\n\tmsgbox AshenNews_Text_Quiet, MSGBOX_DEFAULT\n'
    # round 22: page four's HALCYON NET code (src/ashen_daily_code.c)
    s += 'AshenNews_Code::\n\tspecial AshenDailyCodeBuffer\n\tmsgbox AshenNews_Text_Code, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
    s += text('AshenNews_Text_Code', ['And page four\'s HALCYON NET code today is {STR_VAR_3}! Type it at any PC under PASSWORDS. Folk say it opens a supply locker: {STR_VAR_2}!'])
    s += text('AshenNews_Text_Swarm', ['EXTRA, EXTRA! The LANTERN PRESS wildlife desk reports a swarm of {STR_VAR_1} on {STR_VAR_2}!',
                                       'Get out there before it moves on! Swarms only last the day.'])
    s += text('AshenNews_Text_Quiet', ['Quiet day at the PRESS. No swarms reported. Come back tomorrow, there\'s always tomorrow!'])
    open('data/scripts/ashen_news.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    if 'ashen_news.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_cafe.inc"\n',
                        '\t.include "data/scripts/ashen_cafe.inc"\n\t.include "data/scripts/ashen_news.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    print('newsboys written')


if __name__ == '__main__':
    main()
