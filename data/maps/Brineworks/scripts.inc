@ Ashen Requiem: Brineworks (Rustboro layout). Water-plant district; two gangs, one clean-water pipe, and the twins
@ who keep the truce. Story 20 -> 21 on arrival.

Brineworks_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Brineworks_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, Brineworks_OnTransition
	.byte 0

@ The chain-link fence across the north road (row 2, drawn by gen_brineworks.py) comes down after the Requiem choice.
Brineworks_OnLoad:
	goto_if_lt VAR_ASHEN_STORY, 39, Brineworks_EventScript_OnLoadEnd
	setmetatile 18, 2, 0x2BB, FALSE
	setmetatile 19, 2, 0x2BB, FALSE
	setmetatile 20, 2, 0x300, FALSE
	setmetatile 21, 2, 0x302, FALSE
	setmetatile 22, 2, 0x2BB, FALSE
	setmetatile 23, 2, 0x2BB, FALSE
Brineworks_EventScript_OnLoadEnd:
	end

@ Postgame (story 39): the twins at the Purification Tower, CORIN at the pipes, WREN moves into the gym.
Brineworks_OnTransition:
	call Brineworks_OnTransitionTreasure
	call Brineworks_OnTransitionGhost
	call Brineworks_OnTransitionStorm
	call Brineworks_OnTransitionPhoto
	call Brineworks_OnTransitionSiren
	call Brineworks_OnTransitionBand
	setflag FLAG_HIDE_BRINE_POSTGAME
	goto_if_lt VAR_ASHEN_STORY, 39, Brineworks_EventScript_TransitionEnd
	setvar VAR_NORTH_REACH_STATE, 1
	clearflag FLAG_HIDE_BRINE_POSTGAME
	setflag FLAG_HIDE_BRINE_WREN
Brineworks_EventScript_TransitionEnd:
	end

@ The north road (to NORTH REACH) is fenced until the Requiem choice: a real fence (OnLoad), these are its signs.
Brineworks_EventScript_NorthFence::
	goto_if_ge VAR_ASHEN_STORY, 39, Brineworks_EventScript_NorthFenceGone
	msgbox Brineworks_Text_NorthFence, MSGBOX_SIGN
Brineworks_EventScript_NorthFenceGone:
	end

Brineworks_Text_NorthFence:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A chain-link fence crosses the\n"
	.string "north road.\p"
	.string "HALCYON NOTICE: NORTH REACH.\n"
	.string "CONTAMINATED. NO ENTRY.$"

@ ---------------- postgame people ----------------
Brineworks_EventScript_PostTwins::
	lock
	faceplayer
	msgbox Brineworks_Text_PostTwins, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Brineworks_EventScript_PostTwinsBurn
	call_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_PostTwinsSeal
	goto Brineworks_EventScript_TwinsRematchAsk
	end

Brineworks_EventScript_PostTwinsBurn::
	msgbox Brineworks_Text_PostTwinsBurn, MSGBOX_DEFAULT
	return

Brineworks_EventScript_PostTwinsSeal::
	msgbox Brineworks_Text_PostTwinsSeal, MSGBOX_DEFAULT
	return

Brineworks_EventScript_PostCorin::
	lock
	faceplayer
	msgbox Brineworks_Text_PostCorin, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Brineworks_EventScript_PostCorinBurn
	call_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_PostCorinSeal
	msgbox Brineworks_Text_PostCorinWren, MSGBOX_DEFAULT
	goto Brineworks_EventScript_CorinRematchAsk
	end

Brineworks_EventScript_PostCorinBurn::
	msgbox Brineworks_Text_PostCorinBurn, MSGBOX_DEFAULT
	return

Brineworks_EventScript_PostCorinSeal::
	msgbox Brineworks_Text_PostCorinSeal, MSGBOX_DEFAULT
	return

@ ---------------- arrival: the twins break up a gang fight (story 20 -> 21) ----------------
Brineworks_EventScript_ArrivalScene::
	lockall
	msgbox Brineworks_Text_RatShouts, MSGBOX_DEFAULT
	closemessage
	msgbox Brineworks_Text_KingShouts, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BRINE_JUNO, Common_Movement_WalkInPlaceFasterDown
	applymovement LOCALID_BRINE_TAL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Brineworks_Text_TwinsStopIt, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BRINE_JUNO, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_BRINE_JUNO, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Brineworks_Text_TwinsToPlayer, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BRINE_TOUGH_RAT
	removeobject LOCALID_BRINE_TOUGH_KING
	removeobject LOCALID_BRINE_JUNO
	removeobject LOCALID_BRINE_TAL
	setflag FLAG_HIDE_BRINE_TOWN_TWINS
	setflag FLAG_HIDE_LANTERN_WREN
	clearflag FLAG_HIDE_BRINE_WREN
	addobject LOCALID_BRINE_WREN
	fadescreen FADE_FROM_BLACK
	msgbox Brineworks_Text_WrenHome, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ASHEN_STORY, 21
	releaseall
	end

@ ---------------- street trainers ----------------
Brineworks_EventScript_TideRat::
	trainerbattle_single TRAINER_BRINE_TIDE_RAT, Brineworks_Text_TideRatIntro, Brineworks_Text_TideRatDefeat
	msgbox Brineworks_Text_TideRatPost, MSGBOX_AUTOCLOSE
	end

Brineworks_EventScript_PipeKing::
	trainerbattle_single TRAINER_BRINE_PIPE_KING, Brineworks_Text_PipeKingIntro, Brineworks_Text_PipeKingDefeat
	msgbox Brineworks_Text_PipeKingPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people ----------------
