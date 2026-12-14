@ Ashen Requiem postgame: NORTH REACH (Route 115 layout), north of Brineworks. Built by tools/ashen/gen_postgame_reach.py.
@ What lives here depends on the Requiem choice:
@   BURN: ash weather + grey tint (fieldmap.c), the COVENANT's first hearth of NEW CINDERHALL, Halcyon scavengers digging
@         Core glass; CALLOWAY sells the glass in the burnt grove at the top; beat him -> HO-OH lands.
@   SEAL: clean, full colour; Lantern Press volunteers, a rebuild crew, Fern's students; CALLOWAY tries to sell the
@         regrown land with HALCYON deeds; beat him -> CELEBI in the grove.
@ The Brineworks fence (VAR_NORTH_REACH_STATE) keeps it shut until story 39, so one of the two flags is always set here.

NorthReach_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NorthReach_OnTransition
	.byte 0

NorthReach_OnTransition:
	call NorthReach_OnTransitionWanted
	call NorthReach_OnTransitionRoamer
	setflag FLAG_HIDE_REACH_BURN
	setflag FLAG_HIDE_REACH_SEAL
	setflag FLAG_HIDE_REACH_CALLOWAY_BURN
	setflag FLAG_HIDE_REACH_CALLOWAY_SEAL
	setflag FLAG_HIDE_REACH_HO_OH
	setflag FLAG_HIDE_REACH_CELEBI
	goto_if_set FLAG_REQUIEM_BURN, NorthReach_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, NorthReach_EventScript_SetupSeal
	end

NorthReach_EventScript_SetupBurn::
	clearflag FLAG_HIDE_REACH_BURN
	setweather WEATHER_VOLCANIC_ASH
	doweather
	goto_if_set FLAG_ASHEN_REACH_CALLOWAY_BEATEN, NorthReach_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_REACH_CALLOWAY_BURN
	end

NorthReach_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_HO_OH_CAUGHT, NorthReach_EventScript_SetupEnd
	clearflag FLAG_HIDE_REACH_HO_OH
	end

NorthReach_EventScript_SetupSeal::
	clearflag FLAG_HIDE_REACH_SEAL
	goto_if_set FLAG_ASHEN_REACH_CALLOWAY_BEATEN, NorthReach_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_REACH_CALLOWAY_SEAL
	end

NorthReach_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_CELEBI_CAUGHT, NorthReach_EventScript_SetupEnd
	clearflag FLAG_HIDE_REACH_CELEBI
NorthReach_EventScript_SetupEnd::
	end

@ ---------------- signs ----------------
NorthReach_EventScript_Sign::
	goto_if_set FLAG_REQUIEM_BURN, NorthReach_EventScript_SignBurn
	goto_if_set FLAG_REQUIEM_SEAL, NorthReach_EventScript_SignSeal
	msgbox NorthReach_Text_Sign, MSGBOX_SIGN
	end

NorthReach_EventScript_SignBurn::
	msgbox NorthReach_Text_SignBurn, MSGBOX_SIGN
	end

NorthReach_EventScript_SignSeal::
	msgbox NorthReach_Text_SignSeal, MSGBOX_SIGN
	end

NorthReach_EventScript_CaveSign::
	msgbox NorthReach_Text_CaveSign, MSGBOX_SIGN
	end

@ ---------------- BURN people ----------------
NorthReach_EventScript_Elder::
	msgbox NorthReach_Text_Elder, MSGBOX_NPC
	end

NorthReach_EventScript_Settler::
	msgbox NorthReach_Text_Settler, MSGBOX_NPC
	end

