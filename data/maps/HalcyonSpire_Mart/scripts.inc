@ Ashen Requiem: Halcyon Mart (mart layout through the old contest hall door).

HalcyonSpire_Mart_MapScripts::
	.byte 0

HalcyonSpire_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart HalcyonSpire_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
HalcyonSpire_Mart_Items:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_LUXURY_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

HalcyonSpire_Mart_EventScript_Shopper::
	msgbox HalcyonSpire_Mart_Text_Shopper, MSGBOX_NPC
	end

HalcyonSpire_Mart_Text_Shopper:
	.string "MARA's POKéMON are FAIRY types.\n"
	.string "STEEL and POISON moves hurt them.\p"
	.string "And she fights in MISTY TERRAIN.\n"
	.string "No sleeping or burning her team.$"
