@ Ashen Requiem: Rustline, the rail-yard district (Mauville layout). Badge 2 town.

Rustline_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rustline_OnTransitionToy
	.byte 0

@ ---------------- arrival: the eviction (VAR_ASHEN_STORY 4 -> 5) ----------------
Rustline_EventScript_EvictionScene::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Rustline_Text_OfficerCondemned, MSGBOX_DEFAULT
	msgbox Rustline_Text_ResidentPleads, MSGBOX_DEFAULT
	msgbox Rustline_Text_OfficerOneHour, MSGBOX_DEFAULT
	closemessage
	setobjectxyperm LOCALID_RUSTLINE_WREN, 27, 16
	clearflag FLAG_HIDE_RUST_WREN
	addobject LOCALID_RUSTLINE_WREN
	applymovement LOCALID_RUSTLINE_WREN, Rustline_Movement_WrenRushes
	waitmovement 0
	msgbox Rustline_Text_WrenLeaveHerAlone, MSGBOX_DEFAULT
	applymovement LOCALID_RUSTLINE_OFFICER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Rustline_Text_OfficerWatchIt, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_OFFICER, Rustline_Movement_OfficerLeaves
	waitmovement 0
	removeobject LOCALID_RUSTLINE_OFFICER
	setflag FLAG_HIDE_RUST_OFFICER
	applymovement LOCALID_RUSTLINE_WREN, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Rustline_Text_WrenToPlayer, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_WREN, Rustline_Movement_WrenLeaves
	waitmovement 0
	removeobject LOCALID_RUSTLINE_WREN
	setflag FLAG_HIDE_RUST_WREN
	clearflag FLAG_HIDE_WORKSHOP_WREN
	setvar VAR_ASHEN_STORY, 5
	releaseall
	end

Rustline_EventScript_Officer::
	msgbox Rustline_Text_OfficerOneHour, MSGBOX_NPC
	end

Rustline_EventScript_Resident::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, Rustline_EventScript_ResidentAfterBadge
	msgbox Rustline_Text_Resident, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_ResidentAfterBadge::
	msgbox Rustline_Text_ResidentAfterBadge, MSGBOX_DEFAULT
	release
	end

@ ---------------- depot guard ----------------
Rustline_EventScript_DepotGuard::
	trainerbattle_single TRAINER_RUSTLINE_DEPOT_GUARD, Rustline_Text_DepotGuardIntro, Rustline_Text_DepotGuardDefeat
	msgbox Rustline_Text_DepotGuardPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- north roads (THE KILN, closed) ----------------
Rustline_EventScript_GateGuard::
	lock
	faceplayer
	goto_if_ge VAR_KILN_STATE, 1, Rustline_EventScript_GateGuardOpen
	goto_if_set FLAG_BADGE02_GET, Rustline_EventScript_GateGuardBadge
	msgbox Rustline_Text_GateGuard, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_GateGuardBadge::
	msgbox Rustline_Text_GateGuardBadge, MSGBOX_DEFAULT
	release
	end

@ ---------------- townsfolk ----------------
Rustline_EventScript_RailWorker::
	goto_if_set FLAG_REQUIEM_BURN, Rustline_EventScript_RailWorker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Rustline_EventScript_RailWorker_Seal  @ requiem
	msgbox Rustline_Text_RailWorker, MSGBOX_NPC
	end

Rustline_EventScript_OldWoman::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_OldWomanAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, Rustline_EventScript_OldWoman_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Rustline_EventScript_OldWoman_Seal  @ requiem
	msgbox Rustline_Text_OldWoman, MSGBOX_NPC
	end

Rustline_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, Rustline_EventScript_Kid_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Rustline_EventScript_Kid_Seal  @ requiem
	msgbox Rustline_Text_Kid, MSGBOX_NPC
	end

@ ---------------- signs ----------------
Rustline_EventScript_GymSign::
	msgbox Rustline_Text_GymSign, MSGBOX_SIGN
	end

Rustline_EventScript_TownSign::
	msgbox Rustline_Text_TownSign, MSGBOX_SIGN
	end

Rustline_EventScript_WorkshopSign::
	msgbox Rustline_Text_WorkshopSign, MSGBOX_SIGN
	end

Rustline_EventScript_DepotSign::
	msgbox Rustline_Text_DepotSign, MSGBOX_SIGN
	end

Rustline_EventScript_CondemnedDoor::
	msgbox Rustline_Text_CondemnedDoor, MSGBOX_SIGN
	end

Rustline_Movement_WrenRushes:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	face_up
	step_end

Rustline_Movement_OfficerLeaves:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

Rustline_Movement_WrenLeaves:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

Rustline_Text_OfficerCondemned:
	.string "HALCYON OFFICER: This car is\n"
	.string "condemned by HALCYON INDUSTRIES.\p"
	.string "The yard is being cleared for\n"
	.string "redevelopment. You were notified.$"

Rustline_Text_ResidentPleads:
	.string "RESIDENT: Notified? You nailed a\n"
	.string "letter to my door last night!\p"
	.string "We've lived in this car eight\n"
	.string "years. Since the CORE.$"

