@ Ashen Requiem: Gym 6, Juno and Tal (Electric, double battle). Rustboro gym layout; Electric Terrain from the
@ twins' Starting Status. Story 22: battle (after the tower). Badge -> story 23.

Brineworks_Gym_MapScripts::
	.byte 0

Brineworks_Gym_EventScript_Twins::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 22, Brineworks_Gym_EventScript_TwinsNotYet
	goto_if_set FLAG_DEFEATED_BRINEWORKS_GYM, Brineworks_Gym_EventScript_TwinsAfter
	trainerbattle_double TRAINER_JUNO_AND_TAL_1, Brineworks_Gym_Text_TwinsIntro, Brineworks_Gym_Text_TwinsDefeat, Brineworks_Gym_Text_TwinsNeedTwo, Brineworks_Gym_EventScript_TwinsDefeated, NO_MUSIC
	goto Brineworks_Gym_EventScript_TwinsAfter
	end

Brineworks_Gym_EventScript_TwinsNotYet::
	msgbox Brineworks_Gym_Text_TwinsNotYet, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_TwinsAfter::
	goto_if_unset FLAG_RECEIVED_TM_SHOCK_WAVE, Brineworks_Gym_EventScript_GiveShockWave
	msgbox Brineworks_Gym_Text_TwinsPostBattle, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_TwinsDefeated::
	setvar VAR_0x8004, 6
	special AshenShowBadgePopup
	message Brineworks_Gym_Text_ReceivedCurrentBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox Brineworks_Gym_Text_CurrentBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_BRINE_GYM_JOSH
	settrainerflag TRAINER_BRINE_GYM_MARC
	settrainerflag TRAINER_BRINE_GYM_TOMMY
	setflag FLAG_DEFEATED_BRINEWORKS_GYM
	setflag FLAG_BADGE06_GET
	setvar VAR_ASHEN_STORY, 23
	goto Brineworks_Gym_EventScript_GiveShockWave
	end

Brineworks_Gym_EventScript_GiveShockWave::
	giveitem ITEM_TM_SHOCK_WAVE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_SHOCK_WAVE
	msgbox Brineworks_Gym_Text_ExplainShockWave, MSGBOX_DEFAULT
	msgbox Brineworks_Gym_Text_TwinsPostBattle, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_Josh::
	trainerbattle_single TRAINER_BRINE_GYM_JOSH, Brineworks_Gym_Text_JoshIntro, Brineworks_Gym_Text_JoshDefeat
	msgbox Brineworks_Gym_Text_JoshPost, MSGBOX_AUTOCLOSE
	end

Brineworks_Gym_EventScript_Tommy::
	trainerbattle_single TRAINER_BRINE_GYM_TOMMY, Brineworks_Gym_Text_TommyIntro, Brineworks_Gym_Text_TommyDefeat
	msgbox Brineworks_Gym_Text_TommyPost, MSGBOX_AUTOCLOSE
	end

Brineworks_Gym_EventScript_Marc::
	trainerbattle_single TRAINER_BRINE_GYM_MARC, Brineworks_Gym_Text_MarcIntro, Brineworks_Gym_Text_MarcDefeat
	msgbox Brineworks_Gym_Text_MarcPost, MSGBOX_AUTOCLOSE
	end

Brineworks_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_BRINEWORKS_GYM, Brineworks_Gym_EventScript_GuideAfter
	msgbox Brineworks_Gym_Text_Guide, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_GuideAfter::
	msgbox Brineworks_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE06_GET, Brineworks_Gym_EventScript_StatueCertified
	msgbox Brineworks_Gym_Text_Statue, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_Gym_EventScript_StatueCertified::
	msgbox Brineworks_Gym_Text_StatueCertified, MSGBOX_DEFAULT
	releaseall
	end

Brineworks_Gym_Text_TwinsNotYet:
	.string "JUNO: The tower! Did you check\n"
	.string "the tower yet?\p"
	.string "TAL: We'll battle you after.\n"
	.string "Water first. Always water first.$"

