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
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_NunAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Nun_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Nun_Seal  @ requiem
	msgbox OldQuarter_Text_Nun, MSGBOX_NPC
	end

OldQuarter_EventScript_Boy::
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_EventScript_Boy_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_EventScript_Boy_Seal2  @ requiem2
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
	.string "a HALCYON clerk who signed only\l"
	.string "“E.”$"

OldQuarter_Text_LetterRead:
	.string "AMMON: A confession. “Brother,\n"
	.string "they had us shred the inspection\l"
	.string "reports this week. I didn't ask\l"
	.string "why. Forgive me.”\p"
	.string "Dated the day before the ASHFALL.\n"
	.string "Whoever E. was, they knew\l"
	.string "something.$"

OldQuarter_Text_LetterAfter:
	.string "AMMON: I will pray for E., and\n"
	.string "keep this where HALCYON cannot\l"
	.string "reach it.$"

OldQuarter_Text_LetterPlain:
	.string "BROTHER AMMON: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> toys (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionToy::
	call OldQuarter_OnTransitionAshfall
	call OldQuarter_OnTransitionGhost
	call OldQuarter_OnTransitionBand
	call OldQuarter_OnTransitionSiren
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
	.string "propped up carefully, facing the\l"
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
	.string "hundred and twelve times. I did\l"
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
	.string "feed people. I'm still here. The\l"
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
	.string "ground: a MIRACLE SEED. I kept it\l"
	.string "dry in a reliquary since the\l"
	.string "ASHFALL.$"

OldQuarter_Text_BarterVanceThanks:
	.string "VANCE: A seed is a prayer you can\n"
	.string "hold. Someone should finally\l"
	.string "answer it.$"

OldQuarter_Text_BarterVanceDone:
	.string "VANCE: The tinctures are working.\n"
	.string "Coughs in the OLD QUARTER are\l"
	.string "down. Clean water does more than\l"
	.string "prayer.$"

OldQuarter_Text_BarterVanceWaiting:
	.string "VANCE: Trade? I don't need much.\n"
	.string "But what I need, nobody in the\l"
	.string "OLD QUARTER has had since the\l"
	.string "ASHFALL.$"

OldQuarter_Text_BarterVanceWant:
	.string "VANCE: What I need is MYSTIC\n"
	.string "WATER. Bring me one and I'll make\l"
	.string "it worth your while.$"

OldQuarter_Text_BarterVanceFull:
	.string "VANCE: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> vigil (tools/ashen/gen_strays.py)
OldQuarter_EventScript_Mere::
	lock
	faceplayer
	setvar VAR_0x8004, 14
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_MereDone
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_MereIntro
OldQuarter_EventScript_MereLoop::
	special AshenVigilNextReward
	goto_if_eq VAR_RESULT, 6, OldQuarter_EventScript_MereCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, OldQuarter_EventScript_MereThank0
	goto_if_eq VAR_RESULT, 1, OldQuarter_EventScript_MereThank1
	goto_if_eq VAR_RESULT, 2, OldQuarter_EventScript_MereThank2
	goto_if_eq VAR_RESULT, 3, OldQuarter_EventScript_MereThank3
	goto_if_eq VAR_RESULT, 4, OldQuarter_EventScript_MereThank4
	goto_if_eq VAR_RESULT, 5, OldQuarter_EventScript_MereThank5
	end

OldQuarter_EventScript_MereThank0::
	msgbox OldQuarter_Text_MereThank0, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MereThank1::
	msgbox OldQuarter_Text_MereThank1, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MereThank2::
	msgbox OldQuarter_Text_MereThank2, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MereThank3::
	msgbox OldQuarter_Text_MereThank3, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MereThank4::
	msgbox OldQuarter_Text_MereThank4, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MereThank5::
	msgbox OldQuarter_Text_MereThank5, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_MerePay

OldQuarter_EventScript_MerePay::
	goto_if_eq VAR_0x8009, 1, OldQuarter_EventScript_MerePay1
	goto_if_eq VAR_0x8009, 2, OldQuarter_EventScript_MerePay2
	goto_if_eq VAR_0x8009, 3, OldQuarter_EventScript_MerePay3
	goto_if_eq VAR_0x8009, 4, OldQuarter_EventScript_MerePay4
	goto_if_eq VAR_0x8009, 5, OldQuarter_EventScript_MerePay5
	goto_if_eq VAR_0x8009, 6, OldQuarter_EventScript_MerePay6
	end

OldQuarter_EventScript_MerePay1::
	giveitem ITEM_REVIVE, 2
	goto OldQuarter_EventScript_MereLoop

OldQuarter_EventScript_MerePay2::
	giveitem ITEM_FULL_HEAL, 3
	goto OldQuarter_EventScript_MereLoop

