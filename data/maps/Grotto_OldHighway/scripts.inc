@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_OldHighway_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_OldHighway_OnTransition
	.byte 0

Grotto_OldHighway_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 34
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_OldHighway_EventScript_HideMon
	setvar VAR_0x8004, 38
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_OldHighway_EventScript_HideItem
	end

Grotto_OldHighway_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_OldHighway_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_OldHighway_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_OLD_HIGHWAY, 36, 4
	waitstate
	releaseall
	end

Grotto_OldHighway_EventScript_Hollow::
	msgbox Grotto_OldHighway_Text_Hollow, MSGBOX_SIGN
	end

Grotto_OldHighway_EventScript_Item::
	lock
	finditem ITEM_METAL_COAT
	goto_if_eq VAR_0x8007, FALSE, Grotto_OldHighway_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 38
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_OldHighway_EventScript_ItemEnd::
	release
	end

Grotto_OldHighway_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_VAROOM, CRY_MODE_ENCOUNTER
	msgbox Grotto_OldHighway_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_VAROOM, 36
	setvar VAR_0x8004, 34
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_OldHighway_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_OldHighway_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_OldHighway_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_OldHighway_EventScript_MonFled
	goto Grotto_OldHighway_EventScript_MonGone
	end

Grotto_OldHighway_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_OldHighway_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_OldHighway_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_OldHighway_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A green hollow off the highway.\n"
	.string "Someone dumped an engine here\l"
	.string "years ago, and something lives in\l"
	.string "it.$"

Grotto_OldHighway_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The VAROOM lifts its head. It has\n"
	.string "never seen a person before.$"

Grotto_OldHighway_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The VAROOM slipped away through\n"
	.string "the roots. It won't be back.$"

