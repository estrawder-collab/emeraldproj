@ Ashen Requiem: Gym 6, Juno and Tal (Electric, double battle). Rustboro gym layout; Electric Terrain from the
@ twins' Starting Status. Story 22: battle (after the tower). Badge -> story 23.

Brineworks_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Brineworks_Gym_OnTransition
	.byte 0

@ Postgame (story 39): the twins hand the gym to WREN and go to run the Purification Tower.
Brineworks_Gym_OnTransition:
	setflag FLAG_HIDE_BRINE_GYM_WREN
	clearflag FLAG_HIDE_BRINE_GYM_TWINS
	goto_if_lt VAR_ASHEN_STORY, 39, Brineworks_Gym_EventScript_TransitionEnd
	clearflag FLAG_HIDE_BRINE_GYM_WREN
	setflag FLAG_HIDE_BRINE_GYM_TWINS
Brineworks_Gym_EventScript_TransitionEnd:
	end

@ ---------------- postgame: WREN, gym leader (rematch any time) ----------------
Brineworks_Gym_EventScript_Wren::
	lock
	faceplayer
	@ the RAFT came from street Wren after badge 6; she's in the gym now, so a player who never took it gets it here
	checkitem ITEM_RAFT
	call_if_eq VAR_RESULT, FALSE, Brineworks_Gym_EventScript_WrenRaft
	goto_if_set FLAG_DEFEATED_WREN_GYM, Brineworks_Gym_EventScript_WrenRematch
	msgbox Brineworks_Gym_Text_WrenHello, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Brineworks_Gym_EventScript_WrenBurn
	call_if_set FLAG_REQUIEM_SEAL, Brineworks_Gym_EventScript_WrenSeal
	trainerbattle_single TRAINER_WREN_1, Brineworks_Gym_Text_WrenIntro, Brineworks_Gym_Text_WrenDefeat, Brineworks_Gym_EventScript_WrenDefeated, NO_MUSIC
	release
	end

Brineworks_Gym_EventScript_WrenRaft::
	msgbox Brineworks_Gym_Text_WrenRaft, MSGBOX_DEFAULT
	giveitem ITEM_RAFT
	msgbox Brineworks_Text_ExplainRaft, MSGBOX_DEFAULT
	return

Brineworks_Gym_EventScript_WrenBurn::
	msgbox Brineworks_Gym_Text_WrenBurn, MSGBOX_DEFAULT
	return

Brineworks_Gym_EventScript_WrenSeal::
	msgbox Brineworks_Gym_Text_WrenSeal, MSGBOX_DEFAULT
	return

Brineworks_Gym_EventScript_WrenDefeated::
	msgbox Brineworks_Gym_Text_WrenPrize, MSGBOX_DEFAULT
	giveitem ITEM_MASTER_BALL
	setflag FLAG_DEFEATED_WREN_GYM
	msgbox Brineworks_Gym_Text_WrenAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_WrenRematch::
	msgbox Brineworks_Gym_Text_WrenRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Brineworks_Gym_EventScript_WrenNoRematch
	cleartrainerflag TRAINER_WREN_1
	trainerbattle_single TRAINER_WREN_1, Brineworks_Gym_Text_WrenRematchIntro, Brineworks_Gym_Text_WrenRematchDefeat, Brineworks_Gym_EventScript_WrenRematchDone, NO_MUSIC
	release
	end

Brineworks_Gym_EventScript_WrenNoRematch::
	msgbox Brineworks_Gym_Text_WrenNoRematch, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_WrenRematchDone::
	msgbox Brineworks_Gym_Text_WrenRematchAfter, MSGBOX_DEFAULT
	release
	end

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
	goto_if_ge VAR_ASHEN_STORY, 39, Brineworks_Gym_EventScript_GuidePostgame
	msgbox Brineworks_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

Brineworks_Gym_EventScript_GuidePostgame::
	msgbox Brineworks_Gym_Text_GuidePostgame, MSGBOX_DEFAULT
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
	.string "gangs on the sea wall are talking\l"
	.string "about it.$"

Brineworks_Gym_Text_Statue:
	.string "BRINEWORKS POKéMON GYM\p"
	.string "Wired to the old CORE line. Don't\n"
	.string "lick it.$"

Brineworks_Gym_Text_StatueCertified:
	.string "BRINEWORKS POKéMON GYM\p"
	.string "Scrawled in marker by two hands:\n"
	.string "{PLAYER} BEAT US. BOTH OF US.$"

