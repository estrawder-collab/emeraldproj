@ Ashen Requiem: SafariPreserve_Meadow (tools/ashen/gen_preserve.py; re-run it rather than editing).
SafariPreserve_Meadow_MapScripts::
	.byte 0

SafariPreserve_Meadow_EventScript_Sign::
	msgbox SafariPreserve_Meadow_Text_Sign, MSGBOX_SIGN
	end

SafariPreserve_Meadow_EventScript_Hand::
	msgbox SafariPreserve_Meadow_Text_Hand, MSGBOX_NPC
	end

SafariPreserve_Meadow_EventScript_Keeper::
	lock
	faceplayer
	msgbox SafariPreserve_Meadow_Text_KeeperAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SafariPreserve_Meadow_EventScript_KeeperLeave
	msgbox SafariPreserve_Meadow_Text_KeeperStay, MSGBOX_DEFAULT
	release
	end

SafariPreserve_Meadow_EventScript_KeeperLeave::
	msgbox SafariPreserve_Meadow_Text_KeeperBye, MSGBOX_DEFAULT
	closemessage
	safari_exit
	waitstate
	end

SafariPreserve_Meadow_Text_KeeperAsk:
	.string "I'm ABE, I mind the gate. Your\n"
	.string "time isn't up yet. Leave the\l"
	.string "preserve now?$"
SafariPreserve_Meadow_Text_KeeperStay:
	.string "Take your time. Toss BAIT and\n"
	.string "they settle; toss a ROCK and they\l"
	.string "freeze, but they'll bolt sooner.$"
SafariPreserve_Meadow_Text_KeeperBye:
	.string "Mind the step on the way out.$"
SafariPreserve_Meadow_Text_Sign:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BREEDERS' PRESERVE: THE MEADOW.\n"
	.string "Up: THE WILDWOOD. Right: THE\l"
	.string "LAKESIDE. Fences mended by\l"
	.string "GIDEON, mind them.$"
SafariPreserve_Meadow_Text_Hand:
	.string "The ash never came over the hill\n"
	.string "behind the farm. GRANNY FAY kept\l"
	.string "the old breeding stock alive back\l"
	.string "here, all eight years.\p"
	.string "Now the grounds are open, and the\n"
	.string "POKeMON nobody has seen in\l"
	.string "CINDERHALL since are coming back.$"
