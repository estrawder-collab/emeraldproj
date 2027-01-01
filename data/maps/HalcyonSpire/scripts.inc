@ Ashen Requiem: the Halcyon Spire district (Lilycove layout, untinted: the only clean, lit place in Cinderhall).
@ Story 30 -> 31 on arrival: Wren is waiting with a plan to get the player past the Spire's lobby guard.

HalcyonSpire_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, HalcyonSpire_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonSpire_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, HalcyonSpire_OnFrame
	.byte 0

@ Postgame: the harbor door (12,32) is boarded (gen_boards.py) until story 39, then opens onto the HALCYON RELAY.
HalcyonSpire_OnLoad:
	goto_if_lt VAR_ASHEN_STORY, 39, HalcyonSpire_OnLoadEnd
	setmetatile 12, 32, 0x2E7, FALSE
	@ ... and the two trees on the north edge are gone: the street runs up into OLD CINDERHALL
	setmetatile 14, 0, 0x001, FALSE
	setmetatile 15, 0, 0x001, FALSE
	setmetatile 14, 1, 0x001, FALSE
	setmetatile 15, 1, 0x001, FALSE
	@ ... and the GILDED CLUB is open: the ASHEN CIRCUIT (gen_postgame_circuit.py)
	setmetatile 31, 23, METATILE_Lilycove_Door, FALSE
	@ ... and the Director's house on the east terrace: the THANE RESIDENCE (gen_postgame_residence.py)
	setmetatile 52, 6, METATILE_Lilycove_Door, FALSE
HalcyonSpire_OnLoadEnd:
	end

@ The epilogue Wren (FLAG_TEMP_2) only stands outside the clinic right after the credits (story 37).
HalcyonSpire_OnTransition:
	call HalcyonSpire_OnTransitionExhibit0
	call HalcyonSpire_OnTransitionExhibit1
	call HalcyonSpire_OnTransitionExhibit5
	call_if_ne VAR_ASHEN_STORY, 37, HalcyonSpire_EventScript_HideEpilogueWren
	call HalcyonSpire_EventScript_SetBeachIlse
	call HalcyonSpire_EventScript_SetResidenceLegends
	end

@ Postgame: Ilse waits on the beach once the Requiem choice is made (story 39).
HalcyonSpire_EventScript_SetBeachIlse::
	setflag FLAG_HIDE_SPIRE_ILSE
	goto_if_lt VAR_ASHEN_STORY, 39, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_SPIRE_ILSE
	return

HalcyonSpire_EventScript_HideEpilogueWren::
	setflag FLAG_TEMP_2
	return

HalcyonSpire_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 37, HalcyonSpire_EventScript_Epilogue
	.2byte 0

HalcyonSpire_EventScript_Epilogue::
	lockall
	delay 30
	playse SE_PIN
	applymovement LOCALID_SPIRE_EPILOGUE_WREN, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox HalcyonSpire_Text_EpilogueWren, MSGBOX_DEFAULT
	closemessage
	msgbox HalcyonSpire_Text_EpilogueHeadline, MSGBOX_DEFAULT
	closemessage
	msgbox HalcyonSpire_Text_EpilogueNews, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPIRE_EPILOGUE_WREN, HalcyonSpire_Movement_WrenLeave
	waitmovement 0
	removeobject LOCALID_SPIRE_EPILOGUE_WREN
	setvar VAR_ASHEN_STORY, 38
	releaseall
	end

HalcyonSpire_EventScript_ArrivalScene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox HalcyonSpire_Text_Clean, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_SPIRE_WREN, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox HalcyonSpire_Text_WrenPsst, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPIRE_WREN, HalcyonSpire_Movement_WrenApproach
	waitmovement 0
	msgbox HalcyonSpire_Text_WrenPlan, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPIRE_WREN, HalcyonSpire_Movement_WrenLeave
	waitmovement 0
	removeobject LOCALID_SPIRE_WREN
	setflag FLAG_HIDE_SPIRE_WREN
	setvar VAR_ASHEN_STORY, 31
	releaseall
	end

HalcyonSpire_Movement_WrenApproach:
	walk_fast_left
	walk_fast_left
	step_end

HalcyonSpire_Movement_WrenLeave:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

HalcyonSpire_EventScript_DoorGuard::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_DoorGuard_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_DoorGuard_Seal  @ requiem
	msgbox HalcyonSpire_Text_DoorGuard, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Patrol::
	msgbox HalcyonSpire_Text_Patrol, MSGBOX_NPC
	end

