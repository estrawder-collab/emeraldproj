@ Ashen Requiem: Purification Tower 2F (Devon Corp 2F layout). Filter hall; two Covenant guards.

PurificationTower_2F_MapScripts::
	.byte 0

PurificationTower_2F_EventScript_Grunt2::
	trainerbattle_single TRAINER_TOWER_COVENANT_2, PurificationTower_2F_Text_Grunt2Intro, PurificationTower_2F_Text_Grunt2Defeat
	msgbox PurificationTower_2F_Text_Grunt2Post, MSGBOX_AUTOCLOSE
	end

PurificationTower_2F_EventScript_Grunt3::
	trainerbattle_single TRAINER_TOWER_COVENANT_3, PurificationTower_2F_Text_Grunt3Intro, PurificationTower_2F_Text_Grunt3Defeat
	msgbox PurificationTower_2F_Text_Grunt3Post, MSGBOX_AUTOCLOSE
	end

PurificationTower_2F_EventScript_Tech::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 22, PurificationTower_2F_EventScript_TechAfter
	msgbox PurificationTower_2F_Text_Tech, MSGBOX_DEFAULT
	release
	end

PurificationTower_2F_EventScript_TechAfter::
	msgbox PurificationTower_2F_Text_TechAfter, MSGBOX_DEFAULT
	release
	end

PurificationTower_2F_Text_Grunt2Intro:
	.string "COVENANT: SISTER MAELIS said a\n"
	.string "child might come. How sweet.$"

PurificationTower_2F_Text_Grunt2Defeat:
	.string "COVENANT: Sweet, and stubborn.$"

PurificationTower_2F_Text_Grunt2Post:
	.string "COVENANT: Go on up. The boy is\n"
	.string "waiting. He wanted you to see.$"

PurificationTower_2F_Text_Grunt3Intro:
	.string "COVENANT: HALCYON poisoned this\n"
	.string "city first. We're only honest\l"
	.string "about it!$"

PurificationTower_2F_Text_Grunt3Defeat:
	.string "COVENANT: Honesty hurts.$"

PurificationTower_2F_Text_Grunt3Post:
	.string "COVENANT: When the people stop\n"
	.string "trusting HALCYON's water, they'll\l"
	.string "stop trusting HALCYON.$"

PurificationTower_2F_Text_Tech:
	.string "They tied me to a chair! Then\n"
	.string "forgot to tie the knot. Amateurs.\p"
	.string "The main tank intake is upstairs.\n"
	.string "Please, stop them!$"

PurificationTower_2F_Text_TechAfter:
	.string "I read the filter logs while you\n"
	.string "were upstairs.\p"
	.string "The filters were catching CORE\n"
	.string "dust long before tonight. For\l"
	.string "years. HALCYON knew.$"