Brineworks_EventScript_Wren::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 23, Brineworks_EventScript_WrenAfterBadge
	goto_if_ge VAR_ASHEN_STORY, 22, Brineworks_EventScript_WrenGym
	msgbox Brineworks_Text_WrenTower, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_WrenGym::
	msgbox Brineworks_Text_WrenGym, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_WrenAfterBadge::
	checkitem ITEM_RAFT
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_WrenAfterRaft
	msgbox Brineworks_Text_WrenRaft, MSGBOX_DEFAULT
	giveitem ITEM_RAFT
	msgbox Brineworks_Text_ExplainRaft, MSGBOX_DEFAULT
Brineworks_EventScript_WrenAfterRaft:
	msgbox Brineworks_Text_WrenAfterBadge, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_Woman::
	goto_if_set FLAG_REQUIEM_BURN, Brineworks_EventScript_Woman_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_Woman_Seal2  @ requiem2
	msgbox Brineworks_Text_Woman, MSGBOX_NPC
	end

Brineworks_EventScript_FatMan::
	msgbox Brineworks_Text_FatMan, MSGBOX_NPC
	end

Brineworks_EventScript_Kid::
	msgbox Brineworks_Text_Kid, MSGBOX_NPC
	end

Brineworks_EventScript_OldHand::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_OldHandAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, Brineworks_EventScript_OldHand_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_OldHand_Seal2  @ requiem2
	msgbox Brineworks_Text_OldHand, MSGBOX_NPC
	end

Brineworks_EventScript_PlantWorker::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 22, Brineworks_EventScript_PlantWorkerAfter
	msgbox Brineworks_Text_PlantWorker, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_PlantWorkerAfter::
	msgbox Brineworks_Text_PlantWorkerAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_Boy::
	goto_if_set FLAG_REQUIEM_BURN, Brineworks_EventScript_Boy_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_Boy_Seal2  @ requiem2
	msgbox Brineworks_Text_Boy, MSGBOX_NPC
	end

@ ---------------- signs ----------------
Brineworks_EventScript_GymSign::
	goto_if_ge VAR_ASHEN_STORY, 39, Brineworks_EventScript_GymSignWren
	msgbox Brineworks_Text_GymSign, MSGBOX_SIGN
	end

Brineworks_EventScript_GymSignWren::
	msgbox Brineworks_Text_GymSignWren, MSGBOX_SIGN
	end

Brineworks_EventScript_TowerSign::
	msgbox Brineworks_Text_TowerSign, MSGBOX_SIGN
	end

Brineworks_EventScript_CitySign::
	msgbox Brineworks_Text_CitySign, MSGBOX_SIGN
	end

Brineworks_EventScript_RoadSign::
	msgbox Brineworks_Text_RoadSign, MSGBOX_SIGN
	end

Brineworks_EventScript_SchoolSign::
	msgbox Brineworks_Text_SchoolSign, MSGBOX_SIGN
	end

Brineworks_EventScript_GangSign::
	msgbox Brineworks_Text_GangSign, MSGBOX_SIGN
	end

Brineworks_EventScript_LockedDoor::
	msgbox Brineworks_Text_LockedDoor, MSGBOX_SIGN
	end

@ ---------------- text ----------------
Brineworks_Text_RatShouts:
	.string "TIDE RAT: The pipe's ours\n"
	.string "tonight! Everybody knows it!$"

Brineworks_Text_KingShouts:
	.string "PIPE KING: Your turn was\n"
	.string "yesterday, Rat! Step off!$"

Brineworks_Text_TwinsStopIt:
	.string "JUNO: Enough! Both of you!\p"
	.string "TAL: Tide Rats get the pipe at\n"
	.string "dawn. Pipe Kings get it at dusk.\l"
	.string "Same as every week.\p"
	.string "JUNO: Anyone who throws a punch\n"
	.string "answers to us. Got it?$"

Brineworks_Text_TwinsToPlayer:
	.string "JUNO: ...A stranger? Off the\n"
	.string "FLOODGATE ROAD, in this rain?\p"
	.string "TAL: VESPER's lanterns let you\n"
	.string "through. So you're trouble, or\l"
	.string "you're here about trouble.\p"
	.string "JUNO: I'm JUNO. He's TAL. We run\n"
	.string "the GYM, and the truce.\p"
	.string "TAL: Grey robes went into the\n"
	.string "PURIFICATION TOWER an hour ago.\l"
	.string "HALCYON's water plant.\p"
	.string "JUNO: If we leave these two,\n"
	.string "they'll tear the district apart.\p"
	.string "TAL: The tower's the tall building\n"
	.string "in the northwest. Please. Go.$"

Brineworks_Text_WrenHome:
	.string "WREN: {PLAYER}! I ran the whole\n"
	.string "FLOODGATE ROAD...\p"
	.string "...The BRINEWORKS. This is where\n"
	.string "I grew up.\p"
	.string "That tower makes the only clean\n"
	.string "water this side of the city.\p"
	.string "If the COVENANT is in there...\n"
	.string "go. Hurry!$"

Brineworks_Text_WrenTower:
	.string "WREN: The PURIFICATION TOWER is\n"
	.string "the big building, northwest.\p"
	.string "Every kid in this district drinks\n"
	.string "from that tank. Hurry!$"

Brineworks_Text_WrenGym:
	.string "WREN: CORIN did WHAT? To the\n"
	.string "water?\p"
	.string "...I used to think he was just\n"
	.string "angry. Not cruel.\p"
	.string "The twins will want to know. The\n"
	.string "GYM's by the tower road.$"

Brineworks_Text_WrenAfterBadge:
	.string "WREN: HALCYON is flushing the\n"
	.string "tank. Three days of no water.\p"
	.string "The twins are rationing bottles\n"
	.string "from the GYM. Even the gangs are\l"
	.string "helping. Weird, right?\p"
	.string "MAELIS said the OLD QUARTER.\n"
	.string "...I've never been. Nobody goes\l"
	.string "there.\p"
	.string "It's south, down the HOLLOW ROAD,\n"
	.string "through the dead wood.\p"
	.string "I'm staying here. My people need\n"
	.string "water hauled. Go, {PLAYER}.$"