Rustline_Text_OfficerOneHour:
	.string "HALCYON OFFICER: You have one hour\n"
	.string "to remove your belongings.$"

Rustline_Text_WrenLeaveHerAlone:
	.string "???: Hey! Leave her alone!\p"
	.string "You can't “redevelop” people's\n"
	.string "homes, you suit-wearing scrap!$"

Rustline_Text_OfficerWatchIt:
	.string "HALCYON OFFICER: Watch your mouth,\n"
	.string "kid. You're next on the list.$"

Rustline_Text_WrenToPlayer:
	.string "???: ...Ugh. Every day.\p"
	.string "Huh? You're new. And that's\n"
	.string "DEX's badge! You beat him?\p"
	.string "I'm WREN. I fix stuff. Anything.\n"
	.string "Even people, sometimes.\p"
	.string "Come by the scrap workshop by\n"
	.string "the east road. I've got news\l"
	.string "about NADIA you'll want to hear.$"

Rustline_Text_Resident:
	.string "My grandfather built half these\n"
	.string "cars into homes after the line\l"
	.string "died.\p"
	.string "Now HALCYON wants the steel back.\n"
	.string "They don't want the people.$"

Rustline_Text_ResidentAfterBadge:
	.string "They pulled the eviction crews\n"
	.string "back after what happened at the\l"
	.string "depot. You did that, didn't you?\p"
	.string "...Thank you.$"

Rustline_Text_DepotGuardIntro:
	.string "The depot is closed. HALCYON\n"
	.string "business. Walk away.$"

Rustline_Text_DepotGuardDefeat:
	.string "Not paid enough for this.$"

Rustline_Text_DepotGuardPost:
	.string "Go on, then. The assessor's\n"
	.string "inside with that gym leader.\p"
	.string "Better you than me.$"

Rustline_Text_GateGuard:
	.string "HALCYON SECURITY: This road runs\n"
	.string "north to THE KILN. Company works.\p"
	.string "Employees and contractors only.\n"
	.string "Move along.$"

Rustline_Text_GateGuardBadge:
	.string "HALCYON SECURITY: Badges don't\n"
	.string "open company gates, kid.\p"
	.string "THE KILN's on a closed shift.\n"
	.string "Nobody in, nobody out.$"

Rustline_Text_RailWorker:
	.string "I kept the switches running on\n"
	.string "the CORE line for twelve years.\p"
	.string "That last night, the signals all\n"
	.string "went green at once. All of them.\p"
	.string "Signals don't do that by accident.$"

Rustline_Text_OldWoman:
	.string "NADIA keeps the gym open even\n"
	.string "now. Says a yard without trainers\l"
	.string "is just a junkyard.$"

Rustline_Text_Kid:
	.string "WREN found a whole Pokédex once!\n"
	.string "In a train! It still worked!\p"
	.string "...Mostly.$"

Rustline_Text_GymSign:
	.string "RUSTLINE POKéMON GYM\n"
	.string "LEADER: NADIA KURZ\l"
	.string "“The switch that never rusts.”$"

Rustline_Text_TownSign:
	.string "RUSTLINE\n"
	.string "“Where the line ended.”$"

Rustline_Text_WorkshopSign:
	.string "WREN'S SCRAP & REPAIR\n"
	.string "Fixed or it's free!$"

Rustline_Text_DepotSign:
	.string "HALCYON RAIL DEPOT\n"
	.string "Restricted. Assets under review.$"

Rustline_Text_CondemnedDoor:
	.string "A notice is nailed to the door:\n"
	.string "CONDEMNED - HALCYON INDUSTRIES$"

@ ---------------- west road checkpoint (VAR_RUSTLINE_STATE 0 -> 1, story 7 -> 8) ----------------
Rustline_EventScript_WestCheckpoint::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 7, Rustline_EventScript_WrenDistraction
	msgbox Rustline_Text_WestGuardStop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Rustline_Movement_PushBack
	waitmovement 0
	releaseall
	end

Rustline_EventScript_WrenDistraction::
	msgbox Rustline_Text_WestGuardStop, MSGBOX_DEFAULT
	closemessage
	setobjectxyperm LOCALID_RUSTLINE_WREN_WEST, 11, 8
	clearflag FLAG_HIDE_RUST_WREN_WEST
	addobject LOCALID_RUSTLINE_WREN_WEST
	applymovement LOCALID_RUSTLINE_WREN_WEST, Rustline_Movement_WrenWestRuns
	waitmovement 0
	msgbox Rustline_Text_WrenTruck, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_WEST_GUARD_1, Common_Movement_ExclamationMark
	applymovement LOCALID_RUSTLINE_WEST_GUARD_2, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Rustline_Text_GuardsCanal, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RUSTLINE_WEST_GUARD_1
	removeobject LOCALID_RUSTLINE_WEST_GUARD_2
	setflag FLAG_HIDE_RUST_WEST_GUARDS
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Rustline_Text_WrenNoTruck, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_WREN_WEST, Rustline_Movement_WrenWestLeaves
	waitmovement 0
	removeobject LOCALID_RUSTLINE_WREN_WEST
	setflag FLAG_HIDE_RUST_WREN_WEST
	setflag FLAG_HIDE_WORKSHOP_WREN
	setvar VAR_RUSTLINE_STATE, 1
	setvar VAR_ASHEN_STORY, 8
	releaseall
	end

