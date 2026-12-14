@ Ashen Requiem: the player's rented room on Saltgate Docks. Whiteouts respawn here
@ until the player visits the clinic.

SaltgateDocks_PlayerFlat_MapScripts::
	.byte 0

SaltgateDocks_PlayerFlat_EventScript_Landlady::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEMON_GET, SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon
	goto_if_eq VAR_ASHEN_STORY, 2, SaltgateDocks_PlayerFlat_EventScript_Morning
	checkitem ITEM_TOWN_MAP
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateTownMap
	checkitem ITEM_FIELD_JOURNAL
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateJournal
	msgbox SaltgateDocks_PlayerFlat_Text_Rest, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox SaltgateDocks_PlayerFlat_Text_Rested, MSGBOX_DEFAULT
	release
	end

@ Saves made past the morning scene before the region map existed get the map on the next talk.
SaltgateDocks_PlayerFlat_EventScript_LateTownMap::
	msgbox SaltgateDocks_PlayerFlat_Text_LateTownMap, MSGBOX_DEFAULT
	giveitem ITEM_TOWN_MAP
	release
	end

SaltgateDocks_PlayerFlat_EventScript_LateJournal::
	msgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT
	giveitem ITEM_FIELD_JOURNAL
	release
	end

SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::
	msgbox SaltgateDocks_PlayerFlat_Text_Room, MSGBOX_DEFAULT
	release
	end

@ First talk after the Corin fight: a night's sleep, the Pokedex and some Poke Balls.
SaltgateDocks_PlayerFlat_EventScript_Morning::
	msgbox SaltgateDocks_PlayerFlat_Text_Sleep, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox SaltgateDocks_PlayerFlat_Text_MorningDex, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message SaltgateDocks_PlayerFlat_Text_ReceivedPokedex
	waitfanfare
	waitmessage
	setflag FLAG_SYS_POKEDEX_GET
	special SetUnlockedPokedexFlags
	special EnableNationalPokedex
	msgbox SaltgateDocks_PlayerFlat_Text_TakeBalls, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
	msgbox SaltgateDocks_PlayerFlat_Text_TownMap, MSGBOX_DEFAULT
	giveitem ITEM_TOWN_MAP
	msgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT
	giveitem ITEM_FIELD_JOURNAL
	msgbox SaltgateDocks_PlayerFlat_Text_GoSeeDex, MSGBOX_DEFAULT
	setvar VAR_ASHEN_STORY, 3
	release
	end

@ Whiteout respawn scene (started from field_screen_effect.c, VAR_LAST_TALKED = landlady).
EventScript_AfterWhiteOutLandladyHeal::
	lockall
	applymovement VAR_LAST_TALKED, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox SaltgateDocks_PlayerFlat_Text_WhiteOut, MSGBOX_DEFAULT
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox SaltgateDocks_PlayerFlat_Text_Rested, MSGBOX_DEFAULT
	fadedefaultbgm
	releaseall
	end

SaltgateDocks_PlayerFlat_Text_TownMap:
	.string "And take this map. Old survey of\n"
	.string "CINDERHALL, before the burn.\p"
	.string "The roads are mostly still where\n"
	.string "it says they are.$"

SaltgateDocks_PlayerFlat_Text_LateTownMap:
	.string "LANDLADY: Found this in a drawer.\n"
	.string "Old map of CINDERHALL.\p"
	.string "You get around more than I do.\n"
	.string "Take it.$"

SaltgateDocks_PlayerFlat_Text_WhiteOut:
	.string "LANDLADY: Dragged yourself home\n"
	.string "half-dead again, did you?\p"
	.string "Sit down before you fall down.$"

SaltgateDocks_PlayerFlat_Text_Room:
	.string "LANDLADY: ILSE sent you? Then the\n"
	.string "room's yours. Rent's whatever you\l"
	.string "can spare.$"

SaltgateDocks_PlayerFlat_Text_Sleep:
	.string "LANDLADY: There you are.\n"
	.string "Bed's made. Sleep, now.$"

SaltgateDocks_PlayerFlat_Text_MorningDex:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Morning. Grey light through\n"
	.string "a cracked window.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}LANDLADY: Up already? Good.\p"
	.string "A trainer rented this room before\n"
	.string "you. Left this behind.\p"
	.string "...Didn't come back for it.\n"
	.string "Most don't.$"

SaltgateDocks_PlayerFlat_Text_ReceivedPokedex:
	.string "{PLAYER} received a POKéDEX!$"

SaltgateDocks_PlayerFlat_Text_TakeBalls:
	.string "And these. You'll want them\n"
	.string "if you mean to last.$"

SaltgateDocks_PlayerFlat_Text_GoSeeDex:
	.string "If you want to get anywhere in\n"
	.string "this city, see DEX HARROW.\p"
	.string "Dockmaster. Gym leader. Grump.\n"
	.string "Usually by the old shipyard.$"

SaltgateDocks_PlayerFlat_Text_Rest:
	.string "LANDLADY: You look like the harbor\n"
	.string "chewed you up and spat you out.\p"
	.string "Sit. Eat something.$"

SaltgateDocks_PlayerFlat_Text_Rested:
	.string "LANDLADY: There. Now go on, before\n"
	.string "the ash settles on you again.$"

@ DEMON gives the MON TOOLS key item (portable Mon Tools menu, data/scripts/ashen_mon_tools.inc), then opens it
@ for you if you talk again.
SaltgateDocks_PlayerFlat_EventScript_StatEditor::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_MON_TOOLS, SaltgateDocks_PlayerFlat_EventScript_OpenMonTools
	msgbox SaltgateDocks_PlayerFlat_Text_MonToolsPitch, MSGBOX_DEFAULT
	giveitem ITEM_MON_TOOLS
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_MonToolsDone
	setflag FLAG_RECEIVED_MON_TOOLS
	msgbox SaltgateDocks_PlayerFlat_Text_MonToolsHowTo, MSGBOX_DEFAULT
SaltgateDocks_PlayerFlat_EventScript_MonToolsDone::
	release
	end

SaltgateDocks_PlayerFlat_EventScript_OpenMonTools::
	msgbox SaltgateDocks_PlayerFlat_Text_MonToolsAgain, MSGBOX_DEFAULT
	goto EventScript_AshenMonTools

SaltgateDocks_PlayerFlat_Text_MonToolsPitch:
	.string "DEMON: Heh. I tune POKéMON. Their\n"
	.string "stats, their moves, their nature…\p"
	.string "Here. Take my kit. Saves you\n"
	.string "walking back to me.$"

SaltgateDocks_PlayerFlat_Text_MonToolsHowTo:
	.string "Use the MON TOOLS from your bag.\n"
	.string "Better yet, register them to SELECT.\p"
	.string "Stats, moves, abilities, new\n"
	.string "POKéMON, even the time of day.$"

SaltgateDocks_PlayerFlat_Text_MonToolsAgain:
	.string "DEMON: Forgot how the kit works?\n"
	.string "Fine. I'll open it for you.$"

SaltgateDocks_PlayerFlat_Text_Journal:
	.string "And this notebook. My late\n"
	.string "husband kept one for the PRESS.\l"
	.string "Write down what you find out\n"
	.string "there.\p"
	.string "Somebody should.$"

