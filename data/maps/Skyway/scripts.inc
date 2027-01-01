@ Ashen Requiem: the Skyway (Fortree layout). Homes built on the dead monorail's pylons. Story 26 -> 27 on arrival
@ (Calloway invites you onto the Director's car). The Halcyon cordon in front of the gym goes once Skye wakes you (29).

Skyway_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_OnTransitionPhoto
	.byte 0

Skyway_EventScript_ArrivalScene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_SKYWAY_CALLOWAY, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Skyway_Text_CallowayGreets, MSGBOX_DEFAULT
	closemessage
	msgbox Skyway_Text_SmileIsWrong, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SKYWAY_CALLOWAY
	setflag FLAG_HIDE_SKYWAY_CALLOWAY
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 27
	releaseall
	end

Skyway_EventScript_EastRoadClosed::
	lockall
	msgbox Skyway_Text_EastRoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkLeft
	waitmovement 0
	releaseall
	end

Skyway_EventScript_Cordon::
	msgbox Skyway_Text_Cordon, MSGBOX_NPC
	end

Skyway_EventScript_Lookout::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 28, Skyway_EventScript_LookoutAfter
	msgbox Skyway_Text_Lookout, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_LookoutAfter::
	msgbox Skyway_Text_LookoutAfter, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_Girl::
	lock
	faceplayer
	goto_if_set FLAG_BADGE08_GET, Skyway_EventScript_GirlAfter
	msgbox Skyway_Text_Girl, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_GirlAfter::
	msgbox Skyway_Text_GirlAfter, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_Woman::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_EventScript_Woman_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_EventScript_Woman_Seal  @ requiem
	msgbox Skyway_Text_Woman, MSGBOX_NPC
	end

Skyway_EventScript_Boy::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_BoyAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, Skyway_EventScript_Boy_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_EventScript_Boy_Seal  @ requiem
	msgbox Skyway_Text_Boy, MSGBOX_NPC
	end

Skyway_EventScript_OldMan::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 28, Skyway_EventScript_OldManAfter
	msgbox Skyway_Text_OldMan, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_OldManAfter::
	msgbox Skyway_Text_OldManAfter, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_EventScript_Kid_Seal2  @ requiem2
	msgbox Skyway_Text_Kid, MSGBOX_NPC
	end

Skyway_EventScript_CitySign::
	msgbox Skyway_Text_CitySign, MSGBOX_SIGN
	end

Skyway_EventScript_GymSign::
	msgbox Skyway_Text_GymSign, MSGBOX_SIGN
	end

Skyway_EventScript_LockedDoor::
	msgbox Skyway_Text_LockedDoor, MSGBOX_SIGN
	end

Skyway_Text_CallowayGreets:
	.string "???: There you are. Welcome to\n"
	.string "the SKYWAY, {PLAYER}.\p"
	.string "My name is CALLOWAY. I handle\n"
	.string "delicate matters for DIRECTOR\l"
	.string "THANE.\p"
	.string "The Director has followed your\n"
	.string "journey with great interest.\p"
	.string "The rail car. The KILN. That\n"
	.string "little newspaper in LANTERNROW.\p"
	.string "He would like to meet you. In\n"
	.string "person, at the SPIRE.\p"
	.string "One car still runs on the old\n"
	.string "line. The Director's own.\p"
	.string "It's waiting at the station, up\n"
	.string "the ladder by the clinic.\p"
	.string "No charge, of course. HALCYON\n"
	.string "looks after its friends.$"

Skyway_Text_SmileIsWrong:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CALLOWAY smiles. It doesn't reach\n"
	.string "his eyes.$"

Skyway_Text_Cordon:
	.string "HALCYON SECURITY: East platform's\n"
	.string "closed for repairs.\p"
	.string "That includes the GYM. Orders\n"
	.string "from the SPIRE.$"

Skyway_Text_Lookout:
	.string "That rail's held for eight years.\n"
	.string "HALCYON says it's perfectly safe.\p"
	.string "HALCYON says a lot of things.$"

Skyway_Text_LookoutAfter:
	.string "I saw the car go over the edge.\p"
	.string "Then something huge and black\n"
	.string "came off the hangar roof.\p"
	.string "SKYE's CORVIKNIGHT. She hasn't\n"
	.string "flown since the night of the\l"
	.string "ASHFALL.$"

Skyway_Text_Girl:
	.string "SKYE used to fly HALCYON's\n"
	.string "helicopter. Then she quit.\p"
	.string "Now she just fixes engines and\n"
	.string "doesn't talk to anybody.$"

Skyway_Text_GirlAfter:
	.string "SKYE's been on the hangar roof all\n"
	.string "week, just looking at the sky.\p"
	.string "She smiled at me yesterday!$"

Skyway_Text_Woman:
	.string "We built our homes on the pylons\n"
	.string "after the CORE. The ground was\l"
	.string "too hot to live on.\p"
	.string "Up here, at least the wind blows\n"
	.string "the ash away.$"

Skyway_Text_Boy:
	.string "From up here you can see the\n"
	.string "SPIRE. It's the only building in\l"
	.string "the city with all its lights on.$"

Skyway_Text_OldMan:
	.string "A HALCYON man in a nice suit\n"
	.string "rode up on the car this morning.\p"
	.string "First time that car's moved in\n"
	.string "years. Wonder who it's for.$"

Skyway_Text_OldManAfter:
	.string "HALCYON put out a statement.\n"
	.string "“Maintenance fault. No survivors.”\p"
	.string "...And yet here you are.$"

Skyway_Text_Kid:
	.string "I'm playing a flying game. You\n"
	.string "dodge the falling ash!\p"
	.string "I always lose.$"

Skyway_Text_CitySign:
	.string "THE SKYWAY\n"
	.string "Last stop before the SPIRE.$"

Skyway_Text_GymSign:
	.string "SKYWAY POKéMON GYM\n"
	.string "LEADER: SKYE ARDEN\p"
	.string "“The sky remembers everything.”$"

Skyway_Text_LockedDoor:
	.string "The door is wired shut.$"

Skyway_Text_EastRoadClosed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sign is bolted to the railing.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}SPIRE ROAD. HALCYON CHECKPOINT\n"
	.string "AHEAD. EIGHT-BADGE TRAINERS ONLY.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SKYE's badge first, then.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

