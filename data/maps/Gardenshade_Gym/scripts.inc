@ Ashen Requiem: Gym 3, Fern Okonkwo (Grass). Fortree Gym layout; the rotating gates read as trellis doors.
@ src/rotating_gate.c treats MAP_GARDENSHADE_GYM like the Fortree gym. Gates use VAR_TEMP_0 - VAR_TEMP_3.

Gardenshade_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_Gym_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, Gardenshade_Gym_OnWarp
	.byte 0

Gardenshade_Gym_OnTransition:
	special RotatingGate_InitPuzzle
	setflag FLAG_TEMP_HIDE_FOLLOWER @ Hide follower bc of rotating gates
	end

Gardenshade_Gym_OnWarp:
	map_script_2 VAR_TEMP_0, VAR_TEMP_0, Gardenshade_Gym_EventScript_InitRotatingGates
	.2byte 0

Gardenshade_Gym_EventScript_InitRotatingGates::
	special RotatingGate_InitPuzzleAndGraphics
	end

@ ---------------- Fern ----------------
Gardenshade_Gym_EventScript_Fern::
	trainerbattle_single TRAINER_FERN_OKONKWO_1, Gardenshade_Gym_Text_FernIntro, Gardenshade_Gym_Text_FernDefeat, Gardenshade_Gym_EventScript_FernDefeated, NO_MUSIC
	goto_if_unset FLAG_RECEIVED_TM_BULLET_SEED_GARDEN, Gardenshade_Gym_EventScript_GiveBulletSeed
	goto Gardenshade_Gym_EventScript_FernLeaves
	end

Gardenshade_Gym_EventScript_FernDefeated::
	setvar VAR_0x8004, 3
	special AshenShowBadgePopup
	message Gardenshade_Gym_Text_ReceivedThornBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox Gardenshade_Gym_Text_ThornBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_GARDENSHADE_GYM_ASHLEY
	settrainerflag TRAINER_GARDENSHADE_GYM_DARIUS
	settrainerflag TRAINER_GARDENSHADE_GYM_FLINT
	settrainerflag TRAINER_GARDENSHADE_GYM_JARED
	settrainerflag TRAINER_GARDENSHADE_GYM_ROSA
	setflag FLAG_DEFEATED_GARDENSHADE_GYM
	setflag FLAG_BADGE03_GET
	setvar VAR_ASHEN_STORY, 10
	goto Gardenshade_Gym_EventScript_GiveBulletSeed
	end

Gardenshade_Gym_EventScript_GiveBulletSeed::
	giveitem ITEM_TM_BULLET_SEED
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_BULLET_SEED_GARDEN
	msgbox Gardenshade_Gym_Text_ExplainBulletSeed, MSGBOX_DEFAULT
	goto Gardenshade_Gym_EventScript_FernLeaves
	end

Gardenshade_Gym_EventScript_FernLeaves::
	call Gardenshade_Gym_EventScript_GiveMachete
	msgbox Gardenshade_Gym_Text_FernMeetAtLab, MSGBOX_DEFAULT
	closemessage
	@ she stays at her post while you're here and is at the lab once you leave (no vanishing on the spot)
	setflag FLAG_HIDE_GARDEN_GYM_FERN
	clearflag FLAG_HIDE_GARDEN_LAB_FERN
	release
	end

@ ---------------- gym trainers ----------------
Gardenshade_Gym_EventScript_Jared::
	trainerbattle_single TRAINER_GARDENSHADE_GYM_JARED, Gardenshade_Gym_Text_JaredIntro, Gardenshade_Gym_Text_JaredDefeat
	msgbox Gardenshade_Gym_Text_JaredPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_Gym_EventScript_Flint::
	trainerbattle_single TRAINER_GARDENSHADE_GYM_FLINT, Gardenshade_Gym_Text_FlintIntro, Gardenshade_Gym_Text_FlintDefeat
	msgbox Gardenshade_Gym_Text_FlintPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_Gym_EventScript_Ashley::
	trainerbattle_single TRAINER_GARDENSHADE_GYM_ASHLEY, Gardenshade_Gym_Text_AshleyIntro, Gardenshade_Gym_Text_AshleyDefeat
	msgbox Gardenshade_Gym_Text_AshleyPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_Gym_EventScript_Rosa::
	trainerbattle_single TRAINER_GARDENSHADE_GYM_ROSA, Gardenshade_Gym_Text_RosaIntro, Gardenshade_Gym_Text_RosaDefeat
	msgbox Gardenshade_Gym_Text_RosaPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_Gym_EventScript_Darius::
	trainerbattle_single TRAINER_GARDENSHADE_GYM_DARIUS, Gardenshade_Gym_Text_DariusIntro, Gardenshade_Gym_Text_DariusDefeat
	msgbox Gardenshade_Gym_Text_DariusPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_GARDENSHADE_GYM, Gardenshade_Gym_EventScript_GuideAfter
	msgbox Gardenshade_Gym_Text_Guide, MSGBOX_DEFAULT
	release
	end

Gardenshade_Gym_EventScript_GuideAfter::
	msgbox Gardenshade_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE03_GET, Gardenshade_Gym_EventScript_StatueBeaten
	msgbox Gardenshade_Gym_Text_Statue, MSGBOX_SIGN
	end

Gardenshade_Gym_EventScript_StatueBeaten::
	msgbox Gardenshade_Gym_Text_StatueBeaten, MSGBOX_SIGN
	end

@ ---------------- text ----------------
Gardenshade_Gym_Text_FernIntro:
	.string "FERN: You walked here down the\n"
	.string "WITHERED WALK. So you've seen it.\p"
	.string "This gym is the last green place\n"
	.string "in GARDENSHADE. Every plant in it\l"
	.string "grows in soil I carried in by\l"
	.string "hand.\p"
	.string "My POKéMON put down roots, and\n"
	.string "they do not let go.\p"
	.string "Let's see if you can pull them\n"
	.string "up.$"

