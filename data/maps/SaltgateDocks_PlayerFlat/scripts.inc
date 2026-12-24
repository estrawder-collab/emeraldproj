@ Ashen Requiem: the player's rented room on Saltgate Docks. Whiteouts respawn here
@ until the player visits the clinic.

SaltgateDocks_PlayerFlat_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, SaltgateDocks_PlayerFlat_OnLoadDecor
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
	checkitem ITEM_BOX_LINK
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateBoxLink
	checkitem ITEM_GO_GOGGLES
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateGoggles
	goto_if_lt VAR_ASHEN_STORY, 4, SaltgateDocks_PlayerFlat_EventScript_Rest
	checkitem ITEM_REPEL_CENSER
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_Censer
SaltgateDocks_PlayerFlat_EventScript_Rest::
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

@ Ashen Requiem: the REPEL CENSER (round 23), from the first badge on.
SaltgateDocks_PlayerFlat_EventScript_Censer::
	msgbox SaltgateDocks_PlayerFlat_Text_Censer, MSGBOX_DEFAULT
	giveitem ITEM_REPEL_CENSER
	msgbox SaltgateDocks_PlayerFlat_Text_CenserHow, MSGBOX_DEFAULT
	release
	end

@ Ashen Requiem (round 32): the BOX LINK, with the Pokedex, or on the next talk for older saves.
SaltgateDocks_PlayerFlat_EventScript_LateBoxLink::
	msgbox SaltgateDocks_PlayerFlat_Text_BoxLink, MSGBOX_DEFAULT
	giveitem ITEM_BOX_LINK
	msgbox SaltgateDocks_PlayerFlat_Text_BoxLinkHow, MSGBOX_DEFAULT
	release
	end

@ Ashen Requiem: the GO-GOGGLES (alternate-look toggle, gen_alt_look.py). A new game starts with them in the bag;
@ saves from before they existed get them on the next talk.
SaltgateDocks_PlayerFlat_EventScript_LateGoggles::
	msgbox SaltgateDocks_PlayerFlat_Text_Goggles, MSGBOX_DEFAULT
	giveitem ITEM_GO_GOGGLES
	msgbox SaltgateDocks_PlayerFlat_Text_GogglesHow, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_Text_Goggles:
	.string "LANDLADY: These were in the hall\n"
	.string "cupboard. Storm goggles.\p"
	.string "Last tenant left them. You're out\n"
	.string "in the ash more than anyone.$"

SaltgateDocks_PlayerFlat_Text_GogglesHow:
	.string "Use the GO-GOGGLES from your bag\n"
	.string "to change the look you wear.$"

SaltgateDocks_PlayerFlat_Text_BoxLink:
	.string "Oh, and take this. My husband\n"
	.string "patched it off a HALCYON NET line.\p"
	.string "Every PC box in the city, in your\n"
	.string "pocket. He never paid a penny.$"

SaltgateDocks_PlayerFlat_Text_BoxLinkHow:
	.string "Use the BOX LINK from your bag, or\n"
	.string "register it to SELECT.$"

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
	msgbox SaltgateDocks_PlayerFlat_Text_BoxLink, MSGBOX_DEFAULT
	giveitem ITEM_BOX_LINK
	msgbox SaltgateDocks_PlayerFlat_Text_BoxLinkHow, MSGBOX_DEFAULT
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
	.string "CINDERHALL, before the ASHFALL.\p"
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
	.string "Write down what you find out\l"
	.string "there.\p"
	.string "Somebody should.$"

@ >>> decor (tools/ashen/gen_decor.py)
SaltgateDocks_PlayerFlat_OnLoadDecor::
	special AshenDecorApply
	end

SaltgateDocks_PlayerFlat_EventScript_Decor::
	lockall
	msgbox SaltgateDocks_PlayerFlat_Text_DecorIntro, MSGBOX_DEFAULT
SaltgateDocks_PlayerFlat_EventScript_DecorSpots::
	message SaltgateDocks_PlayerFlat_Text_DecorWhich
	waitmessage
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorSpot0, 0
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorSpot1, 1
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorSpot2, 2
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorSpot3, 3
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorDone, 4
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, SaltgateDocks_PlayerFlat_EventScript_DecorSpot0
	goto_if_eq VAR_RESULT, 1, SaltgateDocks_PlayerFlat_EventScript_DecorSpot1
	goto_if_eq VAR_RESULT, 2, SaltgateDocks_PlayerFlat_EventScript_DecorSpot2
	goto_if_eq VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorSpot3
	goto SaltgateDocks_PlayerFlat_EventScript_DecorEnd

SaltgateDocks_PlayerFlat_EventScript_DecorSpot0::
	setvar VAR_0x8004, 0
	message SaltgateDocks_PlayerFlat_Text_DecorPick
	waitmessage
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt0_0, 0
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt0_1, 1
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt0_2, 2
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorBack, 3
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_ge VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorSpots
	copyvar VAR_0x8005, VAR_RESULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorTry

SaltgateDocks_PlayerFlat_EventScript_DecorSpot1::
	setvar VAR_0x8004, 1
	message SaltgateDocks_PlayerFlat_Text_DecorPick
	waitmessage
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt1_0, 0
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt1_1, 1
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt1_2, 2
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorBack, 3
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_ge VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorSpots
	copyvar VAR_0x8005, VAR_RESULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorTry

SaltgateDocks_PlayerFlat_EventScript_DecorSpot2::
	setvar VAR_0x8004, 2
	message SaltgateDocks_PlayerFlat_Text_DecorPick
	waitmessage
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt2_0, 0
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt2_1, 1
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt2_2, 2
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorBack, 3
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_ge VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorSpots
	copyvar VAR_0x8005, VAR_RESULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorTry

