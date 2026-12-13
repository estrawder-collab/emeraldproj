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

@ >>> inquiry (tools/ashen/gen_inquiry.py)
PurificationTower_1F_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, PurificationTower_1F_EventScript_WitnessPlain
	setvar VAR_0x8004, 1
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, PurificationTower_1F_EventScript_WitnessAgain
	msgbox PurificationTower_1F_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox PurificationTower_1F_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenInquirySet
	release
	end

PurificationTower_1F_EventScript_WitnessAgain::
	msgbox PurificationTower_1F_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

PurificationTower_1F_EventScript_WitnessPlain::
	msgbox PurificationTower_1F_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

PurificationTower_1F_Text_WitnessStatement:
	.string "HUGH: The intake gauges here read\n"
	.string "the CORE's coolant line. At 02:51\l"
	.string "the pressure dropped off a cliff.\p"
	.string "We logged it, rang it in. HALCYON\n"
	.string "came for the logbook the next\l"
	.string "morning. I never saw it again.$"

PurificationTower_1F_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write HUGH's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

PurificationTower_1F_Text_WitnessPlain:
	.string "HUGH: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\n"
	.string "notebook, I'd tell them.$"

@ <<< inquiry
