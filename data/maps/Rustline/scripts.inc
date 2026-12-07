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

@ ---------------- north roads (Gardenshade, next chapter) ----------------
Rustline_EventScript_GateGuard::
	lock
	faceplayer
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
	msgbox Rustline_Text_RailWorker, MSGBOX_NPC
	end

Rustline_EventScript_OldWoman::
	msgbox Rustline_Text_OldWoman, MSGBOX_NPC
	end

Rustline_EventScript_Kid::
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
	walk_fast_right
	walk_fast_right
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
	.string "HALCYON SECURITY: GARDENSHADE is\n"
	.string "under quarantine. Nobody goes\l"
	.string "north. Not without clearance.$"

Rustline_Text_GateGuardBadge:
	.string "HALCYON SECURITY: Two badges\n"
	.string "doesn't make you clearance.\p"
	.string "GARDENSHADE stays shut until the\n"
	.string "botanist signs off. Orders.$"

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