OldQuarter_EventScript_MerePay3::
	giveitem ITEM_RARE_CANDY, 2
	goto OldQuarter_EventScript_MereLoop

OldQuarter_EventScript_MerePay4::
	giveitem ITEM_PP_UP
	goto OldQuarter_EventScript_MereLoop

OldQuarter_EventScript_MerePay5::
	giveitem ITEM_ABILITY_CAPSULE
	goto OldQuarter_EventScript_MereLoop

OldQuarter_EventScript_MerePay6::
	giveitem ITEM_SPELL_TAG
	goto OldQuarter_EventScript_MereFinal

OldQuarter_EventScript_MereIntro::
	msgbox OldQuarter_Text_MereIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilSet
	playfanfare MUS_OBTAIN_ITEM
	message OldQuarter_Text_MereGotCandles
	waitmessage
	waitfanfare
	msgbox OldQuarter_Text_MereIntro2, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereFinal::
	msgbox OldQuarter_Text_MereFinal, MSGBOX_DEFAULT
	giveitem ITEM_EVIOLITE
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_0x8004, 14
	special AshenVigilSet
	msgbox OldQuarter_Text_MereBye, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereCount::
	goto_if_eq VAR_0x8005, 6, OldQuarter_EventScript_MereFinal
	special AshenVigilFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldQuarter_Text_MereCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, OldQuarter_EventScript_MereHint0
	goto_if_eq VAR_0x8005, 1, OldQuarter_EventScript_MereHint1
	goto_if_eq VAR_0x8005, 2, OldQuarter_EventScript_MereHint2
	goto_if_eq VAR_0x8005, 3, OldQuarter_EventScript_MereHint3
	goto_if_eq VAR_0x8005, 4, OldQuarter_EventScript_MereHint4
	goto_if_eq VAR_0x8005, 5, OldQuarter_EventScript_MereHint5
	release
	end

OldQuarter_EventScript_MereHint0::
	msgbox OldQuarter_Text_MereHint0, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereHint1::
	msgbox OldQuarter_Text_MereHint1, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereHint2::
	msgbox OldQuarter_Text_MereHint2, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereHint3::
	msgbox OldQuarter_Text_MereHint3, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereHint4::
	msgbox OldQuarter_Text_MereHint4, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereHint5::
	msgbox OldQuarter_Text_MereHint5, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_MereDone::
	msgbox OldQuarter_Text_MereDone, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_MereIntro:
	.string "SEXTON MERE: I keep the candles.\n"
	.string "One for every name on the lists.\l"
	.string "Four hundred and twelve.\p"
	.string "But the lists only hold the\n"
	.string "people someone missed. Some died\l"
	.string "where nobody saw, and nobody\l"
	.string "wrote them down.\p"
	.string "Folk have set out holders at\n"
	.string "those places. Burnt things,\l"
	.string "pushed into the ash. There's\l"
	.string "never been a candle in them.\p"
	.string "Take these. Light one wherever\n"
	.string "you find an empty holder. I'm too\l"
	.string "old for the roads now.$"

OldQuarter_Text_MereGotCandles:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You received a bundle of vigil\n"
	.string "candles!$"

OldQuarter_Text_MereIntro2:
	.string "SEXTON MERE: Six places that I\n"
	.string "know of. Come and tell me when\l"
	.string "one of them is lit.$"

OldQuarter_Text_MereThank0:
	.string "SEXTON MERE: The farm well. His\n"
	.string "mother waited at the top of it\l"
	.string "for two days.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereThank1:
	.string "SEXTON MERE: The bus shelter. The\n"
	.string "03:30 came at 04:10. There was no\l"
	.string "one left to get on.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereThank2:
	.string "SEXTON MERE: The toll booth. He\n"
	.string "let them all through. Every one\l"
	.string "of those drivers lived.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereThank3:
	.string "SEXTON MERE: The sluice. The\n"
	.string "fires stopped at the canal that\l"
	.string "night. Now we know why.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereThank4:
	.string "SEXTON MERE: The chapel step. I\n"
	.string "was christened in that chapel.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereThank5:
	.string "SEXTON MERE: The great tree. Two\n"
	.string "little ones nobody counted. Now\l"
	.string "somebody has.\p"
	.string "SEXTON MERE: Thank you. Take\n"
	.string "this, for the walk.$"

OldQuarter_Text_MereCount:
	.string "SEXTON MERE: {STR_VAR_1} of the\n"
	.string "six places have a candle now.$"

OldQuarter_Text_MereHint0:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder on WITHERED WALK. Look for\l"
	.string "it.$"

OldQuarter_Text_MereHint1:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder in the GLASSFIELDS. Look\l"
	.string "for it.$"

OldQuarter_Text_MereHint2:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder on the OLD HIGHWAY. Look\l"
	.string "for it.$"

