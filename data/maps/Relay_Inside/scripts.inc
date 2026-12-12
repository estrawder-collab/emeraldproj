@ Ashen Requiem postgame: the HALCYON RELAY (New Mauville inside layout). The blue/green barrier switches are vanilla's.
@ BURN: Covenant burners + SISTER KINDLE at the generator -> RAIKOU. SEAL: HALCYON wipe crew + ORIN HASK -> MAGEARNA.
@ Built by tools/ashen/gen_postgame_relay.py; scripts written by hand.

Relay_Inside_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, Relay_Inside_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, Relay_Inside_OnTransition
	.byte 0

Relay_Inside_OnResume:
	call_if_eq VAR_TEMP_1, 1, Relay_Inside_EventScript_SetBarrierStateBlueButton
	call_if_eq VAR_TEMP_2, 1, Relay_Inside_EventScript_SetBarrierStateGreenButton
	end

Relay_Inside_OnTransition:
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 0
	setflag FLAG_HIDE_RELAY_BURN
	setflag FLAG_HIDE_RELAY_SEAL
	setflag FLAG_HIDE_RELAY_KINDLE
	setflag FLAG_HIDE_RELAY_HASK
	setflag FLAG_HIDE_RELAY_RAIKOU
	setflag FLAG_HIDE_RELAY_MAGEARNA
	goto_if_set FLAG_REQUIEM_BURN, Relay_Inside_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, Relay_Inside_EventScript_SetupSeal
	end

Relay_Inside_EventScript_SetupBurn::
	clearflag FLAG_HIDE_RELAY_BURN
	goto_if_set FLAG_ASHEN_RELAY_BOSS_BEATEN, Relay_Inside_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_RELAY_KINDLE
	end

Relay_Inside_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_RAIKOU_CAUGHT, Relay_Inside_EventScript_SetupEnd
	clearflag FLAG_HIDE_RELAY_RAIKOU
	end

Relay_Inside_EventScript_SetupSeal::
	clearflag FLAG_HIDE_RELAY_SEAL
	goto_if_set FLAG_ASHEN_RELAY_BOSS_BEATEN, Relay_Inside_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_RELAY_HASK
	end

Relay_Inside_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_MAGEARNA_CAUGHT, Relay_Inside_EventScript_SetupEnd
	clearflag FLAG_HIDE_RELAY_MAGEARNA
Relay_Inside_EventScript_SetupEnd::
	end

Relay_Inside_EventScript_BlueButton::
	lockall
	setvar VAR_TEMP_1, 1
	setvar VAR_TEMP_2, 0
	playse SE_PIN
	call Relay_Inside_EventScript_SetBarrierStateBlueButton
	special DrawWholeMapView
	releaseall
	end

Relay_Inside_EventScript_GreenButton::
	lockall
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 1
	playse SE_PIN
	call Relay_Inside_EventScript_SetBarrierStateGreenButton
	special DrawWholeMapView
	releaseall
	end

Relay_Inside_EventScript_SetBarrierStateBlueButton::
	setmetatile 23, 34, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 23, 35, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 23, 36, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 23, 37, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 10, 16, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 10, 17, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 10, 18, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 10, 19, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 10, 0, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 10, 1, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 10, 2, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 10, 3, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 37, 33, METATILE_BikeShop_Barrier_Green_Top, TRUE
	setmetatile 37, 34, METATILE_BikeShop_Barrier_Green_TopMid, TRUE
	setmetatile 37, 35, METATILE_BikeShop_Barrier_Green_BottomMid, TRUE
	setmetatile 37, 36, METATILE_BikeShop_Barrier_Green_Bottom, TRUE
	setmetatile 28, 22, METATILE_BikeShop_Barrier_Green_Top, TRUE
	setmetatile 28, 23, METATILE_BikeShop_Barrier_Green_TopMid, TRUE
	setmetatile 28, 24, METATILE_BikeShop_Barrier_Green_BottomMid, TRUE
	setmetatile 28, 25, METATILE_BikeShop_Barrier_Green_Bottom, TRUE
	setmetatile 10, 24, METATILE_BikeShop_Barrier_Green_Top, TRUE
	setmetatile 10, 25, METATILE_BikeShop_Barrier_Green_TopMid, TRUE
	setmetatile 10, 26, METATILE_BikeShop_Barrier_Green_BottomMid, TRUE
	setmetatile 10, 27, METATILE_BikeShop_Barrier_Green_Bottom, TRUE
	setmetatile 21, 2, METATILE_BikeShop_Barrier_Green_Top, TRUE
	setmetatile 21, 3, METATILE_BikeShop_Barrier_Green_TopMid, TRUE
	setmetatile 21, 4, METATILE_BikeShop_Barrier_Green_BottomMid, TRUE
	setmetatile 21, 5, METATILE_BikeShop_Barrier_Green_Bottom, TRUE
	setmetatile 6, 11, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 13, 10, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 16, 22, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 4, 26, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 30, 38, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 2, 11, METATILE_BikeShop_Button_Green, FALSE
	setmetatile 17, 10, METATILE_BikeShop_Button_Green, FALSE
	setmetatile 25, 18, METATILE_BikeShop_Button_Green, FALSE
	setmetatile 18, 36, METATILE_BikeShop_Button_Green, FALSE
	return

