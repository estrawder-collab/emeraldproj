@ Ashen Requiem: passwords (Reborn / Rejuvenation style). C side: src/ashen_passwords.c.
@ PC: EventScript_AccessPC case 2 -> EventScript_AshenPasswordsPC. New game: the ferry asks first
@ (AshenFerryDeck_EventScript_Intro calls EventScript_AshenPasswordsIntro).
@ AshenPW_Apply's VAR_RESULT: 0 nothing typed, 1 message in gStringVar4, 2 ask to turn off, 3 level menu, 4 percent menu.

EventScript_AshenPasswordsPC::
	playse SE_PC_LOGIN
EventScript_AshenPasswordsPCMenu::
	message AshenPW_Text_Menu
	waitmessage
	dynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, AshenPW_Text_Enter, AshenPW_Text_List, AshenPW_Text_Back
	switch VAR_RESULT
	case 0, EventScript_AshenPasswordsPCEnter
	case 1, EventScript_AshenPasswordsPCList
	goto EventScript_PCMainMenu
	end

EventScript_AshenPasswordsPCEnter::
	call EventScript_AshenPasswordEntry
	goto EventScript_AshenPasswordsPCMenu
	end

EventScript_AshenPasswordsPCList::
	special AshenPW_BufferActive
	msgbox gStringVar4, MSGBOX_DEFAULT
	goto EventScript_AshenPasswordsPCMenu
	end

EventScript_AshenPasswordsIntro::
	msgbox AshenPW_Text_IntroAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenPasswordsIntroEnd
	call EventScript_AshenPasswordEntry
	msgbox AshenPW_Text_IntroDone, MSGBOX_DEFAULT
EventScript_AshenPasswordsIntroEnd::
	closemessage
	return

@ Type passwords until the player says no more (or types nothing).
EventScript_AshenPasswordEntry::
	closemessage
	special AshenPW_Enter
	waitstate
	special AshenPW_Apply
	switch VAR_RESULT
	case 0, EventScript_AshenPasswordEntryEnd
	case 2, EventScript_AshenPasswordAskOff
	case 3, EventScript_AshenPasswordLevel
	case 4, EventScript_AshenPasswordPercent
	msgbox gStringVar4, MSGBOX_DEFAULT
EventScript_AshenPasswordAnother::
	msgbox AshenPW_Text_Another, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, EventScript_AshenPasswordEntry
EventScript_AshenPasswordEntryEnd::
	return

EventScript_AshenPasswordAskOff::
	msgbox gStringVar4, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenPasswordAnother
	special AshenPW_ConfirmOff
	msgbox gStringVar4, MSGBOX_DEFAULT
	goto EventScript_AshenPasswordAnother
	end

EventScript_AshenPasswordLevel::
	message AshenPW_Text_LevelAsk
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 2, DYN_MULTICHOICE_CB_NONE, AshenPW_Text_Minus10, AshenPW_Text_Minus5, AshenPW_Text_Plus5, AshenPW_Text_Plus10, AshenPW_Text_Plus20, AshenPW_Text_Off
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_AshenPasswordAnother
	special AshenPW_SetLevelOffset
	msgbox gStringVar4, MSGBOX_DEFAULT
	goto EventScript_AshenPasswordAnother
	end

EventScript_AshenPasswordPercent::
	message AshenPW_Text_PercentAsk
	waitmessage
	dynmultichoice 0, 0, FALSE, 5, 1, DYN_MULTICHOICE_CB_NONE, AshenPW_Text_Minus20Pct, AshenPW_Text_Plus10Pct, AshenPW_Text_Plus25Pct, AshenPW_Text_Plus50Pct, AshenPW_Text_Off
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_AshenPasswordAnother
	special AshenPW_SetLevelPercent
	msgbox gStringVar4, MSGBOX_DEFAULT
	goto EventScript_AshenPasswordAnother
	end

AshenPW_Text_Menu:
	.string "HALCYON NET: MAINTENANCE ACCESS$"

AshenPW_Text_Enter:
	.string "ENTER A PASSWORD$"

AshenPW_Text_List:
	.string "PASSWORDS ON$"

AshenPW_Text_Back:
	.string "BACK$"

AshenPW_Text_IntroAsk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Before the story begins: do you\n"
	.string "have any passwords to enter?\p"
	.string "You can also enter them later at\n"
	.string "any PC. People in CINDERHALL\l"
	.string "know a few.$"

AshenPW_Text_IntroDone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Choose PASSWORDS on any PC to\n"
	.string "see or change them.$"

AshenPW_Text_Another:
	.string "Enter another password?$"

AshenPW_Text_LevelAsk:
	.string "LEVELOFFSET: change the level of\n"
	.string "every opposing trainer's POKéMON.$"

AshenPW_Text_PercentAsk:
	.string "PERCENTLEVEL: change opposing\n"
	.string "trainers' levels by a percentage.$"

AshenPW_Text_Minus10:
	.string "-10 levels$"

AshenPW_Text_Minus5:
	.string "-5 levels$"

AshenPW_Text_Plus5:
	.string "+5 levels$"

AshenPW_Text_Plus10:
	.string "+10 levels$"

AshenPW_Text_Plus20:
	.string "+20 levels$"

AshenPW_Text_Minus20Pct:
	.string "-20%$"

AshenPW_Text_Plus10Pct:
	.string "+10%$"

AshenPW_Text_Plus25Pct:
	.string "+25%$"

AshenPW_Text_Plus50Pct:
	.string "+50%$"

AshenPW_Text_Off:
	.string "OFF$"
