@ Ashen Requiem: Gym 2, Nadia Kurz (Steel). Mauville Gym layout; its barrier puzzle reads as rail switches.
@ Puzzle state reuses the vanilla Mauville gym flag/var (the vanilla gym is unreachable).

Rustline_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Rustline_Gym_OnLoad
	.byte 0

Rustline_Gym_OnLoad:
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_DeactivatePuzzle
	switch VAR_MAUVILLE_GYM_STATE
	case 0, Rustline_Gym_EventScript_UpdateBarriers
	case 1, Rustline_Gym_EventScript_Switch1Pressed
	case 2, Rustline_Gym_EventScript_Switch2Pressed
	case 3, Rustline_Gym_EventScript_Switch3Pressed
	case 4, Rustline_Gym_EventScript_Switch4Pressed
	end

Rustline_Gym_EventScript_UpdateBarriers::
	goto_if_set FLAG_MAUVILLE_GYM_BARRIERS_STATE, Rustline_Gym_EventScript_SetAltBarriers
	end

Rustline_Gym_EventScript_SetAltBarriers::
	setmetatile 3, 11, METATILE_MauvilleGym_RedBeamV1_On, TRUE
	setmetatile 3, 12, METATILE_MauvilleGym_RedBeamV2_On, TRUE
	setmetatile 3, 13, METATILE_MauvilleGym_PoleTop_On, TRUE
	setmetatile 4, 10, METATILE_MauvilleGym_RedBeamH1_On, FALSE
	setmetatile 5, 10, METATILE_MauvilleGym_RedBeamH2_On, FALSE
	setmetatile 4, 11, METATILE_MauvilleGym_RedBeamH3_On, TRUE
	setmetatile 5, 11, METATILE_MauvilleGym_RedBeamH4_On, TRUE
	setmetatile 7, 10, METATILE_MauvilleGym_RedBeamH1_On, FALSE
	setmetatile 8, 10, METATILE_MauvilleGym_RedBeamH2_On, FALSE
	setmetatile 7, 11, METATILE_MauvilleGym_RedBeamH3_On, TRUE
	setmetatile 8, 11, METATILE_MauvilleGym_RedBeamH4_On, TRUE
	setmetatile 4, 13, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 5, 13, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 4, 14, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 5, 14, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	setmetatile 1, 10, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 2, 10, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 1, 11, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 2, 11, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	setmetatile 6, 8, METATILE_MauvilleGym_PoleBottom_On, TRUE
	setmetatile 6, 9, METATILE_MauvilleGym_FloorTile, FALSE
	setmetatile 6, 10, METATILE_MauvilleGym_PoleTop_Off, FALSE
	setmetatile 4, 6, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 5, 6, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 4, 7, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 5, 7, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	end

Rustline_Gym_EventScript_Switch1Pressed::
	setvar VAR_0x8004, 0
	special MauvilleGymPressSwitch
	goto Rustline_Gym_EventScript_UpdateBarriers
	end

Rustline_Gym_EventScript_Switch2Pressed::
	setvar VAR_0x8004, 1
	special MauvilleGymPressSwitch
	goto Rustline_Gym_EventScript_UpdateBarriers
	end

Rustline_Gym_EventScript_Switch3Pressed::
	setvar VAR_0x8004, 2
	special MauvilleGymPressSwitch
	goto Rustline_Gym_EventScript_UpdateBarriers
	end

Rustline_Gym_EventScript_Switch4Pressed::
	setvar VAR_0x8004, 3
	special MauvilleGymPressSwitch
	goto Rustline_Gym_EventScript_UpdateBarriers
	end

Rustline_Gym_EventScript_DeactivatePuzzle::
	special MauvilleGymDeactivatePuzzle
	end

Rustline_Gym_EventScript_Switch1::
	lockall
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 1, Rustline_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 1
	setvar VAR_0x8004, 0
	goto Rustline_Gym_EventScript_PressFloorSwitch
	end

