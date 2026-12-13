@ Ashen Requiem: Lanternrow (Fallarbor layout). Lantern market at the end of the old highway; Vesper Lane's street.

Lanternrow_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_OnTransition
	.byte 0

@ The herald and Corin are already preaching in the square when you walk in, so they don't pop in at the trigger.
Lanternrow_OnTransition:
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
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_EventScript_LanternSeller_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_EventScript_LanternSeller_Seal  @ requiem
	msgbox Lanternrow_Text_LanternSeller, MSGBOX_NPC
	end

Lanternrow_EventScript_Trader::
	msgbox Lanternrow_Text_Trader, MSGBOX_NPC
	end

Lanternrow_EventScript_Gentleman::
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
	.string "COVENANT HERALD: ...and when the\n"
	.string "last lantern burns out, the fire\l"
	.string "will make this city clean.\p"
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
	.string "parent was there, trying to stop\l"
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
	.string "year, on the night of the CORE.$"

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
	.string "have us on doubles till the vents\n"
	.string "are fixed. Save me some pie.”\p"
	.string "He never came home that Thursday.\n"
	.string "Eight years I've been saving him\l"
	.string "pie.$"

Lanternrow_Text_LetterAfter:
	.string "ODELL: I'm framing it. Above the\n"
	.string "stove, where he'd have seen it.$"

Lanternrow_Text_LetterPlain:
	.string "MRS. ODELL: The post stopped\n"
	.string "coming the night of 03:12. I\l"
	.string "still check, out of habit.$"

@ <<< last post
