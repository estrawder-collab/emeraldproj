@ Ashen Requiem: Gym 5, Vesper Lane (Psychic), own floor plan (tools/ashen/gen_gym_lanternrow.py). Colored floor switches move the statues
@ (map-agnostic rotating tile puzzle). Psychic Terrain comes from Vesper's Starting Status.
@ Story 17: battle. 18: badge, then the reading warps to MAP_CORE_MEMORY. 19: back here, Vesper's aftermath (-> 20).

Lanternrow_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_Gym_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Lanternrow_Gym_OnFrame
	.byte 0

Lanternrow_Gym_OnTransition:
	setflag FLAG_TEMP_HIDE_FOLLOWER @ statues move around; a follower would collide
	end

Lanternrow_Gym_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 19, Lanternrow_Gym_EventScript_AfterReading
	.2byte 0

@ ---------------- Vesper ----------------
Lanternrow_Gym_EventScript_Vesper::
	goto_if_ge VAR_ASHEN_STORY, 39, Lanternrow_Gym_EventScript_VesperPostgame
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 17, Lanternrow_Gym_EventScript_VesperNotYet
	goto_if_set FLAG_DEFEATED_LANTERNROW_GYM, Lanternrow_Gym_EventScript_VesperAfter
	trainerbattle_single TRAINER_VESPER_LANE_1, Lanternrow_Gym_Text_VesperIntro, Lanternrow_Gym_Text_VesperDefeat, Lanternrow_Gym_EventScript_VesperDefeated, NO_MUSIC
	goto Lanternrow_Gym_EventScript_VesperAfter
	end

Lanternrow_Gym_EventScript_VesperNotYet::
	msgbox Lanternrow_Gym_Text_VesperNotYet, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_VesperAfter::
	goto_if_unset FLAG_RECEIVED_TM_CALM_MIND, Lanternrow_Gym_EventScript_GiveCalmMind
	msgbox Lanternrow_Gym_Text_VesperPostBattle, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_VesperDefeated::
	setvar VAR_0x8004, 5
	special AshenShowBadgePopup
	message Lanternrow_Gym_Text_ReceivedVeilBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox Lanternrow_Gym_Text_VeilBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_LANTERN_GYM_BLAKE
	settrainerflag TRAINER_LANTERN_GYM_CLIFFORD
	settrainerflag TRAINER_LANTERN_GYM_HANNAH
	settrainerflag TRAINER_LANTERN_GYM_KATHLEEN
	settrainerflag TRAINER_LANTERN_GYM_MACEY
	settrainerflag TRAINER_LANTERN_GYM_MAURA
	settrainerflag TRAINER_LANTERN_GYM_NATE
	settrainerflag TRAINER_LANTERN_GYM_NICHOLAS
	settrainerflag TRAINER_LANTERN_GYM_PRESTON
	settrainerflag TRAINER_LANTERN_GYM_SAMANTHA
	settrainerflag TRAINER_LANTERN_GYM_SYLVIA
	settrainerflag TRAINER_LANTERN_GYM_VIRGIL
	setflag FLAG_DEFEATED_LANTERNROW_GYM
	setflag FLAG_BADGE05_GET
	setvar VAR_ASHEN_STORY, 18
	giveitem ITEM_TM_CALM_MIND
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Gym_EventScript_ReadingAnyway
	setflag FLAG_RECEIVED_TM_CALM_MIND
	msgbox Lanternrow_Gym_Text_ExplainCalmMind, MSGBOX_DEFAULT
	goto Lanternrow_Gym_EventScript_Reading
	end

Lanternrow_Gym_EventScript_ReadingAnyway::
	call Common_EventScript_BagIsFull
	goto Lanternrow_Gym_EventScript_Reading
	end

Lanternrow_Gym_EventScript_GiveCalmMind::
	giveitem ITEM_TM_CALM_MIND
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_CALM_MIND
	msgbox Lanternrow_Gym_Text_ExplainCalmMind, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_Reading::
	msgbox Lanternrow_Gym_Text_VesperReading, MSGBOX_DEFAULT
	closemessage
	playse SE_M_TELEPORT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_CORE_MEMORY, 9, 5
	waitstate
	release
	end

Lanternrow_Gym_EventScript_AfterReading::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	special BufferPlayerSurname
	msgbox Lanternrow_Gym_Text_VesperAfterReading, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ASHEN_STORY, 20
	releaseall
	end

