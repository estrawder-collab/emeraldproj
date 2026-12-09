@ Ashen Requiem: Core lift, crater rim side (cable car station layout). Story 34: Corin is waiting. Final rival
@ battle at full strength (starter variant by VAR_STARTER_MON), then he leaves to hold the road (story 35).

CoreLift_Rim_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CoreLift_Rim_OnFrame
	.byte 0

CoreLift_Rim_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 34, CoreLift_Rim_EventScript_Corin
	.2byte 0

CoreLift_Rim_EventScript_Corin::
	lockall
	delay 20
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	msgbox CoreLift_Rim_Text_CorinWaiting, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CORE_RIM_CORIN, Common_Movement_FacePlayer
	waitmovement 0
	msgbox CoreLift_Rim_Text_CorinTalk, MSGBOX_DEFAULT
	closemessage
	goto_if_eq VAR_STARTER_MON, 0, CoreLift_Rim_EventScript_BattleTinkaton
	trainerbattle_no_intro TRAINER_CORIN_CORE_CHANDELURE, CoreLift_Rim_Text_CorinDefeat
	goto CoreLift_Rim_EventScript_CorinAfter
	end

CoreLift_Rim_EventScript_BattleTinkaton::
	trainerbattle_no_intro TRAINER_CORIN_CORE_TINKATON, CoreLift_Rim_Text_CorinDefeat
	goto CoreLift_Rim_EventScript_CorinAfter
	end

CoreLift_Rim_EventScript_CorinAfter::
	msgbox CoreLift_Rim_Text_CorinAfter, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CORE_RIM_CORIN, CoreLift_Rim_Movement_CorinLeaves
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_CORE_RIM_CORIN
	setflag FLAG_HIDE_CORE_CORIN
	setvar VAR_ASHEN_STORY, 35
	releaseall
	end

CoreLift_Rim_Movement_CorinLeaves:
	walk_down
	set_invisible
	step_end

CoreLift_Rim_EventScript_Operator::
	lock
	faceplayer
	msgbox CoreLift_Rim_Text_Ride, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CoreLift_Rim_EventScript_Stay
	closemessage
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	delay 40
	playse SE_ELEVATOR
	warpsilent MAP_CORE_LIFT_SPIRE, 6, 8
	waitstate
	release
	end

CoreLift_Rim_EventScript_Stay::
	release
	end

CoreLift_Rim_Text_CorinWaiting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Someone is sitting on the bench by\n"
	.string "the exit, hood up. He's been here a\l"
	.string "while.$"

CoreLift_Rim_Text_CorinTalk:
	.string "CORIN: ...Hey.\p"
	.string "I left them. The COVENANT. After\n"
	.string "the catacombs, I couldn't stop\l"
	.string "thinking about what MAELIS said.\p"
	.string "She'd burn everything. Even the\n"
	.string "people still living here.\p"
	.string "I poisoned the BRINEWORKS water\n"
	.string "for her cause. I can't take that\l"
	.string "back. I know.\p"
	.string "I've sat on this rim for two days,\n"
	.string "trying to decide if I should stop\l"
	.string "you or help you.\p"
	.string "There's only one way I know how to\n"
	.string "decide anything.\p"
	.string "Everything I've got, {PLAYER}.\n"
	.string "No excuses this time.$"

CoreLift_Rim_Text_CorinDefeat:
	.string "CORIN: ...Yeah. I figured.$"

CoreLift_Rim_Text_CorinAfter:
	.string "CORIN: You were always going to be\n"
	.string "the one. ILSE saw it on the pier,\l"
	.string "the day she gave you that starter.\p"
	.string "I hated you for it. I think I hated\n"
	.string "that she was right.\p"
	.string "ILSE's at the summit, by the old\n"
	.string "control housing.\p"
	.string "And MAELIS is up there too. She's\n"
	.string "planning something for the\l"
	.string "ceremony. I don't know what.\p"
	.string "I'll keep the HALCYON trucks off\n"
	.string "the rim road. It's the least I owe\l"
	.string "this city.\p"
	.string "...Go on. Don't look back at me\n"
	.string "like that. Go.$"

CoreLift_Rim_Text_Ride:
	.string "OPERATOR: Back up to the SPIRE?$"