Skyway_EventScript_Woman_Burn::
	msgbox Skyway_Text_WomanBurn, MSGBOX_NPC
	end

Skyway_EventScript_Woman_Seal::
	msgbox Skyway_Text_WomanSeal, MSGBOX_NPC
	end

Skyway_Text_WomanBurn:
	.string "WOMAN: The monorail's dead for\n"
	.string "good. The Covenant says we'll\l"
	.string "walk north.$"

Skyway_Text_WomanSeal:
	.string "WOMAN: They're rebuilding the\n"
	.string "Skyway line. SKYE's consulting.\l"
	.string "Of course she is.$"


Skyway_EventScript_Boy_Burn::
	msgbox Skyway_Text_BoyBurn, MSGBOX_NPC
	end

Skyway_EventScript_Boy_Seal::
	msgbox Skyway_Text_BoySeal, MSGBOX_NPC
	end

Skyway_Text_BoyBurn:
	.string "BOY: I watched the crater burn\n"
	.string "white from my window. Brightest\l"
	.string "thing I ever saw.$"

Skyway_Text_BoySeal:
	.string "BOY: Mom took me to the memorial.\n"
	.string "I found grandpa's name all by\l"
	.string "myself.$"

@ <<< requiem towns


@ >>> door lines (tools/ashen/gen_door_lines.py)
Skyway_EventScript_DoorLine1::
	msgbox Skyway_Text_DoorLine1, MSGBOX_SIGN
	end

Skyway_EventScript_DoorLine2::
	msgbox Skyway_Text_DoorLine2, MSGBOX_SIGN
	end

Skyway_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Wired shut. Scratched into the\n"
	.string "frame: THE CARS STILL RUN IN MY\l"
	.string "DREAMS.$"

Skyway_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The pylon home is wired shut. A\n"
	.string "note on the door: GONE TO MY\l"
	.string "SISTER'S IN LANTERNROW. FEED THE\l"
	.string "BIRDS.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
Skyway_EventScript_Static::
	msgbox Skyway_Text_Static, MSGBOX_NPC
	end

