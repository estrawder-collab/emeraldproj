@ Ashen Requiem: Gym 7, Father Osric (Ghost), the cathedral. Dewford gym layout: dark until acolytes are beaten
@ (same flash-level logic as vanilla Dewford). Trick Room from Osric's Starting Status. Story 25 -> 26.

OldQuarter_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldQuarter_Gym_OnTransition
	.byte 0

OldQuarter_Gym_OnTransition:
	call OldQuarter_Gym_EventScript_SetCandles
	call OldQuarter_Gym_EventScript_SetFlashLevel
	end

OldQuarter_Gym_EventScript_SetFlashLevel::
	goto_if_defeated TRAINER_FATHER_OSRIC_1, OldQuarter_Gym_EventScript_SetLightsOn
	call OldQuarter_Gym_EventScript_CountTrainersDefeated
	copyvar VAR_0x8001, VAR_0x8000
	goto_if_eq VAR_0x8000, 0, OldQuarter_Gym_EventScript_SetFlashLevel7
	goto_if_eq VAR_0x8000, 1, OldQuarter_Gym_EventScript_SetFlashLevel6
	goto_if_eq VAR_0x8000, 2, OldQuarter_Gym_EventScript_SetFlashLevel5
	goto_if_eq VAR_0x8000, 3, OldQuarter_Gym_EventScript_SetFlashLevel4
	goto_if_eq VAR_0x8000, 4, OldQuarter_Gym_EventScript_SetFlashLevel3
	goto_if_eq VAR_0x8000, 5, OldQuarter_Gym_EventScript_SetFlashLevel2
	goto OldQuarter_Gym_EventScript_SetFlashLevel1

OldQuarter_Gym_EventScript_SetLightsOn::
	setflashlevel 0
	return

OldQuarter_Gym_EventScript_SetFlashLevel1::
	setflashlevel 1
	return

OldQuarter_Gym_EventScript_SetFlashLevel2::
	setflashlevel 2
	return

OldQuarter_Gym_EventScript_SetFlashLevel3::
	setflashlevel 3
	return

OldQuarter_Gym_EventScript_SetFlashLevel4::
	setflashlevel 4
	return

OldQuarter_Gym_EventScript_SetFlashLevel5::
	setflashlevel 5
	return

OldQuarter_Gym_EventScript_SetFlashLevel6::
	setflashlevel 6
	return

OldQuarter_Gym_EventScript_SetFlashLevel7::
	setflashlevel 7
	return

OldQuarter_Gym_EventScript_BrightenRoom::
	call OldQuarter_Gym_EventScript_CountTrainersDefeated
	nop1
	goto_if_eq VAR_0x8000, VAR_0x8001, OldQuarter_Gym_EventScript_NoLightChange
	copyvar VAR_0x8001, VAR_0x8000
	goto_if_eq VAR_0x8000, 1, OldQuarter_Gym_EventScript_AnimateFlash1
	goto_if_eq VAR_0x8000, 2, OldQuarter_Gym_EventScript_AnimateFlash2
	goto_if_eq VAR_0x8000, 3, OldQuarter_Gym_EventScript_AnimateFlash3
	goto_if_eq VAR_0x8000, 4, OldQuarter_Gym_EventScript_AnimateFlash4
	goto_if_eq VAR_0x8000, 5, OldQuarter_Gym_EventScript_AnimateFlash5
	goto_if_eq VAR_0x8000, 6, OldQuarter_Gym_EventScript_AnimateFlash6

OldQuarter_Gym_EventScript_NoLightChange::
	return

OldQuarter_Gym_EventScript_AnimateFlash1::
	playse SE_SWITCH
	animateflash 6
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlash2::
	playse SE_SWITCH
	animateflash 5
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlash3::
	playse SE_SWITCH
	animateflash 4
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlash4::
	playse SE_SWITCH
	animateflash 3
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlash5::
	playse SE_SWITCH
	animateflash 2
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlash6::
	playse SE_SWITCH
	animateflash 1
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_AnimateFlashFullBrightness::
	playse SE_SWITCH
	animateflash 0
	call OldQuarter_Gym_EventScript_SetFlashLevel
	return

