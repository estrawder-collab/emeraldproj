@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_HollowRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_HollowRoad_OnTransition
	.byte 0

Grotto_HollowRoad_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 17
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_HollowRoad_EventScript_HideMon
	setvar VAR_0x8004, 21
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_HollowRoad_EventScript_HideItem
	end

Grotto_HollowRoad_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_HollowRoad_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_HollowRoad_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_HOLLOW_ROAD, 29, 46
	waitstate
	releaseall
	end

Grotto_HollowRoad_EventScript_Hollow::
	msgbox Grotto_HollowRoad_Text_Hollow, MSGBOX_SIGN
	end

Grotto_HollowRoad_EventScript_Item::
	lock
	finditem ITEM_REAPER_CLOTH
	goto_if_eq VAR_0x8007, FALSE, Grotto_HollowRoad_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 21
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_HollowRoad_EventScript_ItemEnd::
	release
	end

Grotto_HollowRoad_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SINISTEA, CRY_MODE_ENCOUNTER
	msgbox Grotto_HollowRoad_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_SINISTEA, 45
	setvar VAR_0x8004, 17
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_HollowRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_HollowRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_HollowRoad_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_HollowRoad_EventScript_MonFled
	goto Grotto_HollowRoad_EventScript_MonGone
	end

Grotto_HollowRoad_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_HollowRoad_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_HollowRoad_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_HollowRoad_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A quiet hollow. Old crockery is\n"
	.string "set out on a flat stone, as if\l"
	.string "for guests.$"

Grotto_HollowRoad_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The SINISTEA lifts its head. It\n"
	.string "has never seen a person before.$"

Grotto_HollowRoad_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The SINISTEA slipped away through\n"
	.string "the roots. It won't be back.$"

