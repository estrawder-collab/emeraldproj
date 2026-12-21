#!/usr/bin/env python3
"""Ashen Requiem: THE LAST LANTERN CAFE (round 20; re-runnable). MARGO's soup cart in Lanternrow sells four meals; each
gives a field buff for some steps (src/ashen_meals.c): EMBER STEW Exp. x1.5 (600 steps, ¥1200), LUCKY HONEY CAKE four
more shiny rolls (300, ¥3000), PEPPER BROTH twice the wild spawns (400, ¥800), GLASS CRUMBLE catch odds x1.5 (400,
¥1500). One meal at a time; a new one replaces the old. The start menu's field notes show the meal and steps left.
Shared scripts in data/scripts/ashen_cafe.inc; MARGO's object + `@ >>> cafe` block in Lanternrow."""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
M = 'Lanternrow'
gs.TAG = 'cafe'
MEALS = [(1, 'EMBER STEW', 1200, 'Exp.'), (2, 'HONEY CAKE', 3000, 'shiny'), (3, 'PEPPER BROTH', 800, 'swarm'),
         (4, 'GLASS CRUMBLE', 1500, 'catch'),
         # round 35: on the board once THE LOST RECIPES (gen_recipes.py) has given MARGO 2 / 4 / 6 cards
         (5, 'CINDER TEA', 1000, 'money'), (6, 'SALT PIE', 1500, 'evs'), (7, 'HEARTH BREAD', 2000, 'hidden')]
UNLOCK = {5: 2, 6: 4, 7: 6}


