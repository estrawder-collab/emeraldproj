@ Ashen Requiem postgame: THE ASHEN CIRCUIT (written by tools/ashen/gen_postgame_circuit.py; re-running replaces this file)
HalcyonSpire_Circuit_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonSpire_Circuit_OnTransition
	.byte 0

HalcyonSpire_Circuit_OnTransition:
	setflag FLAG_HIDE_CIRCUIT_FOE
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	end

HalcyonSpire_Circuit_EventScript_Host::
	lock
	faceplayer
	goto_if_set FLAG_TEMP_1, HalcyonSpire_Circuit_EventScript_HostAsk
	setflag FLAG_TEMP_1
	msgbox HalcyonSpire_Circuit_Text_Welcome, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Circuit_EventScript_HostBurn
	call_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Circuit_EventScript_HostSeal
	msgbox HalcyonSpire_Circuit_Text_Rules, MSGBOX_DEFAULT
HalcyonSpire_Circuit_EventScript_HostAsk::
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES
	msgbox HalcyonSpire_Circuit_Text_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HalcyonSpire_Circuit_EventScript_Declined
	call HalcyonSpire_Circuit_EventScript_Mode
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, HalcyonSpire_Circuit_EventScript_Declined
	msgbox HalcyonSpire_Circuit_Text_Begin, MSGBOX_DEFAULT
	closemessage
	special HealPlayerParty
	setvar VAR_TEMP_2, 0
	setvar VAR_TEMP_4, 0
	setvar VAR_TEMP_5, 0
	setflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	applymovement LOCALID_PLAYER, HalcyonSpire_Circuit_Movement_ToRing
	waitmovement 0
	goto HalcyonSpire_Circuit_EventScript_Next
	end

HalcyonSpire_Circuit_EventScript_HostBurn::
	msgbox HalcyonSpire_Circuit_Text_HostBurn, MSGBOX_DEFAULT
	return

HalcyonSpire_Circuit_EventScript_HostSeal::
	msgbox HalcyonSpire_Circuit_Text_HostSeal, MSGBOX_DEFAULT
	return

HalcyonSpire_Circuit_EventScript_Declined::
	msgbox HalcyonSpire_Circuit_Text_Declined, MSGBOX_DEFAULT
	release
	end

@ one battle: draw the opponent, put them in the ring, fight
HalcyonSpire_Circuit_EventScript_Next::
	goto_if_eq VAR_TEMP_7, 3, HalcyonSpire_Circuit_EventScript_GauntletNext
	special AshenCircuitPrepare
	copyvar VAR_TEMP_3, VAR_RESULT
	call_if_eq VAR_TEMP_3, 15, HalcyonSpire_Circuit_EventScript_HostLeavesDesk
	clearflag FLAG_HIDE_CIRCUIT_FOE
	addobject LOCALID_CIRCUIT_FOE
	playse SE_DOOR
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox HalcyonSpire_Circuit_Text_BattleNumber, MSGBOX_DEFAULT
	switch VAR_TEMP_3
	case 0, HalcyonSpire_Circuit_EventScript_Fight0
	case 1, HalcyonSpire_Circuit_EventScript_Fight1
	case 2, HalcyonSpire_Circuit_EventScript_Fight2
	case 3, HalcyonSpire_Circuit_EventScript_Fight3
	case 4, HalcyonSpire_Circuit_EventScript_Fight4
	case 5, HalcyonSpire_Circuit_EventScript_Fight5
	case 6, HalcyonSpire_Circuit_EventScript_Fight6
	case 7, HalcyonSpire_Circuit_EventScript_Fight7
	case 8, HalcyonSpire_Circuit_EventScript_Fight8
	case 9, HalcyonSpire_Circuit_EventScript_Fight9
	case 10, HalcyonSpire_Circuit_EventScript_Fight10
	case 11, HalcyonSpire_Circuit_EventScript_Fight11
	case 12, HalcyonSpire_Circuit_EventScript_Fight12
	case 13, HalcyonSpire_Circuit_EventScript_Fight13
	case 14, HalcyonSpire_Circuit_EventScript_Fight14
	case 15, HalcyonSpire_Circuit_EventScript_Fight15
	end