OldQuarter_Text_MereHint3:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder on FLOODGATE ROAD. Look\l"
	.string "for it.$"

OldQuarter_Text_MereHint4:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder on HOLLOW ROAD. Look for\l"
	.string "it.$"

OldQuarter_Text_MereHint5:
	.string "SEXTON MERE: There's an empty\n"
	.string "holder in HOLLOW WOOD. Look for\l"
	.string "it.$"

OldQuarter_Text_MereFinal:
	.string "SEXTON MERE: All six. Every place\n"
	.string "where someone was forgotten has a\l"
	.string "light in it tonight.\p"
	.string "My husband used to say a candle\n"
	.string "is a promise you can see. Here.\l"
	.string "He'd want this used.$"

OldQuarter_Text_MereBye:
	.string "SEXTON MERE: I'll add the six\n"
	.string "places to the evening prayers.\l"
	.string "You go on. You've done the hard\l"
	.string "part.$"

OldQuarter_Text_MereDone:
	.string "SEXTON MERE: Folk have started\n"
	.string "bringing their own candles to\l"
	.string "those places. The lights don't go\l"
	.string "out now.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

OldQuarter_EventScript_Boy_Burn2::
	msgbox OldQuarter_Text_BoyBurn2, MSGBOX_NPC
	end

OldQuarter_EventScript_Boy_Seal2::
	msgbox OldQuarter_Text_BoySeal2, MSGBOX_NPC
	end

OldQuarter_Text_BoyBurn2:
	.string "The COVENANT moved their soup\n"
	.string "kitchen north. The cathedral took\l"
	.string "over. The soup's worse. Don't\l"
	.string "tell OSRIC.$"

OldQuarter_Text_BoySeal2:
	.string "The city runs the soup kitchen\n"
	.string "now, with the Covenant's old\l"
	.string "pots. Same soup. More bread.$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 5
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
OldQuarter_OnTransitionSirenEnd::
	return

OldQuarter_EventScript_Siren::
	lock
	setvar VAR_0x8004, 5
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_SirenOn
	msgbox OldQuarter_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_SirenNoCable
	msgbox OldQuarter_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldQuarter_EventScript_SirenEnd
	setvar VAR_0x8004, 5
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_OLD_QUARTER
	addobject LOCALID_SIREN_OLD_QUARTER
	playse SE_PIN
	waitse
	msgbox OldQuarter_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_SirenNoCable::
	msgbox OldQuarter_Text_SirenNoCable, MSGBOX_DEFAULT
OldQuarter_EventScript_SirenEnd::
	release
	end

OldQuarter_EventScript_SirenOn::
	msgbox OldQuarter_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

OldQuarter_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

OldQuarter_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

OldQuarter_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

OldQuarter_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the churchyard. It's\l"
	.string "waiting.$"

@ <<< sirens

@ >>> glass (tools/ashen/gen_strays.py)
OldQuarter_EventScript_Odile::
	lock
	faceplayer
	setvar VAR_0x8004, 14
	special AshenGlassTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_OdileDone
OldQuarter_EventScript_OdileLoop::
	special AshenGlassNextReward
	goto_if_eq VAR_RESULT, 6, OldQuarter_EventScript_OdileCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, OldQuarter_EventScript_OdileThank0
	goto_if_eq VAR_RESULT, 1, OldQuarter_EventScript_OdileThank1
	goto_if_eq VAR_RESULT, 2, OldQuarter_EventScript_OdileThank2
	goto_if_eq VAR_RESULT, 3, OldQuarter_EventScript_OdileThank3
	goto_if_eq VAR_RESULT, 4, OldQuarter_EventScript_OdileThank4
	goto_if_eq VAR_RESULT, 5, OldQuarter_EventScript_OdileThank5
	end

OldQuarter_EventScript_OdileThank0::
	msgbox OldQuarter_Text_OdileThank0, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdileThank1::
	msgbox OldQuarter_Text_OdileThank1, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdileThank2::
	msgbox OldQuarter_Text_OdileThank2, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdileThank3::
	msgbox OldQuarter_Text_OdileThank3, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdileThank4::
	msgbox OldQuarter_Text_OdileThank4, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdileThank5::
	msgbox OldQuarter_Text_OdileThank5, MSGBOX_DEFAULT
	goto OldQuarter_EventScript_OdilePay

OldQuarter_EventScript_OdilePay::
	goto_if_eq VAR_0x8009, 1, OldQuarter_EventScript_OdilePay1
	goto_if_eq VAR_0x8009, 2, OldQuarter_EventScript_OdilePay2
	goto_if_eq VAR_0x8009, 3, OldQuarter_EventScript_OdilePay3
	goto_if_eq VAR_0x8009, 4, OldQuarter_EventScript_OdilePay4
	goto_if_eq VAR_0x8009, 5, OldQuarter_EventScript_OdilePay5
	goto_if_eq VAR_0x8009, 6, OldQuarter_EventScript_OdilePay6
	end

