@ Ashen Requiem: Furnace Tunnels (Fiery Path layout), under Bram's foundry. Halcyon's burn crew; Voss holds the manifest.

FurnaceTunnels_MapScripts::
	.byte 0

FurnaceTunnels_EventScript_Crew1::
	trainerbattle_single TRAINER_FURNACE_CREW_1, FurnaceTunnels_Text_Crew1Intro, FurnaceTunnels_Text_Crew1Defeat
	msgbox FurnaceTunnels_Text_Crew1Post, MSGBOX_AUTOCLOSE
	end

FurnaceTunnels_EventScript_Crew2::
	trainerbattle_single TRAINER_FURNACE_CREW_2, FurnaceTunnels_Text_Crew2Intro, FurnaceTunnels_Text_Crew2Defeat
	msgbox FurnaceTunnels_Text_Crew2Post, MSGBOX_AUTOCLOSE
	end

FurnaceTunnels_EventScript_Guard::
	trainerbattle_single TRAINER_FURNACE_GUARD, FurnaceTunnels_Text_GuardIntro, FurnaceTunnels_Text_GuardDefeat
	msgbox FurnaceTunnels_Text_GuardPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- Voss (story 13 -> 14) ----------------
FurnaceTunnels_EventScript_Voss::
	trainerbattle_single TRAINER_FURNACE_VOSS, FurnaceTunnels_Text_VossIntro, FurnaceTunnels_Text_VossDefeat, FurnaceTunnels_EventScript_VossDefeated
	goto FurnaceTunnels_EventScript_VossDefeated
	end

FurnaceTunnels_EventScript_VossDefeated::
	lock
	msgbox FurnaceTunnels_Text_VossAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_FURNACE_VOSS
	setflag FLAG_HIDE_FURNACE_VOSS
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	playfanfare MUS_OBTAIN_ITEM
	message FurnaceTunnels_Text_FoundManifest
	waitfanfare
	waitmessage
	msgbox FurnaceTunnels_Text_ManifestContents, MSGBOX_DEFAULT
	setflag FLAG_RECEIVED_BURN_MANIFEST
	setflag FLAG_HIDE_KILN_CLINIC_BRAM
	clearflag FLAG_HIDE_KILN_GYM_BRAM
	setvar VAR_ASHEN_STORY, 14
	release
	end

FurnaceTunnels_EventScript_CollapsedShaft::
	msgbox FurnaceTunnels_Text_CollapsedShaft, MSGBOX_SIGN
	end

FurnaceTunnels_EventScript_WarningSign::
	msgbox FurnaceTunnels_Text_WarningSign, MSGBOX_SIGN
	end

@ ---------------- text ----------------
FurnaceTunnels_Text_Crew1Intro:
	.string "Who let a kid down here? You're\n"
	.string "not on the burn roster!$"

FurnaceTunnels_Text_Crew1Defeat:
	.string "I'm writing you up!$"

FurnaceTunnels_Text_Crew1Post:
	.string "Keep your distance from the\n"
	.string "loading bay. The soil sacks are\l"
	.string "the hot ones.$"

FurnaceTunnels_Text_Crew2Intro:
	.string "Masks on in the tunnels. You\n"
	.string "don't have a mask. Problem!$"

FurnaceTunnels_Text_Crew2Defeat:
	.string "Breathe shallow, kid.$"

FurnaceTunnels_Text_Crew2Post:
	.string "We swap filters every two hours.\n"
	.string "BRAM's crew doesn't get filters.\p"
	.string "...I didn't make the rules.$"

FurnaceTunnels_Text_GuardIntro:
	.string "HALCYON SECURITY: This level is\n"
	.string "sealed. Turn around!$"

FurnaceTunnels_Text_GuardDefeat:
	.string "Oof. Not paid enough for this.$"

FurnaceTunnels_Text_GuardPost:
	.string "The foreman's up at the north\n"
	.string "shaft. Don't tell him I let you\l"
	.string "by.$"

FurnaceTunnels_Text_VossIntro:
	.string "VOSS: You. The rail car brat.\p"
	.string "I was reassigned to this oven\n"
	.string "because of you, you know.\p"
	.string "You want to know what we burn?\n"
	.string "Fine. Beat me, and I'll even show\l"
	.string "you the paperwork.$"

FurnaceTunnels_Text_VossDefeat:
	.string "VOSS: ...Unbelievable.$"

FurnaceTunnels_Text_VossAfter:
	.string "VOSS: Keep the manifest. It's a\n"
	.string "copy. HALCYON keeps copies of\l"
	.string "everything.\p"
	.string "And copies of the copies. Who do\n"
	.string "you think will believe a child?\p"
	.string "I'm done with this oven.$"

FurnaceTunnels_Text_FoundManifest:
	.string "{PLAYER} picked up the\n"
	.string "BURN MANIFEST.$"

FurnaceTunnels_Text_ManifestContents:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HALCYON INDUSTRIES - DEEP FURNACE\n"
	.string "LOAD 412: GARDENSHADE TOPSOIL.\p"
	.string "CLASS: CORE RESIDUE.\n"
	.string "HANDLING: INCINERATE.\p"
	.string "CREW EXPOSURE: DO NOT RECORD.$"

FurnaceTunnels_Text_CollapsedShaft:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The shaft above is choked with\n"
	.string "slag. Warm air sighs down it.$"

FurnaceTunnels_Text_WarningSign:
	.string "DEEP FURNACE ACCESS\n"
	.string "MASKS REQUIRED BEYOND THIS POINT\l"
	.string "(HALCYON STAFF ONLY)$"

@ >>> inquiry (tools/ashen/gen_inquiry.py)
FurnaceTunnels_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, FurnaceTunnels_EventScript_WitnessPlain
	setvar VAR_0x8004, 4
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, FurnaceTunnels_EventScript_WitnessAgain
	msgbox FurnaceTunnels_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox FurnaceTunnels_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenInquirySet
	release
	end

FurnaceTunnels_EventScript_WitnessAgain::
	msgbox FurnaceTunnels_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

FurnaceTunnels_EventScript_WitnessPlain::
	msgbox FurnaceTunnels_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

FurnaceTunnels_Text_WitnessStatement:
	.string "RHYS: Three days after, they had\n"
	.string "us feed the furnace with boxes of\l"
	.string "CORE maintenance records.\p"
	.string "Paid double for it. I kept one\n"
	.string "page back. It's an inspection,\l"
	.string "marked FAILED.$"

FurnaceTunnels_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write RHYS's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

FurnaceTunnels_Text_WitnessPlain:
	.string "RHYS: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\l"
	.string "notebook, I'd tell them.$"

@ <<< inquiry
