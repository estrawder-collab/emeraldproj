@ Ashen Requiem: Halcyon Spire 3F, archives (department store 3F layout).

HalcyonSpire_3F_MapScripts::
	.byte 0

HalcyonSpire_3F_EventScript_Ives::
	trainerbattle_single TRAINER_SPIRE_3F_IVES, HalcyonSpire_3F_Text_IvesIntro, HalcyonSpire_3F_Text_IvesDefeat
	msgbox HalcyonSpire_3F_Text_IvesPost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_3F_EventScript_Pruitt::
	trainerbattle_single TRAINER_SPIRE_3F_PRUITT, HalcyonSpire_3F_Text_PruittIntro, HalcyonSpire_3F_Text_PruittDefeat
	msgbox HalcyonSpire_3F_Text_PruittPost, MSGBOX_AUTOCLOSE
	end

HalcyonSpire_3F_EventScript_Archive::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 33, HalcyonSpire_3F_EventScript_ArchiveAfter
	msgbox HalcyonSpire_3F_Text_Archive, MSGBOX_DEFAULT
	releaseall
	end

HalcyonSpire_3F_EventScript_ArchiveAfter::
	msgbox HalcyonSpire_3F_Text_ArchiveAfter, MSGBOX_DEFAULT
	releaseall
	end

HalcyonSpire_3F_Text_IvesIntro:
	.string "The archive is restricted. And\n"
	.string "you, specifically, are deceased.$"

HalcyonSpire_3F_Text_IvesDefeat:
	.string "Data inconsistent.$"

HalcyonSpire_3F_Text_IvesPost:
	.string "We shred forty boxes a week. The\n"
	.string "DIRECTOR signs for every one.$"

HalcyonSpire_3F_Text_PruittIntro:
	.string "I ran the CORE's simulations for\n"
	.string "years. Let's run one on you.$"

HalcyonSpire_3F_Text_PruittDefeat:
	.string "Unexpected outcome.$"

HalcyonSpire_3F_Text_PruittPost:
	.string "My models said the CORE could run\n"
	.string "thirty more years. Safely.\p"
	.string "Nobody ever asked me why it\n"
	.string "didn't.$"

HalcyonSpire_3F_Text_Archive:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An archive terminal.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}CORE INCIDENT FILES: DELETED.\n"
	.string "CORE INCIDENT FILES: DELETED.\l"
	.string "CORE INCIDENT FILES: DELETED.\p"
	.string "One entry remains:\n"
	.string "CINDERHALL RENEWAL PLAN (MASTER).\p"
	.string "LOCATION: DIRECTOR'S OFFICE, 5F.$"

HalcyonSpire_3F_Text_ArchiveAfter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An archive terminal. Every file\n"
	.string "is marked DELETED.$"
