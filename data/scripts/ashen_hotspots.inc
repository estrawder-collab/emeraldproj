@ Ashen Requiem: GEIGER HOTSPOTS and the DISTILLATION RIG (tools/ashen/gen_hotspots.py writes this file).

EventScript_AshenHotspot_01::
	setvar VAR_0x8004, 0
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_02::
	setvar VAR_0x8004, 1
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_03::
	setvar VAR_0x8004, 2
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_04::
	setvar VAR_0x8004, 3
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_05::
	setvar VAR_0x8004, 4
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_06::
	setvar VAR_0x8004, 5
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_07::
	setvar VAR_0x8004, 6
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_08::
	setvar VAR_0x8004, 7
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_09::
	setvar VAR_0x8004, 8
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_10::
	setvar VAR_0x8004, 9
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_11::
	setvar VAR_0x8004, 10
	goto EventScript_AshenHotspot

EventScript_AshenHotspot_12::
	setvar VAR_0x8004, 11
	goto EventScript_AshenHotspot

EventScript_AshenHotspot::
	lockall
	checkitem ITEM_DOWSING_MACHINE
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenHotspot_NoGeiger
	special AshenHotspotCheck
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenHotspot_Spent
	goto_if_eq VAR_RESULT, 2, EventScript_AshenHotspot_Storm
EventScript_AshenHotspot_Dig::
	playse SE_PIN
	msgbox Text_AshenHotspot_Clicks, MSGBOX_DEFAULT
	special AshenHotspotRoll
	goto_if_eq VAR_RESULT, 2, EventScript_AshenHotspot_Battle
	giveitem VAR_0x8005, VAR_0x8006
	releaseall
	end

EventScript_AshenHotspot_Battle::
	playse SE_M_DIG
	msgbox Text_AshenHotspot_Stirs, MSGBOX_DEFAULT
	dowildbattle
	releaseall
	end

EventScript_AshenHotspot_Storm::
	msgbox Text_AshenHotspot_Storm, MSGBOX_DEFAULT
	goto EventScript_AshenHotspot_Dig

EventScript_AshenHotspot_Spent::
	msgbox Text_AshenHotspot_Spent, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenHotspot_NoGeiger::
	msgbox Text_AshenHotspot_NoGeiger, MSGBOX_DEFAULT
	releaseall
	end

Text_AshenHotspot_Clicks:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The GEIGER COUNTER clicks\n"
	.string "furiously beneath the caked ash!$"


Text_AshenHotspot_Stirs:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Something under the ash stirs...\n"
	.string "and it isn't happy to be dug up!$"


Text_AshenHotspot_Storm:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The storm has stirred the ash.\n"
	.string "The GEIGER COUNTER picks the\l"
	.string "trace up again.$"


Text_AshenHotspot_Spent:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ash here is cold and inert.\n"
	.string "The GEIGER COUNTER stays silent.$"


Text_AshenHotspot_NoGeiger:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ash here feels warm\n"
	.string "underfoot. Something might be\l"
	.string "buried in it.$"


EventScript_AshenDistiller::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 11, EventScript_AshenDistiller_Early
	checkitem ITEM_FIELD_STILL
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenDistiller_Rig
	msgbox Text_AshenDistiller_Intro, MSGBOX_DEFAULT
	giveitem ITEM_FIELD_STILL
	msgbox Text_AshenDistiller_Recipes, MSGBOX_DEFAULT
EventScript_AshenDistiller_Rig::
	call EventScript_AshenRigMenu
	release
	end

EventScript_AshenDistiller_Early::
	msgbox Text_AshenDistiller_Early, MSGBOX_DEFAULT
	release
	end

@ the FIELD STILL key item runs this (item_use.c)
EventScript_DistillationRig::
	lockall
	call EventScript_AshenRigMenu
	releaseall
	end

EventScript_AshenRigMenu::
	special AshenRigPushRecipes
	goto_if_eq VAR_RESULT, 0, EventScript_AshenRig_Nothing
	message Text_AshenRig_Which
	waitmessage
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_AshenRig_Cancel
	goto_if_eq VAR_RESULT, 9, EventScript_AshenRig_Catalyst
	copyvar VAR_0x8004, VAR_RESULT
	special AshenRigMake
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRig_Nothing
	playse SE_M_BUBBLE3
	msgbox Text_AshenRig_Bubbles, MSGBOX_DEFAULT
	giveitem VAR_0x8005
	return

EventScript_AshenRig_Catalyst::
	msgbox Text_AshenRig_CatalystWho, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, EventScript_AshenRig_Cancel
	special TryInfusePartyMonGigantamax
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRig_CatalystNo
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	playse SE_M_MEGA_KICK
	msgbox Text_AshenRig_CatalystYes, MSGBOX_DEFAULT
	return

EventScript_AshenRig_CatalystNo::
	msgbox Text_AshenRig_CatalystNo, MSGBOX_DEFAULT
	return

EventScript_AshenRig_Nothing::
	msgbox Text_AshenRig_Nothing, MSGBOX_DEFAULT
	return

EventScript_AshenRig_Cancel::
	return

Text_AshenDistiller_Early:
	.string "DISTILLER: The still runs on ash.\n"
	.string "Radioactive ash. Nobody here has\l"
	.string "brought me any worth boiling yet.$"


Text_AshenDistiller_Intro:
	.string "DISTILLER: A GEIGER COUNTER on\n"
	.string "your belt? Then you'll be finding\l"
	.string "ash candy. Don't eat it raw. Boil\l"
	.string "it down.\p"
	.string "Here, take my spare FIELD STILL.\n"
	.string "It folds into a pack. Set it up\l"
	.string "anywhere.$"


Text_AshenDistiller_Recipes:
	.string "DISTILLER: Two candies and a\n"
	.string "TAMATO BERRY make a RAD STIM.\l"
	.string "Three and FRESH WATER, a RAD\l"
	.string "TONIC. Five and a HARD STONE, a\l"
	.string "CORE SHARD.\p"
	.string "Three MOLTEN candies over a CORE\n"
	.string "SHARD makes a catalyst. It wakes\l"
	.string "the giant in a POKéMON that has\l"
	.string "one.$"


Text_AshenRig_Which:
	.string "The rig hisses. Which batch?$"


Text_AshenRig_Bubbles:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ash boils down to a thick,\n"
	.string "glowing residue...$"


Text_AshenRig_Nothing:
	.string "You don't have the makings of\n"
	.string "anything. Ash candy and a second\l"
	.string "ingredient: see the recipe card.$"


Text_AshenRig_CatalystWho:
	.string "Which POKéMON takes the catalyst?$"


Text_AshenRig_CatalystYes:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{STR_VAR_1} drinks in the glow.\n"
	.string "It can Gigantamax now!$"


Text_AshenRig_CatalystNo:
	.string "It won't take. It needs a POKéMON\n"
	.string "with a Gigantamax form that\l"
	.string "doesn't have it yet.$"


