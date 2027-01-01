@ Ashen Requiem postgame: OLD CINDERHALL, the old town north of the Spire that the Renewal Plan meant to bury. Built by
@ tools/ashen/gen_postgame_ashfall.py. Open from story 39 (the Spire's north trees come down), so one ending is set here.
@   BURN: ash weather + grey tint; the COVENANT keeps fires in the old streets. KEEPER EMBRY at the memorial -> HEATRAN.
@   SEAL: clear sky, half tint; the LANTERN PRESS reads the 412 names. SURVEYOR PELL brings a demolition order -> CRESSELIA.

OldCinderhall_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, OldCinderhall_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, OldCinderhall_OnTransition
	.byte 0

OldCinderhall_OnTransition:
	call OldCinderhall_OnTransitionAshfall
	call OldCinderhall_OnTransitionRebuild
	call OldCinderhall_OnTransitionWanted
	setflag FLAG_HIDE_CINDER_BURN
	setflag FLAG_HIDE_CINDER_SEAL
	setflag FLAG_HIDE_CINDER_EMBRY
	setflag FLAG_HIDE_CINDER_PELL
	setflag FLAG_HIDE_CINDER_HEATRAN
	setflag FLAG_HIDE_CINDER_CRESSELIA
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldCinderhall_EventScript_SetupSeal
	end

OldCinderhall_EventScript_SetupBurn::
	clearflag FLAG_HIDE_CINDER_BURN
	setweather WEATHER_VOLCANIC_ASH
	doweather
	goto_if_set FLAG_ASHEN_CINDER_BOSS_BEATEN, OldCinderhall_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_CINDER_EMBRY
	end

OldCinderhall_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_HEATRAN_CAUGHT, OldCinderhall_EventScript_SetupEnd
	clearflag FLAG_HIDE_CINDER_HEATRAN
	end

OldCinderhall_EventScript_SetupSeal::
	clearflag FLAG_HIDE_CINDER_SEAL
	setweather WEATHER_SUNNY
	doweather
	goto_if_set FLAG_ASHEN_CINDER_BOSS_BEATEN, OldCinderhall_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_CINDER_PELL
	end

OldCinderhall_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_CRESSELIA_CAUGHT, OldCinderhall_EventScript_SetupEnd
	clearflag FLAG_HIDE_CINDER_CRESSELIA
OldCinderhall_EventScript_SetupEnd::
	end

@ ---------------- both endings ----------------
OldCinderhall_EventScript_Medic::
	lock
	faceplayer
	msgbox OldCinderhall_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox OldCinderhall_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_Memorial::
	lockall
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_MemorialBurn
	msgbox OldCinderhall_Text_MemorialSeal, MSGBOX_DEFAULT
	call EventScript_AshenNamesMemorial   @ names412
	releaseall
	end

OldCinderhall_EventScript_MemorialBurn::
	msgbox OldCinderhall_Text_MemorialBurn, MSGBOX_DEFAULT
	call EventScript_AshenNamesMemorial   @ names412
	releaseall
	end

OldCinderhall_EventScript_FamilySign::
	lockall
	special BufferPlayerSurname
	msgbox OldCinderhall_Text_FamilySign, MSGBOX_DEFAULT
	releaseall
	end

OldCinderhall_EventScript_Door0::
	goto OldCinderhall_EventScript_FamilyDoor
	end

OldCinderhall_EventScript_Door1::
	msgbox OldCinderhall_Text_Door1, MSGBOX_SIGN
	end

OldCinderhall_EventScript_Door2::
	msgbox OldCinderhall_Text_Door2, MSGBOX_SIGN
	end

OldCinderhall_EventScript_Door3::
	msgbox OldCinderhall_Text_Door3, MSGBOX_SIGN
	end

OldCinderhall_EventScript_Door4::
	msgbox OldCinderhall_Text_Door4, MSGBOX_SIGN
	end

OldCinderhall_EventScript_Door5::
	msgbox OldCinderhall_Text_Door5, MSGBOX_SIGN
	end

@ ---------------- BURN ----------------
OldCinderhall_EventScript_Pilgrim::
	msgbox OldCinderhall_Text_Pilgrim, MSGBOX_NPC
	end

OldCinderhall_EventScript_Kindler::
	msgbox OldCinderhall_Text_Kindler, MSGBOX_NPC
	end

OldCinderhall_EventScript_Cass::
	trainerbattle_single TRAINER_CINDER_CASS, OldCinderhall_Text_CassIntro, OldCinderhall_Text_CassDefeat
	msgbox OldCinderhall_Text_CassPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Oren::
	trainerbattle_single TRAINER_CINDER_OREN, OldCinderhall_Text_OrenIntro, OldCinderhall_Text_OrenDefeat
	msgbox OldCinderhall_Text_OrenPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Dreg::
	trainerbattle_single TRAINER_CINDER_DREG, OldCinderhall_Text_DregIntro, OldCinderhall_Text_DregDefeat
	msgbox OldCinderhall_Text_DregPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Embry::
	lock
	faceplayer
	msgbox OldCinderhall_Text_EmbryIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CINDER_EMBRY, OldCinderhall_Text_EmbryDefeat
	msgbox OldCinderhall_Text_EmbryAfter, MSGBOX_DEFAULT
	giveitem ITEM_LIFE_ORB
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_CINDER_BOSS_BEATEN
	removeobject LOCALID_CINDER_EMBRY
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_M_EXPLOSION
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	clearflag FLAG_HIDE_CINDER_HEATRAN
	addobject LOCALID_CINDER_HEATRAN
	playmoncry SPECIES_HEATRAN, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox OldCinderhall_Text_HeatranRises, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_Heatran::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_HEATRAN, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_HEATRAN, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, OldCinderhall_EventScript_HeatranCaught
	msgbox OldCinderhall_Text_HeatranStays, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_HeatranCaught::
	setflag FLAG_ASHEN_HEATRAN_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL ----------------
OldCinderhall_EventScript_Archivist::
	msgbox OldCinderhall_Text_Archivist, MSGBOX_NPC
	end

OldCinderhall_EventScript_Volunteer::
	msgbox OldCinderhall_Text_Volunteer, MSGBOX_NPC
	end

OldCinderhall_EventScript_Tess::
	trainerbattle_single TRAINER_CINDER_TESS, OldCinderhall_Text_TessIntro, OldCinderhall_Text_TessDefeat
	msgbox OldCinderhall_Text_TessPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Holt::
	trainerbattle_single TRAINER_CINDER_HOLT, OldCinderhall_Text_HoltIntro, OldCinderhall_Text_HoltDefeat
	msgbox OldCinderhall_Text_HoltPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Ivy::
	trainerbattle_single TRAINER_CINDER_IVY, OldCinderhall_Text_IvyIntro, OldCinderhall_Text_IvyDefeat
	msgbox OldCinderhall_Text_IvyPost, MSGBOX_AUTOCLOSE
	end

OldCinderhall_EventScript_Pell::
	lock
	faceplayer
	msgbox OldCinderhall_Text_PellIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CINDER_PELL, OldCinderhall_Text_PellDefeat
	msgbox OldCinderhall_Text_PellAfter, MSGBOX_DEFAULT
	giveitem ITEM_LEFTOVERS
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_CINDER_BOSS_BEATEN
	removeobject LOCALID_CINDER_PELL
	fadescreen FADE_FROM_BLACK
	delay 30
	clearflag FLAG_HIDE_CINDER_CRESSELIA
	addobject LOCALID_CINDER_CRESSELIA
	playmoncry SPECIES_CRESSELIA, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox OldCinderhall_Text_CresseliaSettles, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_Cresselia::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_CRESSELIA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_CRESSELIA, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, OldCinderhall_EventScript_CresseliaCaught
	msgbox OldCinderhall_Text_CresseliaStays, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_CresseliaCaught::
	setflag FLAG_ASHEN_CRESSELIA_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- text ----------------
OldCinderhall_Text_Medic:
	.string "MEDIC: LANTERN PRESS. Nobody's\n"
	.string "lived up here for eight years.\p"
	.string "Let me look at your POKéMON\n"
	.string "before you go any further.$"

OldCinderhall_Text_MedicDone:
	.string "MEDIC: There. Mind the ash in\n"
	.string "the yards. Things nest in it.$"

OldCinderhall_Text_MemorialBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A stone with four hundred and\n"
	.string "twelve names, cut by hand.\p"
	.string "Someone has burned the RENEWAL\n"
	.string "PLAN at its foot. The ash is\l"
	.string "still warm.$"

OldCinderhall_Text_MemorialSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A stone with four hundred and\n"
	.string "twelve names, cut by hand.\p"
	.string "Fresh flowers. A lantern for\n"
	.string "every name.$"

OldCinderhall_Text_FamilySign:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt mailbox. The paint has\n"
	.string "gone, but the letters were cut\l"
	.string "into the metal:\p"
	.string "{STR_VAR_1}.$"

OldCinderhall_Text_FamilyDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is warped shut. Through\n"
	.string "the gap: a kitchen table, two\l"
	.string "cups, a child's drawing of a\l"
	.string "cooling tower.$"

OldCinderhall_Text_Door1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Boarded. A HALCYON notice:\n"
	.string "CONDEMNED - RENEWAL ZONE 1.$"

OldCinderhall_Text_Door2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The roof has fallen in. A swing\n"
	.string "still hangs from the beam.$"

OldCinderhall_Text_Door3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A note pinned to the door:\n"
	.string "GONE TO MY SISTER'S IN SALTGATE.\l"
	.string "BACK WHEN THE AIR IS CLEAN.$"

OldCinderhall_Text_Door4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Locked. Somebody has kept the\n"
	.string "step swept.$"

OldCinderhall_Text_Door5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The old bakery. The oven is\n"
	.string "cold, the sign half melted.$"

OldCinderhall_Text_Pilgrim:
	.string "We keep a fire in every street,\n"
	.string "so the old town is never dark\l"
	.string "again. KEEPER EMBRY's orders.$"

OldCinderhall_Text_Kindler:
	.string "The CORE burned this place and\n"
	.string "they called it renewal.\p"
	.string "Now we burn it on purpose. It\n"
	.string "feels more honest.$"

OldCinderhall_Text_CassIntro:
	.string "You walk the old streets like\n"
	.string "you own them. Show me your fire!$"

OldCinderhall_Text_CassDefeat:
	.string "Bright. Too bright.$"

OldCinderhall_Text_CassPost:
	.string "My mother's name is on the\n"
	.string "stone. I light hers first.$"

OldCinderhall_Text_OrenIntro:
	.string "I sweep the ash off the names\n"
	.string "each dawn. Fight me, then sweep!$"

OldCinderhall_Text_OrenDefeat:
	.string "...Hand me the broom.$"

OldCinderhall_Text_OrenPost:
	.string "Every morning there's more ash.\n"
	.string "The CORE keeps breathing.$"

OldCinderhall_Text_DregIntro:
	.string "HALCYON pays for every pane of\n"
	.string "CORE glass I dig up. Get lost!$"

OldCinderhall_Text_DregDefeat:
	.string "Fine, fine! The glass is yours!$"

OldCinderhall_Text_DregPost:
	.string "The company's gone, but the\n"
	.string "buyers aren't. Figure that out.$"

OldCinderhall_Text_EmbryIntro:
	.string "EMBRY: I have kept this town's\n"
	.string "fire since the KINDLING, child of\l"
	.string "the engineer.\p"
	.string "You chose to let the CORE burn.\n"
	.string "Then let it burn here, too.\p"
	.string "Show me you can carry the flame,\n"
	.string "or leave it to those who can!$"

OldCinderhall_Text_EmbryDefeat:
	.string "EMBRY: ...You carry it.$"

OldCinderhall_Text_EmbryAfter:
	.string "EMBRY: There is a boiler under\n"
	.string "this square. It never went cold.\p"
	.string "Something lives in it. Take this.\n"
	.string "You'll want the strength.$"

OldCinderhall_Text_HeatranRises:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The plaza splits. Something\n"
	.string "molten climbs out of the old\l"
	.string "boiler room!$"

OldCinderhall_Text_HeatranStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HEATRAN settles back into the\n"
	.string "glow under the plaza.$"

OldCinderhall_Text_Archivist:
	.string "We read the four hundred and\n"
	.string "twelve names aloud, one a day.\p"
	.string "Today's was a schoolteacher. Her\n"
	.string "class came to listen.$"

OldCinderhall_Text_Volunteer:
	.string "The soil here is safe now! We're\n"
	.string "planting gardens where the yards\l"
	.string "were.$"

OldCinderhall_Text_TessIntro:
	.string "I read names for the LANTERN\n"
	.string "PRESS. Battle me between two!$"

OldCinderhall_Text_TessDefeat:
	.string "Breathe. Next name.$"

OldCinderhall_Text_TessPost:
	.string "Saying them out loud is\n"
	.string "different. They come back a bit.$"

OldCinderhall_Text_HoltIntro:
	.string "We rebuild one roof a week.\n"
	.string "Help, or battle! Battle it is!$"

OldCinderhall_Text_HoltDefeat:
	.string "Strong arms. Grab a hammer.$"

OldCinderhall_Text_HoltPost:
	.string "First roof goes on the bakery.\n"
	.string "Everyone agreed on that.$"

OldCinderhall_Text_IvyIntro:
	.string "These yards will bloom again!\n"
	.string "My POKéMON are proof!$"

OldCinderhall_Text_IvyDefeat:
	.string "You trampled my seedlings!$"

OldCinderhall_Text_IvyPost:
	.string "Just kidding. They're tougher\n"
	.string "than they look. So are we.$"

OldCinderhall_Text_PellIntro:
	.string "PELL: HALCYON's RENEWAL office.\n"
	.string "I have a demolition order for\l"
	.string "this district, signed and dated.\p"
	.string "The company may be gone, but the\n"
	.string "land deeds are not. The old town\l"
	.string "comes down, memorial and all.\p"
	.string "Unless you'd like to object in\n"
	.string "the only way you people know.$"

OldCinderhall_Text_PellDefeat:
	.string "PELL: ...Objection noted.$"

OldCinderhall_Text_PellAfter:
	.string "PELL: Keep your memorial. The\n"
	.string "order was signed by a man who's\l"
	.string "in a cell now anyway.\p"
	.string "Here. Take this, I won't need\n"
	.string "it where I'm going.$"

OldCinderhall_Text_CresseliaSettles:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The lanterns flicker. A pale\n"
	.string "shape settles on the memorial,\l"
	.string "quiet as a held breath.$"

OldCinderhall_Text_CresseliaStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CRESSELIA stays by the stone,\n"
	.string "watching over the names.$"

@ >>> family home (tools/ashen/gen_family_home.py)
OldCinderhall_OnLoad:
	call OldCinderhall_OnLoadRebuild
	goto_if_unset FLAG_ASHEN_HOME_OPEN, OldCinderhall_OnLoadEnd
	setmetatile 4, 8, 0x2A5, TRUE
OldCinderhall_OnLoadEnd:
	end

OldCinderhall_EventScript_FamilyDoor::
	lockall
	goto_if_set FLAG_ASHEN_HOME_OPEN, OldCinderhall_EventScript_FamilyDoorStands
	call EventScript_AshenCountPages
	goto_if_eq VAR_0x8004, 4, OldCinderhall_EventScript_FamilyDoorOpen
	msgbox OldCinderhall_Text_FamilyDoor, MSGBOX_DEFAULT
	goto_if_unset FLAG_ASHEN_PAGE_1, OldCinderhall_EventScript_FamilyDoorHint1
	goto_if_unset FLAG_ASHEN_PAGE_2, OldCinderhall_EventScript_FamilyDoorHint2
	goto_if_unset FLAG_ASHEN_PAGE_3, OldCinderhall_EventScript_FamilyDoorHint3
	goto_if_unset FLAG_ASHEN_PAGE_4, OldCinderhall_EventScript_FamilyDoorHint4
	releaseall
	end

OldCinderhall_EventScript_FamilyDoorHint1::
	msgbox OldCinderhall_FamilyHome_Text_DoorHint1, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, OldCinderhall_EventScript_FamilyDoorEnd
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox OldCinderhall_FamilyHome_Text_DoorCount, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_FamilyDoorEnd

OldCinderhall_EventScript_FamilyDoorHint2::
	msgbox OldCinderhall_FamilyHome_Text_DoorHint2, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, OldCinderhall_EventScript_FamilyDoorEnd
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox OldCinderhall_FamilyHome_Text_DoorCount, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_FamilyDoorEnd

OldCinderhall_EventScript_FamilyDoorHint3::
	msgbox OldCinderhall_FamilyHome_Text_DoorHint3, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, OldCinderhall_EventScript_FamilyDoorEnd
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox OldCinderhall_FamilyHome_Text_DoorCount, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_FamilyDoorEnd

OldCinderhall_EventScript_FamilyDoorHint4::
	msgbox OldCinderhall_FamilyHome_Text_DoorHint4, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, OldCinderhall_EventScript_FamilyDoorEnd
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox OldCinderhall_FamilyHome_Text_DoorCount, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_FamilyDoorEnd

OldCinderhall_EventScript_FamilyDoorEnd::
	releaseall
	end

OldCinderhall_EventScript_FamilyDoorOpen::
	msgbox OldCinderhall_FamilyHome_Text_DoorOpen, MSGBOX_DEFAULT
	playse SE_DOOR
	setflag FLAG_ASHEN_HOME_OPEN
	setmetatile 4, 8, 0x2A5, TRUE
	special DrawWholeMapView
	releaseall
	end

OldCinderhall_EventScript_FamilyDoorStands::
	msgbox OldCinderhall_FamilyHome_Text_DoorStands, MSGBOX_DEFAULT
	releaseall
	end
@ <<< family home

@ >>> wanted
OldCinderhall_OnTransitionWanted::
	setflag FLAG_TEMP_19
	goto_if_lt VAR_ASHEN_STORY, 39, OldCinderhall_OnTransitionWantedEnd
	goto_if_unset FLAG_ASHEN_BOUNTY_ALL, OldCinderhall_OnTransitionWantedEnd
	clearflag FLAG_TEMP_19
OldCinderhall_OnTransitionWantedEnd::
	return

OldCinderhall_EventScript_Wanted::
	trainerbattle_single TRAINER_WANTED_ORME, OldCinderhall_Text_WantedIntro, OldCinderhall_Text_WantedDefeat
	msgbox OldCinderhall_Text_WantedAfter, MSGBOX_AUTOCLOSE
	end

OldCinderhall_Text_WantedIntro:
	.string "PLANNER ORME: I drew the new\n"
	.string "city. Glass towers on this\l"
	.string "street. A plaza where the school\l"
	.string "was.\p"
	.string "I come back here to see what I'd\n"
	.string "have knocked down. I can't stop\l"
	.string "coming back.$"

OldCinderhall_Text_WantedDefeat:
	.string "The plan is... void.$"

OldCinderhall_Text_WantedAfter:
	.string "ORME: I measured every house on\n"
	.string "this street for demolition. Now\l"
	.string "I'm the only one who knows how\l"
	.string "big they were.$"

@ <<< wanted

@ >>> rebuild (tools/ashen/gen_strays.py)
OldCinderhall_OnLoadRebuild::
	goto_if_lt VAR_ASHEN_STORY, 39, OldCinderhall_OnLoadRebuildEnd
	special AshenRebuildStage
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_OnLoadRebuildBurn
	goto_if_lt VAR_RESULT, 1, OldCinderhall_OnLoadRebuildEnd
	call OldCinderhall_OnLoadRebuildClear
	goto_if_lt VAR_RESULT, 2, OldCinderhall_OnLoadRebuildEnd
	setmetatile 8, 5, 0x001, FALSE
	setmetatile 9, 5, 0x001, FALSE
	setmetatile 10, 5, 0x004, FALSE
	setmetatile 11, 5, 0x001, FALSE
	setmetatile 12, 5, 0x001, FALSE
	setmetatile 19, 5, 0x001, FALSE
	setmetatile 20, 5, 0x004, FALSE
	setmetatile 21, 5, 0x001, FALSE
	setmetatile 22, 5, 0x001, FALSE
	setmetatile 23, 5, 0x001, FALSE
	setmetatile 8, 6, 0x001, FALSE
	setmetatile 9, 6, 0x001, FALSE
	setmetatile 10, 6, 0x001, FALSE
	setmetatile 11, 6, 0x004, FALSE
	setmetatile 12, 6, 0x001, FALSE
	setmetatile 19, 6, 0x001, FALSE
	setmetatile 20, 6, 0x001, FALSE
	setmetatile 21, 6, 0x004, FALSE
	setmetatile 22, 6, 0x001, FALSE
	setmetatile 23, 6, 0x001, FALSE
	setmetatile 8, 7, 0x001, FALSE
	setmetatile 9, 7, 0x001, FALSE
	setmetatile 10, 7, 0x001, FALSE
	setmetatile 11, 7, 0x001, FALSE
	setmetatile 12, 7, 0x004, FALSE
	setmetatile 19, 7, 0x001, FALSE
	setmetatile 20, 7, 0x001, FALSE
	setmetatile 21, 7, 0x001, FALSE
	setmetatile 22, 7, 0x004, FALSE
	setmetatile 23, 7, 0x001, FALSE
	setmetatile 8, 8, 0x004, FALSE
	setmetatile 9, 8, 0x001, FALSE
	setmetatile 10, 8, 0x001, FALSE
	setmetatile 21, 8, 0x001, FALSE
	setmetatile 22, 8, 0x001, FALSE
	setmetatile 23, 8, 0x004, FALSE
	setmetatile 8, 9, 0x001, FALSE
	setmetatile 9, 9, 0x004, FALSE
	setmetatile 10, 9, 0x001, FALSE
	setmetatile 21, 9, 0x001, FALSE
	setmetatile 22, 9, 0x001, FALSE
	setmetatile 23, 9, 0x001, FALSE
	setmetatile 8, 10, 0x001, FALSE
	setmetatile 9, 10, 0x001, FALSE
	setmetatile 10, 10, 0x004, FALSE
	setmetatile 21, 10, 0x001, FALSE
	setmetatile 22, 10, 0x001, FALSE
	setmetatile 23, 10, 0x001, FALSE
	setmetatile 8, 16, 0x001, FALSE
	setmetatile 9, 16, 0x001, FALSE
	setmetatile 10, 16, 0x001, FALSE
	setmetatile 21, 16, 0x004, FALSE
	setmetatile 22, 16, 0x001, FALSE
	setmetatile 8, 17, 0x001, FALSE
	setmetatile 9, 17, 0x001, FALSE
	setmetatile 10, 17, 0x001, FALSE
	setmetatile 11, 17, 0x001, FALSE
	setmetatile 12, 17, 0x004, FALSE
	setmetatile 19, 17, 0x001, FALSE
	setmetatile 20, 17, 0x001, FALSE
	setmetatile 21, 17, 0x001, FALSE
	setmetatile 22, 17, 0x004, FALSE
	setmetatile 8, 18, 0x004, FALSE
	setmetatile 9, 18, 0x001, FALSE
	setmetatile 10, 18, 0x001, FALSE
	setmetatile 11, 18, 0x001, FALSE
	setmetatile 12, 18, 0x001, FALSE
	setmetatile 19, 18, 0x001, FALSE
	setmetatile 20, 18, 0x001, FALSE
	setmetatile 21, 18, 0x001, FALSE
	setmetatile 22, 18, 0x001, FALSE
	setmetatile 8, 19, 0x001, FALSE
	setmetatile 9, 19, 0x004, FALSE
	setmetatile 10, 19, 0x001, FALSE
	setmetatile 11, 19, 0x001, FALSE
	setmetatile 12, 19, 0x001, FALSE
	setmetatile 19, 19, 0x004, FALSE
	setmetatile 20, 19, 0x001, FALSE
	setmetatile 21, 19, 0x001, FALSE
	setmetatile 22, 19, 0x001, FALSE
	setmetatile 2, 24, 0x001, FALSE
	setmetatile 3, 24, 0x001, FALSE
	setmetatile 4, 24, 0x004, FALSE
	setmetatile 5, 24, 0x001, FALSE
	setmetatile 2, 25, 0x001, FALSE
	setmetatile 3, 25, 0x001, FALSE
	setmetatile 4, 25, 0x001, FALSE
	setmetatile 5, 25, 0x004, FALSE
	setmetatile 11, 25, 0x001, FALSE
	setmetatile 12, 25, 0x001, FALSE
	setmetatile 13, 25, 0x001, FALSE
	setmetatile 2, 26, 0x001, FALSE
	setmetatile 3, 26, 0x001, FALSE
	setmetatile 4, 26, 0x001, FALSE
	setmetatile 5, 26, 0x001, FALSE
	setmetatile 11, 26, 0x004, FALSE
	setmetatile 12, 26, 0x001, FALSE
	setmetatile 13, 26, 0x001, FALSE
	setmetatile 2, 27, 0x004, FALSE
	setmetatile 3, 27, 0x001, FALSE
	setmetatile 4, 27, 0x001, FALSE
	setmetatile 5, 27, 0x001, FALSE
	setmetatile 11, 27, 0x001, FALSE
	setmetatile 12, 27, 0x004, FALSE
	setmetatile 13, 27, 0x001, FALSE
	goto OldCinderhall_OnLoadRebuildEnd
OldCinderhall_OnLoadRebuildBurn::
	goto_if_lt VAR_RESULT, 2, OldCinderhall_OnLoadRebuildEnd
	call OldCinderhall_OnLoadRebuildClear
OldCinderhall_OnLoadRebuildEnd::
	return

OldCinderhall_OnLoadRebuildClear::
	setmetatile 5, 13, 0x223, FALSE
	setmetatile 6, 13, 0x223, FALSE
	setmetatile 27, 13, 0x223, FALSE
	setmetatile 28, 13, 0x223, FALSE
	setmetatile 15, 19, 0x223, FALSE
	setmetatile 16, 19, 0x223, FALSE
	setmetatile 22, 22, 0x223, FALSE
	setmetatile 23, 22, 0x223, FALSE
	setmetatile 25, 10, 0x218, FALSE
	setmetatile 26, 10, 0x218, FALSE
	setmetatile 25, 11, 0x218, FALSE
	setmetatile 26, 11, 0x218, FALSE
	setmetatile 9, 20, 0x218, FALSE
	setmetatile 10, 20, 0x218, FALSE
	setmetatile 9, 21, 0x223, FALSE
	setmetatile 10, 21, 0x223, FALSE
	return

OldCinderhall_OnTransitionRebuild::
	setflag FLAG_TEMP_11
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
	setflag FLAG_TEMP_15
	goto_if_lt VAR_ASHEN_STORY, 39, OldCinderhall_OnTransitionRebuildEnd
	special AshenRebuildStage
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_OnTransitionRebuildBurn
	goto_if_lt VAR_RESULT, 3, OldCinderhall_OnTransitionRebuildEnd
	clearflag FLAG_TEMP_12
	goto_if_lt VAR_RESULT, 4, OldCinderhall_OnTransitionRebuildEnd
	clearflag FLAG_TEMP_14
	goto OldCinderhall_OnTransitionRebuildEnd
OldCinderhall_OnTransitionRebuildBurn::
	goto_if_lt VAR_RESULT, 1, OldCinderhall_OnTransitionRebuildEnd
	clearflag FLAG_TEMP_11
	goto_if_lt VAR_RESULT, 3, OldCinderhall_OnTransitionRebuildEnd
	clearflag FLAG_TEMP_13
	goto_if_lt VAR_RESULT, 4, OldCinderhall_OnTransitionRebuildEnd
	clearflag FLAG_TEMP_15
OldCinderhall_OnTransitionRebuildEnd::
	return

OldCinderhall_EventScript_Rebuild::
	lock
	faceplayer
	call OldCinderhall_EventScript_RebuildRewards
	special AshenRebuildStage
	goto_if_eq VAR_RESULT, 4, OldCinderhall_EventScript_RebuildDone
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildIntroBurn
	msgbox OldCinderhall_Text_RebuildIntroSeal, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStatus
OldCinderhall_EventScript_RebuildIntroBurn::
	msgbox OldCinderhall_Text_RebuildIntroBurn, MSGBOX_DEFAULT
OldCinderhall_EventScript_RebuildStatus::
	special AshenRebuildStage
	goto_if_eq VAR_0x8006, 1, OldCinderhall_EventScript_RebuildNameSeal0
	goto_if_eq VAR_0x8006, 2, OldCinderhall_EventScript_RebuildNameSeal1
	goto_if_eq VAR_0x8006, 3, OldCinderhall_EventScript_RebuildNameSeal2
	goto_if_eq VAR_0x8006, 4, OldCinderhall_EventScript_RebuildNameSeal3
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameSeal0::
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildNameBurn0
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageSeal0
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameBurn0::
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageBurn0
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameSeal1::
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildNameBurn1
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageSeal1
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameBurn1::
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageBurn1
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameSeal2::
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildNameBurn2
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageSeal2
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameBurn2::
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageBurn2
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameSeal3::
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildNameBurn3
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageSeal3
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildNameBurn3::
	bufferstring STR_VAR_2, OldCinderhall_Text_RebuildStageBurn3
	goto OldCinderhall_EventScript_RebuildMenu
OldCinderhall_EventScript_RebuildMenu::
	showmoneybox 19, 0
	message OldCinderhall_Text_RebuildNeed
	waitmessage
	dynmultipush OldCinderhall_Text_RebuildGive0, 1
	dynmultipush OldCinderhall_Text_RebuildGive1, 2
	dynmultipush OldCinderhall_Text_RebuildGive2, 3
	dynmultipush OldCinderhall_Text_RebuildGive3, 4
	dynmultipush OldCinderhall_Text_RebuildGiveValuables, 5
	dynmultipush OldCinderhall_Text_RebuildGiveNone, 0
	dynmultistack 0, 0, FALSE, 6, FALSE, 1, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 1, OldCinderhall_EventScript_RebuildMoney0
	goto_if_eq VAR_RESULT, 2, OldCinderhall_EventScript_RebuildMoney1
	goto_if_eq VAR_RESULT, 3, OldCinderhall_EventScript_RebuildMoney2
	goto_if_eq VAR_RESULT, 4, OldCinderhall_EventScript_RebuildMoney3
	goto_if_eq VAR_RESULT, 5, OldCinderhall_EventScript_RebuildValuables
	hidemoneybox
	msgbox OldCinderhall_Text_RebuildBye, MSGBOX_DEFAULT
	release
	end

OldCinderhall_EventScript_RebuildMoney0::
	checkmoney 1000
	goto_if_eq VAR_RESULT, FALSE, OldCinderhall_EventScript_RebuildPoor
	removemoney 1000
	updatemoneybox
	playse SE_SHOP
	setvar VAR_0x8004, 10
	special AshenRebuildAdd
	msgbox OldCinderhall_Text_RebuildThanks, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildAfterGift

OldCinderhall_Text_RebuildGive0:
	.string "¥1,000$"

OldCinderhall_EventScript_RebuildMoney1::
	checkmoney 5000
	goto_if_eq VAR_RESULT, FALSE, OldCinderhall_EventScript_RebuildPoor
	removemoney 5000
	updatemoneybox
	playse SE_SHOP
	setvar VAR_0x8004, 50
	special AshenRebuildAdd
	msgbox OldCinderhall_Text_RebuildThanks, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildAfterGift

OldCinderhall_Text_RebuildGive1:
	.string "¥5,000$"

OldCinderhall_EventScript_RebuildMoney2::
	checkmoney 10000
	goto_if_eq VAR_RESULT, FALSE, OldCinderhall_EventScript_RebuildPoor
	removemoney 10000
	updatemoneybox
	playse SE_SHOP
	setvar VAR_0x8004, 100
	special AshenRebuildAdd
	msgbox OldCinderhall_Text_RebuildThanks, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildAfterGift

OldCinderhall_Text_RebuildGive2:
	.string "¥10,000$"

OldCinderhall_EventScript_RebuildMoney3::
	checkmoney 50000
	goto_if_eq VAR_RESULT, FALSE, OldCinderhall_EventScript_RebuildPoor
	removemoney 50000
	updatemoneybox
	playse SE_SHOP
	setvar VAR_0x8004, 500
	special AshenRebuildAdd
	msgbox OldCinderhall_Text_RebuildThanks, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildAfterGift

OldCinderhall_Text_RebuildGive3:
	.string "¥50,000$"

OldCinderhall_Text_RebuildGiveValuables:
	.string "VALUABLES$"

OldCinderhall_Text_RebuildGiveNone:
	.string "NOTHING$"

OldCinderhall_EventScript_RebuildPoor::
	msgbox OldCinderhall_Text_RebuildPoor, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStatus

OldCinderhall_EventScript_RebuildValuables::
	special AshenRebuildValuables
	goto_if_eq VAR_RESULT, 0, OldCinderhall_EventScript_RebuildNoValuables
	msgbox OldCinderhall_Text_RebuildValuablesAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldCinderhall_EventScript_RebuildStatus
	special AshenRebuildDonateValuables
	playse SE_SHOP
	msgbox OldCinderhall_Text_RebuildThanks, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildAfterGift

OldCinderhall_EventScript_RebuildNoValuables::
	msgbox OldCinderhall_Text_RebuildNoValuables, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStatus

OldCinderhall_EventScript_RebuildAfterGift::
	special AshenRebuildStage
	goto_if_le VAR_RESULT, VAR_0x8005, OldCinderhall_EventScript_RebuildStatus
	hidemoneybox
	call OldCinderhall_EventScript_RebuildRewards
	closemessage
	fadescreen FADE_TO_BLACK
	special AshenMT_RefreshMapInPlace
	waitstate
	release
	end

OldCinderhall_EventScript_RebuildRewards::
	special AshenRebuildStage
	goto_if_le VAR_RESULT, VAR_0x8005, OldCinderhall_EventScript_RebuildRewardsEnd
	goto_if_eq VAR_0x8005, 0, OldCinderhall_EventScript_RebuildStage0
	goto_if_eq VAR_0x8005, 1, OldCinderhall_EventScript_RebuildStage1
	goto_if_eq VAR_0x8005, 2, OldCinderhall_EventScript_RebuildStage2
	goto_if_eq VAR_0x8005, 3, OldCinderhall_EventScript_RebuildStage3
OldCinderhall_EventScript_RebuildRewardsEnd::
	return

OldCinderhall_EventScript_RebuildStage0::
	playfanfare MUS_OBTAIN_BADGE
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildStage0Burn
	msgbox OldCinderhall_Text_RebuildDoneSeal0, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStage0Give
OldCinderhall_EventScript_RebuildStage0Burn::
	msgbox OldCinderhall_Text_RebuildDoneBurn0, MSGBOX_DEFAULT
OldCinderhall_EventScript_RebuildStage0Give::
	waitfanfare
	giveitem ITEM_RARE_CANDY, 3
	special AshenRebuildMarkRewarded
	goto OldCinderhall_EventScript_RebuildRewards

OldCinderhall_Text_RebuildDoneSeal0:
	.string "ROSALIND: The tow trucks came at\n"
	.string "dawn. Every wreck, every burnt\l"
	.string "thicket, gone. You can see the\l"
	.string "street now!$"

OldCinderhall_Text_RebuildDoneBurn0:
	.string "ASHFORD: Four braziers on the\n"
	.string "avenue, lit and fed. The fire\l"
	.string "walks the road again.$"

OldCinderhall_Text_RebuildStageSeal0:
	.string "CLEAR THE STREETS$"

OldCinderhall_Text_RebuildStageBurn0:
	.string "LIGHT THE BRAZIERS$"

OldCinderhall_EventScript_RebuildStage1::
	playfanfare MUS_OBTAIN_BADGE
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildStage1Burn
	msgbox OldCinderhall_Text_RebuildDoneSeal1, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStage1Give
OldCinderhall_EventScript_RebuildStage1Burn::
	msgbox OldCinderhall_Text_RebuildDoneBurn1, MSGBOX_DEFAULT
OldCinderhall_EventScript_RebuildStage1Give::
	waitfanfare
	giveitem ITEM_PP_MAX, 2
	special AshenRebuildMarkRewarded
	goto OldCinderhall_EventScript_RebuildRewards

OldCinderhall_Text_RebuildDoneSeal1:
	.string "ROSALIND: Grass seed in every\n"
	.string "yard, and the first flowers\l"
	.string "already. GARDENSHADE sent the\l"
	.string "seed. FERN says hello.$"

OldCinderhall_Text_RebuildDoneBurn1:
	.string "ASHFORD: The pilgrim road is\n"
	.string "clear. No more wrecks between the\l"
	.string "faithful and the stone.$"

OldCinderhall_Text_RebuildStageSeal1:
	.string "GREEN THE YARDS$"

OldCinderhall_Text_RebuildStageBurn1:
	.string "CLEAR THE PILGRIM ROAD$"

OldCinderhall_EventScript_RebuildStage2::
	playfanfare MUS_OBTAIN_BADGE
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildStage2Burn
	msgbox OldCinderhall_Text_RebuildDoneSeal2, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStage2Give
OldCinderhall_EventScript_RebuildStage2Burn::
	msgbox OldCinderhall_Text_RebuildDoneBurn2, MSGBOX_DEFAULT
OldCinderhall_EventScript_RebuildStage2Give::
	waitfanfare
	giveitem ITEM_ABILITY_PATCH
	special AshenRebuildMarkRewarded
	goto OldCinderhall_EventScript_RebuildRewards

OldCinderhall_Text_RebuildDoneSeal2:
	.string "ROSALIND: Three families have\n"
	.string "their keys back. Three! We had a\l"
	.string "party in the street last night.$"

OldCinderhall_Text_RebuildDoneBurn2:
	.string "ASHFORD: They come now. Every day\n"
	.string "a few more, carrying their lamps.\l"
	.string "The faithful gather.$"

OldCinderhall_Text_RebuildStageSeal2:
	.string "OPEN THE HOUSES$"

OldCinderhall_Text_RebuildStageBurn2:
	.string "GATHER THE FAITHFUL$"

OldCinderhall_EventScript_RebuildStage3::
	playfanfare MUS_OBTAIN_BADGE
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildStage3Burn
	msgbox OldCinderhall_Text_RebuildDoneSeal3, MSGBOX_DEFAULT
	goto OldCinderhall_EventScript_RebuildStage3Give
OldCinderhall_EventScript_RebuildStage3Burn::
	msgbox OldCinderhall_Text_RebuildDoneBurn3, MSGBOX_DEFAULT
OldCinderhall_EventScript_RebuildStage3Give::
	waitfanfare
	giveitem ITEM_GOLD_BOTTLE_CAP, 2
	special AshenRebuildMarkRewarded
	goto OldCinderhall_EventScript_RebuildRewards

OldCinderhall_Text_RebuildDoneSeal3:
	.string "ROSALIND: That's it. That's the\n"
	.string "last of it. OLD CINDERHALL is a\l"
	.string "town again. Not what it was.\l"
	.string "Something new. Ours.$"

OldCinderhall_Text_RebuildDoneBurn3:
	.string "ASHFORD: The shrine is raised.\n"
	.string "The memorial burns with candles\l"
	.string "that will never go out. The ash\l"
	.string "is honoured.$"

OldCinderhall_Text_RebuildStageSeal3:
	.string "HOME AGAIN$"

OldCinderhall_Text_RebuildStageBurn3:
	.string "RAISE THE SHRINE$"

OldCinderhall_EventScript_RebuildDone::
	goto_if_set FLAG_REQUIEM_BURN, OldCinderhall_EventScript_RebuildDoneBurn
	msgbox OldCinderhall_Text_RebuildAllSeal, MSGBOX_DEFAULT
	release
	end
OldCinderhall_EventScript_RebuildDoneBurn::
	msgbox OldCinderhall_Text_RebuildAllBurn, MSGBOX_DEFAULT
	release
	end

OldCinderhall_Text_RebuildIntroSeal:
	.string "ROSALIND: LANTERN PRESS\n"
	.string "rebuilding committee. We're\l"
	.string "bringing OLD CINDERHALL back, one\l"
	.string "street at a time.\p"
	.string "Money helps. So do valuables:\n"
	.string "nuggets, pearls, relics. We sell\l"
	.string "them on for timber and glass.$"

OldCinderhall_Text_RebuildIntroBurn:
	.string "ASHFORD: The Covenant raises a\n"
	.string "shrine here, where the fire first\l"
	.string "answered. Every gift feeds the\l"
	.string "flame.\p"
	.string "Coin, or treasures: nuggets,\n"
	.string "pearls, old relics. The faithful\l"
	.string "turn them into fire.$"

OldCinderhall_Text_RebuildNeed:
	.string "Next: {STR_VAR_2}. It needs\n"
	.string "¥{STR_VAR_3} more. Will you give?$"

OldCinderhall_Text_RebuildThanks:
	.string "Thank you. Every bit goes into\n"
	.string "the town.$"

OldCinderhall_Text_RebuildPoor:
	.string "You don't have that much on you.$"

OldCinderhall_Text_RebuildNoValuables:
	.string "You're not carrying anything of\n"
	.string "value. Nuggets, pearls, stardust,\l"
	.string "relics: those all help.$"

OldCinderhall_Text_RebuildValuablesAsk:
	.string "Give every valuable in your BAG?\n"
	.string "They're worth ¥{STR_VAR_2} to us.$"

OldCinderhall_Text_RebuildBye:
	.string "Come back any time. The town will\n"
	.string "still be here. That's the point.$"

OldCinderhall_Text_RebuildAllSeal:
	.string "ROSALIND: OLD CINDERHALL is home\n"
	.string "again. Go and walk it. That's all\l"
	.string "the thanks we need.$"

OldCinderhall_Text_RebuildAllBurn:
	.string "ASHFORD: The shrine burns. Go to\n"
	.string "the stone and see. The ash is\l"
	.string "remembered.$"

OldCinderhall_EventScript_RebuildCarpenter::
	msgbox OldCinderhall_EventScript_RebuildCarpenterText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildCarpenterText:
	.string "CARPENTER: New roof beams on the\n"
	.string "old bakery. Smell that? Sawdust\l"
	.string "instead of ash.$"

OldCinderhall_EventScript_RebuildSweeper::
	msgbox OldCinderhall_EventScript_RebuildSweeperText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildSweeperText:
	.string "NEIGHBOUR: I swept this step\n"
	.string "every morning for twenty years.\l"
	.string "Eight years off. My arm\l"
	.string "remembers.$"

OldCinderhall_EventScript_RebuildKid::
	msgbox OldCinderhall_EventScript_RebuildKidText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildKidText:
	.string "BOY: My gran says this was her\n"
	.string "street. Now it's mine too!$"

OldCinderhall_EventScript_RebuildMother::
	msgbox OldCinderhall_EventScript_RebuildMotherText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildMotherText:
	.string "MOTHER: We were in the camp the\n"
	.string "whole forty days. Now we're home.\l"
	.string "Really home.$"

OldCinderhall_EventScript_RebuildElder::
	msgbox OldCinderhall_EventScript_RebuildElderText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildElderText:
	.string "ELDER: Four hundred and twelve\n"
	.string "names on that stone. Tonight\l"
	.string "there are lights in the windows\l"
	.string "again. Both are true.$"

OldCinderhall_EventScript_RebuildFiddler::
	msgbox OldCinderhall_EventScript_RebuildFiddlerText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildFiddlerText:
	.string "FIDDLER: First tune on the square\n"
	.string "since the ASHFALL. Requests?\l"
	.string "Anything but the Requiem.$"

OldCinderhall_EventScript_RebuildPilgrim1::
	msgbox OldCinderhall_EventScript_RebuildPilgrim1Text, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildPilgrim1Text:
	.string "PILGRIM: We walked from the Spire\n"
	.string "with our lamps lit. The fire\l"
	.string "remembers this road.$"

OldCinderhall_EventScript_RebuildPilgrim2::
	msgbox OldCinderhall_EventScript_RebuildPilgrim2Text, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildPilgrim2Text:
	.string "PILGRIM: My daughter's name is on\n"
	.string "the stone. I bring her an ember\l"
	.string "every year.$"

OldCinderhall_EventScript_RebuildAttendant::
	msgbox OldCinderhall_EventScript_RebuildAttendantText, MSGBOX_NPC
	end

OldCinderhall_EventScript_RebuildAttendantText:
	.string "ATTENDANT: The shrine stays lit.\n"
	.string "Night and day. Someone must\l"
	.string "always be awake for them.$"

@ <<< rebuild

@ >>> ashfall (tools/ashen/gen_strays.py)
OldCinderhall_OnTransitionAshfall::
	setflag FLAG_TEMP_16
	special AshenAshfallDay
	goto_if_eq VAR_RESULT, FALSE, OldCinderhall_OnTransitionAshfallEnd
	clearflag FLAG_TEMP_16
OldCinderhall_OnTransitionAshfallEnd::
	return

@ <<< ashfall
