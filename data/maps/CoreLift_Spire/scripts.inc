@ Ashen Requiem: Core lift, Halcyon Spire side (cable car station layout). From story 34 (Mara's badge) the operator
@ takes you down into the crater; the ride warps to CoreLift_Rim.

CoreLift_Spire_MapScripts::
	.byte 0

CoreLift_Spire_EventScript_Operator::
	lock
	faceplayer
	msgbox CoreLift_Spire_Text_Ride, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CoreLift_Spire_EventScript_NotNow
	closemessage
	call CoreLift_Spire_EventScript_RideDown
	release
	end

CoreLift_Spire_EventScript_RideDown::
	playse SE_ELEVATOR
	fadescreen FADE_TO_BLACK
	delay 40
	playse SE_ELEVATOR
	warpsilent MAP_CORE_LIFT_RIM, 6, 8
	waitstate
	return

CoreLift_Spire_EventScript_NotNow::
	msgbox CoreLift_Spire_Text_NotNow, MSGBOX_DEFAULT
	release
	end

CoreLift_Spire_EventScript_Crew::
	msgbox CoreLift_Spire_Text_Crew, MSGBOX_NPC
	end

CoreLift_Spire_Text_Ride:
	.string "OPERATOR: MARA THANE called down.\n"
	.string "Said you're “ceremony staff.”\p"
	.string "Didn't sound like a request.\p"
	.string "The lift goes straight down to\n"
	.string "the CORE's rim. Going down?$"

CoreLift_Spire_Text_NotNow:
	.string "OPERATOR: Suit yourself. I'm here\n"
	.string "till the concrete's poured.$"

CoreLift_Spire_Text_Crew:
	.string "Ninety trucks of cement went down\n"
	.string "this week. Ninety!\p"
	.string "What are they burying down there,\n"
	.string "a whole city?$"
