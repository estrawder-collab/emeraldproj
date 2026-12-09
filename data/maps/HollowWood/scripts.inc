@ Ashen Requiem: Hollow Wood (Petalburg Woods layout). The dead forest in the middle of the Hollow Road.

HollowWood_MapScripts::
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
	.string "the tough ones! Like mine!$"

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
