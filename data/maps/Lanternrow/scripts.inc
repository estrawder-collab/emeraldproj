@ Ashen Requiem: Lanternrow (Fallarbor layout). Lantern market at the end of the old highway; Vesper Lane's street.

Lanternrow_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_OnTransition
	.byte 0

@ The herald and Corin are already preaching in the square when you walk in, so they don't pop in at the trigger.
Lanternrow_OnTransition:
	call Lanternrow_OnTransitionAshfall
	call Lanternrow_OnTransitionGhost
	call Lanternrow_OnTransitionToy
	call Lanternrow_OnTransitionSiren
	call Lanternrow_OnTransitionGlass
	call_if_eq VAR_ASHEN_STORY, 15, Lanternrow_EventScript_ShowCorinScene
	end

Lanternrow_EventScript_ShowCorinScene::
	clearflag FLAG_HIDE_LANTERN_HERALD
	clearflag FLAG_HIDE_LANTERN_CORIN
	return

@ ---------------- arrival: Corin with the Covenant (story 15 -> 16) ----------------
Lanternrow_EventScript_CorinScene::
	lockall
	msgbox Lanternrow_Text_HeraldPreaches, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LANTERN_CORIN, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_LANTERN_CORIN, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Lanternrow_Text_CorinSeesYou, MSGBOX_DEFAULT
	closemessage
	goto_if_eq VAR_STARTER_MON, 0, Lanternrow_EventScript_BattleCorinTinkatuff
	trainerbattle_no_intro TRAINER_CORIN_LANTERN_LAMPENT, Lanternrow_Text_CorinDefeat
	goto Lanternrow_EventScript_AfterCorin
	end

Lanternrow_EventScript_BattleCorinTinkatuff::
	trainerbattle_no_intro TRAINER_CORIN_LANTERN_TINKATUFF, Lanternrow_Text_CorinDefeat
	goto Lanternrow_EventScript_AfterCorin
	end

Lanternrow_EventScript_AfterCorin::
	msgbox Lanternrow_Text_CorinAfter, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LANTERN_HERALD, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Lanternrow_Text_HeraldCallsCorin, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_LANTERN_CORIN
	removeobject LOCALID_LANTERN_HERALD
	setflag FLAG_HIDE_LANTERN_CORIN
	setflag FLAG_HIDE_LANTERN_HERALD
	setflag FLAG_HIDE_KILN_WREN
	clearflag FLAG_HIDE_LANTERN_WREN
	addobject LOCALID_LANTERN_WREN
	fadescreen FADE_FROM_BLACK
	msgbox Lanternrow_Text_WrenArrives, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ASHEN_STORY, 16
	releaseall
	end

@ ---------------- people ----------------
Lanternrow_EventScript_Wren::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 20, Lanternrow_EventScript_WrenAfterReading
	goto_if_ge VAR_ASHEN_STORY, 17, Lanternrow_EventScript_WrenGoToVesper
	msgbox Lanternrow_Text_WrenPress, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_WrenGoToVesper::
	msgbox Lanternrow_Text_WrenVesper, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_WrenAfterReading::
	msgbox Lanternrow_Text_WrenAfterReading, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_LanternSeller::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_LanternSellerAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_EventScript_LanternSeller_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_EventScript_LanternSeller_Seal  @ requiem
	msgbox Lanternrow_Text_LanternSeller, MSGBOX_NPC
	end

Lanternrow_EventScript_Trader::
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_EventScript_Trader_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_EventScript_Trader_Seal2  @ requiem2
	msgbox Lanternrow_Text_Trader, MSGBOX_NPC
	end

Lanternrow_EventScript_Gentleman::
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_EventScript_Gentleman_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_EventScript_Gentleman_Seal2  @ requiem2
	msgbox Lanternrow_Text_Gentleman, MSGBOX_NPC
	end

Lanternrow_EventScript_Preacher::
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_EventScript_Preacher_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_EventScript_Preacher_Seal  @ requiem
	msgbox Lanternrow_Text_Preacher, MSGBOX_NPC
	end

@ ---------------- signs ----------------
Lanternrow_EventScript_TownSign::
	msgbox Lanternrow_Text_TownSign, MSGBOX_SIGN
	end

Lanternrow_EventScript_GymSign::
	msgbox Lanternrow_Text_GymSign, MSGBOX_SIGN
	end

Lanternrow_EventScript_TutorSign::
	msgbox Lanternrow_Text_TutorSign, MSGBOX_SIGN
	end

@ ---------------- text ----------------
Lanternrow_Text_HeraldPreaches:
	.string "COVENANT HERALD: ...the KINDLING\n"
	.string "was only the first spark. When\l"
	.string "the last lantern burns out, the\l"
	.string "fire will make this city clean.\p"
	.string "HALCYON builds on ash and lies.\n"
	.string "We will build on nothing at all!$"

Lanternrow_Text_CorinSeesYou:
	.string "CORIN: ...Well, look who it is.\n"
	.string "The ferry kid.\p"
	.string "Still running errands across\n"
	.string "the city? For who this time?\p"
	.string "You know what these people say?\n"
	.string "That HALCYON blew the CORE.\p"
	.string "That everybody in charge knew,\n"
	.string "and nobody did anything.\p"
	.string "Prove me wrong. Prove anybody\n"
	.string "in this city is worth saving!$"

Lanternrow_Text_CorinDefeat:
	.string "CORIN: Tch... Still lucky.$"

Lanternrow_Text_CorinAfter:
	.string "CORIN: You think one badge at\n"
	.string "a time fixes anything?\p"
	.string "The COVENANT has a plan, at\n"
	.string "least. Burn it, start over.\p"
	.string "Some days I think they're right.$"

Lanternrow_Text_HeraldCallsCorin:
	.string "COVENANT HERALD: Come, brother.\n"
	.string "SISTER MAELIS is waiting.\p"
	.string "And you, traveler... We'll meet\n"
	.string "again, when the lanterns go out.$"

Lanternrow_Text_WrenArrives:
	.string "WREN: {PLAYER}! Was that CORIN?\n"
	.string "With the COVENANT?\p"
	.string "...Forget him. We've got the\n"
	.string "manifest. The LANTERN PRESS is\l"
	.string "the house down south.\p"
	.string "Let's get this thing printed.$"

Lanternrow_Text_WrenPress:
	.string "WREN: The LANTERN PRESS is the\n"
	.string "house at the south end of town.\l"
	.string "Go show them the manifest!$"

Lanternrow_Text_WrenVesper:
	.string "WREN: They won't print it without\n"
	.string "VESPER's say-so? What, is she the\l"
	.string "mayor or something?\p"
	.string "Her parlor is the big tent. Go!$"

Lanternrow_Text_WrenAfterReading:
	.string "WREN: You saw the CORE? Your\n"
	.string "mom was there, trying to stop\l"
	.string "it?\p"
	.string "...Then THEY KNEW is true.\n"
	.string "Somebody upstairs knew.\p"
	.string "The COVENANT's in the BRINEWORKS?\n"
	.string "That's... that's where I grew up.\p"
	.string "Take the west road. I'm right\n"
	.string "behind you.$"

Lanternrow_Text_LanternSeller:
	.string "Lanterns! Paper lanterns! Light\n"
	.string "one for someone you lost!\p"
	.string "Half the city buys one every\n"
	.string "year, on the night of the\l"
	.string "ASHFALL.$"

Lanternrow_Text_Trader:
	.string "Need something HALCYON won't\n"
	.string "sell you? Try the TUTOR's house.\p"
	.string "He knows moves your POKéMON\n"
	.string "forgot they ever learned.$"

Lanternrow_Text_Gentleman:
	.string "VESPER LANE keeps the peace on\n"
	.string "this street. Gangs, HALCYON,\l"
	.string "COVENANT. All of them listen.\p"
	.string "Nobody knows how she does it.\n"
	.string "She says the cards tell her.$"