Rustline_EventScript_WestGuard::
	msgbox Rustline_Text_WestGuardStop, MSGBOX_NPC
	end

Rustline_Movement_PushBack:
	walk_right
	step_end

Rustline_Movement_WrenWestRuns:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

Rustline_Movement_WrenWestLeaves:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

Rustline_Text_WestGuardStop:
	.string "HALCYON SECURITY: West road's\n"
	.string "closed. GARDENSHADE is under\l"
	.string "decontamination.\p"
	.string "No clearance, no entry.$"

Rustline_Text_WrenTruck:
	.string "WREN: HEY! HALCYON!\p"
	.string "Your truck's rolling down the\n"
	.string "hill! It's heading for the canal!\p"
	.string "Somebody left the brake off!$"

Rustline_Text_GuardsCanal:
	.string "HALCYON SECURITY: The survey\n"
	.string "truck?! That's on our tab!\p"
	.string "Move, move!$"

Rustline_Text_WrenNoTruck:
	.string "WREN: There's no truck.\n"
	.string "There's barely a canal.\p"
	.string "Go, before they work it out!\p"
	.string "I'll grab my bag and catch up\n"
	.string "in GARDENSHADE. The botanist\l"
	.string "there is our next lead.$"

@ ---------------- north gate to THE KILN (VAR_KILN_STATE 0 -> 1, story 11 -> 12) ----------------
Rustline_EventScript_GateGuardOpen::
	msgbox Rustline_Text_GateGuardOpen, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_NorthGate::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 11, Rustline_EventScript_BramVouches
	msgbox Rustline_Text_NorthGateStop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Rustline_Movement_PushBackDown
	waitmovement 0
	releaseall
	end

Rustline_EventScript_BramVouches::
	msgbox Rustline_Text_NorthGateStop, MSGBOX_DEFAULT
	closemessage
	@ four rows above the map edge, in Glassfields' strip (negative coords have to go through a var)
	setvar VAR_0x8004, 16
	setvar VAR_0x8005, 0xFFFC
	setobjectxyperm LOCALID_RUSTLINE_BRAM, VAR_0x8004, VAR_0x8005
	clearflag FLAG_HIDE_RUST_BRAM
	addobject LOCALID_RUSTLINE_BRAM
	applymovement LOCALID_RUSTLINE_BRAM, Rustline_Movement_BramArrives
	waitmovement 0
	msgbox Rustline_Text_BramToGuards, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_GATE_1, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Rustline_Text_GuardsGiveIn, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_BRAM, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Rustline_Text_BramToPlayer, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUSTLINE_BRAM, Rustline_Movement_BramLeaves
	waitmovement 0
	removeobject LOCALID_RUSTLINE_BRAM
	setflag FLAG_HIDE_RUST_BRAM
	setflag FLAG_HIDE_GARDEN_WREN
	clearflag FLAG_HIDE_KILN_WREN
	setvar VAR_KILN_STATE, 1
	setvar VAR_ASHEN_STORY, 12
	releaseall
	end

Rustline_Movement_PushBackDown:
	walk_down
	step_end

Rustline_Movement_BramArrives:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

Rustline_Movement_BramLeaves:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Rustline_Text_GateGuardOpen:
	.string "HALCYON SECURITY: HOLLOWAY's\n"
	.string "apprentice. Go on, then.\p"
	.string "And keep your mouth shut about\n"
	.string "whatever you see up there.$"

Rustline_Text_NorthGateStop:
	.string "HALCYON SECURITY: Hold it. This\n"
	.string "road's for KILN crews only.$"

Rustline_Text_BramToGuards:
	.string "???: Stand down, both of you.\p"
	.string "This one's with me. New furnace\n"
	.string "apprentice. Starts today.$"

Rustline_Text_GuardsGiveIn:
	.string "HALCYON SECURITY: Nobody told\n"
	.string "us about an apprentice, HOLLOWAY.\p"
	.string "...Fine. Your crew, your problem.$"

Rustline_Text_BramToPlayer:
	.string "BRAM: BRAM HOLLOWAY. I run the\n"
	.string "foundry at THE KILN.\p"
	.string "FERN radioed last night. Said\n"
	.string "you'd be carrying something\l"
	.string "HALCYON wants buried.\p"
	.string "Take the road north through the\n"
	.string "GLASSFIELDS. THE KILN's off the\l"
	.string "west fork.\p"
	.string "Find me at the clinic. That's\n"
	.string "where my crew is these days.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

Rustline_EventScript_RailWorker_Burn::
	msgbox Rustline_Text_RailWorkerBurn, MSGBOX_NPC
	end