Lanternrow_Gym_EventScript_Apprentice::
	msgbox Lanternrow_Gym_Text_Apprentice, MSGBOX_NPC
	end

@ ---------------- puzzle ----------------
Lanternrow_Gym_EventScript_WarpToEntrance::
	lockall
	warpmossdeepgym MAP_LANTERNROW_GYM, 13, 33
	waitstate
	releaseall
	end

Lanternrow_Gym_EventScript_YellowFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 0
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Lanternrow_Gym_EventScript_BlueFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 1
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Lanternrow_Gym_EventScript_GreenFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 2
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Lanternrow_Gym_EventScript_PurpleFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 3
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Lanternrow_Gym_EventScript_RedFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 4
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

@ ---------------- trainers ----------------
Lanternrow_Gym_EventScript_Preston::
	trainerbattle_single TRAINER_LANTERN_GYM_PRESTON, Lanternrow_Gym_Text_PrestonIntro, Lanternrow_Gym_Text_PrestonDefeat
	msgbox Lanternrow_Gym_Text_PrestonPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Blake::
	trainerbattle_single TRAINER_LANTERN_GYM_BLAKE, Lanternrow_Gym_Text_BlakeIntro, Lanternrow_Gym_Text_BlakeDefeat
	msgbox Lanternrow_Gym_Text_BlakePost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Maura::
	trainerbattle_single TRAINER_LANTERN_GYM_MAURA, Lanternrow_Gym_Text_MauraIntro, Lanternrow_Gym_Text_MauraDefeat
	msgbox Lanternrow_Gym_Text_MauraPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Samantha::
	trainerbattle_single TRAINER_LANTERN_GYM_SAMANTHA, Lanternrow_Gym_Text_SamanthaIntro, Lanternrow_Gym_Text_SamanthaDefeat
	msgbox Lanternrow_Gym_Text_SamanthaPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Virgil::
	trainerbattle_single TRAINER_LANTERN_GYM_VIRGIL, Lanternrow_Gym_Text_VirgilIntro, Lanternrow_Gym_Text_VirgilDefeat
	msgbox Lanternrow_Gym_Text_VirgilPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Hannah::
	trainerbattle_single TRAINER_LANTERN_GYM_HANNAH, Lanternrow_Gym_Text_HannahIntro, Lanternrow_Gym_Text_HannahDefeat
	msgbox Lanternrow_Gym_Text_HannahPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Nate::
	trainerbattle_single TRAINER_LANTERN_GYM_NATE, Lanternrow_Gym_Text_NateIntro, Lanternrow_Gym_Text_NateDefeat
	msgbox Lanternrow_Gym_Text_NatePost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Sylvia::
	trainerbattle_single TRAINER_LANTERN_GYM_SYLVIA, Lanternrow_Gym_Text_SylviaIntro, Lanternrow_Gym_Text_SylviaDefeat
	msgbox Lanternrow_Gym_Text_SylviaPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Clifford::
	trainerbattle_single TRAINER_LANTERN_GYM_CLIFFORD, Lanternrow_Gym_Text_CliffordIntro, Lanternrow_Gym_Text_CliffordDefeat
	msgbox Lanternrow_Gym_Text_CliffordPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Macey::
	trainerbattle_single TRAINER_LANTERN_GYM_MACEY, Lanternrow_Gym_Text_MaceyIntro, Lanternrow_Gym_Text_MaceyDefeat
	msgbox Lanternrow_Gym_Text_MaceyPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Kathleen::
	trainerbattle_single TRAINER_LANTERN_GYM_KATHLEEN, Lanternrow_Gym_Text_KathleenIntro, Lanternrow_Gym_Text_KathleenDefeat
	msgbox Lanternrow_Gym_Text_KathleenPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_Nicholas::
	trainerbattle_single TRAINER_LANTERN_GYM_NICHOLAS, Lanternrow_Gym_Text_NicholasIntro, Lanternrow_Gym_Text_NicholasDefeat
	msgbox Lanternrow_Gym_Text_NicholasPost, MSGBOX_AUTOCLOSE
	end

