@ Ashen Requiem postgame: MIREWOOD (lower Route 119 as LAYOUT_MIREWOOD, vanilla Fortree tiles), behind Gardenshade's
@ tunnel. Built by tools/ashen/gen_postgame_mire.py. Halcyon drained the Core's coolant here for eight years.
@   BURN: ash weather + grey tint (fieldmap.c). The fire went into the peat. Covenant burners, Halcyon sludge haulers;
@         SISTER MAELIS on the black pool beach (raft out to it); beat her -> ENTEI comes out of the smoke.
@   SEAL: rain + swamp-murk tint. Fern's students and Lantern Press volunteers clean it up; VOSS has been tipping old
@         coolant back in at night so the cleanup fails; beat him -> PECHARUNT climbs out of the last black water.
@ The tunnel only opens at story 39, so one of the two Requiem flags is always set here.

Mirewood_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Mirewood_OnTransition
	.byte 0

Mirewood_OnTransition:
	call Mirewood_OnTransitionWanted
	call Mirewood_OnTransitionRoamer
	setflag FLAG_HIDE_MIRE_BURN
	setflag FLAG_HIDE_MIRE_SEAL
	setflag FLAG_HIDE_MIRE_MAELIS
	setflag FLAG_HIDE_MIRE_VOSS
	setflag FLAG_HIDE_MIRE_ENTEI
	setflag FLAG_HIDE_MIRE_PECHARUNT
	goto_if_set FLAG_REQUIEM_BURN, Mirewood_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, Mirewood_EventScript_SetupSeal
	end

Mirewood_EventScript_SetupBurn::
	clearflag FLAG_HIDE_MIRE_BURN
	setweather WEATHER_VOLCANIC_ASH
	doweather
	goto_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_MIRE_MAELIS
	end

Mirewood_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_ENTEI_CAUGHT, Mirewood_EventScript_SetupEnd
	clearflag FLAG_HIDE_MIRE_ENTEI
	end

Mirewood_EventScript_SetupSeal::
	clearflag FLAG_HIDE_MIRE_SEAL
	setweather WEATHER_RAIN
	doweather
	goto_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_MIRE_VOSS
	end

Mirewood_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_PECHARUNT_CAUGHT, Mirewood_EventScript_SetupEnd
	clearflag FLAG_HIDE_MIRE_PECHARUNT
Mirewood_EventScript_SetupEnd::
	end

@ ---------------- both endings ----------------
Mirewood_EventScript_Student::
	lock
	faceplayer
	msgbox Mirewood_Text_Student, MSGBOX_DEFAULT
	goto_if_set FLAG_REQUIEM_BURN, Mirewood_EventScript_StudentBurn
	msgbox Mirewood_Text_StudentSeal, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_StudentBurn::
	msgbox Mirewood_Text_StudentBurn, MSGBOX_DEFAULT
	release
	end

@ ---------------- BURN people ----------------
Mirewood_EventScript_Burner::
	msgbox Mirewood_Text_Burner, MSGBOX_NPC
	end

Mirewood_EventScript_Lookout::
	msgbox Mirewood_Text_Lookout, MSGBOX_NPC
	end

Mirewood_EventScript_Tallow::
	trainerbattle_single TRAINER_MIRE_TALLOW, Mirewood_Text_TallowIntro, Mirewood_Text_TallowDefeat
	msgbox Mirewood_Text_TallowPost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Cask::
	trainerbattle_single TRAINER_MIRE_CASK, Mirewood_Text_CaskIntro, Mirewood_Text_CaskDefeat
	msgbox Mirewood_Text_CaskPost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Bracken::
	trainerbattle_single TRAINER_MIRE_BRACKEN, Mirewood_Text_BrackenIntro, Mirewood_Text_BrackenDefeat
	msgbox Mirewood_Text_BrackenPost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Maelis::
	lock
	faceplayer
	msgbox Mirewood_Text_MaelisIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_MIRE_MAELIS, Mirewood_Text_MaelisDefeat
	msgbox Mirewood_Text_MaelisAfter, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	msgbox Mirewood_Text_MaelisLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_MIRE_BOSS_BEATEN
	removeobject LOCALID_MIRE_MAELIS
	fadescreen FADE_FROM_BLACK
	msgbox Mirewood_Text_SmokeMoves, MSGBOX_DEFAULT
	closemessage
	delay 30
	clearflag FLAG_HIDE_MIRE_ENTEI
	addobject LOCALID_MIRE_ENTEI
	playmoncry SPECIES_ENTEI, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Mirewood_Text_EnteiAppears, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_Entei::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ENTEI, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_ENTEI, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Mirewood_EventScript_EnteiCaught
	msgbox Mirewood_Text_EnteiStays, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_EnteiCaught::
	setflag FLAG_ASHEN_ENTEI_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL people ----------------
