@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_OldRailBridge_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_OldRailBridge_OnTransition
	.byte 0

Grotto_OldRailBridge_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 32
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_OldRailBridge_EventScript_HideMon
	setvar VAR_0x8004, 36
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_OldRailBridge_EventScript_HideItem
	end

Grotto_OldRailBridge_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_OldRailBridge_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_OldRailBridge_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_OLD_RAIL_BRIDGE, 4, 35
	waitstate
	releaseall
	end

Grotto_OldRailBridge_EventScript_Hollow::
	msgbox Grotto_OldRailBridge_Text_Hollow, MSGBOX_SIGN
	end

Grotto_OldRailBridge_EventScript_Item::
	lock
	finditem ITEM_LEAF_STONE
	goto_if_eq VAR_0x8007, FALSE, Grotto_OldRailBridge_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 36
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_OldRailBridge_EventScript_ItemEnd::
	release
	end

Grotto_OldRailBridge_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_FOMANTIS, CRY_MODE_ENCOUNTER
	msgbox Grotto_OldRailBridge_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_FOMANTIS, 18
	setvar VAR_0x8004, 32
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_OldRailBridge_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_OldRailBridge_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_OldRailBridge_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_OldRailBridge_EventScript_MonFled
	goto Grotto_OldRailBridge_EventScript_MonGone
	end

Grotto_OldRailBridge_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_OldRailBridge_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_OldRailBridge_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_OldRailBridge_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A hollow the trains never saw.\n"
	.string "Something pink is asleep in the\l"
	.string "sun.$"

Grotto_OldRailBridge_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The FOMANTIS lifts its head. It\n"
	.string "has never seen a person before.$"

Grotto_OldRailBridge_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The FOMANTIS slipped away through\n"
	.string "the roots. It won't be back.$"

