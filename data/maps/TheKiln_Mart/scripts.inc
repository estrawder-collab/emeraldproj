@ Ashen Requiem: The Kiln company store.

TheKiln_Mart_MapScripts::
	.byte 0

TheKiln_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart TheKiln_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
TheKiln_Mart_Items:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POKE_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_X_DEFEND
	pokemartlistend

TheKiln_Mart_EventScript_Shopper::
	msgbox TheKiln_Mart_Text_Shopper, MSGBOX_NPC
	end

TheKiln_Mart_Text_Shopper:
	.string "BURN HEAL used to be cheap here.\n"
	.string "Every crew bought it by the box.\p"
	.string "HALCYON bought the store. Now the\n"
	.string "price doubles every month.$"
