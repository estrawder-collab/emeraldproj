@ Ashen Requiem: THE LAST LANTERN CAFE (tools/ashen/gen_cafe.py).

EventScript_AshenCafe::
	lock
	faceplayer
	msgbox AshenCafe_Text_Hello, MSGBOX_DEFAULT
	call EventScript_AshenRecipesCheck
	special AshenMealStatus
	goto_if_eq VAR_RESULT, 0, AshenCafe_Menu
	msgbox AshenCafe_Text_StillFull, MSGBOX_DEFAULT
AshenCafe_Menu::
	showmoneybox 19, 0
	message AshenCafe_Text_What
	waitmessage
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 6
	special AshenBitCount
	copyvar VAR_0x8009, VAR_RESULT
	dynmultipush AshenCafe_Text_Item1, 1
	dynmultipush AshenCafe_Text_Item2, 2
	dynmultipush AshenCafe_Text_Item3, 3
	dynmultipush AshenCafe_Text_Item4, 4
	goto_if_lt VAR_0x8009, 2, AshenCafe_Skip5
	dynmultipush AshenCafe_Text_Item5, 5
AshenCafe_Skip5:
	goto_if_lt VAR_0x8009, 4, AshenCafe_Skip6
	dynmultipush AshenCafe_Text_Item6, 6
AshenCafe_Skip6:
	goto_if_lt VAR_0x8009, 6, AshenCafe_Skip7
	dynmultipush AshenCafe_Text_Item7, 7
AshenCafe_Skip7:
	dynmultipush AshenCafe_Text_NoThanks, 0
	dynmultistack 0, 0, FALSE, 5, FALSE, 1, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenCafe_Bye
	goto_if_eq VAR_RESULT, 1, AshenCafe_Buy1
	goto_if_eq VAR_RESULT, 2, AshenCafe_Buy2
	goto_if_eq VAR_RESULT, 3, AshenCafe_Buy3
	goto_if_eq VAR_RESULT, 4, AshenCafe_Buy4
	goto_if_eq VAR_RESULT, 5, AshenCafe_Buy5
	goto_if_eq VAR_RESULT, 6, AshenCafe_Buy6
	goto_if_eq VAR_RESULT, 7, AshenCafe_Buy7
AshenCafe_Bye::
	hidemoneybox
	msgbox AshenCafe_Text_Bye, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy1::
	checkmoney 1200
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 1200
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 1
	special AshenMealEat
	msgbox AshenCafe_Text_Ate1, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy2::
	checkmoney 3000
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 3000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 2
	special AshenMealEat
	msgbox AshenCafe_Text_Ate2, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy3::
	checkmoney 800
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 800
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 3
	special AshenMealEat
	msgbox AshenCafe_Text_Ate3, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy4::
	checkmoney 1500
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 1500
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 4
	special AshenMealEat
	msgbox AshenCafe_Text_Ate4, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy5::
	checkmoney 1000
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 1000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 5
	special AshenMealEat
	msgbox AshenCafe_Text_Ate5, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy6::
	checkmoney 1500
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 1500
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 6
	special AshenMealEat
	msgbox AshenCafe_Text_Ate6, MSGBOX_DEFAULT
	release
	end

AshenCafe_Buy7::
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, AshenCafe_NoMoney
	removemoney 2000
	updatemoneybox
	playse SE_SHOP
	waitse
	hidemoneybox
	setvar VAR_0x8004, 7
	special AshenMealEat
	msgbox AshenCafe_Text_Ate7, MSGBOX_DEFAULT
	release
	end

AshenCafe_NoMoney::
	hidemoneybox
	msgbox AshenCafe_Text_NoMoney, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMealWoreOff::
	lockall
	msgbox AshenCafe_Text_WoreOff, MSGBOX_DEFAULT
	releaseall
	end

AshenCafe_Text_Item1:
	.string "EMBER STEW ¥1200$"

AshenCafe_Text_Item2:
	.string "HONEY CAKE ¥3000$"

AshenCafe_Text_Item3:
	.string "PEPPER BROTH ¥800$"

AshenCafe_Text_Item4:
	.string "GLASS CRUMBLE ¥1500$"

AshenCafe_Text_Item5:
	.string "CINDER TEA ¥1000$"

AshenCafe_Text_Item6:
	.string "SALT PIE ¥1500$"

AshenCafe_Text_Item7:
	.string "HEARTH BREAD ¥2000$"

AshenCafe_Text_NoThanks:
	.string "No thanks$"

AshenCafe_Text_Hello:
	.string "MARGO: THE LAST LANTERN! Hot food\n"
	.string "for people who still go out\l"
	.string "there. Everything on the board\l"
	.string "does you a bit of good.$"

AshenCafe_Text_StillFull:
	.string "MARGO: Still working off my\n"
	.string "{STR_VAR_1}, I see. {STR_VAR_2}\l"
	.string "steps left in you. Order another\l"
	.string "and it takes over.$"

AshenCafe_Text_What:
	.string "MARGO: What'll it be?$"

AshenCafe_Text_Bye:
	.string "MARGO: Come back hungry.$"

AshenCafe_Text_NoMoney:
	.string "MARGO: That's not enough, love.\n"
	.string "I'd give it away, but the PRESS\l"
	.string "already eats on credit.$"

AshenCafe_Text_Ate1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} ate the EMBER STEW. Warm\n"
	.string "all the way down.\p"
	.string "MARGO: Your POKéMON will learn\n"
	.string "quicker on that. For the next 600\l"
	.string "steps or so.$"

AshenCafe_Text_Ate2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} ate the LUCKY HONEY\n"
	.string "CAKE.\p"
	.string "MARGO: My nan swore by it.\n"
	.string "Odd-coloured POKéMON turn up more\l"
	.string "for the next 300 steps. Don't ask\l"
	.string "me how.$"

AshenCafe_Text_Ate3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} drank the PEPPER BROTH.\n"
	.string "The smell clings.\p"
	.string "MARGO: Wild POKéMON can smell it\n"
	.string "a mile off. Expect company, for\l"
	.string "400 steps.$"

AshenCafe_Text_Ate4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} ate the GLASS CRUMBLE.\n"
	.string "Crunchy.\p"
	.string "MARGO: Steady hands after that.\n"
	.string "Your BALLS catch better for 400\l"
	.string "steps.$"

AshenCafe_Text_Ate5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} drank the CINDER TEA.\n"
	.string "Smoky, with honey.\p"
	.string "MARGO: Mum's recipe. Trainers you\n"
	.string "beat will cough up half again,\l"
	.string "for 500 steps.$"

AshenCafe_Text_Ate6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} ate the SALT PIE. It\n"
	.string "sits like a brick.\p"
	.string "MARGO: The dockers trained on it.\n"
	.string "Your POKéMON grow twice as strong\l"
	.string "from battles for 500 steps.$"

AshenCafe_Text_Ate7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} ate the HEARTH BREAD,\n"
	.string "still warm.\p"
	.string "MARGO: Wild POKéMON come out for\n"
	.string "the smell, the odd ones too. Rare\l"
	.string "abilities turn up for 400 steps.$"

AshenCafe_Text_WoreOff:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The meal from THE LAST LANTERN\n"
	.string "has worn off.$"