NorthReach_EventScript_Flint::
	trainerbattle_single TRAINER_REACH_FLINT, NorthReach_Text_FlintIntro, NorthReach_Text_FlintDefeat
	msgbox NorthReach_Text_FlintPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_Vesta::
	trainerbattle_single TRAINER_REACH_VESTA, NorthReach_Text_VestaIntro, NorthReach_Text_VestaDefeat
	msgbox NorthReach_Text_VestaPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_Grit::
	trainerbattle_single TRAINER_REACH_GRIT, NorthReach_Text_GritIntro, NorthReach_Text_GritDefeat
	msgbox NorthReach_Text_GritPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_CallowayBurn::
	lock
	faceplayer
	msgbox NorthReach_Text_CallowayBurnIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CALLOWAY_REACH_BURN, NorthReach_Text_CallowayDefeat
	msgbox NorthReach_Text_CallowayBurnAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_REACH_CALLOWAY_BEATEN
	removeobject LOCALID_REACH_CALLOWAY_BURN
	fadescreen FADE_FROM_BLACK
	msgbox NorthReach_Text_CallowayBurnGone, MSGBOX_DEFAULT
	giveitem ITEM_SACRED_ASH
	closemessage
	delay 30
	clearflag FLAG_HIDE_REACH_HO_OH
	addobject LOCALID_REACH_HO_OH
	playmoncry SPECIES_HO_OH, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox NorthReach_Text_HoOhLands, MSGBOX_DEFAULT
	release
	end

NorthReach_EventScript_HoOh::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_HO_OH, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_HO_OH, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, NorthReach_EventScript_HoOhCaught
	msgbox NorthReach_Text_HoOhStays, MSGBOX_DEFAULT
	release
	end

NorthReach_EventScript_HoOhCaught::
	setflag FLAG_ASHEN_HO_OH_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL people ----------------
NorthReach_EventScript_Volunteer::
	msgbox NorthReach_Text_Volunteer, MSGBOX_NPC
	end

NorthReach_EventScript_SoilTester::
	msgbox NorthReach_Text_SoilTester, MSGBOX_NPC
	end

NorthReach_EventScript_Pippa::
	trainerbattle_single TRAINER_REACH_PIPPA, NorthReach_Text_PippaIntro, NorthReach_Text_PippaDefeat
	msgbox NorthReach_Text_PippaPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_Mason::
	trainerbattle_single TRAINER_REACH_MASON, NorthReach_Text_MasonIntro, NorthReach_Text_MasonDefeat
	msgbox NorthReach_Text_MasonPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_Okoro::
	trainerbattle_single TRAINER_REACH_OKORO, NorthReach_Text_OkoroIntro, NorthReach_Text_OkoroDefeat
	msgbox NorthReach_Text_OkoroPost, MSGBOX_AUTOCLOSE
	end

NorthReach_EventScript_CallowaySeal::
	lock
	faceplayer
	msgbox NorthReach_Text_CallowaySealIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CALLOWAY_REACH_SEAL, NorthReach_Text_CallowayDefeat
	msgbox NorthReach_Text_CallowaySealAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_REACH_CALLOWAY_BEATEN
	removeobject LOCALID_REACH_CALLOWAY_SEAL
	fadescreen FADE_FROM_BLACK
	msgbox NorthReach_Text_CallowaySealGone, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
	closemessage
	delay 30
	clearflag FLAG_HIDE_REACH_CELEBI
	addobject LOCALID_REACH_CELEBI
	playmoncry SPECIES_CELEBI, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox NorthReach_Text_CelebiAppears, MSGBOX_DEFAULT
	release
	end

NorthReach_EventScript_Celebi::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_CELEBI, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_CELEBI, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, NorthReach_EventScript_CelebiCaught
	msgbox NorthReach_Text_CelebiStays, MSGBOX_DEFAULT
	release
	end

NorthReach_EventScript_CelebiCaught::
	setflag FLAG_ASHEN_CELEBI_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- text ----------------
NorthReach_Text_Sign:
	.string "NORTH REACH\n"
	.string "{DOWN_ARROW} BRINEWORKS$"

NorthReach_Text_SignBurn:
	.string "NEW CINDERHALL\n"
	.string "THE FIRST HEARTH\p"
	.string "Bring one stone up from the\n"
	.string "crater. One for every name.$"

NorthReach_Text_SignSeal:
	.string "NORTH REACH RESTORATION ZONE\p"
	.string "Soil cleared by the GARDENSHADE\n"
	.string "survey. One sapling per name.\l"
	.string "Please stay on the paths.$"

