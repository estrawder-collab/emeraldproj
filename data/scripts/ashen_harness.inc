@ Ashen Requiem: test-harness scripts (hl.c `script N`, debug builds only call them)
EventScript_AshenHarnessHatchEgg::
	lockall
	giveegg SPECIES_TOGEPI
	getpartysize
	subvar VAR_RESULT, 1
	copyvar VAR_0x8004, VAR_RESULT
	special EggHatch
	waitstate
	releaseall
	end

@ hl.c `script 4`: plays the cry of the species in VAR_0x8004 with the music faded out (cry recordings)
EventScript_AshenHarnessPlayCry::
	lockall
	fadeoutbgm 0
	delay 30
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	waitmoncry
	delay 20
	fadeinbgm 0
	releaseall
	end

@ hl.c `script 5`: the opening fight again (starter rebalance checks). VAR_0x8004 = the starter (0 LITWICK, 1 SHROODLE,
@ 2 TINKATINK): the party becomes that one starter at Lv 5 and CORIN's pier battle for it runs, with no heal afterwards;
@ VAR_0x8005 = the outcome (1 won, 2 lost).
EventScript_AshenHarnessPier::
	lockall
	special AshenHarnessStarterOnly
	setvar VAR_0x8005, 0
	switch VAR_0x8004
	case 0, EventScript_AshenHarnessPier0
	case 1, EventScript_AshenHarnessPier1
	case 2, EventScript_AshenHarnessPier2
	releaseall
	end

EventScript_AshenHarnessPier0::
	cleartrainerflag TRAINER_CORIN_PIER_LITWICK
	trainerbattle_earlyrival TRAINER_CORIN_PIER_LITWICK, 0, EventScript_AshenHarnessPierText, EventScript_AshenHarnessPierText
	goto EventScript_AshenHarnessPierDone

EventScript_AshenHarnessPier1::
	cleartrainerflag TRAINER_CORIN_PIER_SHROODLE
	trainerbattle_earlyrival TRAINER_CORIN_PIER_SHROODLE, 0, EventScript_AshenHarnessPierText, EventScript_AshenHarnessPierText
	goto EventScript_AshenHarnessPierDone

EventScript_AshenHarnessPier2::
	cleartrainerflag TRAINER_CORIN_PIER_TINKATINK
	trainerbattle_earlyrival TRAINER_CORIN_PIER_TINKATINK, 0, EventScript_AshenHarnessPierText, EventScript_AshenHarnessPierText
	goto EventScript_AshenHarnessPierDone

EventScript_AshenHarnessPierDone::
	specialvar VAR_0x8005, GetBattleOutcome
	releaseall
	end

EventScript_AshenHarnessPierText:
	.string "…$"

@ hl.c `script 6`: the mining minigame (expansion 1.18) straight from the field
EventScript_AshenHarnessMining::
	lockall
	special StartMining
	waitstate
	releaseall
	end

@ hl.c `script 7`: item descriptions on pickup: a new item (box + icon), then one already in the bag (icon only)
EventScript_AshenHarnessGiveItems::
	lockall
	giveitem ITEM_AMULET_COIN
	giveitem ITEM_POTION
	releaseall
	end

@ hl.c `script 8`: LIORA's pool team (and her last-POKeMON line); `script 9`: AUREL (Dynamax line + last line)
EventScript_AshenHarnessLiora::
	cleartrainerflag TRAINER_CIRCUIT_LIORA
	trainerbattle_no_intro TRAINER_CIRCUIT_LIORA, EventScript_AshenHarnessPierText
	releaseall
	end

EventScript_AshenHarnessAurel::
	cleartrainerflag TRAINER_CHAMPION_AUREL
	trainerbattle_no_intro TRAINER_CHAMPION_AUREL, EventScript_AshenHarnessPierText
	releaseall
	end

@ hl.c `script 10`: the Town Map (AREA PROGRESS); `script 100` opens the fly map from C
EventScript_AshenHarnessTownMap::
	lockall
	special FieldShowRegionMap
	waitstate
	releaseall
	end
