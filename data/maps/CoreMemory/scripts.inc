@ Ashen Requiem: Vesper's reading. The Core control room, eight years ago (own layout, gen_rooms2.py; sepia tint in
@ src/fieldmap.c). Story 18 -> 19, then back to Vesper's gym where her aftermath scene runs.

CoreMemory_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoreMemory_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CoreMemory_OnFrame
	.byte 0

CoreMemory_OnTransition:
	setflag FLAG_TEMP_HIDE_FOLLOWER
	end

CoreMemory_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 18, CoreMemory_EventScript_Flashback
	.2byte 0

CoreMemory_EventScript_Flashback::
	lockall
	delay 30
	msgbox CoreMemory_Text_Narration, MSGBOX_DEFAULT
	closemessage
	special BufferPlayerSurname
	playse SE_PIN
	applymovement LOCALID_MEMORY_TECH, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox CoreMemory_Text_TechAlarm, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MEMORY_PARENT, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox CoreMemory_Text_ParentVent, MSGBOX_DEFAULT
	closemessage
	playse SE_M_EXPLOSION
	call CoreMemory_EventScript_Shake
	msgbox CoreMemory_Text_Intercom, MSGBOX_DEFAULT
	closemessage
	msgbox CoreMemory_Text_CoworkerLocked, MSGBOX_DEFAULT
	closemessage
	msgbox CoreMemory_Text_ParentGoesDown, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MEMORY_PARENT, CoreMemory_Movement_ParentToStairs
	waitmovement 0
	removeobject LOCALID_MEMORY_PARENT
	msgbox CoreMemory_Text_CoworkerCalls, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MEMORY_COWORKER, CoreMemory_Movement_DadToStairs
	waitmovement 0
	removeobject LOCALID_MEMORY_COWORKER
	msgbox CoreMemory_Text_DadFollows, MSGBOX_DEFAULT
	closemessage
	delay 60
	playse SE_M_EXPLOSION
	call CoreMemory_EventScript_Shake
	playse SE_M_EXPLOSION
	call CoreMemory_EventScript_Shake
	setvar VAR_ASHEN_STORY, 19
	fadescreen FADE_TO_WHITE
	warpsilent MAP_LANTERNROW_GYM, 23, 8
	waitstate
	releaseall
	end

CoreMemory_EventScript_Shake::
	setvar VAR_0x8004, 2  @ vertical pan
	setvar VAR_0x8005, 2  @ horizontal pan
	setvar VAR_0x8006, 12 @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	return

CoreMemory_Movement_DadToStairs:
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	step_end

CoreMemory_Movement_ParentToStairs:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	step_end

CoreMemory_Text_Narration:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The burning card fills your\n"
	.string "eyes. Then you are somewhere\l"
	.string "else.\p"
	.string "A control room. Alarms. The\n"
	.string "smell of hot metal.\p"
	.string "THE CORE. Eight years ago.$"

CoreMemory_Text_TechAlarm:
	.string "TECHNICIAN: Pressure's past the\n"
	.string "red line! Coolant loop two just\l"
	.string "failed!$"

CoreMemory_Text_ParentVent:
	.string "ENGINEER {STR_VAR_1}: Then we vent\n"
	.string "it. Now. Open every valve.\p"
	.string "If we don't drop the pressure in\n"
	.string "the next five minutes, the whole\l"
	.string "district goes up with it!$"

CoreMemory_Text_Intercom:
	.string "INTERCOM: This is the top floor.\p"
	.string "Venting is not authorized. Keep\n"
	.string "the CORE at full output.\p"
	.string "Safeties are locked. The test\n"
	.string "continues. That is an order.$"

CoreMemory_Text_CoworkerLocked:
	.string "MAINTENANCE: Vent controls are\n"
	.string "dead! It's locked from upstairs!\p"
	.string "Only the DIRECTOR'S KEY can\n"
	.string "override it!$"

CoreMemory_Text_ParentGoesDown:
	.string "ENGINEER {STR_VAR_1}: Then I'll open\n"
	.string "the valves by hand. Down in the\l"
	.string "pit.\p"
	.string "...If I don't come back, tell our\n"
	.string "kid I tried.\p"
	.string "And tell everyone: THEY KNEW.$"

CoreMemory_Text_CoworkerCalls:
	.string "MAINTENANCE: Wait! Wait for me!\p"
	.string "...You're not going down there\n"
	.string "alone.$"

CoreMemory_Text_DadFollows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The maintenance ID on his jacket\n"
	.string "is the one from the shuttle car.\p"
	.string "Your dad.$"

