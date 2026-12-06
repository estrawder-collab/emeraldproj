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
	msgbox SaltgateDocks_Mart_Text_Shopper, MSGBOX_NPC
	end

SaltgateDocks_Mart_Text_Shopper:
	.string "Potions went up again.\n"
	.string "Everything goes up but the city.$"