HalcyonSpire_EventScript_RichBoy::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_RichBoy_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_RichBoy_Seal  @ requiem
	msgbox HalcyonSpire_Text_RichBoy, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Girl::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Girl_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Girl_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Girl, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Man::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Man_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Man_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Man, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Jogger::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Jogger_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Jogger_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Jogger, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Woman::
	lock
	faceplayer
	goto_if_set FLAG_BADGE09_GET, HalcyonSpire_EventScript_WomanAfter
	msgbox HalcyonSpire_Text_Woman, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_WomanAfter::
	msgbox HalcyonSpire_Text_WomanAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_OldCoupleM::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, HalcyonSpire_EventScript_OldCoupleMAshfall @ ashfall
	msgbox HalcyonSpire_Text_OldCoupleM, MSGBOX_NPC
	end

HalcyonSpire_EventScript_OldCoupleF::
	msgbox HalcyonSpire_Text_OldCoupleF, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Painter::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Painter_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Painter_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Painter, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Gentleman::
	msgbox HalcyonSpire_Text_Gentleman, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Kid_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Kid, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Docker::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Docker_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Docker_Seal2  @ requiem2
	msgbox HalcyonSpire_Text_Docker, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Worker::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_Worker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_Worker_Seal  @ requiem
	msgbox HalcyonSpire_Text_Worker, MSGBOX_NPC
	end

HalcyonSpire_EventScript_CitySign::
	msgbox HalcyonSpire_Text_CitySign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_SpireSign::
	msgbox HalcyonSpire_Text_SpireSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_MuseumSign::
	msgbox HalcyonSpire_Text_MuseumSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_MartSign::
	msgbox HalcyonSpire_Text_MartSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_HotelSign::
	msgbox HalcyonSpire_Text_HotelSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_HarborSign::
	msgbox HalcyonSpire_Text_HarborSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_ClubSign::
	msgbox HalcyonSpire_Text_ClubSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_OfficeSign::
	msgbox HalcyonSpire_Text_OfficeSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_CoreLiftSign::
	msgbox HalcyonSpire_Text_CoreLiftSign, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_CoreLiftClosed::
	lockall
	msgbox HalcyonSpire_Text_CoreLiftClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

HalcyonSpire_EventScript_LockedDoor::
	msgbox HalcyonSpire_Text_LockedDoor, MSGBOX_SIGN
	end

HalcyonSpire_Text_Clean:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ash stops at the district wall.\p"
	.string "Past it, the streets are swept,\n"
	.string "the lights all work, and the air\l"
	.string "smells of nothing at all.$"

HalcyonSpire_Text_WrenPsst:
	.string "WREN: Psst! Hey! Dead kid!$"

HalcyonSpire_Text_WrenPlan:
	.string "WREN: HALCYON TV said you died on\n"
	.string "the SKYWAY. I cried for, like, a\l"
	.string "whole hour.\p"
	.string "Then SKYE's radio said the car was\n"
	.string "“empty,” and I thought: nope.\l"
	.string "They're lying again.\p"
	.string "So I came to look. And look! Not\n"
	.string "dead! Ha!\p"
	.string "You're going into the SPIRE.\n"
	.string "Don't even try to tell me no.\p"
	.string "One guard sits on the lobby\n"
	.string "escalator, all day, every day.\p"
	.string "So. Walk in like you belong there.\n"
	.string "When you hear the commotion, run\l"
	.string "for the escalator.\p"
	.string "Don't ask what I'm gonna set on\n"
	.string "fire. It's a HALCYON truck. It's\l"
	.string "always a HALCYON truck.$"

HalcyonSpire_Text_DoorGuard:
	.string "HALCYON SECURITY: The SPIRE is open\n"
	.string "to the public during office hours.\p"
	.string "Please don't touch anything.$"

HalcyonSpire_Text_Patrol:
	.string "HALCYON SECURITY: Move along.\n"
	.string "This district is for residents.$"

HalcyonSpire_Text_RichBoy:
	.string "Ash? Down in the old city? How\n"
	.string "awful. I've never been.$"

HalcyonSpire_Text_Girl:
	.string "My dad works on the fourth floor.\n"
	.string "He says the DIRECTOR saved the\l"
	.string "whole city!$"

HalcyonSpire_Text_Man:
	.string "Tomorrow's the big ceremony. The\n"
	.string "DIRECTOR seals the CORE forever.\p"
	.string "Concrete, a hundred feet thick.\n"
	.string "Nobody will ever have to look at\l"
	.string "it again.$"

HalcyonSpire_Text_Jogger:
	.string "Clean air, clean water, clean\n"
	.string "streets. HALCYON looks after\l"
	.string "its own!$"

HalcyonSpire_Text_Woman:
	.string "MARA THANE is the SPIRE's gym\n"
	.string "leader. The DIRECTOR's daughter.\p"
	.string "She keeps a garden on the roof.\n"
	.string "The only real flowers in the\l"
	.string "whole city.$"

