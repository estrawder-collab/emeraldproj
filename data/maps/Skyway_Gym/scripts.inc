@ Ashen Requiem: Skye Arden's gym, the old Skyway express parked atop the line (own car-yard floor plan, tools/ashen/gen_gym_skyway.py). Each car's
@ trainer unlocks the sliding doors to the next car (PetalburgGymSlideOpenRoomDoors / UnlockRoomDoors read this map's door table). Left and right routes, like Norman's gym. Skye waits in the cockpit (top room). Badge 8, story 30.

Skyway_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Skyway_Gym_OnLoad
	.byte 0

Skyway_Gym_OnLoad:
	setvar VAR_0x8005, 1
	call Skyway_Gym_EventScript_OpenEntranceDoors
	call_if_defeated TRAINER_SKY_GYM_RANDALL, Skyway_Gym_EventScript_OpenTailwindCarDoors
	call_if_defeated TRAINER_SKY_GYM_MARY, Skyway_Gym_EventScript_OpenCrosswindCarDoors
	call_if_defeated TRAINER_SKY_GYM_PARKER, Skyway_Gym_EventScript_OpenUpdraftCarDoors
	call_if_defeated TRAINER_SKY_GYM_ALEXIA, Skyway_Gym_EventScript_OpenGaleCarDoors
	call_if_defeated TRAINER_SKY_GYM_GEORGE, Skyway_Gym_EventScript_OpenDowndraftCarDoors
	call_if_defeated TRAINER_SKY_GYM_JODY, Skyway_Gym_EventScript_OpenJetStreamCarDoors
	call_if_defeated TRAINER_SKY_GYM_BERKE, Skyway_Gym_EventScript_OpenStormCarDoors
	end

Skyway_Gym_EventScript_OpenEntranceDoors::
	setvar VAR_0x8004, 1
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 22, 40, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 23, 40, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	setmetatile 15, 40, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 16, 40, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenTailwindCarDoors::
	setvar VAR_0x8004, 2
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 15, 29, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 16, 29, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	setmetatile 8, 29, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 9, 29, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenCrosswindCarDoors::
	setvar VAR_0x8004, 3
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 29, 29, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 30, 29, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	setmetatile 22, 29, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 23, 29, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenUpdraftCarDoors::
	setvar VAR_0x8004, 4
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 8, 18, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 9, 18, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenGaleCarDoors::
	setvar VAR_0x8004, 5
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 15, 18, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 16, 18, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	setmetatile 22, 18, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 23, 18, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenDowndraftCarDoors::
	setvar VAR_0x8004, 6
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 29, 18, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 30, 18, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenJetStreamCarDoors::
	setvar VAR_0x8004, 7
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 16, 7, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 17, 7, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_OpenStormCarDoors::
	setvar VAR_0x8004, 8
	call_if_eq VAR_0x8005, 0, Skyway_Gym_EventScript_SlideOpenRoomDoors
	call_if_eq VAR_0x8005, 1, Skyway_Gym_EventScript_UnlockRoomDoors
	setmetatile 21, 7, METATILE_PetalburgGym_RoomEntrance_Left, FALSE
	setmetatile 22, 7, METATILE_PetalburgGym_RoomEntrance_Right, FALSE
	return

Skyway_Gym_EventScript_SlideOpenRoomDoors::
	special PetalburgGymSlideOpenRoomDoors
	return

Skyway_Gym_EventScript_UnlockRoomDoors::
	special PetalburgGymUnlockRoomDoors
	return

Skyway_Gym_EventScript_Randall::
	trainerbattle_single TRAINER_SKY_GYM_RANDALL, Skyway_Gym_Text_RandallIntro, Skyway_Gym_Text_RandallDefeat, Skyway_Gym_EventScript_SlideOpenTailwindCar
	msgbox Skyway_Gym_Text_RandallPost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenTailwindCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenTailwindCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_Mary::
	trainerbattle_single TRAINER_SKY_GYM_MARY, Skyway_Gym_Text_MaryIntro, Skyway_Gym_Text_MaryDefeat, Skyway_Gym_EventScript_SlideOpenCrosswindCar
	msgbox Skyway_Gym_Text_MaryPost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenCrosswindCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenCrosswindCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_Parker::
	trainerbattle_single TRAINER_SKY_GYM_PARKER, Skyway_Gym_Text_ParkerIntro, Skyway_Gym_Text_ParkerDefeat, Skyway_Gym_EventScript_SlideOpenUpdraftCar
	msgbox Skyway_Gym_Text_ParkerPost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenUpdraftCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenUpdraftCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_Alexia::
	trainerbattle_single TRAINER_SKY_GYM_ALEXIA, Skyway_Gym_Text_AlexiaIntro, Skyway_Gym_Text_AlexiaDefeat, Skyway_Gym_EventScript_SlideOpenGaleCar
	msgbox Skyway_Gym_Text_AlexiaPost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenGaleCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenGaleCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_George::
	trainerbattle_single TRAINER_SKY_GYM_GEORGE, Skyway_Gym_Text_GeorgeIntro, Skyway_Gym_Text_GeorgeDefeat, Skyway_Gym_EventScript_SlideOpenDowndraftCar
	msgbox Skyway_Gym_Text_GeorgePost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenDowndraftCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenDowndraftCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_Jody::
	trainerbattle_single TRAINER_SKY_GYM_JODY, Skyway_Gym_Text_JodyIntro, Skyway_Gym_Text_JodyDefeat, Skyway_Gym_EventScript_SlideOpenJetStreamCar
	msgbox Skyway_Gym_Text_JodyPost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenJetStreamCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenJetStreamCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_Berke::
	trainerbattle_single TRAINER_SKY_GYM_BERKE, Skyway_Gym_Text_BerkeIntro, Skyway_Gym_Text_BerkeDefeat, Skyway_Gym_EventScript_SlideOpenStormCar
	msgbox Skyway_Gym_Text_BerkePost, MSGBOX_AUTOCLOSE
	end

Skyway_Gym_EventScript_SlideOpenStormCar::
	setvar VAR_0x8005, 0
	call Skyway_Gym_EventScript_OpenStormCarDoors
	special DrawWholeMapView
	release
	end

Skyway_Gym_EventScript_DoorTailwind::
	lockall
	setvar VAR_0x8008, 15
	setvar VAR_0x8009, 40
	msgbox Skyway_Gym_Text_EnterTailwindCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorCrosswind::
	lockall
	setvar VAR_0x8008, 22
	setvar VAR_0x8009, 40
	msgbox Skyway_Gym_Text_EnterCrosswindCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorUpdraft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_RANDALL, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 8
	setvar VAR_0x8009, 29
	msgbox Skyway_Gym_Text_EnterUpdraftCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorGaleLeft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_RANDALL, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 15
	setvar VAR_0x8009, 29
	msgbox Skyway_Gym_Text_EnterGaleCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorGaleRight::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_MARY, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 22
	setvar VAR_0x8009, 29
	msgbox Skyway_Gym_Text_EnterGaleCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorDowndraft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_MARY, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 29
	setvar VAR_0x8009, 29
	msgbox Skyway_Gym_Text_EnterDowndraftCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorJetStreamLeft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_PARKER, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 8
	setvar VAR_0x8009, 18
	msgbox Skyway_Gym_Text_EnterJetStreamCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorJetStreamRight::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_ALEXIA, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 15
	setvar VAR_0x8009, 18
	msgbox Skyway_Gym_Text_EnterJetStreamCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorStormLeft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_ALEXIA, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 22
	setvar VAR_0x8009, 18
	msgbox Skyway_Gym_Text_EnterStormCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorStormRight::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_GEORGE, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 29
	setvar VAR_0x8009, 18
	msgbox Skyway_Gym_Text_EnterStormCar, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorCockpitLeft::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_JODY, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 16
	setvar VAR_0x8009, 7
	msgbox Skyway_Gym_Text_EnterCockpit, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_DoorCockpitRight::
	lockall
	goto_if_not_defeated TRAINER_SKY_GYM_BERKE, Skyway_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 21
	setvar VAR_0x8009, 7
	msgbox Skyway_Gym_Text_EnterCockpit, MSGBOX_YESNO
	goto Skyway_Gym_EventScript_TryEnter
	end

Skyway_Gym_EventScript_TryEnter::
	goto_if_eq VAR_RESULT, NO, Skyway_Gym_EventScript_DontEnter
	closemessage
	delay 30
	warpdoor MAP_SKYWAY_GYM, VAR_0x8008, VAR_0x8009
	waitstate
	releaseall
	end

Skyway_Gym_EventScript_DontEnter::
	releaseall
	end

Skyway_Gym_EventScript_DoorLocked::
	msgbox Skyway_Gym_Text_DoorLocked, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Gym_EventScript_Skye::
	call_if_ge VAR_ASHEN_STORY, 30, Skyway_Gym_EventScript_TryGiveFlare
	goto_if_ge VAR_ASHEN_STORY, 39, Skyway_Gym_EventScript_SkyePostgame
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 29, Skyway_Gym_EventScript_SkyeNotYet
	goto_if_set FLAG_DEFEATED_SKYWAY_GYM, Skyway_Gym_EventScript_SkyeAfter
	trainerbattle_single TRAINER_SKYE_ARDEN_1, Skyway_Gym_Text_SkyeIntro, Skyway_Gym_Text_SkyeDefeat, Skyway_Gym_EventScript_SkyeDefeated, NO_MUSIC
	goto Skyway_Gym_EventScript_SkyeAfter
	end

Skyway_Gym_EventScript_SkyeNotYet::
	msgbox Skyway_Gym_Text_SkyeNotYet, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_EventScript_SkyeAfter::
	goto_if_unset FLAG_RECEIVED_TM_AERIAL_ACE_SKYE, Skyway_Gym_EventScript_GiveAerialAce
	msgbox Skyway_Gym_Text_SkyePostBattle, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_EventScript_SkyeDefeated::
	setvar VAR_0x8004, 8
	special AshenShowBadgePopup
	message Skyway_Gym_Text_ReceivedGaleBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	special AshenHideBadgePopup
	msgbox Skyway_Gym_Text_GaleBadgeInfo, MSGBOX_DEFAULT
	@ Ashen Requiem: gym trainers you skipped stand down once the leader falls (as in vanilla).
	settrainerflag TRAINER_SKY_GYM_ALEXIA
	settrainerflag TRAINER_SKY_GYM_BERKE
	settrainerflag TRAINER_SKY_GYM_GEORGE
	settrainerflag TRAINER_SKY_GYM_JODY
	settrainerflag TRAINER_SKY_GYM_MARY
	settrainerflag TRAINER_SKY_GYM_PARKER
	settrainerflag TRAINER_SKY_GYM_RANDALL
	setflag FLAG_DEFEATED_SKYWAY_GYM
	setflag FLAG_BADGE08_GET
	setvar VAR_ASHEN_STORY, 30
	goto Skyway_Gym_EventScript_GiveAerialAce
	end

Skyway_Gym_EventScript_GiveAerialAce::
	giveitem ITEM_TM_AERIAL_ACE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_AERIAL_ACE_SKYE
	msgbox Skyway_Gym_Text_ExplainAerialAce, MSGBOX_DEFAULT
	call Skyway_Gym_EventScript_TryGiveFlare
	msgbox Skyway_Gym_Text_SkyePostBattle, MSGBOX_DEFAULT
	release
	end

@ Ashen Requiem: the SIGNAL FLARE (Fly without a POKeMON). Given after the badge; saves past it get it on the next talk.
Skyway_Gym_EventScript_TryGiveFlare::
	checkitem ITEM_SIGNAL_FLARE
	goto_if_eq VAR_RESULT, TRUE, Skyway_Gym_EventScript_FlareDone
	lock
	faceplayer
	msgbox Skyway_Gym_Text_FlareIntro, MSGBOX_DEFAULT
	giveitem ITEM_SIGNAL_FLARE
	msgbox Skyway_Gym_Text_FlareExplain, MSGBOX_DEFAULT
	release
Skyway_Gym_EventScript_FlareDone::
	return

Skyway_Gym_Text_FlareIntro:
	.string "SKYE: One more thing. My couriers\n"
	.string "still fly, whatever HALCYON says.\p"
	.string "Fire this anywhere under open sky\n"
	.string "and one of them will find you.$"

Skyway_Gym_Text_FlareExplain:
	.string "SKYE: The SIGNAL FLARE. Pick a town\n"
	.string "you've been to and they'll take you.\p"
	.string "No POKéMON needs to know FLY.\n"
	.string "Register it to SELECT if you like.$"

Skyway_Gym_EventScript_Guide::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_SKYWAY_GYM, Skyway_Gym_EventScript_GuideAfter
	msgbox Skyway_Gym_Text_Guide, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_EventScript_GuideAfter::
	msgbox Skyway_Gym_Text_GuideAfter, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE08_GET, Skyway_Gym_EventScript_StatueCertified
	msgbox Skyway_Gym_Text_Statue, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Gym_EventScript_StatueCertified::
	msgbox Skyway_Gym_Text_StatueCertified, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Gym_Text_EnterTailwindCar:
	.string "The door to the TAILWIND CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterCrosswindCar:
	.string "The door to the CROSSWIND CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterUpdraftCar:
	.string "The door to the UPDRAFT CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterGaleCar:
	.string "The door to the GALE CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterDowndraftCar:
	.string "The door to the DOWNDRAFT CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterJetStreamCar:
	.string "The door to the JET STREAM CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterStormCar:
	.string "The door to the STORM CAR.\n"
	.string "Go through?$"

Skyway_Gym_Text_EnterCockpit:
	.string "The door to the COCKPIT.\n"
	.string "SKYE is waiting. Go through?$"

Skyway_Gym_Text_DoorLocked:
	.string "The car door is locked. Beat this\n"
	.string "car's trainer to open it.$"

Skyway_Gym_Text_RandallIntro:
	.string "Welcome aboard the TAILWIND CAR!\n"
	.string "Hope you're fast!$"

Skyway_Gym_Text_RandallDefeat:
	.string "Outpaced!$"

Skyway_Gym_Text_RandallPost:
	.string "SKYE's birds get a TAILWIND the\n"
	.string "second the battle starts.\p"
	.string "It fades after a few turns. Hold\n"
	.string "on until it does.$"

Skyway_Gym_Text_MaryIntro:
	.string "The CROSSWIND CAR. The wind comes\n"
	.string "from every side in here.$"

Skyway_Gym_Text_MaryDefeat:
	.string "Blown off course...$"

Skyway_Gym_Text_MaryPost:
	.string "SKYE trained every one of us. She\n"
	.string "just stopped training herself.$"

Skyway_Gym_Text_ParkerIntro:
	.string "UPDRAFT CAR! Up, up, and...$"

Skyway_Gym_Text_ParkerDefeat:
	.string "...and down.$"

Skyway_Gym_Text_ParkerPost:
	.string "She flew again! For you! The whole\n"
	.string "SKYWAY saw it!$"

Skyway_Gym_Text_AlexiaIntro:
	.string "The GALE CAR is where weak birds\n"
	.string "get blown out the window.$"

Skyway_Gym_Text_AlexiaDefeat:
	.string "Not you, apparently.$"

Skyway_Gym_Text_AlexiaPost:
	.string "ROCK and ICE moves are what she\n"
	.string "fears. Don't tell her I said so.$"

Skyway_Gym_Text_GeorgeIntro:
	.string "DOWNDRAFT CAR. Everything that\n"
	.string "flies comes down eventually.$"

Skyway_Gym_Text_GeorgeDefeat:
	.string "Including me, I guess.$"

Skyway_Gym_Text_GeorgePost:
	.string "Watch her CORVIKNIGHT. It hits\n"
	.string "harder the tougher it gets.$"

Skyway_Gym_Text_JodyIntro:
	.string "JET STREAM CAR. Last stop before\n"
	.string "the cockpit!$"

Skyway_Gym_Text_JodyDefeat:
	.string "You've got the wind behind you.$"

Skyway_Gym_Text_JodyPost:
	.string "SKYE's in the cockpit. Go on. She's\n"
	.string "been waiting eight years for this.$"

Skyway_Gym_Text_BerkeIntro:
	.string "STORM CAR. Nobody gets past the\n"
	.string "storm.$"

Skyway_Gym_Text_BerkeDefeat:
	.string "...Clear skies. Fine.$"

Skyway_Gym_Text_BerkePost:
	.string "Her HAWLUCHA gets crazy fast once\n"
	.string "it eats its berry. Be ready.$"

Skyway_Gym_Text_SkyeNotYet:
	.string "SKYE: ...$"

Skyway_Gym_Text_SkyeIntro:
	.string "SKYE: You made it to the cockpit.\p"
	.string "This was the express. HALCYON's\n"
	.string "pride. Spire to Core in nine\l"
	.string "minutes.\p"
	.string "I flew over it every night and\n"
	.string "thought I was on the right side.\p"
	.string "I was wrong. And I kept quiet.\p"
	.string "Not anymore.\p"
	.string "If you're going to stand in front\n"
	.string "of AUREL THANE, you'd better be\l"
	.string "able to beat the wind.\p"
	.string "Show me!$"

Skyway_Gym_Text_SkyeDefeat:
	.string "SKYE: ...Ha. Knocked right out of\n"
	.string "the sky.\p"
	.string "That felt better than it should.$"

Skyway_Gym_Text_ReceivedGaleBadge:
	.string "{PLAYER} received the GALE BADGE\n"
	.string "from SKYE ARDEN.$"

Skyway_Gym_Text_GaleBadgeInfo:
	.string "SKYE: The GALE BADGE. Proof you\n"
	.string "can fly against the wind.\p"
	.string "Your POKéMON will listen to you\n"
	.string "up to level 62 now.$"

Skyway_Gym_Text_ExplainAerialAce:
	.string "SKYE: AERIAL ACE. It never misses.\n"
	.string "Neither should you, up there.$"

Skyway_Gym_Text_SkyePostBattle:
	.string "SKYE: The SPIRE is east, past the\n"
	.string "end of the line.\p"
	.string "When you get there, I'll say it\n"
	.string "out loud. 03:13. Key in his fist.\p"
	.string "To anyone who'll listen. To the\n"
	.string "PRESS. To a court, if this city\l"
	.string "still has one.\p"
	.string "Eight years late. But I'll say it.$"

Skyway_Gym_Text_Guide:
	.string "Yo, challenger!\p"
	.string "This gym's the old SKYWAY express.\n"
	.string "Each car has a trainer. Beat them\l"
	.string "to open the doors to the next car.\p"
	.string "Left door or right, it's your\n"
	.string "call. SKYE's in the cockpit up top.\p"
	.string "She uses FLYING types, and they\n"
	.string "start with a TAILWIND behind them.\p"
	.string "ROCK, ICE and ELECTRIC moves will\n"
	.string "bring them down. Good luck!$"

Skyway_Gym_Text_GuideAfter:
	.string "You beat SKYE! I haven't seen her\n"
	.string "smile like that since the sky\l"
	.string "closed.$"

Skyway_Gym_Text_Statue:
	.string "SKYWAY POKéMON GYM$"

Skyway_Gym_Text_StatueCertified:
	.string "SKYWAY POKéMON GYM\p"
	.string "SKYE ARDEN'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

@ >>> postgame rematch (gen_postgame_rematch.py)
Skyway_Gym_EventScript_SkyePostgame::
	lock
	faceplayer
	msgbox Skyway_Gym_Text_SkyePostgame, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, Skyway_Gym_EventScript_SkyePostgameBurn
	call_if_set FLAG_REQUIEM_SEAL, Skyway_Gym_EventScript_SkyePostgameSeal
	goto Skyway_Gym_EventScript_SkyeRematchAsk
	end

Skyway_Gym_EventScript_SkyePostgameBurn::
	msgbox Skyway_Gym_Text_SkyePostgameBurn, MSGBOX_DEFAULT
	return

Skyway_Gym_EventScript_SkyePostgameSeal::
	msgbox Skyway_Gym_Text_SkyePostgameSeal, MSGBOX_DEFAULT
	return

Skyway_Gym_EventScript_SkyeRematchAsk::
	msgbox Skyway_Gym_Text_SkyeRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Skyway_Gym_EventScript_SkyeRematchNo
	cleartrainerflag TRAINER_SKYE_REMATCH
	trainerbattle_single TRAINER_SKYE_REMATCH, Skyway_Gym_Text_SkyeRematchIntro, Skyway_Gym_Text_SkyeRematchDefeat, Skyway_Gym_EventScript_SkyeRematchWon, NO_MUSIC
	release
	end

Skyway_Gym_EventScript_SkyeRematchNo::
	msgbox Skyway_Gym_Text_SkyeRematchNo, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_EventScript_SkyeRematchWon::
	msgbox Skyway_Gym_Text_SkyeRematchWon, MSGBOX_DEFAULT
	release
	end

Skyway_Gym_Text_SkyeRematchAsk:
	.string "SKYE: Tailwind's up. Feel like\ncatching it with me?$"

Skyway_Gym_Text_SkyeRematchIntro:
	.string "SKYE: Clear skies! Full throttle!$"

Skyway_Gym_Text_SkyeRematchDefeat:
	.string "SKYE: Grounded! Ha, fair enough.$"

Skyway_Gym_Text_SkyeRematchNo:
	.string "SKYE: The wind'll keep. Fly\nsafe!$"

Skyway_Gym_Text_SkyeRematchWon:
	.string "SKYE: Next time I'm taking the\nhigh route.$"

Skyway_Gym_Text_SkyePostgame:
	.string "SKYE: Hey, Champion! The express\nstill flies, sort of.$"

Skyway_Gym_Text_SkyePostgameBurn:
	.string "SKYE: I flew over the CORE last\nnight. You can see the glow from\lthe coast.\pUgly. Honest, though.$"

Skyway_Gym_Text_SkyePostgameSeal:
	.string "SKYE: Flew over the CORE yesterday.\nIt's just a gray lid now.\pUgly. Wonderful.$"

@ <<< postgame rematch
