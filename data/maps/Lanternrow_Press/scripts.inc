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
	release
	end

Lanternrow_Press_EventScript_EditorWaiting::
	msgbox Lanternrow_Press_Text_EditorWaiting, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorPrinting::
	msgbox Lanternrow_Press_Text_EditorPrinting, MSGBOX_DEFAULT
	release
	end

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
