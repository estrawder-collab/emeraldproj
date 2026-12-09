@ Ashen Requiem: Catacombs B2F (Mt Pyre 2F layout). Sister Maelis shows the Core control log: Aurel Thane turned
@ the Director's key. Story 24 -> 25.

Catacombs_B2F_MapScripts::
	.byte 0

Catacombs_B2F_EventScript_Zander::
	trainerbattle_single TRAINER_CATACOMB_ZANDER, Catacombs_B2F_Text_ZanderIntro, Catacombs_B2F_Text_ZanderDefeat
	msgbox Catacombs_B2F_Text_ZanderPost, MSGBOX_AUTOCLOSE
	end

Catacombs_B2F_EventScript_Leah::
	trainerbattle_single TRAINER_CATACOMB_LEAH, Catacombs_B2F_Text_LeahIntro, Catacombs_B2F_Text_LeahDefeat
	msgbox Catacombs_B2F_Text_LeahPost, MSGBOX_AUTOCLOSE
	end

Catacombs_B2F_EventScript_Corin::
	msgbox Catacombs_B2F_Text_CorinWaits, MSGBOX_NPC
	end

Catacombs_B2F_EventScript_Maelis::
	lockall
	applymovement LOCALID_CATACOMB_MAELIS, Common_Movement_FacePlayer
	waitmovement 0
	special BufferPlayerSurname
	msgbox Catacombs_B2F_Text_MaelisWelcome, MSGBOX_DEFAULT
	msgbox Catacombs_B2F_Text_ControlLog, MSGBOX_DEFAULT
	msgbox Catacombs_B2F_Text_MaelisExplains, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Catacombs_B2F_EventScript_SaidYes
	msgbox Catacombs_B2F_Text_SaidNo, MSGBOX_DEFAULT
	goto Catacombs_B2F_EventScript_CorinSpeaks
	end

Catacombs_B2F_EventScript_SaidYes::
	msgbox Catacombs_B2F_Text_SaidYes, MSGBOX_DEFAULT
	goto Catacombs_B2F_EventScript_CorinSpeaks
	end

Catacombs_B2F_EventScript_CorinSpeaks::
	closemessage
	applymovement LOCALID_CATACOMB_CORIN, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Catacombs_B2F_Text_CorinQuiet, MSGBOX_DEFAULT
	closemessage
	msgbox Catacombs_B2F_Text_MaelisLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CATACOMB_MAELIS
	removeobject LOCALID_CATACOMB_CORIN
	setflag FLAG_HIDE_CATACOMB_MAELIS
	setflag FLAG_HIDE_CATACOMB_CORIN
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 25
	releaseall
	end

Catacombs_B2F_Text_ZanderIntro:
	.string "COVENANT: You walk among the\n"
	.string "faithful. Prove you belong!$"

Catacombs_B2F_Text_ZanderDefeat:
	.string "COVENANT: You belong.$"

Catacombs_B2F_Text_ZanderPost:
	.string "COVENANT: I was a HALCYON guard.\n"
	.string "Then I saw what they guard.$"

Catacombs_B2F_Text_LeahIntro:
	.string "COVENANT: Every flame down here is\n"
	.string "a prayer. Let me pray at you!$"

Catacombs_B2F_Text_LeahDefeat:
	.string "COVENANT: Amen, I suppose.$"

Catacombs_B2F_Text_LeahPost:
	.string "COVENANT: SISTER MAELIS doesn't\n"
	.string "want to hurt anyone. She wants it\l"
	.string "to stop hurting.$"

Catacombs_B2F_Text_CorinWaits:
	.string "CORIN: ...She's waiting for you.\n"
	.string "Talk to her, not me.$"

Catacombs_B2F_Text_MaelisWelcome:
	.string "SISTER MAELIS: Child of {STR_VAR_1}.\n"
	.string "Welcome to the bottom of the city.\p"
	.string "VESPER showed you the night. Now\n"
	.string "I'll show you the hand.\p"
	.string "One of ours pulled this from the\n"
	.string "control room the morning after.\l"
	.string "Before HALCYON's cleaners came.$"

Catacombs_B2F_Text_ControlLog:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A scorched page from the CORE\n"
	.string "control log:\p"
	.string "03:12 SAFETY OVERRIDE ENGAGED.\n"
	.string "DIRECTOR'S KEY: A. THANE.\p"
	.string "03:14 MANUAL VENT ATTEMPT, PIT 2.\n"
	.string "ENGINEER {STR_VAR_1}.\p"
	.string "03:17 CONTAINMENT LOST.$"

Catacombs_B2F_Text_MaelisExplains:
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}SISTER MAELIS: AUREL THANE.\n"
	.string "HALCYON's own director.\p"
	.string "He wanted his output numbers for\n"
	.string "the investors. He turned the key.\p"
	.string "Then he bought the ruins cheap\n"
	.string "and called himself our savior.\p"
	.string "And he put your parent's name on\n"
	.string "the report. “Human error.”\p"
	.string "This city is built on that lie.\n"
	.string "Every brick of it.\p"
	.string "When the LEAGUE crowns its next\n"
	.string "champion, the COVENANT will open\l"
	.string "the CORE and let the fire finish.\p"
	.string "A clean beginning. Will you help\n"
	.string "us, when the time comes?$"

Catacombs_B2F_Text_SaidYes:
	.string "SISTER MAELIS: Don't answer so\n"
	.string "fast, child. Hold that thought\l"
	.string "until the very end.\p"
	.string "You'll know when it's time.$"

Catacombs_B2F_Text_SaidNo:
	.string "SISTER MAELIS: Then we'll meet at\n"
	.string "the end, on opposite sides.\p"
	.string "I hope you change your mind.\n"
	.string "I'd rather not burn you too.$"

Catacombs_B2F_Text_CorinQuiet:
	.string "CORIN: ...You saw it. THANE did\n"
	.string "this. And everybody thanks him.\p"
	.string "...\p"
	.string "The fire part, though. Burning\n"
	.string "everyone else with him...\p"
	.string "Don't tell her I said that.$"

Catacombs_B2F_Text_MaelisLeaves:
	.string "SISTER MAELIS: Keep that page.\n"
	.string "Give it to the LANTERN PRESS.\l"
	.string "Let the whole city read it.\p"
	.string "FATHER OSRIC will want to battle\n"
	.string "you now. He's known for years,\l"
	.string "you see.\p"
	.string "Come, CORIN.$"
