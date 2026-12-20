@ Ashen Requiem: THE NIGHT SCHOOL (tools/ashen/gen_school.py). VAR_ASHEN_SCHOOL: passed 0-5, graduated 14, met 15.

EventScript_AshenSchool::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSchoolDone
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSchoolNext
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox AshenSchool_TextIntro, MSGBOX_DEFAULT
EventScript_AshenSchoolNext::
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer0
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer1
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer3
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer4
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSchoolOffer5
	goto EventScript_AshenSchoolGraduate

EventScript_AshenSchoolOffer0::
	goto_if_lt VAR_ASHEN_STORY, 21, EventScript_AshenSchoolLocked0
	msgbox AshenSchool_TextOffer0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL0Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL0Q0A0, AshenSchool_TextL0Q0A1, AshenSchool_TextL0Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong0_0
	message AshenSchool_TextL0Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL0Q1A0, AshenSchool_TextL0Q1A1, AshenSchool_TextL0Q1A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong0_1
	message AshenSchool_TextL0Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL0Q2A0, AshenSchool_TextL0Q2A1, AshenSchool_TextL0Q2A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong0_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 0
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass0, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	msgbox AshenSchool_TextSeeYou, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLocked0::
	msgbox AshenSchool_TextLocked0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong0_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong0_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong0_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong0_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong0_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong0_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolOffer1::
	goto_if_lt VAR_ASHEN_STORY, 23, EventScript_AshenSchoolLocked1
	msgbox AshenSchool_TextOffer1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL1Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL1Q0A0, AshenSchool_TextL1Q0A1, AshenSchool_TextL1Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong1_0
	message AshenSchool_TextL1Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL1Q1A0, AshenSchool_TextL1Q1A1, AshenSchool_TextL1Q1A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong1_1
	message AshenSchool_TextL1Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL1Q2A0, AshenSchool_TextL1Q2A1, AshenSchool_TextL1Q2A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong1_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 1
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass1, MSGBOX_DEFAULT
	giveitem ITEM_PP_UP, 2
	msgbox AshenSchool_TextSeeYou, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLocked1::
	msgbox AshenSchool_TextLocked1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong1_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong1_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong1_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong1_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong1_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong1_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolOffer2::
	goto_if_lt VAR_ASHEN_STORY, 26, EventScript_AshenSchoolLocked2
	msgbox AshenSchool_TextOffer2, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL2Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL2Q0A0, AshenSchool_TextL2Q0A1, AshenSchool_TextL2Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong2_0
	message AshenSchool_TextL2Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL2Q1A0, AshenSchool_TextL2Q1A1, AshenSchool_TextL2Q1A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong2_1
	message AshenSchool_TextL2Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL2Q2A0, AshenSchool_TextL2Q2A1, AshenSchool_TextL2Q2A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong2_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 2
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass2, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	msgbox AshenSchool_TextSeeYou, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLocked2::
	msgbox AshenSchool_TextLocked2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong2_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong2_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong2_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong2_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong2_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong2_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolOffer3::
	goto_if_lt VAR_ASHEN_STORY, 30, EventScript_AshenSchoolLocked3
	msgbox AshenSchool_TextOffer3, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL3Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL3Q0A0, AshenSchool_TextL3Q0A1, AshenSchool_TextL3Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong3_0
	message AshenSchool_TextL3Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL3Q1A0, AshenSchool_TextL3Q1A1, AshenSchool_TextL3Q1A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong3_1
	message AshenSchool_TextL3Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL3Q2A0, AshenSchool_TextL3Q2A1, AshenSchool_TextL3Q2A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong3_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 3
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass3, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 3
	msgbox AshenSchool_TextSeeYou, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLocked3::
	msgbox AshenSchool_TextLocked3, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong3_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong3_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong3_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong3_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong3_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong3_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolOffer4::
	goto_if_lt VAR_ASHEN_STORY, 34, EventScript_AshenSchoolLocked4
	msgbox AshenSchool_TextOffer4, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL4Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL4Q0A0, AshenSchool_TextL4Q0A1, AshenSchool_TextL4Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong4_0
	message AshenSchool_TextL4Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL4Q1A0, AshenSchool_TextL4Q1A1, AshenSchool_TextL4Q1A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong4_1
	message AshenSchool_TextL4Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL4Q2A0, AshenSchool_TextL4Q2A1, AshenSchool_TextL4Q2A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong4_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 4
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass4, MSGBOX_DEFAULT
	giveitem ITEM_BOTTLE_CAP
	msgbox AshenSchool_TextSeeYou, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLocked4::
	msgbox AshenSchool_TextLocked4, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong4_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong4_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong4_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong4_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong4_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong4_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolOffer5::
	goto_if_lt VAR_ASHEN_STORY, 36, EventScript_AshenSchoolLocked5
	msgbox AshenSchool_TextOffer5, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSchoolLater
	message AshenSchool_TextL5Q0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL5Q0A0, AshenSchool_TextL5Q0A1, AshenSchool_TextL5Q0A2
	goto_if_ne VAR_RESULT, 1, EventScript_AshenSchoolWrong5_0
	message AshenSchool_TextL5Q1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL5Q1A0, AshenSchool_TextL5Q1A1, AshenSchool_TextL5Q1A2
	goto_if_ne VAR_RESULT, 2, EventScript_AshenSchoolWrong5_1
	message AshenSchool_TextL5Q2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, AshenSchool_TextL5Q2A0, AshenSchool_TextL5Q2A1, AshenSchool_TextL5Q2A2
	goto_if_ne VAR_RESULT, 0, EventScript_AshenSchoolWrong5_2
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 5
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenSchool_TextPass5, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
	goto EventScript_AshenSchoolNext

