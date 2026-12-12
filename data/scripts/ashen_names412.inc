@ Ashen Requiem: THE 412 NAMES (tools/ashen/gen_names412.py)

EventScript_AshenNames1::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_1, EventScript_AshenNamesAgain1
	msgbox AshenNames_Text_List1, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_1
	releaseall
	end

EventScript_AshenNamesAgain1:
	msgbox AshenNames_Text_Again1, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames2::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_2, EventScript_AshenNamesAgain2
	msgbox AshenNames_Text_List2, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_2
	releaseall
	end

EventScript_AshenNamesAgain2:
	msgbox AshenNames_Text_Again2, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames3::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_3, EventScript_AshenNamesAgain3
	msgbox AshenNames_Text_List3, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_3
	releaseall
	end

EventScript_AshenNamesAgain3:
	msgbox AshenNames_Text_Again3, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames4::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_4, EventScript_AshenNamesAgain4
	msgbox AshenNames_Text_List4, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_4
	releaseall
	end

EventScript_AshenNamesAgain4:
	msgbox AshenNames_Text_Again4, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames5::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_5, EventScript_AshenNamesAgain5
	msgbox AshenNames_Text_List5, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_5
	releaseall
	end

EventScript_AshenNamesAgain5:
	msgbox AshenNames_Text_Again5, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames6::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_6, EventScript_AshenNamesAgain6
	msgbox AshenNames_Text_List6, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_6
	releaseall
	end

EventScript_AshenNamesAgain6:
	msgbox AshenNames_Text_Again6, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames7::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_7, EventScript_AshenNamesAgain7
	msgbox AshenNames_Text_List7, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_7
	releaseall
	end

EventScript_AshenNamesAgain7:
	msgbox AshenNames_Text_Again7, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames8::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_8, EventScript_AshenNamesAgain8
	msgbox AshenNames_Text_List8, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_8
	releaseall
	end

EventScript_AshenNamesAgain8:
	msgbox AshenNames_Text_Again8, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames9::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_9, EventScript_AshenNamesAgain9
	msgbox AshenNames_Text_List9, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_9
	releaseall
	end

EventScript_AshenNamesAgain9:
	msgbox AshenNames_Text_Again9, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames10::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_10, EventScript_AshenNamesAgain10
	msgbox AshenNames_Text_List10, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_10
	releaseall
	end

EventScript_AshenNamesAgain10:
	msgbox AshenNames_Text_Again10, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames11::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_11, EventScript_AshenNamesAgain11
	msgbox AshenNames_Text_List11, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_11
	releaseall
	end

EventScript_AshenNamesAgain11:
	msgbox AshenNames_Text_Again11, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNames12::
	lockall
	goto_if_set FLAG_ASHEN_NAMES_12, EventScript_AshenNamesAgain12
	special BufferPlayerSurname
	msgbox AshenNames_Text_List12, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_NAMES_12
	releaseall
	end

EventScript_AshenNamesAgain12:
	msgbox AshenNames_Text_Again12, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenNamesCount::
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 0
	goto_if_unset FLAG_ASHEN_NAMES_1, EventScript_AshenNamesCount1
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount1:
	goto_if_unset FLAG_ASHEN_NAMES_2, EventScript_AshenNamesCount2
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount2:
	goto_if_unset FLAG_ASHEN_NAMES_3, EventScript_AshenNamesCount3
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount3:
	goto_if_unset FLAG_ASHEN_NAMES_4, EventScript_AshenNamesCount4
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount4:
	goto_if_unset FLAG_ASHEN_NAMES_5, EventScript_AshenNamesCount5
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount5:
	goto_if_unset FLAG_ASHEN_NAMES_6, EventScript_AshenNamesCount6
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount6:
	goto_if_unset FLAG_ASHEN_NAMES_7, EventScript_AshenNamesCount7
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount7:
	goto_if_unset FLAG_ASHEN_NAMES_8, EventScript_AshenNamesCount8
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount8:
	goto_if_unset FLAG_ASHEN_NAMES_9, EventScript_AshenNamesCount9
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount9:
	goto_if_unset FLAG_ASHEN_NAMES_10, EventScript_AshenNamesCount10
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount10:
	goto_if_unset FLAG_ASHEN_NAMES_11, EventScript_AshenNamesCount11
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 34
EventScript_AshenNamesCount11:
	goto_if_unset FLAG_ASHEN_NAMES_12, EventScript_AshenNamesCount12
	addvar VAR_0x8004, 1
	addvar VAR_0x8005, 38
EventScript_AshenNamesCount12:
	return

