@ Ashen Requiem: the Director's monorail car (own layout, gen_rooms2.py). Story 27: Calloway's agents attack, then he
@ uncouples the car and the line collapses. Story -> 28, warp to Skye's hangar.

Skyway_Car_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_Car_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Skyway_Car_OnFrame
	.byte 0

Skyway_Car_OnTransition:
	setflag FLAG_TEMP_HIDE_FOLLOWER
	end

Skyway_Car_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 27, Skyway_Car_EventScript_Ride
	.2byte 0

Skyway_Car_EventScript_Ride::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	delay 30
	call Skyway_Car_EventScript_Sway
	msgbox Skyway_Car_Text_Glide, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAR_CALLOWAY, Skyway_Car_Movement_CallowayApproach
	waitmovement 0
	msgbox Skyway_Car_Text_CallowayTalk, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAR_HALE, Skyway_Car_Movement_AgentStep
	applymovement LOCALID_CAR_VANCE, Skyway_Car_Movement_AgentStep
	waitmovement 0
	msgbox Skyway_Car_Text_HaleIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_SKYWAY_AGENT_HALE, Skyway_Car_Text_HaleDefeat
	msgbox Skyway_Car_Text_VanceIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_SKYWAY_AGENT_VANCE, Skyway_Car_Text_VanceDefeat
	msgbox Skyway_Car_Text_CallowayPity, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CAR_CALLOWAY
	removeobject LOCALID_CAR_HALE
	removeobject LOCALID_CAR_VANCE
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox Skyway_Car_Text_Goodbye, MSGBOX_DEFAULT
	closemessage
	playse SE_BANG
	call Skyway_Car_EventScript_Jolt
	msgbox Skyway_Car_Text_Clunk, MSGBOX_DEFAULT
	closemessage
	playse SE_M_EARTHQUAKE
	call Skyway_Car_EventScript_Jolt
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Skyway_Car_Text_Lurch, MSGBOX_DEFAULT
	closemessage
	playse SE_M_SELF_DESTRUCT
	call Skyway_Car_EventScript_Jolt
	msgbox Skyway_Car_Text_Gives, MSGBOX_DEFAULT
	closemessage
	playse SE_FALL
	call Skyway_Car_EventScript_Jolt
	fadescreen FADE_TO_WHITE
	delay 30
	playse SE_M_WING_ATTACK
	delay 60
	setvar VAR_ASHEN_STORY, 28
	warpsilent MAP_SKYWAY_HANGAR, 2, 4
	waitstate
	releaseall
	end

Skyway_Car_EventScript_Sway::
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 0  @ horizontal pan
	setvar VAR_0x8006, 4  @ num shakes
	setvar VAR_0x8007, 8  @ shake delay
	special ShakeCamera
	waitstate
	return

Skyway_Car_EventScript_Jolt::
	setvar VAR_0x8004, 3  @ vertical pan
	setvar VAR_0x8005, 2  @ horizontal pan
	setvar VAR_0x8006, 12 @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	return

Skyway_Car_Movement_CallowayApproach:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

Skyway_Car_Movement_AgentStep:
	walk_left
	walk_left
	walk_left
	step_end

Skyway_Car_Text_Glide:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The car hums out over the city.\p"
	.string "Far below, the ash drifts across\n"
	.string "the rooftops like snow.$"

Skyway_Car_Text_CallowayTalk:
	.string "CALLOWAY: Beautiful, isn't it?\n"
	.string "From up here you can't see the\l"
	.string "ash at all.\p"
	.string "The DIRECTOR asked me to tell you\n"
	.string "he's sorry about your parents.\l"
	.string "Truly.\p"
	.string "But you've been reading things\n"
	.string "you shouldn't, {PLAYER}.\p"
	.string "A burn manifest. A control log.\n"
	.string "A child with that in their head\l"
	.string "is a liability.\p"
	.string "HALE. VANCE.$"

Skyway_Car_Text_HaleIntro:
	.string "HALE: Nothing personal, kid.\n"
	.string "It's just the job.$"

Skyway_Car_Text_HaleDefeat:
	.string "HALE: Tch. VANCE, finish it.$"

Skyway_Car_Text_VanceIntro:
	.string "VANCE: My turn. HALCYON doesn't\n"
	.string "lose twice.$"

Skyway_Car_Text_VanceDefeat:
	.string "VANCE: ...Sir?$"

Skyway_Car_Text_CallowayPity:
	.string "CALLOWAY: Pity.\p"
	.string "I did tell the DIRECTOR a fall\n"
	.string "would be cleaner.\p"
	.string "Gentlemen. We're getting off.$"

Skyway_Car_Text_Goodbye:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CALLOWAY's voice drifts in from the\n"
	.string "back of the car.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}CALLOWAY: Goodbye, {PLAYER}.$"

Skyway_Car_Text_Clunk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A heavy CLUNK. The coupling to the\n"
	.string "rest of the train lets go.$"

Skyway_Car_Text_Lurch:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The car lurches. Somewhere below,\n"
	.string "metal screams.$"

Skyway_Car_Text_Gives:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The rail gives way.\p"
	.string "The car tips, and the floor is\n"
	.string "suddenly the wall.$"

