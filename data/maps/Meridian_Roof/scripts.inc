@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).

Meridian_Roof_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_Roof_OnTransition
	.byte 0

Meridian_Roof_OnTransition:
	setflag FLAG_HIDE_MERIDIAN_MARA
	setflag FLAG_HIDE_MERIDIAN_RESHIRAM
	setflag FLAG_HIDE_MERIDIAN_ZEKROM
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_SetupSeal
	setweather WEATHER_VOLCANIC_ASH
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_SetupEnd
	goto_if_set FLAG_ASHEN_RESHIRAM_CAUGHT, Meridian_Roof_EventScript_SetupEnd
	clearflag FLAG_HIDE_MERIDIAN_RESHIRAM
	end

Meridian_Roof_EventScript_SetupSeal::
	setweather WEATHER_RAIN
	clearflag FLAG_HIDE_MERIDIAN_MARA
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_SetupEnd
	goto_if_set FLAG_ASHEN_ZEKROM_CAUGHT, Meridian_Roof_EventScript_SetupEnd
	clearflag FLAG_HIDE_MERIDIAN_ZEKROM
Meridian_Roof_EventScript_SetupEnd::
	end

Meridian_Roof_EventScript_Aurel::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_AurelAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_AurelSeal
	msgbox Meridian_Roof_Text_AurelBurn, MSGBOX_DEFAULT
	goto Meridian_Roof_EventScript_AurelBattle
Meridian_Roof_EventScript_AurelSeal::
	msgbox Meridian_Roof_Text_AurelSeal, MSGBOX_DEFAULT
Meridian_Roof_EventScript_AurelBattle::
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, Meridian_Roof_Text_AurelWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_AUREL
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_EndSeal
	msgbox Meridian_Roof_Text_AurelAfterBurn, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAME_WHEEL
	delay 40
	msgbox Meridian_Roof_Text_SmokeRises, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_MERIDIAN_RESHIRAM
	addobject LOCALID_MERIDIAN_RESHIRAM
	playmoncry SPECIES_RESHIRAM, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Meridian_Roof_Text_ReshiramAppears, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_EndSeal::
	msgbox Meridian_Roof_Text_AurelAfterSeal, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_AUREL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Meridian_Roof_Text_Siren, MSGBOX_DEFAULT
	closemessage
	playse SE_THUNDER
	delay 30
	playse SE_THUNDER2
	delay 20
	clearflag FLAG_HIDE_MERIDIAN_ZEKROM
	addobject LOCALID_MERIDIAN_ZEKROM
	playmoncry SPECIES_ZEKROM, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Meridian_Roof_Text_ZekromAppears, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_AurelAgain::
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_AurelAgainSeal
	msgbox Meridian_Roof_Text_AurelAgainBurn, MSGBOX_YESNO
	goto Meridian_Roof_EventScript_AurelRematch
Meridian_Roof_EventScript_AurelAgainSeal::
	msgbox Meridian_Roof_Text_AurelAgainSeal, MSGBOX_YESNO
Meridian_Roof_EventScript_AurelRematch::
	goto_if_eq VAR_RESULT, NO, Meridian_Roof_EventScript_AurelNo
	cleartrainerflag TRAINER_MERIDIAN_AUREL
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, Meridian_Roof_Text_AurelWin
	release
	end

Meridian_Roof_EventScript_AurelNo::
	release
	end

Meridian_Roof_EventScript_Mara::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_MaraAfter
	msgbox Meridian_Roof_Text_Mara, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_MaraAfter::
	msgbox Meridian_Roof_Text_MaraAfter, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_Reshiram::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_RESHIRAM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_RESHIRAM, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Meridian_Roof_EventScript_ReshiramCaught
	msgbox Meridian_Roof_Text_LegendStays, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_ReshiramCaught::
	setflag FLAG_ASHEN_RESHIRAM_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