EventScript_AshenNamesMemorial::
	goto_if_lt VAR_ASHEN_STORY, 39, EventScript_AshenNamesRet
	call EventScript_AshenNamesCount
	buffernumberstring STR_VAR_1, VAR_0x8005
	buffernumberstring STR_VAR_2, VAR_0x8004
	msgbox AshenNames_Text_Count, MSGBOX_DEFAULT
	call_if_ge VAR_0x8004, 4, EventScript_AshenNamesGift1
	call_if_ge VAR_0x8004, 8, EventScript_AshenNamesGift2
	call_if_ge VAR_0x8004, 12, EventScript_AshenNamesGift3
	goto_if_eq VAR_0x8004, 12, EventScript_AshenNamesAll
	goto_if_unset FLAG_ASHEN_NAMES_1, EventScript_AshenNamesHint1
	goto_if_unset FLAG_ASHEN_NAMES_2, EventScript_AshenNamesHint2
	goto_if_unset FLAG_ASHEN_NAMES_3, EventScript_AshenNamesHint3
	goto_if_unset FLAG_ASHEN_NAMES_4, EventScript_AshenNamesHint4
	goto_if_unset FLAG_ASHEN_NAMES_5, EventScript_AshenNamesHint5
	goto_if_unset FLAG_ASHEN_NAMES_6, EventScript_AshenNamesHint6
	goto_if_unset FLAG_ASHEN_NAMES_7, EventScript_AshenNamesHint7
	goto_if_unset FLAG_ASHEN_NAMES_8, EventScript_AshenNamesHint8
	goto_if_unset FLAG_ASHEN_NAMES_9, EventScript_AshenNamesHint9
	goto_if_unset FLAG_ASHEN_NAMES_10, EventScript_AshenNamesHint10
	goto_if_unset FLAG_ASHEN_NAMES_11, EventScript_AshenNamesHint11
	goto_if_unset FLAG_ASHEN_NAMES_12, EventScript_AshenNamesHint12
EventScript_AshenNamesRet:
	return

EventScript_AshenNamesAll:
	goto_if_set FLAG_ASHEN_NAMES_DONE, EventScript_AshenNamesRet
	msgbox AshenNames_Text_AllCopied, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint1:
	msgbox AshenNames_Text_Hint1, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint2:
	msgbox AshenNames_Text_Hint2, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint3:
	msgbox AshenNames_Text_Hint3, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint4:
	msgbox AshenNames_Text_Hint4, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint5:
	msgbox AshenNames_Text_Hint5, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint6:
	msgbox AshenNames_Text_Hint6, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint7:
	msgbox AshenNames_Text_Hint7, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint8:
	msgbox AshenNames_Text_Hint8, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint9:
	msgbox AshenNames_Text_Hint9, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint10:
	msgbox AshenNames_Text_Hint10, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint11:
	msgbox AshenNames_Text_Hint11, MSGBOX_DEFAULT
	return

EventScript_AshenNamesHint12:
	msgbox AshenNames_Text_Hint12, MSGBOX_DEFAULT
	return

EventScript_AshenNamesGift1:
	goto_if_set FLAG_ASHEN_NAMES_GIFT_1, EventScript_AshenNamesRet
	msgbox AshenNames_Text_Gift1, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 5
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenNamesRet
	setflag FLAG_ASHEN_NAMES_GIFT_1
	return

EventScript_AshenNamesGift2:
	goto_if_set FLAG_ASHEN_NAMES_GIFT_2, EventScript_AshenNamesRet
	msgbox AshenNames_Text_Gift2, MSGBOX_DEFAULT
	giveitem ITEM_PP_MAX, 3
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenNamesRet
	setflag FLAG_ASHEN_NAMES_GIFT_2
	return

EventScript_AshenNamesGift3:
	goto_if_set FLAG_ASHEN_NAMES_GIFT_3, EventScript_AshenNamesRet
	msgbox AshenNames_Text_Gift3, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH, 1
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenNamesRet
	setflag FLAG_ASHEN_NAMES_GIFT_3
	return

EventScript_AshenNamesCore::
	goto_if_set FLAG_ASHEN_NAMES_DONE, EventScript_AshenNamesCoreDone
	call EventScript_AshenNamesCount
	goto_if_ne VAR_0x8004, 12, EventScript_AshenNamesRet
	special BufferPlayerSurname
	fadescreen FADE_TO_BLACK
	msgbox AshenNames_Text_Final, MSGBOX_DEFAULT
	fadescreen FADE_FROM_BLACK
	goto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenNamesCoreSeal
	msgbox AshenNames_Text_FinalBurn, MSGBOX_DEFAULT
	goto EventScript_AshenNamesCoreGift

EventScript_AshenNamesCoreSeal:
	msgbox AshenNames_Text_FinalSeal, MSGBOX_DEFAULT
