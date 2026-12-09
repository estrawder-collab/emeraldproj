@ Ashen Requiem: Hollow Road (Route 104 layout). Mourners' road from the Brineworks down to the Old Quarter;
@ the middle runs through Hollow Wood (Petalburg Woods).

HollowRoad_MapScripts::
	.byte 0

HollowRoad_EventScript_Ivan::
	trainerbattle_single TRAINER_HOLLOW_IVAN, HollowRoad_Text_IvanIntro, HollowRoad_Text_IvanDefeat
	msgbox HollowRoad_Text_IvanPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Darian::
	trainerbattle_single TRAINER_HOLLOW_DARIAN, HollowRoad_Text_DarianIntro, HollowRoad_Text_DarianDefeat
	msgbox HollowRoad_Text_DarianPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Billy::
	trainerbattle_single TRAINER_HOLLOW_BILLY, HollowRoad_Text_BillyIntro, HollowRoad_Text_BillyDefeat
	msgbox HollowRoad_Text_BillyPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Mourner::
	msgbox HollowRoad_Text_Mourner, MSGBOX_NPC
	end

HollowRoad_EventScript_Gravedigger::
	msgbox HollowRoad_Text_Gravedigger, MSGBOX_NPC
	end

HollowRoad_EventScript_Girl::
	msgbox HollowRoad_Text_Girl, MSGBOX_NPC
	end

HollowRoad_EventScript_Pilgrim::
	msgbox HollowRoad_Text_Pilgrim, MSGBOX_NPC
	end

HollowRoad_EventScript_ShutShop::
	msgbox HollowRoad_Text_ShutShop, MSGBOX_SIGN
	end

HollowRoad_EventScript_BoardedHouse::
	msgbox HollowRoad_Text_BoardedHouse, MSGBOX_SIGN
	end

HollowRoad_EventScript_WoodSign::
	msgbox HollowRoad_Text_WoodSign, MSGBOX_SIGN
	end

HollowRoad_EventScript_NorthSign::
	msgbox HollowRoad_Text_NorthSign, MSGBOX_SIGN
	end

HollowRoad_EventScript_SouthSign::
	msgbox HollowRoad_Text_SouthSign, MSGBOX_SIGN
	end

HollowRoad_Text_IvanIntro:
	.string "Nothing bites in the canal anymore.\n"
	.string "Except my POKéMON!$"

HollowRoad_Text_IvanDefeat:
	.string "Line snapped.$"

HollowRoad_Text_IvanPost:
	.string "I fish for the quiet. The fish\n"
	.string "left years ago.$"

HollowRoad_Text_DarianIntro:
	.string "The dead walk this road at night.\n"
	.string "So do I. Hehehe...$"

HollowRoad_Text_DarianDefeat:
	.string "Spooked...$"

HollowRoad_Text_DarianPost:
	.string "Every grave in the OLD QUARTER\n"
	.string "has a date on it. Half of them\l"
	.string "have the same date.$"

HollowRoad_Text_BillyIntro:
	.string "I'm not scared of the woods! I'm\n"
	.string "not! Battle me to prove it!$"

HollowRoad_Text_BillyDefeat:
	.string "Okay, maybe I'm a little scared.$"

HollowRoad_Text_BillyPost:
	.string "The wood used to be green. My\n"
	.string "grandpa says so. I don't believe\l"
	.string "him.$"

HollowRoad_Text_Mourner:
	.string "I'm walking to the OLD QUARTER to\n"
	.string "light a candle. Every year, on the\l"
	.string "night of the CORE.\p"
	.string "FATHER OSRIC keeps the candles lit\n"
	.string "the rest of the year.$"

HollowRoad_Text_Gravedigger:
	.string "I dig graves in the OLD QUARTER.\n"
	.string "Steady work since the CORE.\p"
	.string "Lately the COVENANT's been digging\n"
	.string "too. Down, under the ossuary.$"

HollowRoad_Text_Girl:
	.string "The sea used to be blue here.\n"
	.string "Now it's the color of tea.$"

HollowRoad_Text_Pilgrim:
	.string "Pilgrims walk from all over the\n"
	.string "city to the cathedral.\p"
	.string "Some never walk back. They join\n"
	.string "the COVENANT instead.$"

HollowRoad_Text_ShutShop:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A flower shop. The window is full\n"
	.string "of dry, grey stems.$"

HollowRoad_Text_BoardedHouse:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sailor's cottage, boarded up.\n"
	.string "A note says: GONE TO SEA. NO SEA.$"

HollowRoad_Text_WoodSign:
	.string "HOLLOW WOOD\n"
	.string "Stay on the path.$"

HollowRoad_Text_NorthSign:
	.string "HOLLOW ROAD\n"
	.string "{UP_ARROW} BRINEWORKS$"

HollowRoad_Text_SouthSign:
	.string "HOLLOW ROAD\n"
	.string "{RIGHT_ARROW} OLD QUARTER$"