HalcyonSpire_Text_WomanAfter:
	.string "MARA walked out of the SPIRE this\n"
	.string "morning and didn't come back.\p"
	.string "The security staff are all\n"
	.string "whispering about it.$"

HalcyonSpire_Text_OldCoupleM:
	.string "We lived in the KILN, before.\n"
	.string "HALCYON gave us a flat here when\l"
	.string "we signed over our land.$"

HalcyonSpire_Text_OldCoupleF:
	.string "Our old street is a parking lot\n"
	.string "for HALCYON trucks now.\p"
	.string "...We don't talk about it.$"

HalcyonSpire_Text_Painter:
	.string "I paint the city as HALCYON will\n"
	.string "build it. Clean towers. Gardens.\p"
	.string "They pay well, so I don't paint\n"
	.string "what's there now.$"

HalcyonSpire_Text_Gentleman:
	.string "The SPIRE's top floor is the\n"
	.string "DIRECTOR's own office.\p"
	.string "They say he hasn't slept there in\n"
	.string "weeks. He's always at the CORE.$"

HalcyonSpire_Text_Kid:
	.string "We learned about the CORE at\n"
	.string "school! It was a sad accident and\l"
	.string "the DIRECTOR fixed everything.$"

HalcyonSpire_Text_Docker:
	.string "The harbor's for HALCYON cargo\n"
	.string "only. Cement, steel, cement.\p"
	.string "Lots of cement, lately.$"

HalcyonSpire_Text_Worker:
	.string "I'm on my lunch break. Don't tell\n"
	.string "my supervisor I talked to you.\p"
	.string "...You look kind of familiar.$"

HalcyonSpire_Text_CitySign:
	.string "HALCYON SPIRE DISTRICT\n"
	.string "“The future of Cinderhall.”$"

HalcyonSpire_Text_SpireSign:
	.string "THE HALCYON SPIRE\n"
	.string "Head office of HALCYON INDUSTRIES.\p"
	.string "ROOFTOP: SPIRE POKéMON GYM\n"
	.string "LEADER: MARA THANE$"

HalcyonSpire_Text_MuseumSign:
	.string "MUSEUM OF RENEWAL\n"
	.string "Free admission, courtesy of HALCYON.$"

HalcyonSpire_Text_MartSign:
	.string "HALCYON MART\n"
	.string "Everything you need, and more.$"

HalcyonSpire_Text_HotelSign:
	.string "SPIRE HOTEL\n"
	.string "Fully booked for the ceremony.$"

HalcyonSpire_Text_HarborSign:
	.string "HALCYON CARGO HARBOR\n"
	.string "No entry without a work permit.$"

HalcyonSpire_Text_ClubSign:
	.string "HALCYON EMPLOYEES' CLUB\n"
	.string "Members only.$"

HalcyonSpire_Text_OfficeSign:
	.string "HALCYON LAND OFFICE\n"
	.string "Now buying: everything.$"

HalcyonSpire_Text_LockedDoor:
	.string "It's locked. A keycard reader\n"
	.string "blinks red.$"

HalcyonSpire_Text_CoreLiftSign:
	.string "CORE LIFT\n"
	.string "Ceremony staff and guests only.$"

HalcyonSpire_Text_CoreLiftClosed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON guard steps in front of\n"
	.string "the door.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}GUARD: The CORE LIFT is for the\n"
	.string "ceremony crew. Move along.$"

HalcyonSpire_Text_EpilogueWren:
	.string "WREN: There you are! You slept for\n"
	.string "a whole day, CHAMPION!\p"
	.string "Look! The LANTERN PRESS printed a\n"
	.string "special edition. Every copy's gone\l"
	.string "already. I stole one for you.$"

HalcyonSpire_Text_EpilogueHeadline:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THANE CONFESSES ON LIVE RADIO.\n"
	.string "ILSE MARROW TESTIFIES.\l"
	.string "NIGHT SHIFT CLEARED.\p"
	.string "Under the headline is a list of\n"
	.string "names. Yours is the first family\l"
	.string "on it.$"

HalcyonSpire_Text_EpilogueNews:
	.string "WREN: SKYE flew over the whole city\n"
	.string "this morning, dropping copies.\p"
	.string "CORIN's down in the BRINEWORKS,\n"
	.string "fixing the pipes he wrecked.\p"
	.string "MARA hasn't left her dad's side.\n"
	.string "Not even at the courthouse.\p"
	.string "And... SISTER MAELIS sent word.\n"
	.string "She's waiting at the CORE.\p"
	.string "She says it's time to choose. She\n"
	.string "wouldn't tell me what. Said you'd\l"
	.string "know.\p"
	.string "I'm going home to the BRINEWORKS.\n"
	.string "Somebody's gotta run that GYM now,\l"
	.string "right? Ha!$"

