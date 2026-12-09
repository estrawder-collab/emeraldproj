@ Ashen Requiem: Brineworks mart.

Brineworks_Mart_MapScripts::
	.byte 0

Brineworks_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Brineworks_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Brineworks_Mart_Items:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_FRESH_WATER
	pokemartlistend

Brineworks_Mart_EventScript_Shopper::
	msgbox Brineworks_Mart_Text_Shopper, MSGBOX_NPC
	end

Brineworks_Mart_Text_Shopper:
	.string "FRESH WATER costs more than a\n"
	.string "HYPER POTION here now.\p"
	.string "I bought six. I'm not sorry.$"
