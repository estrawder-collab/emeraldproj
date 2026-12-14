@ Ashen Requiem: treasure maps (tools/ashen/gen_treasure.py)
EventScript_AshenTreasureCheckAll::
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTreasureRet
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenTreasureRet
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenTreasureRet
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenTreasureRet
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenTreasureRet
	setvar VAR_0x8004, 14
	special AshenBitSet
	msgbox EventScript_AshenTreasure_Text_All, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	giveitem ITEM_COMET_SHARD
EventScript_AshenTreasureRet::
	return

EventScript_AshenTreasure_Text_All:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}That was the fourth cache. Under\n"
	.string "the oilcloth, a note in the same\l"
	.string "hand as the map:\p"
	.string "“If you found all four, you\n"
	.string "earned the rest. Spend it on\l"
	.string "something that grows. - R.”$"

