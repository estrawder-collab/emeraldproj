@ Ashen Requiem: the Spire rooftop garden (department store rooftop layout). Mara Thane, gym leader 9 (Fairy, Misty
@ Terrain). She battles to test the player's story, then reads the Renewal Plan's date and turns on her father.
@ FLAG_BADGE09_GET, story 34, TM51 Dazzling Gleam.

HalcyonSpire_Roof_MapScripts::
	.byte 0

HalcyonSpire_Roof_EventScript_Mara::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_Roof_EventScript_MaraPostgame
	lock
	faceplayer
	goto_if_set FLAG_BADGE09_GET, HalcyonSpire_Roof_EventScript_MaraAfter
	goto_if_lt VAR_ASHEN_STORY, 33, HalcyonSpire_Roof_EventScript_MaraNoPlan
	msgbox HalcyonSpire_Roof_Text_MaraMeets, MSGBOX_DEFAULT
	closemessage
	msgbox HalcyonSpire_Roof_Text_ShowPlan, MSGBOX_DEFAULT
	closemessage
	trainerbattle_single TRAINER_MARA_THANE_1, HalcyonSpire_Roof_Text_MaraIntro, HalcyonSpire_Roof_Text_MaraDefeat, HalcyonSpire_Roof_EventScript_MaraDefeated, NO_MUSIC
	goto HalcyonSpire_Roof_EventScript_MaraAfter
	end

HalcyonSpire_Roof_EventScript_MaraNoPlan::
	msgbox HalcyonSpire_Roof_Text_MaraNoPlan, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Roof_EventScript_MaraDefeated::
	msgbox HalcyonSpire_Roof_Text_MaraReads, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 9
	special AshenShowBadgePopup
	message HalcyonSpire_Roof_Text_ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox HalcyonSpire_Roof_Text_BadgeInfo, MSGBOX_DEFAULT
	setflag FLAG_BADGE09_GET
	setvar VAR_ASHEN_STORY, 34
	goto HalcyonSpire_Roof_EventScript_GiveDazzlingGleam
	end

HalcyonSpire_Roof_EventScript_GiveDazzlingGleam::
	giveitem ITEM_TM_DAZZLING_GLEAM
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_DAZZLING_GLEAM_MARA
	msgbox HalcyonSpire_Roof_Text_ExplainGleam, MSGBOX_DEFAULT
	msgbox HalcyonSpire_Roof_Text_MaraPost, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Roof_EventScript_MaraAfter::
	goto_if_unset FLAG_RECEIVED_TM_DAZZLING_GLEAM_MARA, HalcyonSpire_Roof_EventScript_GiveDazzlingGleam
	msgbox HalcyonSpire_Roof_Text_MaraPost, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Roof_EventScript_Planter::
	msgbox HalcyonSpire_Roof_Text_Planter, MSGBOX_SIGN
	end

HalcyonSpire_Roof_Text_MaraNoPlan:
	.string "MARA: This garden is private.\n"
	.string "Please leave.$"

HalcyonSpire_Roof_Text_MaraMeets:
	.string "MARA: Stop right there.\p"
	.string "...I know your face. Father put\n"
	.string "it on every screen in the city.\p"
	.string "The engineer's child. Died on the\n"
	.string "SKYWAY. He even cried, on the\l"
	.string "news.\p"
	.string "And now you're standing in my\n"
	.string "garden. What's in your hand?$"

HalcyonSpire_Roof_Text_ShowPlan:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand MARA the CINDERHALL\n"
	.string "RENEWAL PLAN. She reads it in\l"
	.string "silence.$"

HalcyonSpire_Roof_Text_MaraIntro:
	.string "MARA: ...This is a COVENANT\n"
	.string "forgery. It has to be.\p"
	.string "My father rebuilt this city with\n"
	.string "his own hands. I watched him do it.\p"
	.string "I'm the SPIRE's gym leader. If\n"
	.string "you're a liar, my POKéMON will\l"
	.string "know it.\p"
	.string "Show me who you really are!$"

HalcyonSpire_Roof_Text_MaraDefeat:
	.string "MARA: ...You fight like someone\n"
	.string "with nothing to hide.$"

HalcyonSpire_Roof_Text_MaraReads:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MARA picks up the plan again. Her\n"
	.string "finger stops on the date.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}MARA: March.\p"
	.string "The CORE went in September.\p"
	.string "Six months. He wrote this six\n"
	.string "months before.\p"
	.string "I was fourteen. I remember him at\n"
	.string "dinner that night, checking his\l"
	.string "watch. Over and over.\p"
	.string "...Take the badge. It isn't his to\n"
	.string "give. It's mine.$"