Mirewood_EventScript_Volunteer::
	msgbox Mirewood_Text_Volunteer, MSGBOX_NPC
	end

Mirewood_EventScript_Sampler::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Mirewood_EventScript_SamplerAfter
	msgbox Mirewood_Text_Sampler, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_SamplerAfter::
	msgbox Mirewood_Text_SamplerAfter, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_Sedge::
	trainerbattle_single TRAINER_MIRE_SEDGE, Mirewood_Text_SedgeIntro, Mirewood_Text_SedgeDefeat
	msgbox Mirewood_Text_SedgePost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Tollan::
	trainerbattle_single TRAINER_MIRE_TOLLAN, Mirewood_Text_TollanIntro, Mirewood_Text_TollanDefeat
	msgbox Mirewood_Text_TollanPost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Marsh::
	trainerbattle_single TRAINER_MIRE_MARSH, Mirewood_Text_MarshIntro, Mirewood_Text_MarshDefeat
	msgbox Mirewood_Text_MarshPost, MSGBOX_AUTOCLOSE
	end

Mirewood_EventScript_Voss::
	lock
	faceplayer
	msgbox Mirewood_Text_VossIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_MIRE_VOSS, Mirewood_Text_VossDefeat
	msgbox Mirewood_Text_VossAfter, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	msgbox Mirewood_Text_VossLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_MIRE_BOSS_BEATEN
	removeobject LOCALID_MIRE_VOSS
	fadescreen FADE_FROM_BLACK
	msgbox Mirewood_Text_PoolDrains, MSGBOX_DEFAULT
	closemessage
	delay 30
	clearflag FLAG_HIDE_MIRE_PECHARUNT
	addobject LOCALID_MIRE_PECHARUNT
	playmoncry SPECIES_PECHARUNT, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Mirewood_Text_PecharuntAppears, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_Pecharunt::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_PECHARUNT, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_PECHARUNT, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Mirewood_EventScript_PecharuntCaught
	msgbox Mirewood_Text_PecharuntStays, MSGBOX_DEFAULT
	release
	end

Mirewood_EventScript_PecharuntCaught::
	setflag FLAG_ASHEN_PECHARUNT_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- text ----------------
Mirewood_Text_Student:
	.string "FERN'S STUDENT: Welcome to\n"
	.string "MIREWOOD.\p"
	.string "HALCYON poured concrete over that\n"
	.string "tunnel so nobody would come look.\p"
	.string "The CORE's coolant drained out\n"
	.string "here. Eight years of it.$"

Mirewood_Text_StudentBurn:
	.string "Then the fire came down the old\n"
	.string "line and got into the peat.\p"
	.string "It's still burning, under our\n"
	.string "feet. You can smell it.\p"
	.string "FERN's field station is the pump\n"
	.string "house up the path. Rest there.$"

Mirewood_Text_StudentSeal:
	.string "Since the CORE was sealed, nothing\n"
	.string "new runs in. We pull the old\l"
	.string "sludge out a bucket at a time.\p"
	.string "FERN's field station is the pump\n"
	.string "house up the path. Rest there.$"

