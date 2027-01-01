@ Ashen Requiem: CHAMPION PERKS (tools/ashen/gen_champion.py writes this file).

EventScript_PkmnCenterNurse_Champion::
	incrementgamestat GAME_STAT_USED_POKECENTER
	playse SE_USE_ITEM
	special HealPlayerParty
	callnative UpdateFollowingPokemon
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_eq VAR_RESULT, 0xFF, EventScript_PkmnCenterNurse_ChampionPlain
	message Text_AshenNurseChampionVisitor
	return

EventScript_PkmnCenterNurse_ChampionPlain::
	message Text_AshenNurseChampion
	return

Text_AshenNurseChampion::
	.string "Welcome back, CHAMPION {PLAYER}!\n"
	.string "No waiting for you. Your POKéMON\l"
	.string "are fully rested.$"


Text_AshenNurseChampionVisitor::
	.string "Welcome back, CHAMPION {PLAYER}!\n"
	.string "No waiting for you. Your POKéMON\l"
	.string "are fully rested.\p"
	.string "{STR_VAR_2} was asking after you.\n"
	.string "Today they're waiting at the\l"
	.string "clinic in {STR_VAR_3}.$"


EventScript_AshenChallenger::
	goto_if_eq VAR_0x8008, 0, EventScript_AshenChallenger_0
	goto_if_eq VAR_0x8008, 1, EventScript_AshenChallenger_1
	goto_if_eq VAR_0x8008, 2, EventScript_AshenChallenger_2
	goto_if_eq VAR_0x8008, 3, EventScript_AshenChallenger_3
	goto_if_eq VAR_0x8008, 4, EventScript_AshenChallenger_4
	goto_if_eq VAR_0x8008, 5, EventScript_AshenChallenger_5
	goto_if_eq VAR_0x8008, 6, EventScript_AshenChallenger_6
	goto_if_eq VAR_0x8008, 7, EventScript_AshenChallenger_7
	goto_if_eq VAR_0x8008, 8, EventScript_AshenChallenger_8
	end

EventScript_AshenChallenger_0::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_0_Done
	msgbox Text_AshenChallenger_0_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_0_No
	cleartrainerflag TRAINER_DEX_REMATCH
	trainerbattle_single TRAINER_DEX_REMATCH, Text_AshenChallenger_0_Intro, Text_AshenChallenger_0_Defeat, EventScript_AshenChallenger_0_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_0_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_0_Won, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 3
	msgbox Text_AshenChallenger_0_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_0_No::
	msgbox Text_AshenChallenger_0_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_0_Done::
	msgbox Text_AshenChallenger_0_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_0_Ask:
	.string "DEX: There you are. The CHAMPION,\n"
	.string "back at my docks. Rain's coming\l"
	.string "in off the bay. Fancy a soaking?$"


Text_AshenChallenger_0_Intro:
	.string "DEX: Tide waits for nobody.\n"
	.string "Neither do I.$"


Text_AshenChallenger_0_Defeat:
	.string "DEX: That's the CHAMPION for you.$"


Text_AshenChallenger_0_Won:
	.string "DEX: Ha! Washed out again. Take\n"
	.string "this, CHAMPION.$"


Text_AshenChallenger_0_After:
	.string "DEX: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_0_No:
	.string "DEX: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_0_Done:
	.string "DEX: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_1::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_1_Done
	msgbox Text_AshenChallenger_1_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_1_No
	cleartrainerflag TRAINER_NADIA_REMATCH
	trainerbattle_single TRAINER_NADIA_REMATCH, Text_AshenChallenger_1_Intro, Text_AshenChallenger_1_Defeat, EventScript_AshenChallenger_1_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_1_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_1_Won, MSGBOX_DEFAULT
	giveitem ITEM_PP_UP, 2
	msgbox Text_AshenChallenger_1_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_1_No::
	msgbox Text_AshenChallenger_1_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_1_Done::
	msgbox Text_AshenChallenger_1_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_1_Ask:
	.string "NADIA: I tuned every bolt on this\n"
	.string "team for one job: beating the\l"
	.string "CHAMPION. Want to see if it\l"
	.string "worked?$"


Text_AshenChallenger_1_Intro:
	.string "NADIA: Full steam. No brakes.$"


Text_AshenChallenger_1_Defeat:
	.string "NADIA: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_1_Won:
	.string "NADIA: Back to the workshop,\n"
	.string "then. Here. Spare parts, for your\l"
	.string "trouble.$"


Text_AshenChallenger_1_After:
	.string "NADIA: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_1_No:
	.string "NADIA: Another time, then. I'll\n"
	.string "be here today.$"