Skyway_Text_Static:
	.string "The monorail ran combat sims for\n"
	.string "the guards on the ride in. You\l"
	.string "could dial the opposition up or\l"
	.string "down.\p"
	.string "LEVELOFFSET shifts every\n"
	.string "trainer's levels by a set amount.\l"
	.string "PERCENTLEVEL shifts them by a\l"
	.string "percentage.\p"
	.string "The STATIC rode that train for a\n"
	.string "month to get those.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
Skyway_EventScript_ShuttleStop::
	setvar VAR_0x8008, 5
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> last post (tools/ashen/gen_letters.py)
Skyway_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, Skyway_EventScript_LetterPlain
	setvar VAR_0x8004, 3
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_LetterAfter
	msgbox Skyway_Text_LetterHand, MSGBOX_DEFAULT
	msgbox Skyway_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_BIG_NUGGET
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

Skyway_EventScript_LetterPlain::
	msgbox Skyway_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_LetterAfter::
	msgbox Skyway_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

Skyway_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To\n"
	.string "SIGNALMAN PIKE, the SKYWAY. From\l"
	.string "the rail office: REVISED ROTA.$"

Skyway_Text_LetterRead:
	.string "PIKE: My overtime rota? Ha!\n"
	.string "“Double shift on the express\l"
	.string "line, 03:00 to 07:00.”\p"
	.string "If this had reached me, I'd have\n"
	.string "been on the line when it went.\l"
	.string "HAL's crash saved my life and I\l"
	.string "never knew.$"

Skyway_Text_LetterAfter:
	.string "PIKE: I owe HAL's widow a drink.\n"
	.string "Several.$"

Skyway_Text_LetterPlain:
	.string "SIGNALMAN PIKE: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
Skyway_OnTransitionPhoto::
	call Skyway_OnTransitionTreasure
	call Skyway_OnTransitionBand
	call Skyway_OnTransitionExhibit3
	setvar VAR_0x8004, 5
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
Skyway_OnTransitionPhotoEnd::
	return

Skyway_EventScript_Photo::
	lock
	msgbox Skyway_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox Skyway_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_SKYWAY
	msgbox Skyway_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

Skyway_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

Skyway_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The cable cars strung with paper\n"
	.string "lanterns over the ravine,\l"
	.string "fireworks behind the pylons.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “NEW\n"
	.string "YEAR'S EVE, THE SKYWAY. INES, for\l"
	.string "the PRESS.”$"

Skyway_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
Skyway_EventScript_Tf2Conductor::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_EventScript_Tf2ConductorBurn
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_EventScript_Tf2ConductorSeal
	msgbox Skyway_Text_Tf2Conductor, MSGBOX_NPC
	end

Skyway_EventScript_Tf2ConductorBurn::
	msgbox Skyway_Text_Tf2ConductorBurn, MSGBOX_NPC
	end

Skyway_EventScript_Tf2ConductorSeal::
	msgbox Skyway_Text_Tf2ConductorSeal, MSGBOX_NPC
	end

Skyway_Text_Tf2Conductor:
	.string "RETIRED CONDUCTOR: I punched\n"
	.string "tickets on the express for twenty\l"
	.string "years. Never missed a stop.\p"
	.string "The cars are still up there on\n"
	.string "the line. Nobody's told them\l"
	.string "they're not going anywhere.$"

Skyway_Text_Tf2ConductorBurn:
	.string "RETIRED CONDUCTOR: They're\n"
	.string "scrapping the line for the\l"
	.string "COVENANT forges. I go and watch.\l"
	.string "Somebody should.$"

Skyway_Text_Tf2ConductorSeal:
	.string "RETIRED CONDUCTOR: SKYE wants me\n"
	.string "to train the new crews. Me! I've\l"
	.string "bought new shoes.$"

Skyway_EventScript_Tf2Laundress::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_EventScript_Tf2LaundressBurn
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_EventScript_Tf2LaundressSeal
	msgbox Skyway_Text_Tf2Laundress, MSGBOX_NPC
	end

Skyway_EventScript_Tf2LaundressBurn::
	msgbox Skyway_Text_Tf2LaundressBurn, MSGBOX_NPC
	end

Skyway_EventScript_Tf2LaundressSeal::
	msgbox Skyway_Text_Tf2LaundressSeal, MSGBOX_NPC
	end

Skyway_Text_Tf2Laundress:
	.string "LAUNDRESS: I hang the washing out\n"
	.string "at dawn and fetch it in grey by\l"
	.string "noon.\p"
	.string "Everyone up here wears grey now.\n"
	.string "Saves arguing about colours.$"