Relay_Inside_EventScript_SetBarrierStateGreenButton::
	setmetatile 23, 34, METATILE_BikeShop_Barrier_Blue_Top, TRUE
	setmetatile 23, 35, METATILE_BikeShop_Barrier_Blue_TopMid, TRUE
	setmetatile 23, 36, METATILE_BikeShop_Barrier_Blue_BottomMid, TRUE
	setmetatile 23, 37, METATILE_BikeShop_Barrier_Blue_Bottom, TRUE
	setmetatile 10, 16, METATILE_BikeShop_Barrier_Blue_Top, TRUE
	setmetatile 10, 17, METATILE_BikeShop_Barrier_Blue_TopMid, TRUE
	setmetatile 10, 18, METATILE_BikeShop_Barrier_Blue_BottomMid, TRUE
	setmetatile 10, 19, METATILE_BikeShop_Barrier_Blue_Bottom, TRUE
	setmetatile 10, 0, METATILE_BikeShop_Barrier_Blue_Top, TRUE
	setmetatile 10, 1, METATILE_BikeShop_Barrier_Blue_TopMid, TRUE
	setmetatile 10, 2, METATILE_BikeShop_Barrier_Blue_BottomMid, TRUE
	setmetatile 10, 3, METATILE_BikeShop_Barrier_Blue_Bottom, TRUE
	setmetatile 37, 33, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 37, 34, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 37, 35, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 37, 36, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 28, 22, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 28, 23, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 28, 24, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 28, 25, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 10, 24, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 10, 25, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 10, 26, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 10, 27, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 21, 2, METATILE_BikeShop_Barrier_Hidden_Top, TRUE
	setmetatile 21, 3, METATILE_BikeShop_Barrier_Hidden_Bottom, TRUE
	setmetatile 21, 4, METATILE_BikeShop_Floor_Shadow_Top, FALSE
	setmetatile 21, 5, METATILE_BikeShop_Wall_Edge_Top, FALSE
	setmetatile 2, 11, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 17, 10, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 25, 18, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 18, 36, METATILE_BikeShop_Button_Pressed, FALSE
	setmetatile 6, 11, METATILE_BikeShop_Button_Blue, FALSE
	setmetatile 13, 10, METATILE_BikeShop_Button_Blue, FALSE
	setmetatile 16, 22, METATILE_BikeShop_Button_Blue, FALSE
	setmetatile 4, 26, METATILE_BikeShop_Button_Blue, FALSE
	setmetatile 30, 38, METATILE_BikeShop_Button_Blue, FALSE
	return

Relay_Inside_EventScript_Generator::
	lockall
	goto_if_set FLAG_ASHEN_RELAY_BOSS_BEATEN, Relay_Inside_EventScript_GeneratorCopying
	goto_if_set FLAG_REQUIEM_BURN, Relay_Inside_EventScript_GeneratorOil
	msgbox Relay_Inside_Text_GeneratorWipe, MSGBOX_DEFAULT
	releaseall
	end

Relay_Inside_EventScript_GeneratorOil::
	msgbox Relay_Inside_Text_GeneratorOil, MSGBOX_DEFAULT
	releaseall
	end

Relay_Inside_EventScript_GeneratorCopying::
	msgbox Relay_Inside_Text_GeneratorCopying, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------- BURN ----------------
