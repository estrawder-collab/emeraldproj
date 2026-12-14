@ Ashen Requiem: Halcyon Spire lobby (own layout, gen_spire_floors.py). Story 31: Wren sets a Halcyon truck on
@ fire outside, the escalator guard runs off (story 32).

HalcyonSpire_1F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, HalcyonSpire_1F_OnFrame
	.byte 0

HalcyonSpire_1F_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 31, HalcyonSpire_1F_EventScript_Distraction
	.2byte 0

HalcyonSpire_1F_EventScript_Distraction::
	lockall
	delay 30
	msgbox HalcyonSpire_1F_Text_WalkIn, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_M_EXPLOSION
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 1  @ horizontal pan
	setvar VAR_0x8006, 6  @ num shakes
	setvar VAR_0x8007, 4  @ shake delay
	special ShakeCamera
	waitstate
	playse SE_PIN
	applymovement LOCALID_SPIRE_LOBBY_GUARD, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox HalcyonSpire_1F_Text_GuardFire, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPIRE_LOBBY_GUARD, HalcyonSpire_1F_Movement_GuardRuns
	waitmovement 0
	removeobject LOCALID_SPIRE_LOBBY_GUARD
	setflag FLAG_HIDE_SPIRE_LOBBY_GUARD
	msgbox HalcyonSpire_1F_Text_Receptionist, MSGBOX_DEFAULT
	closemessage
	msgbox HalcyonSpire_1F_Text_FamiliarVoice, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ASHEN_STORY, 32
	releaseall
	end

HalcyonSpire_1F_Movement_GuardRuns:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	set_invisible
	step_end

HalcyonSpire_1F_EventScript_Receptionist::
	lock
	faceplayer
	goto_if_set FLAG_BADGE09_GET, HalcyonSpire_1F_EventScript_ReceptionistBadge
	goto_if_ge VAR_ASHEN_STORY, 32, HalcyonSpire_1F_EventScript_ReceptionistFire
	msgbox HalcyonSpire_1F_Text_Welcome, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_1F_EventScript_ReceptionistFire::
	msgbox HalcyonSpire_1F_Text_ThirdFire, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_1F_EventScript_ReceptionistBadge::
	msgbox HalcyonSpire_1F_Text_MaraQuit, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_1F_EventScript_Guard::
	msgbox HalcyonSpire_1F_Text_StaffOnly, MSGBOX_NPC
	end

HalcyonSpire_1F_EventScript_Visitor::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_1F_EventScript_Visitor_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_1F_EventScript_Visitor_Seal2  @ requiem2
	msgbox HalcyonSpire_1F_Text_Visitor, MSGBOX_NPC
	end

HalcyonSpire_1F_EventScript_Clerk::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_1F_EventScript_Clerk_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_1F_EventScript_Clerk_Seal2  @ requiem2
	msgbox HalcyonSpire_1F_Text_Clerk, MSGBOX_NPC
	end

HalcyonSpire_1F_EventScript_Elevator::
	msgbox HalcyonSpire_1F_Text_Elevator, MSGBOX_SIGN
	end

HalcyonSpire_1F_Text_WalkIn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You walk in like you belong here.\n"
	.string "Nobody looks twice.$"

HalcyonSpire_1F_Text_GuardFire:
	.string "GUARD: What was that?!\p"
	.string "...Fire on the loading dock?!\n"
	.string "AGAIN?!$"

HalcyonSpire_1F_Text_Receptionist:
	.string "RECEPTIONIST: Sir? SIR! You can't\n"
	.string "leave the escalator!\p"
	.string "...Oh, forget it.$"

HalcyonSpire_1F_Text_FamiliarVoice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somewhere outside, a very familiar\n"
	.string "voice is yelling about a burning\l"
	.string "truck. The escalator is clear.$"

HalcyonSpire_1F_Text_Welcome:
	.string "Welcome to the HALCYON SPIRE. Do\n"
	.string "you have an appointment?$"

HalcyonSpire_1F_Text_ThirdFire:
	.string "That's the third truck fire this\n"
	.string "month. I'm not paid enough for\l"
	.string "this.$"

HalcyonSpire_1F_Text_MaraQuit:
	.string "Ms. THANE resigned this morning.\n"
	.string "On the roof. Into a megaphone.\p"
	.string "The whole district heard it.$"

HalcyonSpire_1F_Text_StaffOnly:
	.string "GUARD: Staff only past this point.$"

HalcyonSpire_1F_Text_Visitor:
	.string "I'm here to sell my land to\n"
	.string "HALCYON. It's not worth much now.\p"
	.string "But they're the only buyer.$"

HalcyonSpire_1F_Text_Clerk:
	.string "Welcome to HALCYON! Building a\n"
	.string "brighter Cinderhall, together!\p"
	.string "...They make us say that.$"

HalcyonSpire_1F_Text_Elevator:
	.string "EXECUTIVE ELEVATOR\n"
	.string "KEYCARD ONLY.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HalcyonSpire_1F_EventScript_Visitor_Burn2::
	msgbox HalcyonSpire_1F_Text_VisitorBurn2, MSGBOX_NPC
	end

HalcyonSpire_1F_EventScript_Visitor_Seal2::
	msgbox HalcyonSpire_1F_Text_VisitorSeal2, MSGBOX_NPC
	end

HalcyonSpire_1F_Text_VisitorBurn2:
	.string "I came to sell my land. There's\n"
	.string "nobody to buy it. So I'm going\l"
	.string "home to live on it.$"

HalcyonSpire_1F_Text_VisitorSeal2:
	.string "The city's giving the land back.\n"
	.string "I came to sign for it. Same desk,\l"
	.string "different paper.$"


HalcyonSpire_1F_EventScript_Clerk_Burn2::
	msgbox HalcyonSpire_1F_Text_ClerkBurn2, MSGBOX_NPC
	end

HalcyonSpire_1F_EventScript_Clerk_Seal2::
	msgbox HalcyonSpire_1F_Text_ClerkSeal2, MSGBOX_NPC
	end

HalcyonSpire_1F_Text_ClerkBurn2:
	.string "Welcome to... I don't know what\n"
	.string "we are now. The lobby's a shelter\l"
	.string "for the burnt-out families.$"

HalcyonSpire_1F_Text_ClerkSeal2:
	.string "Welcome to the CINDERHALL RECORDS\n"
	.string "OFFICE! ...Nobody makes me say\l"
	.string "that. I just like it.$"

@ <<< requiem towns 2
