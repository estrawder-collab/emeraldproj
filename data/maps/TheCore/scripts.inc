@ Ashen Requiem: the Core (own layout, gen_core.py). The crater at the city's heart, where Halcyon is staging tomorrow's
@ "sealing ceremony". Halcyon cement crews and Covenant zealots, Maelis waiting, and Ilse Marrow at the old control
@ housing: gym leader 10 (Mixed, Wonder Room). Story 35 -> 36 (FLAG_BADGE10_GET, TM Earthquake).

TheCore_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TheCore_OnTransition
	.byte 0

TheCore_EventScript_Ilse::
	lock
	faceplayer
	goto_if_set FLAG_BADGE10_GET, TheCore_EventScript_IlseAfter
	goto_if_lt VAR_ASHEN_STORY, 35, TheCore_EventScript_IlseNotYet
	msgbox TheCore_Text_IlseIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_single TRAINER_ILSE_MARROW_1, TheCore_Text_IlseChallenge, TheCore_Text_IlseDefeat, TheCore_EventScript_IlseDefeated, NO_MUSIC
	goto TheCore_EventScript_IlseAfter
	end

TheCore_EventScript_IlseNotYet::
	msgbox TheCore_Text_IlseNotYet, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_IlseDefeated::
	msgbox TheCore_Text_IlseConfession, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 10
	special AshenShowBadgePopup
	message TheCore_Text_ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox TheCore_Text_BadgeInfo, MSGBOX_DEFAULT
	setflag FLAG_BADGE10_GET
	setvar VAR_ASHEN_STORY, 36
	goto TheCore_EventScript_GiveEarthquake
	end

TheCore_EventScript_GiveEarthquake::
	giveitem ITEM_TM_EARTHQUAKE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_EARTHQUAKE_ILSE
	msgbox TheCore_Text_ExplainEarthquake, MSGBOX_DEFAULT
	msgbox TheCore_Text_IlsePost, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_IlseAfter::
	goto_if_unset FLAG_RECEIVED_TM_EARTHQUAKE_ILSE, TheCore_EventScript_GiveEarthquake
	msgbox TheCore_Text_IlsePost, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_Maelis::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, TheCore_EventScript_MaelisBurned
	goto_if_set FLAG_REQUIEM_SEAL, TheCore_EventScript_MaelisSealed
	goto_if_ge VAR_ASHEN_STORY, 38, TheCore_EventScript_Requiem
	goto_if_set FLAG_BADGE10_GET, TheCore_EventScript_MaelisAfter
	msgbox TheCore_Text_Maelis, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_Requiem::
	playbgm MUS_ASHEN_REQUIEM, FALSE
	msgbox TheCore_Text_RequiemIntro, MSGBOX_DEFAULT
	goto TheCore_EventScript_RequiemAsk
	end

TheCore_EventScript_RequiemAsk::
	msgbox TheCore_Text_AskBurn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, TheCore_EventScript_ConfirmBurn
	msgbox TheCore_Text_AskSeal, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, TheCore_EventScript_ConfirmSeal
	msgbox TheCore_Text_TakeYourTime, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

TheCore_EventScript_ConfirmBurn::
	msgbox TheCore_Text_ConfirmBurn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheCore_EventScript_RequiemAsk
	msgbox TheCore_Text_MaelisThanks, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_REQUIEM_BURN
	setvar VAR_ASHEN_STORY, 39
	playse SE_M_EXPLOSION
	setvar VAR_0x8004, 2  @ vertical pan
	setvar VAR_0x8005, 2  @ horizontal pan
	setvar VAR_0x8006, 16 @ num shakes
	setvar VAR_0x8007, 3  @ shake delay
	special ShakeCamera
	waitstate
	fadescreen FADE_TO_WHITE
	delay 60
	fadescreen FADE_FROM_WHITE
	msgbox TheCore_Text_BurnEnding, MSGBOX_DEFAULT
	goto TheCore_EventScript_TheEnd
	end

