@ Ashen Requiem: Old Quarter (Petalburg layout). Cathedral district; graves, candles, and the Covenant beneath.
@ Story 23 -> 24 on arrival (Father Osric).

OldQuarter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldQuarter_OnTransitionToy
	.byte 0

OldQuarter_EventScript_ArrivalScene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox OldQuarter_Text_OsricGreets, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_OLDQ_OSRIC
	setflag FLAG_HIDE_OLDQ_OSRIC
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 24
	releaseall
	end

OldQuarter_EventScript_EastRoadClosed::
	lockall
	msgbox OldQuarter_Text_EastRoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkLeft
	waitmovement 0
	releaseall
	end

OldQuarter_EventScript_Nun::
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Nun_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Nun_Seal  @ requiem
	msgbox OldQuarter_Text_Nun, MSGBOX_NPC
	end

OldQuarter_EventScript_Boy::
	msgbox OldQuarter_Text_Boy, MSGBOX_NPC
	end

OldQuarter_EventScript_Bellringer::
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Bellringer_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Bellringer_Seal  @ requiem
	msgbox OldQuarter_Text_Bellringer, MSGBOX_NPC
	end

OldQuarter_EventScript_Acolyte::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 25, OldQuarter_EventScript_AcolyteAfter
	msgbox OldQuarter_Text_Acolyte, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_AcolyteAfter::
	msgbox OldQuarter_Text_AcolyteAfter, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OssuaryKeeper::
	msgbox OldQuarter_Text_OssuaryKeeper, MSGBOX_NPC
	end

OldQuarter_EventScript_GymSign::
	msgbox OldQuarter_Text_GymSign, MSGBOX_SIGN
	end

OldQuarter_EventScript_CitySign::
	msgbox OldQuarter_Text_CitySign, MSGBOX_SIGN
	end

OldQuarter_EventScript_OssuarySign::
	msgbox OldQuarter_Text_OssuarySign, MSGBOX_SIGN
	end

OldQuarter_EventScript_LockedDoor::
	msgbox OldQuarter_Text_LockedDoor, MSGBOX_SIGN
	end

OldQuarter_Text_OsricGreets:
	.string "???: A traveler, through the\n"
	.string "HOLLOW WOOD. MAELIS said you'd\l"
	.string "come.\p"
	.string "I am OSRIC. FATHER OSRIC, to the\n"
	.string "people here. The cathedral is mine.\p"
	.string "The catacombs beneath it are...\n"
	.string "hers.\p"
	.string "I let the COVENANT pray below my\n"
	.string "church. They're my flock too, even\l"
	.string "the ones who want the city to burn.\p"
	.string "The way down is the ossuary, the\n"
	.string "old house in the northwest.\p"
	.string "Hear her out. Then come find me in\n"
	.string "the cathedral.$"

OldQuarter_Text_Nun:
	.string "We light a candle for every name\n"
	.string "we know. We ran out of room on\l"
	.string "the altar years ago.\p"
	.string "Now the candles go on the floor.$"

OldQuarter_Text_Boy:
	.string "The COVENANT people give out soup\n"
	.string "every night. HALCYON never does.$"

OldQuarter_Text_Bellringer:
	.string "I ring the bell at 3:17 every\n"
	.string "morning. The minute the CORE went.\p"
	.string "FATHER OSRIC says it's so nobody\n"
	.string "forgets. Some nights I wish we\l"
	.string "could.$"

OldQuarter_Text_Acolyte:
	.string "COVENANT: You're the one SISTER\n"
	.string "MAELIS is waiting for.\p"
	.string "The ossuary door. Go down. Don't\n"
	.string "be afraid of the dark.$"

OldQuarter_Text_AcolyteAfter:
	.string "COVENANT: You've seen the page.\n"
	.string "Now you know why we pray for fire.$"

OldQuarter_Text_OssuaryKeeper:
	.string "The ossuary is open. FATHER OSRIC\n"
	.string "says the dead don't lock doors.\p"
	.string "Mind the stairs. The COVENANT\n"
	.string "doesn't like visitors who run.$"

OldQuarter_Text_GymSign:
	.string "OLD QUARTER CATHEDRAL\n"
	.string "POKéMON GYM\l"
	.string "LEADER: FATHER OSRIC$"

OldQuarter_Text_CitySign:
	.string "THE OLD QUARTER\n"
	.string "“Every name remembered.”$"

OldQuarter_Text_OssuarySign:
	.string "OSSUARY\n"
	.string "Catacomb entrance. Walk softly.$"

OldQuarter_Text_LockedDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. Candles burn\n"
	.string "in every window.$"

OldQuarter_Text_EastRoadClosed:
	.string "ACOLYTE: Not that way, traveler.\p"
	.string "The east road climbs to the old\n"
	.string "SKYWAY. HALCYON sentries walk it.\p"
	.string "FATHER OSRIC wants a word with\n"
	.string "you before you go anywhere.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

