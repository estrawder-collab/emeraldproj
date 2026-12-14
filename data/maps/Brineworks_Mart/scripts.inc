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
	goto_if_set FLAG_REQUIEM_BURN, Brineworks_Mart_EventScript_Shopper_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Brineworks_Mart_EventScript_Shopper_Seal2  @ requiem2
	msgbox Brineworks_Mart_Text_Shopper, MSGBOX_NPC
	end

Brineworks_Mart_Text_Shopper:
	.string "FRESH WATER costs more than a\n"
	.string "HYPER POTION here now.\p"
	.string "I bought six. I'm not sorry.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Brineworks_Mart_EventScript_Shopper_Burn2::
	msgbox Brineworks_Mart_Text_ShopperBurn2, MSGBOX_NPC
	end

Brineworks_Mart_EventScript_Shopper_Seal2::
	msgbox Brineworks_Mart_Text_ShopperSeal2, MSGBOX_NPC
	end

Brineworks_Mart_Text_ShopperBurn2:
	.string "FRESH WATER's cheap again. I\n"
	.string "still bought six. Habit.$"

Brineworks_Mart_Text_ShopperSeal2:
	.string "Nobody buys bottled water\n"
	.string "anymore. The clerk keeps a\l"
	.string "pyramid of it for decoration.$"

@ <<< requiem towns 2