Lanternrow_Text_Preacher:
	.string "COVENANT: Every lantern is a\n"
	.string "little fire. Do you see?\p"
	.string "Even here, the people already\n"
	.string "know the fire is the answer.$"

Lanternrow_Text_TownSign:
	.string "LANTERNROW\n"
	.string "“Light one for the lost.”$"

Lanternrow_Text_GymSign:
	.string "LANTERNROW POKéMON GYM\n"
	.string "VESPER LANE'S PARLOR\l"
	.string "“The cards never lie.”$"

Lanternrow_Text_TutorSign:
	.string "MOVES REMEMBERED\n"
	.string "No questions asked. Cash only.$"

@ ---------------- west road to the Brineworks (VAR_BRINE_ROAD_STATE 0 until Vesper's reading) ----------------
Lanternrow_EventScript_WestGate::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 20, Lanternrow_EventScript_WestGateOpen
	applymovement LOCALID_LANTERN_WEST_GUARD, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Lanternrow_Text_WestGateShut, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Lanternrow_Movement_StepBackRight
	waitmovement 0
	releaseall
	end

Lanternrow_EventScript_WestGateOpen::
	setvar VAR_BRINE_ROAD_STATE, 1
	releaseall
	end

Lanternrow_EventScript_WestGuard::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 20, Lanternrow_EventScript_WestGuardOpen
	msgbox Lanternrow_Text_WestGateShut, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_WestGuardOpen::
	msgbox Lanternrow_Text_WestGuardOpen, MSGBOX_DEFAULT
	release
	end

Lanternrow_Movement_StepBackRight:
	walk_right
	step_end

Lanternrow_Text_WestGateShut:
	.string "LANTERN-BEARER: Not tonight.\p"
	.string "West of here is the FLOODGATE\n"
	.string "ROAD, then the BRINEWORKS. The\l"
	.string "gangs there are at war.\p"
	.string "VESPER says nobody goes west\n"
	.string "until she says so.$"

Lanternrow_Text_WestGuardOpen:
	.string "LANTERN-BEARER: VESPER sent word.\n"
	.string "You can pass.\p"
	.string "Keep your head down in the\n"
	.string "BRINEWORKS. Two gangs, one water\l"
	.string "pipe, no patience.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

Lanternrow_EventScript_LanternSeller_Burn::
	msgbox Lanternrow_Text_LanternSellerBurn, MSGBOX_NPC
	end

Lanternrow_EventScript_LanternSeller_Seal::
	msgbox Lanternrow_Text_LanternSellerSeal, MSGBOX_NPC
	end

Lanternrow_Text_LanternSellerBurn:
	.string "LANTERN SELLER: Everyone wants\n"
	.string "lanterns since the burn. Lights\l"
	.string "for the dead, lights for the road\l"
	.string "north.$"

Lanternrow_Text_LanternSellerSeal:
	.string "LANTERN SELLER: Four hundred and\n"
	.string "twelve lanterns. We floated them\l"
	.string "down the canal the night they\l"
	.string "poured the seal.$"


Lanternrow_EventScript_Preacher_Burn::
	msgbox Lanternrow_Text_PreacherBurn, MSGBOX_NPC
	end

Lanternrow_EventScript_Preacher_Seal::
	msgbox Lanternrow_Text_PreacherSeal, MSGBOX_NPC
	end

Lanternrow_Text_PreacherBurn:
	.string "PREACHER: The fire came, as we\n"
	.string "said it would. Go north, child.\l"
	.string "See what grows from it.$"

Lanternrow_Text_PreacherSeal:
	.string "PREACHER: Sealed. Buried.\n"
	.string "Forgotten, they hope.\p"
	.string "...Sister MAELIS tells us to make\n"
	.string "our peace with it. I'm trying.$"

@ <<< requiem towns

@ >>> shuttle (tools/ashen/gen_shuttle.py)
Lanternrow_EventScript_ShuttleStop::
	setvar VAR_0x8008, 2
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> last post (tools/ashen/gen_letters.py)
Lanternrow_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, Lanternrow_EventScript_LetterPlain
	setvar VAR_0x8004, 0
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_LetterAfter
	msgbox Lanternrow_Text_LetterHand, MSGBOX_DEFAULT
	msgbox Lanternrow_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_RARE_CANDY
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

Lanternrow_EventScript_LetterPlain::
	msgbox Lanternrow_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_LetterAfter::
	msgbox Lanternrow_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To MRS.\n"
	.string "ODELL, LANTERNROW. From her son\l"
	.string "TOMAS, CORE maintenance.$"

Lanternrow_Text_LetterRead:
	.string "ODELL: Tomas... that's his\n"
	.string "writing. “Home Thursday, Ma. They\l"
	.string "have us on doubles till the vents\l"
	.string "are fixed. Save me some pie.”\p"
	.string "He never came home that Thursday.\n"
	.string "Eight years I've been saving him\l"
	.string "pie.$"

Lanternrow_Text_LetterAfter:
	.string "ODELL: I'm framing it. Above the\n"
	.string "stove, where he'd have seen it.$"

Lanternrow_Text_LetterPlain:
	.string "MRS. ODELL: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> jobs (tools/ashen/gen_jobs.py)
Lanternrow_EventScript_Dispatcher::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 17, Lanternrow_EventScript_DispatcherClosed
	goto_if_set FLAG_DAILY_ASHEN_JOB, Lanternrow_EventScript_DispatcherDoneToday
	special AshenJobToday
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_DispatcherJob0
	goto_if_eq VAR_RESULT, 1, Lanternrow_EventScript_DispatcherJob1
	goto_if_eq VAR_RESULT, 2, Lanternrow_EventScript_DispatcherJob2
	goto_if_eq VAR_RESULT, 3, Lanternrow_EventScript_DispatcherJob3
	goto_if_eq VAR_RESULT, 4, Lanternrow_EventScript_DispatcherJob4
	goto_if_eq VAR_RESULT, 5, Lanternrow_EventScript_DispatcherJob5
	goto_if_eq VAR_RESULT, 6, Lanternrow_EventScript_DispatcherJob6
	goto_if_eq VAR_RESULT, 7, Lanternrow_EventScript_DispatcherJob7
	release
	end

Lanternrow_EventScript_DispatcherJob0::
	msgbox Lanternrow_Text_DispatcherJob0, MSGBOX_DEFAULT
	checkitem ITEM_BURN_HEAL, 2
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed0
	msgbox Lanternrow_Text_DispatcherHandOver, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_DispatcherLater
	removeitem ITEM_BURN_HEAL, 2
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_RARE_CANDY
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed0::
	msgbox Lanternrow_Text_DispatcherNeed0, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob1::
	msgbox Lanternrow_Text_DispatcherJob1, MSGBOX_DEFAULT
	checkitem ITEM_POTION, 3
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed1
	msgbox Lanternrow_Text_DispatcherHandOver, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_DispatcherLater
	removeitem ITEM_POTION, 3
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_NUGGET
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed1::
	msgbox Lanternrow_Text_DispatcherNeed1, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob2::
	msgbox Lanternrow_Text_DispatcherJob2, MSGBOX_DEFAULT
	checkitem ITEM_REPEL, 2
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed2
	msgbox Lanternrow_Text_DispatcherHandOver, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_DispatcherLater
	removeitem ITEM_REPEL, 2
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_PP_UP
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed2::
	msgbox Lanternrow_Text_DispatcherNeed2, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob3::
	msgbox Lanternrow_Text_DispatcherJob3, MSGBOX_DEFAULT
	setvar VAR_0x8004, TYPE_FIRE
	special AshenPartyHasType
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed3
	msgbox Lanternrow_Text_DispatcherShowed, MSGBOX_DEFAULT
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_GLOWING_ASH_CANDY
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed3::
	msgbox Lanternrow_Text_DispatcherNeed3, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob4::
	msgbox Lanternrow_Text_DispatcherJob4, MSGBOX_DEFAULT
	setvar VAR_0x8004, TYPE_WATER
	special AshenPartyHasType
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed4
	msgbox Lanternrow_Text_DispatcherShowed, MSGBOX_DEFAULT
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_RARE_CANDY
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed4::
	msgbox Lanternrow_Text_DispatcherNeed4, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob5::
	msgbox Lanternrow_Text_DispatcherJob5, MSGBOX_DEFAULT
	checkitem ITEM_ANTIDOTE, 2
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed5
	msgbox Lanternrow_Text_DispatcherHandOver, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_DispatcherLater
	removeitem ITEM_ANTIDOTE, 2
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_NUGGET
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed5::
	msgbox Lanternrow_Text_DispatcherNeed5, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob6::
	msgbox Lanternrow_Text_DispatcherJob6, MSGBOX_DEFAULT
	setvar VAR_0x8004, TYPE_FLYING
	special AshenPartyHasType
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed6
	msgbox Lanternrow_Text_DispatcherShowed, MSGBOX_DEFAULT
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_PP_UP
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed6::
	msgbox Lanternrow_Text_DispatcherNeed6, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherJob7::
	msgbox Lanternrow_Text_DispatcherJob7, MSGBOX_DEFAULT
	checkitem ITEM_POKE_BALL, 3
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_DispatcherNeed7
	msgbox Lanternrow_Text_DispatcherHandOver, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_DispatcherLater
	removeitem ITEM_POKE_BALL, 3
	setflag FLAG_DAILY_ASHEN_JOB
	msgbox Lanternrow_Text_DispatcherPaid, MSGBOX_DEFAULT
	addmoney 1000
	playse SE_SHOP
	giveitem ITEM_RARE_CANDY
	msgbox Lanternrow_Text_DispatcherTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherNeed7::
	msgbox Lanternrow_Text_DispatcherNeed7, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherLater::
	msgbox Lanternrow_Text_DispatcherLater, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherClosed::
	msgbox Lanternrow_Text_DispatcherClosed, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_DispatcherDoneToday::
	msgbox Lanternrow_Text_DispatcherDoneToday, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_DispatcherJob0:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "The BRINEWORKS clinic is out of\n"
	.string "BURN HEAL again. Bring me two and\l"
	.string "I'll send them down.$"

Lanternrow_Text_DispatcherNeed0:
	.string "JUNE: Come back with two BURN\n"
	.string "HEALS. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherJob1:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "The field medic at the SPILLWAY\n"
	.string "camp wants POTIONS. Three will\l"
	.string "do.$"

Lanternrow_Text_DispatcherNeed1:
	.string "JUNE: Come back with three\n"
	.string "POTIONS. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherJob2:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "Soil testers going into the\n"
	.string "GLASSFIELDS need REPELS. Two,\l"
	.string "please.$"

Lanternrow_Text_DispatcherNeed2:
	.string "JUNE: Come back with two REPELS.\n"
	.string "The job's open till midnight.$"

Lanternrow_Text_DispatcherJob3:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "THE KILN wants a FIRE-type\n"
	.string "POKéMON to relight a cold\l"
	.string "furnace. Show me one and I'll\l"
	.string "vouch for you.$"

Lanternrow_Text_DispatcherNeed3:
	.string "JUNE: Come back with a FIRE-type\n"
	.string "POKéMON. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherJob4:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "The PURIFICATION TOWER needs a\n"
	.string "WATER-type POKéMON to test a\l"
	.string "pump. Show me one.$"

Lanternrow_Text_DispatcherNeed4:
	.string "JUNE: Come back with a WATER-type\n"
	.string "POKéMON. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherJob5:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "MIREWOOD runoff got into a well\n"
	.string "in HOLLOW ROAD. Two ANTIDOTES for\l"
	.string "the family.$"

Lanternrow_Text_DispatcherNeed5:
	.string "JUNE: Come back with two\n"
	.string "ANTIDOTES. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherJob6:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "We're short a courier. Show me a\n"
	.string "FLYING-type POKéMON and the PRESS\l"
	.string "will sign it up.$"

Lanternrow_Text_DispatcherNeed6:
	.string "JUNE: Come back with a\n"
	.string "FLYING-type POKéMON. The job's\l"
	.string "open till midnight.$"

Lanternrow_Text_DispatcherJob7:
	.string "JUNE: Today's job for the PRESS:\p"
	.string "BRIGID's shelter in SALTGATE\n"
	.string "needs POKé BALLS for the strays.\l"
	.string "Three, if you can spare them.$"

Lanternrow_Text_DispatcherNeed7:
	.string "JUNE: Come back with three POKé\n"
	.string "BALLS. The job's open till\l"
	.string "midnight.$"

Lanternrow_Text_DispatcherHandOver:
	.string "JUNE: You've got them. Hand them\n"
	.string "over?$"

Lanternrow_Text_DispatcherShowed:
	.string "JUNE: That'll do nicely. I'll\n"
	.string "write you up as the volunteer.$"

Lanternrow_Text_DispatcherPaid:
	.string "JUNE: Job done. The PRESS pays\n"
	.string "what it can.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got ¥1000 for the job.$"

Lanternrow_Text_DispatcherTomorrow:
	.string "JUNE: New board goes up tomorrow.$"

Lanternrow_Text_DispatcherLater:
	.string "JUNE: Suit yourself. The job's\n"
	.string "open till midnight.$"

Lanternrow_Text_DispatcherClosed:
	.string "JUNE: The PRESS isn't taking on\n"
	.string "help. Not till we know who we can\l"
	.string "trust.$"

Lanternrow_Text_DispatcherDoneToday:
	.string "JUNE: That's today's job done.\n"
	.string "Come back tomorrow, there's\l"
	.string "always something.$"

@ <<< jobs

@ >>> photos (tools/ashen/gen_strays.py)
Lanternrow_EventScript_Ines::
	lock
	faceplayer
	call Lanternrow_EventScript_InesSafari
	setvar VAR_0x8004, 14
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_InesDone
Lanternrow_EventScript_InesLoop::
	special AshenPhotoNextReward
	goto_if_eq VAR_RESULT, 6, Lanternrow_EventScript_InesCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_InesThank0
	goto_if_eq VAR_RESULT, 1, Lanternrow_EventScript_InesThank1
	goto_if_eq VAR_RESULT, 2, Lanternrow_EventScript_InesThank2
	goto_if_eq VAR_RESULT, 3, Lanternrow_EventScript_InesThank3
	goto_if_eq VAR_RESULT, 4, Lanternrow_EventScript_InesThank4
	goto_if_eq VAR_RESULT, 5, Lanternrow_EventScript_InesThank5
	end

Lanternrow_EventScript_InesThank0::
	msgbox Lanternrow_Text_InesThank0, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesThank1::
	msgbox Lanternrow_Text_InesThank1, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesThank2::
	msgbox Lanternrow_Text_InesThank2, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesThank3::
	msgbox Lanternrow_Text_InesThank3, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesThank4::
	msgbox Lanternrow_Text_InesThank4, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesThank5::
	msgbox Lanternrow_Text_InesThank5, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_InesPay

Lanternrow_EventScript_InesPay::
	goto_if_eq VAR_0x8009, 1, Lanternrow_EventScript_InesPay1
	goto_if_eq VAR_0x8009, 2, Lanternrow_EventScript_InesPay2
	goto_if_eq VAR_0x8009, 3, Lanternrow_EventScript_InesPay3
	goto_if_eq VAR_0x8009, 4, Lanternrow_EventScript_InesPay4
	goto_if_eq VAR_0x8009, 5, Lanternrow_EventScript_InesPay5
	goto_if_eq VAR_0x8009, 6, Lanternrow_EventScript_InesPay6
	end

Lanternrow_EventScript_InesPay1::
	giveitem ITEM_NUGGET
	goto Lanternrow_EventScript_InesLoop

Lanternrow_EventScript_InesPay2::
	giveitem ITEM_PP_UP, 2
	goto Lanternrow_EventScript_InesLoop

Lanternrow_EventScript_InesPay3::
	giveitem ITEM_RARE_CANDY, 3
	goto Lanternrow_EventScript_InesLoop

Lanternrow_EventScript_InesPay4::
	giveitem ITEM_ABILITY_CAPSULE
	goto Lanternrow_EventScript_InesLoop

Lanternrow_EventScript_InesPay5::
	giveitem ITEM_BIG_NUGGET
	goto Lanternrow_EventScript_InesLoop

Lanternrow_EventScript_InesPay6::
	giveitem ITEM_BOTTLE_CAP
	goto Lanternrow_EventScript_InesFinal

Lanternrow_EventScript_InesFinal::
	msgbox Lanternrow_Text_InesFinal, MSGBOX_DEFAULT
	givemon SPECIES_SMEARGLE, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Lanternrow_EventScript_InesNoRoom
	setvar VAR_0x8004, 14
	special AshenPhotoSet
	playfanfare MUS_OBTAIN_ITEM
	message Lanternrow_Text_InesGotSmeargle
	waitmessage
	waitfanfare
	msgbox Lanternrow_Text_InesBye, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesNoRoom::
	msgbox Lanternrow_Text_InesNoRoom, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesCount::
	goto_if_eq VAR_0x8005, 6, Lanternrow_EventScript_InesFinal
	special AshenPhotoFound
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_InesIntro
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Lanternrow_Text_InesCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, Lanternrow_EventScript_InesHint0
	goto_if_eq VAR_0x8005, 1, Lanternrow_EventScript_InesHint1
	goto_if_eq VAR_0x8005, 2, Lanternrow_EventScript_InesHint2
	goto_if_eq VAR_0x8005, 3, Lanternrow_EventScript_InesHint3
	goto_if_eq VAR_0x8005, 4, Lanternrow_EventScript_InesHint4
	goto_if_eq VAR_0x8005, 5, Lanternrow_EventScript_InesHint5
	release
	end

Lanternrow_EventScript_InesIntro::
	msgbox Lanternrow_Text_InesIntro, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint0::
	msgbox Lanternrow_Text_InesHint0, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint1::
	msgbox Lanternrow_Text_InesHint1, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint2::
	msgbox Lanternrow_Text_InesHint2, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint3::
	msgbox Lanternrow_Text_InesHint3, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint4::
	msgbox Lanternrow_Text_InesHint4, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesHint5::
	msgbox Lanternrow_Text_InesHint5, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesDone::
	msgbox Lanternrow_Text_InesDone, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_InesIntro:
	.string "INES: I ran the PRESS photo desk.\n"
	.string "Before.\p"
	.string "The week of the ASHFALL I printed\n"
	.string "a whole year of CINDERHALL for a\l"
	.string "special edition. Weddings,\l"
	.string "markets, the fair, the trains.\p"
	.string "The prints went out on the\n"
	.string "evacuation buses in courier\l"
	.string "satchels. The buses dumped their\l"
	.string "loads to fit more people.\p"
	.string "I don't blame them. But the\n"
	.string "satchels are still out there\l"
	.string "somewhere, in the burn zone.\p"
	.string "If you find one, bring me the\n"
	.string "print. I want people to remember\l"
	.string "the city had a face.$"

Lanternrow_Text_InesThank0:
	.string "INES: The high line, six in the\n"
	.string "morning. My husband's on that\l"
	.string "train, fourth window. He always\l"
	.string "waved.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesThank1:
	.string "INES: The Bloom Fair! FERN judged\n"
	.string "the roses that year. She gave\l"
	.string "everyone first prize.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesThank2:
	.string "INES: KILN ROW. Look at them\n"
	.string "laughing. BRAM's the tall one\l"
	.string "with the flask. He'll deny it.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesThank3:
	.string "INES: The north road on a Friday.\n"
	.string "That bus was full of kids going\l"
	.string "to camp. They got back on Sunday.\l"
	.string "They were lucky.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesThank4:
	.string "INES: The sea wall. You could see\n"
	.string "the bottom then. The twins are in\l"
	.string "this one, I think. Somewhere in\l"
	.string "the splash.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesThank5:
	.string "INES: New Year on the SKYWAY.\n"
	.string "Everyone said it was going to be\l"
	.string "a good year.\p"
	.string "INES: Thank you. Take this. It's\n"
	.string "not much against what this is\l"
	.string "worth to me.$"

Lanternrow_Text_InesCount:
	.string "INES: {STR_VAR_1} of the six\n"
	.string "prints are back on my desk.$"

Lanternrow_Text_InesHint0:
	.string "INES: One of the buses went on\n"
	.string "the OLD RAIL BRIDGE. There may be\l"
	.string "a satchel there.$"

Lanternrow_Text_InesHint1:
	.string "INES: One of the buses went in\n"
	.string "GARDENSHADE. There may be a\l"
	.string "satchel there.$"

Lanternrow_Text_InesHint2:
	.string "INES: One of the buses went in\n"
	.string "THE KILN. There may be a satchel\l"
	.string "there.$"

Lanternrow_Text_InesHint3:
	.string "INES: One of the buses went on\n"
	.string "the OLD HIGHWAY. There may be a\l"
	.string "satchel there.$"

Lanternrow_Text_InesHint4:
	.string "INES: One of the buses went in\n"
	.string "the BRINEWORKS. There may be a\l"
	.string "satchel there.$"

Lanternrow_Text_InesHint5:
	.string "INES: One of the buses went on\n"
	.string "the SKYWAY. There may be a\l"
	.string "satchel there.$"

Lanternrow_Text_InesFinal:
	.string "INES: That's all six. I'm going\n"
	.string "to hang them in the PRESS window.\l"
	.string "One word above them: BEFORE.\p"
	.string "So people walking past remember\n"
	.string "what we're building back to.\p"
	.string "My SMEARGLE kept my darkroom\n"
	.string "company for twenty years. It\l"
	.string "wants to paint the new city. I\l"
	.string "think it should go with you.$"

Lanternrow_Text_InesGotSmeargle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}INES's SMEARGLE joined you!$"