Rustline_Gym_EventScript_Switch2::
	lockall
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 2, Rustline_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 2
	setvar VAR_0x8004, 1
	goto Rustline_Gym_EventScript_PressFloorSwitch
	end

Rustline_Gym_EventScript_Switch3::
	lockall
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 3, Rustline_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 3
	setvar VAR_0x8004, 2
	goto Rustline_Gym_EventScript_PressFloorSwitch
	end

Rustline_Gym_EventScript_Switch4::
	lockall
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 4, Rustline_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 4
	setvar VAR_0x8004, 3
	goto Rustline_Gym_EventScript_PressFloorSwitch
	end

Rustline_Gym_EventScript_PressFloorSwitch::
	special MauvilleGymSetDefaultBarriers
	special MauvilleGymPressSwitch
	special DrawWholeMapView
	playse SE_UNLOCK
	goto_if_set FLAG_MAUVILLE_GYM_BARRIERS_STATE, Rustline_Gym_EventScript_ClearBarriersAltState
	setflag FLAG_MAUVILLE_GYM_BARRIERS_STATE
	releaseall
	end

Rustline_Gym_EventScript_ClearBarriersAltState::
	clearflag FLAG_MAUVILLE_GYM_BARRIERS_STATE
	releaseall
	end

Rustline_Gym_EventScript_SwitchDoNothing::
	releaseall
	end

@ ---------------- Nadia ----------------
Rustline_Gym_EventScript_Nadia::
	goto_if_ge VAR_ASHEN_STORY, 39, Rustline_Gym_EventScript_NadiaPostgame
	trainerbattle_single TRAINER_NADIA_KURZ_1, Rustline_Gym_Text_NadiaIntro, Rustline_Gym_Text_NadiaDefeat, Rustline_Gym_EventScript_NadiaDefeated, NO_MUSIC
	goto_if_unset FLAG_RECEIVED_TM_STEEL_WING_RUST, Rustline_Gym_EventScript_GiveSteelWing
	msgbox Rustline_Gym_Text_NadiaPostBattle, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_EventScript_NadiaDefeated::
	setvar VAR_0x8004, 2
	special AshenShowBadgePopup
	message Rustline_Gym_Text_ReceivedRivetBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox Rustline_Gym_Text_RivetBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_RUSTLINE_GYM_BEN
	settrainerflag TRAINER_RUSTLINE_GYM_KIRK
	settrainerflag TRAINER_RUSTLINE_GYM_SHAWN
	settrainerflag TRAINER_RUSTLINE_GYM_VIVIAN
	setflag FLAG_DEFEATED_RUSTLINE_GYM
	setflag FLAG_BADGE02_GET
	setvar VAR_ASHEN_STORY, 7
	special MauvilleGymDeactivatePuzzle
	special DrawWholeMapView
	playse SE_UNLOCK
	goto Rustline_Gym_EventScript_GiveSteelWing
	end

Rustline_Gym_EventScript_GiveSteelWing::
	giveitem ITEM_TM_STEEL_WING
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_STEEL_WING_RUST
	msgbox Rustline_Gym_Text_ExplainSteelWing, MSGBOX_DEFAULT
	release
	end

@ ---------------- gym trainers ----------------
Rustline_Gym_EventScript_Kirk::
	trainerbattle_single TRAINER_RUSTLINE_GYM_KIRK, Rustline_Gym_Text_KirkIntro, Rustline_Gym_Text_KirkDefeat, Rustline_Gym_EventScript_KirkBackToPost
	msgbox Rustline_Gym_Text_KirkPost, MSGBOX_AUTOCLOSE
	end

Rustline_Gym_EventScript_Shawn::
	trainerbattle_single TRAINER_RUSTLINE_GYM_SHAWN, Rustline_Gym_Text_ShawnIntro, Rustline_Gym_Text_ShawnDefeat
	msgbox Rustline_Gym_Text_ShawnPost, MSGBOX_AUTOCLOSE
	end