Brineworks_Text_TideRatIntro:
	.string "TIDE RAT: You're on our side of\n"
	.string "the street! That's a toll!$"

Brineworks_Text_TideRatDefeat:
	.string "TIDE RAT: Toll waived. Ugh.$"

Brineworks_Text_TideRatPost:
	.string "We were dockhands before HALCYON\n"
	.string "bought the harbor. Now we're\l"
	.string "“a gang.”$"

Brineworks_Text_PipeKingIntro:
	.string "PIPE KING: You smell like a Tide\n"
	.string "Rat. Put 'em up!$"

Brineworks_Text_PipeKingDefeat:
	.string "PIPE KING: Okay, you're no Rat.$"

Brineworks_Text_PipeKingPost:
	.string "We fixed this district's pipes\n"
	.string "for free after the CORE. Nobody\l"
	.string "else came. Not HALCYON. Nobody.$"

Brineworks_Text_Woman:
	.string "Water rations every morning.\n"
	.string "Two bottles per family.\p"
	.string "HALCYON says it's for our safety.\n"
	.string "Safety from what, they won't say.$"

Brineworks_Text_FatMan:
	.string "The tower used to be DEVON's\n"
	.string "workshop. HALCYON bought it and\l"
	.string "filled it with filters.$"

Brineworks_Text_Kid:
	.string "JUNO and TAL let me watch their\n"
	.string "battles! They finish each other's\l"
	.string "sentences. It's creepy. And cool!$"

Brineworks_Text_OldHand:
	.string "I worked the plant forty years.\n"
	.string "Brine in, clean water out.\p"
	.string "Now the filters come out of the\n"
	.string "tank hot. Too hot to touch.$"

Brineworks_Text_PlantWorker:
	.string "I'm on break. Don't tell my\n"
	.string "supervisor.\p"
	.string "...Did you see robes go by? The\n"
	.string "door alarm's been off all day.$"

Brineworks_Text_PlantWorkerAfter:
	.string "Something's in the tank. HALCYON\n"
	.string "is flushing it and blaming the\l"
	.string "gangs on the radio.\p"
	.string "The gangs! Can you believe it?$"

Brineworks_Text_Boy:
	.string "My big sister is a Tide Rat. My\n"
	.string "best friend's dad is a Pipe King.\p"
	.string "We still play together. Don't\n"
	.string "tell either of them.$"

Brineworks_Text_GymSign:
	.string "BRINEWORKS POKéMON GYM\n"
	.string "LEADERS: JUNO AND TAL\l"
	.string "“Two currents, one circuit.”$"

Brineworks_Text_TowerSign:
	.string "HALCYON PURIFICATION TOWER\n"
	.string "Clean water for a cleaner city.$"

Brineworks_Text_CitySign:
	.string "BRINEWORKS\n"
	.string "“Salt in, life out.”$"

Brineworks_Text_RoadSign:
	.string "{RIGHT_ARROW} FLOODGATE ROAD\n"
	.string "   LANTERNROW$"

Brineworks_Text_SchoolSign:
	.string "BRINEWORKS SCHOOL\n"
	.string "Closed: water rationing.$"

Brineworks_Text_GangSign:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Two gang tags are painted over\n"
	.string "each other here, again and again,\l"
	.string "until the wall is nearly black.$"

Brineworks_Text_LockedDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. Somebody\n"
	.string "inside is filling buckets.$"

Brineworks_Text_WrenRaft:
	.string "WREN: Oh! Before I forget!\p"
	.string "I built something while you were\n"
	.string "fighting the twins.\p"
	.string "Old plant floats, a door, and a\n"
	.string "LOT of rope. Ta-da!$"

Brineworks_Text_ExplainRaft:
	.string "WREN: Walk up to calm water and\n"
	.string "push off. No POKéMON needed.\p"
	.string "It floats! Probably. Mostly.$"

@ ---------------- postgame text ----------------
Brineworks_Text_GymSignWren:
	.string "BRINEWORKS POKéMON GYM\n"
	.string "LEADER: WREN\l"
	.string "“Finders keepers!”$"

Brineworks_Text_PostTwins:
	.string "JUNO: We run the PURIFICATION\n"
	.string "TOWER now. No more HALCYON\l"
	.string "filters, no more HALCYON lies.\p"
	.string "TAL: WREN got the GYM.\n"
	.string "We couldn't say no to that face.$"

Brineworks_Text_PostTwinsBurn:
	.string "JUNO: With the CORE burning,\n"
	.string "there's ash in every intake.\p"
	.string "TAL: We change the filters twice\n"
	.string "a day. It's worth it. It's ours.$"

Brineworks_Text_PostTwinsSeal:
	.string "TAL: With the CORE sealed, the\n"
	.string "water's tested clean three days\l"
	.string "running.\p"
	.string "JUNO: First time in eight years.$"

Brineworks_Text_PostCorin:
	.string "CORIN: Oh. It's you.\p"
	.string "I'm fixing the pipes I broke.\n"
	.string "It's slow. That's fine.\l"
	.string "I owe this street slow.$"

Brineworks_Text_PostCorinBurn:
	.string "CORIN: MAELIS got her fire.\n"
	.string "Ash on everything again.\p"
	.string "But this time everybody knows\n"
	.string "why it's falling.$"

Brineworks_Text_PostCorinSeal:
	.string "CORIN: They sealed it. THANE's in\n"
	.string "a cell. MARA visits him every\l"
	.string "day. I don't know how she does it.$"

