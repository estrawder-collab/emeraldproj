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

@ >>> mural (tools/ashen/gen_strays.py)
Rustline_EastYard_EventScript_MuralLuce::
	lock
	faceplayer
	goto EventScript_AshenMuralLuce
	end

Rustline_EastYard_EventScript_MuralWall::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EastYard_EventScript_MuralWallDone
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_EastYard_EventScript_MuralWallRust
	special AshenMuralPainted
	msgbox Rustline_EastYard_Text_MuralWallPrimed, MSGBOX_DEFAULT
	releaseall
	end

Rustline_EastYard_EventScript_MuralWallRust::
	msgbox Rustline_EastYard_Text_MuralWallRust, MSGBOX_DEFAULT
	releaseall
	end

Rustline_EastYard_EventScript_MuralWallDone::
	msgbox Rustline_EastYard_Text_MuralWallDone, MSGBOX_DEFAULT
	releaseall
	end

Rustline_EastYard_Text_MuralWallRust:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A rusted boxcar. Someone has\n"
	.string "scrubbed one side back to bare\l"
	.string "metal.$"

Rustline_EastYard_Text_MuralWallPrimed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The side of the boxcar is primed\n"
	.string "grey. Chalk lines show a street\l"
	.string "of shops, a tram, a fountain and\l"
	.string "a sky.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Colors on the wall so far:\n"
	.string "{STR_VAR_2}.$"

Rustline_EastYard_Text_MuralWallDone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The boxcar is a street again: red\n"
	.string "awnings, a yellow tram, green\l"
	.string "trees along a blue canal, pink\l"
	.string "blossom on the fountain and a\l"
	.string "purple evening sky.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Painted in a corner, small:\n"
	.string "CINDERHALL, THE NIGHT BEFORE.\l"
	.string "LUCE.$"

@ <<< mural
