@ Ashen Requiem: Gym 4, Bram Holloway (Fire), 1F. Lavaridge gym layout: buried trainers, holes drop to B1F.
@ WEATHER_DROUGHT on both floors gives harsh sunlight in battle. Trainer scripts for both floors live here.

TheKiln_Gym_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TheKiln_Gym_1F_OnTransition
	.byte 0

TheKiln_Gym_1F_OnTransition:
	call TheKiln_Gym_1F_EventScript_SetTrainerTempVars
	call TheKiln_Gym_1F_EventScript_CheckBuryTrainers
	end

TheKiln_Gym_1F_EventScript_SetTrainerTempVars::
	setvar VAR_TEMP_B, 0
	setvar VAR_TEMP_C, 0
	setvar VAR_TEMP_D, 0
	setvar VAR_TEMP_E, 0
	goto_if_defeated TRAINER_KILN_GYM_COLE, TheKiln_Gym_1F_EventScript_TempVar1
	setvar VAR_TEMP_B, 1
TheKiln_Gym_1F_EventScript_TempVar1::
	goto_if_defeated TRAINER_KILN_GYM_GERALD, TheKiln_Gym_1F_EventScript_TempVar2
	setvar VAR_TEMP_C, 1
TheKiln_Gym_1F_EventScript_TempVar2::
	goto_if_defeated TRAINER_KILN_GYM_AXLE, TheKiln_Gym_1F_EventScript_TempVar3
	setvar VAR_TEMP_D, 1
TheKiln_Gym_1F_EventScript_TempVar3::
	goto_if_defeated TRAINER_KILN_GYM_DANIELLE, TheKiln_Gym_1F_EventScript_EndTempVars
	setvar VAR_TEMP_E, 1
TheKiln_Gym_1F_EventScript_EndTempVars::
	return

TheKiln_Gym_1F_EventScript_CheckBuryTrainers::
	goto_if_defeated TRAINER_KILN_GYM_COLE, TheKiln_Gym_1F_EventScript_Bury1
	setobjectmovementtype LOCALID_KILN_GYM_COLE, MOVEMENT_TYPE_BURIED
TheKiln_Gym_1F_EventScript_Bury1::
	goto_if_defeated TRAINER_KILN_GYM_GERALD, TheKiln_Gym_1F_EventScript_Bury2
	setobjectmovementtype LOCALID_KILN_GYM_GERALD, MOVEMENT_TYPE_BURIED
TheKiln_Gym_1F_EventScript_Bury2::
	goto_if_defeated TRAINER_KILN_GYM_AXLE, TheKiln_Gym_1F_EventScript_Bury3
	setobjectmovementtype LOCALID_KILN_GYM_AXLE, MOVEMENT_TYPE_BURIED
TheKiln_Gym_1F_EventScript_Bury3::
	goto_if_defeated TRAINER_KILN_GYM_DANIELLE, TheKiln_Gym_1F_EventScript_EndBury
	setobjectmovementtype LOCALID_KILN_GYM_DANIELLE, MOVEMENT_TYPE_BURIED
TheKiln_Gym_1F_EventScript_EndBury::
	return

TheKiln_Gym_EventScript_CheckTrainerScript1F::
	call TheKiln_Gym_1F_EventScript_SetTrainerTempVars
	release
	special ShouldTryGetTrainerScript
	goto_if_eq VAR_RESULT, 1, EventScript_GotoTrainerScript
	end

TheKiln_Gym_EventScript_CheckTrainerScriptB1F::
	call TheKiln_Gym_B1F_EventScript_SetTrainerTempVars
	release
	special ShouldTryGetTrainerScript
	goto_if_eq VAR_RESULT, 1, EventScript_GotoTrainerScript
	end