Lanternrow_Text_InesBye:
	.string "INES: Show it everything. Even\n"
	.string "the ugly parts. Especially those.$"

Lanternrow_Text_InesNoRoom:
	.string "INES: You've no room for my\n"
	.string "SMEARGLE. Make some, and come\l"
	.string "back.$"

Lanternrow_Text_InesDone:
	.string "INES: People stop at the window\n"
	.string "every day. Some of them cry. Most\l"
	.string "of them point and say, “That was\l"
	.string "my street.”$"

@ <<< photos

@ >>> toys (tools/ashen/gen_strays.py)
Lanternrow_OnTransitionToy::
	setvar VAR_0x8004, 2
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
Lanternrow_OnTransitionToyEnd::
	return

Lanternrow_EventScript_Toy::
	lock
	msgbox Lanternrow_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_LANTERNROW
	msgbox Lanternrow_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A SWABLU doll, half buried. Its\n"
	.string "cotton wings are grey with ash.\l"
	.string "Somebody sewed a little heart on\l"
	.string "its chest.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“AMARA. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

Lanternrow_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck AMARA's SWABLU doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> barter (tools/ashen/gen_strays.py)
Lanternrow_EventScript_BarterSorel::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 3, Lanternrow_EventScript_BarterSorelDone
	goto_if_lt VAR_ASHEN_BARTER, 3, Lanternrow_EventScript_BarterSorelWaiting
	checkitem ITEM_CHARCOAL
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_BarterSorelWant
	msgbox Lanternrow_Text_BarterSorelPitch, MSGBOX_DEFAULT
	removeitem ITEM_CHARCOAL
	giveitem ITEM_SILK_SCARF
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_BarterSorelFull
	setvar VAR_ASHEN_BARTER, 4
	msgbox Lanternrow_Text_BarterSorelThanks, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_BarterSorelDone::
	msgbox Lanternrow_Text_BarterSorelDone, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_BarterSorelWaiting::
	msgbox Lanternrow_Text_BarterSorelWaiting, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_BarterSorelWant::
	msgbox Lanternrow_Text_BarterSorelWant, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_BarterSorelFull::
	setvar VAR_ASHEN_BARTER, 3
	msgbox Lanternrow_Text_BarterSorelFull, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_BarterSorelPitch:
	.string "SOREL: The PRESS runs on my ink\n"
	.string "and my ink runs on soot. Good\l"
	.string "soot. Not ash. Ash makes grey\l"
	.string "ink.\p"
	.string "CHARCOAL? From the KILN? That's\n"
	.string "black for a month of editions.\l"
	.string "Take this SILK SCARF, it's the\l"
	.string "old typesetting cloth.$"