Skyway_Text_Tf2LaundressBurn:
	.string "LAUNDRESS: Grey by ten now. I've\n"
	.string "stopped hanging it out. We dry it\l"
	.string "indoors by the stove.$"

Skyway_Text_Tf2LaundressSeal:
	.string "LAUNDRESS: Washing came in WHITE\n"
	.string "today. White! I stood there\l"
	.string "holding a sheet like a fool.$"

@ <<< townsfolk2

@ >>> radio (tools/ashen/gen_strays.py)
Skyway_EventScript_RadioTeo::
	lock
	faceplayer
	setvar VAR_0x8004, 11
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_RadioTeoDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_EventScript_RadioTeoIdle
	msgbox Skyway_Text_RadioTeoPitch, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	msgbox Skyway_Text_RadioTeoGot, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_0x8004, 11
	special AshenReturnSet
	msgbox Skyway_Text_RadioTeoAfter, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_RadioTeoDone::
	msgbox Skyway_Text_RadioTeoDone, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_RadioTeoIdle::
	msgbox Skyway_Text_RadioTeoIdle, MSGBOX_DEFAULT
	release
	end

Skyway_Text_RadioTeoPitch:
	.string "TEO: An aerial? The pylon by the\n"
	.string "lookout still has one. Hold on.\l"
	.string "...There. It's bent, but it'll\l"
	.string "pull in LANTERN 88 from the top\l"
	.string "of the CORE.$"

Skyway_Text_RadioTeoGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got the AERIAL for CROFT's\n"
	.string "radio!$"

Skyway_Text_RadioTeoAfter:
	.string "TEO: Tell CROFT I want to hear\n"
	.string "LANTERN 88 again before I die. No\l"
	.string "pressure.$"

Skyway_Text_RadioTeoDone:
	.string "TEO: CROFT's set working yet? The\n"
	.string "PRESS needs every ear it can get.$"

Skyway_Text_RadioTeoIdle:
	.string "TEO: Radio parts? Nobody's asked\n"
	.string "me for those since the PRESS went\l"
	.string "quiet.$"

@ <<< radio

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Skyway_EventScript_Kid_Burn2::
	msgbox Skyway_Text_KidBurn2, MSGBOX_NPC
	end

Skyway_EventScript_Kid_Seal2::
	msgbox Skyway_Text_KidSeal2, MSGBOX_NPC
	end

Skyway_Text_KidBurn2:
	.string "My flying game's harder now. The\n"
	.string "ash falls faster!$"

Skyway_Text_KidSeal2:
	.string "I made a new flying game. You\n"
	.string "dodge the birds! There's SO many\l"
	.string "birds now.$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
Skyway_EventScript_Tamsin::
	lock
	faceplayer
	setvar VAR_0x8004, 14
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_TamsinDone
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_EventScript_TamsinIntro
Skyway_EventScript_TamsinLoop::
	special AshenSirenNextReward
	goto_if_eq VAR_RESULT, 6, Skyway_EventScript_TamsinCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, Skyway_EventScript_TamsinThank0
	goto_if_eq VAR_RESULT, 1, Skyway_EventScript_TamsinThank1
	goto_if_eq VAR_RESULT, 2, Skyway_EventScript_TamsinThank2
	goto_if_eq VAR_RESULT, 3, Skyway_EventScript_TamsinThank3
	goto_if_eq VAR_RESULT, 4, Skyway_EventScript_TamsinThank4
	goto_if_eq VAR_RESULT, 5, Skyway_EventScript_TamsinThank5
	end

Skyway_EventScript_TamsinThank0::
	msgbox Skyway_Text_TamsinThank0, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinThank1::
	msgbox Skyway_Text_TamsinThank1, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinThank2::
	msgbox Skyway_Text_TamsinThank2, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinThank3::
	msgbox Skyway_Text_TamsinThank3, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinThank4::
	msgbox Skyway_Text_TamsinThank4, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinThank5::
	msgbox Skyway_Text_TamsinThank5, MSGBOX_DEFAULT
	goto Skyway_EventScript_TamsinPay

