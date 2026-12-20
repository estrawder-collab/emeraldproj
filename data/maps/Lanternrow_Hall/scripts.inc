@ Ashen Requiem: THE LAST LANTERN, Lanternrow_LowerTown (tools/ashen/gen_halls.py; the people here are moved in from the street).

Lanternrow_Hall_MapScripts::
	.byte 0

Lanternrow_Hall_EventScript_Notice::
	msgbox Lanternrow_Hall_Text_Notice, MSGBOX_SIGN
	end

Lanternrow_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE LAST LANTERN. THE LAST\n"
	.string "LANTERN cafe. MARGO's specials on\l"
	.string "the board. The radio stays on\l"
	.string "LANTERN 88.$"