Brineworks_Text_PostCorinWren:
	.string "CORIN: Go see WREN at the GYM.\p"
	.string "...Don't tell WREN I said so, but\n"
	.string "that team is no joke.$"

@ >>> postgame rematch JUNO_AND_TAL
Brineworks_EventScript_TwinsRematchAsk::
	msgbox Brineworks_Text_TwinsRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_EventScript_TwinsRematchNo
	cleartrainerflag TRAINER_JUNO_AND_TAL_REMATCH
	trainerbattle_double TRAINER_JUNO_AND_TAL_REMATCH, Brineworks_Text_TwinsRematchIntro, Brineworks_Text_TwinsRematchDefeat, Brineworks_Text_TwinsRematchNeedTwo, Brineworks_EventScript_TwinsRematchWon, NO_MUSIC
	release
	end

Brineworks_EventScript_TwinsRematchNo::
	msgbox Brineworks_Text_TwinsRematchNo, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_TwinsRematchWon::
	msgbox Brineworks_Text_TwinsRematchWon, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_TwinsRematchAsk:
	.string "JUNO: Miss the GYM already?\nTAL: We could go a round. Two on two?$"

Brineworks_Text_TwinsRematchIntro:
	.string "JUNO: Two currents...\nTAL: ...one circuit! Again!$"

Brineworks_Text_TwinsRematchDefeat:
	.string "JUNO: Shorted out...\nTAL: ...together, at least.$"

Brineworks_Text_TwinsRematchNeedTwo:
	.string "TAL: Two currents need two\nPOKéMON. Come back with a pair!$"

Brineworks_Text_TwinsRematchNo:
	.string "TAL: The tower needs us anyway.$"

Brineworks_Text_TwinsRematchWon:
	.string "JUNO: Good match. The water's\ncleaner than our battling, though.$"

@ <<< postgame rematch JUNO_AND_TAL

@ >>> postgame rematch CORIN
Brineworks_EventScript_CorinRematchAsk::
	msgbox Brineworks_Text_CorinRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_EventScript_CorinRematchNo
	goto_if_eq VAR_STARTER_MON, 0, Brineworks_EventScript_CorinRematchTinkaton
	cleartrainerflag TRAINER_CORIN_CHANDELURE_REMATCH
	trainerbattle_single TRAINER_CORIN_CHANDELURE_REMATCH, Brineworks_Text_CorinRematchIntro, Brineworks_Text_CorinRematchDefeat, Brineworks_EventScript_CorinRematchWon, NO_MUSIC
	release
	end

Brineworks_EventScript_CorinRematchTinkaton::
	cleartrainerflag TRAINER_CORIN_TINKATON_REMATCH
	trainerbattle_single TRAINER_CORIN_TINKATON_REMATCH, Brineworks_Text_CorinRematchIntro, Brineworks_Text_CorinRematchDefeat, Brineworks_EventScript_CorinRematchWon, NO_MUSIC
	release
	end

Brineworks_EventScript_CorinRematchNo::
	msgbox Brineworks_Text_CorinRematchNo, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_CorinRematchWon::
	msgbox Brineworks_Text_CorinRematchWon, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_CorinRematchAsk:
	.string "CORIN: ...Want to battle?\nNo grudges this time. Just a fight.$"

Brineworks_Text_CorinRematchIntro:
	.string "CORIN: Don't hold back. I won't.$"

Brineworks_Text_CorinRematchDefeat:
	.string "CORIN: Ha. Still you. Always you.$"

Brineworks_Text_CorinRematchNo:
	.string "CORIN: Yeah. Pipes first.$"

Brineworks_Text_CorinRematchWon:
	.string "CORIN: Thanks. That felt... clean.$"

@ <<< postgame rematch CORIN


@ >>> door lines (tools/ashen/gen_door_lines.py)
Brineworks_EventScript_DoorLine1::
	msgbox Brineworks_Text_DoorLine1, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine2::
	msgbox Brineworks_Text_DoorLine2, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine3::
	msgbox Brineworks_Text_DoorLine3, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine4::
	msgbox Brineworks_Text_DoorLine4, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine5::
	msgbox Brineworks_Text_DoorLine5, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine6::
	msgbox Brineworks_Text_DoorLine6, MSGBOX_SIGN
	end

Brineworks_EventScript_DoorLine7::
	msgbox Brineworks_Text_DoorLine7, MSGBOX_SIGN
	end

Brineworks_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}TIDE RATS is sprayed across the\n"
	.string "boards. Someone painted PIPE\l"
	.string "KINGS over it.\p"
	.string "Then someone gave up.$"

Brineworks_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Locked. A row of buckets waits on\n"
	.string "the step, each one labelled with\l"
	.string "a family name.$"

Brineworks_Text_DoorLine3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A chalk tally on the door counts\n"
	.string "the days since the taps ran\l"
	.string "clean.\p"
	.string "It stops at 212.$"

Brineworks_Text_DoorLine4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Locked. Through the letterbox, a\n"
	.string "radio crackles with the LANTERN\l"
	.string "PRESS night broadcast.$"

Brineworks_Text_DoorLine5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A paper sign: NIGHT SCHOOL MOVED\n"
	.string "TO THE PUMP SHED. BRING YOUR OWN\l"
	.string "CANDLE.$"

Brineworks_Text_DoorLine6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. Somebody\n"
	.string "inside is filling buckets.$"

Brineworks_Text_DoorLine7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON notice: CONDEMNED.\n"
	.string "UNSAFE WATER SUPPLY.\p"
	.string "The family's washing still hangs\n"
	.string "in the window.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
Brineworks_EventScript_Static::
	msgbox Brineworks_Text_Static, MSGBOX_NPC
	end