Rustline_Gym_EventScript_Ben::
	trainerbattle_single TRAINER_RUSTLINE_GYM_BEN, Rustline_Gym_Text_BenIntro, Rustline_Gym_Text_BenDefeat, Rustline_Gym_EventScript_BenBackToPost
	msgbox Rustline_Gym_Text_BenPost, MSGBOX_AUTOCLOSE
	end

Rustline_Gym_EventScript_Vivian::
	trainerbattle_single TRAINER_RUSTLINE_GYM_VIVIAN, Rustline_Gym_Text_VivianIntro, Rustline_Gym_Text_VivianDefeat, Rustline_Gym_EventScript_VivianBackToPost
	msgbox Rustline_Gym_Text_VivianPost, MSGBOX_AUTOCLOSE
	end

Rustline_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_RUSTLINE_GYM, Rustline_Gym_EventScript_GuideAfter
	goto_if_unset FLAG_FOUND_PARENT_ID, Rustline_Gym_EventScript_GuideNadiaAway
	msgbox Rustline_Gym_Text_Guide, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_EventScript_GuideNadiaAway::
	msgbox Rustline_Gym_Text_GuideNadiaAway, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_EventScript_GuideAfter::
	msgbox Rustline_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE02_GET, Rustline_Gym_EventScript_StatueBeaten
	msgbox Rustline_Gym_Text_Statue, MSGBOX_SIGN
	end

Rustline_Gym_EventScript_StatueBeaten::
	msgbox Rustline_Gym_Text_StatueBeaten, MSGBOX_SIGN
	end

Rustline_Gym_Text_NadiaIntro:
	.string "NADIA: Every switch in this gym\n"
	.string "came off the CORE line.\p"
	.string "I kept them because steel\n"
	.string "remembers. Even when people\l"
	.string "are paid to forget.\p"
	.string "My POKéMON ride the wind on the\n"
	.string "opening stretch. Keep up, or get\l"
	.string "left on the platform!$"

Rustline_Gym_Text_NadiaDefeat:
	.string "Ha... You threw the switch before\n"
	.string "I saw it move.$"

Rustline_Gym_Text_ReceivedRivetBadge:
	.string "{PLAYER} received the RIVET BADGE\n"
	.string "from NADIA KURZ.$"

Rustline_Gym_Text_RivetBadgeInfo:
	.string "NADIA: The RIVET BADGE. Small,\n"
	.string "and it holds everything together.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 26 now.$"

Rustline_Gym_Text_ExplainSteelWing:
	.string "NADIA: That's STEEL WING.\n"
	.string "Hard as a rail, and sometimes it\l"
	.string "toughens up the one using it.$"

Rustline_Gym_Text_NadiaPostBattle:
	.string "NADIA: That ID you're carrying...\p"
	.string "The night shift had clearance for\n"
	.string "every sector of the CORE.\p"
	.string "If someone wanted to blame the\n"
	.string "crew, they'd start with that card.\p"
	.string "The botanist in GARDENSHADE kept\n"
	.string "the old plant records. Ask her.$"

Rustline_Gym_Text_KirkIntro:
	.string "First rule of the yard:\n"
	.string "never stand on the tracks!$"

Rustline_Gym_Text_KirkDefeat:
	.string "Ran over. Classic.$"

Rustline_Gym_Text_KirkPost:
	.string "Every floor switch flips the\n"
	.string "barriers. Watch the pattern.$"

Rustline_Gym_Text_ShawnIntro:
	.string "I welded half these barriers\n"
	.string "myself. You won't get past!$"

Rustline_Gym_Text_ShawnDefeat:
	.string "Bad weld...$"

Rustline_Gym_Text_ShawnPost:
	.string "Fire and Ground moves melt\n"
	.string "through Steel. Just saying.$"

Rustline_Gym_Text_BenIntro:
	.string "My PAWNIARD's been sharpening\n"
	.string "itself on old rail all week!$"