Text_AshenChallenger_1_Done:
	.string "NADIA: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_2::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_2_Done
	msgbox Text_AshenChallenger_2_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_2_No
	cleartrainerflag TRAINER_FERN_REMATCH
	trainerbattle_single TRAINER_FERN_REMATCH, Text_AshenChallenger_2_Intro, Text_AshenChallenger_2_Defeat, EventScript_AshenChallenger_2_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_2_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_2_Won, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	msgbox Text_AshenChallenger_2_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_2_No::
	msgbox Text_AshenChallenger_2_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_2_Done::
	msgbox Text_AshenChallenger_2_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_2_Ask:
	.string "FERN: The soil readings can wait\n"
	.string "an hour. I'd rather know how my\l"
	.string "team grows against yours.$"


Text_AshenChallenger_2_Intro:
	.string "FERN: Roots first. Then thorns.$"


Text_AshenChallenger_2_Defeat:
	.string "FERN: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_2_Won:
	.string "FERN: Good data. Take this, it's\n"
	.string "from the lab stores.$"


Text_AshenChallenger_2_After:
	.string "FERN: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_2_No:
	.string "FERN: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_2_Done:
	.string "FERN: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_3::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_3_Done
	msgbox Text_AshenChallenger_3_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_3_No
	cleartrainerflag TRAINER_BRAM_REMATCH
	trainerbattle_single TRAINER_BRAM_REMATCH, Text_AshenChallenger_3_Intro, Text_AshenChallenger_3_Defeat, EventScript_AshenChallenger_3_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_3_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_3_Won, MSGBOX_DEFAULT
	giveitem ITEM_BOTTLE_CAP
	msgbox Text_AshenChallenger_3_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_3_No::
	msgbox Text_AshenChallenger_3_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_3_Done::
	msgbox Text_AshenChallenger_3_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_3_Ask:
	.string "BRAM: Furnace is lit and so am I.\n"
	.string "One round with the CHAMPION\l"
	.string "before my shift?$"


Text_AshenChallenger_3_Intro:
	.string "BRAM: Into the fire, then.$"


Text_AshenChallenger_3_Defeat:
	.string "BRAM: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_3_Won:
	.string "BRAM: Tempered, not broken. Here,\n"
	.string "I found this in the slag.$"


Text_AshenChallenger_3_After:
	.string "BRAM: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_3_No:
	.string "BRAM: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_3_Done:
	.string "BRAM: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_4::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_4_Done
	msgbox Text_AshenChallenger_4_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_4_No
	cleartrainerflag TRAINER_VESPER_REMATCH
	trainerbattle_single TRAINER_VESPER_REMATCH, Text_AshenChallenger_4_Intro, Text_AshenChallenger_4_Defeat, EventScript_AshenChallenger_4_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_4_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_4_Won, MSGBOX_DEFAULT
	giveitem ITEM_BIG_NUGGET
	msgbox Text_AshenChallenger_4_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_4_No::
	msgbox Text_AshenChallenger_4_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_4_Done::
	msgbox Text_AshenChallenger_4_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_4_Ask:
	.string "VESPER: I read today's cards.\n"
	.string "They said a CHAMPION would walk\l"
	.string "through that door. Shall we see\l"
	.string "what else they said?$"


Text_AshenChallenger_4_Intro:
	.string "VESPER: The cards never lie.\n"
	.string "People do.$"


Text_AshenChallenger_4_Defeat:
	.string "VESPER: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_4_Won:
	.string "VESPER: The cards were kind to\n"
	.string "you. Take this.$"


Text_AshenChallenger_4_After:
	.string "VESPER: Leaders take turns\n"
	.string "looking for you. Ask any nurse\l"
	.string "who's out today.$"


Text_AshenChallenger_4_No:
	.string "VESPER: Another time, then. I'll\n"
	.string "be here today.$"


Text_AshenChallenger_4_Done:
	.string "VESPER: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_5::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_5_Done
	msgbox Text_AshenChallenger_5_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_5_No
	cleartrainerflag TRAINER_WREN_1
	trainerbattle_single TRAINER_WREN_1, Text_AshenChallenger_5_Intro, Text_AshenChallenger_5_Defeat, EventScript_AshenChallenger_5_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_5_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_5_Won, MSGBOX_DEFAULT
	giveitem ITEM_STAR_PIECE, 2
	msgbox Text_AshenChallenger_5_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_5_No::
	msgbox Text_AshenChallenger_5_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_5_Done::
	msgbox Text_AshenChallenger_5_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_5_Ask:
	.string "WREN: Thought I'd find you here.\n"
	.string "The twins say I need practice.\l"
	.string "You're the best practice there\l"
	.string "is.$"


Text_AshenChallenger_5_Intro:
	.string "WREN: Scrap and stubbornness.\n"
	.string "Let's go!$"


Text_AshenChallenger_5_Defeat:
	.string "WREN: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_5_Won:
	.string "WREN: One day, CHAMPION. One day.\n"
	.string "Here, I pinched this for you.$"


