@ Ashen Requiem: Gym 1, Dex Harrow's flooded shipyard. The roof is gone, so it rains inside.

SaltgateDocks_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SaltgateDocks_Gym_OnTransition
	.byte 0

@ Saves from before the leader's defeat script stood the dockhands down: do it on entry once the badge is won.
SaltgateDocks_Gym_OnTransition:
	call_if_set FLAG_BADGE01_GET, SaltgateDocks_Gym_EventScript_StandDown
	end

SaltgateDocks_Gym_EventScript_StandDown::
	settrainerflag TRAINER_DOCKHAND_MAEVE
	settrainerflag TRAINER_DOCKHAND_OTTO
	return

SaltgateDocks_Gym_EventScript_Dex::
	goto_if_ge VAR_ASHEN_STORY, 39, SaltgateDocks_Gym_EventScript_DexPostgame
	trainerbattle_single TRAINER_DEX_HARROW_1, SaltgateDocks_Gym_Text_DexIntro, SaltgateDocks_Gym_Text_DexDefeat, SaltgateDocks_Gym_EventScript_DexDefeated, NO_MUSIC
	goto_if_unset FLAG_RECEIVED_TM_WATER_PULSE, SaltgateDocks_Gym_EventScript_GiveWaterPulse
	msgbox SaltgateDocks_Gym_Text_DexPostBattle, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Gym_EventScript_DexDefeated::
	setvar VAR_0x8004, 1
	special AshenShowBadgePopup
	message SaltgateDocks_Gym_Text_ReceivedTideBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox SaltgateDocks_Gym_Text_TideBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_DOCKHAND_MAEVE
	settrainerflag TRAINER_DOCKHAND_OTTO
	setflag FLAG_DEFEATED_SALTGATE_GYM
	setflag FLAG_BADGE01_GET
	setvar VAR_SALTGATE_STATE, 1
	setvar VAR_ASHEN_STORY, 4
	msgbox SaltgateDocks_Gym_Text_DexNav, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message SaltgateDocks_Gym_Text_ReceivedDexNav
	waitfanfare
	waitmessage
	setflag FLAG_DEXNAV_GET
	msgbox SaltgateDocks_Gym_Text_DexNavInfo, MSGBOX_DEFAULT
	goto SaltgateDocks_Gym_EventScript_GiveWaterPulse
	end

SaltgateDocks_Gym_EventScript_GiveWaterPulse::
	giveitem ITEM_TM_WATER_PULSE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_WATER_PULSE
	msgbox SaltgateDocks_Gym_Text_ExplainWaterPulse, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Gym_EventScript_Maeve::
	trainerbattle_single TRAINER_DOCKHAND_MAEVE, SaltgateDocks_Gym_Text_MaeveIntro, SaltgateDocks_Gym_Text_MaeveDefeat
	msgbox SaltgateDocks_Gym_Text_MaevePost, MSGBOX_AUTOCLOSE
	end

SaltgateDocks_Gym_EventScript_Otto::
	trainerbattle_single TRAINER_DOCKHAND_OTTO, SaltgateDocks_Gym_Text_OttoIntro, SaltgateDocks_Gym_Text_OttoDefeat
	msgbox SaltgateDocks_Gym_Text_OttoPost, MSGBOX_AUTOCLOSE
	end

SaltgateDocks_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE01_GET, SaltgateDocks_Gym_EventScript_StatueBeaten
	msgbox SaltgateDocks_Gym_Text_Statue, MSGBOX_SIGN
	end

SaltgateDocks_Gym_EventScript_StatueBeaten::
	msgbox SaltgateDocks_Gym_Text_StatueBeaten, MSGBOX_SIGN
	end

SaltgateDocks_Gym_Text_DexIntro:
	.string "DEX: Cleared my piers, did you.\n"
	.string "That's more than HALCYON's done\l"
	.string "in eight years.\p"
	.string "Rain hasn't stopped falling in\n"
	.string "here since the CORE went.\p"
	.string "My POKéMON learned to love it.\n"
	.string "Let's see if yours can swim.$"

SaltgateDocks_Gym_Text_DexDefeat:
	.string "Ha! Sunk by a newcomer.\n"
	.string "Ilse picked a good one.$"

SaltgateDocks_Gym_Text_ReceivedTideBadge:
	.string "{PLAYER} received the TIDE BADGE\n"
	.string "from DEX HARROW.$"

SaltgateDocks_Gym_Text_TideBadgeInfo:
	.string "DEX: The TIDE BADGE.\n"
	.string "HALCYON's guards will let you\l"
	.string "through the north gate with it.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 20 now, too.$"

SaltgateDocks_Gym_Text_DexNav:
	.string "And take this. Dockmaster's\n"
	.string "tracker. Finds what's hiding in\l"
	.string "the grass and the ash.$"

SaltgateDocks_Gym_Text_ReceivedDexNav:
	.string "{PLAYER} received the DEXNAV!$"