Mirewood_Text_Burner:
	.string "COVENANT BURNER: Sister MAELIS\n"
	.string "lit the CORE. We finish the job.\p"
	.string "These reeds drank HALCYON's poison\n"
	.string "for eight years. Let them burn\l"
	.string "clean.$"

Mirewood_Text_Lookout:
	.string "HALCYON FOREMAN: Don't look at me\n"
	.string "like that.\p"
	.string "The company's gone. Somebody has\n"
	.string "to sell what it left behind.\p"
	.string "CORE sludge glows in the dark.\n"
	.string "Collectors pay for that.$"

Mirewood_Text_TallowIntro:
	.string "Fire is a mercy. Stand still\n"
	.string "and let it reach you.$"

Mirewood_Text_TallowDefeat:
	.string "Burned out...$"

Mirewood_Text_TallowPost:
	.string "The peat will burn for a year.\n"
	.string "Maybe ten.\p"
	.string "Then something new grows. That's\n"
	.string "the whole point.$"

Mirewood_Text_CaskIntro:
	.string "These drums are spoken for!\n"
	.string "Back off!$"

Mirewood_Text_CaskDefeat:
	.string "Fine! Take a drum! ...You don't\n"
	.string "want a drum?$"

Mirewood_Text_CaskPost:
	.string "Every drum's stamped OUTFALL 3.\n"
	.string "Nobody ever asked what that meant.$"

Mirewood_Text_BrackenIntro:
	.string "The fire turns up all sorts in\n"
	.string "the mud. Finders keepers!$"

Mirewood_Text_BrackenDefeat:
	.string "Lost that one in the muck.$"

Mirewood_Text_BrackenPost:
	.string "Found a HALCYON badge down there\n"
	.string "once. Wish I'd left it.$"

Mirewood_Text_MaelisIntro:
	.string "MAELIS: ...You came across the\n"
	.string "water. Then you've seen it.\p"
	.string "I told my people the fire would\n"
	.string "make the city clean. It did.\p"
	.string "It also found the peat. It has\n"
	.string "burned down here for weeks.\p"
	.string "I do not regret the choice. I\n"
	.string "regret not walking here first.\p"
	.string "You chose it with me. Show me\n"
	.string "you can still fight for something.$"

Mirewood_Text_MaelisDefeat:
	.string "MAELIS: Yes. That is the fire I\n"
	.string "hoped to light.$"

Mirewood_Text_MaelisAfter:
	.string "MAELIS: Take this. A HALCYON\n"
	.string "chemist left it in the reeds.$"

Mirewood_Text_MaelisLeaves:
	.string "MAELIS: I will walk the burn line.\n"
	.string "Whoever lit it should tend it.$"

Mirewood_Text_SmokeMoves:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The smoke over the pool parts.\n"
	.string "Something runs out of it!$"

Mirewood_Text_EnteiAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ENTEI stands on the beach, the\n"
	.string "peat smoke curling around it.$"

Mirewood_Text_EnteiStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ENTEI shakes off the ash and\n"
	.string "keeps watching the fire.$"

Mirewood_Text_Volunteer:
	.string "LANTERN PRESS VOLUNTEER: Reeds\n"
	.string "drink the poison out of the water.\p"
	.string "That's what FERN says. So we\n"
	.string "plant reeds. Thousands of them.\p"
	.string "One for every name. Then some.$"

Mirewood_Text_Sampler:
	.string "FERN'S STUDENT: The samples get\n"
	.string "cleaner every week.\p"
	.string "Except at the black pool. Someone\n"
	.string "keeps tipping old coolant back in\l"
	.string "at night.\p"
	.string "You'd need a RAFT to get out\n"
	.string "there. Whoever it is has one.$"

Mirewood_Text_SamplerAfter:
	.string "FERN'S STUDENT: The black pool\n"
	.string "reads clean for the first time.\p"
	.string "Well. Cleaner. I'll take it.$"

Mirewood_Text_SedgeIntro:
	.string "Careful where you step! These\n"
	.string "reeds took all morning!$"