Meridian_Roof_EventScript_Zekrom::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZEKROM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_ZEKROM, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Meridian_Roof_EventScript_ZekromCaught
	msgbox Meridian_Roof_Text_LegendStays, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_ZekromCaught::
	setflag FLAG_ASHEN_ZEKROM_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

Meridian_Roof_Text_AurelBurn:
	.string "AUREL: So the ash finally climbed\n"
	.string "this high. And it brought you\l"
	.string "with it.\p"
	.string "When the COVENANT lit the CORE,\n"
	.string "my guards ran. I walked out of my\l"
	.string "cell and came here. My mast. My\l"
	.string "city.\p"
	.string "Look at it. You did that. Every\n"
	.string "light I built, you let them burn.\p"
	.string "I signed one order at 03:12. You\n"
	.string "signed one at the CORE. Let's see\l"
	.string "whose holds.$"

Meridian_Roof_Text_AurelSeal:
	.string "AUREL: The engineer's child. MARA\n"
	.string "said you'd come. She says a lot\l"
	.string "of things to me now.\p"
	.string "The inquiry starts at noon.\n"
	.string "Before it does, I'm going to\l"
	.string "sound the siren I didn't sound\l"
	.string "eight years ago.\p"
	.string "But I built HALCYON on one rule:\n"
	.string "nobody gets anything they haven't\l"
	.string "beaten me for.\p"
	.string "Not even forgiveness. Come on,\n"
	.string "then.$"

Meridian_Roof_Text_AurelWin:
	.string "AUREL: ...That's the second time.\n"
	.string "You'd think I'd learn.$"

Meridian_Roof_Text_AurelAfterBurn:
	.string "AUREL: Fine. Then watch it with\n"
	.string "me. Every street I named. Every\l"
	.string "name on the wall downstairs.\p"
	.string "...Do you smell that? That isn't\n"
	.string "the city. Something's moving in\l"
	.string "the smoke over the CORE.$"

Meridian_Roof_Text_SmokeRises:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The smoke over the CORE parts.\n"
	.string "Something white and burning rises\l"
	.string "through it and lands on the mast.$"

Meridian_Roof_Text_ReshiramAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RESHIRAM, the dragon of truth,\n"
	.string "folds its wings over the ash and\l"
	.string "waits.$"

Meridian_Roof_Text_AurelAfterSeal:
	.string "AUREL: ...Right. No more excuses,\n"
	.string "then. It's 03:12. It's always\l"
	.string "03:12 up here.\p"
	.string "MARA. Hand me the key.$"

Meridian_Roof_Text_Siren:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}AUREL turns the old siren key.\n"
	.string "For the first time in eight\l"
	.string "years, the MERIDIAN's sirens wail\l"
	.string "over CINDERHALL.\p"
	.string "Thunder answers from the clouds\n"
	.string "over the seal.$"

Meridian_Roof_Text_ZekromAppears:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ZEKROM, the dragon of ideals,\n"
	.string "comes down out of the storm and\l"
	.string "stands on the mast.$"

Meridian_Roof_Text_AurelAgainBurn:
	.string "AUREL: Still here. Still a\n"
	.string "prisoner of the view. Go another\l"
	.string "round?$"

Meridian_Roof_Text_AurelAgainSeal:
	.string "AUREL: The inquiry can wait an\n"
	.string "hour. One more battle?$"

Meridian_Roof_Text_Mara:
	.string "MARA: Let him say his piece. Then\n"
	.string "you can do whatever it is you\l"
	.string "came to do.\p"
	.string "He'll testify at noon. I'm making\n"
	.string "sure he gets there.$"

Meridian_Roof_Text_MaraAfter:
	.string "MARA: Four hundred and twelve. He\n"
	.string "said every name on the way up.\l"
	.string "Took most of the night.\p"
	.string "Thank you, {PLAYER}. For not\n"
	.string "letting either of us look away.$"

Meridian_Roof_Text_LegendStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It shakes off the battle and\n"
	.string "settles on the mast again.$"