SaltgateDocks_Gym_Text_DexNavInfo:
	.string "It's in your menu now. Use it\n"
	.string "where wild POKéMON live.$"

SaltgateDocks_Gym_Text_ExplainWaterPulse:
	.string "DEX: That TM's WATER PULSE.\n"
	.string "Hits hard, and it can leave the\l"
	.string "target too dizzy to fight straight.\p"
	.string "Now go on. RUSTLINE's waiting,\n"
	.string "and it's worse off than we are.$"

SaltgateDocks_Gym_Text_DexPostBattle:
	.string "DEX: The rail yards up north used\n"
	.string "to feed this whole harbor.\p"
	.string "Now HALCYON's clearing them out.\n"
	.string "Keep your eyes open up there.$"

SaltgateDocks_Gym_Text_MaeveIntro:
	.string "Dex takes nobody's challenge\n"
	.string "without testing them first!$"

SaltgateDocks_Gym_Text_MaeveDefeat:
	.string "Washed out!$"

SaltgateDocks_Gym_Text_MaevePost:
	.string "Swift Swim gets scary in this\n"
	.string "rain. Hit Dex's ace fast.$"

SaltgateDocks_Gym_Text_OttoIntro:
	.string "Eight years of rain in here.\n"
	.string "My boots never dried!$"

SaltgateDocks_Gym_Text_OttoDefeat:
	.string "Sunk like an anchor.$"

SaltgateDocks_Gym_Text_OttoPost:
	.string "Grass and Electric moves cut\n"
	.string "through water. Just saying.$"

SaltgateDocks_Gym_Text_Statue:
	.string "SALTGATE DOCKS POKéMON GYM\p"
	.string "LEADER: DEX HARROW. “We stayed\n"
	.string "when the ferries stopped.”$"

SaltgateDocks_Gym_Text_StatueBeaten:
	.string "SALTGATE DOCKS POKéMON GYM\p"
	.string "LEADER: DEX HARROW\p"
	.string "Scratched under it with a knife:\n"
	.string "{PLAYER} BEAT DEX. RAINING.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
SaltgateDocks_Gym_EventScript_DexPostgame::
	lock
	faceplayer
	msgbox SaltgateDocks_Gym_Text_DexPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, SaltgateDocks_Gym_EventScript_DexPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_Gym_EventScript_DexPostgameSeal
	goto SaltgateDocks_Gym_EventScript_DexRematchAsk
	end

SaltgateDocks_Gym_EventScript_DexPostgameBurn::
	msgbox SaltgateDocks_Gym_Text_DexPostgameBurn, MSGBOX_DEFAULT
	return

SaltgateDocks_Gym_EventScript_DexPostgameSeal::
	msgbox SaltgateDocks_Gym_Text_DexPostgameSeal, MSGBOX_DEFAULT
	return

SaltgateDocks_Gym_EventScript_DexRematchAsk::
	msgbox SaltgateDocks_Gym_Text_DexRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SaltgateDocks_Gym_EventScript_DexRematchNo
	cleartrainerflag TRAINER_DEX_REMATCH
	trainerbattle_single TRAINER_DEX_REMATCH, SaltgateDocks_Gym_Text_DexRematchIntro, SaltgateDocks_Gym_Text_DexRematchDefeat, SaltgateDocks_Gym_EventScript_DexRematchWon, NO_MUSIC
	release
	end

SaltgateDocks_Gym_EventScript_DexRematchNo::
	msgbox SaltgateDocks_Gym_Text_DexRematchNo, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Gym_EventScript_DexRematchWon::
	msgbox SaltgateDocks_Gym_Text_DexRematchWon, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Gym_Text_DexRematchAsk:
	.string "DEX: My crew's grown up since our\nfirst fight. Want to see?$"

SaltgateDocks_Gym_Text_DexRematchIntro:
	.string "DEX: Batten down! Here comes\nthe storm!$"

SaltgateDocks_Gym_Text_DexRematchDefeat:
	.string "DEX: Washed out, again!$"

SaltgateDocks_Gym_Text_DexRematchNo:
	.string "DEX: Tide'll still be here\ntomorrow.$"

SaltgateDocks_Gym_Text_DexRematchWon:
	.string "DEX: Come back when it rains.\nWe're better in the rain.$"

SaltgateDocks_Gym_Text_DexPostgame:
	.string "DEX: Champion! Still smells like\nrain in here, doesn't it?$"

SaltgateDocks_Gym_Text_DexPostgameBurn:
	.string "DEX: Ash on the water again. The\nferries run full anyway.\pHalf the city wants out. The other\nhalf wants in, to see it burn.$"

SaltgateDocks_Gym_Text_DexPostgameSeal:
	.string "DEX: First ferry full of tourists\ndocked this morning.\pTourists! In SALTGATE! I nearly\nfell off the pier.$"

@ <<< postgame rematch
