@ Ashen Requiem: THE LOST RECIPES (tools/ashen/gen_recipes.py). VAR_ASHEN_RECIPES: paid 0-5, found 8-13, done 14, started 15.

EventScript_AshenRecipesCheck::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesRet
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesPay
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox AshenRecipes_TextIntro, MSGBOX_DEFAULT
EventScript_AshenRecipesPay::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip0
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip0
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 0
	special AshenBitSet
	msgbox AshenRecipes_TextGot0, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip0::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip1
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip1
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 1
	special AshenBitSet
	msgbox AshenRecipes_TextGot1, MSGBOX_DEFAULT
	giveitem ITEM_BIG_MUSHROOM
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip1::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip2
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip2
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 2
	special AshenBitSet
	msgbox AshenRecipes_TextGot2, MSGBOX_DEFAULT
	giveitem ITEM_PP_UP
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip2::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip3
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip3
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 3
	special AshenBitSet
	msgbox AshenRecipes_TextGot3, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip3::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip4
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip4
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 4
	special AshenBitSet
	msgbox AshenRecipes_TextGot4, MSGBOX_DEFAULT
	giveitem ITEM_BIG_MUSHROOM
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip4::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenRecipesSkip5
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenRecipesSkip5
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 5
	special AshenBitSet
	msgbox AshenRecipes_TextGot5, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	call EventScript_AshenRecipesDish
EventScript_AshenRecipesSkip5::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 0
	special AshenBitTest
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_ne VAR_RESULT, 6, EventScript_AshenRecipesRet
	msgbox AshenRecipes_TextAll, MSGBOX_DEFAULT
	givemon SPECIES_MUNCHLAX, 25, ITEM_LEFTOVERS
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_AshenRecipesNoRoom
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 14
	special AshenBitSet
	playfanfare MUS_OBTAIN_ITEM
	message AshenRecipes_TextGotMunchlax
	waitmessage
	waitfanfare
	msgbox AshenRecipes_TextAfterAll, MSGBOX_DEFAULT
EventScript_AshenRecipesRet::
	return

EventScript_AshenRecipesNoRoom::
	msgbox AshenRecipes_TextNoRoom, MSGBOX_DEFAULT
	return

EventScript_AshenRecipesDish::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 2, EventScript_AshenRecipesDish2
	goto_if_eq VAR_RESULT, 4, EventScript_AshenRecipesDish4
	goto_if_eq VAR_RESULT, 6, EventScript_AshenRecipesDish6
	return
EventScript_AshenRecipesDish2::
	playse SE_SUCCESS
	msgbox AshenRecipes_TextDish2, MSGBOX_DEFAULT
	return
EventScript_AshenRecipesDish4::
	playse SE_SUCCESS
	msgbox AshenRecipes_TextDish4, MSGBOX_DEFAULT
	return
EventScript_AshenRecipesDish6::
	playse SE_SUCCESS
	msgbox AshenRecipes_TextDish6, MSGBOX_DEFAULT
	return

AshenRecipes_TextIntro:
	.string "MARGO: Before you order... you go\n"
	.string "out on the roads more than anyone\l"
	.string "who eats here.\p"
	.string "MARGO: My mum ran the first\n"
	.string "LANTERN, before the ASHFALL. Her\l"
	.string "recipe box went out that night in\l"
	.string "a PRESS courier's satchel, with\l"
	.string "everything else they could carry.\p"
	.string "MARGO: The courier never made it.\n"
	.string "If you find her cards out there,\l"
	.string "bring them to me. Every two I get\l"
	.string "back, there's a new dish on the\l"
	.string "board.$"

AshenRecipes_TextGot0:
	.string "MARGO: That's her writing. SMOKED\n"
	.string "TEA LEAVES. Found it on WITHERED\l"
	.string "WALK?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextGot1:
	.string "MARGO: That's her writing. CINDER\n"
	.string "TEA. Found it on the GLASSFIELDS?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextGot2:
	.string "MARGO: That's her writing. SEA\n"
	.string "SALT CRUST. Found it on the OLD\l"
	.string "HIGHWAY?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextGot3:
	.string "MARGO: That's her writing. SALT\n"
	.string "PIE. Found it on FLOODGATE ROAD?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextGot4:
	.string "MARGO: That's her writing. HEARTH\n"
	.string "STARTER. Found it on HOLLOW WOOD?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextGot5:
	.string "MARGO: That's her writing. HEARTH\n"
	.string "BREAD. Found it on PYLON WALK?\p"
	.string "MARGO: I've not seen this card in\n"
	.string "eight years. Here, for your\l"
	.string "trouble.$"

AshenRecipes_TextDish2:
	.string "MARGO: That's both halves of it.\n"
	.string "I can make her CINDER TEA again!\l"
	.string "Trainers will pay you half again\l"
	.string "for a beating.\p"
	.string "MARGO: It's on the board from now\n"
	.string "on.$"

AshenRecipes_TextDish4:
	.string "MARGO: That's both halves of it.\n"
	.string "I can make her SALT PIE again!\l"
	.string "Your POKéMON train twice as hard\l"
	.string "on it.\p"
	.string "MARGO: It's on the board from now\n"
	.string "on.$"

AshenRecipes_TextDish6:
	.string "MARGO: That's both halves of it.\n"
	.string "I can make her HEARTH BREAD\l"
	.string "again! Wild POKéMON with rare\l"
	.string "abilities come out for the smell.\p"
	.string "MARGO: It's on the board from now\n"
	.string "on.$"

AshenRecipes_TextAll:
	.string "MARGO: That's the whole box.\n"
	.string "Every card she wrote.\p"
	.string "MARGO: The old LANTERN kept a\n"
	.string "MUNCHLAX in the kitchen to finish\l"
	.string "the scraps. This is her\l"
	.string "great-grandson. He eats more than\l"
	.string "you do. Take him.$"

AshenRecipes_TextGotMunchlax:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The LANTERN's MUNCHLAX joined\n"
	.string "you!$"

AshenRecipes_TextAfterAll:
	.string "MARGO: Mum would have liked you.\n"
	.string "She liked anyone who came back.$"

AshenRecipes_TextNoRoom:
	.string "MARGO: Your team's full up. Make\n"
	.string "room and I'll hand him over.$"