Gardenshade_Gym_Text_FernDefeat:
	.string "FERN: ...Pulled up, roots and\n"
	.string "all. Well done.$"

Gardenshade_Gym_Text_ReceivedThornBadge:
	.string "{PLAYER} received the THORN BADGE\n"
	.string "from FERN OKONKWO.$"

Gardenshade_Gym_Text_ThornBadgeInfo:
	.string "FERN: The THORN BADGE. Small and\n"
	.string "sharp. Hard to ignore.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 32 now.$"

Gardenshade_Gym_Text_ExplainBulletSeed:
	.string "FERN: That's BULLET SEED. It\n"
	.string "fires a burst of seeds, two to\l"
	.string "five in a row.$"

Gardenshade_Gym_Text_FernMeetAtLab:
	.string "FERN: NADIA told me why you came.\n"
	.string "Not here. Too many ears.\p"
	.string "My lab is the house south of the\n"
	.string "square. Meet me there.$"

Gardenshade_Gym_Text_JaredIntro:
	.string "These trellis gates only turn one\n"
	.string "way. FERN says that's how roots\l"
	.string "grow, too!$"

Gardenshade_Gym_Text_JaredDefeat:
	.string "Turned around... and pruned.$"

Gardenshade_Gym_Text_JaredPost:
	.string "Push a gate and it swings on its\n"
	.string "post. Think before you push.$"

Gardenshade_Gym_Text_FlintIntro:
	.string "My seeds grew in soil FERN\n"
	.string "carried in by the bucket. Hard as\l"
	.string "rock now!$"

Gardenshade_Gym_Text_FlintDefeat:
	.string "Cracked open. Still, they\n"
	.string "sprouted.$"

Gardenshade_Gym_Text_FlintPost:
	.string "FERN keeps the gym floor in\n"
	.string "GRASSY TERRAIN. It heals her\l"
	.string "POKéMON a bit every turn.$"

Gardenshade_Gym_Text_AshleyIntro:
	.string "This gym is the only place in\n"
	.string "GARDENSHADE where flowers still\l"
	.string "bloom. I won't let you trample\l"
	.string "them!$"

Gardenshade_Gym_Text_AshleyDefeat:
	.string "Wilted... but the roots are fine.$"

Gardenshade_Gym_Text_AshleyPost:
	.string "I come here just to smell the\n"
	.string "flowers. Is that silly?$"

Gardenshade_Gym_Text_RosaIntro:
	.string "Outside it smells of smoke. In\n"
	.string "here, it smells sweet. Breathe it\l"
	.string "in!$"

Gardenshade_Gym_Text_RosaDefeat:
	.string "My perfume's gone flat... like\n"
	.string "the town.$"

Gardenshade_Gym_Text_RosaPost:
	.string "FERN's POKéMON love to put\n"
	.string "challengers to sleep. Bring\l"
	.string "something to wake yours up.$"

Gardenshade_Gym_Text_DariusIntro:
	.string "Bugs and plants go together.\n"
	.string "So do bugs and battles!$"

Gardenshade_Gym_Text_DariusDefeat:
	.string "Squashed!$"

Gardenshade_Gym_Text_DariusPost:
	.string "The bugs outside are all gone.\n"
	.string "These are the last ones I could\l"
	.string "find in GARDENSHADE.$"

Gardenshade_Gym_Text_Guide:
	.string "Yo, challenger!\p"
	.string "FERN raises GRASS-type POKéMON,\n"
	.string "and the floor here is always in\l"
	.string "GRASSY TERRAIN.\p"
	.string "Her POKéMON heal every turn,\n"
	.string "so hit hard and hit fast.\p"
	.string "FIRE, FLYING, POISON and BUG\n"
	.string "moves all cut through GRASS.\p"
	.string "Watch out for sleep powder, too.\n"
	.string "Good luck!$"

Gardenshade_Gym_Text_GuideAfter:
	.string "You beat FERN! The whole garden's\n"
	.string "buzzing. Even the soil feels\l"
	.string "lighter.$"

Gardenshade_Gym_Text_Statue:
	.string "GARDENSHADE POKéMON GYM\p"
	.string "The last green place in\n"
	.string "GARDENSHADE. Mind the roots.$"

Gardenshade_Gym_Text_StatueBeaten:
	.string "GARDENSHADE POKéMON GYM\p"
	.string "A seedling in a pot by the\n"
	.string "plaque, labelled in FERN's hand:\l"
	.string "{PLAYER}.$"

@ Ashen Requiem: HM-free CUT
Gardenshade_Gym_EventScript_GiveMachete::
	checkitem ITEM_MACHETE
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_Gym_EventScript_GiveMacheteEnd
	msgbox Gardenshade_Gym_Text_FernMachete, MSGBOX_DEFAULT
	giveitem ITEM_MACHETE
	msgbox Gardenshade_Gym_Text_ExplainMachete, MSGBOX_DEFAULT
Gardenshade_Gym_EventScript_GiveMacheteEnd:
	return

Gardenshade_Gym_Text_FernMachete:
	.string "FERN: One more thing. My mother's\n"
	.string "old pruning blade.\p"
	.string "There's nothing left in this town\n"
	.string "for it to prune. Take it.$"

Gardenshade_Gym_Text_ExplainMachete:
	.string "FERN: The MACHETE cuts down thin\n"
	.string "trees that block your way.\p"
	.string "Just walk up to one and use it.\n"
	.string "No POKéMON needed.$"