Rustline_EventScript_RailWorker_Seal::
	msgbox Rustline_Text_RailWorkerSeal, MSGBOX_NPC
	end

Rustline_Text_RailWorkerBurn:
	.string "RAIL WORKER: Scrap prices went\n"
	.string "through the roof. The Covenant\l"
	.string "buys every beam for NEW\l"
	.string "CINDERHALL.$"

Rustline_Text_RailWorkerSeal:
	.string "RAIL WORKER: We got a contract!\n"
	.string "Real money, from the city, to fix\l"
	.string "the depot.\p"
	.string "Feels strange, getting paid.$"


Rustline_EventScript_OldWoman_Burn::
	msgbox Rustline_Text_OldWomanBurn, MSGBOX_NPC
	end

Rustline_EventScript_OldWoman_Seal::
	msgbox Rustline_Text_OldWomanSeal, MSGBOX_NPC
	end

Rustline_Text_OldWomanBurn:
	.string "OLD WOMAN: My grandson went north\n"
	.string "with the Covenant. Says they're\l"
	.string "building a city out of ash.\p"
	.string "He writes every week. That's\n"
	.string "something.$"

Rustline_Text_OldWomanSeal:
	.string "OLD WOMAN: I went to the CORE to\n"
	.string "see the names. Took me all\l"
	.string "morning to find my husband's.\p"
	.string "Then I just sat with him a while.$"


Rustline_EventScript_Kid_Burn::
	msgbox Rustline_Text_KidBurn, MSGBOX_NPC
	end

Rustline_EventScript_Kid_Seal::
	msgbox Rustline_Text_KidSeal, MSGBOX_NPC
	end

Rustline_Text_KidBurn:
	.string "KID: It snows grey every morning\n"
	.string "now! Mom says don't eat it.$"

Rustline_Text_KidSeal:
	.string "KID: The sky's BLUE! Did you know\n"
	.string "it was blue?$"

@ <<< requiem towns


@ >>> static (tools/ashen/gen_static.py)
Rustline_EventScript_Static::
	msgbox Rustline_Text_Static, MSGBOX_NPC
	end

Rustline_Text_Static:
	.string "HALCYON bred perfect POKéMON for\n"
	.string "its security teams. The lab code\l"
	.string "was FULLIVS.\p"
	.string "Type it at a PC and every POKéMON\n"
	.string "you catch or get comes out\l"
	.string "flawless. 31 in every stat.\p"
	.string "EMPTYIVS does the opposite, for\n"
	.string "people who like it hard.\p"
	.string "Don't say you heard it from the\n"
	.string "STATIC.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
Rustline_EventScript_ShuttleStop::
	setvar VAR_0x8008, 1
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> last post (tools/ashen/gen_letters.py)
Rustline_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, Rustline_EventScript_LetterPlain
	setvar VAR_0x8004, 6
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_LetterAfter
	msgbox Rustline_Text_LetterHand, MSGBOX_DEFAULT
	msgbox Rustline_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 6
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_PP_MAX
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

Rustline_EventScript_LetterPlain::
	msgbox Rustline_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_LetterAfter::
	msgbox Rustline_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

Rustline_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To\n"
	.string "CONDUCTOR AMSEL, RUSTLINE. From\l"
	.string "CORE SHUTTLE operations.$"

Rustline_Text_LetterRead:
	.string "AMSEL: “Shuttle service suspended\n"
	.string "after the 02:30 run. Do not take\l"
	.string "passengers to the CORE platform.”\p"
	.string "They knew at half past two. And\n"
	.string "this sat in a satchel on the\l"
	.string "highway for eight years.$"

Rustline_Text_LetterAfter:
	.string "AMSEL: I'm taking this to the\n"
	.string "LANTERN PRESS. People should see\l"
	.string "the time on it.$"

Rustline_Text_LetterPlain:
	.string "CONDUCTOR AMSEL: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> return (tools/ashen/gen_strays.py)
Rustline_EventScript_Odalys::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_OdalysIntro
	setvar VAR_0x8004, 14
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_OdalysDone
Rustline_EventScript_OdalysLoop::
	special AshenReturnNextReward
	goto_if_eq VAR_RESULT, 6, Rustline_EventScript_OdalysCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, Rustline_EventScript_OdalysThank0
	goto_if_eq VAR_RESULT, 1, Rustline_EventScript_OdalysThank1
	goto_if_eq VAR_RESULT, 2, Rustline_EventScript_OdalysThank2
	goto_if_eq VAR_RESULT, 3, Rustline_EventScript_OdalysThank3
	goto_if_eq VAR_RESULT, 4, Rustline_EventScript_OdalysThank4
	goto_if_eq VAR_RESULT, 5, Rustline_EventScript_OdalysThank5
	end