def main():
    import json
    if not any(o.get('local_id') == 'LOCALID_CAFE_MARGO' for o in json.load(open('data/maps/Lanternrow_Hall/map.json'))['object_events']):
        gl.place(M, 'LOCALID_CAFE_MARGO', 'OBJ_EVENT_GFX_WOMAN_2', (21, 11), 'EventScript_AshenCafe')   # (she moved into THE LAST LANTERN, round 32)
    s = '@ Ashen Requiem: THE LAST LANTERN CAFE (tools/ashen/gen_cafe.py).\n\n'
    s += 'EventScript_AshenCafe::\n\tlock\n\tfaceplayer\n\tmsgbox AshenCafe_Text_Hello, MSGBOX_DEFAULT\n'
    s += '\tcall EventScript_AshenRecipesCheck\n'
    s += '\tspecial AshenMealStatus\n\tgoto_if_eq VAR_RESULT, 0, AshenCafe_Menu\n'
    s += '\tmsgbox AshenCafe_Text_StillFull, MSGBOX_DEFAULT\n'
    s += 'AshenCafe_Menu::\n\tshowmoneybox 19, 0\n\tmessage AshenCafe_Text_What\n\twaitmessage\n'
    s += '\tsetvar VAR_0x8005, VAR_ASHEN_RECIPES\n\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n\tcopyvar VAR_0x8009, VAR_RESULT\n'
    for i, name, price, _ in MEALS:
        if i in UNLOCK:
            s += '\tgoto_if_lt VAR_0x8009, %d, AshenCafe_Skip%d\n' % (UNLOCK[i], i)
        s += '\tdynmultipush AshenCafe_Text_Item%d, %d\n' % (i, i)
        if i in UNLOCK:
            s += 'AshenCafe_Skip%d:\n' % i
    s += '\tdynmultipush AshenCafe_Text_NoThanks, 0\n'
    s += '\tdynmultistack 0, 0, FALSE, 5, FALSE, 1, DYN_MULTICHOICE_CB_NONE\n'
    s += '\tgoto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenCafe_Bye\n'
    for i, name, price, _ in MEALS:
        s += '\tgoto_if_eq VAR_RESULT, %d, AshenCafe_Buy%d\n' % (i, i)
    s += 'AshenCafe_Bye::\n\thidemoneybox\n\tmsgbox AshenCafe_Text_Bye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
    for i, name, price, kind in MEALS:
        s += 'AshenCafe_Buy%d::\n\tcheckmoney %d\n\tgoto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney\n' % (i, price)
        s += '\tremovemoney %d\n\tupdatemoneybox\n\tplayse SE_SHOP\n\twaitse\n\thidemoneybox\n' % price
        s += '\tsetvar VAR_0x8004, %d\n\tspecial AshenMealEat\n' % i
        s += '\tmsgbox AshenCafe_Text_Ate%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % i
    s += 'AshenCafe_NoMoney::\n\thidemoneybox\n\tmsgbox AshenCafe_Text_NoMoney, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
    s += 'EventScript_AshenMealWoreOff::\n\tlockall\n\tmsgbox AshenCafe_Text_WoreOff, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    for i, name, price, kind in MEALS:
        s += 'AshenCafe_Text_Item%d:\n\t.string "%s ¥%d$"\n\n' % (i, name, price)
    s += 'AshenCafe_Text_NoThanks:\n\t.string "No thanks$"\n\n'
    s += text('AshenCafe_Text_Hello', ['MARGO: THE LAST LANTERN! Hot food for people who still go out there. Everything on the board does you a bit of good.'])
    s += text('AshenCafe_Text_StillFull', ['MARGO: Still working off my {STR_VAR_1}, I see. {STR_VAR_2} steps left in you. Order another and it takes over.'])
    s += text('AshenCafe_Text_What', ['MARGO: What\'ll it be?'])
    s += text('AshenCafe_Text_Bye', ['MARGO: Come back hungry.'])
    s += text('AshenCafe_Text_NoMoney', ['MARGO: That\'s not enough, love. I\'d give it away, but the PRESS already eats on credit.'])
    s += text('AshenCafe_Text_Ate1', [BLUE + '{PLAYER} ate the EMBER STEW. Warm all the way down.',
                                      'MARGO: Your POKéMON will learn quicker on that. For the next 600 steps or so.'])
    s += text('AshenCafe_Text_Ate2', [BLUE + '{PLAYER} ate the LUCKY HONEY CAKE.',
                                      'MARGO: My nan swore by it. Odd-coloured POKéMON turn up more for the next 300 steps. Don\'t ask me how.'])
    s += text('AshenCafe_Text_Ate3', [BLUE + '{PLAYER} drank the PEPPER BROTH. The smell clings.',
                                      'MARGO: Wild POKéMON can smell it a mile off. Expect company, for 400 steps.'])
    s += text('AshenCafe_Text_Ate4', [BLUE + '{PLAYER} ate the GLASS CRUMBLE. Crunchy.',
                                      'MARGO: Steady hands after that. Your BALLS catch better for 400 steps.'])
    s += text('AshenCafe_Text_Ate5', [BLUE + '{PLAYER} drank the CINDER TEA. Smoky, with honey.',
                                      'MARGO: Mum\'s recipe. Trainers you beat will cough up half again, for 500 steps.'])
    s += text('AshenCafe_Text_Ate6', [BLUE + '{PLAYER} ate the SALT PIE. It sits like a brick.',
                                      'MARGO: The dockers trained on it. Your POKéMON grow twice as strong from battles for 500 steps.'])
    s += text('AshenCafe_Text_Ate7', [BLUE + '{PLAYER} ate the HEARTH BREAD, still warm.',
                                      'MARGO: Wild POKéMON come out for the smell, the odd ones too. Rare abilities turn up for 400 steps.'])
    s += text('AshenCafe_Text_WoreOff', [BLUE + 'The meal from THE LAST LANTERN has worn off.'])
    open('data/scripts/ashen_cafe.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    if 'ashen_cafe.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_wanted.inc"\n',
                        '\t.include "data/scripts/ashen_wanted.inc"\n\t.include "data/scripts/ashen_cafe.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    print('cafe written')


if __name__ == '__main__':
    main()
