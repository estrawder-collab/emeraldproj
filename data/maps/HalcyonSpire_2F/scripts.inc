@ Ashen Requiem: Halcyon Spire 2F, public relations (department store 2F layout).

HalcyonSpire_2F_MapScripts::
	.byte 0

HalcyonSpire_2F_EventScript_Lena::
	trainerbattle_single TRAINER_SPIRE_2F_LENA, HalcyonSpire_2F_Text_LenaIntro, HalcyonSpire_2F_Text_LenaDefeat
	msgbox HalcyonSpire_2F_Text_LenaPost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_2F_EventScript_Orson::
	trainerbattle_single TRAINER_SPIRE_2F_ORSON, HalcyonSpire_2F_Text_OrsonIntro, HalcyonSpire_2F_Text_OrsonDefeat
	msgbox HalcyonSpire_2F_Text_OrsonPost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_2F_EventScript_Intern::
	msgbox HalcyonSpire_2F_Text_Intern, MSGBOX_NPC
	end

HalcyonSpire_2F_Text_LenaIntro:
	.string "Public Relations! You're not on\n"
	.string "the schedule.\p"
	.string "...You're not on any schedule.\n"
	.string "You're on the obituary list!$"

HalcyonSpire_2F_Text_LenaDefeat:
	.string "This is a PR disaster.$"

HalcyonSpire_2F_Text_LenaPost:
	.string "I wrote your death notice myself.\n"
	.string "It was very moving.$"

HalcyonSpire_2F_Text_OrsonIntro:
	.string "I approve every word HALCYON says\n"
	.string "in public. I don't approve you.$"

HalcyonSpire_2F_Text_OrsonDefeat:
	.string "Off the record: ouch.$"

HalcyonSpire_2F_Text_OrsonPost:
	.string "We spent more on the museum than\n"
	.string "on the KILN clinic. Ten times more.$"

HalcyonSpire_2F_Text_Intern:
	.string "I'm just an intern! I make the\n"
	.string "posters! Please don't hurt me!\p"
	.string "...The archives are on 3F. I\n"
	.string "didn't tell you that.$"
