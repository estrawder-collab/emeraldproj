@ Ashen Requiem: Purification Tower 1F (Devon Corp 1F layout).

PurificationTower_1F_MapScripts::
	.byte 0

PurificationTower_1F_EventScript_Receptionist::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 22, PurificationTower_1F_EventScript_ReceptionistAfter
	msgbox PurificationTower_1F_Text_Receptionist, MSGBOX_DEFAULT
	release
	end

PurificationTower_1F_EventScript_ReceptionistAfter::
	msgbox PurificationTower_1F_Text_ReceptionistAfter, MSGBOX_DEFAULT
	release
	end

PurificationTower_1F_EventScript_Grunt::
	trainerbattle_single TRAINER_TOWER_COVENANT_1, PurificationTower_1F_Text_GruntIntro, PurificationTower_1F_Text_GruntDefeat
	msgbox PurificationTower_1F_Text_GruntPost, MSGBOX_AUTOCLOSE
	end

PurificationTower_1F_EventScript_Display::
	msgbox PurificationTower_1F_Text_Display, MSGBOX_SIGN
	end

PurificationTower_1F_Text_Receptionist:
	.string "They just walked in! Grey robes,\n"
	.string "ember masks! I hit the alarm and\l"
	.string "nothing happened!\p"
	.string "They went upstairs, toward the\n"
	.string "main tank!$"

PurificationTower_1F_Text_ReceptionistAfter:
	.string "HALCYON says the tank will be\n"
	.string "flushed in three days.\p"
	.string "They also said to tell anyone who\n"
	.string "asks that the gangs did it. I'm...\l"
	.string "not going to say that.$"

PurificationTower_1F_Text_GruntIntro:
	.string "COVENANT: The tower is ours\n"
	.string "tonight. Turn back, child.$"

PurificationTower_1F_Text_GruntDefeat:
	.string "COVENANT: The ember still burns.$"

PurificationTower_1F_Text_GruntPost:
	.string "COVENANT: You can't stop what's\n"
	.string "already poured.$"

PurificationTower_1F_Text_Display:
	.string "HALCYON PURIFICATION SYSTEMS\n"
	.string "“Every drop, accounted for.”$"