OldQuarter_EventScript_Bellringer_Burn::
	msgbox OldQuarter_Text_BellringerBurn, MSGBOX_NPC
	end

OldQuarter_EventScript_Bellringer_Seal::
	msgbox OldQuarter_Text_BellringerSeal, MSGBOX_NPC
	end

OldQuarter_Text_BellringerBurn:
	.string "BELLRINGER: We rang the bells all\n"
	.string "night when the crater burned\l"
	.string "white. Couldn't think what else\l"
	.string "to do.$"

OldQuarter_Text_BellringerSeal:
	.string "BELLRINGER: Four hundred and\n"
	.string "twelve rings at noon, one for\l"
	.string "every name. My arms still ache.$"


OldQuarter_EventScript_Nun_Burn::
	msgbox OldQuarter_Text_NunBurn, MSGBOX_NPC
	end

OldQuarter_EventScript_Nun_Seal::
	msgbox OldQuarter_Text_NunSeal, MSGBOX_NPC
	end

OldQuarter_Text_NunBurn:
	.string "SISTER: The Covenant took half\n"
	.string "our flock north. I pray they find\l"
	.string "what they're looking for.$"

OldQuarter_Text_NunSeal:
	.string "SISTER: Father OSRIC reads the\n"
	.string "names at every vigil now. It\l"
	.string "takes an hour. Nobody leaves\l"
	.string "early.$"

@ <<< requiem towns


@ >>> door lines (tools/ashen/gen_door_lines.py)
OldQuarter_EventScript_DoorLine1::
	msgbox OldQuarter_Text_DoorLine1, MSGBOX_SIGN
	end

OldQuarter_EventScript_DoorLine2::
	msgbox OldQuarter_Text_DoorLine2, MSGBOX_SIGN
	end

OldQuarter_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. Candles burn\n"
	.string "in every window.$"

OldQuarter_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is scorched black. Dried\n"
	.string "lilies hang from the handle, and\l"
	.string "a name is scratched into the\l"
	.string "wood.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
OldQuarter_EventScript_Static::
	msgbox OldQuarter_Text_Static, MSGBOX_NPC
	end

OldQuarter_Text_Static:
	.string "HALCYON's security AI could read\n"
	.string "a trainer's whole team before the\l"
	.string "first POKéMON came out.\p"
	.string "The test code is OMNISCIENCE.\n"
	.string "Turn it on and every trainer\l"
	.string "knows your moves.\p"
	.string "The STATIC doesn't recommend it.\n"
	.string "The monks would, probably.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
OldQuarter_EventScript_ShuttleStop::
	setvar VAR_0x8008, 4
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> last post (tools/ashen/gen_letters.py)
OldQuarter_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, OldQuarter_EventScript_LetterPlain
	setvar VAR_0x8004, 2
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_LetterAfter
	msgbox OldQuarter_Text_LetterHand, MSGBOX_DEFAULT
	msgbox OldQuarter_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_ABILITY_CAPSULE
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

OldQuarter_EventScript_LetterPlain::
	msgbox OldQuarter_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_LetterAfter::
	msgbox OldQuarter_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To\n"
	.string "BROTHER AMMON, OLD QUARTER. From\l"
	.string "a HALCYON clerk who signed only\n"
	.string "“E.”$"

OldQuarter_Text_LetterRead:
	.string "AMMON: A confession. “Brother,\n"
	.string "they had us shred the inspection\l"
	.string "reports this week. I didn't ask\n"
	.string "why. Forgive me.”\p"
	.string "Dated the day before 03:12.\n"
	.string "Whoever E. was, they knew\l"
	.string "something.$"

OldQuarter_Text_LetterAfter:
	.string "AMMON: I will pray for E., and\n"
	.string "keep this where HALCYON cannot\l"
	.string "reach it.$"

OldQuarter_Text_LetterPlain:
	.string "BROTHER AMMON: The post stopped\n"
	.string "coming the night of 03:12. I\l"
	.string "still check, out of habit.$"

@ <<< last post

