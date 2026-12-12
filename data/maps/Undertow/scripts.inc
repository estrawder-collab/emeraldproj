@ Ashen Requiem postgame: THE UNDERTOW, the Director's private berth (written by tools/ashen/gen_postgame_undertow.py).
Undertow_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Undertow_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, Undertow_OnTransition
	.byte 0

Undertow_OnLoad:
	goto_if_ge VAR_ASHEN_STORY, 39, Undertow_EventScript_OnLoadEnd
	setmetatile 11, 24, 0x200, TRUE
	setmetatile 12, 24, 0x200, TRUE
	setmetatile 13, 24, 0x200, TRUE
	setmetatile 14, 24, 0x202, TRUE
	setmetatile 15, 24, 0x200, TRUE
	setmetatile 16, 24, 0x200, TRUE
	setmetatile 17, 24, 0x200, TRUE
	setmetatile 18, 24, 0x200, TRUE
Undertow_EventScript_OnLoadEnd:
	end

Undertow_OnTransition:
	setflag FLAG_HIDE_UNDERTOW_BURN
	setflag FLAG_HIDE_UNDERTOW_SEAL
	setflag FLAG_HIDE_UNDERTOW_VARN
	setflag FLAG_HIDE_UNDERTOW_REIN
	setflag FLAG_HIDE_UNDERTOW_GROUDON
	setflag FLAG_HIDE_UNDERTOW_KYOGRE
	goto_if_lt VAR_ASHEN_STORY, 39, Undertow_EventScript_Fenced
	setflag FLAG_TEMP_11
	goto_if_set FLAG_REQUIEM_BURN, Undertow_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, Undertow_EventScript_SetupSeal
	end

Undertow_EventScript_Fenced::
	setflag FLAG_TEMP_12
	end

Undertow_EventScript_SetupBurn::
	clearflag FLAG_HIDE_UNDERTOW_BURN
	goto_if_set FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, Undertow_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_UNDERTOW_VARN
	end

Undertow_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_GROUDON_CAUGHT, Undertow_EventScript_SetupEnd
	clearflag FLAG_HIDE_UNDERTOW_GROUDON
	end

Undertow_EventScript_SetupSeal::
	clearflag FLAG_HIDE_UNDERTOW_SEAL
	goto_if_set FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, Undertow_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_UNDERTOW_REIN
	end

Undertow_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_KYOGRE_CAUGHT, Undertow_EventScript_SetupEnd
	clearflag FLAG_HIDE_UNDERTOW_KYOGRE
Undertow_EventScript_SetupEnd::
	end

@ ---------------- before the Requiem: Halcyon's fence ----------------
Undertow_EventScript_Fence::
	goto_if_ge VAR_ASHEN_STORY, 39, Undertow_EventScript_FenceGone
	msgbox Undertow_Text_Fence, MSGBOX_SIGN
Undertow_EventScript_FenceGone::
	end

Undertow_EventScript_Guard::
	msgbox Undertow_Text_Guard, MSGBOX_NPC
	end

@ ---------------- both endings ----------------
Undertow_EventScript_Medic::
	lock
	faceplayer
	msgbox Undertow_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox Undertow_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

Undertow_EventScript_BerthLog::
	msgbox Undertow_Text_BerthLog, MSGBOX_SIGN
	end

Undertow_EventScript_Pool::
	goto_if_set FLAG_REQUIEM_BURN, Undertow_EventScript_PoolBurn
	msgbox Undertow_Text_PoolSeal, MSGBOX_SIGN
	end

Undertow_EventScript_PoolBurn::
	msgbox Undertow_Text_PoolBurn, MSGBOX_SIGN
	end

@ ---------------- BURN ----------------
Undertow_EventScript_Acolyte::
	msgbox Undertow_Text_Acolyte, MSGBOX_NPC
	end

Undertow_EventScript_Hesta::
	trainerbattle_single TRAINER_UNDERTOW_HESTA, Undertow_Text_HestaIntro, Undertow_Text_HestaDefeat
	msgbox Undertow_Text_HestaPost, MSGBOX_AUTOCLOSE
	end