@ ---------------- Postgame: Ilse on the beach (Rebreather + Grapple Winch) ----------------
HalcyonSpire_EventScript_BeachIlse::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_FOUND_RECORDER, HalcyonSpire_EventScript_BeachIlseFound
	goto_if_set FLAG_RECEIVED_DIVE_TOOLS, HalcyonSpire_EventScript_BeachIlseHint
	msgbox HalcyonSpire_Text_BeachIlseHello, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_BeachIlseBurn
	call_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_BeachIlseSeal
	msgbox HalcyonSpire_Text_BeachIlseRecorder, MSGBOX_DEFAULT
	giveitem ITEM_REBREATHER
	giveitem ITEM_GRAPPLE_WINCH
	setflag FLAG_RECEIVED_DIVE_TOOLS
	msgbox HalcyonSpire_Text_BeachIlseWhere, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_BeachIlseBurn::
	msgbox HalcyonSpire_Text_BeachIlseBurn, MSGBOX_DEFAULT
	return

HalcyonSpire_EventScript_BeachIlseSeal::
	msgbox HalcyonSpire_Text_BeachIlseSeal, MSGBOX_DEFAULT
	return

HalcyonSpire_EventScript_BeachIlseHint::
	msgbox HalcyonSpire_Text_BeachIlseWhere, MSGBOX_DEFAULT
	goto HalcyonSpire_EventScript_IlseRematchAsk
	end

HalcyonSpire_EventScript_BeachIlseFound::
	msgbox HalcyonSpire_Text_BeachIlseFound, MSGBOX_DEFAULT
	goto HalcyonSpire_EventScript_IlseRematchAsk
	end

HalcyonSpire_Text_BeachIlseHello:
	.string "ILSE: {PLAYER}. I hoped you'd come\n"
	.string "down to the water eventually.$"

HalcyonSpire_Text_BeachIlseBurn:
	.string "MAELIS's fire is still burning out\n"
	.string "at the CORE. Nobody's burying\l"
	.string "anything now.$"

HalcyonSpire_Text_BeachIlseSeal:
	.string "The cement's still wet out at the\n"
	.string "CORE. Poured by the people\l"
	.string "AUREL lied to.$"

HalcyonSpire_Text_BeachIlseRecorder:
	.string "There's one thing I never told\n"
	.string "the inspectors.\p"
	.string "The CORE's control recorder. It\n"
	.string "kept every word said in the\l"
	.string "control room that night.\p"
	.string "HALCYON crated it, poured cement\n"
	.string "over the lid and dropped it down\l"
	.string "the old cooling intake.\p"
	.string "Under this bay. I signed that\n"
	.string "order too.\p"
	.string "Your mother's voice is on it.\n"
	.string "So is his.\p"
	.string "The intake divers left their gear\n"
	.string "behind. Take it.$"

HalcyonSpire_Text_BeachIlseWhere:
	.string "ILSE: The intake is under the deep\n"
	.string "water out in the bay. Dive there\l"
	.string "and follow the old pipe in.\p"
	.string "The outflow runs east to the\n"
	.string "SPILLWAY. Raft up to the falls\l"
	.string "and the winch will do the rest.\p"
	.string "The fishermen say something has\n"
	.string "been drinking at the top since\l"
	.string "the CORE went quiet.$"

HalcyonSpire_Text_BeachIlseFound:
	.string "ILSE: You heard it, then.\n"
	.string "Every word.\p"
	.string "Take it to WREN. The LANTERN\n"
	.string "PRESS will print the transcript\l"
	.string "on the front page.\p"
	.string "Eight years, and the city finally\n"
	.string "gets to hear the truth in their\l"
	.string "own voices.$"

@ >>> postgame rematch ILSE
HalcyonSpire_EventScript_IlseRematchAsk::
	msgbox HalcyonSpire_Text_IlseRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HalcyonSpire_EventScript_IlseRematchNo
	cleartrainerflag TRAINER_ILSE_REMATCH
	trainerbattle_single TRAINER_ILSE_REMATCH, HalcyonSpire_Text_IlseRematchIntro, HalcyonSpire_Text_IlseRematchDefeat, HalcyonSpire_EventScript_IlseRematchWon, NO_MUSIC
	release
	end

HalcyonSpire_EventScript_IlseRematchNo::
	msgbox HalcyonSpire_Text_IlseRematchNo, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_IlseRematchWon::
	msgbox HalcyonSpire_Text_IlseRematchWon, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_IlseRematchAsk:
	.string "ILSE: If you want to battle, I'm\nhere. I owe you that much.$"

