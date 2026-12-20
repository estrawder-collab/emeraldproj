@ Ashen Requiem: THE BATHHOUSE, TheKiln (tools/ashen/gen_halls.py; the people here are moved in from the street).

TheKiln_Hall_MapScripts::
	.byte 0

TheKiln_Hall_EventScript_Notice::
	msgbox TheKiln_Hall_Text_Notice, MSGBOX_SIGN
	end

TheKiln_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE BATHHOUSE. THE KILN\n"
	.string "BATHHOUSE. Spring water piped\l"
	.string "from the terrace. Foundry hands\l"
	.string "first. Leave your soot at the\l"
	.string "door.$"
