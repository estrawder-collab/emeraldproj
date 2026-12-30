@ Ashen Requiem: Wren's scrap workshop (bike shop layout).

Rustline_Workshop_MapScripts::
	.byte 0

Rustline_Workshop_EventScript_Wren::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, Rustline_Workshop_EventScript_WrenAfterBadge
	goto_if_set FLAG_FOUND_PARENT_ID, Rustline_Workshop_EventScript_WrenAfterDepot
	msgbox Rustline_Workshop_Text_WrenNadia, MSGBOX_DEFAULT
	goto_if_set FLAG_RECEIVED_WREN_GIFT, Rustline_Workshop_EventScript_WrenEnd
	msgbox Rustline_Workshop_Text_WrenGift, MSGBOX_DEFAULT
	giveitem ITEM_GREAT_BALL, 3
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_WREN_GIFT
	msgbox Rustline_Workshop_Text_WrenGiftAfter, MSGBOX_DEFAULT
	release
	end

Rustline_Workshop_EventScript_WrenEnd::
	release
	end

Rustline_Workshop_EventScript_WrenAfterDepot::
	special BufferPlayerSurname
	msgbox Rustline_Workshop_Text_WrenAfterDepot, MSGBOX_DEFAULT
	call EventScript_AshenGiveRings   @ Dec 2026: the HALCYON field kit
	release
	end

Rustline_Workshop_EventScript_WrenAfterBadge::
	call EventScript_AshenGiveRings   @ Dec 2026: the HALCYON field kit
	msgbox Rustline_Workshop_Text_WrenAfterBadge, MSGBOX_DEFAULT
	release
	end

Rustline_Workshop_EventScript_Uncle::
	call EventScript_AshenUncleGimmicks   @ Dec 2026: HALCYON kit for saves that missed Wren
	call_if_ge VAR_ASHEN_STORY, 7, Rustline_Workshop_EventScript_TryGiveBike   @ bike
	goto_if_ge VAR_ASHEN_STORY, 39, EventScript_AshenShuttleUncle   @ shuttle
	msgbox Rustline_Workshop_Text_Uncle, MSGBOX_NPC
	end

Rustline_Workshop_Text_WrenNadia:
	.string "WREN: You came! Okay, listen.\p"
	.string "NADIA runs the gym, but she won't\n"
	.string "battle anyone right now.\p"
	.string "HALCYON's trying to scrap the\n"
	.string "last car from the CORE SHUTTLE.\l"
	.string "It's in the depot, west side.\p"
	.string "NADIA's been standing in front of\n"
	.string "it for two days so they can't.\p"
	.string "If someone kicked HALCYON out of\n"
	.string "there... she'd owe them a battle.$"

Rustline_Workshop_Text_WrenGift:
	.string "Here. Pulled these out of a\n"
	.string "flooded freight car. Still good!$"

Rustline_Workshop_Text_WrenGiftAfter:
	.string "Don't ask what else was in there.$"

Rustline_Workshop_Text_WrenAfterDepot:
	.string "WREN: You found something in the\n"
	.string "SHUTTLE car? An ID?\p"
	.string "{STR_VAR_1}... that name was on\n"
	.string "the crew list they posted after.\p"
	.string "The list of people they blamed.\p"
	.string "...Go win NADIA's badge. Then we\n"
	.string "figure out who wrote that list.$"

Rustline_Workshop_Text_WrenAfterBadge:
	.string "WREN: Two badges! You're actually\n"
	.string "good at this.\p"
	.string "HALCYON shut the west road to\n"
	.string "GARDENSHADE. Head over there,\l"
	.string "I've got an idea.\p"
	.string "And I'm coming with you after.\n"
	.string "No arguments.$"

Rustline_Workshop_Text_Uncle:
	.string "WREN's been fixing things since\n"
	.string "she could hold a wrench.\p"
	.string "Lost her folks in the blast.\n"
	.string "Never lost her nerve.$"

@ Ashen Requiem: the SCRAP BIKE (ITEM_MACH_BIKE renamed). After badge 2; older saves get it on the next talk.
Rustline_Workshop_EventScript_TryGiveBike::
	checkitem ITEM_BOX_LINK   @ round 32: older saves that left Saltgate before the BOX LINK existed
	call_if_eq VAR_RESULT, FALSE, Rustline_Workshop_EventScript_GiveBoxLink
	checkitem ITEM_MACH_BIKE
	goto_if_eq VAR_RESULT, TRUE, Rustline_Workshop_EventScript_BikeDone
	lock
	faceplayer
	msgbox Rustline_Workshop_Text_BikeIntro, MSGBOX_DEFAULT
	giveitem ITEM_MACH_BIKE
	msgbox Rustline_Workshop_Text_BikeExplain, MSGBOX_DEFAULT
	release
Rustline_Workshop_EventScript_BikeDone::
	return

Rustline_Workshop_EventScript_GiveBoxLink::
	lock
	faceplayer
	msgbox Rustline_Workshop_Text_BoxLink, MSGBOX_DEFAULT
	giveitem ITEM_BOX_LINK
	release
	return

Rustline_Workshop_Text_BoxLink:
	.string "UNCLE: You haul your POKeMON to a\n"
	.string "clinic every time? Here.\p"
	.string "A BOX LINK. Tapped into HALCYON\n"
	.string "NET's storage. Use it anywhere.$"

Rustline_Workshop_Text_BikeIntro:
	.string "UNCLE: Hold on. WREN says you walk\n"
	.string "everywhere. In this ash? No.\p"
	.string "I built this out of three wrecks\n"
	.string "from the depot. It's ugly. It's fast.$"

Rustline_Workshop_Text_BikeExplain:
	.string "UNCLE: The SCRAP BIKE. Register it\n"
	.string "to SELECT and you're off.\p"
	.string "Not indoors. Not in the gym. And if\n"
	.string "it squeaks, that's character.$"