NorthReach_Text_CaveSign:
	.string "The old cave mouth is choked\n"
	.string "with fallen rock.$"

NorthReach_Text_Elder:
	.string "COVENANT ELDER: The fire ran north\n"
	.string "along the old coolant line and took\l"
	.string "the woods with it.\p"
	.string "Sister MAELIS says a city should\n"
	.string "start where the fire stopped.\p"
	.string "So. Here. Mind the hearthstone,\n"
	.string "it's still warm.$"

NorthReach_Text_Settler:
	.string "There are HALCYON men up in the\n"
	.string "grove, digging green glass out of\l"
	.string "the ash.\p"
	.string "It's what's left of the CORE.\n"
	.string "They say it sells.$"

NorthReach_Text_FlintIntro:
	.string "This seam's mine! You want CORE\n"
	.string "glass, dig your own!$"

NorthReach_Text_FlintDefeat:
	.string "My hands are glowing. That can't\n"
	.string "be good.$"

NorthReach_Text_FlintPost:
	.string "The boss pays by the bucket. He's\n"
	.string "up in the old grove.$"

NorthReach_Text_VestaIntro:
	.string "We came north to build, not to\n"
	.string "fight. But I'll fight for it.$"

NorthReach_Text_VestaDefeat:
	.string "Fine. You've earned a stone in\n"
	.string "the hearth.$"

NorthReach_Text_VestaPost:
	.string "The scavengers take the glass and\n"
	.string "sell it back to the city it\l"
	.string "poisoned. Some things fire can't\l"
	.string "clean.$"

NorthReach_Text_GritIntro:
	.string "Halt. This ridge is claimed.\n"
	.string "Paperwork's... somewhere.$"

NorthReach_Text_GritDefeat:
	.string "No paperwork, no claim. Got it.$"

NorthReach_Text_GritPost:
	.string "HALCYON's gone. The money isn't.\n"
	.string "It just moved north.$"

NorthReach_Text_CallowayBurnIntro:
	.string "CALLOWAY: Well. The CHAMPION.\p"
	.string "You burned my employer's empire\n"
	.string "to the ground. Congratulations.\p"
	.string "But look what the fire left.\n"
	.string "CORE glass, by the ton.\p"
	.string "Every trainer in the city will\n"
	.string "pay to hold a piece of the thing\l"
	.string "that killed them.\p"
	.string "I'm not a monster. I'm a\n"
	.string "businessman. Shall we?$"

NorthReach_Text_CallowayDefeat:
	.string "CALLOWAY: ...You never do stay\n"
	.string "down, do you?$"

NorthReach_Text_CallowayBurnAfter:
	.string "CALLOWAY: Fine. Take it. Take all\n"
	.string "of it.\p"
	.string "There's no DIRECTOR left to call.\n"
	.string "No one left to sell to.\p"
	.string "...Only people who want to build\n"
	.string "something.$"

NorthReach_Text_CallowayBurnGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The COVENANT settlers carry the\n"
	.string "glass down to the hearth.\p"
	.string "CALLOWAY goes with them. Nobody\n"
	.string "stops him. Nobody follows him\l"
	.string "either.\p"
	.string "In the ash where the glass lay,\n"
	.string "something glitters.$"

NorthReach_Text_HoOhLands:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A great shadow crosses the grove.\p"
	.string "Something golden lands in the\n"
	.string "ash, and the ash starts to glow.$"

NorthReach_Text_HoOhStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HO-OH settles its wings over the\n"
	.string "burnt grove and watches you.$"

NorthReach_Text_Volunteer:
	.string "LANTERN PRESS VOLUNTEER: One\n"
	.string "sapling for every name on the\l"
	.string "CORE. Four hundred and twelve.\p"
	.string "This one's number ninety.\n"
	.string "Want to hold the spade?$"

NorthReach_Text_SoilTester:
	.string "Background. Background.\n"
	.string "Background.\p"
	.string "FERN says the seal is holding.\n"
	.string "The GEIGER COUNTER agrees.\p"
	.string "Some man in a nice suit went up\n"
	.string "to the grove with a briefcase,\l"
	.string "though.$"

