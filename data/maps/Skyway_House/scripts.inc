@ Ashen Requiem: a retired lineman's home on the Skyway pylons (Fortree house 1 layout).

Skyway_House_MapScripts::
	.byte 0

Skyway_House_EventScript_Lineman::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 28, Skyway_House_EventScript_LinemanAfter
	msgbox Skyway_House_Text_Lineman, MSGBOX_DEFAULT
	release
	end

Skyway_House_EventScript_LinemanAfter::
	msgbox Skyway_House_Text_LinemanAfter, MSGBOX_DEFAULT
	release
	end

Skyway_House_EventScript_Grandson::
	msgbox Skyway_House_Text_Grandson, MSGBOX_NPC
	end

Skyway_House_Text_Lineman:
	.string "Thirty years I kept that rail\n"
	.string "running. Every bolt, every weld.\p"
	.string "After the CORE, HALCYON stopped\n"
	.string "paying for repairs.\p"
	.string "That line's held together with\n"
	.string "rust and prayer. I wouldn't ride\l"
	.string "it for all the money in the SPIRE.$"

Skyway_House_Text_LinemanAfter:
	.string "You were on that car? And you're\n"
	.string "standing here?\p"
	.string "I went down to the wreck. The\n"
	.string "coupling wasn't broken, kid.\p"
	.string "It was unbolted. Clean.\p"
	.string "Thirty years. I know the\n"
	.string "difference.$"

Skyway_House_Text_Grandson:
	.string "Grandpa can tell what's wrong with\n"
	.string "a train just by listening to it!$"