HalcyonSpire_Circuit_EventScript_Fight0::
	msgbox HalcyonSpire_Circuit_Text_Intro0, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_DEX_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_DEX_REMATCH, HalcyonSpire_Circuit_Text_Defeat0
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight1::
	msgbox HalcyonSpire_Circuit_Text_Intro1, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_NADIA_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_NADIA_REMATCH, HalcyonSpire_Circuit_Text_Defeat1
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight2::
	msgbox HalcyonSpire_Circuit_Text_Intro2, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_FERN_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_FERN_REMATCH, HalcyonSpire_Circuit_Text_Defeat2
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight3::
	msgbox HalcyonSpire_Circuit_Text_Intro3, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_BRAM_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_BRAM_REMATCH, HalcyonSpire_Circuit_Text_Defeat3
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight4::
	msgbox HalcyonSpire_Circuit_Text_Intro4, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_VESPER_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_VESPER_REMATCH, HalcyonSpire_Circuit_Text_Defeat4
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight5::
	msgbox HalcyonSpire_Circuit_Text_Intro5, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_OSRIC_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_OSRIC_REMATCH, HalcyonSpire_Circuit_Text_Defeat5
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight6::
	msgbox HalcyonSpire_Circuit_Text_Intro6, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_SKYE_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_SKYE_REMATCH, HalcyonSpire_Circuit_Text_Defeat6
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight7::
	msgbox HalcyonSpire_Circuit_Text_Intro7, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MARA_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_MARA_REMATCH, HalcyonSpire_Circuit_Text_Defeat7
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight8::
	msgbox HalcyonSpire_Circuit_Text_Intro8, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_ILSE_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_ILSE_REMATCH, HalcyonSpire_Circuit_Text_Defeat8
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight9::
	msgbox HalcyonSpire_Circuit_Text_Intro9, MSGBOX_DEFAULT
	closemessage
	goto_if_ne VAR_STARTER_MON, 0, HalcyonSpire_Circuit_EventScript_Fight9B
	cleartrainerflag TRAINER_CORIN_TINKATON_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_CORIN_TINKATON_REMATCH, HalcyonSpire_Circuit_Text_Defeat9
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight9B::
	cleartrainerflag TRAINER_CORIN_CHANDELURE_REMATCH
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_CORIN_CHANDELURE_REMATCH, HalcyonSpire_Circuit_Text_Defeat9
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight10::
	msgbox HalcyonSpire_Circuit_Text_Intro10, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_WREN_1
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_WREN_1, HalcyonSpire_Circuit_Text_Defeat10
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight11::
	msgbox HalcyonSpire_Circuit_Text_Intro11, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_SABLE
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_MERIDIAN_SABLE, HalcyonSpire_Circuit_Text_Defeat11
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight12::
	msgbox HalcyonSpire_Circuit_Text_Intro12, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_MOIRA
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_MERIDIAN_MOIRA, HalcyonSpire_Circuit_Text_Defeat12
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight13::
	msgbox HalcyonSpire_Circuit_Text_Intro13, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_VERA
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_MERIDIAN_VERA, HalcyonSpire_Circuit_Text_Defeat13
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight14::
	msgbox HalcyonSpire_Circuit_Text_Intro14, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_VARRICK
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_MERIDIAN_VARRICK, HalcyonSpire_Circuit_Text_Defeat14
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_Fight15::
	msgbox HalcyonSpire_Circuit_Text_Intro15, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_CIRCUIT_LIORA
	special AshenCircuitRentalIn
	trainerbattle_no_intro TRAINER_CIRCUIT_LIORA, HalcyonSpire_Circuit_Text_Defeat15
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_HostLeavesDesk::
	removeobject LOCALID_CIRCUIT_HOST
	return

HalcyonSpire_Circuit_EventScript_After::
	special AshenCircuitRentalOut
	specialvar VAR_RESULT, GetBattleOutcome
	copyvar VAR_TEMP_6, VAR_RESULT
	removeobject LOCALID_CIRCUIT_FOE
	setflag FLAG_HIDE_CIRCUIT_FOE
	call_if_eq VAR_TEMP_3, 15, HalcyonSpire_Circuit_EventScript_HostBack
	call HalcyonSpire_Circuit_EventScript_AfterHeal
	goto_if_ne VAR_TEMP_6, B_OUTCOME_WON, HalcyonSpire_Circuit_EventScript_Lost
	addvar VAR_TEMP_2, 1
	addvar VAR_TEMP_4, 1
	goto_if_eq VAR_TEMP_7, 3, HalcyonSpire_Circuit_EventScript_GauntletWon
	goto_if_eq VAR_TEMP_7, 2, HalcyonSpire_Circuit_EventScript_BestRental
	goto_if_eq VAR_TEMP_7, 1, HalcyonSpire_Circuit_EventScript_BestDoubles
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST, HalcyonSpire_Circuit_EventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST, VAR_TEMP_2
	goto HalcyonSpire_Circuit_EventScript_AfterBest
HalcyonSpire_Circuit_EventScript_BestDoubles::
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_DOUBLES, HalcyonSpire_Circuit_EventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST_DOUBLES, VAR_TEMP_2
HalcyonSpire_Circuit_EventScript_AfterBest::
	goto_if_eq VAR_TEMP_4, 7, HalcyonSpire_Circuit_EventScript_SetCleared
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	buffernumberstring STR_VAR_2, VAR_0x8004
	msgbox HalcyonSpire_Circuit_Text_WonNext, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, HalcyonSpire_Circuit_EventScript_Next
	goto HalcyonSpire_Circuit_EventScript_AskRetire
	end

HalcyonSpire_Circuit_EventScript_HostBack::
	addobject LOCALID_CIRCUIT_HOST
	return

HalcyonSpire_Circuit_EventScript_AskRetire::
	msgbox HalcyonSpire_Circuit_Text_AskRetire, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HalcyonSpire_Circuit_EventScript_Next
	goto HalcyonSpire_Circuit_EventScript_End
	end

