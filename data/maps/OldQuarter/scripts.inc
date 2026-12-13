@ Ashen Requiem: Old Quarter (Petalburg layout). Cathedral district; graves, candles, and the Covenant beneath.
@ Story 23 -> 24 on arrival (Father Osric).

OldQuarter_MapScripts::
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