Brineworks_Text_Static:
	.string "The gang kids down here have one\n"
	.string "rule. One catch per district, and\l"
	.string "if it faints, it's gone.\p"
	.string "HALCYON's engineers played it\n"
	.string "after hours. The STATIC found\l"
	.string "their code: NUZLOCKE.\p"
	.string "Dupes and shinies don't count.\n"
	.string "Respect.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
Brineworks_EventScript_ShuttleStop::
	setvar VAR_0x8008, 3
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> last post (tools/ashen/gen_letters.py)
Brineworks_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, Brineworks_EventScript_LetterPlain
	setvar VAR_0x8004, 1
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_LetterAfter
	msgbox Brineworks_Text_LetterHand, MSGBOX_DEFAULT
	msgbox Brineworks_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_PP_UP
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

Brineworks_EventScript_LetterPlain::
	msgbox Brineworks_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_LetterAfter::
	msgbox Brineworks_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To MAE,\n"
	.string "BRINEWORKS docks. From JORAN,\l"
	.string "CORE welding crew.$"

Brineworks_Text_LetterRead:
	.string "MAE: “Night shift again. The\n"
	.string "foremen say the alarm panel is\l"
	.string "down for maintenance. Don't wait\l"
	.string "up.”\p"
	.string "Down for maintenance. That week,\n"
	.string "of all weeks.$"

Brineworks_Text_LetterAfter:
	.string "MAE: I'll show the twins. They\n"
	.string "should know what he was told.$"

Brineworks_Text_LetterPlain:
	.string "MAE: The post stopped coming the\n"
	.string "night of the ASHFALL. I still\l"
	.string "check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
Brineworks_OnTransitionPhoto::
	setvar VAR_0x8004, 4
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
Brineworks_OnTransitionPhotoEnd::
	return

Brineworks_EventScript_Photo::
	lock
	msgbox Brineworks_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox Brineworks_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_BRINEWORKS
	msgbox Brineworks_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

Brineworks_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Children diving off the sea wall\n"
	.string "into water so clear you can see\l"
	.string "their shadows on the sand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “SUMMER,\n"
	.string "THE BRINEWORKS. INES, for the\l"
	.string "PRESS.”$"

Brineworks_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> barter (tools/ashen/gen_strays.py)
Brineworks_EventScript_BarterIda::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 4, Brineworks_EventScript_BarterIdaDone
	goto_if_lt VAR_ASHEN_BARTER, 4, Brineworks_EventScript_BarterIdaWaiting
	checkitem ITEM_SILK_SCARF
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_BarterIdaWant
	msgbox Brineworks_Text_BarterIdaPitch, MSGBOX_DEFAULT
	removeitem ITEM_SILK_SCARF
	giveitem ITEM_MYSTIC_WATER
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_BarterIdaFull
	setvar VAR_ASHEN_BARTER, 5
	msgbox Brineworks_Text_BarterIdaThanks, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_BarterIdaDone::
	msgbox Brineworks_Text_BarterIdaDone, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_BarterIdaWaiting::
	msgbox Brineworks_Text_BarterIdaWaiting, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_BarterIdaWant::
	msgbox Brineworks_Text_BarterIdaWant, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_BarterIdaFull::
	setvar VAR_ASHEN_BARTER, 4
	msgbox Brineworks_Text_BarterIdaFull, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_BarterIdaPitch:
	.string "IDA: Nets rot in this water.\n"
	.string "Twine rots. I need something that\l"
	.string "won't, to mend the fine mesh.\p"
	.string "Silk! Real silk. That'll mend the\n"
	.string "whole harbour. Here, MYSTIC\l"
	.string "WATER. From the one spring the\l"
	.string "pipes never reached.$"

Brineworks_Text_BarterIdaThanks:
	.string "IDA: Tell nobody where the spring\n"
	.string "is. Not even WREN. Especially not\l"
	.string "WREN.$"

Brineworks_Text_BarterIdaDone:
	.string "IDA: The fine nets are catching\n"
	.string "again. Small fish. Clean ones.\l"
	.string "The children count them.$"

Brineworks_Text_BarterIdaWaiting:
	.string "IDA: Trade? I don't need much.\n"
	.string "But what I need, nobody in the\l"
	.string "BRINEWORKS has had since the\l"
	.string "ASHFALL.$"

Brineworks_Text_BarterIdaWant:
	.string "IDA: What I need is a SILK SCARF.\n"
	.string "Bring me one and I'll make it\l"
	.string "worth your while.$"

Brineworks_Text_BarterIdaFull:
	.string "IDA: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> radio (tools/ashen/gen_strays.py)
Brineworks_EventScript_RadioBruno::
	lock
	faceplayer
	setvar VAR_0x8004, 10
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_RadioBrunoDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_RadioBrunoIdle
	msgbox Brineworks_Text_RadioBrunoPitch, MSGBOX_DEFAULT
	checkitem ITEM_SUPER_POTION, 2
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_RadioBrunoWant
	msgbox Brineworks_Text_RadioBrunoAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_EventScript_RadioBrunoNo
	removeitem ITEM_SUPER_POTION, 2
	playfanfare MUS_OBTAIN_ITEM
	msgbox Brineworks_Text_RadioBrunoGot, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_0x8004, 10
	special AshenReturnSet
	msgbox Brineworks_Text_RadioBrunoAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_RadioBrunoDone::
	msgbox Brineworks_Text_RadioBrunoDone, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_RadioBrunoIdle::
	msgbox Brineworks_Text_RadioBrunoIdle, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_RadioBrunoWant::
	msgbox Brineworks_Text_RadioBrunoWant, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_RadioBrunoNo::
	msgbox Brineworks_Text_RadioBrunoNo, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_RadioBrunoPitch:
	.string "BRUNO: A dry cell, still charged.\n"
	.string "I'll swap it. My crew keeps\l"
	.string "getting burned on the pipes. Two\l"
	.string "SUPER POTIONS.$"