Lanternrow_Text_BarterSorelThanks:
	.string "SOREL: Tomorrow's front page will\n"
	.string "be the blackest thing in\l"
	.string "CINDERHALL.$"

Lanternrow_Text_BarterSorelDone:
	.string "SOREL: Read the PRESS lately? You\n"
	.string "can read it from across the\l"
	.string "street now. My ink.$"

Lanternrow_Text_BarterSorelWaiting:
	.string "SOREL: Trade? I don't need much.\n"
	.string "But what I need, nobody in\l"
	.string "LANTERNROW has had since the\l"
	.string "ASHFALL.$"

Lanternrow_Text_BarterSorelWant:
	.string "SOREL: What I need is CHARCOAL.\n"
	.string "Bring me one and I'll make it\l"
	.string "worth your while.$"

Lanternrow_Text_BarterSorelFull:
	.string "SOREL: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> radio (tools/ashen/gen_strays.py)
Lanternrow_EventScript_RadioWyn::
	lock
	faceplayer
	setvar VAR_0x8004, 9
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_RadioWynDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_RadioWynIdle
	msgbox Lanternrow_Text_RadioWynPitch, MSGBOX_DEFAULT
	setvar VAR_0x8004, TYPE_ELECTRIC
	special AshenPartyHasType
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_RadioWynWant
	playfanfare MUS_OBTAIN_ITEM
	msgbox Lanternrow_Text_RadioWynGot, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_0x8004, 9
	special AshenReturnSet
	msgbox Lanternrow_Text_RadioWynAfter, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_RadioWynDone::
	msgbox Lanternrow_Text_RadioWynDone, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_RadioWynIdle::
	msgbox Lanternrow_Text_RadioWynIdle, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_RadioWynWant::
	msgbox Lanternrow_Text_RadioWynWant, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_RadioWynPitch:
	.string "WYN: I've got a dial, glass face\n"
	.string "and all. But I want something\l"
	.string "first. Show me an ELECTRIC\l"
	.string "POKéMON. I haven't seen a spark\l"
	.string "that wasn't a fire in eight\l"
	.string "years.$"