EventScript_AshenNamesCoreGift:
	msgbox AshenNames_Text_FinalGift, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
	setflag FLAG_ASHEN_NAMES_DONE
	return

EventScript_AshenNamesCoreDone:
	msgbox AshenNames_Text_Done, MSGBOX_DEFAULT
	return

AshenNames_Text_List1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "farmhouse wall, in a dozen\l"
	.string "different hands, under a heading:\l"
	.string "THE ORCHARD FAMILIES.\p"
	.string "“the HOLLOWAYS, the PIKES, MARGIT\n"
	.string "and ARNE OST, the three DUNN\l"
	.string "girls, old man FERRIS...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of THE ORCHARD\n"
	.string "FAMILIES. You have them all\l"
	.string "copied down.$"


AshenNames_Text_Hint1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "old farmhouse on the WITHERED\l"
	.string "WALK.$"


AshenNames_Text_List2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "fence of a dead flower bed, in a\l"
	.string "dozen different hands, under a\l"
	.string "heading: GARDENSHADE ALLOTMENT\l"
	.string "CLUB.\p"
	.string "“IRIS VANCE, TOM and HETTY BRAKE,\n"
	.string "SUNNY ODUYA, the LIND twins,\l"
	.string "PADRE COLE...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of GARDENSHADE\n"
	.string "ALLOTMENT CLUB. You have them all\l"
	.string "copied down.$"


AshenNames_Text_Hint2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into a\n"
	.string "dead flower bed in GARDENSHADE.$"


AshenNames_Text_List3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "sealed ruin, in a dozen different\l"
	.string "hands, under a heading:\l"
	.string "GLASSWORKS NIGHT SHIFT.\p"
	.string "“BELL, CARVER, DUARTE, ESSEX,\n"
	.string "FINCH, GALE, HALE, IBSEN, JUDD,\l"
	.string "KAPOOR...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of GLASSWORKS NIGHT\n"
	.string "SHIFT. You have them all copied\l"
	.string "down.$"


AshenNames_Text_Hint3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "sealed ruins in the GLASSFIELDS.$"


AshenNames_Text_List4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into a slag\n"
	.string "heap, in a dozen different hands,\l"
	.string "under a heading: FOUNDRY CREW 3.\p"
	.string "“BRAM'S BROTHER ALDO, RIKA SEN,\n"
	.string "JUNO MARL, the night stoker they\l"
	.string "called OWL...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of FOUNDRY CREW 3. You\n"
	.string "have them all copied down.$"


AshenNames_Text_Hint4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "slag yard in THE KILN.$"


AshenNames_Text_List5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the bent\n"
	.string "guard rail, in a dozen different\l"
	.string "hands, under a heading: BUS 14,\l"
	.string "CINDERHALL - KILN, 02:55.\p"
	.string "“the driver, LEON PRATT, and the\n"
	.string "passengers: two nurses, a\l"
	.string "student, a man with a cello...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of BUS 14, CINDERHALL -\n"
	.string "KILN, 02:55. You have them all\l"
	.string "copied down.$"


AshenNames_Text_Hint5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "guard rail on the OLD HIGHWAY.$"


AshenNames_Text_List6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "crater rim, in a dozen different\l"
	.string "hands, under a heading: LANTERN\l"
	.string "STREET.\p"
	.string "“the WEAVERS at no. 4, AMOS GREY,\n"
	.string "LUCIA and her baby, the\l"
	.string "lamplighter BEN TOLLY...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of LANTERN STREET. You\n"
	.string "have them all copied down.$"


AshenNames_Text_Hint6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "crater in LANTERNROW.$"


AshenNames_Text_List7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "sluice house, in a dozen\l"
	.string "different hands, under a heading:\l"
	.string "THE SLUICE KEEPERS.\p"
	.string "“HARRIET and ROSS MCCANN, who\n"
	.string "opened the gates by hand so the\l"
	.string "canal would take the heat...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of THE SLUICE KEEPERS.\n"
	.string "You have them all copied down.$"


AshenNames_Text_Hint7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "sluice house on FLOODGATE ROAD.$"


AshenNames_Text_List8:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the wall\n"
	.string "of a burnt-out tenement, in a\l"
	.string "dozen different hands, under a\l"
	.string "heading: THE HARBOUR SCHOOL,\l"
	.string "CLASS 4.\p"
	.string "“MISS ADEYEMI, and her class on\n"
	.string "the overnight trip to see the\l"
	.string "Core lit up...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again8:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of THE HARBOUR SCHOOL,\n"
	.string "CLASS 4. You have them all copied\l"
	.string "down.$"


AshenNames_Text_Hint8:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into a\n"
	.string "burnt-out tenement in the\l"
	.string "BRINEWORKS.$"