@ ---------------- Bram (story 14 -> 15) ----------------
TheKiln_Gym_EventScript_Bram::
	call_if_ge VAR_ASHEN_STORY, 39, TheKiln_Gym_EventScript_GiveToolsLate
	goto_if_ge VAR_ASHEN_STORY, 39, TheKiln_Gym_1F_EventScript_BramPostgame
	trainerbattle_single TRAINER_BRAM_HOLLOWAY_1, TheKiln_Gym_Text_BramIntro, TheKiln_Gym_Text_BramDefeat, TheKiln_Gym_EventScript_BramDefeated, NO_MUSIC
	goto_if_unset FLAG_RECEIVED_TM_OVERHEAT, TheKiln_Gym_EventScript_GiveOverheat
	call TheKiln_Gym_EventScript_GiveTools
	msgbox TheKiln_Gym_Text_BramPostBattle, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_EventScript_BramDefeated::
	setvar VAR_0x8004, 4
	special AshenShowBadgePopup
	message TheKiln_Gym_Text_ReceivedForgeBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox TheKiln_Gym_Text_ForgeBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_KILN_GYM_AXLE
	settrainerflag TRAINER_KILN_GYM_COLE
	settrainerflag TRAINER_KILN_GYM_DANIELLE
	settrainerflag TRAINER_KILN_GYM_ELI
	settrainerflag TRAINER_KILN_GYM_GERALD
	settrainerflag TRAINER_KILN_GYM_JACE
	settrainerflag TRAINER_KILN_GYM_JEFF
	settrainerflag TRAINER_KILN_GYM_KEEGAN
	setflag FLAG_DEFEATED_KILN_GYM
	setflag FLAG_BADGE04_GET
	setvar VAR_ASHEN_STORY, 15
	setvar VAR_HIGHWAY_STATE, 1
	setflag FLAG_HIDE_GLASS_ROADBLOCK
	goto TheKiln_Gym_EventScript_GiveOverheat
	end

TheKiln_Gym_EventScript_GiveOverheat::
	giveitem ITEM_TM_OVERHEAT
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_OVERHEAT
	msgbox TheKiln_Gym_Text_ExplainOverheat, MSGBOX_DEFAULT
	call TheKiln_Gym_EventScript_GiveTools
	msgbox TheKiln_Gym_Text_BramPostBattle, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_EventScript_Cole::
	trainerbattle_lavaridge LOCALID_KILN_GYM_COLE, TRAINER_KILN_GYM_COLE, TheKiln_Gym_Text_ColeIntro, TheKiln_Gym_Text_ColeDefeat, TheKiln_Gym_EventScript_CheckTrainerScript1F
	msgbox TheKiln_Gym_Text_ColePost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Gerald::
	trainerbattle_lavaridge LOCALID_KILN_GYM_GERALD, TRAINER_KILN_GYM_GERALD, TheKiln_Gym_Text_GeraldIntro, TheKiln_Gym_Text_GeraldDefeat, TheKiln_Gym_EventScript_CheckTrainerScript1F
	msgbox TheKiln_Gym_Text_GeraldPost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Axle::
	trainerbattle_lavaridge LOCALID_KILN_GYM_AXLE, TRAINER_KILN_GYM_AXLE, TheKiln_Gym_Text_AxleIntro, TheKiln_Gym_Text_AxleDefeat, TheKiln_Gym_EventScript_CheckTrainerScript1F
	msgbox TheKiln_Gym_Text_AxlePost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Danielle::
	trainerbattle_lavaridge LOCALID_KILN_GYM_DANIELLE, TRAINER_KILN_GYM_DANIELLE, TheKiln_Gym_Text_DanielleIntro, TheKiln_Gym_Text_DanielleDefeat, TheKiln_Gym_EventScript_CheckTrainerScript1F
	msgbox TheKiln_Gym_Text_DaniellePost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Jace::
	trainerbattle_lavaridge LOCALID_KILN_GYM_JACE, TRAINER_KILN_GYM_JACE, TheKiln_Gym_Text_JaceIntro, TheKiln_Gym_Text_JaceDefeat, TheKiln_Gym_EventScript_CheckTrainerScriptB1F
	msgbox TheKiln_Gym_Text_JacePost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Keegan::
	trainerbattle_lavaridge LOCALID_KILN_GYM_KEEGAN, TRAINER_KILN_GYM_KEEGAN, TheKiln_Gym_Text_KeeganIntro, TheKiln_Gym_Text_KeeganDefeat, TheKiln_Gym_EventScript_CheckTrainerScriptB1F
	msgbox TheKiln_Gym_Text_KeeganPost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Jeff::
	trainerbattle_lavaridge LOCALID_KILN_GYM_JEFF, TRAINER_KILN_GYM_JEFF, TheKiln_Gym_Text_JeffIntro, TheKiln_Gym_Text_JeffDefeat, TheKiln_Gym_EventScript_CheckTrainerScriptB1F
	msgbox TheKiln_Gym_Text_JeffPost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Eli::
	trainerbattle_lavaridge LOCALID_KILN_GYM_ELI, TRAINER_KILN_GYM_ELI, TheKiln_Gym_Text_EliIntro, TheKiln_Gym_Text_EliDefeat, TheKiln_Gym_EventScript_CheckTrainerScriptB1F
	msgbox TheKiln_Gym_Text_EliPost, MSGBOX_AUTOCLOSE
	end