Skyway_EventScript_TamsinPay::
	goto_if_eq VAR_0x8009, 1, Skyway_EventScript_TamsinPay1
	goto_if_eq VAR_0x8009, 2, Skyway_EventScript_TamsinPay2
	goto_if_eq VAR_0x8009, 3, Skyway_EventScript_TamsinPay3
	goto_if_eq VAR_0x8009, 4, Skyway_EventScript_TamsinPay4
	goto_if_eq VAR_0x8009, 5, Skyway_EventScript_TamsinPay5
	goto_if_eq VAR_0x8009, 6, Skyway_EventScript_TamsinPay6
	end

Skyway_EventScript_TamsinPay1::
	giveitem ITEM_CELL_BATTERY
	goto Skyway_EventScript_TamsinLoop

Skyway_EventScript_TamsinPay2::
	giveitem ITEM_MAGNET
	goto Skyway_EventScript_TamsinLoop

Skyway_EventScript_TamsinPay3::
	giveitem ITEM_PP_UP
	goto Skyway_EventScript_TamsinLoop

Skyway_EventScript_TamsinPay4::
	giveitem ITEM_MAX_ELIXIR, 2
	goto Skyway_EventScript_TamsinLoop

Skyway_EventScript_TamsinPay5::
	giveitem ITEM_THUNDER_STONE
	goto Skyway_EventScript_TamsinLoop

Skyway_EventScript_TamsinPay6::
	giveitem ITEM_ABILITY_CAPSULE
	goto Skyway_EventScript_TamsinFinal

Skyway_EventScript_TamsinIntro::
	goto_if_lt VAR_ASHEN_STORY, 27, Skyway_EventScript_TamsinEarly
	msgbox Skyway_Text_TamsinIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenSet
	playfanfare MUS_OBTAIN_ITEM
	message Skyway_Text_TamsinGotCable
	waitmessage
	waitfanfare
	msgbox Skyway_Text_TamsinIntro2, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinEarly::
	msgbox Skyway_Text_TamsinEarly, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinFinal::
	msgbox Skyway_Text_TamsinFinal, MSGBOX_DEFAULT
	closemessage
	playse SE_M_SCREECH
	delay 20
	waitse
	playse SE_M_SCREECH
	waitse
	delay 30
	msgbox Skyway_Text_TamsinAfterSound, MSGBOX_DEFAULT
	giveitem ITEM_LIGHT_CLAY
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_0x8004, 14
	special AshenSirenSet
	msgbox Skyway_Text_TamsinBye, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinCount::
	goto_if_eq VAR_0x8005, 6, Skyway_EventScript_TamsinFinal
	special AshenSirenFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Skyway_Text_TamsinCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, Skyway_EventScript_TamsinHint0
	goto_if_eq VAR_0x8005, 1, Skyway_EventScript_TamsinHint1
	goto_if_eq VAR_0x8005, 2, Skyway_EventScript_TamsinHint2
	goto_if_eq VAR_0x8005, 3, Skyway_EventScript_TamsinHint3
	goto_if_eq VAR_0x8005, 4, Skyway_EventScript_TamsinHint4
	goto_if_eq VAR_0x8005, 5, Skyway_EventScript_TamsinHint5
	release
	end

Skyway_EventScript_TamsinHint0::
	msgbox Skyway_Text_TamsinHint0, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinHint1::
	msgbox Skyway_Text_TamsinHint1, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinHint2::
	msgbox Skyway_Text_TamsinHint2, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinHint3::
	msgbox Skyway_Text_TamsinHint3, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinHint4::
	msgbox Skyway_Text_TamsinHint4, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinHint5::
	msgbox Skyway_Text_TamsinHint5, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_TamsinDone::
	msgbox Skyway_Text_TamsinDone, MSGBOX_DEFAULT
	release
	end

Skyway_Text_TamsinEarly:
	.string "A woman with a coil of cable over\n"
	.string "one shoulder is watching the\l"
	.string "pylons.\p"
	.string "Sorry. Not in the mood to talk.\n"
	.string "Come back when you've seen a bit\l"
	.string "more of what HALCYON did.$"

Skyway_Text_TamsinIntro:
	.string "SIRENWRIGHT TAMSIN. I kept\n"
	.string "CINDERHALL's warning sirens for\l"
	.string "HALCYON. Every one of them, every\l"
	.string "week, for eleven years.\p"
	.string "The night of the ASHFALL I was\n"
	.string "told to take the evening off.\l"
	.string "“Routine maintenance.” The sirens\l"
	.string "never sounded.\p"
	.string "I went round after. Every\n"
	.string "junction box cut. Neatly. Bolt\l"
	.string "cutters. Someone made sure.\p"
	.string "I can't face the towns. Not yet.\n"
	.string "But you can. Take this cable. Six\l"
	.string "sirens. Splice them back in.$"