@ >>> toys (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionToy::
	setvar VAR_0x8004, 5
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
OldQuarter_OnTransitionToyEnd::
	return

OldQuarter_EventScript_Toy::
	lock
	msgbox OldQuarter_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_OLD_QUARTER
	msgbox OldQuarter_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A TORCHIC doll, half buried. It\n"
	.string "was left at the foot of a grave,\l"
	.string "propped up carefully, facing the\n"
	.string "cathedral.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“LILY. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

OldQuarter_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck LILY's TORCHIC doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
OldQuarter_EventScript_Tf2Bellringer::
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Tf2BellringerBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Tf2BellringerSeal
	msgbox OldQuarter_Text_Tf2Bellringer, MSGBOX_NPC
	end

OldQuarter_EventScript_Tf2BellringerBurn::
	msgbox OldQuarter_Text_Tf2BellringerBurn, MSGBOX_NPC
	end

OldQuarter_EventScript_Tf2BellringerSeal::
	msgbox OldQuarter_Text_Tf2BellringerSeal, MSGBOX_NPC
	end

OldQuarter_Text_Tf2Bellringer:
	.string "BELL-RINGER: I rang the cathedral\n"
	.string "bells at 03:15 that night. Nobody\l"
	.string "had told us to.\p"
	.string "We just knew. I ring them at\n"
	.string "03:12 every year now. Some people\l"
	.string "come out and stand in the street.$"

OldQuarter_Text_Tf2BellringerBurn:
	.string "BELL-RINGER: The COVENANT wants\n"
	.string "the bells rung every hour now. My\l"
	.string "arms aren't what they were.$"

OldQuarter_Text_Tf2BellringerSeal:
	.string "BELL-RINGER: They asked me to\n"
	.string "ring for the memorial. Four\l"
	.string "hundred and twelve times. I did\n"
	.string "all of them.$"

OldQuarter_EventScript_Tf2Novice::
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Tf2NoviceBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Tf2NoviceSeal
	msgbox OldQuarter_Text_Tf2Novice, MSGBOX_NPC
	end

OldQuarter_EventScript_Tf2NoviceBurn::
	msgbox OldQuarter_Text_Tf2NoviceBurn, MSGBOX_NPC
	end

OldQuarter_EventScript_Tf2NoviceSeal::
	msgbox OldQuarter_Text_Tf2NoviceSeal, MSGBOX_NPC
	end

OldQuarter_Text_Tf2Novice:
	.string "NOVICE: I joined the COVENANT for\n"
	.string "the soup. I stayed for the\l"
	.string "singing.\p"
	.string "I don't really believe the fire\n"
	.string "is holy. Don't tell OSRIC. Or do.\l"
	.string "I think he knows.$"

OldQuarter_Text_Tf2NoviceBurn:
	.string "NOVICE: They say the fire was a\n"
	.string "blessing. I watched my street\l"
	.string "burn. I sing anyway. It helps.$"

OldQuarter_Text_Tf2NoviceSeal:
	.string "NOVICE: OSRIC says we can believe\n"
	.string "what we like now, as long as we\l"
	.string "feed people. I'm still here. The\n"
	.string "soup's still good.$"

@ <<< townsfolk2

@ >>> barter (tools/ashen/gen_strays.py)
OldQuarter_EventScript_BarterVance::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 5, OldQuarter_EventScript_BarterVanceDone
	goto_if_lt VAR_ASHEN_BARTER, 5, OldQuarter_EventScript_BarterVanceWaiting
	checkitem ITEM_MYSTIC_WATER
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_BarterVanceWant
	msgbox OldQuarter_Text_BarterVancePitch, MSGBOX_DEFAULT
	removeitem ITEM_MYSTIC_WATER
	giveitem ITEM_MIRACLE_SEED
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_BarterVanceFull
	setvar VAR_ASHEN_BARTER, 6
	msgbox OldQuarter_Text_BarterVanceThanks, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_BarterVanceDone::
	msgbox OldQuarter_Text_BarterVanceDone, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_BarterVanceWaiting::
	msgbox OldQuarter_Text_BarterVanceWaiting, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_BarterVanceWant::
	msgbox OldQuarter_Text_BarterVanceWant, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_BarterVanceFull::
	setvar VAR_ASHEN_BARTER, 5
	msgbox OldQuarter_Text_BarterVanceFull, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_BarterVancePitch:
	.string "VANCE: My tinctures need clean\n"
	.string "water. Everything here tastes of\l"
	.string "the CORE, even the rain.\p"
	.string "Spring water? Bless you. Then\n"
	.string "this should go back into the\l"
	.string "ground: a MIRACLE SEED. I kept it\n"
	.string "dry in a reliquary since the\l"
	.string "fire.$"

OldQuarter_Text_BarterVanceThanks:
	.string "VANCE: A seed is a prayer you can\n"
	.string "hold. Someone should finally\l"
	.string "answer it.$"

OldQuarter_Text_BarterVanceDone:
	.string "VANCE: The tinctures are working.\n"
	.string "Coughs in the OLD QUARTER are\l"
	.string "down. Clean water does more than\n"
	.string "prayer.$"

OldQuarter_Text_BarterVanceWaiting:
	.string "VANCE: Trade? I don't need much.\n"
	.string "But what I need, nobody in the\l"
	.string "OLD QUARTER has had since 03:12.$"

OldQuarter_Text_BarterVanceWant:
	.string "VANCE: What I need is MYSTIC\n"
	.string "WATER. Bring me one and I'll make\l"
	.string "it worth your while.$"

OldQuarter_Text_BarterVanceFull:
	.string "VANCE: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter
