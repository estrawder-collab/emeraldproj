@ Ashen Requiem: THE ARCHIVE (tools/ashen/gen_terminals.py writes this file). State in VAR_ASHEN_ARCHIVE.

EventScript_AshenKeycard::
	lockall
	specialvar VAR_RESULT, AshenArchiveTier
	buffernumberstring STR_VAR_1, VAR_RESULT
	specialvar VAR_RESULT, AshenArchiveClues
	buffernumberstring STR_VAR_2, VAR_RESULT
	msgbox Text_AshenKeycard, MSGBOX_DEFAULT
	releaseall
	end

Text_AshenKeycard:
	.string "DECRYPTION KEYCARD: clearance\n"
	.string "TIER {STR_VAR_1}. Partitions\l"
	.string "decrypted: {STR_VAR_2} of 6.$"

EventScript_AshenTerminal_0::
	lockall
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_0_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_0_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 1, EventScript_AshenTerminal_0_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_0_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_0_Public
EventScript_AshenTerminal_0_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_0, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 0
	special AshenBitSet
	releaseall
	end

EventScript_AshenTerminal_0_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_0_Read
	goto EventScript_AshenTerminal_0_Public

EventScript_AshenTerminal_0_Locked::
	buffernumberstring STR_VAR_1, 1
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_0_Public

EventScript_AshenTerminal_0_Public::
	releaseall
	goto Rustline_RailCar_EventScript_Wreckage

Text_AshenTerminal_0_Ask:
	.string "The car's black box still has a\n"
	.string "partition. KEYCARD TIER 1 opens\l"
	.string "it. DECRYPT it?$"

Text_AshenTerminal_0:
	.string "OPS ORDER 02:30: SUSPEND CORE\n"
	.string "SHUTTLE. REASON: SCHEDULED\l"
	.string "MAINTENANCE.\p"
	.string "AUTHORIZED: HALCYON OPERATIONS.\n"
	.string "COPY TO: WELLNESS OFFICE, THE\l"
	.string "KILN.\p"
	.string "Nobody schedules maintenance for\n"
	.string "half past two in the morning.\l"
	.string "They cleared the line first.$"

EventScript_AshenTerminal_1::
	lockall
	call EventScript_AshenChoirGuard_0
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_1_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_1_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 1, EventScript_AshenTerminal_1_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_1_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_1_Public
EventScript_AshenTerminal_1_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_1, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 1
	special AshenBitSet
	call EventScript_AshenSample_1
	releaseall
	end

EventScript_AshenTerminal_1_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_1_Read
	goto EventScript_AshenTerminal_1_Public

EventScript_AshenTerminal_1_Locked::
	buffernumberstring STR_VAR_1, 1
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_1_Public

EventScript_AshenTerminal_1_Public::
	call EventScript_AshenSample_1
	releaseall
	goto Gardenshade_Lab_EventScript_PC

Text_AshenTerminal_1_Ask:
	.string "Under OKONKWO's files sits a\n"
	.string "HALCYON sync folder. KEYCARD TIER\l"
	.string "1 opens it. DECRYPT it?$"

Text_AshenTerminal_1:
	.string "SAMPLE 7, WITHERED WALK:\n"
	.string "CAESIUM-137, 41 TIMES BACKGROUND.\p"
	.string "FILE RENAMED BY WELLNESS OFFICE:\n"
	.string "“BRUSH FIRE RESIDUE, NO ACTION.”\p"
	.string "The KILN's WELLNESS OFFICE saw\n"
	.string "this reading. They signed\l"
	.string "something else.$"

EventScript_AshenTerminal_2::
	lockall
	call EventScript_AshenChoirGuard_1
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_2_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_2_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 2, EventScript_AshenTerminal_2_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_2_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_2_Public
EventScript_AshenTerminal_2_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_2, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 2
	special AshenBitSet
	releaseall
	end

EventScript_AshenTerminal_2_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_2_Read
	goto EventScript_AshenTerminal_2_Public

EventScript_AshenTerminal_2_Locked::
	buffernumberstring STR_VAR_1, 2
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_2_Public

EventScript_AshenTerminal_2_Public::
	releaseall
	goto Skyway_Hangar_EventScript_Logbook

Text_AshenTerminal_2_Ask:
	.string "The logbook's back cover hides a\n"
	.string "data strip. KEYCARD TIER 2 reads\l"
	.string "it. DECRYPT it?$"

Text_AshenTerminal_2:
	.string "NOTICE 02:10: ALL AIRSPACE OVER\n"
	.string "THE CORE CLOSED. NO RESCUE\l"
	.string "FLIGHTS.\p"
	.string "That's an hour before 03:12.\n"
	.string "Someone cleared the sky before\l"
	.string "there was a fire to fly over.$"

EventScript_AshenTerminal_3::
	lockall
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_3_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_3_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 2, EventScript_AshenTerminal_3_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_3_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_3_Public
EventScript_AshenTerminal_3_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_3, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 3
	special AshenBitSet
	releaseall
	end

EventScript_AshenTerminal_3_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_3_Read
	goto EventScript_AshenTerminal_3_Public

EventScript_AshenTerminal_3_Locked::
	buffernumberstring STR_VAR_1, 2
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_3_Public

EventScript_AshenTerminal_3_Public::
	releaseall
	goto HalcyonSpire_4F_EventScript_Monitors

Text_AshenTerminal_3_Ask:
	.string "One monitor has a SECURITY\n"
	.string "partition. KEYCARD TIER 2 opens\l"
	.string "it. DECRYPT it?$"

Text_AshenTerminal_3:
	.string "SIREN GRID: INHIBIT SET 02:05.\n"
	.string "CONSOLE: A.T. REASON: “AVOID\l"
	.string "PANIC.”\p"
	.string "The sirens didn't fail. They were\n"
	.string "switched off, an hour early, from\l"
	.string "this floor.$"

EventScript_AshenTerminal_4::
	lockall
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_4_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_4_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 3, EventScript_AshenTerminal_4_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_4_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_4_Public
EventScript_AshenTerminal_4_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_4, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 4
	special AshenBitSet
	call EventScript_AshenSample_4
	releaseall
	end

EventScript_AshenTerminal_4_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_4_Read
	goto EventScript_AshenTerminal_4_Public

EventScript_AshenTerminal_4_Locked::
	buffernumberstring STR_VAR_1, 3
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_4_Public

EventScript_AshenTerminal_4_Public::
	call EventScript_AshenSample_4
	releaseall
	goto TheCore_EventScript_ControlHousing

Text_AshenTerminal_4_Ask:
	.string "The housing's console still runs.\n"
	.string "A sealed partition asks for\l"
	.string "KEYCARD TIER 3. DECRYPT it?$"

Text_AshenTerminal_4:
	.string "SPIRE FEED: OUTPUT NOMINAL. GRID\n"
	.string "DRAW 96% FROM CORE SIPHON.\p"
	.string "CONTAINMENT: ACTIVE. SIGNAL\n"
	.string "INSIDE: STABLE. DO NOT VENT.\p"
	.string "The CORE never went dark. It's\n"
	.string "still feeding the SPIRE. And\l"
	.string "something down there is still\l"
	.string "being kept in.$"

EventScript_AshenTerminal_5::
	lockall
	call EventScript_AshenChoirGuard_2
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenTerminal_5_Public
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenTerminal_5_Again
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_lt VAR_RESULT, 4, EventScript_AshenTerminal_5_Locked
	playse SE_PC_LOGIN
	msgbox Text_AshenTerminal_5_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenTerminal_5_Public
EventScript_AshenTerminal_5_Read::
	playse SE_SELECT
	msgbox Text_AshenTerminal_5, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 5
	special AshenBitSet
	releaseall
	end

EventScript_AshenTerminal_5_Again::
	msgbox Text_AshenTerminal_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenTerminal_5_Read
	goto EventScript_AshenTerminal_5_Public

EventScript_AshenTerminal_5_Locked::
	buffernumberstring STR_VAR_1, 4
	msgbox Text_AshenTerminal_Locked, MSGBOX_DEFAULT
	goto EventScript_AshenTerminal_5_Public

EventScript_AshenTerminal_5_Public::
	releaseall
	goto Mirewood_PumpHouse_EventScript_Log

Text_AshenTerminal_5_Ask:
	.string "Past the outfall log, a locked\n"
	.string "ledger. Only KEYCARD TIER 4 opens\l"
	.string "it. DECRYPT it?$"

Text_AshenTerminal_5:
	.string "SECOND CHANNEL: DEEP CONTAINMENT\n"
	.string "COOLANT, DIVERTED NIGHTLY.\p"
	.string "NOTE IN THE MARGIN: “KEEP IT\n"
	.string "ASLEEP. THE CITY RUNS ON IT.”\p"
	.string "HALCYON drained the swamp to keep\n"
	.string "whatever sleeps in the CORE\l"
	.string "asleep.$"

EventScript_AshenSample_1::
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenSample_1_Ret
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 6
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSample_1_Ret
	setvar VAR_0x8004, SPECIES_PARAS_CINDERHALL
	special CheckExactSpeciesOwned
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSample_1_Have
	setvar VAR_0x8004, SPECIES_PARASECT_CINDERHALL
	special CheckExactSpeciesOwned
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSample_1_Have
	goto EventScript_AshenSample_1_Ret
EventScript_AshenSample_1_Have::
	playse SE_PC_LOGIN
	msgbox Text_AshenSample_1_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSample_1_Ret
	playse SE_PIN
	msgbox Text_AshenSample_1, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 6
	special AshenBitSet
EventScript_AshenSample_1_Ret::
	return

Text_AshenSample_1_Ask:
	.string "OKONKWO's analyser takes a live\n"
	.string "sample. Your CINDERHALL PARASECT\l"
	.string "line fits the reader. Match it\l"
	.string "against the sync folder?$"

Text_AshenSample_1:
	.string "MATCH: SPORE PROTEIN CARRIES CORE\n"
	.string "COOLANT TRACER C-7.\p"
	.string "HALCYON NOTE: “MUTATION RATE\n"
	.string "WITHIN PROJECTIONS. DO NOT\l"
	.string "PUBLISH.”\p"
	.string "They knew the POKeMON would\n"
	.string "change. They had projections for\l"
	.string "it.$"

EventScript_AshenSample_4::
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenSample_4_Ret
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 7
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenSample_4_Ret
	specialvar VAR_RESULT, CountCinderhallMutantsCaught
	goto_if_lt VAR_RESULT, 5, EventScript_AshenSample_4_Ret
	buffernumberstring STR_VAR_1, VAR_RESULT
	playse SE_PC_LOGIN
	msgbox Text_AshenSample_4_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenSample_4_Ret
	playse SE_PIN
	msgbox Text_AshenSample_4, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 7
	special AshenBitSet
EventScript_AshenSample_4_Ret::
	return

Text_AshenSample_4_Ask:
	.string "A registry folder wants five\n"
	.string "specimen scans. You own\l"
	.string "{STR_VAR_1} of the CINDERHALL\l"
	.string "mutant lines. Upload them?$"

Text_AshenSample_4:
	.string "SEEDBED REGISTRY: EIGHT LINES\n"
	.string "EXPECTED. WEEZING, MUK, PARASECT,\l"
	.string "SKARMORY, TANGROWTH, LANTURN,\l"
	.string "MAROWAK, PORYGON-Z.\p"
	.string "FIRST SIGHTINGS EXPECTED WITHIN\n"
	.string "SIX MONTHS OF RELEASE. FILED\l"
	.string "UNDER THE RENEWAL PLAN.\p"
	.string "The list is dated before the\n"
	.string "ASHFALL. They knew what the CORE\l"
	.string "would make, down to the species.$"

Text_AshenTerminal_Again:
	.string "The decrypted partition is still\n"
	.string "open. Read it again?$"

Text_AshenTerminal_Locked:
	.string "An ENCRYPTED PARTITION. Your\n"
	.string "KEYCARD doesn't clear it. It\l"
	.string "needs TIER {STR_VAR_1}.$"

EventScript_AshenInterrogate_0::
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenInterrogate_0_Ret
	setvar VAR_0x8004, 3
	specialvar VAR_RESULT, AshenArchiveEvidence
	goto_if_eq VAR_RESULT, 0, EventScript_AshenInterrogate_0_Ret
	lock
	faceplayer
	msgbox Text_AshenInterrogate_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenInterrogate_0_No
	setvar VAR_0x8004, 3
	specialvar VAR_RESULT, AshenArchiveEvidence
	goto_if_lt VAR_RESULT, 2, EventScript_AshenInterrogate_0_Stone
	playse SE_PIN
	applymovement VAR_LAST_TALKED, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Text_AshenInterrogate_0, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 11
	special AshenBitSet
	setvar VAR_0x8004, 2
	special AshenArchiveSetTier
	buffernumberstring STR_VAR_1, 2
	playse SE_PC_LOGIN
	msgbox Text_AshenKeycardUp, MSGBOX_DEFAULT
	release
	end

EventScript_AshenInterrogate_0_Stone::
	msgbox Text_AshenInterrogate_0_Stone, MSGBOX_DEFAULT
	special AshenSuspicionStonewall
	release
	end

EventScript_AshenInterrogate_0_No::
	release
EventScript_AshenInterrogate_0_Ret::
	return

Text_AshenInterrogate_0:
	.string "CLERK: ...The shuttle order AND\n"
	.string "the soil file. You have both.\p"
	.string "Fine. The SPIRE called at 02:00.\n"
	.string "Clear the line, word the reports.\l"
	.string "“Brush fire.” I typed it.\p"
	.string "I thought it was to stop a panic.\n"
	.string "Then the numbers came in, and I\l"
	.string "kept typing.\p"
	.string "Take this. It's my clearance.\n"
	.string "TIER 2. It opens what they let me\l"
	.string "see. Maybe it opens more.$"

Text_AshenInterrogate_0_Stone:
	.string "CLERK: A shuttle order? That\n"
	.string "proves nothing. Who told you to\l"
	.string "go digging in our files?\p"
	.string "...I'll be noting this visit.$"

EventScript_AshenInterrogate_1::
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenInterrogate_1_Ret
	setvar VAR_0x8004, 12
	specialvar VAR_RESULT, AshenArchiveEvidence
	goto_if_eq VAR_RESULT, 0, EventScript_AshenInterrogate_1_Ret
	lock
	faceplayer
	msgbox Text_AshenInterrogate_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenInterrogate_1_No
	setvar VAR_0x8004, 12
	specialvar VAR_RESULT, AshenArchiveEvidence
	goto_if_lt VAR_RESULT, 2, EventScript_AshenInterrogate_1_Stone
	playse SE_PIN
	applymovement VAR_LAST_TALKED, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Text_AshenInterrogate_1, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 12
	special AshenBitSet
	setvar VAR_0x8004, 3
	special AshenArchiveSetTier
	buffernumberstring STR_VAR_1, 3
	playse SE_PC_LOGIN
	msgbox Text_AshenKeycardUp, MSGBOX_DEFAULT
	release
	end

EventScript_AshenInterrogate_1_Stone::
	msgbox Text_AshenInterrogate_1_Stone, MSGBOX_DEFAULT
	special AshenSuspicionStonewall
	release
	end

EventScript_AshenInterrogate_1_No::
	release
EventScript_AshenInterrogate_1_Ret::
	return

Text_AshenInterrogate_1:
	.string "CURATOR: The airspace notice...\n"
	.string "and the siren grid. Both before\l"
	.string "03:12.\p"
	.string "I wrote the NIGHT exhibit from a\n"
	.string "draft the Director sent down. “A\l"
	.string "natural event.”\p"
	.string "I knew the times didn't fit. I\n"
	.string "hung it anyway. It was a\l"
	.string "beautiful frame.\p"
	.string "Here. My archive key. TIER 3. The\n"
	.string "CORE's housing has a console they\l"
	.string "never wiped.$"

Text_AshenInterrogate_1_Stone:
	.string "CURATOR: The exhibit is accurate,\n"
	.string "young one. Please lower your\l"
	.string "voice in the gallery.$"

Text_AshenInterrogate_Ask:
	.string "EVIDENCE: Put what you decrypted\n"
	.string "in front of them?$"

Text_AshenKeycardUp:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your DECRYPTION KEYCARD now\n"
	.string "clears TIER {STR_VAR_1}.$"

EventScript_AshenStaticHooks::
	call EventScript_AshenStaticKeycard
	call EventScript_AshenStaticScrub
	return

EventScript_AshenStaticKeycard::
	goto_if_lt VAR_ASHEN_STORY, 17, EventScript_AshenStaticKeycard_Ret
	specialvar VAR_RESULT, AshenArchiveTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenStaticKeycard_Give
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenStaticKeycard_Ret
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenStaticKeycard_Ret
	msgbox Text_AshenStaticMaster, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 13
	special AshenBitSet
	setvar VAR_0x8004, 4
	special AshenArchiveSetTier
	buffernumberstring STR_VAR_1, 4
	playse SE_PC_LOGIN
	msgbox Text_AshenKeycardUp, MSGBOX_DEFAULT
	return

EventScript_AshenStaticKeycard_Give::
	msgbox Text_AshenStaticGive, MSGBOX_DEFAULT
	giveitem ITEM_DECRYPTION_KEYCARD
	setvar VAR_0x8004, 1
	special AshenArchiveSetTier
	msgbox Text_AshenStaticGive2, MSGBOX_DEFAULT
EventScript_AshenStaticKeycard_Ret::
	return

Text_AshenStaticGive:
	.string "STATIC OPERATOR: Before you go.\n"
	.string "HALCYON left its old terminals\l"
	.string "running all over the city.\p"
	.string "Their public logs are lies. Under\n"
	.string "them sit partitions. This card\l"
	.string "opens the shallow ones.$"

Text_AshenStaticGive2:
	.string "Try the shuttle wreck in RUSTLINE\n"
	.string "and OKONKWO's PC in GARDENSHADE.\p"
	.string "Take what you find to the people\n"
	.string "who signed it. Officials talk\l"
	.string "when you have both halves.\p"
	.string "Go in with half, and they'll just\n"
	.string "put your name on a list.$"

Text_AshenStaticMaster:
	.string "STATIC OPERATOR: The SPIRE\n"
	.string "FEED... it's still running on the\l"
	.string "CORE?\p"
	.string "Then the Director's own keys are\n"
	.string "in that grid. Give me the card.\l"
	.string "...There. Master clearance.$"