HalcyonSpire_Roof_Text_ReceivedBadge:
	.string "{PLAYER} received the BLOOM BADGE\n"
	.string "from MARA THANE.$"

HalcyonSpire_Roof_Text_BadgeInfo:
	.string "MARA: The BLOOM BADGE. Something\n"
	.string "that grows where it shouldn't.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 68 now.$"

HalcyonSpire_Roof_Text_ExplainGleam:
	.string "MARA: DAZZLING GLEAM. It lights up\n"
	.string "everything in front of you.\p"
	.string "Use it on the things people want\n"
	.string "kept in the dark.$"

HalcyonSpire_Roof_Text_MaraPost:
	.string "MARA: Father isn't here. He's at\n"
	.string "the CORE, for tomorrow's\l"
	.string "“sealing.”\p"
	.string "A hundred feet of concrete over\n"
	.string "the CORE, and everything in it.\p"
	.string "ILSE MARROW is with him. His old\n"
	.string "CHAMPION. She's been at his side\l"
	.string "since the night of the ASHFALL.\p"
	.string "Go. I'll keep security off your\n"
	.string "back. Loudly.\p"
	.string "And {PLAYER}... I'm sorry. About\n"
	.string "your parents. About all of it.$"

HalcyonSpire_Roof_Text_Planter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A planter of white flowers. The\n"
	.string "only living flowers you've seen\l"
	.string "in the whole city.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
HalcyonSpire_Roof_EventScript_MaraPostgame::
	lock
	faceplayer
	msgbox HalcyonSpire_Roof_Text_MaraPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Roof_EventScript_MaraPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Roof_EventScript_MaraPostgameSeal
	goto HalcyonSpire_Roof_EventScript_MaraRematchAsk
	end

HalcyonSpire_Roof_EventScript_MaraPostgameBurn::
	msgbox HalcyonSpire_Roof_Text_MaraPostgameBurn, MSGBOX_DEFAULT
	return

HalcyonSpire_Roof_EventScript_MaraPostgameSeal::
	msgbox HalcyonSpire_Roof_Text_MaraPostgameSeal, MSGBOX_DEFAULT
	return

HalcyonSpire_Roof_EventScript_MaraRematchAsk::
	msgbox HalcyonSpire_Roof_Text_MaraRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HalcyonSpire_Roof_EventScript_MaraRematchNo
	cleartrainerflag TRAINER_MARA_REMATCH
	trainerbattle_single TRAINER_MARA_REMATCH, HalcyonSpire_Roof_Text_MaraRematchIntro, HalcyonSpire_Roof_Text_MaraRematchDefeat, HalcyonSpire_Roof_EventScript_MaraRematchWon, NO_MUSIC
	release
	end

HalcyonSpire_Roof_EventScript_MaraRematchNo::
	msgbox HalcyonSpire_Roof_Text_MaraRematchNo, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Roof_EventScript_MaraRematchWon::
	msgbox HalcyonSpire_Roof_Text_MaraRematchWon, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Roof_Text_MaraRematchAsk:
	.string "MARA: Would you battle me? I need\nsomething to make sense today.$"

HalcyonSpire_Roof_Text_MaraRematchIntro:
	.string "MARA: Don't go easy on me.$"

HalcyonSpire_Roof_Text_MaraRematchDefeat:
	.string "MARA: ...Thank you. I needed that.$"

HalcyonSpire_Roof_Text_MaraRematchNo:
	.string "MARA: That's all right. I'll be\nhere a while.$"

HalcyonSpire_Roof_Text_MaraRematchWon:
	.string "MARA: Come back sometime. I like\nhaving someone to lose to.$"

HalcyonSpire_Roof_Text_MaraPostgame:
	.string "MARA: {PLAYER}. I still come up\nhere to think. It's quiet.$"

HalcyonSpire_Roof_Text_MaraPostgameBurn:
	.string "MARA: Dad watched the fire on the\nnews, in his cell.\pHe didn't say anything. He didn't\nhave to.$"

HalcyonSpire_Roof_Text_MaraPostgameSeal:
	.string "MARA: Dad asked to see the seal.\nThey let him look through a\lwindow.\pI think he cried. I hope he did.$"

@ <<< postgame rematch
