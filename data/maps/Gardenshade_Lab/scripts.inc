@ Ashen Requiem: Okonkwo Botanical Lab (Wanda's house layout). Fern explains the plants died of radiation.

Gardenshade_Lab_MapScripts::
	.byte 0

Gardenshade_Lab_EventScript_Fern::
	call_if_set FLAG_RECEIVED_SOIL_REPORT, Gardenshade_Lab_EventScript_GeigerIfMissing
	goto_if_ge VAR_ASHEN_STORY, 39, Gardenshade_Lab_EventScript_FernPostgame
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
	call Gardenshade_Lab_EventScript_GiveGeiger
	release
	end

@ Ashen Requiem: the GEIGER COUNTER (the Dowsing Machine, renamed) finds hidden items, including the radioactive
@ CORE fragments gen_rad_items.py hides across the burn zone. Saves past the soil report get it on the next talk.
Gardenshade_Lab_EventScript_GeigerIfMissing::
	checkitem ITEM_DOWSING_MACHINE
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_NopReturn
	lock
	faceplayer
Gardenshade_Lab_EventScript_GiveGeiger::
	msgbox Gardenshade_Lab_Text_Geiger, MSGBOX_DEFAULT
	giveitem ITEM_DOWSING_MACHINE
	msgbox Gardenshade_Lab_Text_GeigerUse, MSGBOX_DEFAULT
	return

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


Gardenshade_Lab_Text_Geiger:
	.string "FERN: One more thing. Take my old\n"
	.string "GEIGER COUNTER.\p"
	.string "The fire scattered pieces of the\n"
	.string "CORE all over the burn zone.\l"
	.string "Shards, sludge, worse.\p"
	.string "The counter clicks when one's\n"
	.string "buried nearby.$"

Gardenshade_Lab_Text_GeigerUse:
	.string "FERN: Those fragments are\n"
	.string "dangerous. They're also powerful.\p"
	.string "The closer to the CORE you dig,\n"
	.string "the hotter they get. Stronger...\l"
	.string "and nastier.\p"
	.string "Read the label before you hand one\n"
	.string "to your POKéMON. Please.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
Gardenshade_Lab_EventScript_FernPostgame::
	lock
	faceplayer
	msgbox Gardenshade_Lab_Text_FernPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Gardenshade_Lab_EventScript_FernPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, Gardenshade_Lab_EventScript_FernPostgameSeal
	goto Gardenshade_Lab_EventScript_FernRematchAsk
	end

Gardenshade_Lab_EventScript_FernPostgameBurn::
	msgbox Gardenshade_Lab_Text_FernPostgameBurn, MSGBOX_DEFAULT
	return

Gardenshade_Lab_EventScript_FernPostgameSeal::
	msgbox Gardenshade_Lab_Text_FernPostgameSeal, MSGBOX_DEFAULT
	return

Gardenshade_Lab_EventScript_FernRematchAsk::
	msgbox Gardenshade_Lab_Text_FernRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_FernRematchNo
	cleartrainerflag TRAINER_FERN_REMATCH
	trainerbattle_single TRAINER_FERN_REMATCH, Gardenshade_Lab_Text_FernRematchIntro, Gardenshade_Lab_Text_FernRematchDefeat, Gardenshade_Lab_EventScript_FernRematchWon, NO_MUSIC
	release
	end

Gardenshade_Lab_EventScript_FernRematchNo::
	msgbox Gardenshade_Lab_Text_FernRematchNo, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_FernRematchWon::
	msgbox Gardenshade_Lab_Text_FernRematchWon, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_Text_FernRematchAsk:
	.string "FERN: My POKéMON need the exercise.\nA rematch? Out back?$"

Gardenshade_Lab_Text_FernRematchIntro:
	.string "FERN: Roots deep, {PLAYER}!$"

Gardenshade_Lab_Text_FernRematchDefeat:
	.string "FERN: Pruned, again.$"

Gardenshade_Lab_Text_FernRematchNo:
	.string "FERN: Another time, then.\nThe garden keeps.$"

Gardenshade_Lab_Text_FernRematchWon:
	.string "FERN: Lovely fight. Now wash your\nhands before you touch anything.$"

Gardenshade_Lab_Text_FernPostgame:
	.string "FERN: {PLAYER}! Mind the samples.\nThere are a lot more now.\pWe broke the concrete off the old\ntunnel. MIREWOOD is past it.\pHALCYON drained the CORE's coolant\nout there for eight years. Go look.$"

Gardenshade_Lab_Text_FernPostgameBurn:
	.string "FERN: The readings in the soil are\nclimbing again, with the fire.\pBut this time they get published.\nEvery number.$"

Gardenshade_Lab_Text_FernPostgameSeal:
	.string "FERN: The radiation in the soil is\nfalling. Slowly.\pThings will grow here again in my\nlifetime. I didn't think so before.$"

@ <<< postgame rematch
