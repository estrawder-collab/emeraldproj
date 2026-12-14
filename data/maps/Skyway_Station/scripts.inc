@ Ashen Requiem: Skyway monorail station (cable car station layout). At story 27 the Director's car waits here;
@ boarding warps to Skyway_Car. After the collapse (28+) the car is gone (FLAG_TEMP_1 hides it).

Skyway_Station_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_Station_OnTransition
	.byte 0

Skyway_Station_OnTransition:
	call_if_ge VAR_ASHEN_STORY, 28, Skyway_Station_EventScript_HideCar
	end

Skyway_Station_EventScript_HideCar::
	setflag FLAG_TEMP_1
	return

Skyway_Station_EventScript_Attendant::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 28, Skyway_Station_EventScript_AttendantAfter
	goto_if_lt VAR_ASHEN_STORY, 27, Skyway_Station_EventScript_AttendantClosed
	msgbox Skyway_Station_Text_Board, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Skyway_Station_EventScript_NotYet
	closemessage
	call_if_unset FLAG_HIDE_STATION_CALLOWAY, Skyway_Station_EventScript_CallowayAfterYou
	setflag FLAG_HIDE_STATION_CALLOWAY
	playse SE_DOOR
	fadescreen FADE_TO_BLACK
	warpsilent MAP_SKYWAY_CAR, 2, 4
	waitstate
	release
	end

Skyway_Station_EventScript_CallowayAfterYou::
	applymovement LOCALID_STATION_CALLOWAY, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Skyway_Station_Text_AfterYou, MSGBOX_DEFAULT
	closemessage
	return

Skyway_Station_EventScript_NotYet::
	msgbox Skyway_Station_Text_NotYet, MSGBOX_DEFAULT
	release
	end

Skyway_Station_EventScript_AttendantClosed::
	msgbox Skyway_Station_Text_Closed, MSGBOX_DEFAULT
	release
	end

Skyway_Station_EventScript_AttendantAfter::
	goto_if_set FLAG_BADGE08_GET, Skyway_Station_EventScript_AttendantBadge
	msgbox Skyway_Station_Text_AttendantAfter, MSGBOX_DEFAULT
	release
	end

Skyway_Station_EventScript_AttendantBadge::
	msgbox Skyway_Station_Text_AttendantBadge, MSGBOX_DEFAULT
	release
	end

Skyway_Station_EventScript_Calloway::
	msgbox Skyway_Station_Text_Calloway, MSGBOX_NPC
	end

Skyway_Station_EventScript_Sweeper::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_Station_EventScript_Sweeper_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_Station_EventScript_Sweeper_Seal2  @ requiem2
	msgbox Skyway_Station_Text_Sweeper, MSGBOX_NPC
	end

Skyway_Station_Text_Board:
	.string "ATTENDANT: The DIRECTOR's car is\n"
	.string "ready for you.\p"
	.string "It goes straight across to the\n"
	.string "SPIRE. Would you like to board?$"

Skyway_Station_Text_AfterYou:
	.string "CALLOWAY: After you, {PLAYER}.\n"
	.string "Mind the gap.$"

Skyway_Station_Text_NotYet:
	.string "ATTENDANT: Of course. The car will\n"
	.string "wait. It always does.$"

Skyway_Station_Text_Closed:
	.string "ATTENDANT: The line is closed to\n"
	.string "the public. Sorry.$"

Skyway_Station_Text_AttendantAfter:
	.string "ATTENDANT: You're... alive?\p"
	.string "They told us the car came off the\n"
	.string "rail with nobody aboard. A fault.\p"
	.string "Then they told us to stop asking.\p"
	.string "I'm sorry. I just sell tickets.\n"
	.string "I didn't know.$"

Skyway_Station_Text_AttendantBadge:
	.string "ATTENDANT: The line's dead from\n"
	.string "here to the SPIRE now.\p"
	.string "If you're going there, you'll have\n"
	.string "to walk. Or fly.$"

Skyway_Station_Text_Calloway:
	.string "CALLOWAY: Whenever you're ready.\n"
	.string "Just tell the attendant.$"

Skyway_Station_Text_Sweeper:
	.string "Eight years I've swept this\n"
	.string "platform. Nobody comes.\p"
	.string "But the DIRECTOR's car gets\n"
	.string "polished every single week.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Skyway_Station_EventScript_Sweeper_Burn2::
	msgbox Skyway_Station_Text_SweeperBurn2, MSGBOX_NPC
	end

Skyway_Station_EventScript_Sweeper_Seal2::
	msgbox Skyway_Station_Text_SweeperSeal2, MSGBOX_NPC
	end

Skyway_Station_Text_SweeperBurn2:
	.string "Nobody polishes the DIRECTOR's\n"
	.string "car now. I swept it out and left\l"
	.string "the door open for the birds.$"

Skyway_Station_Text_SweeperSeal2:
	.string "They're turning the DIRECTOR's\n"
	.string "car into a reading room. I'm to\l"
	.string "keep it swept. Happily.$"

@ <<< requiem towns 2