HalcyonSpire_Text_IlseRematchIntro:
	.string "ILSE: No more lies between us.\nOnly this.$"

HalcyonSpire_Text_IlseRematchDefeat:
	.string "ILSE: You're stronger than the\nCORE ever was.$"

HalcyonSpire_Text_IlseRematchNo:
	.string "ILSE: Another day, then.$"

HalcyonSpire_Text_IlseRematchWon:
	.string "ILSE: Come back whenever you\nwant. I'm not going anywhere.$"

@ <<< postgame rematch ILSE

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

HalcyonSpire_EventScript_DoorGuard_Burn::
	msgbox HalcyonSpire_Text_DoorGuardBurn, MSGBOX_NPC
	end

HalcyonSpire_EventScript_DoorGuard_Seal::
	msgbox HalcyonSpire_Text_DoorGuardSeal, MSGBOX_NPC
	end

HalcyonSpire_Text_DoorGuardBurn:
	.string "GUARD: HALCYON's dissolved. I\n"
	.string "just stand here because nobody\l"
	.string "told me to stop.$"

HalcyonSpire_Text_DoorGuardSeal:
	.string "GUARD: The SPIRE is city hall\n"
	.string "now. I guard the council. Same\l"
	.string "uniform, better boss.$"


HalcyonSpire_EventScript_RichBoy_Burn::
	msgbox HalcyonSpire_Text_RichBoyBurn, MSGBOX_NPC
	end

HalcyonSpire_EventScript_RichBoy_Seal::
	msgbox HalcyonSpire_Text_RichBoySeal, MSGBOX_NPC
	end

HalcyonSpire_Text_RichBoyBurn:
	.string "RICH BOY: Daddy's HALCYON shares\n"
	.string "are ash. Literally. The Covenant\l"
	.string "used them to light a hearth.$"

HalcyonSpire_Text_RichBoySeal:
	.string "RICH BOY: Daddy's being audited.\n"
	.string "By MARA! She's terrifying.$"


HalcyonSpire_EventScript_Worker_Burn::
	msgbox HalcyonSpire_Text_WorkerBurn, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Worker_Seal::
	msgbox HalcyonSpire_Text_WorkerSeal, MSGBOX_NPC
	end

HalcyonSpire_Text_WorkerBurn:
	.string "CLERK: HALCYON's archives went to\n"
	.string "the LANTERN PRESS. Every page.\l"
	.string "Every lie, in print.$"

HalcyonSpire_Text_WorkerSeal:
	.string "CLERK: I'm on the restoration\n"
	.string "board now. We meet in the old\l"
	.string "boardroom.\p"
	.string "We took the DIRECTOR's portrait\n"
	.string "down first thing.$"

@ <<< requiem towns


@ >>> circuit door
HalcyonSpire_EventScript_CircuitDoor::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_EventScript_CircuitDoorOpen
	msgbox HalcyonSpire_Text_CircuitDoorShut, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_CircuitDoorOpen::
	msgbox HalcyonSpire_Text_CircuitDoorOpen, MSGBOX_SIGN
	end

HalcyonSpire_Text_CircuitDoorShut:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE GILDED CLUB. Members only.\p"
	.string "Music and laughter leak under the\n"
	.string "door.$"

HalcyonSpire_Text_CircuitDoorOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE GILDED CLUB is painted over.\n"
	.string "New letters: THE ASHEN CIRCUIT.\l"
	.string "Open to all.$"
@ <<< circuit door

@ >>> balance
HalcyonSpire_EventScript_Angler::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_SUPER_ROD, HalcyonSpire_EventScript_AnglerAfter
	msgbox HalcyonSpire_Text_AnglerGive, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_ROD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_SUPER_ROD
	msgbox HalcyonSpire_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_AnglerAfter::
	msgbox HalcyonSpire_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_AnglerGive:
	.string "The yacht club threw this out when\n"
	.string "they bought new ones. A SUPER ROD!\p"
	.string "Too fancy for a dockhand. You take\n"
	.string "it. Somebody should use it.$"

HalcyonSpire_Text_AnglerAfter:
	.string "Deep water holds the strongest\n"
	.string "catches. Try the bay past the beach.$"
@ <<< balance

@ >>> undertow door
@ (the water door at 70,5 leads to THE UNDERTOW; a Halcyon fence inside turns you back before the Requiem)
@ <<< undertow door

@ >>> waterfront (tools/ashen/gen_spire_waterfront.py)
HalcyonSpire_EventScript_VillaSign::
	msgbox HalcyonSpire_Text_VillaSign, MSGBOX_SIGN
	end

HalcyonSpire_Text_VillaSign:
	.string "HALCYON EXECUTIVE RESIDENCE\n"
	.string "Sea views. Staff by appointment.$"