OldQuarter_Gym_EventScript_CountTrainersDefeated::
	setvar VAR_0x8000, 0
	goto_if_not_defeated TRAINER_OLDQ_GYM_TAKAO, OldQuarter_Gym_EventScript_Count1
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count1::
	goto_if_not_defeated TRAINER_OLDQ_GYM_JOCELYN, OldQuarter_Gym_EventScript_Count2
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count2::
	goto_if_not_defeated TRAINER_OLDQ_GYM_LAURA, OldQuarter_Gym_EventScript_Count3
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count3::
	goto_if_not_defeated TRAINER_OLDQ_GYM_CRISTIAN, OldQuarter_Gym_EventScript_Count4
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count4::
	goto_if_not_defeated TRAINER_OLDQ_GYM_LILITH, OldQuarter_Gym_EventScript_Count5
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count5::
	goto_if_not_defeated TRAINER_OLDQ_GYM_BRENDEN, OldQuarter_Gym_EventScript_Count6
	addvar VAR_0x8000, 1
OldQuarter_Gym_EventScript_Count6::
	return

OldQuarter_Gym_EventScript_Takao::
	trainerbattle_single TRAINER_OLDQ_GYM_TAKAO, OldQuarter_Gym_Text_TakaoIntro, OldQuarter_Gym_Text_TakaoDefeat, OldQuarter_Gym_EventScript_TakaoLit
	msgbox OldQuarter_Gym_Text_TakaoPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_TakaoLit::
	call OldQuarter_Gym_EventScript_LightCandle1
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

OldQuarter_Gym_EventScript_Jocelyn::
	trainerbattle_single TRAINER_OLDQ_GYM_JOCELYN, OldQuarter_Gym_Text_JocelynIntro, OldQuarter_Gym_Text_JocelynDefeat, OldQuarter_Gym_EventScript_JocelynLit
	msgbox OldQuarter_Gym_Text_JocelynPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_JocelynLit::
	call OldQuarter_Gym_EventScript_LightCandle2
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

OldQuarter_Gym_EventScript_Laura::
	trainerbattle_single TRAINER_OLDQ_GYM_LAURA, OldQuarter_Gym_Text_LauraIntro, OldQuarter_Gym_Text_LauraDefeat, OldQuarter_Gym_EventScript_LauraLit
	msgbox OldQuarter_Gym_Text_LauraPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_LauraLit::
	call OldQuarter_Gym_EventScript_LightCandle3
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

OldQuarter_Gym_EventScript_Cristian::
	trainerbattle_single TRAINER_OLDQ_GYM_CRISTIAN, OldQuarter_Gym_Text_CristianIntro, OldQuarter_Gym_Text_CristianDefeat, OldQuarter_Gym_EventScript_CristianLit
	msgbox OldQuarter_Gym_Text_CristianPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_CristianLit::
	call OldQuarter_Gym_EventScript_LightCandle4
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

OldQuarter_Gym_EventScript_Lilith::
	trainerbattle_single TRAINER_OLDQ_GYM_LILITH, OldQuarter_Gym_Text_LilithIntro, OldQuarter_Gym_Text_LilithDefeat, OldQuarter_Gym_EventScript_LilithLit
	msgbox OldQuarter_Gym_Text_LilithPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_LilithLit::
	call OldQuarter_Gym_EventScript_LightCandle5
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

OldQuarter_Gym_EventScript_Brenden::
	trainerbattle_single TRAINER_OLDQ_GYM_BRENDEN, OldQuarter_Gym_Text_BrendenIntro, OldQuarter_Gym_Text_BrendenDefeat, OldQuarter_Gym_EventScript_BrendenLit
	msgbox OldQuarter_Gym_Text_BrendenPost, MSGBOX_AUTOCLOSE
	end

OldQuarter_Gym_EventScript_BrendenLit::
	call OldQuarter_Gym_EventScript_LightCandle6
	call OldQuarter_Gym_EventScript_BrightenRoom
	release
	end

@ ---------------- Osric ----------------
OldQuarter_Gym_EventScript_Osric::
	goto_if_ge VAR_ASHEN_STORY, 39, OldQuarter_Gym_EventScript_OsricPostgame
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 25, OldQuarter_Gym_EventScript_OsricNotYet
	goto_if_set FLAG_DEFEATED_OLD_QUARTER_GYM, OldQuarter_Gym_EventScript_OsricAfter
	trainerbattle_single TRAINER_FATHER_OSRIC_1, OldQuarter_Gym_Text_OsricIntro, OldQuarter_Gym_Text_OsricDefeat, OldQuarter_Gym_EventScript_OsricDefeated, NO_MUSIC
	goto OldQuarter_Gym_EventScript_OsricAfter
	end