OldQuarter_EventScript_OdilePay1::
	giveitem ITEM_RARE_CANDY, 2
	goto OldQuarter_EventScript_OdileLoop

OldQuarter_EventScript_OdilePay2::
	giveitem ITEM_PP_UP
	goto OldQuarter_EventScript_OdileLoop

OldQuarter_EventScript_OdilePay3::
	giveitem ITEM_HEART_SCALE, 3
	goto OldQuarter_EventScript_OdileLoop

OldQuarter_EventScript_OdilePay4::
	giveitem ITEM_ABILITY_CAPSULE
	goto OldQuarter_EventScript_OdileLoop

OldQuarter_EventScript_OdilePay5::
	giveitem ITEM_STAR_PIECE, 2
	goto OldQuarter_EventScript_OdileLoop

OldQuarter_EventScript_OdilePay6::
	giveitem ITEM_BOTTLE_CAP
	goto OldQuarter_EventScript_OdileFinal

OldQuarter_EventScript_OdileFinal::
	msgbox OldQuarter_Text_OdileFinal, MSGBOX_DEFAULT
	givemon SPECIES_CARBINK, 35
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, OldQuarter_EventScript_OdileNoRoom
	setvar VAR_0x8004, 14
	special AshenGlassSet
	playfanfare MUS_OBTAIN_ITEM
	message OldQuarter_Text_OdileGotCarbink
	waitmessage
	waitfanfare
	msgbox OldQuarter_Text_OdileBye, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileNoRoom::
	msgbox OldQuarter_Text_OdileNoRoom, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileCount::
	goto_if_eq VAR_0x8005, 6, OldQuarter_EventScript_OdileFinal
	special AshenGlassFound
	goto_if_eq VAR_RESULT, 0, OldQuarter_EventScript_OdileIntro
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldQuarter_Text_OdileCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, OldQuarter_EventScript_OdileHint0
	goto_if_eq VAR_0x8005, 1, OldQuarter_EventScript_OdileHint1
	goto_if_eq VAR_0x8005, 2, OldQuarter_EventScript_OdileHint2
	goto_if_eq VAR_0x8005, 3, OldQuarter_EventScript_OdileHint3
	goto_if_eq VAR_0x8005, 4, OldQuarter_EventScript_OdileHint4
	goto_if_eq VAR_0x8005, 5, OldQuarter_EventScript_OdileHint5
	release
	end

OldQuarter_EventScript_OdileIntro::
	msgbox OldQuarter_Text_OdileIntro, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint0::
	msgbox OldQuarter_Text_OdileHint0, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint1::
	msgbox OldQuarter_Text_OdileHint1, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint2::
	msgbox OldQuarter_Text_OdileHint2, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint3::
	msgbox OldQuarter_Text_OdileHint3, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint4::
	msgbox OldQuarter_Text_OdileHint4, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileHint5::
	msgbox OldQuarter_Text_OdileHint5, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_OdileDone::
	msgbox OldQuarter_Text_OdileDone, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_OdileIntro:
	.string "ODILE: That window up there is\n"
	.string "boarded because it's empty. I\l"
	.string "kept the glass in it for thirty\l"
	.string "years.\p"
	.string "A month before the ASHFALL I took\n"
	.string "the six panels down to re-lead\l"
	.string "them. Too much work for one pair\l"
	.string "of hands, so I sent them out to\l"
	.string "the city's workshops.\p"
	.string "Then the fire. Nobody fetched\n"
	.string "anything back.\p"
	.string "The crates are stencilled\n"
	.string "CATHEDRAL. If you find one, bring\l"
	.string "me the panel. I'll pay what I\l"
	.string "can.$"

OldQuarter_Text_OdileThank0:
	.string "ODILE: THE ENGINE. The rail men\n"
	.string "paid for that one. They argued\l"
	.string "for a week about the colour of\l"
	.string "the smoke.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileThank1:
	.string "ODILE: THE SAND. Made with sand\n"
	.string "from the GLASSFIELDS, back when\l"
	.string "it was only sand.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileThank2:
	.string "ODILE: THE PRESS. The editor\n"
	.string "wanted his own face on it. I gave\l"
	.string "him a lantern instead.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileThank3:
	.string "ODILE: THE TIDE. Not a crack in\n"
	.string "it. The canal was always kind to\l"
	.string "glass.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileThank4:
	.string "ODILE: THE WOOD. That white bird\n"
	.string "is in the HOLLOW WOOD still, they\l"
	.string "say. I hope so.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileThank5:
	.string "ODILE: THE HEIGHTS. Halcyon paid\n"
	.string "for this one. I put it at the\l"
	.string "top, where the light comes in\l"
	.string "last.\p"
	.string "ODILE: Here. For the walk.$"