Lanternrow_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_LANTERNROW_GYM, Lanternrow_Gym_EventScript_GymGuideAfter
	msgbox Lanternrow_Gym_Text_GymGuide, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_GymGuideAfter::
	msgbox Lanternrow_Gym_Text_GymGuideAfter, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE05_GET, Lanternrow_Gym_EventScript_StatueCertified
	msgbox Lanternrow_Gym_Text_Statue, MSGBOX_DEFAULT
	releaseall
	end

Lanternrow_Gym_EventScript_StatueCertified::
	msgbox Lanternrow_Gym_Text_StatueCertified, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------- text ----------------
Lanternrow_Gym_Text_VesperNotYet:
	.string "VESPER: Mm. Sit, little stranger.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She turns one card: a sealed\n"
	.string "envelope.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}VESPER: You carry a letter you\n"
	.string "haven't delivered yet.\p"
	.string "Deliver it. Then come back, and\n"
	.string "I'll read the rest.$"

Lanternrow_Gym_Text_VesperIntro:
	.string "VESPER: The PRESS sent word. A\n"
	.string "HALCYON manifest. How brave.\p"
	.string "If I let them print it, HALCYON\n"
	.string "comes for this street.\p"
	.string "So before I bet my lanterns on\n"
	.string "you, I need to know one thing.\p"
	.string "Do you see clearly? Or do you\n"
	.string "only see what you want to?\p"
	.string "The cards have already told me\n"
	.string "how this ends. Show me anyway.$"

Lanternrow_Gym_Text_VesperDefeat:
	.string "VESPER: ...Exactly as the cards\n"
	.string "said. I hate it when they're\l"
	.string "right.$"

Lanternrow_Gym_Text_ReceivedVeilBadge:
	.string "{PLAYER} received the VEIL BADGE\n"
	.string "from VESPER LANE.$"

Lanternrow_Gym_Text_VeilBadgeInfo:
	.string "VESPER: The VEIL BADGE. It means\n"
	.string "you've seen past one.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 44 now.$"

Lanternrow_Gym_Text_ExplainCalmMind:
	.string "VESPER: CALM MIND. Sharpens the\n"
	.string "mind and steadies the spirit.\p"
	.string "You'll need both for what you're\n"
	.string "about to see.$"

Lanternrow_Gym_Text_VesperReading:
	.string "VESPER: I'll tell the PRESS to\n"
	.string "print. But first, sit.\p"
	.string "You've been chasing a ghost since\n"
	.string "the ferry. Let me show you.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She lays down a single card. It\n"
	.string "is blank, and it is burning.$"

Lanternrow_Gym_Text_VesperAfterReading:
	.string "VESPER: ...Breathe. You're back\n"
	.string "in LANTERNROW.\p"
	.string "That was eight years ago: the\n"
	.string "ASHFALL, the night the CORE died.\p"
	.string "ENGINEER {STR_VAR_1} tried to vent it\n"
	.string "by hand. Somebody upstairs locked\l"
	.string "the safeties and kept it running.\p"
	.string "Your parents weren't the mistake.\n"
	.string "They were the only ones who tried\l"
	.string "to fix it.\p"
	.string "The cards don't show me who held\n"
	.string "the DIRECTOR'S KEY.\p"
	.string "But the COVENANT claims to know.\n"
	.string "And they've taken your rival.\p"
	.string "My people say the robes are\n"
	.string "gathering in the BRINEWORKS, past\l"
	.string "the west road. Gang country.\p"
	.string "I'll tell my lantern-bearers to\n"
	.string "let you through.\p"
	.string "The PRESS prints tonight. Go.\n"
	.string "HALCYON will be angry by morning.$"

Lanternrow_Gym_Text_VesperPostBattle:
	.string "VESPER: The PRESS is printing.\n"
	.string "My lanterns are lit.\p"
	.string "Whatever comes next, LANTERNROW\n"
	.string "chose a side tonight.$"

Lanternrow_Gym_Text_Apprentice:
	.string "I'm VESPER's apprentice. I shuffle\n"
	.string "the cards. That's it so far.\p"
	.string "She says the cards choose who\n"
	.string "reads them. Not the other way.$"

Lanternrow_Gym_Text_GymGuide:
	.string "Yo, challenger!\p"
	.string "VESPER LANE uses PSYCHIC-type\n"
	.string "POKéMON, and her parlor runs on\l"
	.string "PSYCHIC TERRAIN.\p"
	.string "Her PSYCHIC moves hit harder, and\n"
	.string "priority moves won't touch her\l"
	.string "grounded POKéMON.\p"
	.string "Step on the colored floor tiles\n"
	.string "to turn the statues. Good luck!$"