TheKiln_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_KILN_GYM, TheKiln_Gym_EventScript_GuideAfter
	goto_if_ge VAR_ASHEN_STORY, 14, TheKiln_Gym_EventScript_GuideAdvice
	msgbox TheKiln_Gym_Text_GuideBramAway, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_EventScript_GuideAdvice::
	msgbox TheKiln_Gym_Text_GuideAdvice, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_EventScript_GuideAfter::
	msgbox TheKiln_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE04_GET, TheKiln_Gym_EventScript_StatueCertified
	msgbox TheKiln_Gym_Text_Statue, MSGBOX_DEFAULT
	releaseall
	end

TheKiln_Gym_EventScript_StatueCertified::
	msgbox TheKiln_Gym_Text_StatueCertified, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------- text ----------------
TheKiln_Gym_Text_BramIntro:
	.string "BRAM: So. You found it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand BRAM the manifest. He\n"
	.string "reads it twice, very slowly.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}BRAM: CORE RESIDUE. Do not record.\p"
	.string "Eight years I've told my crew the\n"
	.string "furnace was clean. I believed it.\p"
	.string "Tomorrow I read this to all of\n"
	.string "them. Today, I owe you a battle.\p"
	.string "This gym runs hot as the pour,\n"
	.string "kid. Steel comes out of the fire\l"
	.string "stronger, or it doesn't come out.\p"
	.string "Let's see which you are!$"

TheKiln_Gym_Text_BramDefeat:
	.string "BRAM: Ha! Forged, not born.\n"
	.string "You've earned it.$"

TheKiln_Gym_Text_ReceivedForgeBadge:
	.string "{PLAYER} received the FORGE BADGE\n"
	.string "from BRAM HOLLOWAY.$"

TheKiln_Gym_Text_ForgeBadgeInfo:
	.string "BRAM: The FORGE BADGE. Cast in\n"
	.string "my own foundry, back when it\l"
	.string "made things worth making.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 38 now.$"

TheKiln_Gym_Text_ExplainOverheat:
	.string "BRAM: That's OVERHEAT. The\n"
	.string "hottest move I know.\p"
	.string "It burns everything out of the\n"
	.string "user, though. Use it, then get\l"
	.string "out of the fire.$"

TheKiln_Gym_Text_BramPostBattle:
	.string "BRAM: I'm shutting the deep\n"
	.string "furnace. HALCYON can sue me.\p"
	.string "And this manifest is going to\n"
	.string "LANTERNROW. VESPER LANE's people\l"
	.string "print the only paper in the city\l"
	.string "HALCYON doesn't own.\p"
	.string "My crew just dug out the old\n"
	.string "highway, at the north end of the\l"
	.string "GLASSFIELDS. Head west on it.\p"
	.string "And watch yourself. The COVENANT\n"
	.string "preaches on every corner there.$"

TheKiln_Gym_Text_GuideBramAway:
	.string "Yo, challenger!\p"
	.string "BRAM's not taking challenges right\n"
	.string "now. Half his crew is laid up in\l"
	.string "the clinic.\p"
	.string "He's over there with them. Feel\n"
	.string "free to warm up on the trainers!$"

TheKiln_Gym_Text_GuideAdvice:
	.string "Yo, challenger! BRAM's back!\p"
	.string "His trainers hide under the\n"
	.string "cinders, and the floor holes drop\l"
	.string "you to the basement.\p"
	.string "The gym runs in harsh sunlight,\n"
	.string "so FIRE moves hit harder and\l"
	.string "WATER moves fizzle.\p"
	.string "Bring ROCK and GROUND. And\n"
	.string "watch for burns!$"

TheKiln_Gym_Text_GuideAfter:
	.string "You beat BRAM! The crew's going\n"
	.string "to tell this one over the pour\l"
	.string "for years.$"

TheKiln_Gym_Text_Statue:
	.string "THE KILN POKéMON GYM\p"
	.string "Cast in BRAM's foundry from the\n"
	.string "old furnace grate.$"

TheKiln_Gym_Text_StatueCertified:
	.string "THE KILN POKéMON GYM\p"
	.string "A new name is stamped into the\n"
	.string "iron, still warm: {PLAYER}.$"

