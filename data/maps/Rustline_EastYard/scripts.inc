@ Ashen Requiem: RUSTLINE EAST YARD (tools/ashen/gen_districts.py).

Rustline_EastYard_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rustline_EastYard_EventScript_FactionsTransition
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

@ >>> factions
Rustline_EastYard_EventScript_FactionsTransition::
	call Rustline_EastYard_EventScript_RustTransition
	return

Rustline_EastYard_EventScript_RustTransition::
	setvar VAR_0x8004, 0
	special AshenCampStands
	goto_if_eq VAR_RESULT, FALSE, Rustline_EastYard_EventScript_RustHide
	clearflag FLAG_TEMP_11
	return
Rustline_EastYard_EventScript_RustHide::
	setflag FLAG_TEMP_11
	return

Rustline_EastYard_EventScript_RustDealer::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EastYard_EventScript_RustMenu
	setvar VAR_0x8004, 0
	special AshenCampFound
	msgbox Rustline_EastYard_Text_RustIntro, MSGBOX_DEFAULT
Rustline_EastYard_EventScript_RustMenu::
	message Rustline_EastYard_Text_RustWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, AshenRust_Text_Trade, AshenRust_Text_Drive, AshenRust_Text_Burner, gText_Cancel2
	switch VAR_RESULT
	case 0, Rustline_EastYard_EventScript_RustTrade
	case 1, Rustline_EastYard_EventScript_RustDrive
	case 2, Rustline_EastYard_EventScript_RustBurner
	msgbox AshenRust_Text_Bye, MSGBOX_DEFAULT
	release
	end

Rustline_EastYard_EventScript_RustTrade::
	message AshenRust_Text_Stock
	waitmessage
	special AshenBlackMarketOpen
	pokemart Rustline_EastYard_RustStock
	special AshenBlackMarketClose
	goto Rustline_EastYard_EventScript_RustMenu

Rustline_EastYard_EventScript_RustBurner::
	call AshenRust_EventScript_Burner
	goto Rustline_EastYard_EventScript_RustMenu

Rustline_EastYard_EventScript_RustDrive::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 6
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EastYard_EventScript_RustDriveAgain
	specialvar VAR_RESULT, AshenCampSnitch
	goto_if_eq VAR_RESULT, TRUE, AshenRust_EventScript_Snitch
	msgbox Rustline_EastYard_Text_RustDrive, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Rustline_EastYard_EventScript_RustMenu
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_NoMoney
	removemoney 2000
	playse SE_SHOP
	waitse
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 6
	special AshenBitSet
Rustline_EastYard_EventScript_RustDriveRead::
	playse SE_PC_LOGIN
	msgbox AshenRust_Text_Plug, MSGBOX_DEFAULT
	msgbox Text_AshenTerminal_0, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 0
	special AshenBitSet
	goto Rustline_EastYard_EventScript_RustMenu

Rustline_EastYard_EventScript_RustDriveAgain::
	msgbox AshenRust_Text_DriveAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Rustline_EastYard_EventScript_RustDriveRead
	goto Rustline_EastYard_EventScript_RustMenu

Rustline_EastYard_EventScript_RustMedic::
	lock
	faceplayer
	msgbox Rustline_EastYard_Text_RustMedic, MSGBOX_DEFAULT
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox AshenRust_Text_Healed, MSGBOX_DEFAULT
	release
	end

	.align 2
Rustline_EastYard_RustStock:
	.2byte ITEM_TM_THIEF
	.2byte ITEM_TM_TORMENT
	.2byte ITEM_TM_SNATCH
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_SAFETY_GOGGLES
	.2byte ITEM_DIM_RAD_TONIC
	.2byte ITEM_DIM_RAD_STIM
	.2byte ITEM_DIM_ASH_CANDY
	.2byte ITEM_DECON_SPRAY
	.2byte ITEM_FILTERED_RATIONS
	.2byte ITEM_LEAD_LINED_VEST
	pokemartlistend

Rustline_EastYard_Text_RustIntro:
	.string "MAGGS: RUSTBREAKERS. We strip\n"
	.string "what HALCYON left in the yards\l"
	.string "and sell it back to the people it\l"
	.string "belonged to.\p"
	.string "Nobody here asks to see your\n"
	.string "file. Buying?$"

Rustline_EastYard_Text_RustWhat:
	.string "MAGGS: What'll it be?$"

Rustline_EastYard_Text_RustDrive:
	.string "MAGGS: Pulled this off a HALCYON\n"
	.string "ops terminal we cut out of the\l"
	.string "depot. It still has the night\l"
	.string "shift's orders on it. ¥2000 and\l"
	.string "it's yours. Deal?$"

Rustline_EastYard_Text_RustMedic:
	.string "PATCH: Camp rules. Nobody bleeds\n"
	.string "here, file or no file. Let's see\l"
	.string "them.$"

@ <<< factions