Lanternrow_Gym_Text_GymGuideAfter:
	.string "You beat VESPER! The whole street\n"
	.string "is lighting lanterns for you.$"

Lanternrow_Gym_Text_Statue:
	.string "LANTERNROW POKéMON GYM\p"
	.string "A lantern burns in the statue's\n"
	.string "hands. It has never gone out.$"

Lanternrow_Gym_Text_StatueCertified:
	.string "LANTERNROW POKéMON GYM\p"
	.string "A card is tucked under the\n"
	.string "lantern. VESPER's writing: “{PLAYER}. I\l"
	.string "saw it coming.”$"

Lanternrow_Gym_Text_PrestonIntro:
	.string "The lanterns showed me you'd\n"
	.string "come. Not that you'd win, though.$"

Lanternrow_Gym_Text_PrestonDefeat:
	.string "I misread the flame.$"

Lanternrow_Gym_Text_PrestonPost:
	.string "The statues turn when you step\n"
	.string "on a colored floor switch.$"

Lanternrow_Gym_Text_BlakeIntro:
	.string "VESPER taught me to read the\n"
	.string "lanterns. Yours burns bright.\l"
	.string "Let's see how bright!$"

Lanternrow_Gym_Text_BlakeDefeat:
	.string "Didn't see that one in the flame.$"

Lanternrow_Gym_Text_BlakePost:
	.string "Each switch spins every statue\n"
	.string "of its own color.$"

Lanternrow_Gym_Text_MauraIntro:
	.string "Shh. The cards keep showing the\n"
	.string "same tower, burning. And you.\l"
	.string "Battle!$"

Lanternrow_Gym_Text_MauraDefeat:
	.string "The cards were right about you,\n"
	.string "at least.$"

Lanternrow_Gym_Text_MauraPost:
	.string "VESPER reads three cards for\n"
	.string "everyone. Past, present, future.$"

Lanternrow_Gym_Text_SamanthaIntro:
	.string "Your aura is all soot. Everyone's\n"
	.string "is, in this town. Let me clear\l"
	.string "it!$"

Lanternrow_Gym_Text_SamanthaDefeat:
	.string "Your aura... got brighter.$"

Lanternrow_Gym_Text_SamanthaPost:
	.string "Muddy auras are common in this\n"
	.string "city. It's all the ash.$"

Lanternrow_Gym_Text_VirgilIntro:
	.string "My mind is a locked room. I\n"
	.string "locked it the night the CORE lit\l"
	.string "up the sky. Try the door!$"

Lanternrow_Gym_Text_VirgilDefeat:
	.string "The door's open now...$"

Lanternrow_Gym_Text_VirgilPost:
	.string "Lost? Step on the red tile in\n"
	.string "the corner. It warps you back.$"

Lanternrow_Gym_Text_HannahIntro:
	.string "I dream about the white flash\n"
	.string "every night. Last night, you were\l"
	.string "in it. You lost!$"

Lanternrow_Gym_Text_HannahDefeat:
	.string "Dreams lie, I guess. Good.$"

Lanternrow_Gym_Text_HannahPost:
	.string "VESPER says dreams are just\n"
	.string "letters from the past.$"

Lanternrow_Gym_Text_NateIntro:
	.string "A gentleman never reads another\n"
	.string "man's mail. Or mind. Unless\l"
	.string "HALCYON is paying.$"

Lanternrow_Gym_Text_NateDefeat:
	.string "Quite right. Well played.$"

Lanternrow_Gym_Text_NatePost:
	.string "VESPER's terrain makes PSYCHIC\n"
	.string "moves hit far harder.$"

Lanternrow_Gym_Text_SylviaIntro:
	.string "Hehehe... the four hundred and\n"
	.string "twelve told me your name.$"

Lanternrow_Gym_Text_SylviaDefeat:
	.string "The spirits went quiet... they\n"
	.string "like you.$"

Lanternrow_Gym_Text_SylviaPost:
	.string "Grounded POKéMON can't use\n"
	.string "priority moves in her terrain.$"

Lanternrow_Gym_Text_CliffordIntro:
	.string "I've played cards with VESPER\n"
	.string "since before the ASHFALL. Never\l"
	.string "won once.$"