Relay_Inside_EventScript_Cinder::
	trainerbattle_single TRAINER_RELAY_CINDER, Relay_Inside_Text_CinderIntro, Relay_Inside_Text_CinderDefeat
	msgbox Relay_Inside_Text_CinderPost, MSGBOX_AUTOCLOSE
	end

Relay_Inside_EventScript_Sooth::
	trainerbattle_single TRAINER_RELAY_SOOTH, Relay_Inside_Text_SoothIntro, Relay_Inside_Text_SoothDefeat
	msgbox Relay_Inside_Text_SoothPost, MSGBOX_AUTOCLOSE
	end

Relay_Inside_EventScript_Kindle::
	lock
	faceplayer
	msgbox Relay_Inside_Text_KindleIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_RELAY_KINDLE, Relay_Inside_Text_KindleDefeat
	msgbox Relay_Inside_Text_KindleAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_RELAY_BOSS_BEATEN
	removeobject LOCALID_RELAY_KINDLE
	fadescreen FADE_FROM_BLACK
	msgbox Relay_Inside_Text_Overload, MSGBOX_DEFAULT
	closemessage
	playse SE_THUNDER
	delay 30
	clearflag FLAG_HIDE_RELAY_RAIKOU
	addobject LOCALID_RELAY_RAIKOU
	playmoncry SPECIES_RAIKOU, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Relay_Inside_Text_RaikouAppears, MSGBOX_DEFAULT
	release
	end

Relay_Inside_EventScript_Raikou::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_RAIKOU, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_RAIKOU, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Relay_Inside_EventScript_RaikouCaught
	msgbox Relay_Inside_Text_RaikouStays, MSGBOX_DEFAULT
	release
	end

Relay_Inside_EventScript_RaikouCaught::
	setflag FLAG_ASHEN_RAIKOU_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL ----------------
Relay_Inside_EventScript_Oneil::
	trainerbattle_single TRAINER_RELAY_ONEIL, Relay_Inside_Text_OneilIntro, Relay_Inside_Text_OneilDefeat
	msgbox Relay_Inside_Text_OneilPost, MSGBOX_AUTOCLOSE
	end

Relay_Inside_EventScript_Prakash::
	trainerbattle_single TRAINER_RELAY_PRAKASH, Relay_Inside_Text_PrakashIntro, Relay_Inside_Text_PrakashDefeat
	msgbox Relay_Inside_Text_PrakashPost, MSGBOX_AUTOCLOSE
	end

Relay_Inside_EventScript_Hask::
	lock
	faceplayer
	msgbox Relay_Inside_Text_HaskIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_RELAY_HASK, Relay_Inside_Text_HaskDefeat
	msgbox Relay_Inside_Text_HaskAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_RELAY_BOSS_BEATEN
	removeobject LOCALID_RELAY_HASK
	fadescreen FADE_FROM_BLACK
	msgbox Relay_Inside_Text_WipeStops, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	delay 30
	clearflag FLAG_HIDE_RELAY_MAGEARNA
	addobject LOCALID_RELAY_MAGEARNA
	playmoncry SPECIES_MAGEARNA, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Relay_Inside_Text_MagearnaAppears, MSGBOX_DEFAULT
	release
	end

Relay_Inside_EventScript_Magearna::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MAGEARNA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_MAGEARNA, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Relay_Inside_EventScript_MagearnaCaught
	msgbox Relay_Inside_Text_MagearnaStays, MSGBOX_DEFAULT
	release
	end

Relay_Inside_EventScript_MagearnaCaught::
	setflag FLAG_ASHEN_MAGEARNA_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

Relay_Inside_Text_GeneratorOil:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HALCYON NET's main generator. The\n"
	.string "drive racks under it drip with\l"
	.string "lamp oil.$"

Relay_Inside_Text_GeneratorWipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HALCYON NET's main generator. A\n"
	.string "terminal on the drive rack reads:\l"
	.string "WIPE IN PROGRESS.$"

Relay_Inside_Text_GeneratorCopying:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The STATIC's cables run into\n"
	.string "every drive. A terminal reads:\l"
	.string "COPYING.$"

Relay_Inside_Text_CinderIntro:
	.string "The drives burn tonight, and\n"
	.string "every lie on them with it!$"

