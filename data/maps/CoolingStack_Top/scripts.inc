@ Ashen Requiem postgame: CORE COOLING STACK 2 (tools/ashen/gen_postgame_stack.py; re-run it rather than editing).

CoolingStack_Top_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoolingStack_Top_OnTransition
	.byte 0

CoolingStack_Top_OnTransition:
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
	call CoolingStack_Top_EventScript_SetLegends
	goto_if_set FLAG_ASHEN_STACK_BOSS_BEATEN, CoolingStack_Top_EventScript_TransEnd
	call_if_set FLAG_REQUIEM_BURN, CoolingStack_Top_EventScript_ShowMagda
	call_if_set FLAG_REQUIEM_SEAL, CoolingStack_Top_EventScript_ShowTarrant
CoolingStack_Top_EventScript_TransEnd::
	end

CoolingStack_Top_EventScript_ShowMagda::
	clearflag FLAG_TEMP_13
	return

CoolingStack_Top_EventScript_ShowTarrant::
	clearflag FLAG_TEMP_14
	return

CoolingStack_Top_EventScript_SetLegends::
	setflag FLAG_TEMP_15
	setflag FLAG_TEMP_16
	goto_if_unset FLAG_ASHEN_STACK_BOSS_BEATEN, Common_EventScript_NopReturn
	call_if_set FLAG_REQUIEM_BURN, CoolingStack_Top_EventScript_ShowVolcanion
	call_if_set FLAG_REQUIEM_SEAL, CoolingStack_Top_EventScript_ShowKyurem
	return

CoolingStack_Top_EventScript_ShowVolcanion::
	goto_if_set FLAG_ASHEN_VOLCANION_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_15
	return

CoolingStack_Top_EventScript_ShowKyurem::
	goto_if_set FLAG_ASHEN_KYUREM_CAUGHT, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_16
	return

CoolingStack_Top_EventScript_Valve::
	msgbox CoolingStack_Top_Text_Valve, MSGBOX_SIGN
	end

CoolingStack_Top_Text_Valve:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The condenser's outlet valve has\n"
	.string "been welded shut. A tag wired to\l"
	.string "it reads: “SAVINGS MEASURE.\l"
	.string "02:49. A.T.”$"

CoolingStack_Top_EventScript_Magda::
	lock
	faceplayer
	msgbox CoolingStack_Top_Text_MagdaIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_STACK_MAGDA, CoolingStack_Top_Text_MagdaDefeat
	msgbox CoolingStack_Top_Text_MagdaAfter, MSGBOX_DEFAULT
	giveitem ITEM_LOADED_DICE
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_STACK_BOSS_BEATEN
	removeobject LOCALID_STACK_MAGDA
	call CoolingStack_Top_EventScript_SetLegends
	addobject LOCALID_STACK_VOLCANION
	fadescreen FADE_FROM_BLACK
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	delay 30
	playmoncry SPECIES_VOLCANION, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox CoolingStack_Top_Text_MagdaRises, MSGBOX_DEFAULT
	release
	end

CoolingStack_Top_Text_MagdaIntro:
	.string "Eight years this throat has been\n"
	.string "choking on its own steam. The\l"
	.string "valve was welded shut at 02:49,\l"
	.string "did you know? Twenty-three\l"
	.string "minutes before.\p"
	.string "You let CINDERHALL burn. Then let\n"
	.string "the stack breathe! One breath of\l"
	.string "fire, straight up, for everyone\l"
	.string "who couldn't.$"

CoolingStack_Top_Text_MagdaDefeat:
	.string "The fire... goes where you send\n"
	.string "it.$"

CoolingStack_Top_Text_MagdaAfter:
	.string "Take the dice. I gambled on a lot\n"
	.string "of things tonight.\p"
	.string "Listen. Something down in the\n"
	.string "condenser just took a breath.$"

CoolingStack_Top_Text_MagdaRises:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The welded valve tears loose with\n"
	.string "a shriek. Steam and fire roar up\l"
	.string "the stack, and something stands\l"
	.string "in the middle of it.$"

CoolingStack_Top_EventScript_Tarrant::
	lock
	faceplayer
	msgbox CoolingStack_Top_Text_TarrantIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_STACK_TARRANT, CoolingStack_Top_Text_TarrantDefeat
	msgbox CoolingStack_Top_Text_TarrantAfter, MSGBOX_DEFAULT
	giveitem ITEM_CLEAR_AMULET
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_STACK_BOSS_BEATEN
	removeobject LOCALID_STACK_TARRANT
	call CoolingStack_Top_EventScript_SetLegends
	addobject LOCALID_STACK_KYUREM
	fadescreen FADE_FROM_BLACK
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	delay 30
	playmoncry SPECIES_KYUREM, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox CoolingStack_Top_Text_TarrantRises, MSGBOX_DEFAULT
	release
	end

CoolingStack_Top_Text_TarrantIntro:
	.string "Chief Engineer TARRANT. I signed\n"
	.string "those inspections. Acceptable\l"
	.string "risk. And I welded the outlet\l"
	.string "shut myself, to save on the\l"
	.string "coolant bill.\p"
	.string "The PRESS is digging. So the\n"
	.string "stack goes under concrete\l"
	.string "tonight, and my name with it.\l"
	.string "Unless you stop me.$"

CoolingStack_Top_Text_TarrantDefeat:
	.string "Then let them dig.$"

CoolingStack_Top_Text_TarrantAfter:
	.string "The amulet was a gift from my\n"
	.string "crew. Most of them are on the\l"
	.string "memorial now.\p"
	.string "Do you hear that? The coolant in\n"
	.string "the condenser... it's freezing.$"

CoolingStack_Top_Text_TarrantRises:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The old coolant in the condenser\n"
	.string "freezes in an instant, white\l"
	.string "frost racing up the walls, and\l"
	.string "something vast takes shape in the\l"
	.string "ice.$"

CoolingStack_Top_EventScript_Volcanion::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_VOLCANION, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_VOLCANION, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, CoolingStack_Top_EventScript_VolcanionCaught
	msgbox CoolingStack_Top_Text_VolcanionStays, MSGBOX_DEFAULT
	release
	end

CoolingStack_Top_EventScript_VolcanionCaught::
	setflag FLAG_ASHEN_VOLCANION_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

CoolingStack_Top_EventScript_Kyurem::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KYUREM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KYUREM, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, CoolingStack_Top_EventScript_KyuremCaught
	msgbox CoolingStack_Top_Text_KyuremStays, MSGBOX_DEFAULT
	release
	end

CoolingStack_Top_EventScript_KyuremCaught::
	setflag FLAG_ASHEN_KYUREM_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

CoolingStack_Top_Text_VolcanionStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}VOLCANION vents a column of steam\n"
	.string "and settles back over the\l"
	.string "condenser.$"

CoolingStack_Top_Text_KyuremStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}KYUREM sinks back into the frozen\n"
	.string "coolant, watching you.$"

