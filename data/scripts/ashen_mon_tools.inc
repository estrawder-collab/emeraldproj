@ Ashen Requiem: MON TOOLS (key item ITEM_MON_TOOLS, registerable to SELECT).
@ Portable version of the Demon QoL "Mon Tools" menu from the user's Emerald Imperium build.
@ Specials are in src/ashen_mon_tools.c (see the variable conventions at the top of that file).
@ VAR_0x8009 = where Customize returns to (0 = main menu, 1 = the Add Mon menu).

	.set PICK_SPECIES, 0
	.set PICK_MOVE, 1
	.set PICK_ABILITY, 2
	.set PICK_ABILITY_SLOT, 3
	.set PICK_ITEM, 4
	.set OTHER_ABILITY_SLOT, 3

EventScript_AshenMonTools::
	lockall
AshenMT_EventScript_Main::
	setvar VAR_0x8009, 0
	message AshenMT_Text_WhatToDo
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_HealParty, AshenMT_Text_StatEditor, AshenMT_Text_Moves, AshenMT_Text_Ability, AshenMT_Text_AnyMove, AshenMT_Text_Customize, AshenMT_Text_AddMon, AshenMT_Text_AddItems, AshenMT_Text_Friendship, AshenMT_Text_Field, AshenMT_Text_WonderTrade, AshenMT_Text_ReleaseBox, AshenMT_Text_Exit
	switch VAR_RESULT
	case 0, AshenMT_EventScript_HealParty
	case 1, AshenMT_EventScript_StatEditor
	case 2, AshenMT_EventScript_Moves
	case 3, AshenMT_EventScript_Ability
	case 4, AshenMT_EventScript_AnyMove
	case 5, AshenMT_EventScript_Customize
	case 6, AshenMT_EventScript_AddMon
	case 7, AshenMT_EventScript_AddItems
	case 8, AshenMT_EventScript_Friendship
	case 9, AshenMT_EventScript_Field
	case 10, AshenMT_EventScript_WonderTrade
	case 11, AshenMT_EventScript_ReleaseBox
AshenMT_EventScript_Close::
	setvar VAR_0x8009, 0
	closemessage
	releaseall
	end

@ Party POKeMON into VAR_0x8004. VAR_RESULT = TRUE if one (not an EGG) was picked.
AshenMT_EventScript_PickMon::
	special ChoosePartyMon
	setvar VAR_RESULT, FALSE
	goto_if_ge VAR_0x8004, PARTY_SIZE, AshenMT_EventScript_PickMonDone
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, AshenMT_EventScript_PickMonEgg
	setvar VAR_RESULT, TRUE
	return
AshenMT_EventScript_PickMonEgg::
	msgbox AshenMT_Text_Egg, MSGBOX_DEFAULT
	setvar VAR_RESULT, FALSE
AshenMT_EventScript_PickMonDone::
	return

@ VAR_0x8005 = PICK_SPECIES / PICK_MOVE / PICK_ABILITY. First letter, then the name.
@ VAR_RESULT = TRUE and VAR_0x8006 = id, or FALSE (B on the letters).
AshenMT_EventScript_PickByLetter::
	message AshenMT_Text_FirstLetter
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_LetterA, AshenMT_Text_LetterB, AshenMT_Text_LetterC, AshenMT_Text_LetterD, AshenMT_Text_LetterE, AshenMT_Text_LetterF, AshenMT_Text_LetterG, AshenMT_Text_LetterH, AshenMT_Text_LetterI, AshenMT_Text_LetterJ, AshenMT_Text_LetterK, AshenMT_Text_LetterL, AshenMT_Text_LetterM, AshenMT_Text_LetterN, AshenMT_Text_LetterO, AshenMT_Text_LetterP, AshenMT_Text_LetterQ, AshenMT_Text_LetterR, AshenMT_Text_LetterS, AshenMT_Text_LetterT, AshenMT_Text_LetterU, AshenMT_Text_LetterV, AshenMT_Text_LetterW, AshenMT_Text_LetterX, AshenMT_Text_LetterY, AshenMT_Text_LetterZ
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_PickByLetterCancel
	copyvar VAR_0x8006, VAR_RESULT
	special AshenMT_PushNames
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_PickByLetterNone
	message AshenMT_Text_PickOne
	waitmessage
	goto_if_eq VAR_0x8005, PICK_SPECIES, AshenMT_EventScript_PickByLetterSpecies
	@ moves / abilities: shorter list + info panel (power, accuracy, PP, description) over the message box
	dynmultistack 0, 0, FALSE, 4, TRUE, 0, DYN_MULTICHOICE_CB_ASHEN_INFO
	goto AshenMT_EventScript_PickByLetterTake
AshenMT_EventScript_PickByLetterSpecies::
	dynmultistack 0, 0, FALSE, 6, TRUE, 0, DYN_MULTICHOICE_CB_NONE
AshenMT_EventScript_PickByLetterTake::
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_PickByLetter
	return
AshenMT_EventScript_PickByLetterNone::
	msgbox AshenMT_Text_NoneWithLetter, MSGBOX_DEFAULT
	goto AshenMT_EventScript_PickByLetter
