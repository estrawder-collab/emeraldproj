#!/usr/bin/env python3
"""Ashen Requiem: THE LOST RECIPES, a side quest (round 35; re-runnable; after gen_treasure.py, then gen_cafe.py and
gen_journal.py).

MARGO's mother ran the first LANTERN cafe. The night of the ASHFALL her recipe box went into a courier's satchel with the rest
of the Press's papers, and the cards were scattered along the roads. Six cards in satchels (LOCALID_RECIPE_<MAP>,
hidden with FLAG_TEMP_15 once taken) on WITHERED WALK, the GLASSFIELDS, the OLD HIGHWAY, FLOODGATE ROAD, HOLLOW WOOD and
PYLON WALK. MARGO (THE LAST LANTERN, Lanternrow_Hall) pays for each card brought back, and every second card puts a new
dish on her board: CINDER TEA (prize money x1.5), SALT PIE (battle EVs x2), HEARTH BREAD (hidden abilities in the wild,
1 in 4); see src/ashen_meals.c. All six: MUNCHLAX lv 25 holding LEFTOVERS.
VAR_ASHEN_RECIPES (0x408F, aliases vanilla VAR_DEVON_CORP_3F_STATE): paid 0-5, found 8-13, done 14, started 15.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'recipes'
VAR, HIDE = 'VAR_ASHEN_RECIPES', 'FLAG_TEMP_15'
# i, map, target cell, card, line in MARGO's mother's hand
CARDS = [
    (0, 'WitheredWalk', (45, 16), 'SMOKED TEA LEAVES', '"Dry them over the kiln door, never on it. Burnt is not smoked."'),
    (1, 'Glassfields', (33, 60), 'CINDER TEA', '"A spoon of honey for every trainer who comes in broke. They pay you back."'),
    (2, 'OldHighway', (80, 14), 'SEA SALT CRUST', '"Salt from the BRINEWORKS pans. Rub it in, then rest the dough an hour."'),
    (3, 'FloodgateRoad', (66, 3), 'SALT PIE', '"Heavy enough to train on. The dockers ate three each."'),
    (4, 'HollowWood', (8, 10), 'HEARTH STARTER', '"Feed it every morning. It is older than MARGO."'),
    (5, 'PylonWalk', (46, 8), 'HEARTH BREAD', '"Bake it slow. Wild things come out of the woods for the smell, the odd ones too."'),
]
REWARDS = ['ITEM_RARE_CANDY', 'ITEM_BIG_MUSHROOM', 'ITEM_PP_UP', 'ITEM_RARE_CANDY, 2', 'ITEM_BIG_MUSHROOM', 'ITEM_ABILITY_CAPSULE']
DISHES = {2: ('CINDER TEA', 'Trainers will pay you half again for a beating.'),
          4: ('SALT PIE', 'Your POKéMON train twice as hard on it.'),
          6: ('HEARTH BREAD', 'Wild POKéMON with rare abilities come out for the smell.')}
ROAD = {'WitheredWalk': 'WITHERED WALK', 'Glassfields': 'the GLASSFIELDS', 'OldHighway': 'the OLD HIGHWAY',
        'FloodgateRoad': 'FLOODGATE ROAD', 'HollowWood': 'HOLLOW WOOD', 'PylonWalk': 'PYLON WALK'}


def lid(m):
    return 'LOCALID_RECIPE_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    if 'VAR_ASHEN_RECIPES' not in s:
        a = '#define VAR_DEVON_CORP_3F_STATE                          0x408F\n'
        assert a in s
        s = s.replace(a, a + '#define VAR_ASHEN_RECIPES                                0x408F // Ashen Requiem: THE LOST RECIPES (paid 0-5, found 8-13, done 14, started 15; only Devon Corp 3F used it)\n')
        open(p, 'w').write(s)
    p = 'data/event_scripts.s'; s = open(p).read()
    inc = '\t.include "data/scripts/ashen_recipes.inc"\n'
    if inc not in s:
        a = '\t.include "data/scripts/ashen_cafe.inc"\n'
        assert a in s
        s = s.replace(a, a + inc); open(p, 'w').write(s)
    p = 'tools/ashen/gen_journal.py'; s = open(p).read()
    if 'THE LOST RECIPES' not in s:
        a = "        ('THE NIGHT SCHOOL',"
        assert a in s
        s = s.replace(a, "        ('THE LOST RECIPES', 'goto_if_eq VAR_ASHEN_RECIPES, 0,', ['{STR_VAR_1} of MARGO\\'s 6 recipe cards found.'], 'setvar VAR_0x8004, 26\\n\\tspecial AshenLedgerCount\\n\\tbuffernumberstring STR_VAR_1, VAR_RESULT'),\n" + a, 1)
        b = '    case 25: r = AshenLedgerBits(VarGet(VAR_ASHEN_SCHOOL), 6); break;\n'
        assert b in s
        s = s.replace(b, b + '    case 26: r = AshenLedgerBits(VarGet(VAR_ASHEN_RECIPES) >> 8, 6); break;\n', 1)
        open(p, 'w').write(s)


def main():
    plumbing()
    for i, m, target, name, line in CARDS:
        L = lid(m)
        gl.place(m, L, 'OBJ_EVENT_GFX_ITEM_BALL', target, '%s_EventScript_Recipe' % m)
        gs.set_flag(m, L, HIDE)
        P, T = '%s_EventScript_Recipe' % m, '%s_Text_Recipe' % m
        b = '%s_OnTransitionRecipe::\n' % m + bit(8 + i, '%s_OnTransitionRecipeHide' % m)
        b += '\tclearflag %s\n\treturn\n%s_OnTransitionRecipeHide::\n\tsetflag %s\n\treturn\n\n' % (HIDE, m, HIDE)
        b += P + '::\n\tlock\n\tplayse SE_SELECT\n' + setbit(8 + i)
        b += '\tremoveobject %s\n\tsetflag %s\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (L, HIDE, T)
        b += text(T, [BLUE + 'Inside the satchel, between soot-black ledgers: a recipe card. "%s," in a careful hand.' % name,
                      BLUE + 'Underneath: %s It is signed "MUM - THE LANTERN."' % line])
        gs.put_block(m, b)
        gs.add_transition(m, '%s_OnTransitionRecipe' % m)
        print('%-14s card at %s' % (m, [(o['x'], o['y']) for o in json.load(open('data/maps/%s/map.json' % m))['object_events'] if o.get('local_id') == L]))

    # MARGO's side: called at the top of EventScript_AshenCafe
    S, T = 'EventScript_AshenRecipes', 'AshenRecipes_Text'
    s = '@ Ashen Requiem: THE LOST RECIPES (tools/ashen/gen_recipes.py). VAR_ASHEN_RECIPES: paid 0-5, found 8-13, done 14, started 15.\n\n'
    s += S + 'Check::\n' + bit(14, S + 'Ret')
    s += bit(15, S + 'Pay')
    s += setbit(15) + '\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % T
    s += S + 'Pay::\n'
    for i in range(6):
        s += bit(8 + i, None, S + 'Skip%d' % i) + bit(i, S + 'Skip%d' % i)
        s += setbit(i) + '\tmsgbox %sGot%d, MSGBOX_DEFAULT\n\tgiveitem %s\n' % (T, i, REWARDS[i])
        s += '\tcall %sDish\n' % S
        s += S + 'Skip%d::\n' % i
    s += bit(0) + '\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n\tgoto_if_ne VAR_RESULT, 6, %sRet\n' % S
    s += '\tmsgbox %sAll, MSGBOX_DEFAULT\n\tgivemon SPECIES_MUNCHLAX, 25, ITEM_LEFTOVERS\n' % T
    s += '\tgoto_if_eq VAR_RESULT, MON_CANT_GIVE, %sNoRoom\n' % S
    s += setbit(14) + '\tplayfanfare MUS_OBTAIN_ITEM\n\tmessage %sGotMunchlax\n\twaitmessage\n\twaitfanfare\n' % T
    s += '\tmsgbox %sAfterAll, MSGBOX_DEFAULT\n' % T
    s += S + 'Ret::\n\treturn\n\n'
    s += S + 'NoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\treturn\n\n' % T
    # a new dish on every second card paid
    s += S + 'Dish::\n\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, 6\n\tspecial AshenBitCount\n' % VAR
    for n in DISHES:
        s += '\tgoto_if_eq VAR_RESULT, %d, %sDish%d\n' % (n, S, n)
    s += '\treturn\n'
    for n, (dish, what) in DISHES.items():
        s += '%sDish%d::\n\tplayse SE_SUCCESS\n\tmsgbox %sDish%d, MSGBOX_DEFAULT\n\treturn\n' % (S, n, T, n)
    s += '\n'
    s += text(T + 'Intro', ['MARGO: Before you order... you go out on the roads more than anyone who eats here.',
                            'MARGO: My mum ran the first LANTERN, before the ASHFALL. Her recipe box went out that night in a PRESS courier\'s satchel, with everything else they could carry.',
                            'MARGO: The courier never made it. If you find her cards out there, bring them to me. Every two I get back, there\'s a new dish on the board.'])
    for i, m, target, name, line in CARDS:
        s += text(T + 'Got%d' % i, ['MARGO: That\'s her writing. %s. Found it on %s?' % (name, ROAD[m]),
                                    'MARGO: I\'ve not seen this card in eight years. Here, for your trouble.'])
    for n, (dish, what) in DISHES.items():
        s += text(T + 'Dish%d' % n, ['MARGO: That\'s both halves of it. I can make her %s again! %s' % (dish, what),
                                     'MARGO: It\'s on the board from now on.'])
    s += text(T + 'All', ['MARGO: That\'s the whole box. Every card she wrote.',
                          'MARGO: The old LANTERN kept a MUNCHLAX in the kitchen to finish the scraps. This is her great-grandson. He eats more than you do. Take him.'])
    s += text(T + 'GotMunchlax', [BLUE + 'The LANTERN\'s MUNCHLAX joined you!'])
    s += text(T + 'AfterAll', ['MARGO: Mum would have liked you. She liked anyone who came back.'])
    s += text(T + 'NoRoom', ['MARGO: Your team\'s full up. Make room and I\'ll hand him over.'])
    open('data/scripts/ashen_recipes.inc', 'w').write(s)
    print('recipes written')


if __name__ == '__main__':
    main()
