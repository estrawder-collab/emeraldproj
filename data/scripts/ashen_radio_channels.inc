@ Ashen Requiem: the PIRATE RADIO's dial (owner's final systems checklist, Safe-House Radio). From the bag / SELECT.
@ 1 LANTERN 88 = EventScript_AshenRadio (gen_radio.py), 2 HALCYON CIVIC by badges, 3 WEATHER (12 March vigil override),
@ 4 ENCRYPTED band (static / the STATIC's whisper from badge 5 / the SPIRE SIPHON with the DECRYPTION KEYCARD).
EventScript_AshenRadioDial::
	lockall
	playse SE_PC_LOGIN
	message AshenRadioDial_Text_Which
	waitmessage
	dynmultipush AshenRadioDial_Text_Ch1, 0x1000
	dynmultipush AshenRadioDial_Text_Ch2, 0x1001
	dynmultipush AshenRadioDial_Text_Ch3, 0x1002
	dynmultipush AshenRadioDial_Text_Ch4, 0x1003
	dynmultipush AshenRadioDial_Text_Cancel, 0x1100
	dynmultistack 0, 0, FALSE, 5, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	closemessage
	goto_if_eq VAR_RESULT, 0x1000, AshenRadioDial_Lantern
	goto_if_eq VAR_RESULT, 0x1001, AshenRadioDial_Civic
	goto_if_eq VAR_RESULT, 0x1002, AshenRadioDial_Weather
	goto_if_eq VAR_RESULT, 0x1003, AshenRadioDial_Crypt
	releaseall
	end

AshenRadioDial_Lantern:
	releaseall
	goto EventScript_AshenRadio

AshenRadioDial_Off:
	msgbox AshenRadio_Text_Off, MSGBOX_DEFAULT
	releaseall
	end

@ ---- HALCYON CIVIC: the company's station, by how far the player has come
AshenRadioDial_Civic:
	goto_if_set FLAG_IS_CHAMPION, AshenRadioDial_Civic4
	goto_if_ge VAR_ASHEN_STORY, 23, AshenRadioDial_Civic3
	goto_if_ge VAR_ASHEN_STORY, 15, AshenRadioDial_Civic2
	goto_if_ge VAR_ASHEN_STORY, 7, AshenRadioDial_Civic1
	msgbox AshenRadioDial_Text_Civic0, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Civic1:
	msgbox AshenRadioDial_Text_Civic1, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Civic2:
	msgbox AshenRadioDial_Text_Civic2, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Civic3:
	msgbox AshenRadioDial_Text_Civic3, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Civic4:
	msgbox AshenRadioDial_Text_Civic4, MSGBOX_DEFAULT
	goto AshenRadioDial_Off

@ ---- WEATHER: the 12 March vigil takes the slot on the day
AshenRadioDial_Weather:
	special AshenAshfallDay
	goto_if_eq VAR_RESULT, TRUE, AshenRadioDial_Vigil
	goto_if_ge VAR_ASHEN_STORY, 10, AshenRadioDial_Weather1
	msgbox AshenRadioDial_Text_Weather0, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Weather1:
	msgbox AshenRadioDial_Text_Weather1, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_Vigil:
	playse SE_PIN
	msgbox AshenRadioDial_Text_Vigil, MSGBOX_DEFAULT
	goto AshenRadioDial_Off

@ ---- ENCRYPTED band
AshenRadioDial_Crypt:
	checkitem ITEM_DECRYPTION_KEYCARD
	goto_if_eq VAR_RESULT, TRUE, AshenRadioDial_CryptKey
	goto_if_ge VAR_ASHEN_STORY, 18, AshenRadioDial_CryptWhisper
	msgbox AshenRadioDial_Text_CryptStatic, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_CryptWhisper:
	msgbox AshenRadioDial_Text_CryptWhisper, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_CryptKey:
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_ge VAR_RESULT, 3, AshenRadioDial_CryptOpen
	msgbox AshenRadioDial_Text_CryptLow, MSGBOX_DEFAULT
	goto AshenRadioDial_Off
AshenRadioDial_CryptOpen:
	playse SE_SELECT
	msgbox AshenRadioDial_Text_CryptOpen, MSGBOX_DEFAULT
	goto AshenRadioDial_Off

AshenRadioDial_Text_Which:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Which band?$"
AshenRadioDial_Text_Ch1:
	.string "LANTERN 88$"
AshenRadioDial_Text_Ch2:
	.string "HALCYON CIVIC$"
AshenRadioDial_Text_Ch3:
	.string "WEATHER$"
AshenRadioDial_Text_Ch4:
	.string "ENCRYPTED$"
AshenRadioDial_Text_Cancel:
	.string "Switch off$"

AshenRadioDial_Text_Civic0:
	.string "...HALCYON CIVIC. Recovery in\n"
	.string "SALTGATE is ahead of schedule.\p"
	.string "New arrivals: report to a CARE\n"
	.string "clinic for your free screening.$"
AshenRadioDial_Text_Civic1:
	.string "...HALCYON CIVIC. RUSTLINE's rail\n"
	.string "yard is cleared for renewal.\p"
	.string "Residents moved on were offered\n"
	.string "fair terms. Stay off the tracks.$"
AshenRadioDial_Text_Civic2:
	.string "...HALCYON CIVIC. The WELLNESS\n"
	.string "OFFICE reminds you: soil reports\l"
	.string "from unlicensed labs are false.\p"
	.string "The INCIDENT was a fire. Fires\n"
	.string "leave ash. Ash washes away.$"
AshenRadioDial_Text_Civic3:
	.string "...HALCYON CIVIC. Agitators are\n"
	.string "printing lies in LANTERNROW.\p"
	.string "Report any copy of the LANTERN\n"
	.string "PRESS to a HALCYON officer.$"
AshenRadioDial_Text_Civic4:
	.string "...HALCYON CIVIC is off the air\n"
	.string "pending review.\p"
	.string "A tape loop plays the company\n"
	.string "jingle over and over.$"

AshenRadioDial_Text_Weather0:
	.string "...CINDERHALL weather. Dry, with\n"
	.string "ash on the wind from the CORE.\p"
	.string "Keep windows shut overnight and\n"
	.string "rinse any crop you mean to eat.$"
AshenRadioDial_Text_Weather1:
	.string "...storm advisory. Rain and dust\n"
	.string "stir the old ash back up.\p"
	.string "GEIGER owners: hot spots flare\n"
	.string "after a storm. Dig with care.$"
AshenRadioDial_Text_Vigil:
	.string "...SPECIAL ADVISORY. Today is\n"
	.string "12 MARCH, the night of the ASHFALL.\p"
	.string "Candles are lit in SALTGATE, the\n"
	.string "OLD QUARTER, LANTERNROW and OLD\l"
	.string "CINDERHALL. The bells ring at 03:12.\p"
	.string "Go gently tonight.$"

AshenRadioDial_Text_CryptStatic:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scrambled static. A voice, maybe,\n"
	.string "chopped to pieces by a cipher.$"
AshenRadioDial_Text_CryptWhisper:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A whisper slips through the\n"
	.string "scrambler...\p"
	.string "...the STATIC hands out keys at\n"
	.string "the LANTERN PRESS. Ask for one...$"
AshenRadioDial_Text_CryptLow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The KEYCARD clicks, but the cipher\n"
	.string "holds. CLEARANCE TOO LOW.\p"
	.string "...SPIRE... percent... do not\n"
	.string "log...$"
AshenRadioDial_Text_CryptOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The KEYCARD clicks. The cipher\n"
	.string "falls away.\p"
	.string "...HALCYON internal. SPIRE FEED\n"
	.string "holding at 96 percent.\p"
	.string "The CORE SIPHON stays open.\n"
	.string "Containment active. Do not log\l"
	.string "this channel.$"
