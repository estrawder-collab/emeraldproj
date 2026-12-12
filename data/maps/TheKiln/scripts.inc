@ Ashen Requiem: The Kiln (own layout, gen_kiln.py). Foundry town; Halcyon trades medicine for silence.

TheKiln_MapScripts::
	.byte 0

@ ---------------- furnace door (VAR_KILN_STATE 1: crew only until Bram vouches in the clinic) ----------------
TheKiln_EventScript_FurnaceDoorGuard::
	lockall
	msgbox TheKiln_Text_FurnaceDoorShut, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, TheKiln_Movement_StepBack
	waitmovement 0
	releaseall
	end

TheKiln_Movement_StepBack:
	walk_down
	step_end

@ ---------------- people ----------------
TheKiln_EventScript_Wren::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 15, TheKiln_EventScript_WrenAfterBadge
	goto_if_ge VAR_ASHEN_STORY, 14, TheKiln_EventScript_WrenManifest
	msgbox TheKiln_Text_Wren, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_WrenManifest::
	msgbox TheKiln_Text_WrenManifest, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_WrenAfterBadge::
	msgbox TheKiln_Text_WrenAfterBadge, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_Soaker1::
	msgbox TheKiln_Text_Soaker1, MSGBOX_NPC
	end

TheKiln_EventScript_Soaker2::
	msgbox TheKiln_Text_Soaker2, MSGBOX_NPC
	end

TheKiln_EventScript_Worker::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, TheKiln_EventScript_WorkerAfter
	msgbox TheKiln_Text_Worker, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_WorkerAfter::
	msgbox TheKiln_Text_WorkerAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_OldMan::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_OldMan_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_OldMan_Seal  @ requiem
	msgbox TheKiln_Text_OldMan, MSGBOX_NPC
	end

TheKiln_EventScript_Kid::
	msgbox TheKiln_Text_Kid, MSGBOX_NPC
	end

TheKiln_EventScript_Officer::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Officer_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Officer_Seal  @ requiem
	msgbox TheKiln_Text_Officer, MSGBOX_NPC
	end

@ ---------------- signs ----------------
TheKiln_EventScript_TownSign::
	msgbox TheKiln_Text_TownSign, MSGBOX_SIGN
	end

TheKiln_EventScript_GymSign::
	msgbox TheKiln_Text_GymSign, MSGBOX_SIGN
	end

TheKiln_EventScript_OfficeSign::
	msgbox TheKiln_Text_OfficeSign, MSGBOX_SIGN
	end

TheKiln_EventScript_FurnaceSign::
	msgbox TheKiln_Text_FurnaceSign, MSGBOX_SIGN
	end

@ ---------------- text ----------------
TheKiln_Text_FurnaceDoorShut:
	.string "FOUNDRY WORKER: Whoa, whoa.\n"
	.string "That's the way down to the deep\l"
	.string "furnace.\p"
	.string "Crew only. BRAM's orders. Go\n"
	.string "talk to him at the clinic.$"

TheKiln_Text_Wren:
	.string "WREN: Took you long enough!\p"
	.string "I rode up here in the back of a\n"
	.string "soil truck. Under a tarp. With\l"
	.string "the soil.\p"
	.string "...Yeah, I'm going to need a\n"
	.string "really long bath.\p"
	.string "Everybody here is sick, {PLAYER}.\n"
	.string "Go find BRAM at the clinic.$"

TheKiln_Text_WrenManifest:
	.string "WREN: CORE RESIDUE. In writing.\n"
	.string "With a HALCYON stamp on it.\p"
	.string "They can't call that fire.\n"
	.string "Go show BRAM, quick!$"

TheKiln_Text_WrenAfterBadge:
	.string "WREN: BRAM's sending the manifest\n"
	.string "to LANTERNROW? The newspaper\l"
	.string "people there?\p"
	.string "Then that's where we go next.\n"
	.string "HALCYON can't bury a headline.$"

TheKiln_Text_Soaker1:
	.string "Forty years at the furnace. The\n"
	.string "hot pool's the only thing that\l"
	.string "helps the burns now.$"

TheKiln_Text_Soaker2:
	.string "My husband signed the HALCYON\n"
	.string "pledge for the medicine.\p"
	.string "Now he won't even tell ME what\n"
	.string "they burn down there.$"

TheKiln_Text_Worker:
	.string "My whole shift's in the clinic.\n"
	.string "Rashes, nosebleeds, hair loss.\p"
	.string "HALCYON says it's the heat.\n"
	.string "We've worked the heat for twenty\l"
	.string "years. This is something else.$"

TheKiln_Text_WorkerAfter:
	.string "BRAM read the manifest to the\n"
	.string "whole crew this morning.\p"
	.string "Half of them tore up their\n"
	.string "pledges right there.$"

TheKiln_Text_OldMan:
	.string "THE KILN made the steel that\n"
	.string "built the CORE.\p"
	.string "Now HALCYON brings the CORE back\n"
	.string "here, truck by truck, to burn.$"

TheKiln_Text_Kid:
	.string "Papa says I can't play by the\n"
	.string "furnace door anymore.\p"
	.string "He used to take me there every\n"
	.string "day!$"

TheKiln_Text_Officer:
	.string "HALCYON WELLNESS: Feeling unwell?\n"
	.string "Stop by the WELLNESS OFFICE.\p"
	.string "One signature, and your KILNEX\n"
	.string "dose is free. HALCYON cares.$"

TheKiln_Text_TownSign:
	.string "THE KILN\n"
	.string "“The fire that built CINDERHALL.”$"

TheKiln_Text_GymSign:
	.string "THE KILN POKéMON GYM\n"
	.string "LEADER: BRAM HOLLOWAY\l"
	.string "“Forged, not born.”$"

TheKiln_Text_OfficeSign:
	.string "HALCYON WELLNESS OFFICE\n"
	.string "Free care for loyal workers.$"

TheKiln_Text_FurnaceSign:
	.string "HOLLOWAY FOUNDRY\n"
	.string "DEEP FURNACE ACCESS\l"
	.string "CREW ONLY$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

TheKiln_EventScript_OldMan_Burn::
	msgbox TheKiln_Text_OldManBurn, MSGBOX_NPC
	end

TheKiln_EventScript_OldMan_Seal::
	msgbox TheKiln_Text_OldManSeal, MSGBOX_NPC
	end

TheKiln_Text_OldManBurn:
	.string "OLD MAN: The springs run hotter\n"
	.string "since the burn. Good for the\l"
	.string "joints, bad for the nerves.$"

TheKiln_Text_OldManSeal:
	.string "OLD MAN: The WELLNESS OFFICE hung\n"
	.string "a sign: CLOSED FOR GOOD.\p"
	.string "Best news this town ever had.$"


TheKiln_EventScript_Officer_Burn::
	msgbox TheKiln_Text_OfficerBurn, MSGBOX_NPC
	end

TheKiln_EventScript_Officer_Seal::
	msgbox TheKiln_Text_OfficerSeal, MSGBOX_NPC
	end

TheKiln_Text_OfficerBurn:
	.string "TECHNICIAN: HALCYON's gone. I'm\n"
	.string "still here, testing the springs.\l"
	.string "Old habits.$"

TheKiln_Text_OfficerSeal:
	.string "TECHNICIAN: I test the springs\n"
	.string "for the city now, not HALCYON.\l"
	.string "Same readings. Honest report.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
TheKiln_EventScript_Static::
	msgbox TheKiln_Text_Static, MSGBOX_NPC
	end

TheKiln_Text_Static:
	.string "The foundry sims kept the sun up\n"
	.string "forever. Weather from an Ability\l"
	.string "never wore off.\p"
	.string "HALCYON's code for it is\n"
	.string "GEN5WEATHER. Don't ask me what\l"
	.string "the 5 means. Ask the STATIC.$"

@ <<< static
