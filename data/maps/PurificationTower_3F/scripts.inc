@ Ashen Requiem: Purification Tower 3F (own layout, gen_purification.py). Corin poisons the main tank intake; double battle;
@ Sister Maelis takes him away. Story 21 -> 22.

PurificationTower_3F_MapScripts::
	.byte 0

PurificationTower_3F_EventScript_Corin::
	lock
	faceplayer
	msgbox PurificationTower_3F_Text_CorinPoured, MSGBOX_DEFAULT
	goto_if_eq VAR_STARTER_MON, 0, PurificationTower_3F_EventScript_BattleTinkaton
	trainerbattle_double TRAINER_CORIN_TOWER_CHANDELURE, PurificationTower_3F_Text_CorinIntro, PurificationTower_3F_Text_CorinDefeat, PurificationTower_3F_Text_CorinNeedTwo, PurificationTower_3F_EventScript_CorinDefeated
	goto PurificationTower_3F_EventScript_CorinDefeated
	end

PurificationTower_3F_EventScript_BattleTinkaton::
	trainerbattle_double TRAINER_CORIN_TOWER_TINKATON, PurificationTower_3F_Text_CorinIntro, PurificationTower_3F_Text_CorinDefeat, PurificationTower_3F_Text_CorinNeedTwo, PurificationTower_3F_EventScript_CorinDefeated
	goto PurificationTower_3F_EventScript_CorinDefeated
	end

PurificationTower_3F_EventScript_CorinDefeated::
	lockall
	msgbox PurificationTower_3F_Text_CorinAfter, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_TOWER_MAELIS
	addobject LOCALID_TOWER_MAELIS
	applymovement LOCALID_TOWER_MAELIS, PurificationTower_3F_Movement_MaelisEnters
	waitmovement 0
	msgbox PurificationTower_3F_Text_MaelisToCorin, MSGBOX_DEFAULT
	closemessage
	special BufferPlayerSurname
	msgbox PurificationTower_3F_Text_MaelisToPlayer, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_TOWER_MAELIS
	removeobject LOCALID_TOWER_CORIN
	setflag FLAG_HIDE_TOWER_MAELIS
	setflag FLAG_HIDE_TOWER_CORIN
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 22
	releaseall
	end

PurificationTower_3F_EventScript_Gauges::
	msgbox PurificationTower_3F_Text_Gauges, MSGBOX_SIGN
	end

PurificationTower_3F_Movement_MaelisEnters:
	walk_down
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	face_right
	step_end

PurificationTower_3F_Text_CorinPoured:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CORIN stands over the main tank\n"
	.string "intake. An empty canister rolls\l"
	.string "at his feet.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}CORIN: You're late. It's done.$"

PurificationTower_3F_Text_CorinIntro:
	.string "CORIN: Ash and CORE dust. The\n"
	.string "same stuff HALCYON's been leaving\l"
	.string "in our water for eight years.\p"
	.string "I just made sure everyone can\n"
	.string "taste it.\p"
	.string "Don't look at me like that.\n"
	.string "Come on. Both hands this time!$"

PurificationTower_3F_Text_CorinDefeat:
	.string "CORIN: ...Doesn't matter. It's\n"
	.string "already in the pipes.$"

PurificationTower_3F_Text_CorinNeedTwo:
	.string "CORIN: One POKéMON? Don't waste\n"
	.string "my time. Come back with two.$"

PurificationTower_3F_Text_CorinAfter:
	.string "CORIN: You know what HALCYON will\n"
	.string "do? Flush it, blame the gangs,\l"
	.string "and sell the city bottled water.\p"
	.string "And everyone will thank them.\n"
	.string "Same as always.$"

PurificationTower_3F_Text_MaelisToCorin:
	.string "???: Enough, CORIN. You've done\n"
	.string "your part.\p"
	.string "The water was never the point.\n"
	.string "The fear is.$"

PurificationTower_3F_Text_MaelisToPlayer:
	.string "SISTER MAELIS: And you must be\n"
	.string "the child of ENGINEER {STR_VAR_1}.\p"
	.string "Your mother died trying to save a\n"
	.string "city that didn't deserve it. Your\l"
	.string "father died beside her.\p"
	.string "VESPER showed you the night we\n"
	.string "call the KINDLING. I can show you\l"
	.string "the hand that turned the key.\p"
	.string "Come to the OLD QUARTER when\n"
	.string "you're ready for the truth.\p"
	.string "Come, CORIN.$"

PurificationTower_3F_Text_Gauges:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A wall of gauges. One needle,\n"
	.string "labeled CORE PARTICULATE, is\l"
	.string "pinned in the red.$"
