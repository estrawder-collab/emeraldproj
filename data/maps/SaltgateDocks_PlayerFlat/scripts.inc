@ Ashen Requiem: the player's rented room on Saltgate Docks. Whiteouts respawn here.

SaltgateDocks_PlayerFlat_MapScripts::
	.byte 0

SaltgateDocks_PlayerFlat_EventScript_Landlady::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEMON_GET, SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon
	msgbox SaltgateDocks_PlayerFlat_Text_Rest, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox SaltgateDocks_PlayerFlat_Text_Rested, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::
	msgbox SaltgateDocks_PlayerFlat_Text_Room, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_Text_Room:
	.string "LANDLADY: ILSE sent you? Then the\n"
	.string "room's yours. Rent's whatever you\l"
	.string "can spare.$"

SaltgateDocks_PlayerFlat_Text_Rest:
	.string "LANDLADY: You look like the harbor\n"
	.string "chewed you up and spat you out.\p"
	.string "Sit. Eat something.$"

SaltgateDocks_PlayerFlat_Text_Rested:
	.string "LANDLADY: There. Now go on, before\n"
	.string "the ash settles on you again.$"
