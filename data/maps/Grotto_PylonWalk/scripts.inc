@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_PylonWalk_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_PylonWalk_OnTransition
	.byte 0

Grotto_PylonWalk_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 18
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_PylonWalk_EventScript_HideMon
	setvar VAR_0x8004, 22
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_PylonWalk_EventScript_HideItem
	end

Grotto_PylonWalk_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_PylonWalk_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_PylonWalk_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_PYLON_WALK, 38, 4
	waitstate
	releaseall
	end

Grotto_PylonWalk_EventScript_Hollow::
	msgbox Grotto_PylonWalk_Text_Hollow, MSGBOX_SIGN
	end

Grotto_PylonWalk_EventScript_Item::
	lock
	finditem ITEM_ELECTRIC_SEED
	goto_if_eq VAR_0x8007, FALSE, Grotto_PylonWalk_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 22
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_PylonWalk_EventScript_ItemEnd::
	release
	end

Grotto_PylonWalk_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_TOGEDEMARU, CRY_MODE_ENCOUNTER
	msgbox Grotto_PylonWalk_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_TOGEDEMARU, 50
	setvar VAR_0x8004, 18
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_PylonWalk_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_PylonWalk_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_PylonWalk_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_PylonWalk_EventScript_MonFled
	goto Grotto_PylonWalk_EventScript_MonGone
	end

Grotto_PylonWalk_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_PylonWalk_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_PylonWalk_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_PylonWalk_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A hollow under a fallen cable.\n"
	.string "The grass stands on end.$"

Grotto_PylonWalk_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The TOGEDEMARU lifts its head. It\n"
	.string "has never seen a person before.$"

Grotto_PylonWalk_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The TOGEDEMARU slipped away\n"
	.string "through the roots. It won't be\l"
	.string "back.$"