AshenMT_EventScript_PickByLetterCancel::
	setvar VAR_RESULT, FALSE
	return

@ ---------------------------------------------------------------- Heal Party
AshenMT_EventScript_HealParty::
	special HealPlayerParty
	playfanfare MUS_HEAL
	message AshenMT_Text_Healed
	waitmessage
	waitfanfare
	waitbuttonpress
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Stat Editor
AshenMT_EventScript_StatEditor::
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	closemessage
	special OpenAshenStatEditor
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Moves (relearn / forget)
AshenMT_EventScript_Moves::
	message AshenMT_Text_RelearnOrForget
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_RelearnMoves, AshenMT_Text_ForgetMove, AshenMT_Text_Back
	switch VAR_RESULT
	case 0, AshenMT_EventScript_Relearn
	case 1, AshenMT_EventScript_Forget
	goto AshenMT_EventScript_Main

AshenMT_EventScript_Relearn::
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, AshenMT_EventScript_Moves
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, AshenMT_EventScript_MovesEgg
	special AshenMT_SetRelearnAll
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_NoMovesToRelearn
AshenMT_EventScript_RelearnView::
	call AshenMT_EventScript_AskMoveView
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Moves
	copyvar VAR_RESULT, VAR_0x8007
	special AshenMT_SetRelearnFilter
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_NoMovesMatch
	closemessage
	special TeachMoveRelearnerMove
	goto AshenMT_EventScript_Main
AshenMT_EventScript_NoMovesMatch::
	msgbox AshenMT_Text_NoMovesMatch, MSGBOX_DEFAULT
	goto AshenMT_EventScript_RelearnView

AshenMT_EventScript_NoMovesToRelearn::
	msgbox AshenMT_Text_NoMovesToRelearn, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Moves
AshenMT_EventScript_MovesEgg::
	msgbox AshenMT_Text_Egg, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Moves

@ Which moves to list and in what order (Learnable moves and Any move share it).
@ Out: VAR_0x8008 = show, VAR_0x8009 = type menu index, VAR_0x8007 = order; VAR_RESULT = FALSE if backed out.
AshenMT_EventScript_AskMoveView::
	message AshenMT_Text_ShowWhich
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_ShowAll, AshenMT_Text_ShowType, AshenMT_Text_ShowPhysical, AshenMT_Text_ShowSpecial, AshenMT_Text_ShowStatus, AshenMT_Text_ShowContact, AshenMT_Text_ShowNoContact
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_AskMoveViewCancel
	copyvar VAR_0x8008, VAR_RESULT
	setvar VAR_0x8009, 0
	goto_if_ne VAR_0x8008, 1, AshenMT_EventScript_AskMoveViewOrder
	message AshenMT_Text_WhichType
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_TypeNormal, AshenMT_Text_TypeFighting, AshenMT_Text_TypeFlying, AshenMT_Text_TypePoison, AshenMT_Text_TypeGround, AshenMT_Text_TypeRock, AshenMT_Text_TypeBug, AshenMT_Text_TypeGhost, AshenMT_Text_TypeSteel, AshenMT_Text_TypeFire, AshenMT_Text_TypeWater, AshenMT_Text_TypeGrass, AshenMT_Text_TypeElectric, AshenMT_Text_TypePsychic, AshenMT_Text_TypeIce, AshenMT_Text_TypeDragon, AshenMT_Text_TypeDark, AshenMT_Text_TypeFairy
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_AskMoveView
	copyvar VAR_0x8009, VAR_RESULT
AshenMT_EventScript_AskMoveViewOrder::
	message AshenMT_Text_SortBy
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_SortName, AshenMT_Text_SortPower, AshenMT_Text_SortType
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_AskMoveView
	copyvar VAR_0x8007, VAR_RESULT
	setvar VAR_RESULT, TRUE
	return
AshenMT_EventScript_AskMoveViewCancel::
	setvar VAR_RESULT, FALSE
	return

AshenMT_EventScript_Forget::
	chooseboxmon SELECT_PC_MON_MOVE_DELETER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, AshenMT_EventScript_Moves
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, AshenMT_EventScript_MovesEgg
	special GetNumMovesSelectedMonHas
	goto_if_eq VAR_RESULT, 1, AshenMT_EventScript_OnlyOneMove
	msgbox AshenMT_Text_WhichMoveToForget, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special MoveDeleterChooseMoveToForget
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_0x8005, MAX_MON_MOVES, AshenMT_EventScript_Moves
	special BufferMoveDeleterNicknameAndMove
	msgbox AshenMT_Text_ForgetConfirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AshenMT_EventScript_Moves
	special MoveDeleterForgetMove
	playfanfare MUS_MOVE_DELETED
	waitfanfare
	msgbox AshenMT_Text_Forgot, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main
AshenMT_EventScript_OnlyOneMove::
	msgbox AshenMT_Text_OnlyOneMove, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Moves