Lanternrow_Text_RadioWynAfter:
	.string "WYN: Tell CROFT I want to hear\n"
	.string "LANTERN 88 again before I die. No\l"
	.string "pressure.$"

Lanternrow_Text_RadioWynDone:
	.string "WYN: CROFT's set working yet? The\n"
	.string "PRESS needs every ear it can get.$"

Lanternrow_Text_RadioWynIdle:
	.string "WYN: I fix things. Clocks, lamps.\n"
	.string "Not much left that's worth\l"
	.string "fixing.$"

Lanternrow_Text_RadioWynWant:
	.string "WYN: No ELECTRIC POKéMON with\n"
	.string "you? Then no dial. Bring one by.\l"
	.string "I just want to look.$"

Lanternrow_Text_RadioWynGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}WYN watches your POKéMON spark\n"
	.string "for a long moment.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got the DIAL for CROFT's\n"
	.string "radio!$"

@ <<< radio

@ >>> stakes (tools/ashen/gen_strays.py)
Lanternrow_EventScript_StakeRaine::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 17, Lanternrow_EventScript_StakeRaineEarly
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_StakeRaineIntro
	goto_if_eq VAR_RESULT, 7, Lanternrow_EventScript_StakeRainePay
	goto_if_ge VAR_RESULT, 8, Lanternrow_EventScript_StakeRaineDone
	goto_if_eq VAR_RESULT, 1, Lanternrow_EventScript_StakeRaineHint1
	goto_if_eq VAR_RESULT, 2, Lanternrow_EventScript_StakeRaineHint2
	goto_if_eq VAR_RESULT, 3, Lanternrow_EventScript_StakeRaineHint3
	goto_if_eq VAR_RESULT, 4, Lanternrow_EventScript_StakeRaineHint4
	goto_if_eq VAR_RESULT, 5, Lanternrow_EventScript_StakeRaineHint5
	goto_if_eq VAR_RESULT, 6, Lanternrow_EventScript_StakeRaineHint6
	release
	end

Lanternrow_EventScript_StakeRaineEarly::
	msgbox Lanternrow_Text_StakeRaineEarly, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineIntro::
	msgbox Lanternrow_Text_StakeRaineIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenStakeSet
	msgbox Lanternrow_Text_StakeRaineHint1, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint1::
	msgbox Lanternrow_Text_StakeRaineHint1, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint2::
	msgbox Lanternrow_Text_StakeRaineHint2, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint3::
	msgbox Lanternrow_Text_StakeRaineHint3, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint4::
	msgbox Lanternrow_Text_StakeRaineHint4, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint5::
	msgbox Lanternrow_Text_StakeRaineHint5, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineHint6::
	msgbox Lanternrow_Text_StakeRaineHint6, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRainePay::
	msgbox Lanternrow_Text_StakeRainePay, MSGBOX_DEFAULT
	giveitem ITEM_PP_MAX
	giveitem ITEM_BOTTLE_CAP, 2
	giveitem ITEM_ABILITY_CAPSULE
	setvar VAR_0x8004, 8
	special AshenStakeSet
	msgbox Lanternrow_Text_StakeRainePaid, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_StakeRaineDone::
	msgbox Lanternrow_Text_StakeRaineDone, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_StakeRaineEarly:
	.string "RAINE: I used to measure things\n"
	.string "for HALCYON. Now I mostly measure\l"
	.string "how long it's been since I slept.$"

Lanternrow_Text_StakeRaineIntro:
	.string "RAINE: You work with the PRESS?\n"
	.string "Then hear this. I was on\l"
	.string "HALCYON's Renewal survey. Six\l"
	.string "stakes around the road, each one\l"
	.string "tagged with what we measured.\p"
	.string "HALCYON filed all six as SAFE. I\n"
	.string "want the real tags. But my old\l"
	.string "crew were careful: each stake\l"
	.string "only tells you where the next one\l"
	.string "is. Read them in order.$"

Lanternrow_Text_StakeRaineHint1:
	.string "RAINE: The first stake: “Where\n"
	.string "the OLD HIGHWAY runs out of road,\l"
	.string "as far east as it goes.”$"