SaltgateDocks_PlayerFlat_EventScript_DecorSpot3::
	setvar VAR_0x8004, 3
	message SaltgateDocks_PlayerFlat_Text_DecorPick
	waitmessage
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt3_0, 0
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt3_1, 1
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorOpt3_2, 2
	dynmultipush SaltgateDocks_PlayerFlat_Text_DecorBack, 3
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_ge VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorSpots
	copyvar VAR_0x8005, VAR_RESULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorTry

SaltgateDocks_PlayerFlat_EventScript_DecorTry::
	special AshenDecorCheck
	goto_if_eq VAR_RESULT, 0, SaltgateDocks_PlayerFlat_EventScript_DecorAlready
	goto_if_eq VAR_RESULT, 1, SaltgateDocks_PlayerFlat_EventScript_DecorSwap
	goto_if_eq VAR_RESULT, 3, SaltgateDocks_PlayerFlat_EventScript_DecorPoor
	msgbox SaltgateDocks_PlayerFlat_Text_DecorBuy, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SaltgateDocks_PlayerFlat_EventScript_DecorSpots
	playse SE_SHOP
	goto SaltgateDocks_PlayerFlat_EventScript_DecorSwap

SaltgateDocks_PlayerFlat_EventScript_DecorSwap::
	fadescreen FADE_TO_BLACK
	special AshenDecorChoose
	special DrawWholeMapView
	playse SE_M_STRENGTH
	fadescreen FADE_FROM_BLACK
	msgbox SaltgateDocks_PlayerFlat_Text_DecorMoved, MSGBOX_DEFAULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorSpots

SaltgateDocks_PlayerFlat_EventScript_DecorAlready::
	msgbox SaltgateDocks_PlayerFlat_Text_DecorAlready, MSGBOX_DEFAULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorSpots

SaltgateDocks_PlayerFlat_EventScript_DecorPoor::
	msgbox SaltgateDocks_PlayerFlat_Text_DecorPoor, MSGBOX_DEFAULT
	goto SaltgateDocks_PlayerFlat_EventScript_DecorSpots

SaltgateDocks_PlayerFlat_EventScript_DecorEnd::
	releaseall
	end

SaltgateDocks_PlayerFlat_Text_DecorIntro:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A DECOR CATALOGUE, dog-eared. The\n"
	.string "landlady has circled “We\l"
	.string "deliver!” in pencil and written\l"
	.string "“ask me first” next to it.$"

SaltgateDocks_PlayerFlat_Text_DecorWhich:
	.string "Change which spot?$"

SaltgateDocks_PlayerFlat_Text_DecorPick:
	.string "Put what there?$"

SaltgateDocks_PlayerFlat_Text_DecorBuy:
	.string "That one costs ¥{STR_VAR_1}.\n"
	.string "Order it?$"

SaltgateDocks_PlayerFlat_Text_DecorMoved:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You shift things around. The room\n"
	.string "looks a little more like yours.$"

SaltgateDocks_PlayerFlat_Text_DecorAlready:
	.string "That's already there.$"

SaltgateDocks_PlayerFlat_Text_DecorPoor:
	.string "That one costs ¥{STR_VAR_1}. You\n"
	.string "can't afford it yet.$"

SaltgateDocks_PlayerFlat_Text_DecorSpot0:
	.string "CORNER$"

SaltgateDocks_PlayerFlat_Text_DecorOpt0_0:
	.string "TWO POTTED PLANTS$"

SaltgateDocks_PlayerFlat_Text_DecorOpt0_1:
	.string "BOOKCASE$"

SaltgateDocks_PlayerFlat_Text_DecorOpt0_2:
	.string "STEREO CABINET$"

SaltgateDocks_PlayerFlat_Text_DecorSpot1:
	.string "TABLE$"

SaltgateDocks_PlayerFlat_Text_DecorOpt1_0:
	.string "TEA TABLE$"

SaltgateDocks_PlayerFlat_Text_DecorOpt1_1:
	.string "MORE CHAIRS$"

SaltgateDocks_PlayerFlat_Text_DecorOpt1_2:
	.string "NO TABLE$"

SaltgateDocks_PlayerFlat_Text_DecorSpot2:
	.string "NOOK$"

SaltgateDocks_PlayerFlat_Text_DecorOpt2_0:
	.string "NOTHING$"

SaltgateDocks_PlayerFlat_Text_DecorOpt2_1:
	.string "BED$"

SaltgateDocks_PlayerFlat_Text_DecorOpt2_2:
	.string "FRIDGE$"

SaltgateDocks_PlayerFlat_Text_DecorSpot3:
	.string "WALL$"

SaltgateDocks_PlayerFlat_Text_DecorOpt3_0:
	.string "WINDOW$"

SaltgateDocks_PlayerFlat_Text_DecorOpt3_1:
	.string "CURTAINS$"

SaltgateDocks_PlayerFlat_Text_DecorOpt3_2:
	.string "TAPESTRY$"

SaltgateDocks_PlayerFlat_Text_DecorDone:
	.string "DONE$"

SaltgateDocks_PlayerFlat_Text_DecorBack:
	.string "BACK$"

@ <<< decor

SaltgateDocks_PlayerFlat_Text_Censer:
	.string "Before you head out again, take my\n"
	.string "old censer. We burned bitter ash\l"
	.string "in it to keep the strays off the\l"
	.string "washing.$"

SaltgateDocks_PlayerFlat_Text_CenserHow:
	.string "Light it from your BAG, or SELECT,\n"
	.string "and no wild POKéMON come near.\p"
	.string "Put it out again when you want to\n"
	.string "find some. It never burns down.$"