@ ---------------------------------------------------------------- Ability
AshenMT_EventScript_Ability::
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
AshenMT_EventScript_AbilityList::
	setvar VAR_0x8005, PICK_ABILITY_SLOT
	special AshenMT_PushAbilitySlots
	message AshenMT_Text_ChooseAbility
	waitmessage
	dynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_ASHEN_INFO
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	goto_if_eq VAR_0x8006, OTHER_ABILITY_SLOT, AshenMT_EventScript_OtherAbility
	special AshenMT_SetAbilitySlot
	msgbox AshenMT_Text_AbilityNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main
AshenMT_EventScript_OtherAbility::
	setvar VAR_0x8005, PICK_ABILITY
	call AshenMT_EventScript_PickByLetter
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AbilityList
	special AshenMT_SetAnyAbility
	msgbox AshenMT_Text_AbilityNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Any Move
AshenMT_EventScript_AnyMove::
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
AshenMT_EventScript_AnyMoveHow::
	message AshenMT_Text_FindMoveHow
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_FindByLetter, AshenMT_Text_FindBySort
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_Main
	goto_if_eq VAR_RESULT, 1, AshenMT_EventScript_AnyMoveSorted
	setvar VAR_0x8005, PICK_MOVE
	call AshenMT_EventScript_PickByLetter
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AnyMoveHow
	call AshenMT_EventScript_TeachPicked
	goto AshenMT_EventScript_Main
AshenMT_EventScript_AnyMoveSorted::
	call AshenMT_EventScript_AskMoveView
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AnyMoveHow
	copyvar VAR_RESULT, VAR_0x8007
	special AshenMT_PushFilteredMoves
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_AnyMoveNone
	setvar VAR_0x8005, PICK_MOVE
	message AshenMT_Text_PickOne
	waitmessage
	dynmultistack 0, 0, FALSE, 4, FALSE, 0, DYN_MULTICHOICE_CB_ASHEN_INFO
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AnyMoveSorted
	call AshenMT_EventScript_TeachPicked
	goto AshenMT_EventScript_Main
AshenMT_EventScript_AnyMoveNone::
	msgbox AshenMT_Text_NoMovesAtAll, MSGBOX_DEFAULT
	goto AshenMT_EventScript_AnyMoveSorted

@ Teaches move VAR_0x8006 to party slot VAR_0x8004 (asks which move to forget when it knows four).
AshenMT_EventScript_TeachPicked::
	special AshenMT_TeachMove
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_AlreadyKnows
	goto_if_eq VAR_RESULT, 1, AshenMT_EventScript_Learned
	msgbox AshenMT_Text_KnowsFour, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special AshenMT_ChooseMoveToReplace
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_0x8005, MAX_MON_MOVES, AshenMT_EventScript_TeachDone
	special AshenMT_ReplaceMove
	playfanfare MUS_LEVEL_UP
	msgbox AshenMT_Text_ForgotAndLearned, MSGBOX_DEFAULT
	waitfanfare
	return
AshenMT_EventScript_AlreadyKnows::
	msgbox AshenMT_Text_AlreadyKnows, MSGBOX_DEFAULT
	return
AshenMT_EventScript_Learned::
	playfanfare MUS_LEVEL_UP
	msgbox AshenMT_Text_Learned, MSGBOX_DEFAULT
	waitfanfare
AshenMT_EventScript_TeachDone::
	return

@ ---------------------------------------------------------------- Customize
AshenMT_EventScript_Customize::
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
AshenMT_EventScript_CustomizeMenu::
	special AshenMT_BufferMon
	message AshenMT_Text_ChangeWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_Nature, AshenMT_Text_Shiny, AshenMT_Text_Ball, AshenMT_Text_Nickname, AshenMT_Text_Gender, AshenMT_Text_Form, AshenMT_Text_Done
	switch VAR_RESULT
	case 0, AshenMT_EventScript_Nature
	case 1, AshenMT_EventScript_Shiny
	case 2, AshenMT_EventScript_Ball
	case 3, AshenMT_EventScript_Nickname
	case 4, AshenMT_EventScript_Gender
	case 5, AshenMT_EventScript_Form
	goto_if_eq VAR_0x8009, 1, AshenMT_EventScript_AddMonMenu
	goto AshenMT_EventScript_Main

AshenMT_EventScript_Nature::
	special AshenMT_PushNatures
	message AshenMT_Text_PickNature
	waitmessage
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_CustomizeMenu
	special AshenMT_SetNature
	msgbox AshenMT_Text_NatureNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu

AshenMT_EventScript_Shiny::
	special AshenMT_ToggleShiny
	msgbox AshenMT_Text_IsNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu

AshenMT_EventScript_Ball::
	special AshenMT_PushBalls
	message AshenMT_Text_PickBall
	waitmessage
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_CustomizeMenu
	special AshenMT_SetBall
	msgbox AshenMT_Text_BallNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu

AshenMT_EventScript_Nickname::
	closemessage
	special ChangePokemonNickname
	goto AshenMT_EventScript_CustomizeMenu

AshenMT_EventScript_Gender::
	special AshenMT_ToggleGender
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_OneGender
	msgbox AshenMT_Text_IsNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu
AshenMT_EventScript_OneGender::
	msgbox AshenMT_Text_OneGender, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu

AshenMT_EventScript_Form::
	special AshenMT_NextForm
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_NoForms
	msgbox AshenMT_Text_ChangedForm, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu
AshenMT_EventScript_NoForms::
	msgbox AshenMT_Text_NoForms, MSGBOX_DEFAULT
	goto AshenMT_EventScript_CustomizeMenu

@ ---------------------------------------------------------------- Add Mon
AshenMT_EventScript_AddMon::
	setvar VAR_0x8005, PICK_SPECIES
	call AshenMT_EventScript_PickByLetter
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	setvar VAR_0x8007, 50
	message AshenMT_Text_PickLevel
	waitmessage
	special AshenMT_ChooseLevel
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	special AshenMT_GiveMon
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, AshenMT_EventScript_NoRoom
	playfanfare MUS_OBTAIN_ITEM
	message AshenMT_Text_Received
	waitmessage
	waitfanfare
	waitbuttonpress
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, AshenMT_EventScript_SentToPC
AshenMT_EventScript_AddMonMenu::
	setvar VAR_0x8009, 1
	special AshenMT_BufferMon
	message AshenMT_Text_AddMonWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_Level, AshenMT_Text_LearnMove, AshenMT_Text_Customize, AshenMT_Text_Done
	switch VAR_RESULT
	case 0, AshenMT_EventScript_SetLevel
	case 1, AshenMT_EventScript_AddMonLearnMove
	case 2, AshenMT_EventScript_CustomizeMenu
	goto AshenMT_EventScript_Main

AshenMT_EventScript_SetLevel::
	message AshenMT_Text_PickLevel
	waitmessage
	special AshenMT_ChooseLevel
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AddMonMenu
	special AshenMT_SetLevel
	msgbox AshenMT_Text_LevelNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_AddMonMenu

AshenMT_EventScript_AddMonLearnMove::
	setvar VAR_0x8005, PICK_MOVE
	call AshenMT_EventScript_PickByLetter
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_AddMonMenu
	call AshenMT_EventScript_TeachPicked
	goto AshenMT_EventScript_AddMonMenu

AshenMT_EventScript_SentToPC::
	msgbox AshenMT_Text_SentToPC, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main
AshenMT_EventScript_NoRoom::
	msgbox AshenMT_Text_NoRoom, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Add items
@ VAR_0x800A = group (order of the menu below = the ITEMS_* enum in ashen_mon_tools.c),
@ VAR_0x800B = first letter (0xFF = whole list), VAR_0x8009 = the entry to reopen the list on.
	.set ITEM_GROUP_COUNT, 15
	.set ITEM_LETTER_ALL, 0xFF
	.set ITEM_LIST_LONG, 40   @ longer lists ask for the first letter first

AshenMT_EventScript_AddItems::
	message AshenMT_Text_ItemGroup
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_GroupBattle, AshenMT_Text_GroupHeal, AshenMT_Text_GroupStatus, AshenMT_Text_GroupHold, AshenMT_Text_GroupBerries, AshenMT_Text_GroupKey, AshenMT_Text_GroupBalls, AshenMT_Text_GroupTMs, AshenMT_Text_GroupEvolution, AshenMT_Text_GroupTraining, AshenMT_Text_GroupMega, AshenMT_Text_GroupZ, AshenMT_Text_GroupTera, AshenMT_Text_GroupRadioactive, AshenMT_Text_GroupOther, AshenMT_Text_Back
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_Main
	goto_if_ge VAR_RESULT, ITEM_GROUP_COUNT, AshenMT_EventScript_Main
	copyvar VAR_0x800A, VAR_RESULT
	setvar VAR_0x800B, ITEM_LETTER_ALL
	setvar VAR_0x8009, 0
	special AshenMT_CountItems
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_NoItems
	goto_if_le VAR_RESULT, ITEM_LIST_LONG, AshenMT_EventScript_ItemList
AshenMT_EventScript_ItemLetter::
	setvar VAR_0x8009, 0
	message AshenMT_Text_FirstLetter
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_LetterA, AshenMT_Text_LetterB, AshenMT_Text_LetterC, AshenMT_Text_LetterD, AshenMT_Text_LetterE, AshenMT_Text_LetterF, AshenMT_Text_LetterG, AshenMT_Text_LetterH, AshenMT_Text_LetterI, AshenMT_Text_LetterJ, AshenMT_Text_LetterK, AshenMT_Text_LetterL, AshenMT_Text_LetterM, AshenMT_Text_LetterN, AshenMT_Text_LetterO, AshenMT_Text_LetterP, AshenMT_Text_LetterQ, AshenMT_Text_LetterR, AshenMT_Text_LetterS, AshenMT_Text_LetterT, AshenMT_Text_LetterU, AshenMT_Text_LetterV, AshenMT_Text_LetterW, AshenMT_Text_LetterX, AshenMT_Text_LetterY, AshenMT_Text_LetterZ
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, AshenMT_EventScript_AddItems
	copyvar VAR_0x800B, VAR_RESULT
