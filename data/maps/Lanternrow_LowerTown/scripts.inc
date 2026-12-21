@ Ashen Requiem: LANTERNROW LOWER TOWN (tools/ashen/gen_districts.py).

Lanternrow_LowerTown_MapScripts::
	.byte 0

Lanternrow_LowerTown_EventScript_Sign::
	msgbox Lanternrow_LowerTown_EventScript_Sign_Text, MSGBOX_SIGN
	end

Lanternrow_LowerTown_EventScript_Sign_Text:
	.string "THE LAST LANTERN. Soup, bread,\n"
	.string "and the radio on. Pay what you\l"
	.string "can.$"

@ >>> hallsign (tools/ashen/gen_strays.py)
Lanternrow_LowerTown_EventScript_HallSign_Lanternrow_Hall::
	msgbox Lanternrow_LowerTown_Text_HallSign_Lanternrow_Hall, MSGBOX_SIGN
	end

Lanternrow_LowerTown_Text_HallSign_Lanternrow_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE LAST LANTERN - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MARGO's cafe. Hot food, the\n"
	.string "PRESS's regulars and LANTERN 88\l"
	.string "on the radio.$"

@ <<< hallsign