HalcyonSpire_Circuit_EventScript_SetCleared::
	setvar VAR_TEMP_4, 0
	addvar VAR_TEMP_5, 1
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox HalcyonSpire_Circuit_Text_SetCleared, MSGBOX_DEFAULT
	call HalcyonSpire_Circuit_EventScript_Prize
	msgbox HalcyonSpire_Circuit_Text_AnotherSet, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, HalcyonSpire_Circuit_EventScript_Next
	goto HalcyonSpire_Circuit_EventScript_End
	end

@ prizes by set (this run): 1 Bottle Cap x2, 2 Ability Capsule, 3 Gold Bottle Cap, 4 Ability Patch, 5 Molten Ash Candy x2,
@ 6 PP Max x3, 7 Master Ball (once; Gold Bottle Cap after), then 3-6 again
HalcyonSpire_Circuit_EventScript_Prize::
	copyvar VAR_0x8004, VAR_TEMP_5
	goto_if_le VAR_0x8004, 7, HalcyonSpire_Circuit_EventScript_PrizePick
HalcyonSpire_Circuit_EventScript_PrizeWrap::
	subvar VAR_0x8004, 4
	goto_if_gt VAR_0x8004, 7, HalcyonSpire_Circuit_EventScript_PrizeWrap
	goto_if_eq VAR_0x8004, 7, HalcyonSpire_Circuit_EventScript_PrizeWrapTo3
	goto HalcyonSpire_Circuit_EventScript_PrizePick
HalcyonSpire_Circuit_EventScript_PrizeWrapTo3::
	setvar VAR_0x8004, 3
HalcyonSpire_Circuit_EventScript_PrizePick::
	switch VAR_0x8004
	case 1, HalcyonSpire_Circuit_EventScript_Prize1
	case 2, HalcyonSpire_Circuit_EventScript_Prize2
	case 3, HalcyonSpire_Circuit_EventScript_Prize3
	case 4, HalcyonSpire_Circuit_EventScript_Prize4
	case 5, HalcyonSpire_Circuit_EventScript_Prize5
	case 6, HalcyonSpire_Circuit_EventScript_Prize6
	case 7, HalcyonSpire_Circuit_EventScript_Prize7
	return
HalcyonSpire_Circuit_EventScript_Prize1::
	giveitem ITEM_BOTTLE_CAP, 2
	return
HalcyonSpire_Circuit_EventScript_Prize2::
	giveitem ITEM_ABILITY_CAPSULE
	return
HalcyonSpire_Circuit_EventScript_Prize3::
	giveitem ITEM_GOLD_BOTTLE_CAP
	return
HalcyonSpire_Circuit_EventScript_Prize4::
	giveitem ITEM_ABILITY_PATCH
	return
HalcyonSpire_Circuit_EventScript_Prize5::
	giveitem ITEM_MOLTEN_ASH_CANDY, 2
	return
HalcyonSpire_Circuit_EventScript_Prize6::
	giveitem ITEM_PP_MAX, 3
	return
HalcyonSpire_Circuit_EventScript_Prize7::
	goto_if_set FLAG_ASHEN_CIRCUIT_MASTER_BALL, HalcyonSpire_Circuit_EventScript_Prize3
	giveitem ITEM_MASTER_BALL
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_Circuit_EventScript_PrizeFull
	setflag FLAG_ASHEN_CIRCUIT_MASTER_BALL
	return
HalcyonSpire_Circuit_EventScript_PrizeFull::
	return

HalcyonSpire_Circuit_EventScript_Lost::
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox HalcyonSpire_Circuit_Text_Lost, MSGBOX_DEFAULT
	goto HalcyonSpire_Circuit_EventScript_End
	end

HalcyonSpire_Circuit_EventScript_End::
	clearflag FLAG_ASHEN_CIRCUIT_NO_WHITEOUT
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST
	call_if_eq VAR_TEMP_7, 1, HalcyonSpire_Circuit_EventScript_BufferBestDoubles
	call_if_eq VAR_TEMP_7, 2, HalcyonSpire_Circuit_EventScript_BufferBestRental
	call_if_eq VAR_TEMP_7, 3, HalcyonSpire_Circuit_EventScript_BufferBestGauntlet
	special AshenCircuitRentalClear
	setvar VAR_TEMP_7, 0
	msgbox HalcyonSpire_Circuit_Text_End, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, HalcyonSpire_Circuit_Movement_FromRing
	waitmovement 0
	release
	end

HalcyonSpire_Circuit_Movement_ToRing:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_right
	step_end

HalcyonSpire_Circuit_Movement_FromRing:
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_up
	step_end

HalcyonSpire_Circuit_EventScript_Scoreboard::
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES
	msgbox HalcyonSpire_Circuit_Text_Scoreboard, MSGBOX_SIGN
	end

HalcyonSpire_Circuit_EventScript_Fan1::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Circuit_EventScript_Fan1Burn
	msgbox HalcyonSpire_Circuit_Text_Fan1Seal, MSGBOX_NPC
	end
HalcyonSpire_Circuit_EventScript_Fan1Burn::
	msgbox HalcyonSpire_Circuit_Text_Fan1Burn, MSGBOX_NPC
	end