EventScript_AshenSchoolLocked5::
	msgbox AshenSchool_TextLocked5, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong5_0::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong5_0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong5_1::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong5_1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolWrong5_2::
	playse SE_FAILURE
	msgbox AshenSchool_TextWrong5_2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolLater::
	msgbox AshenSchool_TextLater, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolGraduate::
	msgbox AshenSchool_TextGraduate, MSGBOX_DEFAULT
	givemon SPECIES_PORYGON, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_AshenSchoolNoRoom
	setvar VAR_0x8005, VAR_ASHEN_SCHOOL
	setvar VAR_0x8004, 14
	special AshenBitSet
	playfanfare MUS_OBTAIN_ITEM
	message AshenSchool_TextGotPorygon
	waitmessage
	waitfanfare
	giveitem ITEM_UPGRADE
	msgbox AshenSchool_TextBye, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolNoRoom::
	msgbox AshenSchool_TextNoRoom, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSchoolDone::
	msgbox AshenSchool_TextDone, MSGBOX_DEFAULT
	release
	end

AshenSchool_TextIntro:
	.string "ADAEZE: Oh! A new face. Sit, sit.\n"
	.string "Anywhere but the third crate, it\l"
	.string "wobbles.\p"
	.string "ADAEZE: The BRINEWORKS school\n"
	.string "burned with everything else. So\l"
	.string "now we have night school, here,\l"
	.string "after the shifts.\p"
	.string "ADAEZE: Kids, dockers, anyone who\n"
	.string "wants to learn how a battle\l"
	.string "really works. Six lessons. Pass\l"
	.string "all six and you graduate.$"
AshenSchool_TextOffer0:
	.string "ADAEZE: Lesson 1: TYPES. Three\n"
	.string "questions, all three right to\l"
	.string "pass. Ready?$"
AshenSchool_TextL0Q0:
	.string "ADAEZE: FIRE moves on a GRASS\n"
	.string "POKeMON hit...$"
AshenSchool_TextL0Q0A0:
	.string "Half as hard$"

AshenSchool_TextL0Q0A1:
	.string "Twice as hard$"

AshenSchool_TextL0Q0A2:
	.string "Not at all$"

AshenSchool_TextWrong0_0:
	.string "ADAEZE: Not quite. FIRE burns\n"
	.string "GRASS: twice the damage.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL0Q1:
	.string "ADAEZE: What can't a NORMAL move\n"
	.string "touch at all?$"
AshenSchool_TextL0Q1A0:
	.string "ROCK$"

AshenSchool_TextL0Q1A1:
	.string "STEEL$"

AshenSchool_TextL0Q1A2:
	.string "GHOST$"