OldQuarter_Text_OdileCount:
	.string "ODILE: {STR_VAR_1} of the six\n"
	.string "panels are back on my bench.$"

OldQuarter_Text_OdileHint0:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop in RUSTLINE. It may\l"
	.string "still be there.$"

OldQuarter_Text_OdileHint1:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop out in the GLASSFIELDS.\l"
	.string "It may still be there.$"

OldQuarter_Text_OdileHint2:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop in LANTERNROW. It may\l"
	.string "still be there.$"

OldQuarter_Text_OdileHint3:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop on FLOODGATE ROAD. It\l"
	.string "may still be there.$"

OldQuarter_Text_OdileHint4:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop on HOLLOW ROAD. It may\l"
	.string "still be there.$"

OldQuarter_Text_OdileHint5:
	.string "ODILE: One of my crates went to a\n"
	.string "workshop on SPIRE ROAD. It may\l"
	.string "still be there.$"

OldQuarter_Text_OdileFinal:
	.string "ODILE: All six. I'll have the\n"
	.string "window up again by the next\l"
	.string "service. Come and see the light\l"
	.string "come through.\p"
	.string "One more thing. Down in the\n"
	.string "crypt, where the broken glass\l"
	.string "fell, something started to grow.\l"
	.string "A little stone that shines.\p"
	.string "It follows me about the bench. I\n"
	.string "think it would rather follow you.$"

OldQuarter_Text_OdileGotCarbink:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The CARBINK from the crypt joined\n"
	.string "you!$"

OldQuarter_Text_OdileBye:
	.string "ODILE: Keep it out of the rain.\n"
	.string "It sulks.$"

OldQuarter_Text_OdileNoRoom:
	.string "ODILE: You've no room for it.\n"
	.string "Make some, and come back.$"

OldQuarter_Text_OdileDone:
	.string "ODILE: At evensong the window\n"
	.string "throws colours all down the\l"
	.string "aisle. The acolytes stand in them\l"
	.string "on purpose.$"

@ <<< glass

@ >>> band (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionBand::
	setvar VAR_0x8004, 4
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
OldQuarter_OnTransitionBandEnd::
	return

OldQuarter_EventScript_Band4::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_Band4Ask
	msgbox OldQuarter_Text_Band4Before, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_Band4Ask::
	msgbox OldQuarter_Text_Band4Ask, MSGBOX_DEFAULT
	msgbox OldQuarter_Text_Band4Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenBandSet
	playse SE_PIN
	msgbox OldQuarter_Text_Band4Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_OLD_QUARTER
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

OldQuarter_Text_Band4Before:
	.string "EDDA: I play the clarinet at\n"
	.string "funerals now. Only funerals.\l"
	.string "There have been a great many.$"

OldQuarter_Text_Band4Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell EDDA that MAESTRO PIM in\n"
	.string "LANTERNROW is getting the CIVIC\l"
	.string "BAND back together.$"

OldQuarter_Text_Band4Join:
	.string "EDDA: A concert that isn't a\n"
	.string "funeral. I'd almost forgotten\l"
	.string "there was such a thing. Yes,\l"
	.string "dear. Yes.$"

OldQuarter_Text_Band4Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}EDDA went to dig out the\n"
	.string "CLARINET.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
OldQuarter_EventScript_ClockIvo::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 26, OldQuarter_EventScript_ClockIvoEarly
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoDone
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoIntro
	call OldQuarter_EventScript_ClockIvoPay0
	call OldQuarter_EventScript_ClockIvoPay1
	call OldQuarter_EventScript_ClockIvoPay2
	call OldQuarter_EventScript_ClockIvoPay3
	call OldQuarter_EventScript_ClockIvoPay4
	call OldQuarter_EventScript_ClockIvoPay5
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 6, OldQuarter_EventScript_ClockIvoAll
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldQuarter_Text_ClockIvoCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8006, 0, OldQuarter_EventScript_ClockIvoHint0
	goto_if_eq VAR_0x8006, 1, OldQuarter_EventScript_ClockIvoHint1
	goto_if_eq VAR_0x8006, 2, OldQuarter_EventScript_ClockIvoHint2
	goto_if_eq VAR_0x8006, 3, OldQuarter_EventScript_ClockIvoHint3
	goto_if_eq VAR_0x8006, 4, OldQuarter_EventScript_ClockIvoHint4
	goto_if_eq VAR_0x8006, 5, OldQuarter_EventScript_ClockIvoHint5
	release
	end

OldQuarter_EventScript_ClockIvoRet::
	return

OldQuarter_EventScript_ClockIvoPay0::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 8
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid0, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_CLAW
	return