Brineworks_Text_RadioBrunoGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got the BATTERY for CROFT's\n"
	.string "radio!$"

Brineworks_Text_RadioBrunoAfter:
	.string "BRUNO: Tell CROFT I want to hear\n"
	.string "LANTERN 88 again before I die. No\l"
	.string "pressure.$"

Brineworks_Text_RadioBrunoDone:
	.string "BRUNO: CROFT's set working yet?\n"
	.string "The PRESS needs every ear it can\l"
	.string "get.$"

Brineworks_Text_RadioBrunoIdle:
	.string "BRUNO: The pipes burn the crew's\n"
	.string "hands raw. We get by.$"

Brineworks_Text_RadioBrunoAsk:
	.string "Hand over two SUPER POTIONS for\n"
	.string "the BATTERY?$"

Brineworks_Text_RadioBrunoWant:
	.string "BRUNO: Two SUPER POTIONS and the\n"
	.string "cell's yours. The MART up the\l"
	.string "road has them.$"

Brineworks_Text_RadioBrunoNo:
	.string "BRUNO: Fair enough. Offer stands.$"

@ <<< radio

@ >>> stakes (tools/ashen/gen_strays.py)
Brineworks_EventScript_Stake3::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, Brineworks_EventScript_Stake3Idle
	goto_if_lt VAR_RESULT, 3, Brineworks_EventScript_Stake3Early
	goto_if_gt VAR_RESULT, 3, Brineworks_EventScript_Stake3Done
	playse SE_RG_CARD_FLIP
	msgbox Brineworks_Text_Stake3Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenStakeSet
	releaseall
	end

Brineworks_EventScript_Stake3Idle::
	msgbox Brineworks_Text_Stake3Idle, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_EventScript_Stake3Early::
	msgbox Brineworks_Text_Stake3Early, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_EventScript_Stake3Done::
	msgbox Brineworks_Text_Stake3Done, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_Text_Stake3Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 3. 3.3 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “On the\n"
	.string "shore of the lake on HOLLOW ROAD\l"
	.string "where nothing lives any more.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

Brineworks_Text_Stake3Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

Brineworks_Text_Stake3Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

Brineworks_Text_Stake3Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 3. 3.3 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Brineworks_EventScript_Woman_Burn2::
	msgbox Brineworks_Text_WomanBurn2, MSGBOX_NPC
	end

Brineworks_EventScript_Woman_Seal2::
	msgbox Brineworks_Text_WomanSeal2, MSGBOX_NPC
	end

Brineworks_Text_WomanBurn2:
	.string "No more rations. The Covenant\n"
	.string "opened new wells and handed out\l"
	.string "buckets. Nobody asks where\l"
	.string "they're from.$"

Brineworks_Text_WomanSeal2:
	.string "Water from the tap. Clean. I've\n"
	.string "filled every pot in the house\l"
	.string "twice just to watch it run.$"


Brineworks_EventScript_OldHand_Burn2::
	msgbox Brineworks_Text_OldHandBurn2, MSGBOX_NPC
	end

Brineworks_EventScript_OldHand_Seal2::
	msgbox Brineworks_Text_OldHandSeal2, MSGBOX_NPC
	end

Brineworks_Text_OldHandBurn2:
	.string "The filters run cold now.\n"
	.string "Whatever was in them burned off\l"
	.string "with the CORE.$"

Brineworks_Text_OldHandSeal2:
	.string "The city put me back on the plant\n"
	.string "as a tester. Forty years in, and\l"
	.string "finally someone wants my numbers.$"


Brineworks_EventScript_Boy_Burn2::
	msgbox Brineworks_Text_BoyBurn2, MSGBOX_NPC
	end

Brineworks_EventScript_Boy_Seal2::
	msgbox Brineworks_Text_BoySeal2, MSGBOX_NPC
	end

Brineworks_Text_BoyBurn2:
	.string "The Tide Rats and Pipe Kings made\n"
	.string "peace. Now they fight the\l"
	.string "Covenant carts for scrap.\l"
	.string "Together.$"

Brineworks_Text_BoySeal2:
	.string "The gangs are fixing pipes for\n"
	.string "the city now. My sister wears a\l"
	.string "hard hat! She hates it. She loves\l"
	.string "it.$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
Brineworks_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 4
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
Brineworks_OnTransitionSirenEnd::
	return

Brineworks_EventScript_Siren::
	lock
	setvar VAR_0x8004, 4
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_SirenOn
	msgbox Brineworks_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_SirenNoCable
	msgbox Brineworks_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_EventScript_SirenEnd
	setvar VAR_0x8004, 4
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_BRINEWORKS
	addobject LOCALID_SIREN_BRINEWORKS
	playse SE_PIN
	waitse
	msgbox Brineworks_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_SirenNoCable::
	msgbox Brineworks_Text_SirenNoCable, MSGBOX_DEFAULT
Brineworks_EventScript_SirenEnd::
	release
	end

Brineworks_EventScript_SirenOn::
	msgbox Brineworks_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

Brineworks_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

Brineworks_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

Brineworks_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

Brineworks_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the harbour wall. It's\l"
	.string "waiting.$"

@ <<< sirens

@ >>> challenge (tools/ashen/gen_strays.py)
Brineworks_EventScript_Orlen::
	lock
	faceplayer
	special AshenChallengeToday
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGE, Brineworks_EventScript_OrlenDone
	msgbox Brineworks_Text_OrlenToday, MSGBOX_DEFAULT
	msgbox Brineworks_Text_OrlenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_EventScript_OrlenBye
	special AshenChallengeCheck
	goto_if_ne VAR_RESULT, 0, Brineworks_EventScript_OrlenBroken
	msgbox Brineworks_Text_OrlenGo, MSGBOX_DEFAULT
	closemessage
	special HealPlayerParty
	special AshenChallengeToday
	call_if_eq VAR_0x8005, TRUE, Brineworks_EventScript_OrlenShutBag
	setflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	special AshenChallengeArm
	switch VAR_RESULT
	case 0, Brineworks_EventScript_OrlenTeam0
	case 1, Brineworks_EventScript_OrlenTeam1
	case 2, Brineworks_EventScript_OrlenTeam2
	case 3, Brineworks_EventScript_OrlenTeam3
	end

