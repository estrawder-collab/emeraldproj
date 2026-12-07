@ Ashen Requiem: Rustline general store.

Rustline_Mart_MapScripts::
	.byte 0

Rustline_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Rustline_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Rustline_Mart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

Rustline_Mart_EventScript_Shopper::
	msgbox Rustline_Mart_Text_Shopper, MSGBOX_NPC
	end

Rustline_Mart_Text_Shopper:
	.string "Burn Heal sells out every week.\n"
	.string "Something in the yards still\l"
	.string "smolders after all these years.$"
