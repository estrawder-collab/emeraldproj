#!/usr/bin/env python3
"""Ashen Requiem: FIELD SKETCHES, a daily side quest for the Cinderhall POKeMON (re-runnable).

NATURALIST WYNNE in the DOCKERS' HALL (SaltgateDocks_Hall) is drawing the new kinds for the Lantern Press's field
guide. Each day she asks to sketch one kind you have caught (any of its forms, picked by the RTC day among the
kinds you've caught) and you show it to her from the party: a prize a day (six rotate), and at 5 / 15 / 30 sketches
an extra (Ability Patch, Gold Bottle Cap, Master Ball). VAR_ASHEN_SKETCHES 0x40DE (was the never-read
VAR_GIFT_UNUSED_1): sketches 0-7, extras paid 8-10, met 15. FLAG_DAILY_ASHEN_SKETCH 0x93F.
Specials in src/ashen_newcomers.c (the kinds table lives there). Run check_text.py after it.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.join(os.path.dirname(__file__), '..', '..'))
import gen_crew  # noqa: E402  (free_spot / put_person)

HALL = 'SaltgateDocks_Hall'
LID = 'LOCALID_SKETCH_WYNNE'
SCRIPT = 'EventScript_AshenSketch'


def sub_once(path, anchor, add, marker):
    s = open(path).read()
    if marker in s:
        return
    assert anchor in s, (path, anchor)
    s = s.replace(anchor, anchor + add, 1)
    open(path, 'w').write(s)


def plumbing():
    p = 'include/constants/vars.h'
    s = open(p).read()
    if 'VAR_ASHEN_SKETCHES' not in s:
        a = re.search(r'#define VAR_GIFT_UNUSED_1 .*\n', s).group(0)
        s = s.replace(a, a + '#define VAR_ASHEN_SKETCHES                               0x40DE // Ashen Requiem: FIELD SKETCHES (count 0-7, extras 8-10, met 15; VAR_GIFT_UNUSED_1 was never read)\n')
        open(p, 'w').write(s)
    p = 'src/event_data.c'
    s = open(p).read()
    s = s.replace('    VarSet(VAR_GIFT_UNUSED_1, 0);\n', '')   # the clear-wonder-card path must not wipe the sketches
    open(p, 'w').write(s)
    p = 'include/constants/flags.h'
    s = open(p).read()
    s = s.replace('#define FLAG_UNUSED_0x93F                           (DAILY_FLAGS_START + 0x1F) // Unused Flag',
                  '#define FLAG_DAILY_ASHEN_SKETCH                     (DAILY_FLAGS_START + 0x1F) // Ashen Requiem: FIELD SKETCHES, one a day')
    open(p, 'w').write(s)
    sub_once('data/event_scripts.s', '\t.include "data/scripts/ashen_crew.inc"\n',
             '\t.include "data/scripts/ashen_sketch.inc"\n', 'ashen_sketch.inc')
    sub_once('data/specials.inc', '\tdef_special AshenNewcomersCaught\n',
             '\tdef_special AshenSketchToday\n\tdef_special AshenSketchPartyHas\n\tdef_special AshenSketchAdd\n',
             'AshenSketchToday')
    p = 'src/ashen_newcomers.c'
    s = open(p).read()
    if 'AshenSketchToday' not in s:
        s = s.replace('#include "pokemon.h"\n', '#include "pokemon.h"\n#include "rtc.h"\n#include "string_util.h"\n#include "constants/vars.h"\n', 1)
        s += C_CODE
        open(p, 'w').write(s)


# First version only: the specials now live (and were changed) in src/ashen_newcomers.c; main() adds this block only if it is missing.
C_CODE = r'''
// Ashen Requiem: FIELD SKETCHES (tools/ashen/gen_sketch.py). NATURALIST WYNNE sketches one caught kind a day.
static bool32 KindCaught(u32 kind, u32 *firstCaught)
{
    u32 j;
    for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
    {
        u32 species = sAshenNewcomerKinds[kind][j];
        if (species != SPECIES_NONE && GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
        {
            if (firstCaught)
                *firstCaught = species;
            return TRUE;
        }
    }
    return FALSE;
}

// special AshenSketchToday: VAR_RESULT = today's kind (an index into the kinds) among the caught ones, 0xFF if none;
// STR_VAR_1 = the first of its forms you've caught
void AshenSketchToday(void)
{
    u32 i, n = AshenNewcomersCount(), pick, species = SPECIES_NONE;

    gSpecialVar_Result = 0xFF;
    if (n == 0)
        return;
    RtcCalcLocalTime();
    pick = (gLocalTime.days * 7u + 3) % n;
    for (i = 0; i < ARRAY_COUNT(sAshenNewcomerKinds); i++)
    {
        if (!KindCaught(i, &species))
            continue;
        if (pick-- == 0)
        {
            gSpecialVar_Result = i;
            StringCopy(gStringVar1, GetSpeciesName(species));
            return;
        }
    }
}

// special AshenSketchPartyHas: VAR_0x8004 = kind -> VAR_RESULT = TRUE if a party POKeMON (not an egg) is any of its forms
void AshenSketchPartyHas(void)
{
    u32 i, j, kind = gSpecialVar_0x8004;

    gSpecialVar_Result = FALSE;
    if (kind >= ARRAY_COUNT(sAshenNewcomerKinds))
        return;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        for (j = 0; j < ARRAY_COUNT(sAshenNewcomerKinds[0]); j++)
            if (species != SPECIES_NONE && species == sAshenNewcomerKinds[kind][j])
                gSpecialVar_Result = TRUE;
    }
}

// special AshenSketchAdd: one more sketch. VAR_0x8005 = the new count, VAR_0x8006 = the day's prize (0-5),
// VAR_RESULT = the extra now due (1 at 5, 2 at 15, 3 at 30 sketches; 0 none), marked paid
void AshenSketchAdd(void)
{
    static const u8 sAt[] = {5, 15, 30};
    u32 v = VarGet(VAR_ASHEN_SKETCHES), count = v & 0xFF, i;

    if (count < 255)
        count++;
    gSpecialVar_0x8005 = count;
    gSpecialVar_0x8006 = (count - 1) % 6;
    gSpecialVar_Result = 0;
    for (i = 0; i < ARRAY_COUNT(sAt); i++)
    {
        if (count >= sAt[i] && !(v & (1 << (8 + i))))
        {
            v |= 1 << (8 + i);
            gSpecialVar_Result = i + 1;
            break;
        }
    }
    VarSet(VAR_ASHEN_SKETCHES, (v & ~0xFF) | count | (1 << 15));
}
'''

SCRIPT_INC = r'''@ Ashen Requiem: FIELD SKETCHES (tools/ashen/gen_sketch.py). NATURALIST WYNNE, the DOCKERS' HALL, Saltgate.
EventScript_AshenSketch::
	lock
	faceplayer
	goto_if_unset FLAG_DAILY_ASHEN_SKETCH, EventScript_AshenSketch_Ask
	msgbox EventScript_AshenSketch_Text_Tomorrow, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_Ask::
	call_if_set FLAG_REQUIEM_BURN, EventScript_AshenSketch_Burn
	call_if_set FLAG_REQUIEM_SEAL, EventScript_AshenSketch_Seal
	special AshenSketchToday
	goto_if_eq VAR_RESULT, 0xFF, EventScript_AshenSketch_None
	copyvar VAR_0x8004, VAR_RESULT
	call_if_unset_sketch_met
	msgbox EventScript_AshenSketch_Text_Today, MSGBOX_DEFAULT
	special AshenSketchPartyHas
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSketch_NotHere
	msgbox EventScript_AshenSketch_Text_Drawing, MSGBOX_DEFAULT
	setflag FLAG_DAILY_ASHEN_SKETCH
	special AshenSketchAdd
	copyvar VAR_0x8009, VAR_RESULT
	buffernumberstring STR_VAR_2, VAR_0x8005
	msgbox EventScript_AshenSketch_Text_Done, MSGBOX_DEFAULT
	switch VAR_0x8006
	case 0, EventScript_AshenSketch_Prize0
	case 1, EventScript_AshenSketch_Prize1
	case 2, EventScript_AshenSketch_Prize2
	case 3, EventScript_AshenSketch_Prize3
	case 4, EventScript_AshenSketch_Prize4
	goto EventScript_AshenSketch_Prize5

EventScript_AshenSketch_Prize0::
	giveitem ITEM_RARE_CANDY
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize1::
	giveitem ITEM_PP_UP
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize2::
	giveitem ITEM_NUGGET
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize3::
	giveitem ITEM_RARE_CANDY, 2
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize4::
	giveitem ITEM_ABILITY_CAPSULE
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize5::
	giveitem ITEM_BOTTLE_CAP
	goto EventScript_AshenSketch_Extra

EventScript_AshenSketch_Extra::
	goto_if_eq VAR_0x8009, 0, EventScript_AshenSketch_End
	msgbox EventScript_AshenSketch_Text_Extra, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8009, 1, EventScript_AshenSketch_Extra1
	goto_if_eq VAR_0x8009, 2, EventScript_AshenSketch_Extra2
	giveitem ITEM_MASTER_BALL
	goto EventScript_AshenSketch_End
EventScript_AshenSketch_Extra1::
	giveitem ITEM_ABILITY_PATCH
	goto EventScript_AshenSketch_End
EventScript_AshenSketch_Extra2::
	giveitem ITEM_GOLD_BOTTLE_CAP
EventScript_AshenSketch_End::
	release
	end

EventScript_AshenSketch_NotHere::
	msgbox EventScript_AshenSketch_Text_NotHere, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_None::
	msgbox EventScript_AshenSketch_Text_None, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_Burn::
	msgbox EventScript_AshenSketch_Text_Burn, MSGBOX_DEFAULT
	return

EventScript_AshenSketch_Seal::
	msgbox EventScript_AshenSketch_Text_Seal, MSGBOX_DEFAULT
	return
'''

TEXTS = {
    'Today': ["I'm WYNNE. I draw for the LANTERN PRESS: a field guide to the new kinds.",
              "Today's page wants a {STR_VAR_1}, or anything in its line. Have you one with you?"],
    'Drawing': ["Oh, hold still... there. The ridge of the back, the way it stands.",
                "Nobody drew these before the ASHFALL. Nobody had the chance.",
                "My notes go in your POKéDEX as well. Press SELECT on its page for what HALCYON's entry leaves out."],
    'Done': ["That's {STR_VAR_2} pages now. Take this for your trouble."],
    'Extra': ["And the PRESS sent a little something for every few pages. Here."],
    'NotHere': ["Not in your party? Bring one in your team and I'll draw it. I'm here all day."],
    'Tomorrow': ["Today's page is drawn. Come back tomorrow: there's always another one to sketch."],
    'None': ["I'm WYNNE. I draw the new kinds for the LANTERN PRESS's field guide.",
             "Catch one of them, the ones HAWSER on the quay talks about, and show me. I'll draw it.",
             "Whatever you catch, my notes on it are in your POKéDEX. Press SELECT on its page."],
    'Burn': ["Since the burn the guide has a new chapter: what lives in the ash. I mean to finish it."],
    'Seal': ["Since the seal the PRESS wants the guide for schools. Children should know these by name."],
}


def wrap_text(label, pages):
    import gen_halls
    return gen_halls.text_block(label, pages)


def main():
    plumbing()
    body = SCRIPT_INC.replace('\tcall_if_unset_sketch_met\n', '')
    out = [body]
    for k, pages in TEXTS.items():
        out.append(wrap_text('EventScript_AshenSketch_Text_' + k, pages))
    open('data/scripts/ashen_sketch.inc', 'w').write('\n'.join(out) + '\n')
    x, y = gen_crew.put_person(HALL, LID, 'OBJ_EVENT_GFX_ARTIST', SCRIPT)
    print(f'WYNNE at {HALL} {x},{y}')


if __name__ == '__main__':
    main()
