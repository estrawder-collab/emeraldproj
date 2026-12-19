@ Ashen Requiem: the wrecked CORE SHUTTLE sleeper car inside the Halcyon depot.
@ VAR_ASHEN_STORY 5 -> 6 here: beat the assessor, find your dad's night-shift ID.

Rustline_RailCar_MapScripts::
	.byte 0

Rustline_RailCar_EventScript_Assessor::
	trainerbattle_single TRAINER_RUSTLINE_ASSESSOR, Rustline_RailCar_Text_AssessorIntro, Rustline_RailCar_Text_AssessorDefeat, Rustline_RailCar_EventScript_AssessorDefeated
	msgbox Rustline_RailCar_Text_AssessorDefeat, MSGBOX_AUTOCLOSE
	end

Rustline_RailCar_EventScript_AssessorDefeated::
	msgbox Rustline_RailCar_Text_AssessorLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_EXIT
	removeobject LOCALID_RAILCAR_ASSESSOR
	fadescreen FADE_FROM_BLACK
	setflag FLAG_HIDE_RAILCAR_ASSESSOR
	goto Rustline_RailCar_EventScript_NadiaScene
	end

Rustline_RailCar_EventScript_Nadia::
	lock
	faceplayer
	goto_if_unset FLAG_HIDE_RAILCAR_ASSESSOR, Rustline_RailCar_EventScript_NadiaBusy
	goto Rustline_RailCar_EventScript_NadiaScene
	end

Rustline_RailCar_EventScript_NadiaBusy::
	msgbox Rustline_RailCar_Text_NadiaBusy, MSGBOX_DEFAULT
	release
	end

Rustline_RailCar_EventScript_NadiaScene::
	lockall
	applymovement LOCALID_RAILCAR_NADIA, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Rustline_RailCar_Text_NadiaThanks, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox Rustline_RailCar_Text_NadiaFoundId, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message Rustline_RailCar_Text_ReceivedId
	waitfanfare
	waitmessage
	setflag FLAG_FOUND_PARENT_ID
	msgbox Rustline_RailCar_Text_IdDescription, MSGBOX_DEFAULT
	msgbox Rustline_RailCar_Text_NadiaGym, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RAILCAR_NADIA
	setflag FLAG_HIDE_RAILCAR_NADIA
	clearflag FLAG_HIDE_RUST_GYM_NADIA
	setvar VAR_ASHEN_STORY, 6
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Rustline_RailCar_EventScript_Wreckage::
	goto_if_set FLAG_FOUND_PARENT_ID, Rustline_RailCar_EventScript_WreckageAfter
	msgbox Rustline_RailCar_Text_Wreckage, MSGBOX_SIGN
	end

Rustline_RailCar_EventScript_WreckageAfter::
	msgbox Rustline_RailCar_Text_WreckageAfter, MSGBOX_SIGN
	end

Rustline_RailCar_Text_AssessorIntro:
	.string "HALCYON ASSET ASSESSMENT.\n"
	.string "This car is scheduled for\l"
	.string "disposal at midnight.\p"
	.string "Civilians are interfering with\n"
	.string "a lawful process.$"

Rustline_RailCar_Text_AssessorDefeat:
	.string "This will be in my report.$"

Rustline_RailCar_Text_AssessorLeaves:
	.string "Fine. Keep your rusted relic.\p"
	.string "The DIRECTOR will simply send\n"
	.string "someone less polite.$"

Rustline_RailCar_Text_NadiaBusy:
	.string "NADIA: Not now. I'm not moving\n"
	.string "until that suit leaves my car.$"

Rustline_RailCar_Text_NadiaThanks:
	.string "NADIA: Two days I've stood here.\n"
	.string "You did it in two minutes.\p"
	.string "This is the last car of the CORE\n"
	.string "SHUTTLE. The night shift crew\l"
	.string "rode it in. Nobody rode it out.\p"
	.string "HALCYON wants it melted. I want\n"
	.string "to know why.$"

Rustline_RailCar_Text_NadiaFoundId:
	.string "I found something under the berth\n"
	.string "while I was keeping watch.\p"
	.string "...{STR_VAR_1}.\n"
	.string "That's your family name, isn't it?$"

Rustline_RailCar_Text_ReceivedId:
	.string "{PLAYER} received a melted\n"
	.string "ENGINEER ID!$"

Rustline_RailCar_Text_IdDescription:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Half the plastic has melted. The\n"
	.string "photo is gone. The name is not.\p"
	.string "CORE MAINTENANCE - NIGHT SHIFT.\n"
	.string "Access: ALL SECTORS.\p"
	.string "On the back, scratched in with a\n"
	.string "key: “THEY KNEW.”$"

Rustline_RailCar_Text_NadiaGym:
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}NADIA: I owe you a battle, and I\n"
	.string "pay my debts.\p"
	.string "Come to the gym. Mind the rail\n"
	.string "switches. They still bite.$"

Rustline_RailCar_Text_Wreckage:
	.string "A berth, scorched black. Something\n"
	.string "glints under the frame...\p"
	.string "It's wedged in. Maybe someone with\n"
	.string "better tools can pry it loose.$"

Rustline_RailCar_Text_WreckageAfter:
	.string "A scorched berth. The space under\n"
	.string "the frame is empty now.$"
