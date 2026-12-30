@ Ashen Requiem: the four battle gimmicks are HALCYON field kit that WREN lifts (Dec 2026).
@ Story 6 (Rustline, after the assessor): MEGA RING + Z-POWER RING + a Z-Crystal by starter.
@ Story 14 (the Kiln, after Voss): TERA ORB + DYNAMAX BAND + Dynamax Candy x3 + Max Soup.
@ Both are given once (checkitem); Wren's uncle in Rustline gives what a later save is missing.

EventScript_AshenGiveRings::
	checkitem ITEM_MEGA_RING
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenGimmickReturn
	msgbox gText_AshenWrenRings, MSGBOX_DEFAULT
EventScript_AshenGiveRingsItems::
	giveitem ITEM_MEGA_RING
	giveitem ITEM_Z_POWER_RING
	switch VAR_STARTER_MON
	case 0, EventScript_AshenGiveGhostiumZ
	case 1, EventScript_AshenGivePoisoniumZ
	case 2, EventScript_AshenGiveFairiumZ
EventScript_AshenGiveRingsNormal::
	giveitem ITEM_NORMALIUM_Z
	msgbox gText_AshenWrenRingsHow, MSGBOX_DEFAULT
	return

EventScript_AshenGiveGhostiumZ::
	giveitem ITEM_GHOSTIUM_Z
	goto EventScript_AshenGiveRingsNormal

EventScript_AshenGivePoisoniumZ::
	giveitem ITEM_POISONIUM_Z
	goto EventScript_AshenGiveRingsNormal

EventScript_AshenGiveFairiumZ::
	giveitem ITEM_FAIRIUM_Z
	goto EventScript_AshenGiveRingsNormal

EventScript_AshenGiveBand::
	checkitem ITEM_DYNAMAX_BAND
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenGimmickReturn
	msgbox gText_AshenWrenBand, MSGBOX_DEFAULT
EventScript_AshenGiveBandItems::
	giveitem ITEM_TERA_ORB
	giveitem ITEM_DYNAMAX_BAND
	giveitem ITEM_DYNAMAX_CANDY, 3
	giveitem ITEM_MAX_SOUP
	msgbox gText_AshenWrenBandHow, MSGBOX_DEFAULT
	return

EventScript_AshenGimmickReturn::
	return

@ Wren's uncle: anything a save past story 6 / 14 is still missing.
EventScript_AshenUncleGimmicks::
	call_if_ge VAR_ASHEN_STORY, 6, EventScript_AshenUncleRings
	call_if_ge VAR_ASHEN_STORY, 14, EventScript_AshenUncleBand
	return

EventScript_AshenUncleRings::
	checkitem ITEM_MEGA_RING
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenGimmickReturn
	lock
	faceplayer
	msgbox gText_AshenUncleKit, MSGBOX_DEFAULT
	call EventScript_AshenGiveRingsItems
	release
	return

EventScript_AshenUncleBand::
	checkitem ITEM_DYNAMAX_BAND
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenGimmickReturn
	lock
	faceplayer
	msgbox gText_AshenUncleKit, MSGBOX_DEFAULT
	call EventScript_AshenGiveBandItems
	release
	return

gText_AshenWrenRings:
	.string "WREN: While you kept that assessor\n"
	.string "busy, I went through his case.\p"
	.string "HALCYON field kit. Look at this.\n"
	.string "They hand it to their own people.\p"
	.string "Well. Now it's yours.$"

gText_AshenWrenRingsHow:
	.string "The MEGA RING wakes a\n"
	.string "MEGA STONE a POKéMON is holding.\p"
	.string "The Z-POWER RING fires a Z-CRYSTAL\n"
	.string "once a battle. Give one to a\l"
	.string "POKéMON that knows a move of its\l"
	.string "type, then pick the move in battle.\p"
	.string "No stones yet. The black market\n"
	.string "in LANTERNROW is said to have some.$"

gText_AshenWrenBand:
	.string "WREN: VOSS came tearing out of the\n"
	.string "tunnel and dropped his whole bag.\p"
	.string "I may have picked it up.\n"
	.string "And not given it back.$"

gText_AshenWrenBandHow:
	.string "The TERA ORB changes a\n"
	.string "POKéMON's type for one battle.\p"
	.string "The DYNAMAX BAND makes one huge\n"
	.string "for three turns. Once a battle\l"
	.string "for each of them.\p"
	.string "DYNAMAX CANDY makes the giant\n"
	.string "form stronger. The MAX SOUP lets\l"
	.string "a few kinds go GIGANTAMAX.\p"
	.string "HALCYON's leaders carry the same\n"
	.string "kit. Watch for it.$"

gText_AshenUncleKit:
	.string "UNCLE: WREN left a bag for you.\n"
	.string "HALCYON kit. She wrote it all down.$"