HalcyonSpire_Circuit_EventScript_Fan2::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Circuit_EventScript_Fan2Burn
	msgbox HalcyonSpire_Circuit_Text_Fan2Seal, MSGBOX_NPC
	end
HalcyonSpire_Circuit_EventScript_Fan2Burn::
	msgbox HalcyonSpire_Circuit_Text_Fan2Burn, MSGBOX_NPC
	end

HalcyonSpire_Circuit_EventScript_Fan3::
	msgbox HalcyonSpire_Circuit_Text_Fan3, MSGBOX_NPC
	end

HalcyonSpire_Circuit_Text_Welcome:
	.string "LIORA: Welcome to the ASHEN\n"
	.string "CIRCUIT. When this was the GILDED\l"
	.string "CLUB, Halcyon kept fighters here\l"
	.string "to amuse its investors.\p"
	.string "Now the ring is open to anyone.\n"
	.string "I'm LIORA. I used to book those\l"
	.string "fights. Now I keep them honest.$"

HalcyonSpire_Circuit_Text_HostBurn:
	.string "The COVENANT calls every match a\n"
	.string "trial by fire. I call it a good\l"
	.string "night's work.$"

HalcyonSpire_Circuit_Text_HostSeal:
	.string "The LANTERN PRESS broadcasts\n"
	.string "every match, so the whole region\l"
	.string "can watch.$"

HalcyonSpire_Circuit_Text_Rules:
	.string "The rules: seven battles make a\n"
	.string "set. I heal your team after every\l"
	.string "win.\p"
	.string "Lose once and your streak ends.\n"
	.string "The seventh battle of every set\l"
	.string "is against me, and every set you\l"
	.string "clear pays a prize.$"

HalcyonSpire_Circuit_Text_Ask:
	.string "Best streaks: {STR_VAR_1} in singles,\n"
	.string "{STR_VAR_2} in doubles. Step into the\l"
	.string "ring?$"

HalcyonSpire_Circuit_Text_Declined:
	.string "The ring will be here. So will I.$"

HalcyonSpire_Circuit_Text_Begin:
	.string "Then take your place! Ladies and\n"
	.string "gentlemen, a challenger!$"

HalcyonSpire_Circuit_Text_BattleNumber:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BATTLE {STR_VAR_1}!$"

HalcyonSpire_Circuit_Text_WonNext:
	.string "LIORA: That's {STR_VAR_1} in a row!\n"
	.string "Ready for battle {STR_VAR_2}?$"

HalcyonSpire_Circuit_Text_AskRetire:
	.string "LIORA: Retire now? Your streak\n"
	.string "ends here.$"

HalcyonSpire_Circuit_Text_SetCleared:
	.string "LIORA: A clean set! {STR_VAR_1} wins\n"
	.string "in a row. Here's your purse!$"

HalcyonSpire_Circuit_Text_AnotherSet:
	.string "LIORA: Go again? Your streak\n"
	.string "carries on.$"

HalcyonSpire_Circuit_Text_Lost:
	.string "LIORA: That's the bell! The\n"
	.string "streak ends at {STR_VAR_1}. Your\l"
	.string "team's patched up, don't worry.$"

HalcyonSpire_Circuit_Text_End:
	.string "LIORA: Final streak: {STR_VAR_1}.\n"
	.string "Best ever: {STR_VAR_2}. Come back any\l"
	.string "time.$"

HalcyonSpire_Circuit_Text_Scoreboard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE ASHEN CIRCUIT. Best streaks\n"
	.string "on the board: {STR_VAR_1} singles,\l"
	.string "{STR_VAR_2} doubles.$"

HalcyonSpire_Circuit_Text_Fan1Burn:
	.string "The COVENANT folks cheer every\n"
	.string "knockout like it's a sermon.\l"
	.string "Weird crowd. Great matches.$"

HalcyonSpire_Circuit_Text_Fan1Seal:
	.string "My kids watch these on the\n"
	.string "LANTERN PRESS broadcast. Say hi\l"
	.string "to the camera!$"

HalcyonSpire_Circuit_Text_Fan2Burn:
	.string "This club wouldn't let my father\n"
	.string "past the door. Tonight I've got\l"
	.string "the best seat in the house.$"

HalcyonSpire_Circuit_Text_Fan2Seal:
	.string "They're rebuilding the old town\n"
	.string "with the ticket money. Every\l"
	.string "match lays a brick.$"

HalcyonSpire_Circuit_Text_Fan3:
	.string "I've got a whole notebook of who\n"
	.string "beats who. LIORA's never lost a\l"
	.string "seventh match. Not once!$"

HalcyonSpire_Circuit_Text_Intro0:
	.string "DEX HARROW: Rain's coming in off\n"
	.string "the harbor, kid. Same as the day\l"
	.string "we met. Let's see if you still\l"
	.string "float!$"

HalcyonSpire_Circuit_Text_Defeat0:
	.string "Sunk again. Saltgate's going to\n"
	.string "hear about this.$"

HalcyonSpire_Circuit_Text_Intro1:
	.string "NADIA: The Rustline crew bet a\n"
	.string "week of rations on me. Don't make\l"
	.string "me walk home hungry!$"

