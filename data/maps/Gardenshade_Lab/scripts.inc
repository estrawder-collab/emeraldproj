@ Ashen Requiem: Okonkwo Botanical Lab (Wanda's house layout). Fern explains the plants died of radiation.

Gardenshade_Lab_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_Lab_EventScript_ChoirTransition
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

@ >>> fossils (tools/ashen/gen_strays.py)
Gardenshade_Lab_EventScript_Naomi::
	lock
	faceplayer
	checkitem ITEM_HELIX_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas0
	checkitem ITEM_DOME_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas1
	checkitem ITEM_OLD_AMBER
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas2
	checkitem ITEM_ROOT_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas3
	checkitem ITEM_CLAW_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas4
	checkitem ITEM_SKULL_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas5
	checkitem ITEM_ARMOR_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas6
	checkitem ITEM_COVER_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas7
	checkitem ITEM_PLUME_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas8
	checkitem ITEM_JAW_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas9
	checkitem ITEM_SAIL_FOSSIL
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Lab_EventScript_NaomiHas10
	msgbox Gardenshade_Lab_Text_NaomiNone, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas0::
	bufferitemname STR_VAR_1, ITEM_HELIX_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_OMANYTE, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_HELIX_FOSSIL
	setvar VAR_0x8004, 0
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_OMANYTE
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas1::
	bufferitemname STR_VAR_1, ITEM_DOME_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_KABUTO, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_DOME_FOSSIL
	setvar VAR_0x8004, 1
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_KABUTO
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas2::
	bufferitemname STR_VAR_1, ITEM_OLD_AMBER
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_AERODACTYL, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_OLD_AMBER
	setvar VAR_0x8004, 2
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_AERODACTYL
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas3::
	bufferitemname STR_VAR_1, ITEM_ROOT_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_LILEEP, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_ROOT_FOSSIL
	setvar VAR_0x8004, 3
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_LILEEP
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas4::
	bufferitemname STR_VAR_1, ITEM_CLAW_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_ANORITH, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_CLAW_FOSSIL
	setvar VAR_0x8004, 4
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_ANORITH
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas5::
	bufferitemname STR_VAR_1, ITEM_SKULL_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_CRANIDOS, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_SKULL_FOSSIL
	setvar VAR_0x8004, 5
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_CRANIDOS
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas6::
	bufferitemname STR_VAR_1, ITEM_ARMOR_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_SHIELDON, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_ARMOR_FOSSIL
	setvar VAR_0x8004, 6
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_SHIELDON
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas7::
	bufferitemname STR_VAR_1, ITEM_COVER_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_TIRTOUGA, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_COVER_FOSSIL
	setvar VAR_0x8004, 7
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_TIRTOUGA
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas8::
	bufferitemname STR_VAR_1, ITEM_PLUME_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_ARCHEN, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_PLUME_FOSSIL
	setvar VAR_0x8004, 8
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_ARCHEN
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas9::
	bufferitemname STR_VAR_1, ITEM_JAW_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_TYRUNT, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_JAW_FOSSIL
	setvar VAR_0x8004, 9
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_TYRUNT
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiHas10::
	bufferitemname STR_VAR_1, ITEM_SAIL_FOSSIL
	msgbox Gardenshade_Lab_Text_NaomiAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_Lab_EventScript_NaomiNo
	msgbox Gardenshade_Lab_Text_NaomiWork, MSGBOX_DEFAULT
	givemon SPECIES_AMAURA, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_Lab_EventScript_NaomiNoRoom
	removeitem ITEM_SAIL_FOSSIL
	setvar VAR_0x8004, 10
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, SPECIES_AMAURA
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Lab_Text_NaomiGot
	waitmessage
	waitfanfare
	msgbox Gardenshade_Lab_Text_NaomiAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiNo::
	msgbox Gardenshade_Lab_Text_NaomiNo, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_EventScript_NaomiNoRoom::
	msgbox Gardenshade_Lab_Text_NaomiNoRoom, MSGBOX_DEFAULT
	release
	end

Gardenshade_Lab_Text_NaomiNone:
	.string "NAOMI: I'm a palaeontologist.\n"
	.string "FERN lets me use the soil\l"
	.string "analyser after hours. It reads\l"
	.string "bone as well as dirt.\p"
	.string "NAOMI: HETTY's been pulling\n"
	.string "fossils out of the GLASSFIELDS.\l"
	.string "Bring me one and I'll bring it\l"
	.string "back.$"

Gardenshade_Lab_Text_NaomiAsk:
	.string "NAOMI: Oh! Is that a {STR_VAR_1}?\n"
	.string "Shall I wake it up?$"

Gardenshade_Lab_Text_NaomiWork:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}NAOMI sets the fossil in the old\n"
	.string "analyser. It hums, then clicks,\l"
	.string "then something inside it moves.$"

Gardenshade_Lab_Text_NaomiGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The {STR_VAR_2} woke up and\n"
	.string "joined you!$"

Gardenshade_Lab_Text_NaomiAfter:
	.string "NAOMI: A million years asleep,\n"
	.string "and the first thing it sees is\l"
	.string "this city. Be kind to it.$"

Gardenshade_Lab_Text_NaomiNo:
	.string "NAOMI: It's waited this long. It\n"
	.string "can wait.$"

Gardenshade_Lab_Text_NaomiNoRoom:
	.string "NAOMI: You've no room for it.\n"
	.string "I'll keep the fossil until you\l"
	.string "do.$"

@ <<< fossils

@ >>> choir
Gardenshade_Lab_EventScript_ChoirTransition::
	call Gardenshade_Lab_EventScript_ChoirShow
	return

Gardenshade_Lab_EventScript_ChoirShow::
	setvar VAR_0x8004, 0
	specialvar VAR_RESULT, AshenChoirSaboteurHere
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_Lab_EventScript_ChoirHide
	clearflag FLAG_TEMP_11
	cleartrainerflag TRAINER_CHOIR_LAB
	return
Gardenshade_Lab_EventScript_ChoirHide::
	setflag FLAG_TEMP_11
	return

Gardenshade_Lab_EventScript_Choir::
	trainerbattle_single TRAINER_CHOIR_LAB, Gardenshade_Lab_Text_ChoirIntro, Gardenshade_Lab_Text_ChoirDefeat, Gardenshade_Lab_EventScript_ChoirWon
	msgbox Gardenshade_Lab_Text_ChoirAfter, MSGBOX_AUTOCLOSE
	end

Gardenshade_Lab_EventScript_ChoirWon::
	setvar VAR_0x8004, 0
	special AshenChoirSaboteurBeaten
	msgbox Gardenshade_Lab_Text_ChoirAfter, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CHOIR_GARDENSHADE_LAB
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox AshenChoir_Text_Left, MSGBOX_DEFAULT
	releaseall
	end

Gardenshade_Lab_Text_ChoirIntro:
	.string "ANISE: Shh. I'm almost done. This\n"
	.string "machine has been whispering soil\l"
	.string "numbers for years.\p"
	.string "The woods don't need a record of\n"
	.string "how they died. They need to be\l"
	.string "left alone. Step back.$"

Gardenshade_Lab_Text_ChoirDefeat:
	.string "The spores will settle either\n"
	.string "way...$"

Gardenshade_Lab_Text_ChoirAfter:
	.string "ANISE: Read it, then. The CHOIR\n"
	.string "will remember that you chose the\l"
	.string "machine's memory over the\l"
	.string "forest's.$"

@ <<< choir
