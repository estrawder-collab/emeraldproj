@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
Grotto_SpireRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grotto_SpireRoad_OnTransition
	.byte 0

Grotto_SpireRoad_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
	setvar VAR_0x8004, 2
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_SpireRoad_EventScript_HideMon
	setvar VAR_0x8004, 6
	special AshenGrottoTest
	call_if_eq VAR_RESULT, TRUE, Grotto_SpireRoad_EventScript_HideItem
	end

Grotto_SpireRoad_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

Grotto_SpireRoad_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

Grotto_SpireRoad_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_SPIRE_ROAD, 16, 40
	waitstate
	releaseall
	end

Grotto_SpireRoad_EventScript_Hollow::
	msgbox Grotto_SpireRoad_Text_Hollow, MSGBOX_SIGN
	end

Grotto_SpireRoad_EventScript_Item::
	lock
	finditem ITEM_BIG_NUGGET
	goto_if_eq VAR_0x8007, FALSE, Grotto_SpireRoad_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
	setvar VAR_0x8004, 6
	special AshenGrottoSet
	setflag FLAG_TEMP_12
Grotto_SpireRoad_EventScript_ItemEnd::
	release
	end

Grotto_SpireRoad_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LARVESTA, CRY_MODE_ENCOUNTER
	msgbox Grotto_SpireRoad_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_LARVESTA, 55
	setvar VAR_0x8004, 2
	special AshenGrottoSet
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Grotto_SpireRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Grotto_SpireRoad_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Grotto_SpireRoad_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Grotto_SpireRoad_EventScript_MonFled
	goto Grotto_SpireRoad_EventScript_MonGone
	end

Grotto_SpireRoad_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox Grotto_SpireRoad_Text_MonFled, MSGBOX_DEFAULT
	release
	end

Grotto_SpireRoad_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

Grotto_SpireRoad_Text_Hollow:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sunlit hollow. Something has\n"
	.string "made a nest of warm ash by the\l"
	.string "pond.$"

Grotto_SpireRoad_Text_Mon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The LARVESTA lifts its head. It\n"
	.string "has never seen a person before.$"

Grotto_SpireRoad_Text_MonFled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The LARVESTA slipped away through\n"
	.string "the roots. It won't be back.$"