AshenMT_EventScript_ItemList::
	setvar VAR_0x8005, PICK_ITEM
	special AshenMT_PushItems
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_NoItemsWithLetter
	message AshenMT_Text_PickItem
	waitmessage
	dynmultistack 0, 0, FALSE, 4, FALSE, VAR_0x8009, DYN_MULTICHOICE_CB_ASHEN_INFO
	special AshenMT_TakePick
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_ItemListBack
	special AshenMT_PrepareItemCount
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_ItemNoRoom
	goto_if_eq VAR_RESULT, 1, AshenMT_EventScript_ItemGive
	bufferitemname STR_VAR_2, VAR_0x8006
	message AshenMT_Text_HowMany
	waitmessage
	special AshenMT_ChooseItemCount
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_ItemList
AshenMT_EventScript_ItemGive::
	special AshenMT_GiveItem
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_ItemNoRoom
	playse SE_SUCCESS
	msgbox AshenMT_Text_ItemAdded, MSGBOX_DEFAULT
	goto_if_eq VAR_0x800A, 5, AshenMT_EventScript_ItemAfterKey
	goto AshenMT_EventScript_ItemList
@ a key item leaves the list once it's in the bag
AshenMT_EventScript_ItemAfterKey::
	setvar VAR_0x8009, 0
	special AshenMT_CountItems
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_AddItems
	goto AshenMT_EventScript_ItemList
AshenMT_EventScript_ItemListBack::
	goto_if_eq VAR_0x800B, ITEM_LETTER_ALL, AshenMT_EventScript_AddItems
	goto AshenMT_EventScript_ItemLetter
AshenMT_EventScript_ItemNoRoom::
	msgbox AshenMT_Text_ItemNoRoom, MSGBOX_DEFAULT
	goto AshenMT_EventScript_ItemList
AshenMT_EventScript_NoItems::
	goto_if_eq VAR_0x800A, 5, AshenMT_EventScript_NoKeyItems
	msgbox AshenMT_Text_NoItems, MSGBOX_DEFAULT
	goto AshenMT_EventScript_AddItems
AshenMT_EventScript_NoKeyItems::
	msgbox AshenMT_Text_NoKeyItems, MSGBOX_DEFAULT
	goto AshenMT_EventScript_AddItems
AshenMT_EventScript_NoItemsWithLetter::
	msgbox AshenMT_Text_NoneWithLetter, MSGBOX_DEFAULT
	goto AshenMT_EventScript_ItemLetter

@ ---------------------------------------------------------------- Friendship
AshenMT_EventScript_Friendship::
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	special AshenMT_BufferMon
	message AshenMT_Text_FriendshipWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_Max, AshenMT_Text_Zero, AshenMT_Text_Back
	switch VAR_RESULT
	case 0, AshenMT_EventScript_FriendshipMax
	case 1, AshenMT_EventScript_FriendshipZero
	goto AshenMT_EventScript_Main
AshenMT_EventScript_FriendshipMax::
	setvar VAR_0x8006, MAX_FRIENDSHIP
	special AshenMT_SetFriendship
	msgbox AshenMT_Text_FriendshipMaxed, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main
AshenMT_EventScript_FriendshipZero::
	setvar VAR_0x8006, 0
	special AshenMT_SetFriendship
	msgbox AshenMT_Text_FriendshipZeroed, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Field (wild encounters, time of day)
AshenMT_EventScript_Field::
	bufferstring STR_VAR_1, AshenMT_Text_On
	goto_if_unset FLAG_ASHEN_NO_WILD, AshenMT_EventScript_FieldMenu
	bufferstring STR_VAR_1, AshenMT_Text_Off
AshenMT_EventScript_FieldMenu::
	message AshenMT_Text_FieldWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_Encounters, AshenMT_Text_TimeOfDay, AshenMT_Text_Back
	switch VAR_RESULT
	case 0, AshenMT_EventScript_ToggleEncounters
	case 1, AshenMT_EventScript_TimeOfDay
	goto AshenMT_EventScript_Main

AshenMT_EventScript_ToggleEncounters::
	goto_if_set FLAG_ASHEN_NO_WILD, AshenMT_EventScript_EncountersOn
	setflag FLAG_ASHEN_NO_WILD
	bufferstring STR_VAR_1, AshenMT_Text_Off
	msgbox AshenMT_Text_EncountersNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_FieldMenu
AshenMT_EventScript_EncountersOn::
	clearflag FLAG_ASHEN_NO_WILD
	bufferstring STR_VAR_1, AshenMT_Text_On
	msgbox AshenMT_Text_EncountersNow, MSGBOX_DEFAULT
	goto AshenMT_EventScript_FieldMenu

AshenMT_EventScript_TimeOfDay::
	message AshenMT_Text_SetTime
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, AshenMT_Text_Morning, AshenMT_Text_Day, AshenMT_Text_Evening, AshenMT_Text_Night, AshenMT_Text_Back
	goto_if_ge VAR_RESULT, 4, AshenMT_EventScript_Field
	copyvar VAR_0x8006, VAR_RESULT
	special AshenMT_SetTimeOfDay
	msgbox AshenMT_Text_TimeChanged, MSGBOX_DEFAULT
	specialvar VAR_RESULT, AshenMT_TimeNeedsRefresh
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Field
	closemessage
	special AshenMT_RefreshMapInPlace
	waitstate
	releaseall
	end