TheKiln_Gym_Text_ColeIntro:
	.string "Fresh from the slag pile!\n"
	.string "Hot enough for you?$"

TheKiln_Gym_Text_ColeDefeat:
	.string "Cooled right off.$"

TheKiln_Gym_Text_ColePost:
	.string "BRAM buries us in the ash so\n"
	.string "challengers have to sweat.$"

TheKiln_Gym_Text_GeraldIntro:
	.string "Twenty years at the pour. The\n"
	.string "night of the ASHFALL we kept the\l"
	.string "fires lit for the clinic. This is\l"
	.string "nothing!$"

TheKiln_Gym_Text_GeraldDefeat:
	.string "Cracked like a bad casting.$"

TheKiln_Gym_Text_GeraldPost:
	.string "BRAM keeps the gym hot as the\n"
	.string "furnace. Sunlight all day.$"

TheKiln_Gym_Text_AxleIntro:
	.string "Surprise! Bet you didn't see me\n"
	.string "under the cinders!$"

TheKiln_Gym_Text_AxleDefeat:
	.string "Scorched...$"

TheKiln_Gym_Text_AxlePost:
	.string "Every hole in this floor drops\n"
	.string "you somewhere. Learn them.$"

TheKiln_Gym_Text_DanielleIntro:
	.string "I stoke the number two furnace.\n"
	.string "Eight years and it hasn't gone\l"
	.string "out once. Neither will I!$"

TheKiln_Gym_Text_DanielleDefeat:
	.string "You outlasted me.$"

TheKiln_Gym_Text_DaniellePost:
	.string "BRAM took us all in when HALCYON\n"
	.string "closed the other foundries.$"

TheKiln_Gym_Text_JaceIntro:
	.string "Down here in the ash pit, it's my\n"
	.string "heat!$"

TheKiln_Gym_Text_JaceDefeat:
	.string "Fizzled out.$"

TheKiln_Gym_Text_JacePost:
	.string "One wrong hole and you're back\n"
	.string "at the start. Ha!$"

TheKiln_Gym_Text_KeeganIntro:
	.string "Thought you could sneak by?\n"
	.string "The ash talks to me!$"

TheKiln_Gym_Text_KeeganDefeat:
	.string "Gah! Burnt out.$"

TheKiln_Gym_Text_KeeganPost:
	.string "WATER and GROUND moves are what\n"
	.string "BRAM's crew fears most.$"

TheKiln_Gym_Text_JeffIntro:
	.string "Hot floor, hot slag, hot battle!\n"
	.string "BRAM hires tough!$"

TheKiln_Gym_Text_JeffDefeat:
	.string "Ow, ow, ow!$"

TheKiln_Gym_Text_JeffPost:
	.string "BRAM's TORKOAL turns the light\n"
	.string "harsh. Fire hits even harder.$"

TheKiln_Gym_Text_EliIntro:
	.string "I haul coal by day and dig out\n"
	.string "cinders by night. You're next!$"

TheKiln_Gym_Text_EliDefeat:
	.string "Heavy loss.$"

TheKiln_Gym_Text_EliPost:
	.string "BRAM carried my brother out of\n"
	.string "the furnace after the CORE blew.\p"
	.string "He'd carry any one of us.$"


@ Ashen Requiem: HM-free ROCK SMASH and STRENGTH
TheKiln_Gym_EventScript_GiveTools::
	checkitem ITEM_SLEDGEHAMMER
	goto_if_eq VAR_RESULT, TRUE, TheKiln_Gym_EventScript_GiveGloves
	msgbox TheKiln_Gym_Text_BramTools, MSGBOX_DEFAULT
	giveitem ITEM_SLEDGEHAMMER
TheKiln_Gym_EventScript_GiveGloves:
	checkitem ITEM_HAUL_GLOVES
	goto_if_eq VAR_RESULT, TRUE, TheKiln_Gym_EventScript_GiveToolsEnd
	giveitem ITEM_HAUL_GLOVES
	msgbox TheKiln_Gym_Text_ExplainTools, MSGBOX_DEFAULT