Lanternrow_Text_StakeRaineHint2:
	.string "RAINE: The second stake: “Where\n"
	.string "the old pier pokes out into the\l"
	.string "FLOODGATE ROAD canal.”$"

Lanternrow_Text_StakeRaineHint3:
	.string "RAINE: The third stake: “At the\n"
	.string "foot of the tower that was meant\l"
	.string "to clean the BRINEWORKS water.”$"

Lanternrow_Text_StakeRaineHint4:
	.string "RAINE: The fourth stake: “On the\n"
	.string "shore of the lake on HOLLOW ROAD\l"
	.string "where nothing lives any more.”$"

Lanternrow_Text_StakeRaineHint5:
	.string "RAINE: The fifth stake: “Under\n"
	.string "the first pylon on PYLON WALK,\l"
	.string "where the power line starts.”$"

Lanternrow_Text_StakeRaineHint6:
	.string "RAINE: The sixth stake: “Beside\n"
	.string "the pond on SPIRE ROAD where\l"
	.string "pilgrims stop to wash.”$"

Lanternrow_Text_StakeRainePay:
	.string "RAINE: All six. 4.1 mSv/h, 2.7\n"
	.string "mSv/h, 3.3 mSv/h, 1.9 mSv/h, 2.2\l"
	.string "mSv/h, 1.4 mSv/h.\p"
	.string "Every one of them over the limit.\n"
	.string "Every one of them filed SAFE. The\l"
	.string "PRESS gets this tonight. Take\l"
	.string "these. I don't need HALCYON's pay\l"
	.string "any more.$"

Lanternrow_Text_StakeRainePaid:
	.string "RAINE: If anyone ever asks you\n"
	.string "who measured the city, tell them:\l"
	.string "people who stayed.$"

Lanternrow_Text_StakeRaineDone:
	.string "RAINE: The PRESS ran the numbers\n"
	.string "on the front page. HALCYON hasn't\l"
	.string "said a word. That says plenty.$"

@ <<< stakes

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Lanternrow_EventScript_Trader_Burn2::
	msgbox Lanternrow_Text_TraderBurn2, MSGBOX_NPC
	end

Lanternrow_EventScript_Trader_Seal2::
	msgbox Lanternrow_Text_TraderSeal2, MSGBOX_NPC
	end

Lanternrow_Text_TraderBurn2:
	.string "The TUTOR's busier than ever.\n"
	.string "Everyone wants their POKéMON to\l"
	.string "remember things.\p"
	.string "Funny, after a fire.$"

Lanternrow_Text_TraderSeal2:
	.string "HALCYON's shops shut. Now\n"
	.string "everyone buys from us. I don't\l"
	.string "know what to do with honest\l"
	.string "customers.$"


Lanternrow_EventScript_Gentleman_Burn2::
	msgbox Lanternrow_Text_GentlemanBurn2, MSGBOX_NPC
	end

Lanternrow_EventScript_Gentleman_Seal2::
	msgbox Lanternrow_Text_GentlemanSeal2, MSGBOX_NPC
	end

Lanternrow_Text_GentlemanBurn2:
	.string "VESPER says the cards came up\n"
	.string "fire for a week. Then she stopped\l"
	.string "drawing.$"

Lanternrow_Text_GentlemanSeal2:
	.string "VESPER read for the whole street\n"
	.string "at the lantern night. Free. She\l"
	.string "said the cards owed us one.$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
Lanternrow_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 3
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
Lanternrow_OnTransitionSirenEnd::
	return

Lanternrow_EventScript_Siren::
	lock
	setvar VAR_0x8004, 3
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_SirenOn
	msgbox Lanternrow_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_SirenNoCable
	msgbox Lanternrow_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_SirenEnd
	setvar VAR_0x8004, 3
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_LANTERNROW
	addobject LOCALID_SIREN_LANTERNROW
	playse SE_PIN
	waitse
	msgbox Lanternrow_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_SirenNoCable::
	msgbox Lanternrow_Text_SirenNoCable, MSGBOX_DEFAULT
Lanternrow_EventScript_SirenEnd::
	release
	end

Lanternrow_EventScript_SirenOn::
	msgbox Lanternrow_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

Lanternrow_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

Lanternrow_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

Lanternrow_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

Lanternrow_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the high street. It's\l"
	.string "waiting.$"

@ <<< sirens

@ >>> glass (tools/ashen/gen_strays.py)
Lanternrow_OnTransitionGlass::
	setvar VAR_0x8004, 2
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
Lanternrow_OnTransitionGlassEnd::
	return

Lanternrow_EventScript_Glass::
	lock
	msgbox Lanternrow_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox Lanternrow_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_LANTERNROW
	msgbox Lanternrow_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

Lanternrow_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: a printing\l"
	.string "press with lanterns hung from its\l"
	.string "frame, the paper coming off white\l"
	.string "as milk.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "PRESS. O.”$"

Lanternrow_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> band (tools/ashen/gen_strays.py)
Lanternrow_EventScript_Pim::
	lock
	faceplayer
	setvar VAR_0x8004, 14
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_PimDone
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_PimIntro
Lanternrow_EventScript_PimLoop::
	special AshenBandNextReward
	goto_if_eq VAR_RESULT, 6, Lanternrow_EventScript_PimCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_PimThank0
	goto_if_eq VAR_RESULT, 1, Lanternrow_EventScript_PimThank1
	goto_if_eq VAR_RESULT, 2, Lanternrow_EventScript_PimThank2
	goto_if_eq VAR_RESULT, 3, Lanternrow_EventScript_PimThank3
	goto_if_eq VAR_RESULT, 4, Lanternrow_EventScript_PimThank4
	goto_if_eq VAR_RESULT, 5, Lanternrow_EventScript_PimThank5
	end

Lanternrow_EventScript_PimThank0::
	msgbox Lanternrow_Text_PimThank0, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimThank1::
	msgbox Lanternrow_Text_PimThank1, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimThank2::
	msgbox Lanternrow_Text_PimThank2, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimThank3::
	msgbox Lanternrow_Text_PimThank3, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimThank4::
	msgbox Lanternrow_Text_PimThank4, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimThank5::
	msgbox Lanternrow_Text_PimThank5, MSGBOX_DEFAULT
	goto Lanternrow_EventScript_PimPay

Lanternrow_EventScript_PimPay::
	goto_if_eq VAR_0x8009, 1, Lanternrow_EventScript_PimPay1
	goto_if_eq VAR_0x8009, 2, Lanternrow_EventScript_PimPay2
	goto_if_eq VAR_0x8009, 3, Lanternrow_EventScript_PimPay3
	goto_if_eq VAR_0x8009, 4, Lanternrow_EventScript_PimPay4
	goto_if_eq VAR_0x8009, 5, Lanternrow_EventScript_PimPay5
	goto_if_eq VAR_0x8009, 6, Lanternrow_EventScript_PimPay6
	end

Lanternrow_EventScript_PimPay1::
	giveitem ITEM_METRONOME
	goto Lanternrow_EventScript_PimLoop

Lanternrow_EventScript_PimPay2::
	giveitem ITEM_RARE_CANDY, 2
	goto Lanternrow_EventScript_PimLoop

Lanternrow_EventScript_PimPay3::
	giveitem ITEM_THROAT_SPRAY
	goto Lanternrow_EventScript_PimLoop

Lanternrow_EventScript_PimPay4::
	giveitem ITEM_PP_UP, 2
	goto Lanternrow_EventScript_PimLoop

Lanternrow_EventScript_PimPay5::
	giveitem ITEM_SHELL_BELL
	goto Lanternrow_EventScript_PimLoop

Lanternrow_EventScript_PimPay6::
	giveitem ITEM_ABILITY_CAPSULE
	goto Lanternrow_EventScript_PimFinal

