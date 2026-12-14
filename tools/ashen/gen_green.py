#!/usr/bin/env python3
"""Ashen Requiem: GREEN AGAIN, a mid-game side quest (re-runnable; run after the other placers).

SEEDKEEPER ALBA kept OKONKWO's seed bank through the fire. From FERN's soil report (story 11) she hands out SITRUS seeds
and asks for one to be planted in the soil beds of six burn-zone places; none of those beds starts out with a Sitrus, so a
Sitrus growing there is the player's own. Each time she is visited she LOGS every place that has a Sitrus growing at that
moment (planted, sprouted, flowering or bearing), so a tree picked later still counts. All six logged: MIRACLE SEED,
BIG ROOT and Rare Candy x3.
A new mechanic: berry planting, which the game had but nothing asked for.
  WITHERED WALK (berry planter by the dead grove)     HOLLOW ROAD (village beds + by the dead lake)
  GLASSFIELDS (the soil by the rest stop)             PYLON WALK (the soil by the pond)
  FLOODGATE ROAD (the two berry rows)                 SPIRE ROAD (the pilgrims' pond, the sealed tomb)
State: VAR_ASHEN_LETTERS' free bits (the letters use 0-6): 8-13 places logged, 14 done, 15 started. Specials in
src/ashen_letters.c (AshenGreen*), the tree table in src/data/ashen_green.h. Scripts between `@ >>> green` / `@ <<< green`.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_letters as gl
import gen_strays as gs

text = gl.text
TAG = 'green'
gs.TAG = TAG

ALBA = ('Gardenshade', 'OBJ_EVENT_GFX_WOMAN_1', (19, 17))
AREAS = [('WitheredWalk', 'WITHERED WALK', 'the berry planter by the dead grove'),
         ('Glassfields', 'the GLASSFIELDS', 'the soil by the rest stop'),
         ('FloodgateRoad', 'FLOODGATE ROAD', 'the two berry rows by the levee'),
         ('HollowRoad', 'HOLLOW ROAD', 'the village beds or the dead lake shore'),
         ('PylonWalk', 'PYLON WALK', 'the soil by the pond'),
         ('SpireRoad', 'SPIRE ROAD', 'the pilgrims\' pond or the sealed tomb')]


def trees(m):
    j = json.load(open('data/maps/%s/map.json' % m))
    return [o['trainer_sight_or_berry_tree_id'] for o in j['object_events'] if 'BERRY_TREE' in o.get('graphics_id', '')]


def plumbing():
    rows = []
    for m, _, _ in AREAS:
        t = trees(m)
        assert t, m
        rows.append('    {%s, BERRY_TREE_NONE},' % ', '.join(t))
    width = max(len(trees(m)) for m, _, _ in AREAS) + 1
    open('src/data/ashen_green.h', 'w').write(
        '// Ashen Requiem: GREEN AGAIN (tools/ashen/gen_green.py). The berry trees of each of the six places, BERRY_TREE_NONE-ended.\n'
        '#define BERRY_TREE_NONE 0   // no berry tree uses id 0\n'
        'static const u8 sAshenGreenTrees[%d][%d] =\n{\n%s\n};\n' % (len(AREAS), width, '\n'.join(rows)))
    p = 'src/ashen_letters.c'
    s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: GREEN AGAIN .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    s = s.rstrip('\n') + '''

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: GREEN AGAIN (tools/ashen/gen_green.py). VAR_ASHEN_LETTERS bits 8-13 = places logged, 14 done, 15 started.
#include "berry.h"
#include "item.h"
#include "constants/berry.h"
#include "constants/items.h"
#include "data/ashen_green.h"

#define GREEN_SHIFT 8
#define GREEN_DONE  (1 << 14)
#define GREEN_START (1 << 15)

// VAR_RESULT = 0 not started, 1 started, 2 done
void AshenGreenState(void)
{
    u16 v = VarGet(VAR_ASHEN_LETTERS);
    gSpecialVar_Result = (v & GREEN_DONE) ? 2 : ((v & GREEN_START) ? 1 : 0);
}

// VAR_0x8004 = 1 start, 2 done
void AshenGreenSet(void)
{
    VarSet(VAR_ASHEN_LETTERS, VarGet(VAR_ASHEN_LETTERS) | (gSpecialVar_0x8004 == 2 ? GREEN_DONE : GREEN_START));
}

static bool32 AshenGreenGrowing(u32 area)
{
    u32 i, berry = ItemIdToBerryType(ITEM_SITRUS_BERRY);
    for (i = 0; sAshenGreenTrees[area][i] != BERRY_TREE_NONE; i++)
    {
        u32 id = sAshenGreenTrees[area][i], stage = GetStageByBerryTreeId(id);
        if (GetBerryTypeByBerryTreeId(id) == berry && stage != BERRY_STAGE_NO_BERRY)
            return TRUE;
    }
    return FALSE;
}

// Logs every place with a Sitrus growing now. VAR_RESULT = places logged in all, VAR_0x8005 = newly logged this visit,
// VAR_0x8006 = the first place still missing (6 if none).
void AshenGreenSurvey(void)
{
    u32 i, n = 0, fresh = 0, v = VarGet(VAR_ASHEN_LETTERS);
    for (i = 0; i < ARRAY_COUNT(sAshenGreenTrees); i++)
    {
        if (!((v >> (GREEN_SHIFT + i)) & 1) && AshenGreenGrowing(i))
        {
            v |= 1 << (GREEN_SHIFT + i);
            fresh++;
        }
    }
    VarSet(VAR_ASHEN_LETTERS, v);
    gSpecialVar_0x8006 = ARRAY_COUNT(sAshenGreenTrees);
    for (i = 0; i < ARRAY_COUNT(sAshenGreenTrees); i++)
    {
        if ((v >> (GREEN_SHIFT + i)) & 1)
            n++;
        else if (gSpecialVar_0x8006 == ARRAY_COUNT(sAshenGreenTrees))
            gSpecialVar_0x8006 = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = fresh;
}
'''
    open(p, 'w').write(s)
    p = 'data/specials.inc'
    s = open(p).read()
    if 'AshenGreenState' not in s:
        s = s.replace('\tdef_special AshenStakeSet\n', '\tdef_special AshenStakeSet\n\tdef_special AshenGreenState\n'
                      '\tdef_special AshenGreenSet\n\tdef_special AshenGreenSurvey\n', 1)
        assert 'AshenGreenState' in s
        open(p, 'w').write(s)


def main():
    plumbing()
    m, gfx, target = ALBA
    S, T = '%s_EventScript_GreenAlba' % m, '%s_Text_GreenAlba' % m
    gl.place(m, 'LOCALID_GREEN_ALBA', gfx, target, S)
    b = '%s::\n\tlock\n\tfaceplayer\n\tgoto_if_lt VAR_ASHEN_STORY, 11, %sEarly\n\tspecial AshenGreenState\n' % (S, S)
    b += '\tgoto_if_eq VAR_RESULT, 2, %sDone\n\tgoto_if_eq VAR_RESULT, 0, %sIntro\n' % (S, S)
    b += '\tspecial AshenGreenSurvey\n\tgoto_if_eq VAR_RESULT, 6, %sPay\n' % S
    b += '\tbuffernumberstring STR_VAR_1, VAR_RESULT\n'
    b += '\tgoto_if_eq VAR_0x8005, 0, %sNothingNew\n' % S
    b += '\tplayse SE_RG_CARD_FLIP\n\tmsgbox %sLogged, MSGBOX_DEFAULT\n\tgoto %sHint\n\n' % (T, S)
    b += '%sNothingNew::\n\tmsgbox %sCount, MSGBOX_DEFAULT\n' % (S, T)
    b += '%sHint::\n\tcheckitem ITEM_SITRUS_BERRY\n\tgoto_if_eq VAR_RESULT, FALSE, %sMoreSeeds\n' % (S, S)
    b += '%sHintPlace::\n' % S
    for i in range(6):
        b += '\tgoto_if_eq VAR_0x8006, %d, %sHint%d\n' % (i, S, i)
    b += '\trelease\n\tend\n\n'
    for i in range(6):
        b += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, i, T, i)
    b += '%sMoreSeeds::\n\tmsgbox %sMoreSeeds, MSGBOX_DEFAULT\n\tgiveitem ITEM_SITRUS_BERRY, 3\n\tgoto %sHintPlace\n\n' % (S, T, S)
    b += '%sEarly::\n\tmsgbox %sEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += '%sIntro::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n\tgiveitem ITEM_SITRUS_BERRY, 6\n' % (S, T)
    b += '\tsetvar VAR_0x8004, 1\n\tspecial AshenGreenSet\n\tmsgbox %sPlaces, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%sPay::\n\tmsgbox %sPay, MSGBOX_DEFAULT\n\tgiveitem ITEM_MIRACLE_SEED\n\tgiveitem ITEM_BIG_ROOT\n' % (S, T)
    b += '\tgiveitem ITEM_RARE_CANDY, 3\n\tsetvar VAR_0x8004, 2\n\tspecial AshenGreenSet\n\tmsgbox %sPaid, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += text(T + 'Early', ['ALBA: I keep the seed bank for the lab. Nothing to plant in yet. The soil isn\'t ready, '
                            'or we aren\'t.'])
    b += text(T + 'Intro', [
        'ALBA: You brought FERN the soil report. So you know: it was never the fire that killed the ground. It was what '
        'came after.',
        'I kept OKONKWO\'s seed bank through all of it. SITRUS. Hardy, and nothing out there grows it now.',
        'Plant one in the soil beds of six places for me. When you visit, I\'ll log every place where a SITRUS is growing. '
        'If you pick it later, it still counts.'])
    b += text(T + 'Places', ['ALBA: ' + '; '.join('%s, %s' % (n, w) for _, n, w in AREAS) + '.',
                             'Talk to soft soil to plant a berry from your BAG.'])
    b += text(T + 'Logged', ['ALBA: You\'ve been planting! I\'ve logged it. {STR_VAR_1} of 6 places are green again.'])
    b += text(T + 'Count', ['ALBA: {STR_VAR_1} of 6 places logged so far. Nothing new is growing since you were last here.'])
    for i, (_, n, w) in enumerate(AREAS):
        b += text(T + 'Hint%d' % i, ['ALBA: Next, try %s: %s.' % (n, w)])
    b += text(T + 'MoreSeeds', ['ALBA: Out of seeds? Here, the bank can spare a few more.'])
    b += text(T + 'Pay', ['ALBA: All six. Six places with something green that wasn\'t planted by HALCYON.',
                          'I\'ll plant the last of the bank here in GARDENSHADE. Take these. They grow things.'])
    b += text(T + 'Paid', ['ALBA: When it rains, go and look at them. It\'s the best thing in CINDERHALL.'])
    b += text(T + 'Done', ['ALBA: The SITRUS out on the roads are spreading. Birds carry the seeds now. That\'s how it starts.'])
    gs.put_block(m, b)
    print('green again: ALBA + %d places' % len(AREAS))


if __name__ == '__main__':
    main()