AshenSchool_TextWrong0_1:
	.string "ADAEZE: Not quite. GHOSTS can't\n"
	.string "be touched by NORMAL moves. ROCK\l"
	.string "and STEEL only take half.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL0Q2:
	.string "ADAEZE: ELECTRIC moves on a\n"
	.string "GROUND type do...$"
AshenSchool_TextL0Q2A0:
	.string "No damage$"

AshenSchool_TextL0Q2A1:
	.string "Double$"

AshenSchool_TextL0Q2A2:
	.string "Half$"

AshenSchool_TextWrong0_2:
	.string "ADAEZE: Not quite. GROUND soaks\n"
	.string "up ELECTRIC moves completely.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass0:
	.string "ADAEZE: Three for three! Lesson 1\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked0:
	.string "ADAEZE: Class starts once you've\n"
	.string "settled in down here.$"
AshenSchool_TextOffer1:
	.string "ADAEZE: Lesson 2: STATUS. Three\n"
	.string "questions, all three right to\l"
	.string "pass. Ready?$"
AshenSchool_TextL1Q0:
	.string "ADAEZE: Which status chips HP AND\n"
	.string "halves ATTACK?$"
AshenSchool_TextL1Q0A0:
	.string "Poison$"

AshenSchool_TextL1Q0A1:
	.string "Burn$"

AshenSchool_TextL1Q0A2:
	.string "Paralysis$"

AshenSchool_TextWrong1_0:
	.string "ADAEZE: Not quite. A burn hurts\n"
	.string "every turn and halves physical\l"
	.string "ATTACK.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL1Q1:
	.string "ADAEZE: Bad poison (TOXIC)\n"
	.string "hurts...$"
AshenSchool_TextL1Q1A0:
	.string "More each turn$"

AshenSchool_TextL1Q1A1:
	.string "Less each turn$"

AshenSchool_TextL1Q1A2:
	.string "Same each turn$"

AshenSchool_TextWrong1_1:
	.string "ADAEZE: Not quite. TOXIC gets\n"
	.string "worse every turn it stays in.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL1Q2:
	.string "ADAEZE: Which type can never be\n"
	.string "burned?$"
AshenSchool_TextL1Q2A0:
	.string "WATER$"

AshenSchool_TextL1Q2A1:
	.string "GRASS$"

AshenSchool_TextL1Q2A2:
	.string "FIRE$"

AshenSchool_TextWrong1_2:
	.string "ADAEZE: Not quite. FIRE types\n"
	.string "can't be burned. Down here we\l"
	.string "noticed.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass1:
	.string "ADAEZE: Three for three! Lesson 2\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked1:
	.string "ADAEZE: Lesson 2 is STATUS. Come\n"
	.string "back after the BRINEWORKS gym,\l"
	.string "it'll make more sense then.$"
AshenSchool_TextOffer2:
	.string "ADAEZE: Lesson 3: WEATHER AND\n"
	.string "TERRAIN. Three questions, all\l"
	.string "three right to pass. Ready?$"
AshenSchool_TextL2Q0:
	.string "ADAEZE: In the rain, WATER moves\n"
	.string "get...$"
AshenSchool_TextL2Q0A0:
	.string "Weaker$"

AshenSchool_TextL2Q0A1:
	.string "Stronger$"

AshenSchool_TextL2Q0A2:
	.string "No change$"

AshenSchool_TextWrong2_0:
	.string "ADAEZE: Not quite. Rain powers\n"
	.string "WATER moves up and FIRE moves\l"
	.string "down.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL2Q1:
	.string "ADAEZE: THUNDER, used in the\n"
	.string "rain...$"
AshenSchool_TextL2Q1A0:
	.string "Always misses$"

AshenSchool_TextL2Q1A1:
	.string "Hits twice$"

AshenSchool_TextL2Q1A2:
	.string "Never misses$"

AshenSchool_TextWrong2_1:
	.string "ADAEZE: Not quite. In rain\n"
	.string "THUNDER never misses. HURRICANE\l"
	.string "too.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL2Q2:
	.string "ADAEZE: Which TERRAIN powers up\n"
	.string "GRASS moves?$"
AshenSchool_TextL2Q2A0:
	.string "Grassy$"

AshenSchool_TextL2Q2A1:
	.string "Misty$"

