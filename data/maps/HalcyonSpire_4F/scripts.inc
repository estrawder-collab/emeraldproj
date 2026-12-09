@ Ashen Requiem: Halcyon Spire 4F, security (department store 4F layout).

HalcyonSpire_4F_MapScripts::
	.byte 0

HalcyonSpire_4F_EventScript_Kage::
	trainerbattle_single TRAINER_SPIRE_4F_KAGE, HalcyonSpire_4F_Text_KageIntro, HalcyonSpire_4F_Text_KageDefeat
	msgbox HalcyonSpire_4F_Text_KagePost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_4F_EventScript_Sasha::
	trainerbattle_single TRAINER_SPIRE_4F_SASHA, HalcyonSpire_4F_Text_SashaIntro, HalcyonSpire_4F_Text_SashaDefeat
	msgbox HalcyonSpire_4F_Text_SashaPost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_4F_EventScript_Monitors::
	msgbox HalcyonSpire_4F_Text_Monitors, MSGBOX_SIGN
	end

HalcyonSpire_4F_Text_KageIntro:
	.string "Security floor. Intruder\n"
	.string "detected. Engaging.$"

HalcyonSpire_4F_Text_KageDefeat:
	.string "Requesting backup... anyone?$"

HalcyonSpire_4F_Text_KagePost:
	.string "Half the security team is down at\n"
	.string "the loading dock with a fire hose.$"

HalcyonSpire_4F_Text_SashaIntro:
	.string "I've watched you on the cameras\n"
	.string "since the lobby. Bold.$"

HalcyonSpire_4F_Text_SashaDefeat:
	.string "Bold AND strong. Great.$"

HalcyonSpire_4F_Text_SashaPost:
	.string "CALLOWAY is upstairs, outside the\n"
	.string "DIRECTOR's office. He's been\l"
	.string "on the phone all morning.$"

HalcyonSpire_4F_Text_Monitors:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A wall of security monitors.\p"
	.string "One shows the loading dock: a\n"
	.string "HALCYON truck under a mountain of\l"
	.string "foam.\p"
	.string "A small figure in the corner of\n"
	.string "the screen waves at the camera.$"