OldQuarter_Gym_EventScript_OsricNotYet::
	msgbox OldQuarter_Gym_Text_OsricNotYet, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_OsricAfter::
	goto_if_unset FLAG_RECEIVED_TM_SHADOW_BALL_OSRIC, OldQuarter_Gym_EventScript_GiveShadowBall
	msgbox OldQuarter_Gym_Text_OsricPostBattle, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_OsricDefeated::
	call OldQuarter_Gym_EventScript_AnimateFlashFullBrightness
	setvar VAR_0x8004, 7
	special AshenShowBadgePopup
	message OldQuarter_Gym_Text_ReceivedVigilBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox OldQuarter_Gym_Text_VigilBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_OLDQ_GYM_BRENDEN
	settrainerflag TRAINER_OLDQ_GYM_CRISTIAN
	settrainerflag TRAINER_OLDQ_GYM_JOCELYN
	settrainerflag TRAINER_OLDQ_GYM_LAURA
	settrainerflag TRAINER_OLDQ_GYM_LILITH
	settrainerflag TRAINER_OLDQ_GYM_TAKAO
	setflag FLAG_DEFEATED_OLD_QUARTER_GYM
	setflag FLAG_BADGE07_GET
	setvar VAR_ASHEN_STORY, 26
	goto OldQuarter_Gym_EventScript_GiveShadowBall
	end

OldQuarter_Gym_EventScript_GiveShadowBall::
	giveitem ITEM_TM_SHADOW_BALL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_SHADOW_BALL_OSRIC
	msgbox OldQuarter_Gym_Text_ExplainShadowBall, MSGBOX_DEFAULT
	msgbox OldQuarter_Gym_Text_OsricPostBattle, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_OLD_QUARTER_GYM, OldQuarter_Gym_EventScript_GuideAfter
	msgbox OldQuarter_Gym_Text_Guide, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_GuideAfter::
	msgbox OldQuarter_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE07_GET, OldQuarter_Gym_EventScript_StatueCertified
	msgbox OldQuarter_Gym_Text_Statue, MSGBOX_DEFAULT
	releaseall
	end

OldQuarter_Gym_EventScript_StatueCertified::
	msgbox OldQuarter_Gym_Text_StatueCertified, MSGBOX_DEFAULT
	releaseall
	end

OldQuarter_Gym_Text_OsricNotYet:
	.string "OSRIC: Not yet, child.\p"
	.string "Go down through the ossuary\n"
	.string "first. Hear what MAELIS has to\l"
	.string "say. Then come back to me.$"

OldQuarter_Gym_Text_OsricIntro:
	.string "OSRIC: So. You've seen her proof.\p"
	.string "I've known for three years. MAELIS\n"
	.string "showed me the same page.\p"
	.string "And I said nothing. I lit candles,\n"
	.string "and I buried people, and I said\l"
	.string "nothing.\p"
	.string "I told myself the city needed\n"
	.string "comfort more than it needed truth.\p"
	.string "Perhaps you'll prove me wrong.\p"
	.string "In this room, the slow go first\n"
	.string "and the patient win. Let us see\l"
	.string "how patient you are.$"

OldQuarter_Gym_Text_OsricDefeat:
	.string "OSRIC: ...The candles are all lit.\n"
	.string "Well done, child.$"

OldQuarter_Gym_Text_ReceivedVigilBadge:
	.string "{PLAYER} received the VIGIL BADGE\n"
	.string "from FATHER OSRIC.$"

OldQuarter_Gym_Text_VigilBadgeInfo:
	.string "OSRIC: The VIGIL BADGE. For those\n"
	.string "who keep watch in the dark.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 56 now.$"

OldQuarter_Gym_Text_ExplainShadowBall:
	.string "OSRIC: SHADOW BALL. Use it on\n"
	.string "those who hide behind others.$"

OldQuarter_Gym_Text_OsricPostBattle:
	.string "OSRIC: HALCYON will know what\n"
	.string "you know soon. They watch the\l"
	.string "PRESS, and they watch me.\p"
	.string "They'll try to silence you.\p"
	.string "The only road to their SPIRE is\n"
	.string "the old SKYWAY. The monorail.\p"
	.string "SKYE ARDEN guards it. She was a\n"
	.string "HALCYON pilot once. Be careful\l"
	.string "who you trust up there.$"

OldQuarter_Gym_Text_Guide:
	.string "Yo, challenger!\p"
	.string "It's pitch dark in here. Every\n"
	.string "acolyte you beat lights a candle.\p"
	.string "FATHER OSRIC uses GHOST types,\n"
	.string "under a TRICK ROOM. Slow POKéMON\l"
	.string "move first while it lasts!\p"
	.string "DARK and GHOST moves hit his team\n"
	.string "hard. Good luck!$"