TheKiln_Gym_EventScript_GiveToolsEnd:
	@ Ashen Requiem: MINER'S LINE (round 24), a reusable Escape Rope; older saves get it on the next talk
	checkitem ITEM_MINERS_LINE
	goto_if_eq VAR_RESULT, TRUE, TheKiln_Gym_EventScript_GiveLineEnd
	msgbox TheKiln_Gym_Text_BramLine, MSGBOX_DEFAULT
	giveitem ITEM_MINERS_LINE
	msgbox TheKiln_Gym_Text_ExplainLine, MSGBOX_DEFAULT
TheKiln_Gym_EventScript_GiveLineEnd:
	return

TheKiln_Gym_EventScript_GiveToolsLate::
	lock
	faceplayer
	call TheKiln_Gym_EventScript_GiveTools
	return

TheKiln_Gym_Text_BramLine:
	.string "BRAM: One more thing. Every crew\n"
	.string "on the furnace floor carries one.$"

TheKiln_Gym_Text_ExplainLine:
	.string "BRAM: Tie the MINER'S LINE off at\n"
	.string "the way in. If a tunnel or a ruin\l"
	.string "turns on you, haul yourself out.\p"
	.string "It works anywhere a cave rope\n"
	.string "would. It never wears through.$"

TheKiln_Gym_Text_BramTools:
	.string "BRAM: And take these. Foundry\n"
	.string "kit. You'll need it out there.$"

TheKiln_Gym_Text_ExplainTools:
	.string "BRAM: The SLEDGEHAMMER breaks\n"
	.string "cracked rocks. The HAUL GLOVES\l"
	.string "let you shove boulders around.\p"
	.string "Walk up to one and use them.\n"
	.string "No POKéMON needed.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
TheKiln_Gym_1F_EventScript_BramPostgame::
	lock
	faceplayer
	msgbox TheKiln_Gym_1F_Text_BramPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, TheKiln_Gym_1F_EventScript_BramPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, TheKiln_Gym_1F_EventScript_BramPostgameSeal
	goto TheKiln_Gym_1F_EventScript_BramRematchAsk
	end

TheKiln_Gym_1F_EventScript_BramPostgameBurn::
	msgbox TheKiln_Gym_1F_Text_BramPostgameBurn, MSGBOX_DEFAULT
	return

TheKiln_Gym_1F_EventScript_BramPostgameSeal::
	msgbox TheKiln_Gym_1F_Text_BramPostgameSeal, MSGBOX_DEFAULT
	return

TheKiln_Gym_1F_EventScript_BramRematchAsk::
	msgbox TheKiln_Gym_1F_Text_BramRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheKiln_Gym_1F_EventScript_BramRematchNo
	cleartrainerflag TRAINER_BRAM_REMATCH
	trainerbattle_single TRAINER_BRAM_REMATCH, TheKiln_Gym_1F_Text_BramRematchIntro, TheKiln_Gym_1F_Text_BramRematchDefeat, TheKiln_Gym_1F_EventScript_BramRematchWon, NO_MUSIC
	release
	end

TheKiln_Gym_1F_EventScript_BramRematchNo::
	msgbox TheKiln_Gym_1F_Text_BramRematchNo, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_1F_EventScript_BramRematchWon::
	msgbox TheKiln_Gym_1F_Text_BramRematchWon, MSGBOX_DEFAULT
	release
	end

TheKiln_Gym_1F_Text_BramRematchAsk:
	.string "BRAM: Fires are banked high today.\nCare to step into the heat?$"

TheKiln_Gym_1F_Text_BramRematchIntro:
	.string "BRAM: Stoke it! All the way up!$"

TheKiln_Gym_1F_Text_BramRematchDefeat:
	.string "BRAM: Ha! Burned down to\nthe coals!$"

TheKiln_Gym_1F_Text_BramRematchNo:
	.string "BRAM: The furnace waits for\nnobody, but I'll wait for you.$"

TheKiln_Gym_1F_Text_BramRematchWon:
	.string "BRAM: Good heat. Come back and\nforge some more.$"

TheKiln_Gym_1F_Text_BramPostgame:
	.string "BRAM: Champion. The furnace is\nstill burning. Some things should.$"

TheKiln_Gym_1F_Text_BramPostgameBurn:
	.string "BRAM: Every furnace worker in THE\nKILN gets a checkup now. Free.\pHALCYON's paying, by court order.\nTook a fire to get it.$"

TheKiln_Gym_1F_Text_BramPostgameSeal:
	.string "BRAM: The cement crews at the CORE\nwere KILN folk.\pThey sealed it with their own\nhands. Proudest I've ever been.$"

@ <<< postgame rematch