AshenSchool_TextL2Q2A2:
	.string "Psychic$"

AshenSchool_TextWrong2_2:
	.string "ADAEZE: Not quite. GRASSY\n"
	.string "TERRAIN. FERN's whole gym runs on\l"
	.string "it.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass2:
	.string "ADAEZE: Three for three! Lesson 3\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked2:
	.string "ADAEZE: Lesson 3 is WEATHER AND\n"
	.string "TERRAIN. Come back after the OLD\l"
	.string "QUARTER's cathedral, it'll make\l"
	.string "more sense then.$"
AshenSchool_TextOffer3:
	.string "ADAEZE: Lesson 4: THE ASH ITEMS.\n"
	.string "Three questions, all three right\l"
	.string "to pass. Ready?$"
AshenSchool_TextL3Q0:
	.string "ADAEZE: A CORE SHARD powers moves\n"
	.string "up, but...$"
AshenSchool_TextL3Q0A0:
	.string "Drops SPEED$"

AshenSchool_TextL3Q0A1:
	.string "Burns its holder$"

AshenSchool_TextL3Q0A2:
	.string "Breaks$"

AshenSchool_TextWrong3_0:
	.string "ADAEZE: Not quite. A CORE SHARD\n"
	.string "burns its holder every turn. The\l"
	.string "hotter the shard, the worse.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL3Q1:
	.string "ADAEZE: Which ABILITY stops the\n"
	.string "CORE SHARD burn?$"
AshenSchool_TextL3Q1A0:
	.string "LEVITATE$"

AshenSchool_TextL3Q1A1:
	.string "INTIMIDATE$"

AshenSchool_TextL3Q1A2:
	.string "MAGIC GUARD$"

AshenSchool_TextWrong3_1:
	.string "ADAEZE: Not quite. MAGIC GUARD:\n"
	.string "only direct hits hurt it.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL3Q2:
	.string "ADAEZE: ASH CANDY gives Exp.,\n"
	.string "but...$"
AshenSchool_TextL3Q2A0:
	.string "It scars an IV$"

AshenSchool_TextL3Q2A1:
	.string "It lowers level$"

AshenSchool_TextL3Q2A2:
	.string "It eats a move$"

AshenSchool_TextWrong3_2:
	.string "ADAEZE: Not quite. Every ASH\n"
	.string "CANDY scars one of the POKeMON's\l"
	.string "IVs. Nothing from the CORE comes\l"
	.string "free.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass3:
	.string "ADAEZE: Three for three! Lesson 4\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked3:
	.string "ADAEZE: Lesson 4 is THE ASH\n"
	.string "ITEMS. Come back after the\l"
	.string "SKYWAY, it'll make more sense\l"
	.string "then.$"
AshenSchool_TextOffer4:
	.string "ADAEZE: Lesson 5: SPEED AND\n"
	.string "ROOMS. Three questions, all three\l"
	.string "right to pass. Ready?$"
AshenSchool_TextL4Q0:
	.string "ADAEZE: Under TRICK ROOM, who\n"
	.string "moves first?$"
AshenSchool_TextL4Q0A0:
	.string "The fastest$"

AshenSchool_TextL4Q0A1:
	.string "The slowest$"

AshenSchool_TextL4Q0A2:
	.string "The heaviest$"

AshenSchool_TextWrong4_0:
	.string "ADAEZE: Not quite. TRICK ROOM\n"
	.string "turns SPEED upside down: slowest\l"
	.string "first.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL4Q1:
	.string "ADAEZE: TAILWIND doubles SPEED\n"
	.string "for...$"
AshenSchool_TextL4Q1A0:
	.string "Both sides$"

AshenSchool_TextL4Q1A1:
	.string "The foe$"

AshenSchool_TextL4Q1A2:
	.string "Your side$"

AshenSchool_TextWrong4_1:
	.string "ADAEZE: Not quite. TAILWIND blows\n"
	.string "for your side only, for a few\l"
	.string "turns.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL4Q2:
	.string "ADAEZE: QUICK ATTACK goes first\n"
	.string "thanks to its...$"
AshenSchool_TextL4Q2A0:
	.string "Priority$"

AshenSchool_TextL4Q2A1:
	.string "Power$"

AshenSchool_TextL4Q2A2:
	.string "Accuracy$"