OldQuarter_EventScript_ClockIvoHint0::
	msgbox OldQuarter_Text_ClockIvoHint0, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid0:
	.string "IVO: The harbour clock of\n"
	.string "SALTGATE is going? I can hear it\l"
	.string "from here, I swear. Take this,\l"
	.string "for your trouble.$"

OldQuarter_Text_ClockIvoHint0:
	.string "IVO: Still stopped: the harbour\n"
	.string "clock, on a wall near the clinic\l"
	.string "in SALTGATE.$"

OldQuarter_EventScript_ClockIvoPay1::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 9
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid1, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	return

OldQuarter_EventScript_ClockIvoHint1::
	msgbox OldQuarter_Text_ClockIvoHint1, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid1:
	.string "IVO: The yard clock of RUSTLINE\n"
	.string "is going? I can hear it from\l"
	.string "here, I swear. Take this, for\l"
	.string "your trouble.$"

OldQuarter_Text_ClockIvoHint1:
	.string "IVO: Still stopped: the yard\n"
	.string "clock, on a wall near the clinic\l"
	.string "in RUSTLINE.$"

OldQuarter_EventScript_ClockIvoPay2::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 10
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid2, MSGBOX_DEFAULT
	giveitem ITEM_PP_UP, 2
	return

OldQuarter_EventScript_ClockIvoHint2::
	msgbox OldQuarter_Text_ClockIvoHint2, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid2:
	.string "IVO: The foundry clock of THE\n"
	.string "KILN is going? I can hear it from\l"
	.string "here, I swear. Take this, for\l"
	.string "your trouble.$"

OldQuarter_Text_ClockIvoHint2:
	.string "IVO: Still stopped: the foundry\n"
	.string "clock, on a wall near the clinic\l"
	.string "in THE KILN.$"

OldQuarter_EventScript_ClockIvoPay3::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 11
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid3, MSGBOX_DEFAULT
	giveitem ITEM_METRONOME
	return

OldQuarter_EventScript_ClockIvoHint3::
	msgbox OldQuarter_Text_ClockIvoHint3, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid3:
	.string "IVO: The square clock of\n"
	.string "LANTERNROW is going? I can hear\l"
	.string "it from here, I swear. Take this,\l"
	.string "for your trouble.$"

OldQuarter_Text_ClockIvoHint3:
	.string "IVO: Still stopped: the square\n"
	.string "clock, on a wall near the clinic\l"
	.string "in LANTERNROW.$"

OldQuarter_EventScript_ClockIvoPay4::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 12
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid4, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	return

OldQuarter_EventScript_ClockIvoHint4::
	msgbox OldQuarter_Text_ClockIvoHint4, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid4:
	.string "IVO: The pumping-station clock of\n"
	.string "the BRINEWORKS is going? I can\l"
	.string "hear it from here, I swear. Take\l"
	.string "this, for your trouble.$"

OldQuarter_Text_ClockIvoHint4:
	.string "IVO: Still stopped: the\n"
	.string "pumping-station clock, on a wall\l"
	.string "near the clinic in the\l"
	.string "BRINEWORKS.$"

OldQuarter_EventScript_ClockIvoPay5::
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_ClockIvoRet
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 13
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoPaid5, MSGBOX_DEFAULT
	giveitem ITEM_BOTTLE_CAP
	return

OldQuarter_EventScript_ClockIvoHint5::
	msgbox OldQuarter_Text_ClockIvoHint5, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoPaid5:
	.string "IVO: The platform clock of the\n"
	.string "SKYWAY is going? I can hear it\l"
	.string "from here, I swear. Take this,\l"
	.string "for your trouble.$"

OldQuarter_Text_ClockIvoHint5:
	.string "IVO: Still stopped: the platform\n"
	.string "clock, on a wall near the clinic\l"
	.string "in the SKYWAY.$"

OldQuarter_EventScript_ClockIvoIntro::
	msgbox OldQuarter_Text_ClockIvoIntro, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoKey, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_ClockIvoAll::
	msgbox OldQuarter_Text_ClockIvoAll, MSGBOX_DEFAULT
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, OldQuarter_EventScript_ClockIvoNoRoom
	givemon SPECIES_KLINK, 35
	playfanfare MUS_OBTAIN_ITEM
	message OldQuarter_Text_ClockIvoGotKlink
	waitmessage
	waitfanfare
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 14
	special AshenBitSet
	msgbox OldQuarter_Text_ClockIvoAfter, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_ClockIvoNoRoom::
	msgbox OldQuarter_Text_ClockIvoNoRoom, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_ClockIvoDone::
	special AshenBufferClockTime
	msgbox OldQuarter_Text_ClockIvoDone, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_ClockIvoEarly::
	msgbox OldQuarter_Text_ClockIvoEarly, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_ClockIvoEarly:
	.string "IVO: Clockmaker. Was, anyway.\n"
	.string "Every clock in this city stopped\l"
	.string "at 3:12, and I've not had the\l"
	.string "heart to touch one since.$"