Skyway_Text_TamsinGotCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You received a coil of siren\n"
	.string "cable!$"

Skyway_Text_TamsinIntro2:
	.string "SIRENWRIGHT TAMSIN: RUSTLINE,\n"
	.string "GARDENSHADE, THE KILN,\l"
	.string "LANTERNROW, the BRINEWORKS, the\l"
	.string "OLD QUARTER. Come back and tell\l"
	.string "me.$"

Skyway_Text_TamsinThank0:
	.string "SIRENWRIGHT TAMSIN: RUSTLINE. The\n"
	.string "rail yard had the loudest horn in\l"
	.string "the city. You could hear it in\l"
	.string "SALTGATE.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinThank1:
	.string "SIRENWRIGHT TAMSIN: GARDENSHADE.\n"
	.string "The gardeners used to set their\l"
	.string "watches by its Monday test.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinThank2:
	.string "SIRENWRIGHT TAMSIN: THE KILN. The\n"
	.string "foundry shift was right under it.\l"
	.string "Sixty people.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinThank3:
	.string "SIRENWRIGHT TAMSIN: LANTERNROW.\n"
	.string "The PRESS printed the siren\l"
	.string "timetable every week. Nobody\l"
	.string "printed the last one.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinThank4:
	.string "SIRENWRIGHT TAMSIN: The\n"
	.string "BRINEWORKS. The harbour crews\l"
	.string "would have had time to get the\l"
	.string "boats out.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinThank5:
	.string "SIRENWRIGHT TAMSIN: The OLD\n"
	.string "QUARTER. The cathedral bells rang\l"
	.string "instead. Somebody had the sense\l"
	.string "to.\p"
	.string "SIRENWRIGHT TAMSIN: Here. Spare\n"
	.string "parts, mostly. Take them.$"

Skyway_Text_TamsinCount:
	.string "SIRENWRIGHT TAMSIN: {STR_VAR_1}\n"
	.string "of the six are live again.$"

Skyway_Text_TamsinHint0:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "RUSTLINE is still dead.$"

Skyway_Text_TamsinHint1:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "GARDENSHADE is still dead.$"

Skyway_Text_TamsinHint2:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "THE KILN is still dead.$"

Skyway_Text_TamsinHint3:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "LANTERNROW is still dead.$"

Skyway_Text_TamsinHint4:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "the BRINEWORKS is still dead.$"

Skyway_Text_TamsinHint5:
	.string "SIRENWRIGHT TAMSIN: The one in\n"
	.string "the OLD QUARTER is still dead.$"

Skyway_Text_TamsinFinal:
	.string "SIRENWRIGHT TAMSIN: All six live.\n"
	.string "Then they get to do what they\l"
	.string "were built for. Once.\p"
	.string "Eight years late. For the four\n"
	.string "hundred and twelve.$"

Skyway_Text_TamsinAfterSound:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}All across CINDERHALL the sirens\n"
	.string "wail together, rising and\l"
	.string "falling, for a full minute. Then\l"
	.string "silence.\p"
	.string "SIRENWRIGHT TAMSIN: ...There. Now\n"
	.string "everybody heard it.$"

Skyway_Text_TamsinBye:
	.string "SIRENWRIGHT TAMSIN: The clay's\n"
	.string "from the junction boxes. It holds\l"
	.string "a charge for ages. Use it.$"

Skyway_Text_TamsinDone:
	.string "SIRENWRIGHT TAMSIN: I test them\n"
	.string "every Monday again. Folk stop and\l"
	.string "listen. Some of them cry.$"

@ <<< sirens

@ >>> exhibits (tools/ashen/gen_strays.py)
Skyway_OnTransitionExhibit3::
	setvar VAR_0x8004, 3
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_OnTransitionExhibit3End
	setflag FLAG_TEMP_1A
Skyway_OnTransitionExhibit3End::
	return

