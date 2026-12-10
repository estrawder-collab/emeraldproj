@ Ashen Requiem: the player's rented room on Saltgate Docks. Whiteouts respawn here
@ until the player visits the clinic.

SaltgateDocks_PlayerFlat_MapScripts::
	.byte 0

SaltgateDocks_PlayerFlat_EventScript_Landlady::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEMON_GET, SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon
	goto_if_eq VAR_ASHEN_STORY, 2, SaltgateDocks_PlayerFlat_EventScript_Morning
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
	msgbox SaltgateDocks_PlayerFlat_Text_TakeBalls, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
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

@ The Demon stat editor: IVs, EVs and (hidden) nature of one party POKeMON (src/ashen_stat_editor.c).
SaltgateDocks_PlayerFlat_EventScript_StatEditor::
	lock
	faceplayer
	msgbox SaltgateDocks_PlayerFlat_Text_EditorWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	goto_if_ge VAR_0x8004, PARTY_SIZE, SaltgateDocks_PlayerFlat_EventScript_EditorCancel
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, SaltgateDocks_PlayerFlat_EventScript_EditorEgg
	msgbox SaltgateDocks_PlayerFlat_Text_EditorHowTo, MSGBOX_DEFAULT
	closemessage
	special OpenAshenStatEditor
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_EditorCancel
	faceplayer
	msgbox SaltgateDocks_PlayerFlat_Text_EditorDone, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_EventScript_EditorCancel::
	msgbox SaltgateDocks_PlayerFlat_Text_EditorCancel, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_EventScript_EditorEgg::
	msgbox SaltgateDocks_PlayerFlat_Text_EditorEgg, MSGBOX_DEFAULT
	release
	end

@ TESTING ONLY: 99 Rare Candy every time. Remove before release (same as the Lanternrow fence).
SaltgateDocks_PlayerFlat_EventScript_Candy::
	lock
	faceplayer
	msgbox SaltgateDocks_PlayerFlat_Text_CandyPitch, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 99
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_CandyFull
	release
	end

SaltgateDocks_PlayerFlat_EventScript_CandyFull::
	msgbox SaltgateDocks_PlayerFlat_Text_CandyFull, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_PlayerFlat_Text_EditorWhich:
	.string "DEMON: Heh. I tune POKéMON. Their\n"
	.string "potential, their training, even\l"
	.string "their nature.\p"
	.string "Which one?$"

SaltgateDocks_PlayerFlat_Text_EditorHowTo:
	.string "Pick an EV or IV and press A, then\n"
	.string "left and right change it. Up maxes\l"
	.string "it, down zeroes it.\p"
	.string "The nature's at the bottom. L and R\n"
	.string "flip through your party. SELECT\l"
	.string "maxes every IV. B when you're done.$"

SaltgateDocks_PlayerFlat_Text_EditorDone:
	.string "DEMON: Done. Feel the difference?$"

SaltgateDocks_PlayerFlat_Text_EditorCancel:
	.string "DEMON: Suit yourself.$"

SaltgateDocks_PlayerFlat_Text_EditorEgg:
	.string "DEMON: An EGG? Hatch it first.$"

SaltgateDocks_PlayerFlat_Text_CandyPitch:
	.string "These fell off a HALCYON truck.\n"
	.string "Take them. On the house.$"

SaltgateDocks_PlayerFlat_Text_CandyFull:
	.string "Your bag's stuffed. Use some\n"
	.string "first.$"