Text_AshenChallenger_5_After:
	.string "WREN: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_5_No:
	.string "WREN: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_5_Done:
	.string "WREN: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_6::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_6_Done
	msgbox Text_AshenChallenger_6_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_6_No
	cleartrainerflag TRAINER_OSRIC_REMATCH
	trainerbattle_single TRAINER_OSRIC_REMATCH, Text_AshenChallenger_6_Intro, Text_AshenChallenger_6_Defeat, EventScript_AshenChallenger_6_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_6_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_6_Won, MSGBOX_DEFAULT
	giveitem ITEM_PP_MAX
	msgbox Text_AshenChallenger_6_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_6_No::
	msgbox Text_AshenChallenger_6_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_6_Done::
	msgbox Text_AshenChallenger_6_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_6_Ask:
	.string "OSRIC: The bells are quiet today.\n"
	.string "A battle would be a fitting\l"
	.string "prayer, CHAMPION.$"


Text_AshenChallenger_6_Intro:
	.string "OSRIC: Let the slow go first.$"


Text_AshenChallenger_6_Defeat:
	.string "OSRIC: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_6_Won:
	.string "OSRIC: Well fought. The\n"
	.string "cathedral's gift, with my\l"
	.string "blessing.$"


Text_AshenChallenger_6_After:
	.string "OSRIC: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_6_No:
	.string "OSRIC: Another time, then. I'll\n"
	.string "be here today.$"


Text_AshenChallenger_6_Done:
	.string "OSRIC: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_7::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_7_Done
	msgbox Text_AshenChallenger_7_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_7_No
	cleartrainerflag TRAINER_SKYE_REMATCH
	trainerbattle_single TRAINER_SKYE_REMATCH, Text_AshenChallenger_7_Intro, Text_AshenChallenger_7_Defeat, EventScript_AshenChallenger_7_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_7_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_7_Won, MSGBOX_DEFAULT
	giveitem ITEM_HEART_SCALE, 3
	msgbox Text_AshenChallenger_7_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_7_No::
	msgbox Text_AshenChallenger_7_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_7_Done::
	msgbox Text_AshenChallenger_7_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_7_Ask:
	.string "SKYE: Wind's good today. Perfect\n"
	.string "for knocking a CHAMPION off their\l"
	.string "feet. Up for it?$"


Text_AshenChallenger_7_Intro:
	.string "SKYE: Tailwind's behind me!$"


Text_AshenChallenger_7_Defeat:
	.string "SKYE: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_7_Won:
	.string "SKYE: Grounded again. Here,\n"
	.string "something from the hangar.$"


Text_AshenChallenger_7_After:
	.string "SKYE: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_7_No:
	.string "SKYE: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_7_Done:
	.string "SKYE: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


EventScript_AshenChallenger_8::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_CHALLENGER, EventScript_AshenChallenger_8_Done
	msgbox Text_AshenChallenger_8_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenChallenger_8_No
	cleartrainerflag TRAINER_MARA_REMATCH
	trainerbattle_single TRAINER_MARA_REMATCH, Text_AshenChallenger_8_Intro, Text_AshenChallenger_8_Defeat, EventScript_AshenChallenger_8_Won, NO_MUSIC
	release
	end

EventScript_AshenChallenger_8_Won::
	setflag FLAG_DAILY_ASHEN_CHALLENGER
	msgbox Text_AshenChallenger_8_Won, MSGBOX_DEFAULT
	giveitem ITEM_NUGGET, 3
	msgbox Text_AshenChallenger_8_After, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_8_No::
	msgbox Text_AshenChallenger_8_No, MSGBOX_DEFAULT
	release
	end

EventScript_AshenChallenger_8_Done::
	msgbox Text_AshenChallenger_8_Done, MSGBOX_DEFAULT
	release
	end

Text_AshenChallenger_8_Ask:
	.string "MARA: I owe the city more than I\n"
	.string "can pay. Beating you would be a\l"
	.string "start. Will you battle me,\l"
	.string "CHAMPION?$"


Text_AshenChallenger_8_Intro:
	.string "MARA: For the garden. For the\n"
	.string "412.$"


Text_AshenChallenger_8_Defeat:
	.string "MARA: That's the CHAMPION for\n"
	.string "you.$"


Text_AshenChallenger_8_Won:
	.string "MARA: Not today, then. Take this.\n"
	.string "It was my father's. I don't want\l"
	.string "it.$"


Text_AshenChallenger_8_After:
	.string "MARA: Leaders take turns looking\n"
	.string "for you. Ask any nurse who's out\l"
	.string "today.$"


Text_AshenChallenger_8_No:
	.string "MARA: Another time, then. I'll be\n"
	.string "here today.$"


Text_AshenChallenger_8_Done:
	.string "MARA: One a day is plenty.\n"
	.string "Tomorrow someone else gets their\l"
	.string "turn.$"


