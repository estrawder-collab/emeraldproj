@ Ashen Requiem postgame: the HALCYON RELAY's entrance (New Mauville entrance layout), under the Spire district's harbor
@ door. The STATIC's camp. Built by tools/ashen/gen_postgame_relay.py; scripts written by hand (composed once with the
@ 33-character wrapper). WIRE opens the inner door (VAR_RELAY_STATE 1); after the boss, DEMON waits here with ROTOM.

Relay_Entrance_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Relay_Entrance_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, Relay_Entrance_OnTransition
	.byte 0

Relay_Entrance_OnLoad:
	call_if_eq VAR_RELAY_STATE, 0, Relay_Entrance_EventScript_CloseDoor
	end

Relay_Entrance_EventScript_CloseDoor::
	setmetatile 3, 0, METATILE_Facility_NewMauvilleDoor_Closed_Tile0, TRUE
	setmetatile 4, 0, METATILE_Facility_NewMauvilleDoor_Closed_Tile1, TRUE
	setmetatile 5, 0, METATILE_Facility_NewMauvilleDoor_Closed_Tile2, TRUE
	setmetatile 3, 1, METATILE_Facility_NewMauvilleDoor_Closed_Tile3, TRUE
	setmetatile 4, 1, METATILE_Facility_NewMauvilleDoor_Closed_Tile4, TRUE
	setmetatile 5, 1, METATILE_Facility_NewMauvilleDoor_Closed_Tile5, TRUE
	return

Relay_Entrance_EventScript_OpenDoor::
	setmetatile 3, 0, METATILE_Facility_NewMauvilleDoor_Open_Tile0, FALSE
	setmetatile 4, 0, METATILE_Facility_NewMauvilleDoor_Open_Tile1, FALSE
	setmetatile 5, 0, METATILE_Facility_NewMauvilleDoor_Open_Tile2, FALSE
	setmetatile 3, 1, METATILE_Facility_NewMauvilleDoor_Open_Tile3, TRUE
	setmetatile 4, 1, METATILE_Facility_NewMauvilleDoor_Open_Tile4, FALSE
	setmetatile 5, 1, METATILE_Facility_NewMauvilleDoor_Open_Tile5, TRUE
	special DrawWholeMapView
	return

Relay_Entrance_OnTransition:
	setflag FLAG_HIDE_RELAY_DEMON
	goto_if_unset FLAG_ASHEN_RELAY_BOSS_BEATEN, Relay_Entrance_OnTransitionEnd
	clearflag FLAG_HIDE_RELAY_DEMON
Relay_Entrance_OnTransitionEnd:
	end

Relay_Entrance_EventScript_Door::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Relay_Entrance_Text_DoorLocked, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

Relay_Entrance_EventScript_Wire::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_RELAY_BOSS_BEATEN, Relay_Entrance_EventScript_WireAfter
	goto_if_eq VAR_RELAY_STATE, 1, Relay_Entrance_EventScript_WireHurry
	msgbox Relay_Entrance_Text_WireIntro, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Relay_Entrance_EventScript_WireBurn
	call_if_set FLAG_REQUIEM_SEAL, Relay_Entrance_EventScript_WireSeal
	msgbox Relay_Entrance_Text_WireDoor, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	delay 20
	call Relay_Entrance_EventScript_OpenDoor
	playse SE_BANG
	setvar VAR_RELAY_STATE, 1
	msgbox Relay_Entrance_Text_WireGo, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_WireBurn::
	msgbox Relay_Entrance_Text_WireBurn, MSGBOX_DEFAULT
	return

Relay_Entrance_EventScript_WireSeal::
	msgbox Relay_Entrance_Text_WireSeal, MSGBOX_DEFAULT
	return

Relay_Entrance_EventScript_WireHurry::
	msgbox Relay_Entrance_Text_WireGo, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_WireAfter::
	msgbox Relay_Entrance_Text_WireAfter, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_Lookout::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, Relay_Entrance_EventScript_LookoutBurn
	msgbox Relay_Entrance_Text_LookoutSeal, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_LookoutBurn::
	msgbox Relay_Entrance_Text_LookoutBurn, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_Demon::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_RELAY_ROTOM, Relay_Entrance_EventScript_DemonAgain
	msgbox Relay_Entrance_Text_Demon, MSGBOX_DEFAULT
	givemon SPECIES_ROTOM, 70
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Relay_Entrance_EventScript_DemonNoRoom
	setflag FLAG_ASHEN_RELAY_ROTOM
	playfanfare MUS_OBTAIN_ITEM
	message Relay_Entrance_Text_GotRotom
	waitmessage
	waitfanfare
	msgbox Relay_Entrance_Text_DemonRotom, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_DemonNoRoom::
	msgbox Relay_Entrance_Text_DemonNoRoom, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_EventScript_DemonAgain::
	msgbox Relay_Entrance_Text_DemonAgain, MSGBOX_DEFAULT
	release
	end