@ ---------------------------------------------------------------- Wonder Trade
AshenMT_EventScript_WonderTrade::
	msgbox AshenMT_Text_WonderWhich, MSGBOX_DEFAULT
	call AshenMT_EventScript_PickMon
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_Main
	special AshenMT_CheckWonderTrade
	goto_if_eq VAR_RESULT, FALSE, AshenMT_EventScript_LastMon
	msgbox AshenMT_Text_WonderConfirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AshenMT_EventScript_Main
	special AshenMT_DoWonderTrade
	playfanfare MUS_OBTAIN_ITEM
	message AshenMT_Text_WonderDone
	waitmessage
	waitfanfare
	waitbuttonpress
	goto AshenMT_EventScript_Main
AshenMT_EventScript_LastMon::
	msgbox AshenMT_Text_LastMon, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Release box
AshenMT_EventScript_ReleaseBox::
	special AshenMT_CountBox
	goto_if_eq VAR_RESULT, 0, AshenMT_EventScript_BoxEmpty
	msgbox AshenMT_Text_ReleaseConfirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AshenMT_EventScript_Main
	special AshenMT_ReleaseBox
	msgbox AshenMT_Text_ReleaseDone, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main
AshenMT_EventScript_BoxEmpty::
	msgbox AshenMT_Text_BoxEmpty, MSGBOX_DEFAULT
	goto AshenMT_EventScript_Main

@ ---------------------------------------------------------------- Text
AshenMT_Text_WhatToDo:
	.string "ARCHIVE FIELD UNIT: what would\n"
	.string "you like to do?$"
AshenMT_Text_HealParty:
	.string "Heal Party$"
AshenMT_Text_Healed:
	.string "Your POKéMON are fully healed!$"
AshenMT_Text_StatEditor:
	.string "Stat Editor$"
AshenMT_Text_Moves:
	.string "Moves$"
AshenMT_Text_Ability:
	.string "Ability$"
AshenMT_Text_AnyMove:
	.string "Any Move$"
AshenMT_Text_Customize:
	.string "Customize$"
AshenMT_Text_AddMon:
	.string "Add POKéMON$"
AshenMT_Text_AddItems:
	.string "Add items$"
AshenMT_Text_ItemGroup:
	.string "Which kind of item?$"
AshenMT_Text_GroupBattle:
	.string "Battle items$"
AshenMT_Text_GroupHeal:
	.string "Heal items$"
AshenMT_Text_GroupStatus:
	.string "Status items$"
AshenMT_Text_GroupHold:
	.string "Hold items$"
AshenMT_Text_GroupBerries:
	.string "Berries$"
AshenMT_Text_GroupKey:
	.string "Key items$"
AshenMT_Text_GroupBalls:
	.string "POKé BALLS$"
AshenMT_Text_GroupTMs:
	.string "TMs and HMs$"
AshenMT_Text_GroupEvolution:
	.string "Evolution items$"
AshenMT_Text_GroupTraining:
	.string "Training items$"
AshenMT_Text_GroupMega:
	.string "Mega Stones$"
AshenMT_Text_GroupZ:
	.string "Z-Crystals$"
AshenMT_Text_GroupTera:
	.string "Tera Shards$"
AshenMT_Text_GroupRadioactive:
	.string "Radioactive items$"
AshenMT_Text_GroupOther:
	.string "Everything else$"
AshenMT_Text_PickItem:
	.string "Which item?$"
AshenMT_Text_HowMany:
	.string "How many {STR_VAR_2}?$"
AshenMT_Text_ItemAdded:
	.string "{STR_VAR_1} {STR_VAR_2} went into\nthe BAG.$"
AshenMT_Text_ItemNoRoom:
	.string "The BAG has no room for that.$"
AshenMT_Text_NoItems:
	.string "There's nothing of that kind.$"
AshenMT_Text_NoKeyItems:
	.string "You already hold every key item\nyou've earned so far.$"
AshenMT_Text_Friendship:
	.string "Friendship$"
AshenMT_Text_Field:
	.string "Field$"
AshenMT_Text_WonderTrade:
	.string "Wonder Trade$"
AshenMT_Text_ReleaseBox:
	.string "Release Box$"
AshenMT_Text_Exit:
	.string "Exit$"
AshenMT_Text_Back:
	.string "Back$"
AshenMT_Text_Done:
	.string "Done$"
AshenMT_Text_Egg:
	.string "That's an EGG!$"
AshenMT_Text_FirstLetter:
	.string "Pick its first letter.$"
AshenMT_Text_PickOne:
	.string "Which one?$"
AshenMT_Text_NoneWithLetter:
	.string "Nothing starts with that letter.$"

AshenMT_Text_RelearnOrForget:
	.string "Learn a move, or forget one?$"
AshenMT_Text_RelearnMoves:
	.string "Learnable moves$"
AshenMT_Text_ForgetMove:
	.string "Forget a move$"
