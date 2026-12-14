@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_HollowWood_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_HollowWood_OnTransition
	.byte 0

Grotto_HollowWood_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 1
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_HollowWood_EventScript_HideMon
	setvar VAR_0x8004, 5
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_HollowWood_EventScript_HideItem
	end

Grotto_HollowWood_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_HollowWood_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_HollowWood_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_HOLLOW_WOOD, 12, 28
	waitstate
	releaseall
	end

Grotto_HollowWood_EventScript_Hollow::
	msgbox Grotto_HollowWood_Text_Hollow, MSGBOX_SIGN
	end

Grotto_HollowWood_EventScript_Item::
	lock
	finditem ITEM_DUSK_STONE
	goto_if_eq VAR_0x8007, FALSE, Grotto_HollowWood_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 5
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_HollowWood_EventScript_ItemEnd::
	release
	end

Grotto_HollowWood_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZORUA, CRY_MODE_ENCOUNTER
	msgbox Grotto_HollowWood_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_ZORUA, 45
	setvar VAR_0x8004, 1
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_HollowWood_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_HollowWood_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_HollowWood_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_HollowWood_EventScript_MonFled
	goto Grotto_HollowWood_EventScript_MonGone
	end

Grotto_HollowWood_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_HollowWood_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_HollowWood_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_HollowWood_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A clearing the fire went round.\n"
	.string "The grass is still wet.$"

Grotto_HollowWood_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ZORUA lifts its head. It has\n"
	.string "never seen a person before.$"

Grotto_HollowWood_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ZORUA slipped away through\n"
	.string "the roots. It won't be back.$"