HalcyonSpire_Circuit_Text_Defeat1:
	.string "Barriers down. Guess I'm buying\n"
	.string "the rations.$"

HalcyonSpire_Circuit_Text_Intro2:
	.string "FERN: My hedges grow back now. So\n"
	.string "does my team. Let me show you!$"

HalcyonSpire_Circuit_Text_Defeat2:
	.string "Pruned to the roots. Well played.$"

HalcyonSpire_Circuit_Text_Intro3:
	.string "BRAM: The foundry's cold for the\n"
	.string "night. I brought the heat with\l"
	.string "me!$"

HalcyonSpire_Circuit_Text_Defeat3:
	.string "Ha! You'd make a fine smith.$"

HalcyonSpire_Circuit_Text_Intro4:
	.string "VESPER: I've already seen how\n"
	.string "this ends. I came anyway.$"

HalcyonSpire_Circuit_Text_Defeat4:
	.string "I saw it right. I just hoped I\n"
	.string "hadn't.$"

HalcyonSpire_Circuit_Text_Intro5:
	.string "OSRIC: Even in the light, the\n"
	.string "vigil goes on. Stand and be\l"
	.string "weighed.$"

HalcyonSpire_Circuit_Text_Defeat5:
	.string "Weighed, and found worthy. Go in\n"
	.string "peace.$"

HalcyonSpire_Circuit_Text_Intro6:
	.string "SKYE: No cable cars, no Director.\n"
	.string "Just wind and wings this time!$"

HalcyonSpire_Circuit_Text_Defeat6:
	.string "Grounded! Good flying, really.$"

HalcyonSpire_Circuit_Text_Intro7:
	.string "MARA: My father built this hall\n"
	.string "for his investors. Tonight it's\l"
	.string "mine. Let's make it count.$"

HalcyonSpire_Circuit_Text_Defeat7:
	.string "The first fair fight this room\n"
	.string "has ever seen.$"

HalcyonSpire_Circuit_Text_Intro8:
	.string "ILSE: I signed a report I'll\n"
	.string "regret forever. Losing to you I\l"
	.string "can live with. Ready?$"

HalcyonSpire_Circuit_Text_Defeat8:
	.string "Thank you. I needed to lose to\n"
	.string "someone honest.$"

HalcyonSpire_Circuit_Text_Intro9:
	.string "CORIN: Hey! They put me on the\n"
	.string "guest list! No holding back this\l"
	.string "time!$"

HalcyonSpire_Circuit_Text_Defeat9:
	.string "Still can't catch you. Never\n"
	.string "stopped trying, though.$"

HalcyonSpire_Circuit_Text_Intro10:
	.string "WREN: The Brineworks gym is mine\n"
	.string "now, so this counts as a leader's\l"
	.string "challenge! Scrap team, go!$"

HalcyonSpire_Circuit_Text_Defeat10:
	.string "Ugh! Back to the workshop. I'm\n"
	.string "adding a turbo.$"

HalcyonSpire_Circuit_Text_Intro11:
	.string "SABLE: I kept the peace for the\n"
	.string "wrong people. In this ring at\l"
	.string "least the rules are fair.$"

HalcyonSpire_Circuit_Text_Defeat11:
	.string "Fair rules, fair loss. Noted.$"

HalcyonSpire_Circuit_Text_Intro12:
	.string "MOIRA: I counted all 412 names.\n"
	.string "Every battle reminds me why I\l"
	.string "kept counting.$"

HalcyonSpire_Circuit_Text_Defeat12:
	.string "Rest well. All of you.$"

HalcyonSpire_Circuit_Text_Intro13:
	.string "VERA: One key, one point of\n"
	.string "failure. I designed it. Now I\l"
	.string "test everything twice. Including\l"
	.string "you.$"

HalcyonSpire_Circuit_Text_Defeat13:
	.string "Tested. Passed. Unlike my safety.$"

HalcyonSpire_Circuit_Text_Intro14:
	.string "VARRICK: I cleared the skies that\n"
	.string "night on orders. Tonight I fly\l"
	.string "for myself!$"

HalcyonSpire_Circuit_Text_Defeat14:
	.string "Down in flames. Fitting.$"

HalcyonSpire_Circuit_Text_Intro15:
	.string "LIORA: Six wins! Then the ring is\n"
	.string "yours, if you can take it from\l"
	.string "me!$"

HalcyonSpire_Circuit_Text_Defeat15:
	.string "The ring changes hands! Take a\n"
	.string "bow, CHAMPION.$"

