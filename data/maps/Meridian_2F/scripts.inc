@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).

Meridian_2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_2F_OnTransition
	.byte 0

Meridian_2F_OnTransition:
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_MOIRA, Meridian_2F_OnTransitionEnd
	setobjectxyperm LOCALID_MERIDIAN_MOIRA, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_MOIRA, MOVEMENT_TYPE_FACE_LEFT
Meridian_2F_OnTransitionEnd:
	end

Meridian_2F_EventScript_Moira::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_MOIRA, Meridian_2F_EventScript_MoiraAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_2F_EventScript_MoiraSeal
	msgbox Meridian_2F_Text_MoiraBurn, MSGBOX_DEFAULT
	goto Meridian_2F_EventScript_MoiraBattle
Meridian_2F_EventScript_MoiraSeal:
	msgbox Meridian_2F_Text_MoiraSeal, MSGBOX_DEFAULT
Meridian_2F_EventScript_MoiraBattle:
	trainerbattle_no_intro TRAINER_MERIDIAN_MOIRA, Meridian_2F_Text_MoiraWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_MOIRA
	msgbox Meridian_2F_Text_MoiraWin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_MOIRA, Meridian_2F_Movement_StepAside
	waitmovement 0
	setobjectxyperm LOCALID_MERIDIAN_MOIRA, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_MOIRA, MOVEMENT_TYPE_FACE_LEFT
	release
	end

Meridian_2F_EventScript_MoiraAgain:
	msgbox Meridian_2F_Text_MoiraAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_2F_EventScript_MoiraNo
	cleartrainerflag TRAINER_MERIDIAN_MOIRA
	trainerbattle_no_intro TRAINER_MERIDIAN_MOIRA, Meridian_2F_Text_MoiraWin
	msgbox Meridian_2F_Text_MoiraWin, MSGBOX_DEFAULT
	release
	end

Meridian_2F_EventScript_MoiraNo:
	release
	end

Meridian_2F_Movement_StepAside:
	walk_right
	face_left
	step_end

Meridian_2F_Text_MoiraBurn:
	.string "MOIRA: I signed four hundred and\n"
	.string "twelve certificates. Cause of\l"
	.string "death: fire.\p"
	.string "It wasn't fire. It was the CORE,\n"
	.string "and a man who kept it running.\l"
	.string "Now the whole city is the pyre.\p"
	.string "The dead don't care which ending\n"
	.string "you chose. Let's see if you can\l"
	.string "live with it.$"

Meridian_2F_Text_MoiraSeal:
	.string "MOIRA: I signed four hundred and\n"
	.string "twelve certificates. Cause of\l"
	.string "death: fire.\p"
	.string "The inquiry is reading every one\n"
	.string "of them again, with the right\l"
	.string "word this time.\p"
	.string "Before I go and say it out loud,\n"
	.string "let me see who I'm saying it for.$"

Meridian_2F_Text_MoiraWin:
	.string "MOIRA: Four hundred and twelve.\n"
	.string "Say the number when you get to\l"
	.string "the top.$"

Meridian_2F_Text_MoiraAgain:
	.string "MOIRA: I still count them, every\n"
	.string "night. Shall we count again?$"

