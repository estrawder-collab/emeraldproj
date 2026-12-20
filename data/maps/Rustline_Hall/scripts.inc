@ Ashen Requiem: RAILMEN'S HALL, Rustline_EastYard (tools/ashen/gen_halls.py; the people here are moved in from the street).

Rustline_Hall_MapScripts::
	.byte 0

Rustline_Hall_EventScript_Notice::
	msgbox Rustline_Hall_Text_Notice, MSGBOX_SIGN
	end

Rustline_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RAILMEN'S HALL. RUSTLINE\n"
	.string "BROTHERHOOD OF RAILMEN. Shuttle\l"
	.string "crews eat free. There are no\l"
	.string "shuttle crews.$"