Rustline_Gym_Text_BenDefeat:
	.string "Blunted!$"

Rustline_Gym_Text_BenPost:
	.string "NADIA's MAGNEMITE can paralyze.\n"
	.string "Bring a Paralyze Heal.$"

Rustline_Gym_Text_VivianIntro:
	.string "Gears, bells, bolts... Steel\n"
	.string "POKéMON are just tidy machines!$"

Rustline_Gym_Text_VivianDefeat:
	.string "Stripped my gears!$"

Rustline_Gym_Text_VivianPost:
	.string "Her KLANG wears an EVIOLITE.\n"
	.string "It's a lot tougher than it looks.$"

Rustline_Gym_Text_Guide:
	.string "Yo, challenger! RUSTLINE GYM runs\n"
	.string "on rail switches.\p"
	.string "Step on a switch and the red and\n"
	.string "green barriers swap.\p"
	.string "NADIA's team is STEEL. Fire, Ground\n"
	.string "and Fighting will serve you well.\p"
	.string "And she opens with TAILWIND for a\n"
	.string "few turns. Stall it out or hit hard!$"

Rustline_Gym_Text_GuideNadiaAway:
	.string "Yo, challenger! Bad timing.\p"
	.string "NADIA's out at the depot, staring\n"
	.string "down HALCYON. Gym's open, but the\l"
	.string "leader's chair is empty.$"

Rustline_Gym_Text_GuideAfter:
	.string "You beat NADIA! The yard's going\n"
	.string "to be talking about this for\l"
	.string "weeks.$"

Rustline_Gym_Text_Statue:
	.string "RUSTLINE POKéMON GYM\n"
	.string "LEADER: NADIA KURZ$"

Rustline_Gym_Text_StatueBeaten:
	.string "RUSTLINE POKéMON GYM\n"
	.string "LEADER: NADIA KURZ\p"
	.string "CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

@ Kirk walked a tile to reach you; after the battle he steps back to his post so he can't wall off the switch lanes.
Rustline_Gym_EventScript_KirkBackToPost::
	getobjectxy LOCALID_RUSTLINE_GYM_KIRK, CURRENT_POSITION, VAR_0x8004, VAR_0x8005
	getobjectxy LOCALID_RUSTLINE_GYM_KIRK, TRUE, VAR_0x8006, VAR_0x8007
	goto_if_ne VAR_0x8004, VAR_0x8006, Rustline_Gym_EventScript_KirkStepBack
	goto_if_ne VAR_0x8005, VAR_0x8007, Rustline_Gym_EventScript_KirkStepBack
	release
	end

Rustline_Gym_EventScript_KirkStepBack::
	applymovement LOCALID_RUSTLINE_GYM_KIRK, Rustline_Gym_Movement_KirkStepBack
	waitmovement 0
	release
	end

Rustline_Gym_Movement_KirkStepBack:
	walk_up
	face_down
	step_end

@ Ben walked a tile to reach you; after the battle he steps back to his post so he can't wall off the switch lanes.
Rustline_Gym_EventScript_BenBackToPost::
	getobjectxy LOCALID_RUSTLINE_GYM_BEN, CURRENT_POSITION, VAR_0x8004, VAR_0x8005
	getobjectxy LOCALID_RUSTLINE_GYM_BEN, TRUE, VAR_0x8006, VAR_0x8007
	goto_if_ne VAR_0x8004, VAR_0x8006, Rustline_Gym_EventScript_BenStepBack
	goto_if_ne VAR_0x8005, VAR_0x8007, Rustline_Gym_EventScript_BenStepBack
	release
	end

Rustline_Gym_EventScript_BenStepBack::
	applymovement LOCALID_RUSTLINE_GYM_BEN, Rustline_Gym_Movement_BenStepBack
	waitmovement 0
	release
	end

Rustline_Gym_Movement_BenStepBack:
	walk_right
	face_left
	step_end