AshenSchool_TextWrong4_2:
	.string "ADAEZE: Not quite. Priority. A +1\n"
	.string "move goes before any normal move,\l"
	.string "whatever the SPEED.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass4:
	.string "ADAEZE: Three for three! Lesson 5\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked4:
	.string "ADAEZE: Lesson 5 is SPEED AND\n"
	.string "ROOMS. Come back after the SPIRE,\l"
	.string "it'll make more sense then.$"
AshenSchool_TextOffer5:
	.string "ADAEZE: Lesson 6: THE WHOLE\n"
	.string "CHART. Three questions, all three\l"
	.string "right to pass. Ready?$"
AshenSchool_TextL5Q0:
	.string "ADAEZE: Which type takes no\n"
	.string "damage from DRAGON?$"
AshenSchool_TextL5Q0A0:
	.string "STEEL$"

AshenSchool_TextL5Q0A1:
	.string "FAIRY$"

AshenSchool_TextL5Q0A2:
	.string "ICE$"

AshenSchool_TextWrong5_0:
	.string "ADAEZE: Not quite. FAIRY types\n"
	.string "shrug off DRAGON moves\l"
	.string "completely.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL5Q1:
	.string "ADAEZE: PSYCHIC moves on a DARK\n"
	.string "type do...$"
AshenSchool_TextL5Q1A0:
	.string "Double$"

AshenSchool_TextL5Q1A1:
	.string "Half$"

AshenSchool_TextL5Q1A2:
	.string "No damage$"

AshenSchool_TextWrong5_1:
	.string "ADAEZE: Not quite. DARK types\n"
	.string "can't be read. PSYCHIC moves do\l"
	.string "nothing.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextL5Q2:
	.string "ADAEZE: STEEL is weak to FIRE,\n"
	.string "FIGHTING and...$"
AshenSchool_TextL5Q2A0:
	.string "GROUND$"

AshenSchool_TextL5Q2A1:
	.string "WATER$"

AshenSchool_TextL5Q2A2:
	.string "ELECTRIC$"

AshenSchool_TextWrong5_2:
	.string "ADAEZE: Not quite. GROUND. Three\n"
	.string "weaknesses, and it resists almost\l"
	.string "everything else.\p"
	.string "ADAEZE: Sit the lesson again\n"
	.string "whenever you like. Nobody fails\l"
	.string "my class, they just stay longer.$"
AshenSchool_TextPass5:
	.string "ADAEZE: Three for three! Lesson 6\n"
	.string "passed.\p"
	.string "ADAEZE: The school fund still\n"
	.string "pays out prizes. Small ones.\l"
	.string "Here.$"
AshenSchool_TextLocked5:
	.string "ADAEZE: Lesson 6 is THE WHOLE\n"
	.string "CHART. Come back after the CORE,\l"
	.string "it'll make more sense then.$"
AshenSchool_TextSeeYou:
	.string "ADAEZE: Same crate, next lesson.\n"
	.string "I'll be here.$"
AshenSchool_TextLater:
	.string "ADAEZE: No rush. The chalk keeps.$"
AshenSchool_TextGraduate:
	.string "ADAEZE: All six lessons. You know\n"
	.string "the chart better than half the\l"
	.string "gym leaders I've met.\p"
	.string "ADAEZE: Here. A diploma, chalk on\n"
	.string "a slate. And one more thing...\p"
	.string "ADAEZE: This PORYGON ran the\n"
	.string "school's old computer. The\l"
	.string "computer burned. PORYGON didn't.\p"
	.string "ADAEZE: It's been bored ever\n"
	.string "since. Take it out into the\l"
	.string "world.$"
AshenSchool_TextGotPorygon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The school's PORYGON joined you!$"
AshenSchool_TextBye:
	.string "ADAEZE: That UP-GRADE was the\n"
	.string "computer's last part. Use it from\l"
	.string "your bag and see what PORYGON\l"
	.string "does with it.$"
AshenSchool_TextNoRoom:
	.string "ADAEZE: Your team's full. Make a\n"
	.string "space and come back for your\l"
	.string "prize.$"
AshenSchool_TextDone:
	.string "ADAEZE: My best student! The kids\n"
	.string "still ask about you. Go easy on\l"
	.string "the gym leaders.$"