TheCore_EventScript_ConfirmSeal::
	msgbox TheCore_Text_ConfirmSeal, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheCore_EventScript_RequiemAsk
	msgbox TheCore_Text_MaelisSoBeIt, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_REQUIEM_SEAL
	setvar VAR_ASHEN_STORY, 39
	playse SE_M_EARTHQUAKE
	fadescreen FADE_TO_BLACK
	delay 60
	fadescreen FADE_FROM_BLACK
	msgbox TheCore_Text_SealEnding, MSGBOX_DEFAULT
	goto TheCore_EventScript_TheEnd
	end

TheCore_EventScript_TheEnd::
	closemessage
	playfanfare MUS_OBTAIN_BADGE
	message TheCore_Text_TheEnd
	waitmessage
	waitfanfare
	waitbuttonpress
	fadedefaultbgm
	release
	end

TheCore_EventScript_MaelisBurned::
	msgbox TheCore_Text_MaelisBurned, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_MaelisSealed::
	msgbox TheCore_Text_MaelisSealed, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_LeagueSign::
	msgbox TheCore_Text_LeagueSign, MSGBOX_SIGN
	end

TheCore_EventScript_MaelisAfter::
	msgbox TheCore_Text_MaelisAfter, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_Duff::
	trainerbattle_single TRAINER_CORE_DUFF, TheCore_Text_DuffIntro, TheCore_Text_DuffDefeat
	msgbox TheCore_Text_DuffPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Ember::
	trainerbattle_single TRAINER_CORE_EMBER, TheCore_Text_EmberIntro, TheCore_Text_EmberDefeat
	msgbox TheCore_Text_EmberPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Grady::
	trainerbattle_single TRAINER_CORE_GRADY, TheCore_Text_GradyIntro, TheCore_Text_GradyDefeat
	msgbox TheCore_Text_GradyPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Soot::
	trainerbattle_single TRAINER_CORE_SOOT, TheCore_Text_SootIntro, TheCore_Text_SootDefeat
	msgbox TheCore_Text_SootPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Pia::
	trainerbattle_single TRAINER_CORE_PIA, TheCore_Text_PiaIntro, TheCore_Text_PiaDefeat
	msgbox TheCore_Text_PiaPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Ashe::
	trainerbattle_single TRAINER_CORE_ASHE, TheCore_Text_AsheIntro, TheCore_Text_AsheDefeat
	msgbox TheCore_Text_AshePost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Survivor::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, TheCore_EventScript_SurvivorAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, TheCore_EventScript_Survivor_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, TheCore_EventScript_Survivor_Seal  @ requiem
	msgbox TheCore_Text_Survivor, MSGBOX_NPC
	end

TheCore_EventScript_Surveyor::
	msgbox TheCore_Text_Surveyor, MSGBOX_NPC
	end

TheCore_EventScript_Mixer::
	msgbox TheCore_Text_Mixer, MSGBOX_NPC
	end

TheCore_EventScript_ControlHousing::
	msgbox TheCore_Text_ControlHousing, MSGBOX_SIGN
	end

TheCore_EventScript_RimSign::
	msgbox TheCore_Text_RimSign, MSGBOX_SIGN
	end

TheCore_Text_IlseNotYet:
	.string "ILSE: ...Not yet.$"

TheCore_Text_IlseIntro:
	.string "ILSE: ...So you made it. CORIN let\n"
	.string "you by. Good. He needed that.\p"
	.string "MARA called me an hour ago. She\n"
	.string "was screaming. She's seen the plan.\p"
	.string "And now you're here, wanting to\n"
	.string "know what I did.\p"
	.string "I'm the last badge between you and\n"
	.string "AUREL. I don't hand truths to\l"
	.string "people who can't carry them.$"

TheCore_Text_IlseChallenge:
	.string "ILSE: I was CHAMPION of this city\n"
	.string "once.\p"
	.string "Show me what that half-drowned kid\n"
	.string "from the pier became!$"

TheCore_Text_IlseDefeat:
	.string "ILSE: ...There it is.$"