@ Vivian walked a tile to reach you; after the battle he steps back to his post so he can't wall off the switch lanes.
Rustline_Gym_EventScript_VivianBackToPost::
	getobjectxy LOCALID_RUSTLINE_GYM_VIVIAN, CURRENT_POSITION, VAR_0x8004, VAR_0x8005
	getobjectxy LOCALID_RUSTLINE_GYM_VIVIAN, TRUE, VAR_0x8006, VAR_0x8007
	goto_if_ne VAR_0x8004, VAR_0x8006, Rustline_Gym_EventScript_VivianStepBack
	goto_if_ne VAR_0x8005, VAR_0x8007, Rustline_Gym_EventScript_VivianStepBack
	release
	end

Rustline_Gym_EventScript_VivianStepBack::
	applymovement LOCALID_RUSTLINE_GYM_VIVIAN, Rustline_Gym_Movement_VivianStepBack
	waitmovement 0
	release
	end

Rustline_Gym_Movement_VivianStepBack:
	walk_down
	face_up
	step_end

@ >>> postgame rematch (gen_postgame_rematch.py)
Rustline_Gym_EventScript_NadiaPostgame::
	lock
	faceplayer
	msgbox Rustline_Gym_Text_NadiaPostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Rustline_Gym_EventScript_NadiaPostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, Rustline_Gym_EventScript_NadiaPostgameSeal
	goto Rustline_Gym_EventScript_NadiaRematchAsk
	end

Rustline_Gym_EventScript_NadiaPostgameBurn::
	msgbox Rustline_Gym_Text_NadiaPostgameBurn, MSGBOX_DEFAULT
	return

Rustline_Gym_EventScript_NadiaPostgameSeal::
	msgbox Rustline_Gym_Text_NadiaPostgameSeal, MSGBOX_DEFAULT
	return

Rustline_Gym_EventScript_NadiaRematchAsk::
	msgbox Rustline_Gym_Text_NadiaRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Rustline_Gym_EventScript_NadiaRematchNo
	cleartrainerflag TRAINER_NADIA_REMATCH
	trainerbattle_single TRAINER_NADIA_REMATCH, Rustline_Gym_Text_NadiaRematchIntro, Rustline_Gym_Text_NadiaRematchDefeat, Rustline_Gym_EventScript_NadiaRematchWon, NO_MUSIC
	release
	end

Rustline_Gym_EventScript_NadiaRematchNo::
	msgbox Rustline_Gym_Text_NadiaRematchNo, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_EventScript_NadiaRematchWon::
	msgbox Rustline_Gym_Text_NadiaRematchWon, MSGBOX_DEFAULT
	release
	end

Rustline_Gym_Text_NadiaRematchAsk:
	.string "NADIA: I rebuilt my whole team\nfrom the frame up. Test run?$"

Rustline_Gym_Text_NadiaRematchIntro:
	.string "NADIA: All gears engaged.\nFull speed!$"

Rustline_Gym_Text_NadiaRematchDefeat:
	.string "NADIA: Derailed! Good run.$"

Rustline_Gym_Text_NadiaRematchNo:
	.string "NADIA: The yard's open whenever\nyou want a ride.$"

Rustline_Gym_Text_NadiaRematchWon:
	.string "NADIA: Back to the workbench.\nI know what to fix.$"

Rustline_Gym_Text_NadiaPostgame:
	.string "NADIA: The rail yard's never been\nthis busy. Feels good.$"

Rustline_Gym_Text_NadiaPostgameBurn:
	.string "NADIA: The CORE SHUTTLE line is gone\nfor good. The fire took it.\pSo we're laying new track around\nthe burn. Longer. Safer.$"

Rustline_Gym_Text_NadiaPostgameSeal:
	.string "NADIA: They're reopening the CORE\nSHUTTLE line.\pMy father drove that train. I'm\ndriving the first one back.$"

@ <<< postgame rematch
