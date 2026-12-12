@ Ashen Requiem: Halcyon Spire 5F, the Director's office (own layout, gen_spire_floors.py). Story 32: the Renewal Plan is on
@ the desk; taking it brings Calloway down on you (battle, he flees, story 33). The roof stairs are behind him.

HalcyonSpire_5F_MapScripts::
	.byte 0

HalcyonSpire_5F_EventScript_Desk::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 33, HalcyonSpire_5F_EventScript_DeskEmpty
	msgbox HalcyonSpire_5F_Text_Desk, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_OBTAIN_ITEM
	message HalcyonSpire_5F_Text_FoundPlan
	waitfanfare
	waitmessage
	msgbox HalcyonSpire_5F_Text_PlanContents, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_SPIRE_CALLOWAY, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_SPIRE_CALLOWAY, Common_Movement_FacePlayer
	waitmovement 0
	msgbox HalcyonSpire_5F_Text_CallowayCaught, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_SPIRE_CALLOWAY, HalcyonSpire_5F_Text_CallowayDefeat
	msgbox HalcyonSpire_5F_Text_CallowayAfter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SPIRE_CALLOWAY
	setflag FLAG_HIDE_SPIRE_CALLOWAY
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 33
	releaseall
	end

HalcyonSpire_5F_EventScript_DeskEmpty::
	msgbox HalcyonSpire_5F_Text_DeskEmpty, MSGBOX_DEFAULT
	releaseall
	end

HalcyonSpire_5F_EventScript_Calloway::
	lock
	msgbox HalcyonSpire_5F_Text_CallowayPhone, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_5F_EventScript_Secretary::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 33, HalcyonSpire_5F_EventScript_SecretaryAfter
	msgbox HalcyonSpire_5F_Text_Secretary, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_5F_EventScript_SecretaryAfter::
	msgbox HalcyonSpire_5F_Text_SecretaryAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_5F_Text_Desk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The DIRECTOR's desk. Everything on\n"
	.string "it is perfectly straight.\p"
	.string "In the top drawer, under a framed\n"
	.string "photo of a girl with a hammer,\l"
	.string "is a thick folder.$"

HalcyonSpire_5F_Text_FoundPlan:
	.string "{PLAYER} found the CINDERHALL\n"
	.string "RENEWAL PLAN!$"

HalcyonSpire_5F_Text_PlanContents:
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}CINDERHALL RENEWAL PLAN.\n"
	.string "DIRECTOR'S EYES ONLY.\p"
	.string "PHASE ONE: Controlled decommission\n"
	.string "event at the CORE.\p"
	.string "PHASE TWO: Reacquire city land at\n"
	.string "disaster prices.\p"
	.string "PHASE THREE: A new Cinderhall.\n"
	.string "Built, owned and run by HALCYON.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Each page is signed. A. THANE.$"

HalcyonSpire_5F_Text_CallowayCaught:
	.string "CALLOWAY: ...I'll call you back,\n"
	.string "Director.\p"
	.string "You. You really are very hard to\n"
	.string "kill, aren't you?\p"
	.string "Put that down. It's private\n"
	.string "property.$"

HalcyonSpire_5F_Text_CallowayDefeat:
	.string "CALLOWAY: ...Well. That settles\n"
	.string "that.$"

HalcyonSpire_5F_Text_CallowayAfter:
	.string "CALLOWAY: Go on, then. The stairs\n"
	.string "to the roof are right there.\p"
	.string "The DIRECTOR's daughter is up\n"
	.string "there with her flowers.\p"
	.string "Show her the plan. Let's see if\n"
	.string "she believes a dead child over\l"
	.string "her own father.\p"
	.string "As for me, I think I'll take a\n"
	.string "very long holiday. Somewhere far\l"
	.string "away from this city.$"

HalcyonSpire_5F_Text_DeskEmpty:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The DIRECTOR's desk. The drawer is\n"
	.string "empty now.$"

HalcyonSpire_5F_Text_CallowayPhone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}CALLOWAY has his back to you. He's\n"
	.string "on the phone.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}CALLOWAY: ...Yes, Director. The\n"
	.string "car went down with the child in\l"
	.string "it. No body. The canyon's deep.\p"
	.string "...No, sir. Nobody saw anything.$"

HalcyonSpire_5F_Text_Secretary:
	.string "The DIRECTOR is at the CORE all\n"
	.string "week, preparing the ceremony.\p"
	.string "Please don't touch his desk. He\n"
	.string "notices everything.$"

HalcyonSpire_5F_Text_SecretaryAfter:
	.string "I didn't see anything. I don't\n"
	.string "see anything. That's my job.$"
