@ Ashen Requiem: the last ferry into Cinderhall. New games start here.

AshenFerryDeck_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, AshenFerryDeck_OnFrame
	.byte 0

AshenFerryDeck_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 0, AshenFerryDeck_EventScript_Intro
	.2byte 0

AshenFerryDeck_EventScript_Intro::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	delay 30
	msgbox AshenFerryDeck_Text_LastRun, MSGBOX_DEFAULT
	msgbox AshenFerryDeck_Text_GotFamily, MSGBOX_DEFAULT
	dynmultichoice 0, 0, TRUE, 2, 0, DYN_MULTICHOICE_CB_NONE, AshenFerryDeck_Text_ChoiceHad, AshenFerryDeck_Text_ChoiceNotAnymore
	msgbox AshenFerryDeck_Text_MostFolks, MSGBOX_DEFAULT
	closemessage
	delay 20
	call AshenFerryDeck_EventScript_Explosion
	applymovement LOCALID_FERRY_FERRYMAN, Common_Movement_WalkInPlaceFasterRight
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_FERRY_GRUNT_1, AshenFerryDeck_Movement_GruntApproach
	applymovement LOCALID_FERRY_GRUNT_2, AshenFerryDeck_Movement_GruntApproach
	waitmovement 0
	msgbox AshenFerryDeck_Text_GruntHalcyonShips, MSGBOX_DEFAULT
	msgbox AshenFerryDeck_Text_FerrymanNotHalcyon, MSGBOX_DEFAULT
	msgbox AshenFerryDeck_Text_GruntLetItBurn, MSGBOX_DEFAULT
	closemessage
	call AshenFerryDeck_EventScript_Explosion
	call AshenFerryDeck_EventScript_Explosion
	setvar VAR_ASHEN_STORY, 1
	fadescreen FADE_TO_WHITE
	playse SE_M_EXPLOSION
	waitse
	delay 60
	warpsilent MAP_SALTGATE_DOCKS, 10, 21
	waitstate
	releaseall
	end

AshenFerryDeck_EventScript_Explosion::
	playse SE_M_EXPLOSION
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 2  @ horizontal pan
	setvar VAR_0x8006, 10 @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	return

AshenFerryDeck_EventScript_Ferryman::
	msgbox AshenFerryDeck_Text_LastRun, MSGBOX_NPC
	end

AshenFerryDeck_Movement_GruntApproach:
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

AshenFerryDeck_Text_LastRun:
	.string "FERRYMAN: Last run into the city.\n"
	.string "Nobody's coming back out on this\l"
	.string "boat, kid.$"

AshenFerryDeck_Text_GotFamily:
	.string "You got family here?$"

AshenFerryDeck_Text_ChoiceHad:
	.string "Had.$"

AshenFerryDeck_Text_ChoiceNotAnymore:
	.string "Not anymore.$"

AshenFerryDeck_Text_MostFolks:
	.string "FERRYMAN: ...Yeah.\n"
	.string "Most folks who come here say that.$"

AshenFerryDeck_Text_GruntHalcyonShips:
	.string "GREY ROBE: HALCYON ships don't\n"
	.string "dock in our harbor.$"

AshenFerryDeck_Text_FerrymanNotHalcyon:
	.string "FERRYMAN: This ain't a HALCYON\n"
	.string "boat, you lunatics!$"

AshenFerryDeck_Text_GruntLetItBurn:
	.string "GREY ROBE: Everything that floats\n"
	.string "here is theirs.\p"
	.string "Let it burn.$"
