@ Ashen Requiem: Lanternrow market stall.

Lanternrow_Mart_MapScripts::
	.byte 0

Lanternrow_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Lanternrow_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Lanternrow_Mart_Items:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_X_SP_DEF
	.2byte ITEM_DIRE_HIT
	.2byte ITEM_LINKING_CORD
	.2byte ITEM_METAL_COAT
	.2byte ITEM_KINGS_ROCK
	.2byte ITEM_DRAGON_SCALE
	.2byte ITEM_UPGRADE
	.2byte ITEM_DUBIOUS_DISC
	.2byte ITEM_PROTECTOR
	.2byte ITEM_ELECTIRIZER
	.2byte ITEM_MAGMARIZER
	.2byte ITEM_REAPER_CLOTH
	.2byte ITEM_PRISM_SCALE
	.2byte ITEM_DEEP_SEA_TOOTH
	.2byte ITEM_DEEP_SEA_SCALE
	.2byte ITEM_SACHET
	.2byte ITEM_WHIPPED_DREAM
	pokemartlistend

Lanternrow_Mart_EventScript_Shopper::
	msgbox Lanternrow_Mart_Text_Shopper, MSGBOX_NPC
	end

Lanternrow_Mart_Text_Shopper:
	.string "This stall sells ULTRA BALLS!\n"
	.string "Don't ask where they come from.\p"
	.string "LINKING CORDS too. Clip one on and\n"
	.string "a POKéMON that only evolves by\l"
	.string "trading evolves right away.\p"
	.string "The odd trinkets, METAL COAT and\n"
	.string "such, work if you just use them.$"