@ >>> circuit doubles (tools/ashen/gen_circuit_doubles.py)
HalcyonSpire_Circuit_EventScript_Mode::
	setvar VAR_TEMP_7, 0
	special AshenCircuitRentalClear
	message HalcyonSpire_Circuit_Text_Mode
	waitmessage
	dynmultipush HalcyonSpire_Circuit_Text_Singles, 0
	dynmultipush HalcyonSpire_Circuit_Text_Doubles, 1
	dynmultipush HalcyonSpire_Circuit_Text_Rental, 2
	call_if_set FLAG_ASHEN_FINALE_DONE, HalcyonSpire_Circuit_EventScript_PushGauntlet
	dynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, HalcyonSpire_Circuit_EventScript_ModeEnd
	goto_if_eq VAR_RESULT, 0, HalcyonSpire_Circuit_EventScript_ModeEnd
	goto_if_eq VAR_RESULT, 2, HalcyonSpire_Circuit_EventScript_Rental
	goto_if_eq VAR_RESULT, 3, HalcyonSpire_Circuit_EventScript_Gauntlet
	special AshenCircuitCanDouble
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_Circuit_EventScript_NeedTwo
	setvar VAR_TEMP_7, 1
	msgbox HalcyonSpire_Circuit_Text_DoublesOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 1
HalcyonSpire_Circuit_EventScript_ModeEnd::
	return

HalcyonSpire_Circuit_EventScript_NeedTwo::
	msgbox HalcyonSpire_Circuit_Text_NeedTwo, MSGBOX_DEFAULT
	setvar VAR_RESULT, MULTI_B_PRESSED
	return

HalcyonSpire_Circuit_EventScript_BufferBestDoubles::
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_DOUBLES
	return

HalcyonSpire_Circuit_Text_Mode:
	.string "LIORA: What's it to be tonight?$"

HalcyonSpire_Circuit_Text_Singles:
	.string "SINGLES$"

HalcyonSpire_Circuit_Text_Doubles:
	.string "DOUBLES$"

HalcyonSpire_Circuit_Text_DoublesOn:
	.string "LIORA: Doubles! Two at a time, every\n"
	.string "fight. The crowd loves a mess.$"

HalcyonSpire_Circuit_Text_NeedTwo:
	.string "LIORA: Doubles takes two fighters\n"
	.string "who can stand. Come back with a\l"
	.string "fuller team.$"
@ <<< circuit doubles

@ >>> circuit rentals (tools/ashen/gen_circuit_rentals.py)
HalcyonSpire_Circuit_EventScript_Rental::
	setvar VAR_TEMP_7, 2
	special AshenCircuitRentalDraw
	msgbox HalcyonSpire_Circuit_Text_RentalOn, MSGBOX_DEFAULT
	buffernumberstring STR_VAR_1, VAR_CIRCUIT_BEST_RENTAL
	msgbox HalcyonSpire_Circuit_Text_RentalBest, MSGBOX_DEFAULT
	setvar VAR_RESULT, 2
	return

HalcyonSpire_Circuit_EventScript_BestRental::
	goto_if_le VAR_TEMP_2, VAR_CIRCUIT_BEST_RENTAL, HalcyonSpire_Circuit_EventScript_AfterBest
	copyvar VAR_CIRCUIT_BEST_RENTAL, VAR_TEMP_2
	goto HalcyonSpire_Circuit_EventScript_AfterBest

HalcyonSpire_Circuit_EventScript_BufferBestRental::
	buffernumberstring STR_VAR_2, VAR_CIRCUIT_BEST_RENTAL
	return

HalcyonSpire_Circuit_Text_Rental:
	.string "RENTAL$"

HalcyonSpire_Circuit_Text_RentalOn:
	.string "LIORA: Rentals! Your own team sits\n"
	.string "this one out. Tonight you fight with\l"
	.string "{STR_VAR_1}, {STR_VAR_2} and {STR_VAR_3}.$"

HalcyonSpire_Circuit_Text_RentalBest:
	.string "LIORA: Best rental streak so far:\n"
	.string "{STR_VAR_1}. Borrowed fists, real crowd.$"

@ <<< circuit rentals

@ >>> circuit gauntlet (tools/ashen/gen_circuit_gauntlet.py)
HalcyonSpire_Circuit_EventScript_PushGauntlet::
	dynmultipush HalcyonSpire_Circuit_Text_Gauntlet, 3
	return

HalcyonSpire_Circuit_EventScript_Gauntlet::
	setvar VAR_TEMP_7, 3
	msgbox HalcyonSpire_Circuit_Text_GauntletOn, MSGBOX_DEFAULT
	setvar VAR_RESULT, 3
	return

HalcyonSpire_Circuit_EventScript_AfterHeal::
	goto_if_ne VAR_TEMP_7, 3, HalcyonSpire_Circuit_EventScript_AfterHealNow
	goto_if_eq VAR_TEMP_6, B_OUTCOME_WON, HalcyonSpire_Circuit_EventScript_AfterHealEnd
HalcyonSpire_Circuit_EventScript_AfterHealNow::
	special HealPlayerParty
HalcyonSpire_Circuit_EventScript_AfterHealEnd::
	return