OldQuarter_Gym_Text_GuideAfter:
	.string "The cathedral's never been so\n"
	.string "bright. Every candle's lit. You\l"
	.string "did that!$"

OldQuarter_Gym_Text_Statue:
	.string "OLD QUARTER CATHEDRAL POKéMON GYM\p"
	.string "“For those the buses did not wait\n"
	.string "for.”$"

OldQuarter_Gym_Text_StatueCertified:
	.string "OLD QUARTER CATHEDRAL POKéMON GYM\p"
	.string "A new candle burns by the plaque,\n"
	.string "with a name card: {PLAYER}.$"

OldQuarter_Gym_Text_TakaoIntro:
	.string "Every candle in this cathedral is\n"
	.string "for someone lost. Shall I add yours?$"

OldQuarter_Gym_Text_TakaoDefeat:
	.string "A candle flickers on...$"

OldQuarter_Gym_Text_TakaoPost:
	.string "FATHER OSRIC lights one more\n"
	.string "candle for every acolyte you beat.$"

OldQuarter_Gym_Text_JocelynIntro:
	.string "Tea with the departed? OSRIC lets\n"
	.string "us set a cup for each of them.\l"
	.string "Steep a little longer, dear!$"

OldQuarter_Gym_Text_JocelynDefeat:
	.string "Oversteeped...$"

OldQuarter_Gym_Text_JocelynPost:
	.string "The dark doesn't scare the\n"
	.string "ghosts. It's their home.$"

OldQuarter_Gym_Text_LauraIntro:
	.string "I sing the names of the four\n"
	.string "hundred and twelve. The ghosts\l"
	.string "sing back. Listen!$"

OldQuarter_Gym_Text_LauraDefeat:
	.string "The hymn is over.$"

OldQuarter_Gym_Text_LauraPost:
	.string "Osric's room twists time. Slow\n"
	.string "POKéMON move first in there.$"

OldQuarter_Gym_Text_CristianIntro:
	.string "I dug half the graves in the OLD\n"
	.string "QUARTER that winter. I keep them\l"
	.string "tidy, and the challengers out!$"

OldQuarter_Gym_Text_CristianDefeat:
	.string "Swept away.$"

OldQuarter_Gym_Text_CristianPost:
	.string "The COVENANT prays down below.\n"
	.string "Osric lets them. He says all are\lwelcome in a house of mourning.$"

OldQuarter_Gym_Text_LilithIntro:
	.string "Do you believe in curses?\n"
	.string "Everyone in CINDERHALL does now!$"

OldQuarter_Gym_Text_LilithDefeat:
	.string "Cursed myself...$"

OldQuarter_Gym_Text_LilithPost:
	.string "Bring DARK moves. Ghosts can't\n"
	.string "stand them.$"

OldQuarter_Gym_Text_BrendenIntro:
	.string "I lost my whole street to the\n"
	.string "CORE. I found my way here.\p"
	.string "Let me show you what grief\n"
	.string "teaches.$"

OldQuarter_Gym_Text_BrendenDefeat:
	.string "Well fought, child.$"

OldQuarter_Gym_Text_BrendenPost:
	.string "FATHER OSRIC gave me a home when\n"
	.string "I had nothing. Be kind to him.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
OldQuarter_Gym_EventScript_OsricPostgame::
	lock
	faceplayer
	msgbox OldQuarter_Gym_Text_OsricPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, OldQuarter_Gym_EventScript_OsricPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, OldQuarter_Gym_EventScript_OsricPostgameSeal
	goto OldQuarter_Gym_EventScript_OsricRematchAsk
	end

OldQuarter_Gym_EventScript_OsricPostgameBurn::
	msgbox OldQuarter_Gym_Text_OsricPostgameBurn, MSGBOX_DEFAULT
	return

OldQuarter_Gym_EventScript_OsricPostgameSeal::
	msgbox OldQuarter_Gym_Text_OsricPostgameSeal, MSGBOX_DEFAULT
	return

OldQuarter_Gym_EventScript_OsricRematchAsk::
	msgbox OldQuarter_Gym_Text_OsricRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldQuarter_Gym_EventScript_OsricRematchNo
	cleartrainerflag TRAINER_OSRIC_REMATCH
	trainerbattle_single TRAINER_OSRIC_REMATCH, OldQuarter_Gym_Text_OsricRematchIntro, OldQuarter_Gym_Text_OsricRematchDefeat, OldQuarter_Gym_EventScript_OsricRematchWon, NO_MUSIC
	release
	end