TheCore_Text_IlseConfession:
	.string "ILSE: The night of the ASHFALL,\n"
	.string "AUREL called me at 03:30. The\l"
	.string "fire was still burning.\p"
	.string "He said there'd been an INCIDENT.\n"
	.string "That the city would tear itself\l"
	.string "apart looking for someone to\l"
	.string "blame.\p"
	.string "He asked me to lead the inquiry.\n"
	.string "The CHAMPION's word would calm\l"
	.string "everyone, he said.\p"
	.string "I didn't ask about his key. I\n"
	.string "didn't ask why he wasn't in the\l"
	.string "control room. I didn't want to\l"
	.string "know.\p"
	.string "The report said “human error,\n"
	.string "night shift.” It named the\l"
	.string "engineer who tried to vent the\l"
	.string "CORE by hand.\p"
	.string "Your mother. I signed it.\p"
	.string "Then I gave AUREL my title, and\n"
	.string "went to sit on a pier and pull\l"
	.string "drowning kids out of the harbor.\p"
	.string "As if that pays for anything.\p"
	.string "...Take the badge. You earned it.\n"
	.string "I never earned mine.$"

TheCore_Text_ReceivedBadge:
	.string "{PLAYER} received the ASH BADGE\n"
	.string "from ILSE MARROW.$"

TheCore_Text_BadgeInfo:
	.string "ILSE: The ASH BADGE. The last one.\p"
	.string "Your POKéMON will listen to you up\n"
	.string "to level 75 now. All the way.$"

TheCore_Text_ExplainEarthquake:
	.string "ILSE: EARTHQUAKE. Shake the ground\n"
	.string "he's standing on.$"

TheCore_Text_IlsePost:
	.string "ILSE: AUREL isn't here. He's at the\n"
	.string "POKéMON LEAGUE. He's been CHAMPION\l"
	.string "for eight years. Since I handed him\l"
	.string "the title.\p"
	.string "Tomorrow at noon he signs the\n"
	.string "sealing order in the CHAMPION's hall.\l"
	.string "Once it's signed, it's law.\p"
	.string "Beat him before then, in front of\n"
	.string "the whole city. Then nobody can\l"
	.string "bury the truth.\p"
	.string "I'll be there. And this time I'll\n"
	.string "say it out loud. All of it.$"

TheCore_Text_Maelis:
	.string "MAELIS: You came. I knew you\n"
	.string "would.\p"
	.string "Tomorrow AUREL pours his concrete.\n"
	.string "The truth goes under, with your\l"
	.string "mother's name on top of it.\p"
	.string "My people are ready to burn this\n"
	.string "place the moment he tries.\p"
	.string "Fire or concrete. One of them wins\n"
	.string "tomorrow.\p"
	.string "...Unless someone beats him first.\n"
	.string "Go and talk to ILSE. I'll wait.$"

TheCore_Text_MaelisAfter:
	.string "MAELIS: ILSE told you. Good.\p"
	.string "Now go and win. When the CHAMPION\n"
	.string "falls, come back here.\p"
	.string "This place needs an ending. It\n"
	.string "should be yours to choose.$"

TheCore_Text_DuffIntro:
	.string "Cement crew! Out of the way, we've\n"
	.string "got a crater to fill!$"

TheCore_Text_DuffDefeat:
	.string "That set fast.$"

TheCore_Text_DuffPost:
	.string "Fill it and forget it. That's the\n"
	.string "job. I don't ask what's under it.$"

TheCore_Text_EmberIntro:
	.string "The CORE wants to burn! We'll give\n"
	.string "it what it wants!$"

TheCore_Text_EmberDefeat:
	.string "The flame flickers...$"

TheCore_Text_EmberPost:
	.string "SISTER MAELIS says to wait for the\n"
	.string "ceremony. Then, the fire.$"

TheCore_Text_GradyIntro:
	.string "I'm the foreman on this pour.\n"
	.string "Nobody walks on my site!$"

