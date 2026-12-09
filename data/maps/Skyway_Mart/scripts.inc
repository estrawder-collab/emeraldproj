@ Ashen Requiem: Skyway mart.

Skyway_Mart_MapScripts::
	.byte 0

Skyway_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Skyway_Mart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Skyway_Mart_Items:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_X_SPEED
	pokemartlistend

Skyway_Mart_EventScript_Shopper::
	msgbox Skyway_Mart_Text_Shopper, MSGBOX_NPC
	end

Skyway_Mart_Text_Shopper:
	.string "Against SKYE, bring something that\n"
	.string "hits flyers out of the sky.\p"
	.string "ROCK, ICE, ELECTRIC. And be quick\n"
	.string "about it. Her birds get a TAILWIND.$"
