@ Ashen Requiem: The Lantern Press (Cozmo's house layout). Story 16 -> 17: hand over the burn manifest.

Lanternrow_Press_MapScripts::
	.byte 0

Lanternrow_Press_EventScript_Editor::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 20, Lanternrow_Press_EventScript_EditorPrinting
	goto_if_ge VAR_ASHEN_STORY, 17, Lanternrow_Press_EventScript_EditorWaiting
	msgbox Lanternrow_Press_Text_EditorReads, MSGBOX_DEFAULT
	setvar VAR_ASHEN_STORY, 17
	call Lanternrow_Press_EventScript_GiveLantern
	release
	end

Lanternrow_Press_EventScript_EditorWaiting::
	call Lanternrow_Press_EventScript_GiveLanternIfMissing
	msgbox Lanternrow_Press_Text_EditorWaiting, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorPrinting::
	call Lanternrow_Press_EventScript_GiveLanternIfMissing
	msgbox Lanternrow_Press_Text_EditorPrinting, MSGBOX_DEFAULT
	release
	end

@ The STORM LANTERN lights dark caves while it's in the bag (the Catacombs under the Old Quarter, badge 7).
@ Saves made past story 17 before the lantern existed get it on the next talk.
Lanternrow_Press_EventScript_GiveLanternIfMissing::
	checkitem ITEM_STORM_LANTERN
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_NopReturn
Lanternrow_Press_EventScript_GiveLantern::
	msgbox Lanternrow_Press_Text_Lantern, MSGBOX_DEFAULT
	giveitem ITEM_STORM_LANTERN
	msgbox Lanternrow_Press_Text_LanternUse, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_Typesetter::
	msgbox Lanternrow_Press_Text_Typesetter, MSGBOX_NPC
	end

Lanternrow_Press_Text_EditorReads:
	.string "EDITOR: The LANTERN PRESS.\n"
	.string "What've you got?\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the BURN MANIFEST.\n"
	.string "The editor reads it twice.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}EDITOR: CORE RESIDUE...\n"
	.string "With a HALCYON stamp.\p"
	.string "This is the biggest story since\n"
	.string "the night of the CORE itself.\p"
	.string "And if I print it, HALCYON burns\n"
	.string "this house down by morning.\p"
	.string "Unless VESPER LANE says we print.\n"
	.string "Her word keeps this street safe.\p"
	.string "Go to her parlor, the big tent.\n"
	.string "If she says yes, we roll.$"

Lanternrow_Press_Text_EditorWaiting:
	.string "EDITOR: Plates are set and the\n"
	.string "ink's mixed. We're waiting on\l"
	.string "VESPER. The big tent, kid.$"

Lanternrow_Press_Text_EditorPrinting:
	.string "EDITOR: VESPER said print it,\n"
	.string "so we're printing it. All night.\p"
	.string "By sunrise every lantern on this\n"
	.string "street will have a copy hanging\l"
	.string "under it.$"

Lanternrow_Press_Text_Typesetter:
	.string "HALCYON owns every paper in the\n"
	.string "city except ours.\p"
	.string "They tried to buy us six times.\n"
	.string "Then they tried matches.$"

Lanternrow_Press_Text_Lantern:
	.string "EDITOR: One more thing.\p"
	.string "HALCYON cuts our power every time\n"
	.string "we print something they hate.\p"
	.string "So we set type by lantern light.\n"
	.string "Take a spare.$"

Lanternrow_Press_Text_LanternUse:
	.string "EDITOR: Keep it in your bag and\n"
	.string "dark places stay lit.\p"
	.string "You'll want it if you ever go\n"
	.string "down into the CATACOMBS under\l"
	.string "the OLD QUARTER.$"

@ >>> static (tools/ashen/gen_static.py)
Lanternrow_Press_EventScript_Static::
	msgbox Lanternrow_Press_Text_Static, MSGBOX_NPC
	end

Lanternrow_Press_Text_Static:
	.string "STATIC OPERATOR: So you found us.\n"
	.string "The STATIC is the LANTERN PRESS's\l"
	.string "quiet half.\p"
	.string "The editors print what HALCYON\n"
	.string "did. We take what HALCYON built\l"
	.string "and hand it back to the city.\p"
	.string "Every password is one of their\n"
	.string "back doors, left open. Some come\l"
	.string "in packs: EASYMODE, HARDMODE,\l"
	.string "QOL, CASSPACK.\p"
	.string "WONDER TRADE runs on their\n"
	.string "network too. Type MONO and a\l"
	.string "type, like MONOFIRE, and it only\l"
	.string "sends you that type.\p"
	.string "Our founder signed every leak\n"
	.string "with one name. When HALCYON\l"
	.string "falls, ask the STATIC in the\l"
	.string "SPIRE district.$"

@ <<< static
