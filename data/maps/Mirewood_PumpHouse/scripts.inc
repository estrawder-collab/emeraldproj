@ Ashen Requiem postgame: MIREWOOD PUMP HOUSE (house layout). Halcyon's old outfall station, now Fern's field station.
@ Built by tools/ashen/gen_postgame_mire.py. A medic heals the party in both endings.

Mirewood_PumpHouse_MapScripts::
	.byte 0

Mirewood_PumpHouse_EventScript_Medic::
	lock
	faceplayer
	msgbox Mirewood_PumpHouse_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox Mirewood_PumpHouse_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

Mirewood_PumpHouse_EventScript_Aide::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, Mirewood_PumpHouse_EventScript_AideBurn
	goto_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_PumpHouse_EventScript_AideSealAfter
	msgbox Mirewood_PumpHouse_Text_AideSeal, MSGBOX_DEFAULT
	release
	end

Mirewood_PumpHouse_EventScript_AideSealAfter::
	msgbox Mirewood_PumpHouse_Text_AideSealAfter, MSGBOX_DEFAULT
	release
	end

Mirewood_PumpHouse_EventScript_AideBurn::
	goto_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_PumpHouse_EventScript_AideBurnAfter
	msgbox Mirewood_PumpHouse_Text_AideBurn, MSGBOX_DEFAULT
	release
	end

Mirewood_PumpHouse_EventScript_AideBurnAfter::
	msgbox Mirewood_PumpHouse_Text_AideBurnAfter, MSGBOX_DEFAULT
	release
	end

Mirewood_PumpHouse_EventScript_Log::
	lockall
	msgbox Mirewood_PumpHouse_Text_Log, MSGBOX_DEFAULT
	goto_if_unset FLAG_REQUIEM_SEAL, Mirewood_PumpHouse_EventScript_LogEnd
	goto_if_unset FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_PumpHouse_EventScript_LogEnd
	msgbox Mirewood_PumpHouse_Text_LogVoss, MSGBOX_DEFAULT
Mirewood_PumpHouse_EventScript_LogEnd::
	releaseall
	end

Mirewood_PumpHouse_Text_Medic:
	.string "FIELD MEDIC: Out of the swamp?\n"
	.string "Let me look at your POKéMON.\p"
	.string "Everything that comes in here\n"
	.string "smells of the pool.$"

Mirewood_PumpHouse_Text_MedicDone:
	.string "There. Rinse them off before you\n"
	.string "go back out.$"

Mirewood_PumpHouse_Text_AideBurn:
	.string "FERN'S AIDE: The smoke spoils\n"
	.string "half my samples. I test anyway.\p"
	.string "The COVENANT say the fire cleans.\n"
	.string "The numbers say it moves.$"

Mirewood_PumpHouse_Text_AideBurnAfter:
	.string "FERN'S AIDE: Sister MAELIS came\n"
	.string "through here this morning.\p"
	.string "She asked how to cut a firebreak.\n"
	.string "I showed her.$"

Mirewood_PumpHouse_Text_AideSeal:
	.string "FERN'S AIDE: The readings by the\n"
	.string "black pool spike every night.\p"
	.string "Water doesn't get dirtier on its\n"
	.string "own. Something's wrong out there.$"

Mirewood_PumpHouse_Text_AideSealAfter:
	.string "FERN'S AIDE: VOSS? From the\n"
	.string "decon crew?\p"
	.string "His log names every drum. FERN\n"
	.string "will put it in the LANTERN PRESS.$"

Mirewood_PumpHouse_Text_Log:
	.string "HALCYON INDUSTRIES\n"
	.string "OUTFALL STATION 3 - PUMP LOG\p"
	.string "Contents: CORE coolant, diluted.\n"
	.string "Volume: not to be recorded.\p"
	.string "Authorized: A. THANE$"

Mirewood_PumpHouse_Text_LogVoss:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under it is a newer notebook.\n"
	.string "Every drum, every night. Signed V.$"