HalcyonSpire_Circuit_EventScript_GauntletNext::
	special AshenGauntletPrepare
	copyvar VAR_TEMP_3, VAR_RESULT
	addvar VAR_TEMP_3, 100
	clearflag FLAG_HIDE_CIRCUIT_FOE
	addobject LOCALID_CIRCUIT_FOE
	playse SE_DOOR
	copyvar VAR_0x8004, VAR_TEMP_2
	addvar VAR_0x8004, 1
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox HalcyonSpire_Circuit_Text_GauntletBout, MSGBOX_DEFAULT
	switch VAR_RESULT
	case 0, HalcyonSpire_Circuit_EventScript_GFight0
	case 1, HalcyonSpire_Circuit_EventScript_GFight1
	case 2, HalcyonSpire_Circuit_EventScript_GFight2
	case 3, HalcyonSpire_Circuit_EventScript_GFight3
	case 4, HalcyonSpire_Circuit_EventScript_GFight4
	case 5, HalcyonSpire_Circuit_EventScript_GFight5
	case 6, HalcyonSpire_Circuit_EventScript_GFight6
	case 7, HalcyonSpire_Circuit_EventScript_GFight7
	case 8, HalcyonSpire_Circuit_EventScript_GFight8
	case 9, HalcyonSpire_Circuit_EventScript_GFight9
	case 10, HalcyonSpire_Circuit_EventScript_GFight10
	case 11, HalcyonSpire_Circuit_EventScript_GFight11
	end

HalcyonSpire_Circuit_EventScript_GFight0::
	msgbox HalcyonSpire_Circuit_Text_GIntro0, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_CALLOWAY_REACH_BURN
	trainerbattle_no_intro TRAINER_CALLOWAY_REACH_BURN, HalcyonSpire_Circuit_Text_GDefeat0
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight1::
	msgbox HalcyonSpire_Circuit_Text_GIntro1, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MIRE_MAELIS
	trainerbattle_no_intro TRAINER_MIRE_MAELIS, HalcyonSpire_Circuit_Text_GDefeat1
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight2::
	msgbox HalcyonSpire_Circuit_Text_GIntro2, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_CINDER_EMBRY
	trainerbattle_no_intro TRAINER_CINDER_EMBRY, HalcyonSpire_Circuit_Text_GDefeat2
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight3::
	msgbox HalcyonSpire_Circuit_Text_GIntro3, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_RELAY_KINDLE
	trainerbattle_no_intro TRAINER_RELAY_KINDLE, HalcyonSpire_Circuit_Text_GDefeat3
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight4::
	msgbox HalcyonSpire_Circuit_Text_GIntro4, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_UNDERTOW_VARN
	trainerbattle_no_intro TRAINER_UNDERTOW_VARN, HalcyonSpire_Circuit_Text_GDefeat4
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight5::
	msgbox HalcyonSpire_Circuit_Text_GIntro5, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_AUREL
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, HalcyonSpire_Circuit_Text_GDefeat5
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight6::
	msgbox HalcyonSpire_Circuit_Text_GIntro6, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_CALLOWAY_REACH_SEAL
	trainerbattle_no_intro TRAINER_CALLOWAY_REACH_SEAL, HalcyonSpire_Circuit_Text_GDefeat6
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight7::
	msgbox HalcyonSpire_Circuit_Text_GIntro7, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MIRE_VOSS
	trainerbattle_no_intro TRAINER_MIRE_VOSS, HalcyonSpire_Circuit_Text_GDefeat7
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight8::
	msgbox HalcyonSpire_Circuit_Text_GIntro8, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_CINDER_PELL
	trainerbattle_no_intro TRAINER_CINDER_PELL, HalcyonSpire_Circuit_Text_GDefeat8
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight9::
	msgbox HalcyonSpire_Circuit_Text_GIntro9, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_RELAY_HASK
	trainerbattle_no_intro TRAINER_RELAY_HASK, HalcyonSpire_Circuit_Text_GDefeat9
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight10::
	msgbox HalcyonSpire_Circuit_Text_GIntro10, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_UNDERTOW_REIN
	trainerbattle_no_intro TRAINER_UNDERTOW_REIN, HalcyonSpire_Circuit_Text_GDefeat10
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GFight11::
	msgbox HalcyonSpire_Circuit_Text_GIntro11, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_MERIDIAN_AUREL
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, HalcyonSpire_Circuit_Text_GDefeat11
	goto HalcyonSpire_Circuit_EventScript_After
	end

HalcyonSpire_Circuit_EventScript_GauntletWon::
	special AshenGauntletRecord
	goto_if_ge VAR_TEMP_2, 6, HalcyonSpire_Circuit_EventScript_GauntletCleared
	buffernumberstring STR_VAR_1, VAR_TEMP_2
	msgbox HalcyonSpire_Circuit_Text_GauntletNoRest, MSGBOX_DEFAULT
	goto HalcyonSpire_Circuit_EventScript_GauntletNext
	end

HalcyonSpire_Circuit_EventScript_GauntletCleared::
	special HealPlayerParty
	playfanfare MUS_OBTAIN_BADGE
	msgbox HalcyonSpire_Circuit_Text_GauntletCleared, MSGBOX_DEFAULT
	waitfanfare
	special AshenGauntletCleared
	goto_if_eq VAR_RESULT, FALSE, HalcyonSpire_Circuit_EventScript_GauntletAgain
	giveitem ITEM_ABILITY_PATCH, 2
	giveitem ITEM_GOLD_BOTTLE_CAP, 3
	giveitem ITEM_MOLTEN_ASH_CANDY, 5
	goto HalcyonSpire_Circuit_EventScript_End
	end