Skyway_EventScript_Exhibit3::
	lock
	msgbox Skyway_Text_Exhibit3Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox Skyway_Text_Exhibit3Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_3_SKYWAY
	msgbox Skyway_Text_Exhibit3Taken, MSGBOX_DEFAULT
	release
	end

Skyway_Text_Exhibit3Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "miner's carbide lamp, the kind\l"
	.string "the first pylon crews wore on the\l"
	.string "cliffs.$"

Skyway_Text_Exhibit3Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE MINER'S LAMP”.\n"
	.string "Somebody wrote under it: “NOT FOR\l"
	.string "THE SKIP. T.”$"

Skyway_Text_Exhibit3Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

@ <<< exhibits

@ >>> band (tools/ashen/gen_strays.py)
Skyway_OnTransitionBand::
	setvar VAR_0x8004, 5
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
Skyway_OnTransitionBandEnd::
	return

Skyway_EventScript_Band5::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_Band5Ask
	msgbox Skyway_Text_Band5Before, MSGBOX_DEFAULT
	release
	end

Skyway_EventScript_Band5Ask::
	msgbox Skyway_Text_Band5Ask, MSGBOX_DEFAULT
	msgbox Skyway_Text_Band5Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenBandSet
	playse SE_PIN
	msgbox Skyway_Text_Band5Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_SKYWAY
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

Skyway_Text_Band5Before:
	.string "BEA: My glockenspiel's still on\n"
	.string "the express. The bells rattle\l"
	.string "when the wind gets up. I can hear\l"
	.string "it from here.$"

Skyway_Text_Band5Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell BEA that MAESTRO PIM in\n"
	.string "LANTERNROW is getting the CIVIC\l"
	.string "BAND back together.$"

Skyway_Text_Band5Join:
	.string "BEA: Then I'd better climb up and\n"
	.string "get it before the wind takes it.\l"
	.string "Tell the MAESTRO to save me a\l"
	.string "spot!$"

Skyway_Text_Band5Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BEA went to dig out the\n"
	.string "GLOCKENSPIEL.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
Skyway_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Skyway_EventScript_ClockStopped
	msgbox Skyway_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 5
	special AshenBitSet
	special AshenBufferClockTime
	msgbox Skyway_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

Skyway_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox Skyway_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

Skyway_EventScript_ClockStopped::
	msgbox Skyway_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the platform\n"
	.string "clock. Its hands are stopped at\l"
	.string "3:12, rusted where they stand.$"

Skyway_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

Skyway_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The platform\n"
	.string "clock of the SKYWAY is going\l"
	.string "again. It reads {STR_VAR_1}.$"

Skyway_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The platform clock of the SKYWAY\n"
	.string "ticks away. It reads {STR_VAR_1}.$"

@ <<< clocks

@ >>> treasure (tools/ashen/gen_strays.py)
Skyway_OnTransitionTreasure::
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Skyway_OnTransitionTreasureHide
	clearflag FLAG_TEMP_16
	return
Skyway_OnTransitionTreasureHide::
	setflag FLAG_TEMP_16
	return

Skyway_EventScript_TreasureScrap::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 3
	special AshenBitSet
	removeobject LOCALID_TREASURE_SKYWAY
	setflag FLAG_TEMP_16
	msgbox Skyway_Text_TreasureScrap, MSGBOX_DEFAULT
	release
	end

Skyway_Text_TreasureScrap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel: a torn scrap\n"
	.string "of a hand-drawn map, smudged with\l"
	.string "soot.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It shows SPIRE ROAD and an X:\n"
	.string "SPIRE ROAD, 9 paces south-east of\l"
	.string "the sealed tomb.$"

@ <<< treasure

@ >>> hallsign (tools/ashen/gen_strays.py)
Skyway_EventScript_HallSign_Skyway_Hall::
	msgbox Skyway_Text_HallSign_Skyway_Hall, MSGBOX_SIGN
	end

Skyway_Text_HallSign_Skyway_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PYLON 9 LODGE - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Linemen, the radio crowd and\n"
	.string "whoever climbed up for the view.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
Skyway_EventScript_BoyAshfall::
	msgbox Skyway_Text_BoyAshfall, MSGBOX_NPC
	end

Skyway_Text_BoyAshfall:
	.string "BOY: Mom says I was a baby that\n"
	.string "night. We tie a white rag to the\l"
	.string "pylon every year, so the ones who\l"
	.string "didn't come home can find it.$"

@ <<< ashfall