Brineworks_Gym_Text_JoshIntro:
	.string "Feel that hum in the floor? The\n"
	.string "twins wired this gym off the old\l"
	.string "CORE line!$"

Brineworks_Gym_Text_JoshDefeat:
	.string "Short circuit!$"

Brineworks_Gym_Text_JoshPost:
	.string "The whole floor is ELECTRIC\n"
	.string "TERRAIN. Sleep won't work here.$"

Brineworks_Gym_Text_TommyIntro:
	.string "I play guitar on the sea wall for\n"
	.string "the dock crews. My POKéMON play\l"
	.string "louder!$"

Brineworks_Gym_Text_TommyDefeat:
	.string "Feedback overload...$"

Brineworks_Gym_Text_TommyPost:
	.string "The twins plug their amps into\n"
	.string "the plant's backup generator.$"

Brineworks_Gym_Text_MarcIntro:
	.string "GROUND types fear nothing in the\n"
	.string "BRINEWORKS! Too bad mine are\l"
	.string "ELECTRIC!$"

Brineworks_Gym_Text_MarcDefeat:
	.string "Grounded, me...$"

Brineworks_Gym_Text_MarcPost:
	.string "JUNO and TAL fight as a pair.\n"
	.string "Break one, and the other wobbles.$"


@ ---------------- postgame text ----------------
Brineworks_Gym_Text_WrenHello:
	.string "WREN: {PLAYER}! Took you long\n"
	.string "enough!\p"
	.string "JUNO and TAL handed me the keys\n"
	.string "and went to run the PURIFICATION\l"
	.string "TOWER. Clean water comes first.\p"
	.string "So now I'm a GYM LEADER. Official!\n"
	.string "I've got a sign and everything!$"

Brineworks_Gym_Text_WrenBurn:
	.string "WREN: Ash is still coming down\n"
	.string "from the CORE fire.\p"
	.string "Everybody's digging through the\n"
	.string "ruins for something to keep.\l"
	.string "Finally, a city that gets me!$"

Brineworks_Gym_Text_WrenSeal:
	.string "WREN: Since they sealed the CORE,\n"
	.string "nobody's selling scrap anymore.\p"
	.string "They're building with it.\n"
	.string "New roofs out of old car doors!$"

Brineworks_Gym_Text_WrenIntro:
	.string "WREN: Every POKéMON on my team,\n"
	.string "I found on a scrapheap.\p"
	.string "Turns out junk fights back!\n"
	.string "Finders keepers, {PLAYER}!$"

Brineworks_Gym_Text_WrenDefeat:
	.string "WREN: Aw, scrap!\p"
	.string "...Okay. That was a really good\n"
	.string "fight.$"

Brineworks_Gym_Text_WrenPrize:
	.string "WREN: Know what I found in the\n"
	.string "SPIRE, the night of the fire?\p"
	.string "This. I was saving it for\n"
	.string "something important.\p"
	.string "You're the most important thing\n"
	.string "I ever found. Don't make it weird.$"

Brineworks_Gym_Text_WrenAfter:
	.string "WREN: Come back any time. My\n"
	.string "team's still growing, and I want\l"
	.string "a rematch!$"

Brineworks_Gym_Text_WrenRematchAsk:
	.string "WREN: Back for more?\n"
	.string "Same rules: finders keepers!$"

Brineworks_Gym_Text_WrenNoRematch:
	.string "WREN: Chicken! Ha! Come back\n"
	.string "when you're ready.$"

Brineworks_Gym_Text_WrenRematchIntro:
	.string "WREN: I've been training all week.\n"
	.string "This time the junk wins!$"

Brineworks_Gym_Text_WrenRematchDefeat:
	.string "WREN: Scrap! Again!$"

Brineworks_Gym_Text_WrenRematchAfter:
	.string "WREN: Next time I'm finding\n"
	.string "something BIGGER.$"

Brineworks_Gym_Text_GuidePostgame:
	.string "Hey, champ! New management!\p"
	.string "WREN's team is all scrapheap\n"
	.string "finds. Poison, Dark, a POKéMON\l"
	.string "living in a washing machine...\p"
	.string "Lots of tricks. Expect burns,\n"
	.string "screens and stolen items.\p"
	.string "And WREN doesn't run out of\n"
	.string "rematches!$"

Brineworks_Gym_Text_WrenRaft:
	.string "WREN: Wait, you never took the raft?\n"
	.string "I built it for you! Here. Don't\l"
	.string "make me chase you down again.$"