TheCore_Text_GradyDefeat:
	.string "Fine! Walk, then!$"

TheCore_Text_GradyPost:
	.string "A hundred feet of concrete. The\n"
	.string "DIRECTOR checks the depth himself,\l"
	.string "every single night.$"

TheCore_Text_SootIntro:
	.string "You smell like the SPIRE. All\n"
	.string "clean. Let's fix that!$"

TheCore_Text_SootDefeat:
	.string "Covered in ash, and still lost.$"

TheCore_Text_SootPost:
	.string "I grew up two streets from the\n"
	.string "CORE. There's nothing left of them\l"
	.string "but this crater.$"

TheCore_Text_PiaIntro:
	.string "Site security. The ceremony is\n"
	.string "tomorrow. Nobody gets near the\l"
	.string "housing.$"

TheCore_Text_PiaDefeat:
	.string "...Nobody except you, apparently.$"

TheCore_Text_PiaPost:
	.string "The DIRECTOR wants the old control\n"
	.string "housing buried first. Before\l"
	.string "anything else. Odd, isn't it?$"

TheCore_Text_AsheIntro:
	.string "I've waited eight years to see\n"
	.string "this place burn. Don't get in the\l"
	.string "way!$"

TheCore_Text_AsheDefeat:
	.string "...Eight years. What's one more\n"
	.string "day.$"

TheCore_Text_AshePost:
	.string "MAELIS says you'll choose. I don't\n"
	.string "know why she trusts you.\p"
	.string "...Maybe I do.$"

TheCore_Text_Survivor:
	.string "I come up here every year on the\n"
	.string "night it happened.\p"
	.string "My daughter worked the night shift.\n"
	.string "HALCYON says it was her fault.\p"
	.string "Tomorrow they pour concrete on the\n"
	.string "place she died. I don't know what\l"
	.string "I'll do then.$"

TheCore_Text_Surveyor:
	.string "Radiation's still high near the\n"
	.string "summit. Don't stay too long.\p"
	.string "The official report says there's no\n"
	.string "radiation. So I'm not here.$"

TheCore_Text_Mixer:
	.string "The mixers run all night. You get\n"
	.string "used to the noise.\p"
	.string "You don't get used to the smell.$"

TheCore_Text_ControlHousing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The old CORE control housing,\n"
	.string "melted and black.\p"
	.string "A brass keyhole is marked\n"
	.string "DIRECTOR. Something is still in it:\l"
	.string "the bow of a key, snapped off.$"

TheCore_Text_RimSign:
	.string "THE CORE\n"
	.string "SITE OF THE SEALING CEREMONY.$"

TheCore_Text_LeagueSign:
	.string "{DOWN_ARROW} POKéMON LEAGUE\n"
	.string "THE CHAMPION'S HALL$"

TheCore_Text_RequiemIntro:
	.string "MAELIS: CHAMPION.\p"
	.string "The city knows the truth now. Your\n"
	.string "parents' names are clean.\p"
	.string "But the CORE is still here. Still\n"
	.string "hot. Still poisoning the ground,\l"
	.string "slower every year.\p"
	.string "The concrete is waiting in the\n"
	.string "trucks. My people are waiting with\l"
	.string "their torches.\p"
	.string "Seal it, and the city builds on\n"
	.string "top. Slowly. Carefully.\p"
	.string "It keeps its streets, its people\n"
	.string "and its memories. Even the bad\l"
	.string "ones.\p"
	.string "Burn it, and the fire purges the\n"
	.string "crater once and for all.\p"
	.string "The old city goes with it. Something\n"
	.string "new grows out of the ash.\p"
	.string "Not AUREL. Not me. You decide.$"

TheCore_Text_AskBurn:
	.string "MAELIS: Will you let the COVENANT\n"
	.string "burn the CORE?$"

TheCore_Text_AskSeal:
	.string "MAELIS: Then will you seal it, and\n"
	.string "let the city rebuild on top?$"

TheCore_Text_TakeYourTime:
	.string "MAELIS: Take all the time you need.\n"
	.string "The CORE has waited eight years.$"

