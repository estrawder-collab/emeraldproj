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
	.string "flown since the night of the CORE.$"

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
	.string "HAL's crash saved my life and I\n"
	.string "never knew.$"

Skyway_Text_LetterAfter:
	.string "PIKE: I owe HAL's widow a drink.\n"
	.string "Several.$"

Skyway_Text_LetterPlain:
	.string "SIGNALMAN PIKE: The post stopped\n"
	.string "coming the night of 03:12. I\l"
	.string "still check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
Skyway_OnTransitionPhoto::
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
	.string "on the flap. Inside, one\n"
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
	.string "COVENANT forges. I go and watch.\n"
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
	.string "...There. It's bent, but it'll\n"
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
