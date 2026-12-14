@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_FloodgateRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_FloodgateRoad_OnTransition
	.byte 0

Grotto_FloodgateRoad_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 16
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_FloodgateRoad_EventScript_HideMon
	setvar VAR_0x8004, 20
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_FloodgateRoad_EventScript_HideItem
	end

Grotto_FloodgateRoad_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_FloodgateRoad_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_FloodgateRoad_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_FLOODGATE_ROAD, 50, 4
	waitstate
	releaseall
	end

Grotto_FloodgateRoad_EventScript_Hollow::
	msgbox Grotto_FloodgateRoad_Text_Hollow, MSGBOX_SIGN
	end

Grotto_FloodgateRoad_EventScript_Item::
	lock
	finditem ITEM_DAMP_ROCK
	goto_if_eq VAR_0x8007, FALSE, Grotto_FloodgateRoad_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 20
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_FloodgateRoad_EventScript_ItemEnd::
	release
	end

Grotto_FloodgateRoad_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_GOOMY, CRY_MODE_ENCOUNTER
	msgbox Grotto_FloodgateRoad_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_GOOMY, 40
	setvar VAR_0x8004, 16
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_FloodgateRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_FloodgateRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_FloodgateRoad_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_FloodgateRoad_EventScript_MonFled
	goto Grotto_FloodgateRoad_EventScript_MonGone
	end

Grotto_FloodgateRoad_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_FloodgateRoad_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_FloodgateRoad_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_FloodgateRoad_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A dripping hollow. The canal\n"
	.string "seeps in here and the moss is a\l"
	.string "hand deep.$"

Grotto_FloodgateRoad_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The GOOMY lifts its head. It has\n"
	.string "never seen a person before.$"

Grotto_FloodgateRoad_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The GOOMY slipped away through\n"
	.string "the roots. It won't be back.$"