TheCore_Text_ConfirmBurn:
	.string "MAELIS: There is no going back from\n"
	.string "fire. Are you certain?$"

TheCore_Text_ConfirmSeal:
	.string "MAELIS: There is no digging it up\n"
	.string "again. Are you certain?$"

TheCore_Text_MaelisThanks:
	.string "MAELIS: ...Thank you.\p"
	.string "Stand back, CHAMPION. Further.\n"
	.string "Further than that.$"

TheCore_Text_MaelisSoBeIt:
	.string "MAELIS: ...So be it.\p"
	.string "A grave, then. A real one, this\n"
	.string "time. With names on it.$"

TheCore_Text_BurnEnding:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}That night the COVENANT lights the\n"
	.string "old coolant lines.\p"
	.string "The crater burns white until dawn.\p"
	.string "When the ash settles, the CORE is\n"
	.string "gone. So are the last of HALCYON's\l"
	.string "walls.\p"
	.string "There's nothing left to seal. Only\n"
	.string "room for something new.$"

TheCore_Text_SealEnding:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}At noon the concrete is poured,\n"
	.string "with the whole city watching.\p"
	.string "On top, the people carve the names\n"
	.string "of all four hundred and twelve.\p"
	.string "Your mother's name is the first\n"
	.string "one. Your father's is the second.$"

TheCore_Text_TheEnd:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ASHEN REQUIEM\n"
	.string "THE END. Thank you for playing!$"

TheCore_Text_MaelisBurned:
	.string "MAELIS: Look at the ash, CHAMPION.\p"
	.string "For the first time, it's falling\n"
	.string "on something new.$"

TheCore_Text_MaelisSealed:
	.string "MAELIS: The names are still warm\n"
	.string "from the chisel.\p"
	.string "Go and live, CHAMPION. That's what\n"
	.string "they would have wanted.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

TheCore_EventScript_Survivor_Burn::
	msgbox TheCore_Text_SurvivorBurn, MSGBOX_NPC
	end

TheCore_EventScript_Survivor_Seal::
	msgbox TheCore_Text_SurvivorSeal, MSGBOX_NPC
	end

TheCore_Text_SurvivorBurn:
	.string "SURVIVOR: The fire took the CORE\n"
	.string "and the walls with it. There's\l"
	.string "nothing left to hate. That's\l"
	.string "harder.$"

TheCore_Text_SurvivorSeal:
	.string "SURVIVOR: I've read every name on\n"
	.string "the stone. Took me three days.\p"
	.string "I knew fifty-one of them.$"


TheCore_OnTransition:
	call TheCore_OnTransitionTitan
	clearflag FLAG_HIDE_CORE_HALCYON_CREWS
	clearflag FLAG_HIDE_CORE_COVENANT
	setflag FLAG_HIDE_CORE_MEMORIAL
	setflag FLAG_HIDE_CORE_PILGRIM
	goto_if_set FLAG_REQUIEM_BURN, TheCore_EventScript_TransitionBurn
	goto_if_set FLAG_REQUIEM_SEAL, TheCore_EventScript_TransitionSeal
	end

TheCore_EventScript_TransitionBurn::
	setflag FLAG_HIDE_CORE_HALCYON_CREWS
	clearflag FLAG_HIDE_CORE_PILGRIM
	end

TheCore_EventScript_TransitionSeal::
	setflag FLAG_HIDE_CORE_COVENANT
	clearflag FLAG_HIDE_CORE_MEMORIAL
	end

TheCore_EventScript_Memorial::
	lockall
	special BufferPlayerSurname
	msgbox TheCore_Text_Memorial, MSGBOX_DEFAULT
	call EventScript_AshenNamesCore   @ names412
	releaseall
	end

TheCore_EventScript_Pilgrim::
	lock
	faceplayer
	msgbox TheCore_Text_Pilgrim, MSGBOX_DEFAULT
	call EventScript_AshenNamesCore   @ names412
	release
	end