OldQuarter_Text_ClockIvoIntro:
	.string "IVO: Every public clock in\n"
	.string "CINDERHALL stopped at 3:12. The\l"
	.string "pulse came down the mains and\l"
	.string "froze the lot.\p"
	.string "Folk say leave them. A stopped\n"
	.string "clock's the one memorial nobody\l"
	.string "had to pay for.\p"
	.string "But you know what I think? The\n"
	.string "dead didn't stop. Time didn't.\l"
	.string "Only we did.\p"
	.string "Six town clocks, on the walls by\n"
	.string "the clinics: SALTGATE, RUSTLINE,\l"
	.string "THE KILN, LANTERNROW, the\l"
	.string "BRINEWORKS and the SKYWAY. Wind\l"
	.string "them for me?$"

OldQuarter_Text_ClockIvoKey:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} received IVO's winding\n"
	.string "key.\p"
	.string "IVO: Gentle with the springs.\n"
	.string "Eight years is a long sleep.$"

OldQuarter_Text_ClockIvoCount:
	.string "IVO: {STR_VAR_1} of six going. I\n"
	.string "listen at night. I think I can\l"
	.string "hear them.$"

OldQuarter_Text_ClockIvoAll:
	.string "IVO: All six! Every clock in the\n"
	.string "city telling the same time again.\l"
	.string "I never thought I'd hear it.\p"
	.string "Here. I built a home for this one\n"
	.string "out of the old cathedral clock\l"
	.string "case. It's been waiting for the\l"
	.string "right hands.$"

OldQuarter_Text_ClockIvoGotKlink:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} received KLINK!$"

OldQuarter_Text_ClockIvoNoRoom:
	.string "IVO: Your party's full. Make some\n"
	.string "room and come back, the little\l"
	.string "one isn't going anywhere.$"

OldQuarter_Text_ClockIvoAfter:
	.string "IVO: Look after it. It keeps\n"
	.string "better time than I do these days.$"

OldQuarter_Text_ClockIvoDone:
	.string "IVO: Hear that? {STR_VAR_1}, all\n"
	.string "over the city. Six clocks, one\l"
	.string "time.$"

@ <<< clocks