Lanternrow_Gym_Text_CliffordDefeat:
	.string "Not today either, it seems.$"

Lanternrow_Gym_Text_CliffordPost:
	.string "Her ESPEON reflects status\n"
	.string "moves back at you. Careful.$"

Lanternrow_Gym_Text_MaceyIntro:
	.string "You look like you carry a lot of\n"
	.string "ash on your shoulders. Let me\l"
	.string "take your mind off it!$"

Lanternrow_Gym_Text_MaceyDefeat:
	.string "Okay, that worked on me instead.$"

Lanternrow_Gym_Text_MaceyPost:
	.string "DARK, BUG and GHOST moves hit\n"
	.string "her POKéMON hard.$"

Lanternrow_Gym_Text_KathleenIntro:
	.string "The lanterns flicker when you\n"
	.string "walk past. Interesting...$"

Lanternrow_Gym_Text_KathleenDefeat:
	.string "Now they've gone out.$"

Lanternrow_Gym_Text_KathleenPost:
	.string "HATTERENE is her last card. It\n"
	.string "always is.$"

Lanternrow_Gym_Text_NicholasIntro:
	.string "I counted every step you took\n"
	.string "from the LANTERN PRESS to here.\l"
	.string "Battle me!$"

Lanternrow_Gym_Text_NicholasDefeat:
	.string "I lost count.$"

Lanternrow_Gym_Text_NicholasPost:
	.string "Almost there. VESPER's table is\n"
	.string "just up the stairs.$"

@ >>> postgame rematch (gen_postgame_rematch.py)
Lanternrow_Gym_EventScript_VesperPostgame::
	lock
	faceplayer
	msgbox Lanternrow_Gym_Text_VesperPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Lanternrow_Gym_EventScript_VesperPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, Lanternrow_Gym_EventScript_VesperPostgameSeal
	goto Lanternrow_Gym_EventScript_VesperRematchAsk
	end

Lanternrow_Gym_EventScript_VesperPostgameBurn::
	msgbox Lanternrow_Gym_Text_VesperPostgameBurn, MSGBOX_DEFAULT
	return

Lanternrow_Gym_EventScript_VesperPostgameSeal::
	msgbox Lanternrow_Gym_Text_VesperPostgameSeal, MSGBOX_DEFAULT
	return

Lanternrow_Gym_EventScript_VesperRematchAsk::
	msgbox Lanternrow_Gym_Text_VesperRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_Gym_EventScript_VesperRematchNo
	cleartrainerflag TRAINER_VESPER_REMATCH
	trainerbattle_single TRAINER_VESPER_REMATCH, Lanternrow_Gym_Text_VesperRematchIntro, Lanternrow_Gym_Text_VesperRematchDefeat, Lanternrow_Gym_EventScript_VesperRematchWon, NO_MUSIC
	release
	end

Lanternrow_Gym_EventScript_VesperRematchNo::
	msgbox Lanternrow_Gym_Text_VesperRematchNo, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_EventScript_VesperRematchWon::
	msgbox Lanternrow_Gym_Text_VesperRematchWon, MSGBOX_DEFAULT
	release
	end

Lanternrow_Gym_Text_VesperRematchAsk:
	.string "VESPER: The cards say we fight.\nShall we prove them right?$"

Lanternrow_Gym_Text_VesperRematchIntro:
	.string "VESPER: I already know how this\nends. Do you?$"

Lanternrow_Gym_Text_VesperRematchDefeat:
	.string "VESPER: ...I misread the cards.\nHow delightful.$"

Lanternrow_Gym_Text_VesperRematchNo:
	.string "VESPER: Then the cards lied.\nThey do that.$"

Lanternrow_Gym_Text_VesperRematchWon:
	.string "VESPER: Same time next week.\nThe cards insist.$"

Lanternrow_Gym_Text_VesperPostgame:
	.string "VESPER: I knew you'd come today.\nI drew your card this morning.$"

Lanternrow_Gym_Text_VesperPostgameBurn:
	.string "VESPER: I saw a fire in the cards,\nthat night. I never said whose.\pIt turned out to be the right one.$"

Lanternrow_Gym_Text_VesperPostgameSeal:
	.string "VESPER: The cards keep showing a\ndoor closing.\pA door. Not a coffin. That's the\nbest card in the deck.$"

@ <<< postgame rematch