Brineworks_EventScript_OrlenTeam0::
	cleartrainerflag TRAINER_CHALLENGE_A
	trainerbattle_no_intro TRAINER_CHALLENGE_A, Brineworks_Text_OrlenLost
	goto Brineworks_EventScript_OrlenAfter
	end

Brineworks_EventScript_OrlenTeam1::
	cleartrainerflag TRAINER_CHALLENGE_B
	trainerbattle_no_intro TRAINER_CHALLENGE_B, Brineworks_Text_OrlenLost
	goto Brineworks_EventScript_OrlenAfter
	end

Brineworks_EventScript_OrlenTeam2::
	cleartrainerflag TRAINER_CHALLENGE_C
	trainerbattle_no_intro TRAINER_CHALLENGE_C, Brineworks_Text_OrlenLost
	goto Brineworks_EventScript_OrlenAfter
	end

Brineworks_EventScript_OrlenTeam3::
	cleartrainerflag TRAINER_CHALLENGE_D
	trainerbattle_no_intro TRAINER_CHALLENGE_D, Brineworks_Text_OrlenLost
	goto Brineworks_EventScript_OrlenAfter
	end

Brineworks_EventScript_OrlenShutBag::
	setvar VAR_ASHEN_NO_BAG, 1
	return

Brineworks_EventScript_OrlenAfter::
	setvar VAR_ASHEN_NO_BAG, 0
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	specialvar VAR_RESULT, GetBattleOutcome
	special HealPlayerParty
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, Brineworks_EventScript_OrlenLoss
	setflag FLAG_DAILY_ASHEN_CHALLENGE
	addvar VAR_ASHEN_CHALLENGE_WINS, 1
	msgbox Brineworks_Text_OrlenWin, MSGBOX_DEFAULT
	special AshenChallengePrize
	goto_if_eq VAR_RESULT, 0, Brineworks_EventScript_OrlenPrize0
	goto_if_eq VAR_RESULT, 1, Brineworks_EventScript_OrlenPrize1
	goto_if_eq VAR_RESULT, 2, Brineworks_EventScript_OrlenPrize2
	goto_if_eq VAR_RESULT, 3, Brineworks_EventScript_OrlenPrize3
	goto_if_eq VAR_RESULT, 4, Brineworks_EventScript_OrlenPrize4
	goto_if_eq VAR_RESULT, 5, Brineworks_EventScript_OrlenPrize5
	goto_if_eq VAR_RESULT, 6, Brineworks_EventScript_OrlenPrize6
	goto_if_eq VAR_RESULT, 7, Brineworks_EventScript_OrlenPrize7
	goto Brineworks_EventScript_OrlenPrize0

Brineworks_EventScript_OrlenPrize0::
	giveitem ITEM_ABILITY_CAPSULE
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize1::
	giveitem ITEM_BOTTLE_CAP
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize2::
	giveitem ITEM_PP_UP, 2
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize3::
	giveitem ITEM_RARE_CANDY, 3
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize4::
	giveitem ITEM_HEART_SCALE, 3
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize5::
	giveitem ITEM_BIG_NUGGET
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize6::
	giveitem ITEM_STAR_PIECE, 2
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenPrize7::
	giveitem ITEM_NUGGET, 2
	goto Brineworks_EventScript_OrlenBye

Brineworks_EventScript_OrlenLoss::
	msgbox Brineworks_Text_OrlenLoss, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_OrlenBroken::
	msgbox Brineworks_Text_OrlenBroken, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_OrlenDone::
	msgbox Brineworks_Text_OrlenDone, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_OrlenBye::
	msgbox Brineworks_Text_OrlenBye, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_OrlenToday:
	.string "ORLEN: Daily bout! The board says\n"
	.string "today's rule is: {STR_VAR_1}.\p"
	.string "Keep the rule, beat me, and the\n"
	.string "prize is yours. One win a day.$"

Brineworks_Text_OrlenAsk:
	.string "Step into the ring?$"

Brineworks_Text_OrlenBroken:
	.string "ORLEN: Not with {STR_VAR_2} you\n"
	.string "don't. Read the board:\l"
	.string "{STR_VAR_1}.$"

Brineworks_Text_OrlenGo:
	.string "ORLEN: Rules are rules. I'll\n"
	.string "patch your team up first.\l"
	.string "Ready... fight!$"

Brineworks_Text_OrlenLost:
	.string "That's the bout. Well fought.$"

Brineworks_Text_OrlenWin:
	.string "ORLEN: Clean win, by the rules!\n"
	.string "Here's today's prize.$"

Brineworks_Text_OrlenLoss:
	.string "ORLEN: Not today. Your team's\n"
	.string "patched up; come back and try\l"
	.string "again.$"

Brineworks_Text_OrlenDone:
	.string "ORLEN: You've had your bout\n"
	.string "today. New rule tomorrow.$"

Brineworks_Text_OrlenBye:
	.string "ORLEN: Board changes at midnight.$"

@ <<< challenge

@ >>> band (tools/ashen/gen_strays.py)
Brineworks_OnTransitionBand::
	setvar VAR_0x8004, 3
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
Brineworks_OnTransitionBandEnd::
	return