Lanternrow_EventScript_PimIntro::
	msgbox Lanternrow_Text_PimIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_EventScript_PimIntroNo
	setvar VAR_0x8004, 15
	special AshenBandSet
	msgbox Lanternrow_Text_PimIntroYes, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimIntroNo::
	msgbox Lanternrow_Text_PimIntroNo, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimFinal::
	msgbox Lanternrow_Text_PimFinal, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	playbgm MUS_ASHEN_VICTORY_LEADER, FALSE
	msgbox Lanternrow_Text_PimConcert, MSGBOX_DEFAULT
	fadedefaultbgm
	fadescreen FADE_FROM_BLACK
	msgbox Lanternrow_Text_PimAfter, MSGBOX_DEFAULT
	givemon SPECIES_ALTARIA, 40
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Lanternrow_EventScript_PimNoRoom
	setvar VAR_0x8004, 14
	special AshenBandSet
	playfanfare MUS_OBTAIN_ITEM
	message Lanternrow_Text_PimGotAltaria
	waitmessage
	waitfanfare
	msgbox Lanternrow_Text_PimBye, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimNoRoom::
	msgbox Lanternrow_Text_PimNoRoom, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimCount::
	goto_if_eq VAR_0x8005, 6, Lanternrow_EventScript_PimFinal
	special AshenBandFound
	goto_if_eq VAR_RESULT, 0, Lanternrow_EventScript_PimNone
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Lanternrow_Text_PimCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, Lanternrow_EventScript_PimHint0
	goto_if_eq VAR_0x8005, 1, Lanternrow_EventScript_PimHint1
	goto_if_eq VAR_0x8005, 2, Lanternrow_EventScript_PimHint2
	goto_if_eq VAR_0x8005, 3, Lanternrow_EventScript_PimHint3
	goto_if_eq VAR_0x8005, 4, Lanternrow_EventScript_PimHint4
	goto_if_eq VAR_0x8005, 5, Lanternrow_EventScript_PimHint5
	release
	end

Lanternrow_EventScript_PimNone::
	msgbox Lanternrow_Text_PimNone, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint0::
	msgbox Lanternrow_Text_PimHint0, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint1::
	msgbox Lanternrow_Text_PimHint1, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint2::
	msgbox Lanternrow_Text_PimHint2, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint3::
	msgbox Lanternrow_Text_PimHint3, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint4::
	msgbox Lanternrow_Text_PimHint4, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimHint5::
	msgbox Lanternrow_Text_PimHint5, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_PimDone::
	msgbox Lanternrow_Text_PimDone, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_PimIntro:
	.string "PIM: Do you know what this square\n"
	.string "was, before? The bandstand. Every\l"
	.string "Founders' Day, the CIVIC BAND\l"
	.string "played here till the lamps came\l"
	.string "on.\p"
	.string "Nobody has played since the\n"
	.string "ASHFALL. Not one note. I don't\l"
	.string "blame them.\p"
	.string "But the names deserve music. One\n"
	.string "concert. I need my six players\l"
	.string "back. Will you find them for me?$"

Lanternrow_Text_PimIntroYes:
	.string "PIM: Bless you. They're scattered\n"
	.string "all over now. A tuba in SALTGATE,\l"
	.string "a cornet in RUSTLINE, a drummer\l"
	.string "in THE KILN...\p"
	.string "A trombone in the BRINEWORKS, a\n"
	.string "clarinet in the OLD QUARTER, and\l"
	.string "a glockenspiel up on the SKYWAY.\p"
	.string "Tell them PIM sent you. They'll\n"
	.string "know.$"

Lanternrow_Text_PimIntroNo:
	.string "PIM: No. No, of course. It's a\n"
	.string "silly old man's idea.$"

Lanternrow_Text_PimThank0:
	.string "PIM: OLA wrote! He's bought the\n"
	.string "tuba back. Six notes in, the\l"
	.string "whole street opened its windows.\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimThank1:
	.string "PIM: RUSS is coming. His lip's\n"
	.string "gone, he says. It went the first\l"
	.string "time too. It came back.\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimThank2:
	.string "PIM: KIT! Our little drummer. Not\n"
	.string "little now, I expect.\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimThank3:
	.string "PIM: MAVIS opened the case. I\n"
	.string "know what that took. Her brother\l"
	.string "sat next to me for twenty years.\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimThank4:
	.string "PIM: EDDA. She played at my\n"
	.string "wife's funeral. She'll play at\l"
	.string "this. It isn't a funeral.\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimThank5:
	.string "PIM: BEA climbed the express for\n"
	.string "her bells! In this wind! Ha!\p"
	.string "PIM: Here. The band fund. It's\n"
	.string "been sitting in a tin for eight\l"
	.string "years.$"

Lanternrow_Text_PimCount:
	.string "PIM: {STR_VAR_1} of my six have\n"
	.string "said yes.$"

Lanternrow_Text_PimNone:
	.string "PIM: No word from any of them\n"
	.string "yet. Tell them PIM sent you.$"

Lanternrow_Text_PimHint0:
	.string "PIM: I haven't heard from the one\n"
	.string "down at SALTGATE's docks.$"

Lanternrow_Text_PimHint1:
	.string "PIM: I haven't heard from the one\n"
	.string "in RUSTLINE's yard.$"

Lanternrow_Text_PimHint2:
	.string "PIM: I haven't heard from the one\n"
	.string "in THE KILN.$"

Lanternrow_Text_PimHint3:
	.string "PIM: I haven't heard from the one\n"
	.string "in the BRINEWORKS.$"

Lanternrow_Text_PimHint4:
	.string "PIM: I haven't heard from the one\n"
	.string "in the OLD QUARTER.$"

Lanternrow_Text_PimHint5:
	.string "PIM: I haven't heard from the one\n"
	.string "up on the SKYWAY.$"

Lanternrow_Text_PimFinal:
	.string "PIM: That's everyone. Everyone!\n"
	.string "Then there's only one thing for\l"
	.string "it.\p"
	.string "PIM: Places, please!$"

Lanternrow_Text_PimConcert:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The CIVIC BAND plays in the\n"
	.string "square for the first time in\l"
	.string "eight years. The tuba is flat.\l"
	.string "The cornet cracks on the high\l"
	.string "note. Nobody cares.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Windows open all down the road.\n"
	.string "Somebody starts to read the names\l"
	.string "over the music. Then everyone\l"
	.string "does.$"

Lanternrow_Text_PimAfter:
	.string "PIM: ...Thank you. Truly.\p"
	.string "PIM: The band had a mascot once.\n"
	.string "An ALTARIA that sang along,\l"
	.string "badly. Her grandchild still nests\l"
	.string "on the bandstand.\p"
	.string "PIM: She heard the music and came\n"
	.string "down. I think she'd rather sing\l"
	.string "for you now.$"

Lanternrow_Text_PimGotAltaria:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The bandstand's ALTARIA joined\n"
	.string "you!$"

Lanternrow_Text_PimBye:
	.string "PIM: Founders' Day is in the\n"
	.string "spring. We'll be here. Come and\l"
	.string "listen.$"

Lanternrow_Text_PimNoRoom:
	.string "PIM: Ah, your team's full. She'll\n"
	.string "wait on the bandstand.$"

Lanternrow_Text_PimDone:
	.string "PIM: We practise every evening\n"
	.string "now. The whole street complains.\l"
	.string "It's wonderful.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
Lanternrow_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_ClockStopped
	msgbox Lanternrow_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 3
	special AshenBitSet
	special AshenBufferClockTime
	msgbox Lanternrow_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox Lanternrow_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_EventScript_ClockStopped::
	msgbox Lanternrow_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the square\n"
	.string "clock. Its hands are stopped at\l"
	.string "3:12, rusted where they stand.$"

