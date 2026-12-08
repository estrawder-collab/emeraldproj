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
	msgbox Gardenshade_Mart_Text_Shopper, MSGBOX_NPC
	end

Gardenshade_Mart_Text_Shopper:
	.string "Seed packets? They stopped\n"
	.string "stocking them.\p"
	.string "Nothing planted here comes up\n"
	.string "anymore.$"
