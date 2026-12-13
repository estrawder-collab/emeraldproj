@ Ashen Requiem: Catacombs B1F (Mt Pyre 1F layout), under the Old Quarter ossuary.

Catacombs_B1F_MapScripts::
	.byte 0

Catacombs_B1F_EventScript_Mark::
	trainerbattle_single TRAINER_CATACOMB_MARK, Catacombs_B1F_Text_MarkIntro, Catacombs_B1F_Text_MarkDefeat
	msgbox Catacombs_B1F_Text_MarkPost, MSGBOX_AUTOCLOSE
	end

Catacombs_B1F_EventScript_Keeper::
	msgbox Catacombs_B1F_Text_Keeper, MSGBOX_NPC
	end

Catacombs_B1F_EventScript_Mourner::
	msgbox Catacombs_B1F_Text_Mourner, MSGBOX_NPC
	end

Catacombs_B1F_Text_MarkIntro:
	.string "COVENANT: Quiet down here. The\n"
	.string "dead are listening.$"

Catacombs_B1F_Text_MarkDefeat:
	.string "COVENANT: ...They heard that.$"

Catacombs_B1F_Text_MarkPost:
	.string "COVENANT: SISTER MAELIS is on the\n"
	.string "lower level. Take the far stairs.$"

Catacombs_B1F_Text_Keeper:
	.string "I keep the names on the walls.\n"
	.string "Eleven thousand, four hundred\l"
	.string "and six.\p"
	.string "I add one or two every week. The\n"
	.string "sickness from the CORE is slow.$"

Catacombs_B1F_Text_Mourner:
	.string "My sister's name is on this wall.\n"
	.string "HALCYON says she died in the fire.\p"
	.string "She lived across the river. There\n"
	.string "was no fire across the river.$"

@ >>> inquiry (tools/ashen/gen_inquiry.py)
Catacombs_B1F_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, Catacombs_B1F_EventScript_WitnessPlain
	setvar VAR_0x8004, 3
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, Catacombs_B1F_EventScript_WitnessAgain
	msgbox Catacombs_B1F_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox Catacombs_B1F_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenInquirySet
	release
	end

Catacombs_B1F_EventScript_WitnessAgain::
	msgbox Catacombs_B1F_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

Catacombs_B1F_EventScript_WitnessPlain::
	msgbox Catacombs_B1F_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

Catacombs_B1F_Text_WitnessStatement:
	.string "ABEL: The coroner signed four\n"
	.string "hundred and twelve certificates.\l"
	.string "In one night.\p"
	.string "Every one says “fire.” Not one\n"
	.string "says what started it.$"

Catacombs_B1F_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write ABEL's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

Catacombs_B1F_Text_WitnessPlain:
	.string "ABEL: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\n"
	.string "notebook, I'd tell them.$"

@ <<< inquiry