Rustline_EventScript_OdalysThank0::
	msgbox Rustline_Text_OdalysThank0, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysThank1::
	msgbox Rustline_Text_OdalysThank1, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysThank2::
	msgbox Rustline_Text_OdalysThank2, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysThank3::
	msgbox Rustline_Text_OdalysThank3, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysThank4::
	msgbox Rustline_Text_OdalysThank4, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysThank5::
	msgbox Rustline_Text_OdalysThank5, MSGBOX_DEFAULT
	goto Rustline_EventScript_OdalysPay

Rustline_EventScript_OdalysPay::
	goto_if_eq VAR_0x8009, 1, Rustline_EventScript_OdalysPay1
	goto_if_eq VAR_0x8009, 2, Rustline_EventScript_OdalysPay2
	goto_if_eq VAR_0x8009, 3, Rustline_EventScript_OdalysPay3
	goto_if_eq VAR_0x8009, 4, Rustline_EventScript_OdalysPay4
	goto_if_eq VAR_0x8009, 5, Rustline_EventScript_OdalysPay5
	goto_if_eq VAR_0x8009, 6, Rustline_EventScript_OdalysPay6
	end

Rustline_EventScript_OdalysPay1::
	giveitem ITEM_GREAT_BALL, 5
	goto Rustline_EventScript_OdalysLoop

Rustline_EventScript_OdalysPay2::
	giveitem ITEM_REVIVE, 2
	goto Rustline_EventScript_OdalysLoop

Rustline_EventScript_OdalysPay3::
	giveitem ITEM_RARE_CANDY, 2
	goto Rustline_EventScript_OdalysLoop

Rustline_EventScript_OdalysPay4::
	giveitem ITEM_ULTRA_BALL, 5
	goto Rustline_EventScript_OdalysLoop

Rustline_EventScript_OdalysPay5::
	giveitem ITEM_PP_UP
	goto Rustline_EventScript_OdalysLoop

Rustline_EventScript_OdalysPay6::
	giveitem ITEM_ABILITY_CAPSULE
	goto Rustline_EventScript_OdalysFinal

Rustline_EventScript_OdalysFinal::
	msgbox Rustline_Text_OdalysFinal, MSGBOX_DEFAULT
	giveitem ITEM_CATCHING_CHARM
	setvar VAR_0x8004, 14
	special AshenReturnSet
	msgbox Rustline_Text_OdalysBye, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysIntro::
	msgbox Rustline_Text_OdalysIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenReturnSet
	release
	end

Rustline_EventScript_OdalysCount::
	goto_if_eq VAR_0x8005, 6, Rustline_EventScript_OdalysFinal
	special AshenReturnCaught
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Rustline_Text_OdalysCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, Rustline_EventScript_OdalysHint0
	goto_if_eq VAR_0x8005, 1, Rustline_EventScript_OdalysHint1
	goto_if_eq VAR_0x8005, 2, Rustline_EventScript_OdalysHint2
	goto_if_eq VAR_0x8005, 3, Rustline_EventScript_OdalysHint3
	goto_if_eq VAR_0x8005, 4, Rustline_EventScript_OdalysHint4
	goto_if_eq VAR_0x8005, 5, Rustline_EventScript_OdalysHint5
	release
	end

Rustline_EventScript_OdalysHint0::
	msgbox Rustline_Text_OdalysHint0, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysHint1::
	msgbox Rustline_Text_OdalysHint1, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysHint2::
	msgbox Rustline_Text_OdalysHint2, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysHint3::
	msgbox Rustline_Text_OdalysHint3, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysHint4::
	msgbox Rustline_Text_OdalysHint4, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysHint5::
	msgbox Rustline_Text_OdalysHint5, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_OdalysDone::
	msgbox Rustline_Text_OdalysDone, MSGBOX_DEFAULT
	release
	end

Rustline_Text_OdalysIntro:
	.string "RANGER ODALYS. I keep the\n"
	.string "wildlife census for the LANTERN\l"
	.string "PRESS nature page.\p"
	.string "The night of the ASHFALL,\n"
	.string "everything wild ran. Eight years\l"
	.string "the burn zone was silent. No\l"
	.string "birdsong. Nothing in the grass.\p"
	.string "Now they're coming back. A few\n"
	.string "kinds, a few at a time. I need\l"
	.string "proof, not rumours.\p"
	.string "Catch me one of each of the six\n"
	.string "I'm tracking. Any of their line\l"
	.string "will do. I read your POKéDEX, not\l"
	.string "your box.$"

Rustline_Text_OdalysThank0:
	.string "ODALYS: BUDEW! The first buds out\n"
	.string "on the WITHERED WALK. FERN will\l"
	.string "cry.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysThank1:
	.string "ODALYS: CACNEA, out in the glass.\n"
	.string "Nothing should live out there.\l"
	.string "Something does.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysThank2:
	.string "ODALYS: NATU on the OLD HIGHWAY.\n"
	.string "They watch the road like they're\l"
	.string "waiting for the traffic.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysThank3:
	.string "ODALYS: SHINX by the canal. Their\n"
	.string "sparks used to light the levee at\l"
	.string "night. They will again.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysThank4:
	.string "ODALYS: PHANTUMP on HOLLOW ROAD.\n"
	.string "A sad one to log. But it means\l"
	.string "the wood is a home again.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysThank5:
	.string "ODALYS: SWABLU on the pylons!\n"
	.string "They're singing up there. I heard\l"
	.string "it myself last week.\p"
	.string "ODALYS: That goes in the census.\n"
	.string "Here, for the trouble.$"