AshenMT_Text_NoMovesToRelearn:
	.string "There are no moves left for\n"
	.string "that POKéMON to learn.$"
AshenMT_Text_WhichMoveToForget:
	.string "Which move should be forgotten?$"
AshenMT_Text_ForgetConfirm:
	.string "{STR_VAR_1} will forget {STR_VAR_2}.\n"
	.string "Is that OK?$"
AshenMT_Text_Forgot:
	.string "{STR_VAR_1} forgot {STR_VAR_2}.$"
AshenMT_Text_OnlyOneMove:
	.string "That POKéMON only knows one move!$"

AshenMT_Text_ChooseAbility:
	.string "Choose an ability.\n"
	.string "(H) = hidden ability$"
AshenMT_Text_AbilityNow:
	.string "{STR_VAR_1}'s ability is now\n"
	.string "{STR_VAR_2}!$"

AshenMT_Text_AlreadyKnows:
	.string "{STR_VAR_1} already knows\n"
	.string "{STR_VAR_2}.$"
AshenMT_Text_Learned:
	.string "{STR_VAR_1} learned {STR_VAR_2}!$"
AshenMT_Text_KnowsFour:
	.string "{STR_VAR_1} already knows four moves.\n"
	.string "Pick one to forget for {STR_VAR_2}.$"
AshenMT_Text_ForgotAndLearned:
	.string "{STR_VAR_1} forgot {STR_VAR_3}\n"
	.string "and learned {STR_VAR_2}!$"

AshenMT_Text_ChangeWhat:
	.string "Change what about {STR_VAR_1}?$"
AshenMT_Text_Nature:
	.string "Nature$"
AshenMT_Text_Shiny:
	.string "Shiny$"
AshenMT_Text_Ball:
	.string "Ball$"
AshenMT_Text_Nickname:
	.string "Nickname$"
AshenMT_Text_Gender:
	.string "Gender$"
AshenMT_Text_Form:
	.string "Form$"
AshenMT_Text_PickNature:
	.string "Pick a nature.$"
AshenMT_Text_NatureNow:
	.string "{STR_VAR_1}'s nature is now\n"
	.string "{STR_VAR_2}!$"
AshenMT_Text_IsNow:
	.string "{STR_VAR_1} is now {STR_VAR_2}!$"
AshenMT_Text_PickBall:
	.string "Pick a ball.$"
AshenMT_Text_BallNow:
	.string "{STR_VAR_1} now lives in\n"
	.string "the {STR_VAR_2}!$"
AshenMT_Text_OneGender:
	.string "{STR_VAR_1}'s species only\n"
	.string "has one gender.$"
AshenMT_Text_ChangedForm:
	.string "{STR_VAR_1} changed form!$"
AshenMT_Text_NoForms:
	.string "{STR_VAR_1} has no other forms.$"

AshenMT_Text_PickLevel:
	.string "Pick a level.\n"
	.string "{UP_ARROW}{DOWN_ARROW}: 1   {LEFT_ARROW}{RIGHT_ARROW}: 10   A: OK$"
AshenMT_Text_Received:
	.string "{PLAYER} received {STR_VAR_2}!$"
AshenMT_Text_AddMonWhat:
	.string "{STR_VAR_1}, Lv. {STR_VAR_3}\n"
	.string "What would you like to change?$"
AshenMT_Text_Level:
	.string "Level$"
AshenMT_Text_LearnMove:
	.string "Learn Move$"
AshenMT_Text_LevelNow:
	.string "{STR_VAR_1} is now Lv. {STR_VAR_3}!$"
AshenMT_Text_SentToPC:
	.string "Your party is full, so {STR_VAR_2}\n"
	.string "was sent to the PC.$"
AshenMT_Text_NoRoom:
	.string "There's no room in your party\n"
	.string "or the PC.$"

AshenMT_Text_FriendshipWhat:
	.string "Set {STR_VAR_1}'s\n"
	.string "friendship to what?$"
AshenMT_Text_Max:
	.string "Max$"
AshenMT_Text_Zero:
	.string "Zero (0)$"
AshenMT_Text_FriendshipMaxed:
	.string "{STR_VAR_1}'s friendship\n"
	.string "is now maxed out!$"
AshenMT_Text_FriendshipZeroed:
	.string "{STR_VAR_1}'s friendship\n"
	.string "is now zero.$"

AshenMT_Text_FieldWhat:
	.string "Wild encounters: {STR_VAR_1}\n"
	.string "What would you like to change?$"
AshenMT_Text_On:
	.string "ON$"
AshenMT_Text_Off:
	.string "OFF$"
AshenMT_Text_Encounters:
	.string "Encounters$"
AshenMT_Text_TimeOfDay:
	.string "Time of Day$"
AshenMT_Text_EncountersNow:
	.string "Wild encounters are now {STR_VAR_1}.$"
AshenMT_Text_SetTime:
	.string "Set the time to…$"
AshenMT_Text_Morning:
	.string "Morning$"
AshenMT_Text_Day:
	.string "Day$"
AshenMT_Text_Evening:
	.string "Evening$"
AshenMT_Text_Night:
	.string "Night$"
