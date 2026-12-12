@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).

Meridian_3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_3F_OnTransition
	.byte 0

Meridian_3F_OnTransition:
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_VERA, Meridian_3F_OnTransitionEnd
	setobjectxyperm LOCALID_MERIDIAN_VERA, 2, 2
	setobjectmovementtype LOCALID_MERIDIAN_VERA, MOVEMENT_TYPE_FACE_RIGHT
Meridian_3F_OnTransitionEnd:
	end

Meridian_3F_EventScript_Vera::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_VERA, Meridian_3F_EventScript_VeraAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_3F_EventScript_VeraSeal
	msgbox Meridian_3F_Text_VeraBurn, MSGBOX_DEFAULT
	goto Meridian_3F_EventScript_VeraBattle
Meridian_3F_EventScript_VeraSeal:
	msgbox Meridian_3F_Text_VeraSeal, MSGBOX_DEFAULT
Meridian_3F_EventScript_VeraBattle:
	trainerbattle_no_intro TRAINER_MERIDIAN_VERA, Meridian_3F_Text_VeraWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_VERA
	msgbox Meridian_3F_Text_VeraWin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_VERA, Meridian_3F_Movement_StepAside
	waitmovement 0
	setobjectxyperm LOCALID_MERIDIAN_VERA, 2, 2
	setobjectmovementtype LOCALID_MERIDIAN_VERA, MOVEMENT_TYPE_FACE_RIGHT
	release
	end

Meridian_3F_EventScript_VeraAgain:
	msgbox Meridian_3F_Text_VeraAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_3F_EventScript_VeraNo
	cleartrainerflag TRAINER_MERIDIAN_VERA
	trainerbattle_no_intro TRAINER_MERIDIAN_VERA, Meridian_3F_Text_VeraWin
	msgbox Meridian_3F_Text_VeraWin, MSGBOX_DEFAULT
	release
	end

Meridian_3F_EventScript_VeraNo:
	release
	end

Meridian_3F_Movement_StepAside:
	walk_left
	face_right
	step_end

Meridian_3F_Text_VeraBurn:
	.string "VERA: I designed the one-key\n"
	.string "safety. One key, one man. I wrote\l"
	.string "that it was a risk.\p"
	.string "Then I built it anyway, because\n"
	.string "the contract said so. And now\l"
	.string "there's nothing left to make\l"
	.string "safe.\p"
	.string "Cold comfort, all of it. Come and\n"
	.string "feel how cold.$"

Meridian_3F_Text_VeraSeal:
	.string "VERA: I designed the one-key\n"
	.string "safety. One key, one man. I wrote\l"
	.string "that it was a risk.\p"
	.string "The seal over the CORE has seven\n"
	.string "keys now. I insisted. Seven\l"
	.string "people have to agree to open it.\p"
	.string "Prove to me one person can still\n"
	.string "be trusted with something.$"

Meridian_3F_Text_VeraWin:
	.string "VERA: ...Good. Never let anyone\n"
	.string "hold all the keys. Not even you.$"

Meridian_3F_Text_VeraAgain:
	.string "VERA: I check the seal's design\n"
	.string "every morning. Want me to check\l"
	.string "yours again?$"

