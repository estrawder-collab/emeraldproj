@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).

Meridian_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_1F_OnTransition
	.byte 0

Meridian_1F_OnTransition:
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_SABLE, Meridian_1F_OnTransitionEnd
	setobjectxyperm LOCALID_MERIDIAN_SABLE, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_SABLE, MOVEMENT_TYPE_FACE_LEFT
Meridian_1F_OnTransitionEnd:
	end

Meridian_1F_EventScript_Sable::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_SABLE, Meridian_1F_EventScript_SableAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_1F_EventScript_SableSeal
	msgbox Meridian_1F_Text_SableBurn, MSGBOX_DEFAULT
	goto Meridian_1F_EventScript_SableBattle
Meridian_1F_EventScript_SableSeal:
	msgbox Meridian_1F_Text_SableSeal, MSGBOX_DEFAULT
Meridian_1F_EventScript_SableBattle:
	trainerbattle_no_intro TRAINER_MERIDIAN_SABLE, Meridian_1F_Text_SableWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_SABLE
	msgbox Meridian_1F_Text_SableWin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_SABLE, Meridian_1F_Movement_StepAside
	waitmovement 0
	setobjectxyperm LOCALID_MERIDIAN_SABLE, 21, 2
	setobjectmovementtype LOCALID_MERIDIAN_SABLE, MOVEMENT_TYPE_FACE_LEFT
	release
	end

Meridian_1F_EventScript_SableAgain:
	msgbox Meridian_1F_Text_SableAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_1F_EventScript_SableNo
	cleartrainerflag TRAINER_MERIDIAN_SABLE
	trainerbattle_no_intro TRAINER_MERIDIAN_SABLE, Meridian_1F_Text_SableWin
	msgbox Meridian_1F_Text_SableWin, MSGBOX_DEFAULT
	release
	end

Meridian_1F_EventScript_SableNo:
	release
	end

Meridian_1F_Movement_StepAside:
	walk_right
	face_left
	step_end

Meridian_1F_Text_SableBurn:
	.string "SABLE: The city's police chief,\n"
	.string "guarding a fugitive's stairs.\l"
	.string "Funny, isn't it?\p"
	.string "The siren keys were on my belt\n"
	.string "that night. AUREL called at 03:14\l"
	.string "and said: hold. I held.\p"
	.string "He's on the roof. If you want\n"
	.string "him, you go through what's left\l"
	.string "of the law.$"

Meridian_1F_Text_SableSeal:
	.string "SABLE: The inquiry wants my\n"
	.string "statement on the sirens. I'm\l"
	.string "giving it here first.\p"
	.string "The siren keys were on my belt\n"
	.string "that night. AUREL called at 03:14\l"
	.string "and said: hold. I held.\p"
	.string "Show me the one who made all this\n"
	.string "happen is worth confessing to.$"

Meridian_1F_Text_SableWin:
	.string "SABLE: ...Go on up. The keys are\n"
	.string "in the lock now. They should have\l"
	.string "been then.$"

Meridian_1F_Text_SableAgain:
	.string "SABLE: Every night since, I hear\n"
	.string "the sirens I didn't sound. You\l"
	.string "want to go again?$"

Meridian_1F_EventScript_Medic::
	lock
	faceplayer
	msgbox Meridian_1F_Text_Medic, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox Meridian_1F_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

Meridian_1F_Text_Medic:
	.string "LANTERN PRESS medic. We're\n"
	.string "broadcasting every confession\l"
	.string "from this mast tonight.\p"
	.string "Let me patch your team up before\n"
	.string "you climb.$"

Meridian_1F_Text_MedicDone:
	.string "There. Four of them on the\n"
	.string "stairs, and HIM on the roof. Come\l"
	.string "back down any time.$"