Undertow_EventScript_Corm::
	trainerbattle_single TRAINER_UNDERTOW_CORM, Undertow_Text_CormIntro, Undertow_Text_CormDefeat
	msgbox Undertow_Text_CormPost, MSGBOX_AUTOCLOSE
	end

Undertow_EventScript_Varn::
	lock
	faceplayer
	msgbox Undertow_Text_VarnIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_UNDERTOW_VARN, Undertow_Text_VarnDefeat
	msgbox Undertow_Text_VarnAfter, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_BAND
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_UNDERTOW_BOSS_BEATEN
	removeobject LOCALID_UNDERTOW_VARN
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	clearflag FLAG_HIDE_UNDERTOW_GROUDON
	addobject LOCALID_UNDERTOW_GROUDON
	playmoncry SPECIES_GROUDON, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Undertow_Text_GroudonRises, MSGBOX_DEFAULT
	release
	end

Undertow_EventScript_Groudon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_GROUDON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_GROUDON, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Undertow_EventScript_GroudonCaught
	msgbox Undertow_Text_GroudonStays, MSGBOX_DEFAULT
	release
	end

Undertow_EventScript_GroudonCaught::
	setflag FLAG_ASHEN_GROUDON_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL ----------------
Undertow_EventScript_Reporter::
	msgbox Undertow_Text_Reporter, MSGBOX_NPC
	end

Undertow_EventScript_Skiff::
	trainerbattle_single TRAINER_UNDERTOW_SKIFF, Undertow_Text_SkiffIntro, Undertow_Text_SkiffDefeat
	msgbox Undertow_Text_SkiffPost, MSGBOX_AUTOCLOSE
	end

Undertow_EventScript_Isolde::
	trainerbattle_single TRAINER_UNDERTOW_ISOLDE, Undertow_Text_IsoldeIntro, Undertow_Text_IsoldeDefeat
	msgbox Undertow_Text_IsoldePost, MSGBOX_AUTOCLOSE
	end

Undertow_EventScript_Rein::
	lock
	faceplayer
	msgbox Undertow_Text_ReinIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_UNDERTOW_REIN, Undertow_Text_ReinDefeat
	msgbox Undertow_Text_ReinAfter, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SPECS
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_UNDERTOW_BOSS_BEATEN
	removeobject LOCALID_UNDERTOW_REIN
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_M_SURF
	delay 30
	clearflag FLAG_HIDE_UNDERTOW_KYOGRE
	addobject LOCALID_UNDERTOW_KYOGRE
	playmoncry SPECIES_KYOGRE, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Undertow_Text_KyogreSurfaces, MSGBOX_DEFAULT
	release
	end

Undertow_EventScript_Kyogre::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KYOGRE, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KYOGRE, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Undertow_EventScript_KyogreCaught
	msgbox Undertow_Text_KyogreStays, MSGBOX_DEFAULT
	release
	end

Undertow_EventScript_KyogreCaught::
	setflag FLAG_ASHEN_KYOGRE_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- text ----------------
Undertow_Text_Fence:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON chain fence blocks the\n"
	.string "tunnel. PRIVATE BERTH. DIRECTOR'S\l"
	.string "STAFF ONLY.\p"
	.string "Beyond it, water slaps against\n"
	.string "stone in the dark.$"

Undertow_Text_Guard:
	.string "HALCYON SECURITY. Private\n"
	.string "property. The Director's berth is\l"
	.string "closed until further notice.\l"
	.string "Whatever that sound is, it's not\l"
	.string "your business.$"

Undertow_Text_Medic:
	.string "MEDIC: LANTERN PRESS. Nobody was\n"
	.string "meant to find this place. Let me\l"
	.string "patch your team up first.$"

Undertow_Text_MedicDone:
	.string "MEDIC: There. Watch your footing.\n"
	.string "The tide still comes in down\l"
	.string "here.$"

Undertow_Text_BerthLog:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A mooring ring, and a HALCYON\n"
	.string "logbook nailed beside it.\p"
	.string "DIRECTOR'S LAUNCH. Fuelled 02:40.\n"
	.string "Bags aboard 02:55. Departure: ...\p"
	.string "The last line is blank. The tide\n"
	.string "came in at 03:12, and the launch\l"
	.string "is still tied to the ring, under\l"
	.string "the water.$"