@ <<< waterfront


@ >>> door lines (tools/ashen/gen_door_lines.py)
HalcyonSpire_EventScript_DoorLine1::
	msgbox HalcyonSpire_Text_DoorLine1, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_DoorLine2::
	msgbox HalcyonSpire_Text_DoorLine2, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_DoorLine3::
	msgbox HalcyonSpire_Text_DoorLine3, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_DoorLine4::
	msgbox HalcyonSpire_Text_DoorLine4, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_DoorLine5::
	msgbox HalcyonSpire_Text_DoorLine5, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_DoorLine6::
	msgbox HalcyonSpire_Text_DoorLine6, MSGBOX_SIGN
	end

HalcyonSpire_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HALCYON REDEVELOPMENT OFFICE. By\n"
	.string "appointment only.\p"
	.string "A keycard reader blinks red.$"

HalcyonSpire_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A brass plate: RESIDENCE, HALCYON\n"
	.string "SENIOR STAFF.\p"
	.string "Nobody answers. The lawn is\n"
	.string "perfect.$"

HalcyonSpire_Text_DoorLine3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A beach house, shuttered for the\n"
	.string "season. The shutters look like\l"
	.string "they have never been opened.$"

HalcyonSpire_Text_DoorLine4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Locked. A HALCYON welcome basket\n"
	.string "sits on the step, still in its\l"
	.string "wrapping.$"

HalcyonSpire_Text_DoorLine5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HOTEL ASCENT. Fully booked for\n"
	.string "the investors' summit.$"

HalcyonSpire_Text_DoorLine6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HARBOR UTILITIES. MAINTENANCE\n"
	.string "ACCESS.\p"
	.string "The lock is new. Something hums\n"
	.string "behind the door.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
HalcyonSpire_EventScript_Static::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_EventScript_Static_Post
	goto_if_ge VAR_ASHEN_STORY, 37, HalcyonSpire_EventScript_Static_Late
	msgbox HalcyonSpire_Text_Static, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_Static_Late::
	msgbox HalcyonSpire_Text_StaticLate, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_Static_Post::
	msgbox HalcyonSpire_Text_StaticPost, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_Static:
	.string "This is HALCYON's own district.\n"
	.string "Even here, the STATIC has ears.\p"
	.string "Their archive is locked behind\n"
	.string "the time every clock in the city\l"
	.string "stopped. Four digits. You know\l"
	.string "them.\p"
	.string "Type them at a PC sometime.$"

HalcyonSpire_Text_StaticLate:
	.string "HALCYON's finished. The STATIC\n"
	.string "can finally say it.\p"
	.string "Our founder signed every leak\n"
	.string "with one name: DEMON. Type it at\l"
	.string "a PC exactly like that, with a\l"
	.string "capital D.\p"
	.string "It's everything we ever took from\n"
	.string "them, in one word.\p"
	.string "Funny thing. I hear DEMON lives\n"
	.string "in SALTGATE DOCKS. Right next\l"
	.string "door to you.$"

HalcyonSpire_Text_StaticPost:
	.string "The STATIC is making its last\n"
	.string "move. HALCYON NET's relay sits\l"
	.string "under the old harbor door, down\l"
	.string "by the water.\p"
	.string "Every record they kept is on\n"
	.string "those drives. WIRE's waiting\l"
	.string "there. Bring your best team.\p"
	.string "Oh, and DEMON lives next door to\n"
	.string "you in SALTGATE DOCKS. Type his\l"
	.string "name at a PC sometime.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
HalcyonSpire_EventScript_ShuttleStop::
	setvar VAR_0x8008, 6
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> residence
HalcyonSpire_EventScript_SetResidenceLegends::
	setflag FLAG_HIDE_SPIRE_MOLTRES
	setflag FLAG_HIDE_SPIRE_LUGIA
	goto_if_unset FLAG_ASHEN_RESIDENCE_BOSS_BEATEN, Common_EventScript_NopReturn
	call_if_set FLAG_REQUIEM_BURN, HalcyonSpire_EventScript_ShowMoltres
	call_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_EventScript_ShowLugia
	return

HalcyonSpire_EventScript_ShowMoltres::
	goto_if_set FLAG_ASHEN_MOLTRES_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_SPIRE_MOLTRES
	return

HalcyonSpire_EventScript_ShowLugia::
	goto_if_set FLAG_ASHEN_LUGIA_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_SPIRE_LUGIA
	return

HalcyonSpire_EventScript_VillaDoor::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_EventScript_VillaDoorOpen
	msgbox HalcyonSpire_Text_LockedDoor, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_VillaDoorOpen::
	msgbox HalcyonSpire_Text_VillaDoorOpen, MSGBOX_SIGN
	end

