@ Ashen Requiem: black-market move tutor (Fallarbor move relearner house). Relearns level-up moves for money.

Lanternrow_Tutor_MapScripts::
	.byte 0

Lanternrow_Tutor_EventScript_Tutor::
	lockall
	applymovement LOCALID_LANTERN_TUTOR, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Lanternrow_Tutor_Text_Pitch, MSGBOX_DEFAULT
	goto Lanternrow_Tutor_EventScript_Ask
	end

Lanternrow_Tutor_EventScript_Ask::
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Tutor_EventScript_NoMoney
	msgbox Lanternrow_Tutor_Text_WantMove, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_Tutor_EventScript_Bye
	goto Lanternrow_Tutor_EventScript_ChooseMon
	end

Lanternrow_Tutor_EventScript_ChooseMon::
	msgbox Lanternrow_Tutor_Text_WhichMon, MSGBOX_DEFAULT
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, Lanternrow_Tutor_EventScript_Bye
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_Tutor_EventScript_Egg
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Tutor_EventScript_NothingToTeach
	msgbox Lanternrow_Tutor_Text_WhichMove, MSGBOX_DEFAULT
	special TeachMoveRelearnerMove
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Tutor_EventScript_ChooseMon
	removemoney 2000
	playse SE_SHOP
	msgbox Lanternrow_Tutor_Text_Paid, MSGBOX_DEFAULT
	goto Lanternrow_Tutor_EventScript_Bye
	end

Lanternrow_Tutor_EventScript_NothingToTeach::
	msgbox Lanternrow_Tutor_Text_NothingToTeach, MSGBOX_DEFAULT
	goto Lanternrow_Tutor_EventScript_ChooseMon
	end

Lanternrow_Tutor_EventScript_Egg::
	msgbox Lanternrow_Tutor_Text_Egg, MSGBOX_DEFAULT
	goto Lanternrow_Tutor_EventScript_ChooseMon
	end

Lanternrow_Tutor_EventScript_NoMoney::
	msgbox Lanternrow_Tutor_Text_NoMoney, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_Tutor_EventScript_Bye::
	msgbox Lanternrow_Tutor_Text_Bye, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_Tutor_Text_Pitch:
	.string "Psst. HALCYON licenses every move\n"
	.string "tutor in the city. Not me.\p"
	.string "I make POKéMON remember moves\n"
	.string "they forgot. ¥2000 a move.$"

Lanternrow_Tutor_Text_WantMove:
	.string "So? Want a POKéMON to remember\n"
	.string "something?$"

Lanternrow_Tutor_Text_WhichMon:
	.string "Which one? Quick, before somebody\n"
	.string "sees.$"

Lanternrow_Tutor_Text_WhichMove:
	.string "Which move should it remember?$"

Lanternrow_Tutor_Text_Paid:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over ¥2000.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}Pleasure doing business. You\n"
	.string "were never here.$"

Lanternrow_Tutor_Text_NothingToTeach:
	.string "That one's got nothing to\n"
	.string "remember. Pick another.$"

Lanternrow_Tutor_Text_Egg:
	.string "An EGG? It doesn't know anything\n"
	.string "yet. Pick another.$"

Lanternrow_Tutor_Text_NoMoney:
	.string "Come back with ¥2000. I don't do\n"
	.string "credit. HALCYON does credit.$"

Lanternrow_Tutor_Text_Bye:
	.string "Off you go. Mind the lanterns.$"

@ TESTING: free RARE CANDY, as many times as you like. Remove before release.
Lanternrow_Tutor_EventScript_Fence::
	lock
	faceplayer
	msgbox Lanternrow_Tutor_Text_FencePitch, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 99
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Tutor_EventScript_FenceFull
	goto_if_set FLAG_RECEIVED_MON_TOOLS, Lanternrow_Tutor_EventScript_FenceBye
	msgbox Lanternrow_Tutor_Text_FenceMonTools, MSGBOX_DEFAULT
	giveitem ITEM_MON_TOOLS
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Tutor_EventScript_FenceBye
	setflag FLAG_RECEIVED_MON_TOOLS
Lanternrow_Tutor_EventScript_FenceBye::
	msgbox Lanternrow_Tutor_Text_FenceBye, MSGBOX_DEFAULT
	release
	end

Lanternrow_Tutor_EventScript_FenceFull::
	msgbox Lanternrow_Tutor_Text_FenceFull, MSGBOX_DEFAULT
	release
	end

Lanternrow_Tutor_Text_FencePitch:
	.string "These fell off a HALCYON truck.\n"
	.string "Take them. On the house.$"

Lanternrow_Tutor_Text_FenceMonTools:
	.string "Oh, and DEMON left this kit here\n"
	.string "for you. MON TOOLS. Register it.$"

Lanternrow_Tutor_Text_FenceBye:
	.string "Come back when you run out.$"

Lanternrow_Tutor_Text_FenceFull:
	.string "Your bag's stuffed. Use some\n"
	.string "first.$"