Brineworks_Gym_Text_TwinsIntro:
	.string "JUNO: CORIN. We knew him, you\n"
	.string "know. Back when he ran messages\l"
	.string "for the Pipe Kings.\p"
	.string "TAL: He was a good kid. Angry.\n"
	.string "But good.\p"
	.string "JUNO: Thank you for stopping him\n"
	.string "before it got worse.\p"
	.string "TAL: But a badge is a badge. We\n"
	.string "don't hand them out for kindness.\p"
	.string "JUNO: Two currents...\n"
	.string "TAL: ...one circuit! Let's go!$"

Brineworks_Gym_Text_TwinsDefeat:
	.string "JUNO: We lost...\n"
	.string "TAL: ...together, at least.$"

Brineworks_Gym_Text_TwinsNeedTwo:
	.string "JUNO: We battle as a pair.\n"
	.string "TAL: So should you. Bring two!$"

Brineworks_Gym_Text_ReceivedCurrentBadge:
	.string "{PLAYER} received the CURRENT BADGE\n"
	.string "from JUNO and TAL.$"

Brineworks_Gym_Text_CurrentBadgeInfo:
	.string "TAL: The CURRENT BADGE. Two\n"
	.string "wires, twisted together.\p"
	.string "JUNO: Your POKéMON will listen to\n"
	.string "you up to level 50 now.$"

Brineworks_Gym_Text_ExplainShockWave:
	.string "TAL: SHOCK WAVE never misses.\n"
	.string "JUNO: Unlike some people we\l"
	.string "could mention.$"

Brineworks_Gym_Text_TwinsPostBattle:
	.string "JUNO: HALCYON will flush the tank\n"
	.string "and blame the gangs.\p"
	.string "TAL: So we're getting the gangs\n"
	.string "to hand out water together. Let\l"
	.string "HALCYON explain THAT on the radio.\p"
	.string "JUNO: MAELIS said the OLD QUARTER?\n"
	.string "TAL: The cathedral district. The\l"
	.string "COVENANT's home ground.\p"
	.string "JUNO: Be careful down there.$"

Brineworks_Gym_Text_Guide:
	.string "Yo, challenger!\p"
	.string "JUNO and TAL fight DOUBLE battles,\n"
	.string "so bring at least two POKéMON.\p"
	.string "The floor is ELECTRIC TERRAIN:\n"
	.string "ELECTRIC moves hit harder, and\l"
	.string "nobody on the ground can sleep.\p"
	.string "GROUND types are your friend.\n"
	.string "Moves that hit both foes, too!$"

Brineworks_Gym_Text_GuideAfter:
	.string "You beat the twins! Even the\n"
	.string "gangs are talking about it.$"

Brineworks_Gym_Text_Statue:
	.string "BRINEWORKS POKéMON GYM$"

Brineworks_Gym_Text_StatueCertified:
	.string "BRINEWORKS POKéMON GYM\p"
	.string "JUNO AND TAL'S CERTIFIED\n"
	.string "TRAINERS: {PLAYER}$"

Brineworks_Gym_Text_JoshIntro:
	.string "Feel that hum in the floor? This\n"
	.string "gym runs on live current!$"

Brineworks_Gym_Text_JoshDefeat:
	.string "Short circuit!$"

Brineworks_Gym_Text_JoshPost:
	.string "The whole floor is ELECTRIC\n"
	.string "TERRAIN. Sleep won't work here.$"

Brineworks_Gym_Text_TommyIntro:
	.string "I play a mean guitar. And my\n"
	.string "POKéMON play louder!$"

Brineworks_Gym_Text_TommyDefeat:
	.string "Feedback overload...$"

Brineworks_Gym_Text_TommyPost:
	.string "The twins plug their amps into\n"
	.string "the plant's backup generator.$"

Brineworks_Gym_Text_MarcIntro:
	.string "GROUND types fear nothing here!\n"
	.string "Too bad mine are ELECTRIC!$"

Brineworks_Gym_Text_MarcDefeat:
	.string "Grounded, me...$"

Brineworks_Gym_Text_MarcPost:
	.string "JUNO and TAL fight as a pair.\n"
	.string "Break one, and the other wobbles.$"

