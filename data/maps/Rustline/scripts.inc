@ Ashen Requiem: Rustline, the rail-yard district (Mauville layout). Badge 2 town.

Rustline_MapScripts::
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
	.string "coming the night of 03:12. I\l"
	.string "still check, out of habit.$"

@ <<< last post