HalcyonSpire_EventScript_Moltres::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MOLTRES, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_MOLTRES, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, HalcyonSpire_EventScript_MoltresCaught
	msgbox HalcyonSpire_Text_MoltresStays, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_MoltresCaught::
	setflag FLAG_ASHEN_MOLTRES_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

HalcyonSpire_EventScript_Lugia::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LUGIA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_LUGIA, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, HalcyonSpire_EventScript_LugiaCaught
	msgbox HalcyonSpire_Text_LugiaStays, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_LugiaCaught::
	setflag FLAG_ASHEN_LUGIA_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

HalcyonSpire_Text_VillaDoorOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The lock has been forced. The\n"
	.string "door to the Director's house\l"
	.string "stands open.$"

HalcyonSpire_Text_MoltresStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MOLTRES shakes the ash from its\n"
	.string "wings and settles back among the\l"
	.string "burnt roses.$"

HalcyonSpire_Text_LugiaStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUGIA folds its wings on the sea\n"
	.string "wall and watches the water.$"

@ <<< residence

@ >>> inquiry (tools/ashen/gen_inquiry.py)
HalcyonSpire_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_EventScript_WitnessPlain
	setvar VAR_0x8004, 5
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, HalcyonSpire_EventScript_WitnessAgain
	msgbox HalcyonSpire_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox HalcyonSpire_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenInquirySet
	release
	end

HalcyonSpire_EventScript_WitnessAgain::
	msgbox HalcyonSpire_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_WitnessPlain::
	msgbox HalcyonSpire_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_WitnessStatement:
	.string "OONA: I kept the key log at\n"
	.string "HALCYON. The DIRECTOR'S KEY went\l"
	.string "out at 02:58.\p"
	.string "It came back in at 03:20. Eight\n"
	.string "minutes after the CORE went. I\l"
	.string "wrote it in ink.$"

HalcyonSpire_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write OONA's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

HalcyonSpire_Text_WitnessPlain:
	.string "OONA: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\l"
	.string "notebook, I'd tell them.$"

@ <<< inquiry

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HalcyonSpire_EventScript_Girl_Burn2::
	msgbox HalcyonSpire_Text_GirlBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Girl_Seal2::
	msgbox HalcyonSpire_Text_GirlSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_GirlBurn2:
	.string "Dad doesn't work on the fourth\n"
	.string "floor anymore. Nobody does. He\l"
	.string "says the DIRECTOR lied about\l"
	.string "everything.$"

HalcyonSpire_Text_GirlSeal2:
	.string "Dad testified at the inquiry. He\n"
	.string "was so scared. I held his hand\l"
	.string "the whole time.$"


HalcyonSpire_EventScript_Man_Burn2::
	msgbox HalcyonSpire_Text_ManBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Man_Seal2::
	msgbox HalcyonSpire_Text_ManSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_ManBurn2:
	.string "There was no ceremony. There was\n"
	.string "a fire instead. I watched it from\l"
	.string "my balcony all night.$"

HalcyonSpire_Text_ManSeal2:
	.string "They sealed it, but not how\n"
	.string "HALCYON wanted. There's a stone\l"
	.string "with names on it.\p"
	.string "I went. I didn't know any of\n"
	.string "them. I stayed an hour anyway.$"


HalcyonSpire_EventScript_Jogger_Burn2::
	msgbox HalcyonSpire_Text_JoggerBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Jogger_Seal2::
	msgbox HalcyonSpire_Text_JoggerSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_JoggerBurn2:
	.string "The air tastes of smoke now, even\n"
	.string "here. I run anyway. I run toward\l"
	.string "it, mostly.$"

HalcyonSpire_Text_JoggerSeal2:
	.string "I run out to the KILN now and\n"
	.string "back. Twenty miles. I never went\l"
	.string "past the boulevard before.$"


HalcyonSpire_EventScript_Painter_Burn2::
	msgbox HalcyonSpire_Text_PainterBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Painter_Seal2::
	msgbox HalcyonSpire_Text_PainterSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_PainterBurn2:
	.string "HALCYON stopped paying. So I\n"
	.string "paint what's there now. Turns out\l"
	.string "it's beautiful.$"

HalcyonSpire_Text_PainterSeal2:
	.string "The museum bought my painting of\n"
	.string "the BRINEWORKS sea wall. The real\l"
	.string "one, not the brochure one.$"


HalcyonSpire_EventScript_Kid_Burn2::
	msgbox HalcyonSpire_Text_KidBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Kid_Seal2::
	msgbox HalcyonSpire_Text_KidSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_KidBurn2:
	.string "Our teacher tore the CORE page\n"
	.string "out of the textbook. Then she\l"
	.string "told us the real story. Some kids\l"
	.string "cried.$"