AshenMT_Text_TimeChanged:
	.string "The time has changed.$"

AshenMT_Text_WonderWhich:
	.string "Which POKéMON will you send out\n"
	.string "on a Wonder Trade?$"
AshenMT_Text_WonderConfirm:
	.string "Trade {STR_VAR_1} for a random\n"
	.string "POKéMON? You can't undo this!$"
AshenMT_Text_WonderDone:
	.string "{STR_VAR_1} was traded away…\n"
	.string "You received {STR_VAR_2}!$"
AshenMT_Text_LastMon:
	.string "You can't trade your last POKéMON!$"

AshenMT_Text_ReleaseConfirm:
	.string "Release all {STR_VAR_2} POKéMON in\n"
	.string "{STR_VAR_1}? This can't be undone!$"
AshenMT_Text_ReleaseDone:
	.string "Done! The box is now empty.$"
AshenMT_Text_BoxEmpty:
	.string "Your current PC box is already\n"
	.string "empty.$"

AshenMT_Text_LetterA:
	.string "A$"
AshenMT_Text_LetterB:
	.string "B$"
AshenMT_Text_LetterC:
	.string "C$"
AshenMT_Text_LetterD:
	.string "D$"
AshenMT_Text_LetterE:
	.string "E$"
AshenMT_Text_LetterF:
	.string "F$"
AshenMT_Text_LetterG:
	.string "G$"
AshenMT_Text_LetterH:
	.string "H$"
AshenMT_Text_LetterI:
	.string "I$"
AshenMT_Text_LetterJ:
	.string "J$"
AshenMT_Text_LetterK:
	.string "K$"
AshenMT_Text_LetterL:
	.string "L$"
AshenMT_Text_LetterM:
	.string "M$"
AshenMT_Text_LetterN:
	.string "N$"
AshenMT_Text_LetterO:
	.string "O$"
AshenMT_Text_LetterP:
	.string "P$"
AshenMT_Text_LetterQ:
	.string "Q$"
AshenMT_Text_LetterR:
	.string "R$"
AshenMT_Text_LetterS:
	.string "S$"
AshenMT_Text_LetterT:
	.string "T$"
AshenMT_Text_LetterU:
	.string "U$"
AshenMT_Text_LetterV:
	.string "V$"
AshenMT_Text_LetterW:
	.string "W$"
AshenMT_Text_LetterX:
	.string "X$"
AshenMT_Text_LetterY:
	.string "Y$"
AshenMT_Text_LetterZ:
	.string "Z$"

@ Learnable moves view (MON TOOLS > Moves > Relearn)
AshenMT_Text_ShowWhich:
	.string "Which moves should the list show?$"
AshenMT_Text_WhichType:
	.string "Moves of which type?$"
AshenMT_Text_SortBy:
	.string "How should the list be ordered?$"
AshenMT_Text_NoMovesMatch:
	.string "None of the moves it can learn\nmatch that.$"
AshenMT_Text_ShowAll:
	.string "All moves$"
AshenMT_Text_ShowType:
	.string "One type…$"
AshenMT_Text_ShowPhysical:
	.string "Physical$"
AshenMT_Text_ShowSpecial:
	.string "Special$"
AshenMT_Text_ShowStatus:
	.string "Status$"
AshenMT_Text_ShowContact:
	.string "Contact$"
AshenMT_Text_ShowNoContact:
	.string "No contact$"
AshenMT_Text_SortName:
	.string "By name$"
AshenMT_Text_SortPower:
	.string "Strongest first$"
AshenMT_Text_SortType:
	.string "By type, then power$"
AshenMT_Text_TypeNormal:
	.string "NORMAL$"
AshenMT_Text_TypeFighting:
	.string "FIGHTING$"
AshenMT_Text_TypeFlying:
	.string "FLYING$"
AshenMT_Text_TypePoison:
	.string "POISON$"
AshenMT_Text_TypeGround:
	.string "GROUND$"
AshenMT_Text_TypeRock:
	.string "ROCK$"
AshenMT_Text_TypeBug:
	.string "BUG$"
AshenMT_Text_TypeGhost:
	.string "GHOST$"
AshenMT_Text_TypeSteel:
	.string "STEEL$"
AshenMT_Text_TypeFire:
	.string "FIRE$"
AshenMT_Text_TypeWater:
	.string "WATER$"
AshenMT_Text_TypeGrass:
	.string "GRASS$"
AshenMT_Text_TypeElectric:
	.string "ELECTRIC$"
AshenMT_Text_TypePsychic:
	.string "PSYCHIC$"
AshenMT_Text_TypeIce:
	.string "ICE$"
AshenMT_Text_TypeDragon:
	.string "DRAGON$"
AshenMT_Text_TypeDark:
	.string "DARK$"
AshenMT_Text_TypeFairy:
	.string "FAIRY$"
AshenMT_Text_FindMoveHow:
	.string "Find the move how?$"
AshenMT_Text_FindByLetter:
	.string "By first letter$"
AshenMT_Text_FindBySort:
	.string "Filter and sort$"
AshenMT_Text_NoMovesAtAll:
	.string "No move in the game matches that.$"