TheCore_Text_Memorial:
	.string "IN MEMORY OF THE FOUR HUNDRED AND\n"
	.string "TWELVE OF CINDERHALL.\p"
	.string "WE SEALED IT. WE DID NOT FORGET.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The first two names on the stone\n"
	.string "end in {STR_VAR_1}. Your mom's and\l"
	.string "your dad's.$"

TheCore_Text_Pilgrim:
	.string "COVENANT PILGRIM: Each of us\n"
	.string "carries a handful of ash north\l"
	.string "from here.\p"
	.string "One for every hearth in NEW\n"
	.string "CINDERHALL.$"

@ <<< requiem towns

@ >>> raid (tools/ashen/gen_strays.py)
TheCore_OnTransitionTitan::
	special AshenRaidPrepare
	goto_if_lt VAR_ASHEN_STORY, 39, TheCore_OnTransitionTitanHide
	goto_if_eq VAR_RESULT, FALSE, TheCore_OnTransitionTitanHide
	clearflag FLAG_TEMP_17
	return
TheCore_OnTransitionTitanHide::
	setflag FLAG_TEMP_17
	return

TheCore_EventScript_Titan::
	lock
	special AshenRaidPrepare
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	msgbox TheCore_Text_TitanLook, MSGBOX_DEFAULT
	waitmoncry
	msgbox TheCore_Text_TitanAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheCore_EventScript_TitanNo
	setwildbattle SPECIES_TYRANITAR, 80
	special AshenRaidSetupMon
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 1, 1, 1
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, TheCore_EventScript_TitanBeaten
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, TheCore_EventScript_TitanBeaten
	msgbox TheCore_Text_TitanStill, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_TitanBeaten::
	special AshenRaidWin
	copyvar VAR_0x8009, VAR_RESULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CORE_TITAN
	setflag FLAG_TEMP_17
	fadescreen FADE_FROM_BLACK
	msgbox TheCore_Text_TitanAfter, MSGBOX_DEFAULT
	giveitem ITEM_MOLTEN_ASH_CANDY, 2
	giveitem ITEM_BOTTLE_CAP
	buffernumberstring STR_VAR_2, VAR_0x8009
	msgbox TheCore_Text_TitanCount, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenTitanEvery5
	goto_if_eq VAR_RESULT, FALSE, TheCore_EventScript_TitanEnd
	giveitem ITEM_GOLD_BOTTLE_CAP
TheCore_EventScript_TitanEnd::
	release
	end

TheCore_EventScript_TitanNo::
	msgbox TheCore_Text_TitanNo, MSGBOX_DEFAULT
	release
	end

TheCore_Text_TitanLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A {STR_VAR_1}, twice the size it\n"
	.string "has any right to be. It has been\l"
	.string "lying in the Core's heat for\l"
	.string "days, and the heat has gone into\l"
	.string "it.$"

TheCore_Text_TitanAsk:
	.string "It turns, slowly, to look at you.\n"
	.string "Fight it?$"

TheCore_Text_TitanStill:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The {STR_VAR_1} settles back into\n"
	.string "the heat. It isn't going\l"
	.string "anywhere. Not this week.$"

TheCore_Text_TitanAfter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The heat goes out of the rock\n"
	.string "where it lay. Something glints in\l"
	.string "the ash.$"

TheCore_Text_TitanCount:
	.string "Titans brought down at the Core:\n"
	.string "{STR_VAR_2}.\p"
	.string "Another will come when the week\n"
	.string "turns.$"

TheCore_Text_TitanNo:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You back away. It watches you go.$"

@ <<< raid

@ >>> ashfall (tools/ashen/gen_strays.py)
TheCore_EventScript_SurvivorAshfall::
	msgbox TheCore_Text_SurvivorAshfall, MSGBOX_NPC
	end

TheCore_Text_SurvivorAshfall:
	.string "SURVIVOR: I come up here on the\n"
	.string "day. I read the names until the\l"
	.string "sun comes up.$"

@ <<< ashfall
