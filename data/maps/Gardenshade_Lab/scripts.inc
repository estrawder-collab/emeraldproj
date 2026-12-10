@ Ashen Requiem: Okonkwo Botanical Lab (Wanda's house layout). Fern explains the plants died of radiation.

Gardenshade_Lab_MapScripts::
	.byte 0

Gardenshade_Lab_EventScript_Fern::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_SOIL_REPORT, Gardenshade_Lab_EventScript_FernAfter
	msgbox Gardenshade_Lab_Text_FernExplains, MSGBOX_DEFAULT
	special BufferPlayerSurnameWithArticle
	msgbox Gardenshade_Lab_Text_FernSurname, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_ReceivedReport
	waitfanfare
	waitmessage
	setflag FLAG_RECEIVED_SOIL_REPORT
	setvar VAR_ASHEN_STORY, 11
	msgbox Gardenshade_Lab_Text_FernKiln, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_FernAfter::
	call Gardenshade_Gym_EventScript_GiveMachete
	msgbox Gardenshade_Lab_Text_FernAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_Assistant::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, Gardenshade_Lab_EventScript_AssistantAfter
	msgbox Gardenshade_Lab_Text_Assistant, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_AssistantAfter::
	msgbox Gardenshade_Lab_Text_AssistantAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_SampleShelf::
	msgbox Gardenshade_Lab_Text_SampleShelf, MSGBOX_SIGN
	end

Gardenshade_Lab_EventScript_Counter::
	msgbox Gardenshade_Lab_Text_Counter, MSGBOX_SIGN
	end

Gardenshade_Lab_EventScript_Notes::
	msgbox Gardenshade_Lab_Text_Notes, MSGBOX_SIGN
	end

Gardenshade_Lab_EventScript_PC::
	msgbox Gardenshade_Lab_Text_PC, MSGBOX_SIGN
	end

Gardenshade_Lab_Text_FernExplains:
	.string "FERN: Close the door. Thank you.\p"
	.string "You've read the plaque in the\n"
	.string "square. Smoke and heat.\p"
	.string "I've cut open a thousand stems\n"
	.string "since the CORE went down.\p"
	.string "There is no ash in them. No soot\n"
	.string "on the leaves. Nothing scorched.\p"
	.string "The cells were cooked from the\n"
	.string "inside. Every one, in one night.\p"
	.string "Fire doesn't do that.\n"
	.string "Radiation does.$"

Gardenshade_Lab_Text_FernSurname:
	.string "FERN: NADIA sent word ahead.\n"
	.string "You're {STR_VAR_1}.\p"
	.string "HALCYON blamed the night shift.\n"
	.string "Human error, they said.\p"
	.string "Human error doesn't put that\n"
	.string "much radiation in a flower bed\l"
	.string "ten miles away.\p"
	.string "Here. Everything I've measured.\n"
	.string "Keep it safe. Keep copies.$"

Gardenshade_Lab_Text_ReceivedReport:
	.string "{PLAYER} received FERN's\n"
	.string "SOIL REPORT.$"

Gardenshade_Lab_Text_FernKiln:
	.string "FERN: HALCYON trucks our topsoil\n"
	.string "north to THE KILN to be burned.\p"
	.string "And the furnace crews there are\n"
	.string "falling sick. Hair loss. Burns\l"
	.string "that won't heal.\p"
	.string "They're not burning dirt.\n"
	.string "They're burning evidence.\p"
	.string "THE KILN's gates are shut tight,\n"
	.string "but I know the foundry boss,\l"
	.string "BRAM HOLLOWAY. He owes me.\p"
	.string "I'll radio him tonight. Meet him\n"
	.string "at RUSTLINE's north gate.\p"
	.string "Find out what they're feeding\n"
	.string "those furnaces.$"

Gardenshade_Lab_Text_FernAfter:
	.string "FERN: My mother kept seeds from\n"
	.string "every flower in GARDENSHADE.\p"
	.string "When the soil is clean again,\n"
	.string "we'll plant them all.\p"
	.string "BRAM will meet you at RUSTLINE's\n"
	.string "north gate.\p"
	.string "Prove it was them, {PLAYER}.\n"
	.string "Then we'll make it clean.$"

Gardenshade_Lab_Text_Assistant:
	.string "FERN's at the GYM most days.\n"
	.string "She says it's the only place she\l"
	.string "can stop thinking about soil.$"

Gardenshade_Lab_Text_AssistantAfter:
	.string "I've never seen her give that\n"
	.string "report to anyone. Not even the\l"
	.string "newspapers.\p"
	.string "She must really trust you.$"

Gardenshade_Lab_Text_Counter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A radiation counter. The needle\n"
	.string "twitches over a tray of soil from\l"
	.string "the square.\p"
	.string "Someone has taped over the dial's\n"
	.string "HALCYON logo.$"

Gardenshade_Lab_Text_Notes:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Field notes in FERN's hand.\p"
	.string "Sample 212: no soot. Cell walls\n"
	.string "ruptured. Same as 1 through 211.$"

Gardenshade_Lab_Text_PC:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The screen shows a map of\n"
	.string "GARDENSHADE dotted with red.\p"
	.string "The dots get thicker toward\n"
	.string "the CORE.$"

Gardenshade_Lab_Text_SampleShelf:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Rows of jars, each holding a\n"
	.string "brown, shriveled flower. Every\l"
	.string "label ends with the same date.$"
