@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).

Meridian_4F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_4F_OnTransition
	.byte 0

Meridian_4F_OnTransition:
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_VARRICK, Meridian_4F_OnTransitionEnd
	setobjectxyperm LOCALID_MERIDIAN_VARRICK, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_VARRICK, MOVEMENT_TYPE_FACE_LEFT
Meridian_4F_OnTransitionEnd:
	end

Meridian_4F_EventScript_Varrick::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_VARRICK, Meridian_4F_EventScript_VarrickAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_4F_EventScript_VarrickSeal
	msgbox Meridian_4F_Text_VarrickBurn, MSGBOX_DEFAULT
	goto Meridian_4F_EventScript_VarrickBattle
Meridian_4F_EventScript_VarrickSeal:
	msgbox Meridian_4F_Text_VarrickSeal, MSGBOX_DEFAULT
Meridian_4F_EventScript_VarrickBattle:
	trainerbattle_no_intro TRAINER_MERIDIAN_VARRICK, Meridian_4F_Text_VarrickWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_VARRICK
	msgbox Meridian_4F_Text_VarrickWin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_VARRICK, Meridian_4F_Movement_StepAside
	waitmovement 0
	setobjectxyperm LOCALID_MERIDIAN_VARRICK, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_VARRICK, MOVEMENT_TYPE_FACE_LEFT
	release
	end

Meridian_4F_EventScript_VarrickAgain:
	msgbox Meridian_4F_Text_VarrickAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_4F_EventScript_VarrickNo
	cleartrainerflag TRAINER_MERIDIAN_VARRICK
	trainerbattle_no_intro TRAINER_MERIDIAN_VARRICK, Meridian_4F_Text_VarrickWin
	msgbox Meridian_4F_Text_VarrickWin, MSGBOX_DEFAULT
	release
	end

Meridian_4F_EventScript_VarrickNo:
	release
	end

Meridian_4F_Movement_StepAside:
	walk_right
	face_left
	step_end

Meridian_4F_Text_VarrickBurn:
	.string "VARRICK: I cleared the airspace\n"
	.string "that night. No news crews, no\l"
	.string "rescue flights. Halcyon's orders.\p"
	.string "Nobody filmed the stack. Nobody\n"
	.string "saw it until morning. Now the\l"
	.string "smoke is all anybody sees.\p"
	.string "Dragons are made to fly into\n"
	.string "fire. Show me you are too.$"

Meridian_4F_Text_VarrickSeal:
	.string "VARRICK: I cleared the airspace\n"
	.string "that night. No news crews, no\l"
	.string "rescue flights. Halcyon's orders.\p"
	.string "The LANTERN PRESS flies its own\n"
	.string "drone over the seal now. Every\l"
	.string "day. I gave them my flight codes.\p"
	.string "One last flight with the old\n"
	.string "crew. Ready?$"

Meridian_4F_Text_VarrickWin:
	.string "VARRICK: Hah! The sky's yours.\n"
	.string "The roof's above. He's waiting.$"

Meridian_4F_Text_VarrickAgain:
	.string "VARRICK: The skies are open now.\n"
	.string "Want another run through them?$"