Rustline_Text_OdalysCount:
	.string "ODALYS: {STR_VAR_1} of the six\n"
	.string "are in the census.$"

Rustline_Text_OdalysHint0:
	.string "ODALYS: Still missing: the BUDEW\n"
	.string "line, on the WITHERED WALK.$"

Rustline_Text_OdalysHint1:
	.string "ODALYS: Still missing: the CACNEA\n"
	.string "line, in the GLASSFIELDS.$"

Rustline_Text_OdalysHint2:
	.string "ODALYS: Still missing: the NATU\n"
	.string "line, on the OLD HIGHWAY.$"

Rustline_Text_OdalysHint3:
	.string "ODALYS: Still missing: the SHINX\n"
	.string "line, along FLOODGATE ROAD.$"

Rustline_Text_OdalysHint4:
	.string "ODALYS: Still missing: the\n"
	.string "PHANTUMP line, on HOLLOW ROAD.$"

Rustline_Text_OdalysHint5:
	.string "ODALYS: Still missing: the SWABLU\n"
	.string "line, on PYLON WALK.$"

Rustline_Text_OdalysFinal:
	.string "ODALYS: All six. The census goes\n"
	.string "in tomorrow's paper: THE WILD IS\l"
	.string "COMING BACK.\p"
	.string "This charm was my mentor's. Wild\n"
	.string "POKéMON settle in your BALLS\l"
	.string "easier with it. Take it.$"

Rustline_Text_OdalysBye:
	.string "ODALYS: Go easy on them out\n"
	.string "there. They've had a hard eight\l"
	.string "years too.$"

Rustline_Text_OdalysDone:
	.string "ODALYS: I hear a new bird every\n"
	.string "morning now. I've stopped writing\l"
	.string "them all down.$"

@ <<< return

@ >>> toys (tools/ashen/gen_strays.py)
Rustline_OnTransitionToy::
	call Rustline_OnTransitionTreasure
	call Rustline_OnTransitionBand
	call Rustline_OnTransitionGlass
	call Rustline_OnTransitionSiren
	setvar VAR_0x8004, 0
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
Rustline_OnTransitionToyEnd::
	return

Rustline_EventScript_Toy::
	lock
	msgbox Rustline_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_RUSTLINE
	msgbox Rustline_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

Rustline_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PIKACHU doll, half buried. It's\n"
	.string "been chewed on by something. Its\l"
	.string "ears are scorched at the tips.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“ROSA. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

Rustline_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck ROSA's PIKACHU doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> barter (tools/ashen/gen_strays.py)
Rustline_EventScript_BarterNix::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 1, Rustline_EventScript_BarterNixDone
	goto_if_lt VAR_ASHEN_BARTER, 1, Rustline_EventScript_BarterNixWaiting
	checkitem ITEM_PEARL
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_BarterNixWant
	msgbox Rustline_Text_BarterNixPitch, MSGBOX_DEFAULT
	removeitem ITEM_PEARL
	giveitem ITEM_METAL_COAT
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_BarterNixFull
	setvar VAR_ASHEN_BARTER, 2
	msgbox Rustline_Text_BarterNixThanks, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_BarterNixDone::
	msgbox Rustline_Text_BarterNixDone, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_BarterNixWaiting::
	msgbox Rustline_Text_BarterNixWaiting, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_BarterNixWant::
	msgbox Rustline_Text_BarterNixWant, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_BarterNixFull::
	setvar VAR_ASHEN_BARTER, 1
	msgbox Rustline_Text_BarterNixFull, MSGBOX_DEFAULT
	release
	end

Rustline_Text_BarterNixPitch:
	.string "NIX: Everything in this yard is\n"
	.string "rust. I'd trade a whole car for\l"
	.string "one thing that shines.\p"
	.string "A PEARL? You're joking. For my\n"
	.string "girl's birthday? Take this METAL\l"
	.string "COAT. I cut it off a depot car,\l"
	.string "it's the best plate left.$"

Rustline_Text_BarterNixThanks:
	.string "NIX: Look at that. Eight years\n"
	.string "and the sea still makes something\l"
	.string "pretty.$"

Rustline_Text_BarterNixDone:
	.string "NIX: She wears it on a string.\n"
	.string "Says it's the only clean thing in\l"
	.string "RUSTLINE. She's right.$"

Rustline_Text_BarterNixWaiting:
	.string "NIX: Trade? I don't need much.\n"
	.string "But what I need, nobody in\l"
	.string "RUSTLINE has had since the\l"
	.string "ASHFALL.$"

Rustline_Text_BarterNixWant:
	.string "NIX: What I need is a PEARL.\n"
	.string "Bring me one and I'll make it\l"
	.string "worth your while.$"