Relay_Inside_Text_CinderDefeat:
	.string "The oil's still down there...$"

Relay_Inside_Text_CinderPost:
	.string "Sister KINDLE says a record is\n"
	.string "just a lie that hasn't burned\l"
	.string "yet.$"

Relay_Inside_Text_SoothIntro:
	.string "You smell that? That's the end of\n"
	.string "HALCYON's memory.$"

Relay_Inside_Text_SoothDefeat:
	.string "Fine. Smoke can wait.$"

Relay_Inside_Text_SoothPost:
	.string "Sister MAELIS walks the burn line\n"
	.string "now. KINDLE didn't like that. So\l"
	.string "KINDLE came here.$"

Relay_Inside_Text_KindleIntro:
	.string "KINDLE: The engineer's child.\n"
	.string "MAELIS sends her regards, I'm\l"
	.string "sure. She's gone soft.\p"
	.string "These drives hold eight years of\n"
	.string "HALCYON's lies. The fire took the\l"
	.string "city. It should take its memory\l"
	.string "too.\p"
	.string "Nobody needs to read the names.\n"
	.string "They need to forget them. Stand\l"
	.string "aside, or burn with them.$"

Relay_Inside_Text_KindleDefeat:
	.string "KINDLE: ...The fire goes out.\n"
	.string "Again.$"

Relay_Inside_Text_KindleAfter:
	.string "KINDLE: Copy them, then. Read\n"
	.string "every name.\p"
	.string "Just don't tell me the city is\n"
	.string "better for remembering. Tell me\l"
	.string "in ten years.$"

Relay_Inside_Text_Overload:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}KINDLE is gone. The oil-soaked\n"
	.string "generator crackles. Sparks run\l"
	.string "along the racks!$"

Relay_Inside_Text_RaikouAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RAIKOU stands where the lightning\n"
	.string "struck, its fur still crackling.$"

Relay_Inside_Text_RaikouStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RAIKOU shakes off the sparks and\n"
	.string "keeps watch over the drives.$"

Relay_Inside_Text_OneilIntro:
	.string "HALCYON property! Every byte of\n"
	.string "it!$"

Relay_Inside_Text_OneilDefeat:
	.string "The wipe's still running. Not my\n"
	.string "problem anymore.$"

Relay_Inside_Text_OneilPost:
	.string "HASK pays double for this shift.\n"
	.string "Now I see why.$"

Relay_Inside_Text_PrakashIntro:
	.string "Sixty drives left! Don't touch\n"
	.string "anything!$"

Relay_Inside_Text_PrakashDefeat:
	.string "Fifty-nine drives left...$"

Relay_Inside_Text_PrakashPost:
	.string "I just run the scripts. Mr. HASK\n"
	.string "wrote them.$"

Relay_Inside_Text_HaskIntro:
	.string "HASK: Ah. The engineer's child. I\n"
	.string "knew your parent. Good engineer.\l"
	.string "Asked too many questions.\p"
	.string "I built HALCYON NET. Every PC,\n"
	.string "every relay, every back door your\l"
	.string "little friends upstairs keep\l"
	.string "using.\p"
	.string "These drives are mine. If the\n"
	.string "inquiry wants to read them, it\l"
	.string "can read nothing.$"

Relay_Inside_Text_HaskDefeat:
	.string "HASK: ...Fine. Fine! It was a\n"
	.string "good network.$"

Relay_Inside_Text_HaskAfter:
	.string "HASK: The wipe stops when I stop\n"
	.string "it. There. Stopped. Let the\l"
	.string "STATIC have their copy.\p"
	.string "Tell them the back doors were\n"
	.string "mine too. I left them for myself.\l"
	.string "I never thought a kid would find\l"
	.string "them.$"

Relay_Inside_Text_WipeStops:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HASK is gone. The terminal\n"
	.string "flickers: WIPE ABORTED. A server\l"
	.string "cabinet clicks open...$"

Relay_Inside_Text_MagearnaAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MAGEARNA, a HALCYON prototype\n"
	.string "stamped PROPERTY OF A. THANE,\l"
	.string "steps out into the light.$"

Relay_Inside_Text_MagearnaStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MAGEARNA whirs, folds its arms\n"
	.string "and waits by the drives.$"