@ >>> ghost (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionGhost::
	setflag FLAG_TEMP_17
	goto_if_lt VAR_ASHEN_STORY, 26, OldQuarter_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_OnTransitionGhostEnd
	special AshenIsNightNow
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
OldQuarter_OnTransitionGhostEnd::
	return

OldQuarter_EventScript_Ghost::
	lock
	delay 20
	applymovement LOCALID_GHOST_OLD_QUARTER, Common_Movement_FacePlayer
	waitmovement 0
	msgbox OldQuarter_Text_Ghost, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_OLD_QUARTER, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_OLD_QUARTER
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 0
	special AshenBitSet
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldQuarter_Text_GhostGone, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_Ghost:
	.string "GIRL: ...You can see me? Nobody\n"
	.string "looks this way at night.\p"
	.string "Have you seen my name? It isn't\n"
	.string "on any of the graveyard stones. I\l"
	.string "looked at every one.$"

OldQuarter_Text_GhostGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She was there, and then she\n"
	.string "wasn't. Only the smell of lamp\l"
	.string "oil stays. ({STR_VAR_1} of 5)$"

OldQuarter_EventScript_GhostCordell::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 26, OldQuarter_EventScript_GhostCordellEarly
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldQuarter_EventScript_GhostCordellDone
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_EventScript_GhostCordellIntro
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	goto_if_eq VAR_RESULT, 5, OldQuarter_EventScript_GhostCordellAll
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldQuarter_Text_GhostCordellCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8006, 0, OldQuarter_EventScript_GhostCordellHint0
	goto_if_eq VAR_0x8006, 1, OldQuarter_EventScript_GhostCordellHint1
	goto_if_eq VAR_0x8006, 2, OldQuarter_EventScript_GhostCordellHint2
	goto_if_eq VAR_0x8006, 3, OldQuarter_EventScript_GhostCordellHint3
	goto_if_eq VAR_0x8006, 4, OldQuarter_EventScript_GhostCordellHint4
	release
	end

OldQuarter_EventScript_GhostCordellHint0::
	msgbox OldQuarter_Text_GhostCordellHint0, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellHint0:
	.string "CORDELL: Folk say she's been seen\n"
	.string "by the OLD QUARTER, outside the\l"
	.string "cathedral, after dark.$"

OldQuarter_EventScript_GhostCordellHint1::
	msgbox OldQuarter_Text_GhostCordellHint1, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellHint1:
	.string "CORDELL: Folk say she's been seen\n"
	.string "by the dead tree in HOLLOW WOOD,\l"
	.string "after dark.$"

OldQuarter_EventScript_GhostCordellHint2::
	msgbox OldQuarter_Text_GhostCordellHint2, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellHint2:
	.string "CORDELL: Folk say she's been seen\n"
	.string "by LANTERNROW, under the north\l"
	.string "cliff, after dark.$"

OldQuarter_EventScript_GhostCordellHint3::
	msgbox OldQuarter_Text_GhostCordellHint3, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellHint3:
	.string "CORDELL: Folk say she's been seen\n"
	.string "by the BRINEWORKS back streets,\l"
	.string "after dark.$"

OldQuarter_EventScript_GhostCordellHint4::
	msgbox OldQuarter_Text_GhostCordellHint4, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellHint4:
	.string "CORDELL: Folk say she's been seen\n"
	.string "by the OLD HIGHWAY, after dark.$"

OldQuarter_EventScript_GhostCordellIntro::
	msgbox OldQuarter_Text_GhostCordellIntro, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitSet
	release
	end

OldQuarter_EventScript_GhostCordellAll::
	msgbox OldQuarter_Text_GhostCordellAll, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_GhostCordellDone::
	msgbox OldQuarter_Text_GhostCordellDone, MSGBOX_DEFAULT
	release
	end

OldQuarter_EventScript_GhostCordellEarly::
	msgbox OldQuarter_Text_GhostCordellEarly, MSGBOX_DEFAULT
	release
	end

OldQuarter_Text_GhostCordellEarly:
	.string "CORDELL: Night watch at the\n"
	.string "graveyard gate. Somebody has to.$"

OldQuarter_Text_GhostCordellIntro:
	.string "CORDELL: You walk about at night,\n"
	.string "don't you? Then maybe you'll see\l"
	.string "her too.\p"
	.string "A girl. Grey coat, a little\n"
	.string "lantern. Nine or ten. Five nights\l"
	.string "now, five places.\p"
	.string "I go to her and she's gone. But\n"
	.string "she always says the same thing\l"
	.string "first: “Have you seen my name?”\p"
	.string "If you see her, listen. I'm too\n"
	.string "old to be chasing ghosts, and too\l"
	.string "old not to wonder.$"

OldQuarter_Text_GhostCordellCount:
	.string "CORDELL: You've seen her\n"
	.string "{STR_VAR_1} times? Then I'm not\l"
	.string "losing my mind. Good.$"

OldQuarter_Text_GhostCordellAll:
	.string "CORDELL: LIDA? The keeper's\n"
	.string "girl... I remember a little one\l"
	.string "with a lantern on the steps.\p"
	.string "Her name on the chapel wall,\n"
	.string "under the ossuary? Then go read\l"
	.string "it. Somebody should.$"

OldQuarter_Text_GhostCordellDone:
	.string "CORDELL: I chalked her name up in\n"
	.string "the gallery, after the four\l"
	.string "hundred and twelve. LIDA. Four\l"
	.string "hundred and thirteen.\p"
	.string "It's quiet at the gate now. I\n"
	.string "think she's resting.$"

@ <<< ghost

@ >>> hallsign (tools/ashen/gen_strays.py)
OldQuarter_EventScript_HallSign_OldQuarter_Hall::
	msgbox OldQuarter_Text_HallSign_OldQuarter_Hall, MSGBOX_SIGN
	end

OldQuarter_Text_HallSign_OldQuarter_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE VIGIL HOUSE - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Candles for the 412, and the\n"
	.string "people who keep them lit.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
OldQuarter_OnTransitionAshfall::
	setflag FLAG_TEMP_11
	special AshenAshfallDay
	goto_if_eq VAR_RESULT, FALSE, OldQuarter_OnTransitionAshfallEnd
	clearflag FLAG_TEMP_11
OldQuarter_OnTransitionAshfallEnd::
	return

OldQuarter_EventScript_Tf2BellringerAshfall::
	msgbox OldQuarter_Text_Tf2BellringerAshfall, MSGBOX_NPC
	end

OldQuarter_Text_Tf2BellringerAshfall:
	.string "BELL-RINGER: It's today. I'll\n"
	.string "ring them at 03:12 tonight, same\l"
	.string "as every year. Stand in the\l"
	.string "street with us, if you're up.$"

OldQuarter_EventScript_NunAshfall::
	msgbox OldQuarter_Text_NunAshfall, MSGBOX_NPC
	end

OldQuarter_Text_NunAshfall:
	.string "SISTER: Four hundred and twelve\n"
	.string "candles in the forecourt tonight,\l"
	.string "one for every name. Nobody has to\l"
	.string "say why they came.$"

@ <<< ashfall
