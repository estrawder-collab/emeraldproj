@ Ashen Requiem: Old Quarter mart.

OldQuarter_Mart_MapScripts::
	.byte 0

OldQuarter_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart OldQuarter_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
OldQuarter_Mart_Items:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_DIRE_HIT
	pokemartlistend

OldQuarter_Mart_EventScript_Shopper::
	msgbox OldQuarter_Mart_Text_Shopper, MSGBOX_NPC
	end

OldQuarter_Mart_Text_Shopper:
	.string "COVENANT: Candles, please. Every\n"
	.string "candle you have.\p"
	.string "...Oh, you're not the clerk.$"
