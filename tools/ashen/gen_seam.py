#!/usr/bin/env python3
"""Ashen Requiem: HETTY'S SEAM, the mining minigame (expansion 1.18's StartMining) once a day.

A bg sign on the lone rock at Glassfields 28,84, beside PROSPECTOR HETTY (26,85). From story 12 (the road into the
Glassfields) reading it offers a go at the seam; FLAG_DAILY_ASHEN_SEAM marks today's go. Re-runnable: the script
sits between `@ >>> seam` / `@ <<< seam` in Glassfields/scripts.inc, the bg event is replaced by position.
Run tools/ashen/check_text.py after it."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPJ = os.path.join(ROOT, 'data/maps/Glassfields/map.json')
SCR = os.path.join(ROOT, 'data/maps/Glassfields/scripts.inc')
X, Y = 28, 84
LABEL = 'Glassfields_EventScript_Seam'

BLOCK = r'''@ >>> seam (tools/ashen/gen_seam.py)
Glassfields_EventScript_Seam::
	lockall
	goto_if_lt VAR_ASHEN_STORY, 12, Glassfields_EventScript_SeamShut
	goto_if_set FLAG_DAILY_ASHEN_SEAM, Glassfields_EventScript_SeamDone
	msgbox Glassfields_Text_SeamAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_SeamNo
	setflag FLAG_DAILY_ASHEN_SEAM
	msgbox Glassfields_Text_SeamGo, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special StartMining
	releaseall
	end

Glassfields_EventScript_SeamShut::
	msgbox Glassfields_Text_SeamShut, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_EventScript_SeamDone::
	msgbox Glassfields_Text_SeamDone, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_EventScript_SeamNo::
	msgbox Glassfields_Text_SeamNo, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_Text_SeamShut:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A seam of old rock shows through\n"
	.string "the glass crust.$"

Glassfields_Text_SeamAsk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A seam of old rock shows through\n"
	.string "the glass crust. HETTY's hammer\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}and pick lean against it, and a\n"
	.string "chalk note: “ONE GO A DAY. MIND\l"
	.string "THE WALL, IT COMES DOWN.”\p"
	.string "Work the seam?$"

Glassfields_Text_SeamGo:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You take up the hammer.$"

Glassfields_Text_SeamDone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The seam is chipped raw. HETTY's\n"
	.string "note: “ONE GO A DAY.” Tomorrow.$"

Glassfields_Text_SeamNo:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You leave the tools where they\n"
	.string "are.$"

@ <<< seam
'''


def main():
    m = json.load(open(MAPJ))
    bg = [b for b in m['bg_events'] if not (b['x'] == X and b['y'] == Y)]
    bg.append({'type': 'sign', 'x': X, 'y': Y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
               'script': LABEL})
    m['bg_events'] = bg
    with open(MAPJ, 'w') as f:
        json.dump(m, f, indent=2)
        f.write('\n')
    s = open(SCR).read()
    s = re.sub(r'@ >>> seam.*?@ <<< seam\n', '', s, flags=re.S)
    s = s.rstrip('\n') + '\n\n' + BLOCK
    open(SCR, 'w').write(s)
    print('seam at', X, Y)


if __name__ == '__main__':
    main()