HalcyonSpire_Text_KidSeal2:
	.string "We learned about the CORE again\n"
	.string "at school. A new book. The\l"
	.string "DIRECTOR isn't the hero in it.$"


HalcyonSpire_EventScript_Docker_Burn2::
	msgbox HalcyonSpire_Text_DockerBurn2, MSGBOX_NPC
	end

HalcyonSpire_EventScript_Docker_Seal2::
	msgbox HalcyonSpire_Text_DockerSeal2, MSGBOX_NPC
	end

HalcyonSpire_Text_DockerBurn2:
	.string "No more cement boats. Covenant\n"
	.string "barges come in empty and go out\l"
	.string "full of ash.$"

HalcyonSpire_Text_DockerSeal2:
	.string "The harbor's open to everyone\n"
	.string "now. Fishing boats, ferries, a\l"
	.string "man with a rowboat full of\l"
	.string "lemons.$"

@ <<< requiem towns 2

@ >>> exhibits (tools/ashen/gen_strays.py)
HalcyonSpire_OnTransitionExhibit0::
	setvar VAR_0x8004, 0
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_OnTransitionExhibit0End
	setflag FLAG_TEMP_1A
HalcyonSpire_OnTransitionExhibit0End::
	return

HalcyonSpire_EventScript_Exhibit0::
	lock
	msgbox HalcyonSpire_Text_Exhibit0Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox HalcyonSpire_Text_Exhibit0Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_0_HALCYON_SPIRE
	msgbox HalcyonSpire_Text_Exhibit0Taken, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_Exhibit0Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "brass lantern with a cracked\l"
	.string "green chimney. The label: the\l"
	.string "first gas lamp lit in CINDERHALL.$"

HalcyonSpire_Text_Exhibit0Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE FIRST LANTERN”.\n"
	.string "Somebody wrote under it: “NOT FOR\l"
	.string "THE SKIP. T.”$"

HalcyonSpire_Text_Exhibit0Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

HalcyonSpire_OnTransitionExhibit1::
	setvar VAR_0x8004, 1
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_OnTransitionExhibit1End
	setflag FLAG_TEMP_1B
HalcyonSpire_OnTransitionExhibit1End::
	return

HalcyonSpire_EventScript_Exhibit1::
	lock
	msgbox HalcyonSpire_Text_Exhibit1Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox HalcyonSpire_Text_Exhibit1Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_1_HALCYON_SPIRE
	msgbox HalcyonSpire_Text_Exhibit1Taken, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_Exhibit1Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "ship's bell, green with age, the\l"
	.string "ferry's name still raised on the\l"
	.string "rim.$"

HalcyonSpire_Text_Exhibit1Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE FERRY BELL”.\n"
	.string "Somebody wrote under it: “NOT FOR\l"
	.string "THE SKIP. T.”$"

HalcyonSpire_Text_Exhibit1Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

HalcyonSpire_OnTransitionExhibit5::
	setvar VAR_0x8004, 5
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_OnTransitionExhibit5End
	setflag FLAG_TEMP_1C
HalcyonSpire_OnTransitionExhibit5End::
	return

HalcyonSpire_EventScript_Exhibit5::
	lock
	msgbox HalcyonSpire_Text_Exhibit5Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox HalcyonSpire_Text_Exhibit5Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_5_HALCYON_SPIRE
	msgbox HalcyonSpire_Text_Exhibit5Taken, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_Exhibit5Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "framed photograph of forty\l"
	.string "families on a bare hill,\l"
	.string "squinting into the sun.$"

HalcyonSpire_Text_Exhibit5Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE FOUNDERS'\n"
	.string "PHOTOGRAPH”. Somebody wrote under\l"
	.string "it: “NOT FOR THE SKIP. T.”$"

HalcyonSpire_Text_Exhibit5Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

@ <<< exhibits

@ >>> hallsign (tools/ashen/gen_strays.py)
HalcyonSpire_EventScript_HallSign_HalcyonSpire_Hall::
	msgbox HalcyonSpire_Text_HallSign_HalcyonSpire_Hall, MSGBOX_SIGN
	end

HalcyonSpire_Text_HallSign_HalcyonSpire_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STAFF CANTEEN - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Off-duty HALCYON staff. Mind what\n"
	.string "you say.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
HalcyonSpire_EventScript_OldCoupleMAshfall::
	msgbox HalcyonSpire_Text_OldCoupleMAshfall, MSGBOX_NPC
	end

HalcyonSpire_Text_OldCoupleMAshfall:
	.string "We come up from the KILN for this\n"
	.string "every year. HALCYON never marked\l"
	.string "the day. So we do.$"

@ <<< ashfall
