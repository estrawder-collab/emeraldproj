@ Ashen Requiem: Withered Walk (Route 117 layout). The flower road between Rustline and Gardenshade.

WitheredWalk_MapScripts::
	.byte 0

@ ---------------- trainers ----------------
WitheredWalk_EventScript_Derek::
	trainerbattle_single TRAINER_WITHERED_DEREK, WitheredWalk_Text_DerekIntro, WitheredWalk_Text_DerekDefeat
	msgbox WitheredWalk_Text_DerekPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Brandi::
	trainerbattle_single TRAINER_WITHERED_BRANDI, WitheredWalk_Text_BrandiIntro, WitheredWalk_Text_BrandiDefeat
	msgbox WitheredWalk_Text_BrandiPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Melina::
	trainerbattle_single TRAINER_WITHERED_MELINA, WitheredWalk_Text_MelinaIntro, WitheredWalk_Text_MelinaDefeat
	msgbox WitheredWalk_Text_MelinaPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Aisha::
	trainerbattle_single TRAINER_WITHERED_AISHA, WitheredWalk_Text_AishaIntro, WitheredWalk_Text_AishaDefeat
	msgbox WitheredWalk_Text_AishaPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people ----------------
WitheredWalk_EventScript_Gardener::
	msgbox WitheredWalk_Text_Gardener, MSGBOX_NPC
	end

WitheredWalk_EventScript_OldMan::
	msgbox WitheredWalk_Text_OldMan, MSGBOX_NPC
	end

WitheredWalk_EventScript_Girl::
	msgbox WitheredWalk_Text_Girl, MSGBOX_NPC
	end

@ ---------------- signs ----------------
WitheredWalk_EventScript_WestSign::
	msgbox WitheredWalk_Text_WestSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_EastSign::
	msgbox WitheredWalk_Text_EastSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_DayCareSign::
	msgbox WitheredWalk_Text_DayCareSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_DayCareDoor::
	msgbox WitheredWalk_Text_DayCareDoor, MSGBOX_SIGN
	end

@ ---------------- text ----------------
WitheredWalk_Text_DerekIntro:
	.string "HALCYON field team. I'm spraying\n"
	.string "the verges. You're in the way.$"

WitheredWalk_Text_DerekDefeat:
	.string "That's coming out of my\n"
	.string "overtime.$"

WitheredWalk_Text_DerekPost:
	.string "The spray? It's a fixative.\n"
	.string "Keeps the dust where it is.\p"
	.string "Why does dust need to stay put?\n"
	.string "Not my department.$"

WitheredWalk_Text_BrandiIntro:
	.string "I come out here to picnic where\n"
	.string "the flowers used to be. Battle?$"

WitheredWalk_Text_BrandiDefeat:
	.string "Oh, my lunch went flying...$"

WitheredWalk_Text_BrandiPost:
	.string "My grandma said this road was\n"
	.string "pink from end to end in spring.\p"
	.string "Now even the weeds come up\n"
	.string "brown.$"

WitheredWalk_Text_MelinaIntro:
	.string "I run this road every morning.\n"
	.string "Try to keep up!$"

WitheredWalk_Text_MelinaDefeat:
	.string "Out of breath... and out of\n"
	.string "POKéMON.$"

WitheredWalk_Text_MelinaPost:
	.string "I quit running the north loop.\n"
	.string "Past THE KILN, the air tastes\l"
	.string "like pennies.$"

WitheredWalk_Text_AishaIntro:
	.string "My fists are clean, my\n"
	.string "conscience too. Show me yours!$"

WitheredWalk_Text_AishaDefeat:
	.string "Hah! Good form!$"

WitheredWalk_Text_AishaPost:
	.string "HALCYON pays well to stand at\n"
	.string "checkpoints.\p"
	.string "I took the job for a week.\n"
	.string "I couldn't look anyone in the\l"
	.string "eye, so I quit.$"

WitheredWalk_Text_Gardener:
	.string "These beds were my life's work.\p"
	.string "Everything went brown in one\n"
	.string "night, after the CORE.\p"
	.string "HALCYON says it was smoke from\n"
	.string "the fire. But I never saw smoke\l"
	.string "come this way.$"

WitheredWalk_Text_OldMan:
	.string "I raised POKéMON eggs in that\n"
	.string "house for forty years.\p"
	.string "After the CORE, the eggs stopped\n"
	.string "hatching. I closed the doors.\p"
	.string "Some things you don't want to\n"
	.string "be right about.$"

WitheredWalk_Text_Girl:
	.string "The pond still has POKéMON in\n"
	.string "it! Water keeps things safe,\l"
	.string "maybe?$"

WitheredWalk_Text_WestSign:
	.string "WITHERED WALK\n"
	.string "{LEFT_ARROW} GARDENSHADE$"

WitheredWalk_Text_EastSign:
	.string "WITHERED WALK\n"
	.string "{RIGHT_ARROW} RUSTLINE$"

WitheredWalk_Text_DayCareSign:
	.string "POKéMON DAY CARE\p"
	.string "Someone has painted CLOSED\n"
	.string "across the sign.$"

WitheredWalk_Text_DayCareDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. A note in\n"
	.string "shaky handwriting is pinned to it:\p"
	.string "NO DROP-OFFS. NO EGGS.\n"
	.string "NOT SINCE THE CORE.\p"
	.string "If it's about your POKéMON,\n"
	.string "I'm out front.$"