Rustline_Text_BarterNixFull:
	.string "NIX: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> radio (tools/ashen/gen_strays.py)
Rustline_EventScript_RadioCroft::
	lock
	faceplayer
	setvar VAR_0x8004, 12
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_RadioCroftDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_RadioCroftIntro
	special AshenRadioParts
	goto_if_lt VAR_RESULT, 5, Rustline_EventScript_RadioCroftHint
	msgbox Rustline_Text_RadioCroftBuild, MSGBOX_DEFAULT
	giveitem ITEM_PIRATE_RADIO
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_RadioCroftFull
	setvar VAR_0x8004, 12
	special AshenReturnSet
	giveitem ITEM_PP_UP, 2
	msgbox Rustline_Text_RadioCroftBuilt, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftIntro::
	msgbox Rustline_Text_RadioCroftIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 6
	special AshenReturnSet
	release
	end

Rustline_EventScript_RadioCroftHint::
	buffernumberstring STR_VAR_1, VAR_RESULT
	goto_if_eq VAR_0x8005, 0, Rustline_EventScript_RadioCroftHint0
	goto_if_eq VAR_0x8005, 1, Rustline_EventScript_RadioCroftHint1
	goto_if_eq VAR_0x8005, 2, Rustline_EventScript_RadioCroftHint2
	goto_if_eq VAR_0x8005, 3, Rustline_EventScript_RadioCroftHint3
	goto_if_eq VAR_0x8005, 4, Rustline_EventScript_RadioCroftHint4
	release
	end

Rustline_EventScript_RadioCroftHint0::
	msgbox Rustline_Text_RadioCroftHint0, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftHint1::
	msgbox Rustline_Text_RadioCroftHint1, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftHint2::
	msgbox Rustline_Text_RadioCroftHint2, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftHint3::
	msgbox Rustline_Text_RadioCroftHint3, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftHint4::
	msgbox Rustline_Text_RadioCroftHint4, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftDone::
	msgbox Rustline_Text_RadioCroftDone, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_RadioCroftFull::
	msgbox Rustline_Text_RadioCroftFull, MSGBOX_DEFAULT
	release
	end

Rustline_Text_RadioCroftIntro:
	.string "CROFT: Hear that? Nothing. That's\n"
	.string "LANTERN 88, the PRESS's pirate\l"
	.string "station, coming through a dead\l"
	.string "set.\p"
	.string "Valve's cracked, coil's burnt,\n"
	.string "dial's gone, battery's flat, and\l"
	.string "some fool used my aerial as a\l"
	.string "washing line.\p"
	.string "Bring me a VALVE, a COIL, a DIAL,\n"
	.string "a BATTERY and an AERIAL, and I'll\l"
	.string "build you a set of your own.\p"
	.string "Folks along the road have bits.\n"
	.string "Ask around RUSTLINE's neighbours.\l"
	.string "Start at the OLD RAIL BRIDGE.$"

Rustline_Text_RadioCroftHint0:
	.string "CROFT: {STR_VAR_1} of the 5 parts\n"
	.string "so far. LINEMAN ROSS on the OLD\l"
	.string "RAIL BRIDGE has a VALVE.$"

Rustline_Text_RadioCroftHint1:
	.string "CROFT: {STR_VAR_1} of the 5 parts\n"
	.string "so far. WINDER ESME in THE KILN\l"
	.string "winds coils.$"

Rustline_Text_RadioCroftHint2:
	.string "CROFT: {STR_VAR_1} of the 5 parts\n"
	.string "so far. TINKER WYN in LANTERNROW\l"
	.string "keeps dials.$"

Rustline_Text_RadioCroftHint3:
	.string "CROFT: {STR_VAR_1} of the 5 parts\n"
	.string "so far. DOCKHAND BRUNO in the\l"
	.string "BRINEWORKS had a dry cell.$"

Rustline_Text_RadioCroftHint4:
	.string "CROFT: {STR_VAR_1} of the 5 parts\n"
	.string "so far. SIGNALMAN TEO on the\l"
	.string "SKYWAY can get an AERIAL.$"

Rustline_Text_RadioCroftBuild:
	.string "CROFT: All five! Give me a\n"
	.string "minute. ...Solder. ...Hush.\l"
	.string "...There.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CROFT turns the dial. A voice\n"
	.string "comes through the hiss:\l"
	.string "“...LANTERN 88...”\p"
	.string "CROFT: Ha! She lives! That one's\n"
	.string "yours. I've still got my old\l"
	.string "cabinet set.$"

Rustline_Text_RadioCroftBuilt:
	.string "CROFT: Keep it tuned. LANTERN 88\n"
	.string "changes its tune as things change\l"
	.string "out there. They always know\l"
	.string "first.$"

Rustline_Text_RadioCroftDone:
	.string "CROFT: Heard tonight's broadcast?\n"
	.string "The PRESS never sleeps. Neither\l"
	.string "do I, these days.$"

