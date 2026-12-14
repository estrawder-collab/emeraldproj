#!/usr/bin/env python3
"""Ashen Requiem: the ROAMING LEGEND (round 17; re-runnable; run after the other people-placing generators).

From story 39 one legendary roams ten routes (src/ashen_roamer.c): SPECTRIER after the Burn, GLASTRIER after the Seal,
lv 70. Each route gets an object LOCALID_ROAMER_<MAP> (OBJ_EVENT_GFX_VAR_D = the species, wandering, FLAG_TEMP_1C hides
it), shown by the route's ON_TRANSITION when AshenRoamerHere. Talking starts the battle (EventScript_AshenRoamer in
data/scripts/ashen_roamer.inc). Caught = gone for good; beaten or fled = it bolts to another route. The DexNav's top
bar shows "SPECIES: ROUTE" while it roams (dexnav.c PrintMapName). VAR_ASHEN_ROAMER = 0x4064 (was VAR_ROUTE105_STATE).
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'roamer'
gs.TAG = TAG
# map, a cell to start looking from (open ground off the main road)
MAPS = [('WitheredWalk', (44, 14)), ('Glassfields', (24, 40)), ('OldHighway', (40, 14)), ('FloodgateRoad', (30, 6)),
        ('HollowRoad', (20, 70)), ('PylonWalk', (30, 15)), ('SpireRoad', (28, 26)), ('NorthReach', (20, 52)),
        ('Mirewood', (18, 34)), ('OldRailBridge', (6, 30))]

INC = '''@ Ashen Requiem: the ROAMING LEGEND (tools/ashen/gen_roamer.py; re-run it rather than editing)
EventScript_AshenRoamer::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenRoamerSeal
	playmoncry SPECIES_SPECTRIER, CRY_MODE_ENCOUNTER
	msgbox EventScript_AshenRoamer_Text_Burn, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_SPECTRIER, 70
	goto EventScript_AshenRoamerFight
EventScript_AshenRoamerSeal::
	playmoncry SPECIES_GLASTRIER, CRY_MODE_ENCOUNTER
	msgbox EventScript_AshenRoamer_Text_Seal, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_GLASTRIER, 70
EventScript_AshenRoamerFight::
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_AshenRoamerCaught
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	special AshenRoamerFled
	fadescreen FADE_FROM_BLACK
	msgbox EventScript_AshenRoamer_Text_Fled, MSGBOX_DEFAULT
	release
	end

EventScript_AshenRoamerCaught::
	special AshenRoamerCaught
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	release
	end

'''


def main():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE105_STATE\s+0x4064 // Unused Var',
               '#define VAR_ASHEN_ROAMER                                 0x4064 // Ashen Requiem: roaming legend (route 0-3, placed 4, caught 5, visited 6)', s)
    assert 'VAR_ASHEN_ROAMER' in s; open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenRoamerHere' not in s:
        s = s.replace('\tdef_special AshenFishPrize\n', '\tdef_special AshenFishPrize\n' + ''.join(
            '\tdef_special AshenRoamer%s\n' % n for n in ('Here', 'Fled', 'Caught')), 1)
        assert 'AshenRoamerHere' in s
    open(p, 'w').write(s)
    inc = INC + text('EventScript_AshenRoamer_Text_Burn', [BLUE + 'A grey horse made of smoke and cinders turns to look at you. Its eyes burn.']) \
              + text('EventScript_AshenRoamer_Text_Seal', [BLUE + 'A white horse stands in a ring of frost. The ash around its hooves has frozen solid.']) \
              + text('EventScript_AshenRoamer_Text_Fled', [BLUE + 'It bolted off and was gone. The DEXNAV will pick up its trail again.'])
    open('data/scripts/ashen_roamer.inc', 'w').write(inc)
    es = open('data/event_scripts.s').read()
    line = '\t.include "data/scripts/ashen_roamer.inc"\n'
    if line not in es:
        anchor = '\t.include "data/scripts/ashen_radio.inc"\n'
        assert anchor in es
        es = es.replace(anchor, anchor + line)
        open('data/event_scripts.s', 'w').write(es)
    for m, target in MAPS:
        lid = 'LOCALID_ROAMER_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, 'OBJ_EVENT_GFX_VAR_D', target, 'EventScript_AshenRoamer')
        gs.set_flag(m, lid, 'FLAG_TEMP_1C')
        import json
        j = json.load(open('data/maps/%s/map.json' % m))
        for o in j['object_events']:
            if o.get('local_id') == lid:
                o['movement_type'] = 'MOVEMENT_TYPE_WANDER_AROUND'
                o['movement_range_x'] = 2
                o['movement_range_y'] = 2
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        gs.add_transition(m, '%s_OnTransitionRoamer' % m)
        blk = '''%(m)s_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, %(m)s_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
%(m)s_OnTransitionRoamerEnd::
	return

''' % {'m': m}
        gs.put_block(m, blk)
    # hooks: the map load and the DexNav bar
    p = 'src/overworld.c'; s = open(p).read()
    if 'AshenRoamerOnMapLoad' not in s:
        s = s.replace('static void AshenSetVisitedTownFlags(void)\n', 'void AshenRoamerOnMapLoad(void); // ashen_roamer.c\n\nstatic void AshenSetVisitedTownFlags(void)\n', 1)
        s = s.replace('    AshenSetVisitedTownFlags();\n    RunOnTransitionMapScript();\n',
                      '    AshenRoamerOnMapLoad();\n    AshenSetVisitedTownFlags();\n    RunOnTransitionMapScript();\n')
        assert s.count('AshenRoamerOnMapLoad();') == 2, s.count('AshenRoamerOnMapLoad();')
        open(p, 'w').write(s)
    p = 'src/dexnav.c'; s = open(p).read()
    if 'AshenRoamerHint' not in s:
        old = '''static void PrintMapName(void)
{
    GetMapName(gStringVar3, GetCurrentRegionMapSectionId(), 0);'''
        new = '''bool32 AshenRoamerHint(u8 *dst); // ashen_roamer.c

static void PrintMapName(void)
{
    // Ashen Requiem: while the legend roams, the bar says where it is instead of this map's name
    if (AshenRoamerHint(gStringVar3) && GetStringWidth(FONT_SMALL_NARROW, gStringVar3, 0) <= 124)
    {
        AddTextPrinterParameterized3(WINDOW_REGISTERED, FONT_SMALL_NARROW, 206 - GetStringWidth(FONT_SMALL_NARROW, gStringVar3, 0),
                                     2, sFontColor_White, 0, gStringVar3);
        CopyWindowToVram(WINDOW_REGISTERED, 3);
        return;
    }
    GetMapName(gStringVar3, GetCurrentRegionMapSectionId(), 0);'''
        assert old in s
        s = s.replace(old, new)
        open(p, 'w').write(s)
    print('roamer written')


if __name__ == '__main__':
    main()