NorthReach_Text_PippaIntro:
	.string "You stepped on my seedlings!\n"
	.string "...Oh. No, you didn't. Battle me\l"
	.string "anyway!$"

NorthReach_Text_PippaDefeat:
	.string "They'll grow back. Everything\n"
	.string "does, now.$"

NorthReach_Text_PippaPost:
	.string "The PRESS prints the names on\n"
	.string "the little tags. I write my\l"
	.string "uncle's every time.$"

NorthReach_Text_MasonIntro:
	.string "Eight years nobody'd build north\n"
	.string "of the pipes. Now look at us!$"

NorthReach_Text_MasonDefeat:
	.string "Strong as a load-bearing wall,\n"
	.string "you are.$"

NorthReach_Text_MasonPost:
	.string "First houses go up in spring.\n"
	.string "Real ones. With windows.$"

NorthReach_Text_OkoroIntro:
	.string "Sample forty-one: clean. You,\n"
	.string "however, are a variable.$"

NorthReach_Text_OkoroDefeat:
	.string "Result: I lost. Conclusion:\n"
	.string "noted.$"

NorthReach_Text_OkoroPost:
	.string "FERN wants every grid square\n"
	.string "tested twice. She says the\l"
	.string "city's had enough of reports\l"
	.string "people didn't check.$"

NorthReach_Text_CallowaySealIntro:
	.string "CALLOWAY: Well. The CHAMPION.\p"
	.string "You buried my employer's empire\n"
	.string "under a hundred tons of concrete.\l"
	.string "Congratulations.\p"
	.string "But concrete makes land safe, and\n"
	.string "safe land has a price.\p"
	.string "HALCYON bought this whole reach\n"
	.string "years ago. I have the deeds.\p"
	.string "I'm not a monster. I'm a\n"
	.string "businessman. Shall we?$"

NorthReach_Text_CallowaySealAfter:
	.string "CALLOWAY: Fine. Keep your trees.\p"
	.string "Every deed here is signed\n"
	.string "A. THANE.\p"
	.string "...After the LEAGUE, that name\n"
	.string "isn't worth the paper it's on.$"

NorthReach_Text_CallowaySealGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The rebuild crew walks CALLOWAY\n"
	.string "down to the BRINEWORKS police.\p"
	.string "The volunteers use his deeds to\n"
	.string "mulch the saplings.\p"
	.string "His briefcase is still lying in\n"
	.string "the grass.$"

NorthReach_Text_CelebiAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The new leaves in the grove start\n"
	.string "to rustle with no wind at all.$"

NorthReach_Text_CelebiStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CELEBI drifts back to the youngest\n"
	.string "tree and hums to it.$"

@ >>> roamer (tools/ashen/gen_strays.py)
NorthReach_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, NorthReach_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
NorthReach_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> wanted
NorthReach_OnTransitionWanted::
	setflag FLAG_TEMP_19
	goto_if_lt VAR_ASHEN_STORY, 39, NorthReach_OnTransitionWantedEnd
	goto_if_unset FLAG_ASHEN_BOUNTY_ALL, NorthReach_OnTransitionWantedEnd
	clearflag FLAG_TEMP_19
NorthReach_OnTransitionWantedEnd::
	return

NorthReach_EventScript_Wanted::
	trainerbattle_single TRAINER_WANTED_HESS, NorthReach_Text_WantedIntro, NorthReach_Text_WantedDefeat
	msgbox NorthReach_Text_WantedAfter, MSGBOX_AUTOCLOSE
	end

NorthReach_Text_WantedIntro:
	.string "COMPTROLLER HESS: You read the\n"
	.string "PRESS. Then you know my name is\l"
	.string "on page one. COMPTROLLER HESS. I\l"
	.string "approved the budget for the\l"
	.string "bulldozers.\p"
	.string "I'm not going back to the city to\n"
	.string "be stared at.$"

NorthReach_Text_WantedDefeat:
	.string "Audited...$"

NorthReach_Text_WantedAfter:
	.string "HESS: Tell the PRESS where I am.\n"
	.string "I'm tired of the cold.$"

@ <<< wanted