OldQuarter_Gym_EventScript_OsricRematchNo::
	msgbox OldQuarter_Gym_Text_OsricRematchNo, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_EventScript_OsricRematchWon::
	msgbox OldQuarter_Gym_Text_OsricRematchWon, MSGBOX_DEFAULT
	release
	end

OldQuarter_Gym_Text_OsricRematchAsk:
	.string "OSRIC: Will you test your faith\nagainst mine once more?$"

OldQuarter_Gym_Text_OsricRematchIntro:
	.string "OSRIC: Time runs backwards in\nthis house. Come.$"

OldQuarter_Gym_Text_OsricRematchDefeat:
	.string "OSRIC: Amen. Well fought.$"

OldQuarter_Gym_Text_OsricRematchNo:
	.string "OSRIC: Go in peace. The door is\nnever locked.$"

OldQuarter_Gym_Text_OsricRematchWon:
	.string "OSRIC: Light a candle on your\nway out. For them.$"

OldQuarter_Gym_Text_OsricPostgame:
	.string "OSRIC: Welcome back, child. The\ncandles are lit for you.$"

OldQuarter_Gym_Text_OsricPostgameBurn:
	.string "OSRIC: MAELIS and I agree on very\nlittle. On the dead, we do.\pThe fire is their requiem. Let it\nburn as long as it must.$"

OldQuarter_Gym_Text_OsricPostgameSeal:
	.string "OSRIC: Sealed, but not forgotten.\pEvery year, we will read all four\nhundred and twelve names aloud.$"

@ <<< postgame rematch

@ >>> flames
OldQuarter_Gym_EventScript_SetCandles::
	setflag FLAG_TEMP_11
	goto_if_not_defeated TRAINER_OLDQ_GYM_TAKAO, OldQuarter_Gym_EventScript_CandleSet1
	clearflag FLAG_TEMP_11
OldQuarter_Gym_EventScript_CandleSet1::
	setflag FLAG_TEMP_12
	goto_if_not_defeated TRAINER_OLDQ_GYM_JOCELYN, OldQuarter_Gym_EventScript_CandleSet2
	clearflag FLAG_TEMP_12
OldQuarter_Gym_EventScript_CandleSet2::
	setflag FLAG_TEMP_13
	goto_if_not_defeated TRAINER_OLDQ_GYM_LAURA, OldQuarter_Gym_EventScript_CandleSet3
	clearflag FLAG_TEMP_13
OldQuarter_Gym_EventScript_CandleSet3::
	setflag FLAG_TEMP_14
	goto_if_not_defeated TRAINER_OLDQ_GYM_CRISTIAN, OldQuarter_Gym_EventScript_CandleSet4
	clearflag FLAG_TEMP_14
OldQuarter_Gym_EventScript_CandleSet4::
	setflag FLAG_TEMP_15
	goto_if_not_defeated TRAINER_OLDQ_GYM_LILITH, OldQuarter_Gym_EventScript_CandleSet5
	clearflag FLAG_TEMP_15
OldQuarter_Gym_EventScript_CandleSet5::
	setflag FLAG_TEMP_16
	goto_if_not_defeated TRAINER_OLDQ_GYM_BRENDEN, OldQuarter_Gym_EventScript_CandleSet6
	clearflag FLAG_TEMP_16
OldQuarter_Gym_EventScript_CandleSet6::
	return

OldQuarter_Gym_EventScript_LightCandle1::
	goto_if_unset FLAG_TEMP_11, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_11
	addobject LOCALID_OLDQ_GYM_CANDLE_1
	return

OldQuarter_Gym_EventScript_LightCandle2::
	goto_if_unset FLAG_TEMP_12, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_12
	addobject LOCALID_OLDQ_GYM_CANDLE_2
	return

OldQuarter_Gym_EventScript_LightCandle3::
	goto_if_unset FLAG_TEMP_13, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_13
	addobject LOCALID_OLDQ_GYM_CANDLE_3
	return

OldQuarter_Gym_EventScript_LightCandle4::
	goto_if_unset FLAG_TEMP_14, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_14
	addobject LOCALID_OLDQ_GYM_CANDLE_4
	return

OldQuarter_Gym_EventScript_LightCandle5::
	goto_if_unset FLAG_TEMP_15, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_15
	addobject LOCALID_OLDQ_GYM_CANDLE_5
	return

OldQuarter_Gym_EventScript_LightCandle6::
	goto_if_unset FLAG_TEMP_16, OldQuarter_Gym_EventScript_CandleLit
	clearflag FLAG_TEMP_16
	addobject LOCALID_OLDQ_GYM_CANDLE_6
	return

OldQuarter_Gym_EventScript_CandleLit::
	return
@ <<< flames