HalcyonSpire_Circuit_EventScript_GauntletAgain::
	giveitem ITEM_GOLD_BOTTLE_CAP
	goto HalcyonSpire_Circuit_EventScript_End
	end

HalcyonSpire_Circuit_EventScript_BufferBestGauntlet::
	special AshenGauntletBest
	buffernumberstring STR_VAR_2, VAR_RESULT
	return

HalcyonSpire_Circuit_Text_Gauntlet:
	.string "GAUNTLET$"

HalcyonSpire_Circuit_Text_GauntletOn:
	.string "LIORA: The GAUNTLET. Everyone who\n"
	.string "came for this city after the\l"
	.string "fire, one after another.\p"
	.string "I patch you up now and that's it.\n"
	.string "No breaks between bouts. No\l"
	.string "retiring halfway. Ready?$"

HalcyonSpire_Circuit_Text_GauntletBout:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}GAUNTLET, BOUT {STR_VAR_1} OF 6!$"

HalcyonSpire_Circuit_Text_GauntletNoRest:
	.string "LIORA: That's {STR_VAR_1} down!\n"
	.string "No rest, the next one's already\l"
	.string "in the ring!$"

HalcyonSpire_Circuit_Text_GauntletCleared:
	.string "LIORA: That's all six! Nobody's\n"
	.string "ever walked out of the GAUNTLET\l"
	.string "standing! The ring's yours\n"
	.string "tonight!$"

HalcyonSpire_Circuit_Text_GIntro0:
	.string "CALLOWAY: You again. I came to\n"
	.string "the city to see the ashes up\l"
	.string "close. Fine. Let's add yours.$"

HalcyonSpire_Circuit_Text_GDefeat0:
	.string "I always did back the wrong\n"
	.string "horse.$"

HalcyonSpire_Circuit_Text_GIntro1:
	.string "MAELIS: The fire asked for you by\n"
	.string "name. I only carry its messages.$"

HalcyonSpire_Circuit_Text_GDefeat1:
	.string "Then the fire chose well.$"

HalcyonSpire_Circuit_Text_GIntro2:
	.string "EMBRY: I keep the old town's\n"
	.string "embers. Tonight I keep this ring.$"

HalcyonSpire_Circuit_Text_GDefeat2:
	.string "The embers go out. They always\n"
	.string "come back.$"

HalcyonSpire_Circuit_Text_GIntro3:
	.string "KINDLE: The Relay burned clean.\n"
	.string "Let's see if you burn as well.$"

HalcyonSpire_Circuit_Text_GDefeat3:
	.string "Clean. Like the drives.$"

HalcyonSpire_Circuit_Text_GIntro4:
	.string "VARN: The sea cave was mine. The\n"
	.string "sun goes where I go. Stand in it.$"

HalcyonSpire_Circuit_Text_GDefeat4:
	.string "The tide always turns.$"

HalcyonSpire_Circuit_Text_GIntro5:
	.string "AUREL: Five of them down and\n"
	.string "still standing. The city chose a\l"
	.string "strange heir. Let me test the\n"
	.string "inheritance.$"

HalcyonSpire_Circuit_Text_GDefeat5:
	.string "Then it's yours. All of it.$"

HalcyonSpire_Circuit_Text_GIntro6:
	.string "CALLOWAY: I'm told this is a fair\n"
	.string "fight. I've never had one of\l"
	.string "those. Let's find out what it's\n"
	.string "like.$"

HalcyonSpire_Circuit_Text_GDefeat6:
	.string "So that's what fair feels like. I\n"
	.string "hate it.$"

HalcyonSpire_Circuit_Text_GIntro7:
	.string "VOSS: I cleaned up after Halcyon\n"
	.string "for eight years. I can clean up\l"
	.string "after you.$"

HalcyonSpire_Circuit_Text_GDefeat7:
	.string "Fine. Write it in the log.$"

HalcyonSpire_Circuit_Text_GIntro8:
	.string "PELL: Surveyed, measured,\n"
	.string "condemned. That was the job.\l"
	.string "You're next on the list.$"

HalcyonSpire_Circuit_Text_GDefeat8:
	.string "The survey was wrong.$"

HalcyonSpire_Circuit_Text_GIntro9:
	.string "HASK: I built HALCYON NET to\n"
	.string "never lose. Let's see if I built\l"
	.string "myself the same way.$"

HalcyonSpire_Circuit_Text_GDefeat9:
	.string "I should have added a backup.$"

HalcyonSpire_Circuit_Text_GIntro10:
	.string "REIN: I drafted the Director's\n"
	.string "exit. I can draft yours.$"

HalcyonSpire_Circuit_Text_GDefeat10:
	.string "Objection noted. And overruled.$"

HalcyonSpire_Circuit_Text_GIntro11:
	.string "AUREL: My daughter says I should\n"
	.string "lose with grace. Let's see if I\l"
	.string "learned anything.$"

HalcyonSpire_Circuit_Text_GDefeat11:
	.string "Grace. Yes. I'm learning.$"

@ <<< circuit gauntlet
