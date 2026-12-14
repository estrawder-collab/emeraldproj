@ Ashen Requiem: Gardenshade general store.

Gardenshade_Mart_MapScripts::
	.byte 0

Gardenshade_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Gardenshade_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Gardenshade_Mart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

Gardenshade_Mart_EventScript_Shopper::
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_Mart_EventScript_Shopper_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_Mart_EventScript_Shopper_Seal2  @ requiem2
	msgbox Gardenshade_Mart_Text_Shopper, MSGBOX_NPC
	end

Gardenshade_Mart_Text_Shopper:
	.string "Seed packets? They stopped\n"
	.string "stocking them.\p"
	.string "Nothing planted here comes up\n"
	.string "anymore.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Gardenshade_Mart_EventScript_Shopper_Burn2::
	msgbox Gardenshade_Mart_Text_ShopperBurn2, MSGBOX_NPC
	end

Gardenshade_Mart_EventScript_Shopper_Seal2::
	msgbox Gardenshade_Mart_Text_ShopperSeal2, MSGBOX_NPC
	end

Gardenshade_Mart_Text_ShopperBurn2:
	.string "Still no seed packets. The\n"
	.string "Covenant says plant in ash, and\l"
	.string "wait.$"

Gardenshade_Mart_Text_ShopperSeal2:
	.string "SEED PACKETS! A whole rack! I\n"
	.string "bought one of everything.$"

@ <<< requiem towns 2