Mirewood_Text_SedgeDefeat:
	.string "My reeds survived, at least.$"

Mirewood_Text_SedgePost:
	.string "A reed bed cleans water slower\n"
	.string "than you'd think. But it never\l"
	.string "stops.$"

Mirewood_Text_TollanIntro:
	.string "Drainage crew! I've shoveled\n"
	.string "sludge all day. A battle sounds\l"
	.string "like a break!$"

Mirewood_Text_TollanDefeat:
	.string "Back to the shovel.$"

Mirewood_Text_TollanPost:
	.string "Every bucket goes to FERN's lab.\n"
	.string "Most of it tests as CORE coolant.$"

Mirewood_Text_MarshIntro:
	.string "FERN says a good trainer reads a\n"
	.string "swamp like a book. Let's see!$"

Mirewood_Text_MarshDefeat:
	.string "I should study harder.$"

Mirewood_Text_MarshPost:
	.string "MIREWOOD wasn't toxic before\n"
	.string "HALCYON. The old maps call it\l"
	.string "COLDWATER FEN.$"

Mirewood_Text_VossIntro:
	.string "VOSS: You. The engineer's kid.\p"
	.string "If FERN's people prove what's in\n"
	.string "this pool, every family in\l"
	.string "CINDERHALL sues HALCYON.\p"
	.string "So I tip the old drums back in.\n"
	.string "The samples come back dirty, the\l"
	.string "cleanup fails, the case fails.\p"
	.string "I kept the burn manifest quiet.\n"
	.string "I can keep this quiet too.$"

Mirewood_Text_VossDefeat:
	.string "VOSS: My BRONZONG was a BRONZOR\n"
	.string "when I joined. Eight years...$"

Mirewood_Text_VossAfter:
	.string "VOSS: Fine. It's over. Take this,\n"
	.string "R&D won't be needing it.$"

Mirewood_Text_VossLeaves:
	.string "VOSS: The dumping log is in the\n"
	.string "pump house. Every drum, signed.\p"
	.string "Give it to FERN. Tell her it\n"
	.string "was me.$"

Mirewood_Text_PoolDrains:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The black water slides off the\n"
	.string "beach and into the reeds...\p"
	.string "Something climbs out of the last\n"
	.string "of it!$"

Mirewood_Text_PecharuntAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PECHARUNT sits on the wet sand,\n"
	.string "dripping the last of the poison.$"

Mirewood_Text_PecharuntStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PECHARUNT giggles and sinks back\n"
	.string "into its shell.$"

@ >>> roamer (tools/ashen/gen_strays.py)
Mirewood_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, Mirewood_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
Mirewood_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> wanted
Mirewood_OnTransitionWanted::
	setflag FLAG_TEMP_19
	goto_if_lt VAR_ASHEN_STORY, 39, Mirewood_OnTransitionWantedEnd
	goto_if_unset FLAG_ASHEN_BOUNTY_ALL, Mirewood_OnTransitionWantedEnd
	clearflag FLAG_TEMP_19
Mirewood_OnTransitionWantedEnd::
	return

Mirewood_EventScript_Wanted::
	trainerbattle_single TRAINER_WANTED_LINDQVIST, Mirewood_Text_WantedIntro, Mirewood_Text_WantedDefeat
	msgbox Mirewood_Text_WantedAfter, MSGBOX_AUTOCLOSE
	end

Mirewood_Text_WantedIntro:
	.string "DR. LINDQVIST: I wrote the clinic\n"
	.string "pledges. “No radiation found.” I\l"
	.string "signed four hundred of them.\p"
	.string "The coolant ran into this swamp.\n"
	.string "Somehow this is the only place I\l"
	.string "can sleep.$"

Mirewood_Text_WantedDefeat:
	.string "Diagnosis: beaten.$"

Mirewood_Text_WantedAfter:
	.string "LINDQVIST: Four hundred pledges.\n"
	.string "I remember every name. That's my\l"
	.string "sentence, whatever the court\l"
	.string "says.$"

@ <<< wanted