AshenNames_Text_List9:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "boarded house, in a dozen\l"
	.string "different hands, under a heading:\l"
	.string "HOLLOW ROAD CHAPEL CHOIR.\p"
	.string "“the altos, the tenors, the girl\n"
	.string "who only ever sang the last\l"
	.string "verse...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again9:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of HOLLOW ROAD CHAPEL\n"
	.string "CHOIR. You have them all copied\l"
	.string "down.$"


AshenNames_Text_Hint9:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "boarded house on HOLLOW ROAD.$"


AshenNames_Text_List10:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the dead\n"
	.string "giant, in a dozen different\l"
	.string "hands, under a heading: THE\l"
	.string "WOODCUTTERS' LODGE.\p"
	.string "“EZRA, KAI, the BROOK brothers,\n"
	.string "and their dog, who they carved in\l"
	.string "too...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again10:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of THE WOODCUTTERS'\n"
	.string "LODGE. You have them all copied\l"
	.string "down.$"


AshenNames_Text_Hint10:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "dead giant tree in HOLLOW WOOD.$"


AshenNames_Text_List11:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "fallen pylon, in a dozen\l"
	.string "different hands, under a heading:\l"
	.string "LINE CREW 7, CINDERHALL GRID.\p"
	.string "“the seven who climbed the towers\n"
	.string "at 03:00 to cut the power by\l"
	.string "hand...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 34 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again11:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of LINE CREW 7,\n"
	.string "CINDERHALL GRID. You have them\l"
	.string "all copied down.$"


AshenNames_Text_Hint11:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "fallen pylon on PYLON WALK.$"


AshenNames_Text_List12:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Names are scratched into the\n"
	.string "sealed tomb, in a dozen different\l"
	.string "hands, under a heading: CORE\l"
	.string "CONTROL ROOM, NIGHT SHIFT.\p"
	.string "“the operators on the board that\n"
	.string "night. The last name was cut\l"
	.string "deepest: {STR_VAR_1}...”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}And more under the soot. 38 names\n"
	.string "in all. You copy every one of\l"
	.string "them down.$"


AshenNames_Text_Again12:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The names of CORE CONTROL ROOM,\n"
	.string "NIGHT SHIFT. You have them all\l"
	.string "copied down.$"


AshenNames_Text_Hint12:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Somebody scratched names into the\n"
	.string "sealed tomb on SPIRE ROAD.$"


AshenNames_Text_Count:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You've copied {STR_VAR_1} of the 412 names,\n"
	.string "from {STR_VAR_2} of the places people wrote\l"
	.string "them.$"


AshenNames_Text_Gift1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Someone has left a parcel under\n"
	.string "the plaque, labelled FOR WHOEVER\l"
	.string "BRINGS THE NAMES. Inside: candy.$"


AshenNames_Text_Gift2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Another parcel under the plaque,\n"
	.string "FOR WHOEVER BRINGS THE NAMES.\l"
	.string "Inside: the good kind of\l"
	.string "medicine.$"


AshenNames_Text_Gift3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A last parcel under the plaque.\n"
	.string "FOR WHOEVER BRINGS THE NAMES.\l"
	.string "THANK YOU.$"


AshenNames_Text_AllCopied:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Every list is copied. The names\n"
	.string "belong at the CORE, where it\l"
	.string "happened.$"


AshenNames_Text_Final:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You take out the lists and begin\n"
	.string "to read, one name at a time.\p"
	.string "The bus driver. The two nurses.\n"
	.string "The man with the cello. MISS\l"
	.string "ADEYEMI and her class. The seven\l"
	.string "who climbed the towers.\p"
	.string "The sluice keepers. The orchard\n"
	.string "families. The night stoker they\l"
	.string "called OWL. The woodcutters, and\l"
	.string "their dog.\p"
	.string "The wind drops while you read.\n"
	.string "Nobody interrupts.\p"
	.string "Four hundred and eleven names.\n"
	.string "Then the last one, the one cut\l"
	.string "deepest.\p"
	.string "{STR_VAR_1}.$"


AshenNames_Text_FinalSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}When you look up, a Lantern Press\n"
	.string "crew is chiselling the names into\l"
	.string "the seal stone, one under the\l"
	.string "other. They leave room at the\l"
	.string "bottom. Just in case.$"


AshenNames_Text_FinalBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}When you look up, the pilgrim is\n"
	.string "writing each name on a strip of\l"
	.string "cloth and tying it to the rail of\l"
	.string "the rim, where the ash will carry\l"
	.string "them.$"


AshenNames_Text_FinalGift:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Someone presses something into\n"
	.string "your hand. Gold, worn smooth,\l"
	.string "still warm.$"


AshenNames_Text_Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Four hundred and twelve names.\n"
	.string "All of them read aloud, here,\l"
	.string "where it happened.$"