Brineworks_EventScript_Band3::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_Band3Ask
	msgbox Brineworks_Text_Band3Before, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_Band3Ask::
	msgbox Brineworks_Text_Band3Ask, MSGBOX_DEFAULT
	msgbox Brineworks_Text_Band3Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenBandSet
	playse SE_PIN
	msgbox Brineworks_Text_Band3Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_BRINEWORKS
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

Brineworks_Text_Band3Before:
	.string "MAVIS: The trombone's under my\n"
	.string "bed. I can't bring myself to open\l"
	.string "the case. My brother tuned it\l"
	.string "last.$"

Brineworks_Text_Band3Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell MAVIS that MAESTRO PIM\n"
	.string "in LANTERNROW is getting the\l"
	.string "CIVIC BAND back together.$"

Brineworks_Text_Band3Join:
	.string "MAVIS: He'd want it played. He'd\n"
	.string "want it played LOUD. All right.\l"
	.string "I'll open the case.$"

Brineworks_Text_Band3Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MAVIS went to dig out the\n"
	.string "TROMBONE.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
Brineworks_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_ClockStopped
	msgbox Brineworks_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 4
	special AshenBitSet
	special AshenBufferClockTime
	msgbox Brineworks_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox Brineworks_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_EventScript_ClockStopped::
	msgbox Brineworks_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the\n"
	.string "pumping-station clock. Its hands\l"
	.string "are stopped at 3:12, rusted where\l"
	.string "they stand.$"

Brineworks_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

Brineworks_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The\n"
	.string "pumping-station clock of the\l"
	.string "BRINEWORKS is going again. It\l"
	.string "reads {STR_VAR_1}.$"

Brineworks_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The pumping-station clock of the\n"
	.string "BRINEWORKS ticks away. It reads\l"
	.string "{STR_VAR_1}.$"

@ <<< clocks

@ >>> storm (tools/ashen/gen_strays.py)
Brineworks_OnTransitionStorm::
	special AshenThunderNow
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionStormEnd
	setweather WEATHER_RAIN_THUNDERSTORM
Brineworks_OnTransitionStormEnd::
	return

@ <<< storm

@ >>> ghost (tools/ashen/gen_strays.py)
Brineworks_OnTransitionGhost::
	setflag FLAG_TEMP_17
	goto_if_lt VAR_ASHEN_STORY, 26, Brineworks_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_OnTransitionGhostEnd
	special AshenIsNightNow
	goto_if_eq VAR_RESULT, FALSE, Brineworks_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
Brineworks_OnTransitionGhostEnd::
	return

Brineworks_EventScript_Ghost::
	lock
	delay 20
	applymovement LOCALID_GHOST_BRINEWORKS, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Brineworks_Text_Ghost, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_BRINEWORKS, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_BRINEWORKS
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 3
	special AshenBitSet
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Brineworks_Text_GhostGone, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_Ghost:
	.string "LIDA: I was born in our kitchen.\n"
	.string "Mama said the forms could wait.\p"
	.string "HALCYON counted everyone with a\n"
	.string "form. Four hundred and twelve. I\l"
	.string "didn't have one.$"

Brineworks_Text_GhostGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She was there, and then she\n"
	.string "wasn't. Only the smell of lamp\l"
	.string "oil stays. ({STR_VAR_1} of 5)$"

@ <<< ghost

@ >>> treasure (tools/ashen/gen_strays.py)
Brineworks_OnTransitionTreasure::
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_OnTransitionTreasureHide
	clearflag FLAG_TEMP_16
	return
Brineworks_OnTransitionTreasureHide::
	setflag FLAG_TEMP_16
	return

Brineworks_EventScript_TreasureScrap::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 2
	special AshenBitSet
	removeobject LOCALID_TREASURE_BRINEWORKS
	setflag FLAG_TEMP_16
	msgbox Brineworks_Text_TreasureScrap, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_TreasureScrap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel: a torn scrap\n"
	.string "of a hand-drawn map, smudged with\l"
	.string "soot.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It shows HOLLOW ROAD and an X:\n"
	.string "HOLLOW ROAD, 6 paces south-east\l"
	.string "of the boarded house by the sea.$"

@ <<< treasure

@ >>> hallsign (tools/ashen/gen_strays.py)
Brineworks_EventScript_HallSign_Brineworks_Hall::
	msgbox Brineworks_Text_HallSign_Brineworks_Hall, MSGBOX_SIGN
	end

Brineworks_Text_HallSign_Brineworks_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE PUMP SHED - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Night school, the BRINEWORKS' odd\n"
	.string "jobs and the daily bout's\l"
	.string "referee.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
Brineworks_EventScript_OldHandAshfall::
	msgbox Brineworks_Text_OldHandAshfall, MSGBOX_NPC
	end

Brineworks_Text_OldHandAshfall:
	.string "OLD HAND: The plant stops its\n"
	.string "pumps for a minute tonight. Every\l"
	.string "year. The quiet is louder than\l"
	.string "the noise ever was.$"

@ <<< ashfall

@ >>> weather (tools/ashen/gen_strays.py)
Brineworks_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Brineworks_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 4
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, Brineworks_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox Brineworks_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 4
	special AshenBitSet
	playse SE_SUCCESS
	msgbox Brineworks_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_WeatherStationAgain::
	msgbox Brineworks_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_WeatherStationAsleep::
	msgbox Brineworks_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

Brineworks_EventScript_WeatherStationIdle::
	msgbox Brineworks_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

Brineworks_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

Brineworks_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

Brineworks_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 5 - BRINEWORKS. “03:52.\n"
	.string "LIGHTNING, NINE STRIKES ON THE\l"
	.string "TOWER. WIND EAST, 40 KM/H.”$"

Brineworks_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}This logger counts lightning. It\n"
	.string "wakes in a thunderstorm; they\l"
	.string "roll in over the BRINEWORKS about\l"
	.string "one hour in three.$"

@ <<< weather