Lanternrow_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

Lanternrow_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The square\n"
	.string "clock of LANTERNROW is going\l"
	.string "again. It reads {STR_VAR_1}.$"

Lanternrow_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The square clock of LANTERNROW\n"
	.string "ticks away. It reads {STR_VAR_1}.$"

@ <<< clocks

@ >>> ghost (tools/ashen/gen_strays.py)
Lanternrow_OnTransitionGhost::
	setflag FLAG_TEMP_17
	goto_if_lt VAR_ASHEN_STORY, 26, Lanternrow_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_OnTransitionGhostEnd
	special AshenIsNightNow
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
Lanternrow_OnTransitionGhostEnd::
	return

Lanternrow_EventScript_Ghost::
	lock
	delay 20
	applymovement LOCALID_GHOST_LANTERNROW, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Lanternrow_Text_Ghost, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_LANTERNROW, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_LANTERNROW
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 2
	special AshenBitSet
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Lanternrow_Text_GhostGone, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_Ghost:
	.string "LIDA: Mama kept the Catacombs.\n"
	.string "The lamps, the keys, the names on\l"
	.string "the walls.\p"
	.string "That night she let me sleep down\n"
	.string "there, where it was cool. She\l"
	.string "went up to see the light.$"

Lanternrow_Text_GhostGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She was there, and then she\n"
	.string "wasn't. Only the smell of lamp\l"
	.string "oil stays. ({STR_VAR_1} of 5)$"

@ <<< ghost

@ >>> safari (tools/ashen/gen_strays.py)
Lanternrow_EventScript_InesSafari::
	goto_if_lt VAR_ASHEN_STORY, 17, Lanternrow_EventScript_InesSafariRet
	setvar VAR_0x8005, VAR_ASHEN_SAFARI
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_EventScript_InesSafariGive
	setvar VAR_0x8005, VAR_ASHEN_SAFARI
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_EventScript_InesSafariRet
	setvar VAR_0x800A, 0
Lanternrow_EventScript_InesSafariLoop::
	special AshenSafariNextUnpaid
	goto_if_eq VAR_RESULT, 0xFF, Lanternrow_EventScript_InesSafariCount
	addvar VAR_0x800A, 1
	copyvar VAR_0x8009, VAR_RESULT
	msgbox Lanternrow_Text_InesSafariPaid, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8009, 0, Lanternrow_EventScript_InesSafariPay0
	goto_if_eq VAR_0x8009, 1, Lanternrow_EventScript_InesSafariPay1
	goto_if_eq VAR_0x8009, 2, Lanternrow_EventScript_InesSafariPay2
	goto_if_eq VAR_0x8009, 3, Lanternrow_EventScript_InesSafariPay0
	goto_if_eq VAR_0x8009, 4, Lanternrow_EventScript_InesSafariPay1
	goto_if_eq VAR_0x8009, 5, Lanternrow_EventScript_InesSafariPay2
	goto_if_eq VAR_0x8009, 6, Lanternrow_EventScript_InesSafariPay0
	goto_if_eq VAR_0x8009, 7, Lanternrow_EventScript_InesSafariPay1
	goto_if_eq VAR_0x8009, 8, Lanternrow_EventScript_InesSafariPay2
	goto_if_eq VAR_0x8009, 9, Lanternrow_EventScript_InesSafariPay0
	goto_if_eq VAR_0x8009, 10, Lanternrow_EventScript_InesSafariPay1
	goto_if_eq VAR_0x8009, 11, Lanternrow_EventScript_InesSafariPay2
	goto Lanternrow_EventScript_InesSafariLoop

Lanternrow_EventScript_InesSafariPay0::
	giveitem ITEM_RARE_CANDY
	goto Lanternrow_EventScript_InesSafariLoop

Lanternrow_EventScript_InesSafariPay1::
	giveitem ITEM_PP_UP
	goto Lanternrow_EventScript_InesSafariLoop

Lanternrow_EventScript_InesSafariPay2::
	giveitem ITEM_ULTRA_BALL, 3
	goto Lanternrow_EventScript_InesSafariLoop

Lanternrow_EventScript_InesSafariCount::
	goto_if_eq VAR_0x800A, 0, Lanternrow_EventScript_InesSafariRet
	special AshenSafariCount
	goto_if_eq VAR_RESULT, 12, Lanternrow_EventScript_InesSafariAll
	buffernumberstring STR_VAR_3, VAR_RESULT
	msgbox Lanternrow_Text_InesSafariCount, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesSafariRet::
	return

Lanternrow_EventScript_InesSafariAll::
	msgbox Lanternrow_Text_InesSafariAll, MSGBOX_DEFAULT
	giveitem ITEM_WIDE_LENS
	giveitem ITEM_SCOPE_LENS
	giveitem ITEM_ABILITY_PATCH
	setvar VAR_0x8005, VAR_ASHEN_SAFARI
	setvar VAR_0x8004, 13
	special AshenBitSet
	msgbox Lanternrow_Text_InesSafariAfter, MSGBOX_DEFAULT
	release
	end

Lanternrow_EventScript_InesSafariGive::
	msgbox Lanternrow_Text_InesSafariIntro, MSGBOX_DEFAULT
	giveitem ITEM_PRESS_CAMERA
	setvar VAR_0x8005, VAR_ASHEN_SAFARI
	setvar VAR_0x8004, 12
	special AshenBitSet
	special AshenSafariCount
	msgbox Lanternrow_Text_InesSafariHow, MSGBOX_DEFAULT
	release
	end

Lanternrow_Text_InesSafariIntro:
	.string "INES: Before you go: the PRESS\n"
	.string "wants pictures of the POKeMON\l"
	.string "coming back to the roads. Proof\l"
	.string "the city's alive.\p"
	.string "I can't be everywhere. Take my\n"
	.string "spare camera.$"

Lanternrow_Text_InesSafariHow:
	.string "INES: Twelve on my list, one or\n"
	.string "two for every stretch of road.\l"
	.string "Face a wild POKeMON and use the\l"
	.string "camera, from the BAG or SELECT.\p"
	.string "Start with {STR_VAR_1}, on\n"
	.string "{STR_VAR_2}. I pay for every new\l"
	.string "one.$"

Lanternrow_Text_InesSafariPaid:
	.string "INES: A {STR_VAR_1}! Sharp, too.\n"
	.string "Here, for the PRESS archive.$"

Lanternrow_Text_InesSafariCount:
	.string "INES: {STR_VAR_3} of twelve on\n"
	.string "the wall. Still missing:\l"
	.string "{STR_VAR_1}, out on {STR_VAR_2}.$"

Lanternrow_Text_InesSafariAll:
	.string "INES: All twelve! The whole road,\n"
	.string "alive again, on one wall. This is\l"
	.string "going on the front page.\p"
	.string "The PRESS can spare these. Keep\n"
	.string "the camera.$"

Lanternrow_Text_InesSafariAfter:
	.string "INES: Keep shooting. Somebody has\n"
	.string "to remember this part too.$"

@ <<< safari

@ >>> ashfall (tools/ashen/gen_strays.py)
Lanternrow_OnTransitionAshfall::
	setflag FLAG_TEMP_11
	special AshenAshfallDay
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_OnTransitionAshfallEnd
	clearflag FLAG_TEMP_11
Lanternrow_OnTransitionAshfallEnd::
	return

Lanternrow_EventScript_LanternSellerAshfall::
	msgbox Lanternrow_Text_LanternSellerAshfall, MSGBOX_NPC
	end

Lanternrow_Text_LanternSellerAshfall:
	.string "LANTERN SELLER: Sold out by noon,\n"
	.string "same as every year. Everyone puts\l"
	.string "a lantern in the window on\l"
	.string "ASHFALL night.$"

@ <<< ashfall
