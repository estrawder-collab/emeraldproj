@ Ashen Requiem: Hollow Wood (Petalburg Woods layout). The dead forest in the middle of the Hollow Road.

HollowWood_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HollowWood_OnTransitionStray
	.byte 0

HollowWood_EventScript_Lyle::
	trainerbattle_single TRAINER_HOLLOW_WOOD_LYLE, HollowWood_Text_LyleIntro, HollowWood_Text_LyleDefeat
	msgbox HollowWood_Text_LylePost, MSGBOX_AUTOCLOSE
	end

HollowWood_EventScript_Scout::
	trainerbattle_single TRAINER_HOLLOW_WOOD_SCOUT, HollowWood_Text_ScoutIntro, HollowWood_Text_ScoutDefeat
	msgbox HollowWood_Text_ScoutPost, MSGBOX_AUTOCLOSE
	end

HollowWood_EventScript_Hermit::
	msgbox HollowWood_Text_Hermit, MSGBOX_NPC
	end

HollowWood_EventScript_Boy::
	msgbox HollowWood_Text_Boy, MSGBOX_NPC
	end

HollowWood_EventScript_Sign1::
	msgbox HollowWood_Text_Sign1, MSGBOX_SIGN
	end

HollowWood_EventScript_Sign2::
	msgbox HollowWood_Text_Sign2, MSGBOX_SIGN
	end

HollowWood_Text_LyleIntro:
	.string "The only bugs left in here are\n"
	.string "the ones tough enough to live in\l"
	.string "ash. Like mine!$"

HollowWood_Text_LyleDefeat:
	.string "Not tough enough...$"

HollowWood_Text_LylePost:
	.string "Mushroom POKéMON love dead wood.\n"
	.string "There's a LOT of dead wood.$"

HollowWood_Text_ScoutIntro:
	.string "COVENANT: SISTER MAELIS said to\n"
	.string "let you pass.\p"
	.string "She didn't say I couldn't test\n"
	.string "you first.$"

HollowWood_Text_ScoutDefeat:
	.string "COVENANT: You'll do.$"

HollowWood_Text_ScoutPost:
	.string "COVENANT: The ossuary door, in\n"
	.string "the OLD QUARTER. She waits below.$"

HollowWood_Text_Hermit:
	.string "I've lived in this wood for fifty\n"
	.string "years. Watched it die in one\l"
	.string "night.\p"
	.string "The leaves fell like snow. Grey\n"
	.string "snow. And then they never grew\l"
	.string "back.$"

HollowWood_Text_Boy:
	.string "I got lost in here once. A\n"
	.string "COVENANT lady walked me out.\p"
	.string "She was nice. She said the whole\n"
	.string "city is lost.$"

HollowWood_Text_Sign1:
	.string "HOLLOW WOOD\n"
	.string "{DOWN_ARROW} HOLLOW ROAD SOUTH$"

HollowWood_Text_Sign2:
	.string "HOLLOW WOOD\n"
	.string "{UP_ARROW} HOLLOW ROAD NORTH$"

@ >>> strays (tools/ashen/gen_strays.py)
HollowWood_OnTransitionStray::
	setvar VAR_0x8004, 3
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
HollowWood_OnTransitionStrayEnd::
	return

HollowWood_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_EEVEE, CRY_MODE_NORMAL
	msgbox HollowWood_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox HollowWood_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_EventScript_StrayNoTags
	msgbox HollowWood_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_HOLLOW_WOOD
	msgbox HollowWood_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_StrayNoTags::
	msgbox HollowWood_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An EEVEE, thin, its tail matted\n"
	.string "with ash. It looks at you like it\l"
	.string "has been waiting for someone.$"

HollowWood_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“PIP. If found, the KESTREL\l"
	.string "family, house 4, OLD CINDERHALL.”$"

HollowWood_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

HollowWood_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PIP sniffs the tag, looks at you,\n"
	.string "and sets off down the road toward\l"
	.string "SALTGATE.$"

HollowWood_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays
