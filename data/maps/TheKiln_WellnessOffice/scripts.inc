@ Ashen Requiem: Halcyon Wellness Office (Lavaridge herb shop layout). Medicine in exchange for a loyalty pledge.

TheKiln_WellnessOffice_MapScripts::
	.byte 0

TheKiln_WellnessOffice_EventScript_Clerk::
	call EventScript_AshenCampReport @ >>> factions
	call EventScript_AshenInterrogate_0 @ >>> archive
	lock
	faceplayer
	msgbox TheKiln_WellnessOffice_Text_Clerk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, TheKiln_WellnessOffice_EventScript_ClerkYes
	msgbox TheKiln_WellnessOffice_Text_ClerkNo, MSGBOX_DEFAULT
	release
	end

TheKiln_WellnessOffice_EventScript_ClerkYes::
	msgbox TheKiln_WellnessOffice_Text_ClerkYes, MSGBOX_DEFAULT
	release
	end

TheKiln_WellnessOffice_EventScript_Signed::
	msgbox TheKiln_WellnessOffice_Text_Signed, MSGBOX_NPC
	end

TheKiln_WellnessOffice_EventScript_Unsigned::
	msgbox TheKiln_WellnessOffice_Text_Unsigned, MSGBOX_NPC
	end

TheKiln_WellnessOffice_Text_Clerk:
	.string "Welcome to HALCYON WELLNESS!\p"
	.string "KILNEX is free for every worker\n"
	.string "who signs our loyalty pledge.\p"
	.string "Would you like to sign today?$"

TheKiln_WellnessOffice_Text_ClerkYes:
	.string "Wonderful! Your employee number,\n"
	.string "please?\p"
	.string "...You don't have one? Oh. Then\n"
	.string "I'm afraid you don't qualify.\p"
	.string "Have a healthy day!$"

TheKiln_WellnessOffice_Text_ClerkNo:
	.string "Of course. The offer never\n"
	.string "expires. Neither does the pain.\p"
	.string "...I mean, have a healthy day!$"

TheKiln_WellnessOffice_Text_Signed:
	.string "I signed. The pain's gone.\p"
	.string "Can't feel much of anything,\n"
	.string "really. Hands, feet...\p"
	.string "That's fine. That's normal.\n"
	.string "They said that's normal.$"

TheKiln_WellnessOffice_Text_Unsigned:
	.string "I come in here every day to\n"
	.string "read the pledge again.\p"
	.string "Every week they add a line.\n"
	.string "Today's says we waive the right\l"
	.string "to our own medical records.$"