Undertow_Text_PoolBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tide pool steams. Something\n"
	.string "under the water is very, very\l"
	.string "hot.$"

Undertow_Text_PoolSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tide pool is black and still.\n"
	.string "It goes down further than the\l"
	.string "light does.$"

Undertow_Text_Acolyte:
	.string "The HIGH KINDLER went below with\n"
	.string "the Director's chains. He says\l"
	.string "even the sea will burn for\l"
	.string "Cinderhall.$"

Undertow_Text_HestaIntro:
	.string "The Director built a back door to\n"
	.string "the sea. We'll seal it with fire!$"

Undertow_Text_HestaDefeat:
	.string "The flame gutters...$"

Undertow_Text_HestaPost:
	.string "He packed his bags before the\n"
	.string "Core went. He knew. He always\l"
	.string "knew.$"

Undertow_Text_CormIntro:
	.string "The ash monks keep vigil here\n"
	.string "now. Turn back, or be tempered!$"

Undertow_Text_CormDefeat:
	.string "Tempered, and found wanting.$"

Undertow_Text_CormPost:
	.string "The HIGH KINDLER waits at the\n"
	.string "berth. The water hisses where he\l"
	.string "stands.$"

Undertow_Text_VarnIntro:
	.string "VARN: So the CHAMPION found\n"
	.string "Thane's little exit too.\p"
	.string "Fuelled at 02:40. Half an hour\n"
	.string "before the override. He was going\l"
	.string "to sail away while we burned.\p"
	.string "I'll melt his moorings into a\n"
	.string "relic for the Hearth. Stand\l"
	.string "aside, or burn with them!$"

Undertow_Text_VarnDefeat:
	.string "The fire answers you, not me...$"

Undertow_Text_VarnAfter:
	.string "VARN: Take this. A kindler's\n"
	.string "grip. I won't need it where the\l"
	.string "Covenant sends me now.$"

Undertow_Text_GroudonRises:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The pool boils over! A giant\n"
	.string "shape climbs out of the steam!$"

Undertow_Text_GroudonStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}GROUDON settles back by the\n"
	.string "boiling pool. It isn't going\l"
	.string "anywhere.$"

Undertow_Text_Reporter:
	.string "LANTERN PRESS. Halcyon's salvage\n"
	.string "crew got here first. They're\l"
	.string "sinking the logbooks, but we've\l"
	.string "got photos.$"

Undertow_Text_SkiffIntro:
	.string "Salvage crew! Anything we pull\n"
	.string "out of this water belongs to\l"
	.string "HALCYON!$"

Undertow_Text_SkiffDefeat:
	.string "Washed out...$"

Undertow_Text_SkiffPost:
	.string "The lawyer's paying triple. Says\n"
	.string "the berth was never here.$"

Undertow_Text_IsoldeIntro:
	.string "Audit in progress. You are not on\n"
	.string "my list, and this room does not\l"
	.string "exist.$"

Undertow_Text_IsoldeDefeat:
	.string "That will not appear in my\n"
	.string "report.$"

Undertow_Text_IsoldePost:
	.string "COUNSEL REIN is shredding the\n"
	.string "launch papers at the berth.\l"
	.string "Insurance, she says.$"

Undertow_Text_ReinIntro:
	.string "REIN: The CHAMPION. Of course.\p"
	.string "That logbook proves the Director\n"
	.string "planned to run. Our insurers\l"
	.string "would call it foreknowledge, and\l"
	.string "they would be right.\p"
	.string "So it goes into the sea, with the\n"
	.string "launch. Nothing personal. It's\l"
	.string "just liability.$"

Undertow_Text_ReinDefeat:
	.string "Objection... overruled.$"

Undertow_Text_ReinAfter:
	.string "REIN: Keep the logbook. Keep\n"
	.string "these too. I'd rather testify\l"
	.string "than drown for HALCYON.$"

Undertow_Text_KyogreSurfaces:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tide pool swells! The sea\n"
	.string "rushes in, and something vast\l"
	.string "surfaces!$"

Undertow_Text_KyogreStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}KYOGRE sinks back into the pool,\n"
	.string "watching you.$"

