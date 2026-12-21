@ Ashen Requiem: RUSTLINE EAST YARD (tools/ashen/gen_districts.py).

Rustline_EastYard_MapScripts::
	.byte 0

Rustline_EastYard_EventScript_Sign::
	msgbox Rustline_EastYard_EventScript_Sign_Text, MSGBOX_SIGN
	end

Rustline_EastYard_EventScript_Sign_Text:
	.string "EAST YARD. Through road closed.\n"
	.string "RAILMEN'S HALL in the green car:\l"
	.string "knock and come in.$"

@ >>> hallsign (tools/ashen/gen_strays.py)
Rustline_EastYard_EventScript_HallSign_Rustline_Hall::
	msgbox Rustline_EastYard_Text_HallSign_Rustline_Hall, MSGBOX_SIGN
	end

Rustline_EastYard_Text_HallSign_Rustline_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RAILMEN'S HALL - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The RAILMEN, the radio ham and\n"
	.string "the PRESS's wildlife census.$"

@ <<< hallsign