Relay_Entrance_Text_DoorLocked:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON maintenance lock holds\n"
	.string "the door shut. WIRE might know a\l"
	.string "way in.$"

Relay_Entrance_Text_WireIntro:
	.string "WIRE: You came. Good. I'm WIRE. I\n"
	.string "run the STATIC's desk at the\l"
	.string "LANTERN PRESS when I'm not down\l"
	.string "here.\p"
	.string "This is HALCYON NET's relay.\n"
	.string "Every PC in CINDERHALL ran\l"
	.string "through these drives. Every\l"
	.string "message, every report.\p"
	.string "And every name HALCYON flagged\n"
	.string "for asking questions. Yours is in\l"
	.string "there. So is your parent's.$"

Relay_Entrance_Text_WireBurn:
	.string "The COVENANT got here first.\n"
	.string "Sister KINDLE's people went in\l"
	.string "with lamp oil.\p"
	.string "They say the lies should burn\n"
	.string "with everything else. I say the\l"
	.string "people on that list deserve to\l"
	.string "know.$"

Relay_Entrance_Text_WireSeal:
	.string "HALCYON got here first. ORIN HASK\n"
	.string "built this network. Now he's\l"
	.string "wiping it before the inquiry can\l"
	.string "read it.\p"
	.string "If those drives go blank, the\n"
	.string "company walks.$"

Relay_Entrance_Text_WireDoor:
	.string "Stand back. HALCYON never changed\n"
	.string "the maintenance codes.$"

Relay_Entrance_Text_WireGo:
	.string "WIRE: The barriers inside run on\n"
	.string "HALCYON's blue and green floor\l"
	.string "switches. Step on one, the other\l"
	.string "color opens.\p"
	.string "The main generator is at the far\n"
	.string "end. The drives are under it. Go.$"

Relay_Entrance_Text_WireAfter:
	.string "WIRE: We've got all of it. Every\n"
	.string "drive, copied twice.\p"
	.string "The LANTERN PRESS is going to\n"
	.string "need a bigger press. And the\l"
	.string "city's going to need a long time\l"
	.string "to read it.$"

Relay_Entrance_Text_LookoutBurn:
	.string "You can smell the oil from here.\n"
	.string "If the COVENANT lights it, the\l"
	.string "whole relay goes up.\p"
	.string "The STATIC doesn't burn things.\n"
	.string "We copy them.$"

Relay_Entrance_Text_LookoutSeal:
	.string "Every few minutes the lights dim.\n"
	.string "That's HASK's wipe eating another\l"
	.string "drive.\p"
	.string "The STATIC doesn't delete things.\n"
	.string "We copy them.$"

Relay_Entrance_Text_Demon:
	.string "DEMON: So you're the one who's\n"
	.string "been typing my passwords all over\l"
	.string "the city.\p"
	.string "I started the STATIC the week the\n"
	.string "CORE went. HALCYON NET was the\l"
	.string "only thing still working in\l"
	.string "CINDERHALL, and it was theirs.\p"
	.string "So I made it ours. One back door\n"
	.string "at a time.\p"
	.string "Something else lived in their\n"
	.string "network the whole time. It's done\l"
	.string "with them now. Take it.$"

Relay_Entrance_Text_GotRotom:
	.string "{PLAYER} received ROTOM!$"

Relay_Entrance_Text_DemonRotom:
	.string "DEMON: It likes machines. Let it\n"
	.string "into a few. It knows how they\l"
	.string "work better than HALCYON ever\l"
	.string "did.\p"
	.string "And keep tuning your POKéMON.\n"
	.string "You've got the kit.$"

Relay_Entrance_Text_DemonNoRoom:
	.string "DEMON: Your party and your boxes\n"
	.string "are full. Make some room, then\l"
	.string "come back.$"

Relay_Entrance_Text_DemonAgain:
	.string "DEMON: The passwords still work.\n"
	.string "They always will. HALCYON never\l"
	.string "changed a single one.\p"
	.string "That's the thing about people who\n"
	.string "think they own a city.$"