Rustline_Text_RadioCroftFull:
	.string "CROFT: No room in your bag for\n"
	.string "it. Make some space and come\l"
	.string "back.$"

@ <<< radio

@ >>> sirens (tools/ashen/gen_strays.py)
Rustline_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 0
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
Rustline_OnTransitionSirenEnd::
	return

Rustline_EventScript_Siren::
	lock
	setvar VAR_0x8004, 0
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_SirenOn
	msgbox Rustline_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_SirenNoCable
	msgbox Rustline_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Rustline_EventScript_SirenEnd
	setvar VAR_0x8004, 0
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_RUSTLINE
	addobject LOCALID_SIREN_RUSTLINE
	playse SE_PIN
	waitse
	msgbox Rustline_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_SirenNoCable::
	msgbox Rustline_Text_SirenNoCable, MSGBOX_DEFAULT
Rustline_EventScript_SirenEnd::
	release
	end

Rustline_EventScript_SirenOn::
	msgbox Rustline_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

Rustline_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

Rustline_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

Rustline_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

Rustline_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

Rustline_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the rail yard. It's waiting.$"

@ <<< sirens

@ >>> glass (tools/ashen/gen_strays.py)
Rustline_OnTransitionGlass::
	setvar VAR_0x8004, 0
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
Rustline_OnTransitionGlassEnd::
	return

Rustline_EventScript_Glass::
	lock
	msgbox Rustline_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox Rustline_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_RUSTLINE
	msgbox Rustline_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

Rustline_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

Rustline_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: a locomotive in\l"
	.string "lead and amber, its firebox a\l"
	.string "single red pane.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "ENGINE. O.”$"

Rustline_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> band (tools/ashen/gen_strays.py)
Rustline_OnTransitionBand::
	setvar VAR_0x8004, 1
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
Rustline_OnTransitionBandEnd::
	return

Rustline_EventScript_Band1::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_Band1Ask
	msgbox Rustline_Text_Band1Before, MSGBOX_DEFAULT
	release
	end

Rustline_EventScript_Band1Ask::
	msgbox Rustline_Text_Band1Ask, MSGBOX_DEFAULT
	msgbox Rustline_Text_Band1Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenBandSet
	playse SE_PIN
	msgbox Rustline_Text_Band1Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_RUSTLINE
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

Rustline_Text_Band1Before:
	.string "RUSS: You hear that whistle off\n"
	.string "the yard? That's the nearest I\l"
	.string "get to a cornet now.$"

Rustline_Text_Band1Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell RUSS that MAESTRO PIM in\n"
	.string "LANTERNROW is getting the CIVIC\l"
	.string "BAND back together.$"

Rustline_Text_Band1Join:
	.string "RUSS: One concert. For the names.\n"
	.string "...My lip's gone, but I can still\l"
	.string "find the notes. Tell PIM I'm in.$"

Rustline_Text_Band1Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RUSS went to dig out the CORNET.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
Rustline_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Rustline_EventScript_ClockStopped
	msgbox Rustline_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 1
	special AshenBitSet
	special AshenBufferClockTime
	msgbox Rustline_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

Rustline_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox Rustline_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

Rustline_EventScript_ClockStopped::
	msgbox Rustline_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

Rustline_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the yard clock.\n"
	.string "Its hands are stopped at 3:12,\l"
	.string "rusted where they stand.$"

Rustline_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

Rustline_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The yard clock\n"
	.string "of RUSTLINE is going again. It\l"
	.string "reads {STR_VAR_1}.$"

Rustline_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The yard clock of RUSTLINE ticks\n"
	.string "away. It reads {STR_VAR_1}.$"

@ <<< clocks

@ >>> treasure (tools/ashen/gen_strays.py)
Rustline_OnTransitionTreasure::
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Rustline_OnTransitionTreasureHide
	clearflag FLAG_TEMP_16
	return
Rustline_OnTransitionTreasureHide::
	setflag FLAG_TEMP_16
	return

Rustline_EventScript_TreasureScrap::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 0
	special AshenBitSet
	removeobject LOCALID_TREASURE_RUSTLINE
	setflag FLAG_TEMP_16
	msgbox Rustline_Text_TreasureScrap, MSGBOX_DEFAULT
	release
	end

Rustline_Text_TreasureScrap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel: a torn scrap\n"
	.string "of a hand-drawn map, smudged with\l"
	.string "soot.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It shows the OLD RAIL BRIDGE and\n"
	.string "an X: the OLD RAIL BRIDGE, 5\l"
	.string "paces south-east of the SIGNAL\l"
	.string "BOX on its island.$"

@ <<< treasure

@ >>> ashfall (tools/ashen/gen_strays.py)
Rustline_EventScript_OldWomanAshfall::
	msgbox Rustline_Text_OldWomanAshfall, MSGBOX_NPC
	end

Rustline_Text_OldWomanAshfall:
	.string "OLD WOMAN: The shuttle whistle\n"
	.string "used to blow at midnight. Tonight\l"
	.string "we stand on the platform at 03:12\l"
	.string "and nobody says a word.$"

@ <<< ashfall
