@ Ashen Requiem: Saltgate's general store.

SaltgateDocks_Mart_MapScripts::
	.byte 0

SaltgateDocks_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart SaltgateDocks_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
SaltgateDocks_Mart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	pokemartlistend

SaltgateDocks_Mart_EventScript_Shopper::
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_Mart_EventScript_Shopper_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_Mart_EventScript_Shopper_Seal2  @ requiem2
	msgbox SaltgateDocks_Mart_Text_Shopper, MSGBOX_NPC
	end

SaltgateDocks_Mart_Text_Shopper:
	.string "Potions went up again.\n"
	.string "Everything goes up but the city.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

SaltgateDocks_Mart_EventScript_Shopper_Burn2::
	msgbox SaltgateDocks_Mart_Text_ShopperBurn2, MSGBOX_NPC
	end

SaltgateDocks_Mart_EventScript_Shopper_Seal2::
	msgbox SaltgateDocks_Mart_Text_ShopperSeal2, MSGBOX_NPC
	end

SaltgateDocks_Mart_Text_ShopperBurn2:
	.string "Prices came down when HALCYON's\n"
	.string "ships stopped. Funny how that\l"
	.string "works.$"

SaltgateDocks_Mart_Text_ShopperSeal2:
	.string "Potions went DOWN this week. I\n"
	.string "checked the tag twice.$"

@ <<< requiem towns 2
