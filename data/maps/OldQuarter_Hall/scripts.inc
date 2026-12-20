@ Ashen Requiem: THE VIGIL HOUSE, OldQuarter (tools/ashen/gen_halls.py; the people here are moved in from the street).

OldQuarter_Hall_MapScripts::
	.byte 0

OldQuarter_Hall_EventScript_Notice::
	msgbox OldQuarter_Hall_Text_Notice, MSGBOX_SIGN
	end

OldQuarter_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE VIGIL HOUSE. Candles for the\n"
	.string "412. Take one, light one. The\l"
	.string "house stays open all night.$"
