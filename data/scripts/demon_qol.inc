@ ---------------------------------------------------------------------------
@ Demon QoL scripts (Demon_Quingar91)
@ ---------------------------------------------------------------------------

@ ---- Cheat codes (called from the GameCube cheat script) ----
DemonQoL_CheatNuzlockeOn::
	msgbox EnterCheatCode_SucceededText, MSGBOX_DEFAULT
	msgbox DemonQoL_Text_NuzlockeOn, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_CheatNuzlockeOff::
	msgbox EnterCheatCode_SucceededText, MSGBOX_DEFAULT
	msgbox DemonQoL_Text_NuzlockeOff, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_CheatExp::
	msgbox EnterCheatCode_SucceededText, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8006, 1, DemonQoL_CheatExpNormal
	buffernumberstring STR_VAR_1, VAR_0x8006
	msgbox DemonQoL_Text_ExpBoost, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_CheatExpNormal::
	msgbox DemonQoL_Text_ExpNormal, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_CheatDemonOn::
	msgbox EnterCheatCode_SucceededText, MSGBOX_DEFAULT
	call DemonQoL_GiveMegaStones
	msgbox DemonQoL_Text_DemonOn, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_CheatDemonOff::
	msgbox EnterCheatCode_SucceededText, MSGBOX_DEFAULT
	msgbox DemonQoL_Text_DemonOff, MSGBOX_DEFAULT
	releaseall
	end

DemonQoL_GiveMegaStones::
	giveitemfast ITEM_VENUSAURITE
	giveitemfast ITEM_CHARIZARDITE_X
	giveitemfast ITEM_CHARIZARDITE_Y
	giveitemfast ITEM_BLASTOISINITE 
	giveitemfast ITEM_BEEDRILLITE
	giveitemfast ITEM_PIDGEOTITE
	giveitemfast ITEM_ALAKAZITE
	giveitemfast ITEM_SLOWBRONITE
	giveitemfast ITEM_GENGARITE
	giveitemfast ITEM_KANGASKHANITE
	giveitemfast ITEM_PINSIRITE
	giveitemfast ITEM_GYARADOSITE
	giveitemfast ITEM_AERODACTYLITE
	giveitemfast ITEM_MEWTWONITE_X
	giveitemfast ITEM_MEWTWONITE_Y
	giveitemfast ITEM_AMPHAROSITE
	giveitemfast ITEM_STEELIXITE
	giveitemfast ITEM_SCIZORITE
	giveitemfast ITEM_HERACRONITE
	giveitemfast ITEM_HOUNDOOMINITE
	giveitemfast ITEM_TYRANITARITE
	giveitemfast ITEM_SCEPTILITE
	giveitemfast ITEM_BLAZIKENITE
	giveitemfast ITEM_SWAMPERTITE
	giveitemfast ITEM_GARDEVOIRITE
	giveitemfast ITEM_SABLENITE
	giveitemfast ITEM_MAWILITE
	giveitemfast ITEM_AGGRONITE
	giveitemfast ITEM_MEDICHAMITE
	giveitemfast ITEM_MANECTITE
	giveitemfast ITEM_SHARPEDONITE
	giveitemfast ITEM_CAMERUPTITE
	giveitemfast ITEM_ALTARIANITE
	giveitemfast ITEM_BANETTITE
	giveitemfast ITEM_ABSOLITE
	giveitemfast ITEM_GLALITITE
	giveitemfast ITEM_SALAMENCITE
	giveitemfast ITEM_METAGROSSITE
	giveitemfast ITEM_LATIASITE
	giveitemfast ITEM_LATIOSITE
	giveitemfast ITEM_LOPUNNITE
	giveitemfast ITEM_GARCHOMPITE
	giveitemfast ITEM_LUCARIONITE
	giveitemfast ITEM_ABOMASITE
	giveitemfast ITEM_GALLADITE
	giveitemfast ITEM_AUDINITE
	giveitemfast ITEM_DIANCITE
	giveitemfast ITEM_LUXRITE
	giveitemfast ITEM_TORTERRITE
	giveitemfast ITEM_EMPOLEONITE_O
	giveitemfast ITEM_EMPOLEONITE_D
	giveitemfast ITEM_INFERNAPITE
	giveitemfast ITEM_KINGLERITE
	giveitemfast ITEM_BUTTERFRITE
	giveitemfast ITEM_MACHAMPITE
	giveitemfast ITEM_LAPRASITE
	giveitemfast ITEM_SNORLAXITE
	giveitemfast ITEM_GARBODORITE
	giveitemfast ITEM_ORBEETLITE
	giveitemfast ITEM_DREDNAWITE
	giveitemfast ITEM_COALOSSITE
	giveitemfast ITEM_APPLITE
	giveitemfast ITEM_SANDACONDITE
	giveitemfast ITEM_TOXTRICITITE
	giveitemfast ITEM_CENTISKITE
	giveitemfast ITEM_GRIMMITE
	giveitemfast ITEM_COPPERAJITE
	giveitemfast ITEM_SLAKITE
	giveitemfast ITEM_ROSERADITE
	giveitemfast ITEM_DUSKNOIRITE
	return

DemonQoL_Text_DemonOn:
	.string "Demon mode ON!\p"
	.string "DexAll, EZCatch, Shiny Starters\n"
	.string "and Shiny Roamers are on.\p"
	.string "Your Pokédex is complete, your money\n"
	.string "is maxed, and you got every Mega Stone!\p"
	.string "Mon Tools and the Stat Editor are\n"
	.string "now in your L menu!$"

DemonQoL_Text_DemonOff:
	.string "Demon mode OFF.\p"
	.string "DexAll, EZCatch, Shiny Starters\n"
	.string "and Shiny Roamers are off.$"

DemonQoL_Text_NuzlockeOn:
	.string "Nuzlocke mode is ON!\p"
	.string "Only your first catch in each area\n"
	.string "counts. Dupes don't, shinies always do.\p"
	.string "A Pokémon that faints is dead and\n"
	.string "can't be healed or revived.$"

DemonQoL_Text_NuzlockeOff:
	.string "Nuzlocke mode is OFF.$"

DemonQoL_Text_ExpBoost:
	.string "EXP gain is now x{STR_VAR_1}!$"

DemonQoL_Text_ExpNormal:
	.string "EXP gain is back to normal.$"

@ ---- Instant nurse ----
DemonQoL_Text_NurseHealed:
	.string "Your Pokémon are fully healed!\n"
	.string "We hope to see you again!$"

@ ---- Mon Tools (L menu, replaces the direct Stat Editor entry) ----
DemonQoL_EventScript_MonTools::
	lockall
	setvar VAR_0x800A, 0
	message DemonQoL_Text_ToolsWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 7, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptEditStats, DemonQoL_Text_OptMoves, DemonQoL_Text_OptAbility, DemonQoL_Text_OptCustomize, DemonQoL_Text_OptFly, DemonQoL_Text_OptField, DemonQoL_Text_OptAddMon, DemonQoL_Text_OptAddItem, DemonQoL_Text_OptWonderTrade, DemonQoL_Text_OptCancel
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEditStats
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_ToolsMoves
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_ToolsAbility
	goto_if_eq VAR_RESULT, 3, DemonQoL_EventScript_ToolsCustomize
	goto_if_eq VAR_RESULT, 4, DemonQoL_EventScript_ToolsFly
	goto_if_eq VAR_RESULT, 5, DemonQoL_EventScript_ToolsField
	goto_if_eq VAR_RESULT, 6, DemonQoL_EventScript_ToolsAddMon
	goto_if_eq VAR_RESULT, 7, DemonQoL_EventScript_ToolsAddItem
	goto_if_eq VAR_RESULT, 8, DemonQoL_EventScript_ToolsWonderTrade
	releaseall
	end

DemonQoL_EventScript_ToolsEditStats::
	fadescreen FADE_TO_BLACK
	releaseall
	callnative Demon_ScriptOpenStatEditor
	end

DemonQoL_EventScript_ToolsFriendship::
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_FriendshipPick::
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	message DemonQoL_Text_FriendshipTo
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptMax, DemonQoL_Text_OptZero, DemonQoL_Text_OptCancel
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_FriendshipMax
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_FriendshipZero
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_FriendshipMax::
	setvar VAR_0x8005, 255
	callnative Demon_ScriptSetFriendship
	msgbox DemonQoL_Text_FriendshipMaxed, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_FriendshipZero::
	setvar VAR_0x8005, 0
	callnative Demon_ScriptSetFriendship
	msgbox DemonQoL_Text_FriendshipZeroed, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsForget::
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_ForgetPicked::
	specialvar VAR_RESULT, GetNumMovesSelectedMonHas
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_ToolsOneMove
	msgbox DemonQoL_Text_WhichMove, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special MoveDeleterChooseMoveToForget
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_0x8005, MAX_MON_MOVES, DemonQoL_EventScript_ToolsEnd
	special BufferMoveDeleterNicknameAndMove
	msgbox DemonQoL_Text_ConfirmForget, MSGBOX_YESNO
	goto_if_ne VAR_RESULT, YES, DemonQoL_EventScript_ToolsEnd
	special MoveDeleterForgetMove
	playfanfare MUS_MOVE_DELETED
	waitfanfare
	msgbox DemonQoL_Text_Forgot, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

@ Any move: every move in the game, picked by first letter, taught to any Pokemon
DemonQoL_EventScript_ToolsAnyMove::
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_AnyMovePicked::
	message DemonQoL_Text_AnyMoveLetter
	waitmessage
	setvar VAR_0x8007, 1
	callnative Demon_ScriptChooseLetter
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	message DemonQoL_Text_AnyMoveWhich
	waitmessage
	callnative Demon_ScriptChooseAnyMove
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_AnyMovePicked
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_AnyMovePicked
	callnative Demon_ScriptTryTeachMove
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_AnyMoveKnown
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_AnyMoveFull
	playfanfare MUS_LEVEL_UP
	msgbox DemonQoL_Text_AnyMoveLearned, MSGBOX_DEFAULT
	waitfanfare
	goto DemonQoL_EventScript_ToolsEnd
DemonQoL_EventScript_AnyMoveKnown::
	msgbox DemonQoL_Text_AnyMoveKnows, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_AnyMovePicked
DemonQoL_EventScript_AnyMoveFull::
	msgbox DemonQoL_Text_AnyMoveForget, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special MoveDeleterChooseMoveToForget
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_0x8005, MAX_MON_MOVES, DemonQoL_EventScript_ToolsEnd
	callnative Demon_ScriptReplaceMove
	playfanfare MUS_LEVEL_UP
	msgbox DemonQoL_Text_AnyMoveReplaced, MSGBOX_DEFAULT
	waitfanfare
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsOneMove::
	msgbox DemonQoL_Text_OneMove, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsEgg::
	msgbox DemonQoL_Text_Egg, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsReleaseBox::
	callnative Demon_ScriptCountCurrentBox
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_BoxEmpty
	buffernumberstring STR_VAR_1, VAR_0x8006
	buffernumberstring STR_VAR_2, VAR_RESULT
	msgbox DemonQoL_Text_ConfirmRelease, MSGBOX_YESNO
	goto_if_ne VAR_RESULT, YES, DemonQoL_EventScript_ToolsEnd
	callnative Demon_ScriptReleaseBox
	msgbox DemonQoL_Text_Released, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_BoxEmpty::
	msgbox DemonQoL_Text_BoxEmpty, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsWonderTrade::
	msgbox DemonQoL_Text_WonderWhich, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_le VAR_RESULT, 1, DemonQoL_EventScript_WonderLast
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	msgbox DemonQoL_Text_WonderConfirm, MSGBOX_YESNO
	goto_if_ne VAR_RESULT, YES, DemonQoL_EventScript_ToolsEnd
	callnative Demon_ScriptWonderTrade
	goto_if_eq VAR_RESULT, FALSE, DemonQoL_EventScript_ToolsEnd
	callnative UpdateFollowingPokemon
	playfanfare MUS_EVOLVED
	message DemonQoL_Text_WonderDone
	waitmessage
	waitfanfare
	waitbuttonpress
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_WonderLast::
	msgbox DemonQoL_Text_WonderLast, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

@ Moves: Relearn (all moves) or Forget a move
DemonQoL_EventScript_ToolsMoves::
	message DemonQoL_Text_MovesWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptRelearn, DemonQoL_Text_OptAnyMove, DemonQoL_Text_OptForget, DemonQoL_Text_OptCancel
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsRelearn
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_ToolsAnyMove
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_ToolsForget
	goto DemonQoL_EventScript_ToolsEnd

@ Relearn moves: every level-up, egg and TM/tutor move the species can learn, as often as you like
DemonQoL_EventScript_ToolsRelearn::
	setvar VAR_MOVE_MANAGER, MOVE_REMINDER_NORMAL
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChooseMonForMoveRelearner
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_RelearnPicked::
	goto_if_eq VAR_0x8005, 0, DemonQoL_EventScript_NoRelearn
	special TeachMoveRelearnerMove
	waitstate
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_NoRelearn::
	msgbox DemonQoL_Text_NoRelearn, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

@ Ability chooser: pick any of the species' abilities, hidden one included
DemonQoL_EventScript_ToolsAbility::
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_AbilityPicked::
	callnative Demon_ScriptChooseSpeciesAbility
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	goto_if_eq VAR_RESULT, 0xFFFE, DemonQoL_EventScript_AnyAbility
	msgbox DemonQoL_Text_AbilitySet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_AnyAbility::
	callnative Demon_ScriptChooseAnyAbility
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	msgbox DemonQoL_Text_AbilitySet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_ToolsFly::
	fadescreen FADE_TO_BLACK
	callnative Demon_ScriptOpenFlyMap
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_ToolsFlyGone
	fadescreen FADE_FROM_BLACK
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_ToolsCantFlyHere
	msgbox DemonQoL_Text_NeedFeatherBadge, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd
DemonQoL_EventScript_ToolsCantFlyHere::
	msgbox DemonQoL_Text_CantFlyHere, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd
DemonQoL_EventScript_ToolsFlyGone::
	releaseall
	end

@ ---- Customize: pick a mon once, then change things until Done ----
DemonQoL_EventScript_ToolsCustomize::
	msgbox DemonQoL_Text_WhichMon, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, DemonQoL_EventScript_ToolsEnd
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, DemonQoL_EventScript_ToolsEgg
DemonQoL_EventScript_CustomizeMenu::
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	message DemonQoL_Text_CustomizeWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 7, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptNature, DemonQoL_Text_OptShiny, DemonQoL_Text_OptBall, DemonQoL_Text_OptNickname, DemonQoL_Text_OptGender, DemonQoL_Text_OptForm, DemonQoL_Text_OptLevel, DemonQoL_Text_OptEvolve, DemonQoL_Text_OptFriendship, DemonQoL_Text_OptClone, DemonQoL_Text_OptDone
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustNature
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_CustShiny
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_CustBall
	goto_if_eq VAR_RESULT, 3, DemonQoL_EventScript_CustNickname
	goto_if_eq VAR_RESULT, 4, DemonQoL_EventScript_CustGender
	goto_if_eq VAR_RESULT, 5, DemonQoL_EventScript_CustForm
	goto_if_eq VAR_RESULT, 6, DemonQoL_EventScript_CustLevel
	goto_if_eq VAR_RESULT, 7, DemonQoL_EventScript_CustEvolve
	goto_if_eq VAR_RESULT, 8, DemonQoL_EventScript_FriendshipPick
	goto_if_eq VAR_RESULT, 9, DemonQoL_EventScript_CustClone
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_CustLevel::
	callnative Demon_ScriptBufferAddedMon
	message DemonQoL_Text_PickLevel
	waitmessage
	callnative Demon_ScriptPickLevel
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustomizeMenu
	copyvar VAR_0x8005, VAR_RESULT
	callnative Demon_ScriptSetLevel
	callnative Demon_ScriptBufferAddedMon
	msgbox DemonQoL_Text_LevelSet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustEvolve::
	callnative Demon_ScriptChooseEvolution
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_CustNoEvo
	goto_if_eq VAR_RESULT, 3, DemonQoL_EventScript_CustDoEvolve
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustomizeMenu
DemonQoL_EventScript_CustDoEvolve::
	fadescreen FADE_TO_BLACK
	callnative Demon_ScriptStartEvolution
	waitstate
	goto DemonQoL_EventScript_CustomizeMenu
DemonQoL_EventScript_CustNoEvo::
	msgbox DemonQoL_Text_NoEvo, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustClone::
	callnative Demon_ScriptCloneMon
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_CustCloneNoRoom
	playfanfare MUS_OBTAIN_ITEM
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_CustClonePC
	message DemonQoL_Text_CloneParty
	goto DemonQoL_EventScript_CustCloneDone
DemonQoL_EventScript_CustClonePC::
	message DemonQoL_Text_ClonePC
DemonQoL_EventScript_CustCloneDone::
	waitmessage
	waitfanfare
	waitbuttonpress
	goto DemonQoL_EventScript_CustomizeMenu
DemonQoL_EventScript_CustCloneNoRoom::
	msgbox DemonQoL_Text_AddNoRoom, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustNature::
	callnative Demon_ScriptChooseNature
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustomizeMenu
	msgbox DemonQoL_Text_NatureSet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustShiny::
	callnative Demon_ScriptToggleShiny
	msgbox DemonQoL_Text_NowIs, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustBall::
	callnative Demon_ScriptChooseBall
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustomizeMenu
	msgbox DemonQoL_Text_BallSet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustNickname::
	fadescreen FADE_TO_BLACK
	special ChangePokemonNickname
	waitstate
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustGender::
	callnative Demon_ScriptToggleGender
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustOneGender
	msgbox DemonQoL_Text_NowIs, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu
DemonQoL_EventScript_CustOneGender::
	msgbox DemonQoL_Text_OneGender, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

DemonQoL_EventScript_CustForm::
	callnative Demon_ScriptChooseForm
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_CustNoForms
	waitstate
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_CustomizeMenu
	msgbox DemonQoL_Text_FormSet, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu
DemonQoL_EventScript_CustNoForms::
	msgbox DemonQoL_Text_NoForms, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_CustomizeMenu

@ ---- Field: wild encounters and time of day ----
DemonQoL_EventScript_ToolsField::
	setvar VAR_0x8006, 0
DemonQoL_EventScript_FieldList::
	message DemonQoL_Text_FieldWhat
	waitmessage
	callnative Demon_ScriptFieldMenu
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	goto_if_eq VAR_0x8006, 1, DemonQoL_EventScript_FieldTime
	callnative Demon_ScriptFieldToggle
	goto DemonQoL_EventScript_FieldList

DemonQoL_EventScript_FieldTime::
	message DemonQoL_Text_TimeWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptMorning, DemonQoL_Text_OptDay, DemonQoL_Text_OptEvening, DemonQoL_Text_OptNight, DemonQoL_Text_OptCancel
	closemessage
	goto_if_ge VAR_RESULT, 4, DemonQoL_EventScript_FieldTimeBack
	copyvar VAR_0x8005, VAR_RESULT
	callnative Demon_ScriptSetTimeOfDay
	msgbox DemonQoL_Text_TimeSet, MSGBOX_DEFAULT
	setvar VAR_0x8006, 1
	goto DemonQoL_EventScript_FieldList

@ ---- Add Mon: letter -> species -> level, then customize it ----
DemonQoL_EventScript_ToolsAddMon::
	message DemonQoL_Text_AddLetter
	waitmessage
	setvar VAR_0x8007, 0
	callnative Demon_ScriptChooseLetter
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	message DemonQoL_Text_AddSpecies
	waitmessage
	callnative Demon_ScriptChooseAddSpecies
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsAddMon
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsAddMon
	setvar VAR_0x8005, 50
	message DemonQoL_Text_PickLevel
	waitmessage
	callnative Demon_ScriptPickLevel
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	copyvar VAR_0x8005, VAR_RESULT
	callnative Demon_ScriptCreateMon
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_AddNoRoom
	playfanfare MUS_OBTAIN_ITEM
	message DemonQoL_Text_AddGot
	waitmessage
	waitfanfare
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_AddToPC
	waitbuttonpress
	setvar VAR_0x800A, 1
DemonQoL_EventScript_AddMonMenu::
	callnative Demon_ScriptBufferAddedMon
	message DemonQoL_Text_AddMenu
	waitmessage
	dynmultichoice 0, 0, FALSE, 7, 0, DYN_MULTICHOICE_CB_NONE, DemonQoL_Text_OptLevel, DemonQoL_Text_OptAbility, DemonQoL_Text_OptLearnMove, DemonQoL_Text_OptAnyMove, DemonQoL_Text_OptForget, DemonQoL_Text_OptCustomize, DemonQoL_Text_OptEditStats, DemonQoL_Text_OptDone
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_AddLevel
	goto_if_eq VAR_RESULT, 1, DemonQoL_EventScript_AbilityPicked
	goto_if_eq VAR_RESULT, 2, DemonQoL_EventScript_AddLearn
	goto_if_eq VAR_RESULT, 3, DemonQoL_EventScript_AnyMovePicked
	goto_if_eq VAR_RESULT, 4, DemonQoL_EventScript_ForgetPicked
	goto_if_eq VAR_RESULT, 5, DemonQoL_EventScript_CustomizeMenu
	goto_if_eq VAR_RESULT, 6, DemonQoL_EventScript_ToolsEditStats
	setvar VAR_0x800A, 0
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_AddLevel::
	message DemonQoL_Text_PickLevel
	waitmessage
	callnative Demon_ScriptPickLevel
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_AddMonMenu
	copyvar VAR_0x8005, VAR_RESULT
	callnative Demon_ScriptSetLevel
	goto DemonQoL_EventScript_AddMonMenu

DemonQoL_EventScript_AddLearn::
	setvar VAR_MOVE_MANAGER, MOVE_REMINDER_NORMAL
	callnative Demon_ScriptCountRelearnable
	goto DemonQoL_EventScript_RelearnPicked

DemonQoL_EventScript_AddToPC::
	waitbuttonpress
	msgbox DemonQoL_Text_AddPC, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_AddNoRoom::
	msgbox DemonQoL_Text_AddNoRoom, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsEnd

DemonQoL_EventScript_FieldTimeBack::
	setvar VAR_0x8006, 1
	goto DemonQoL_EventScript_FieldList

@ ---- Add Item: letter -> item -> how many ----
DemonQoL_EventScript_ToolsAddItem::
	message DemonQoL_Text_AddItemLetter
	waitmessage
	setvar VAR_0x8007, 2
	callnative Demon_ScriptChooseLetter
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsEnd
	message DemonQoL_Text_AddItemWhich
	waitmessage
	callnative Demon_ScriptChooseItem
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_AddItemNone
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsAddItem
	message DemonQoL_Text_AddItemHowMany
	waitmessage
	callnative Demon_ScriptPickQuantity
	waitstate
	closemessage
	goto_if_eq VAR_RESULT, 0, DemonQoL_EventScript_ToolsAddItem
	copyvar VAR_0x8005, VAR_RESULT
	callnative Demon_ScriptAddItem
	goto_if_eq VAR_RESULT, FALSE, DemonQoL_EventScript_AddItemFull
	playfanfare MUS_OBTAIN_ITEM
	message DemonQoL_Text_AddItemDone
	waitmessage
	waitfanfare
	waitbuttonpress
	goto DemonQoL_EventScript_ToolsAddItem
DemonQoL_EventScript_AddItemNone::
	closemessage
	goto DemonQoL_EventScript_ToolsAddItem
DemonQoL_EventScript_AddItemFull::
	msgbox DemonQoL_Text_AddItemFull, MSGBOX_DEFAULT
	goto DemonQoL_EventScript_ToolsAddItem

@ ---- Rematch (Field toggle): a beaten trainer offers another battle ----
DemonQoL_EventScript_AskRematchSingle::
	goto_if_unset FLAG_UNUSED_0x40, DemonQoL_EventScript_NoRematch
	specialvar VAR_RESULT, GetTrainerBattleMode
	goto_if_ne VAR_RESULT, TRAINER_BATTLE_SINGLE, DemonQoL_EventScript_NoRematch
	goto DemonQoL_EventScript_AskRematch
DemonQoL_EventScript_AskRematchDouble::
	goto_if_unset FLAG_UNUSED_0x40, DemonQoL_EventScript_NoRematch
	specialvar VAR_RESULT, GetTrainerBattleMode
	goto_if_ne VAR_RESULT, TRAINER_BATTLE_DOUBLE, DemonQoL_EventScript_NoRematch
	special HasEnoughMonsForDoubleBattle
	goto_if_ne VAR_RESULT, PLAYER_HAS_TWO_USABLE_MONS, DemonQoL_EventScript_NoRematch
DemonQoL_EventScript_AskRematch::
	msgbox DemonQoL_Text_RematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DemonQoL_EventScript_NoRematch
	closemessage
	special PlayTrainerEncounterMusic
	goto EventScript_DoTrainerBattle
DemonQoL_EventScript_NoRematch::
	gotopostbattlescript

DemonQoL_EventScript_ToolsEnd::
	goto_if_eq VAR_0x800A, 1, DemonQoL_EventScript_AddMonMenu
	releaseall
	end

DemonQoL_Text_ToolsWhat:
	.string "Mon Tools: what would you like to do?$"
DemonQoL_Text_OptEditStats:
	.string "Stat Editor$"
DemonQoL_Text_OptMoves:
	.string "Moves$"
DemonQoL_Text_MovesWhat:
	.string "Relearn a move, or forget one?$"
DemonQoL_Text_OptRelearn:
	.string "Relearn moves$"
DemonQoL_Text_NoRelearn:
	.string "There are no moves left for\n"
	.string "that Pokémon to learn.$"
DemonQoL_Text_OptAbility:
	.string "Ability$"
DemonQoL_Text_WhichAbility:
	.string "Choose an ability.\n"
	.string "(H) = hidden ability$"
DemonQoL_Text_AbilitySet:
	.string "{STR_VAR_1}'s ability is now\n"
	.string "{STR_VAR_2}!$"
DemonQoL_Text_OneAbility:
	.string "That Pokémon only has one ability.$"
DemonQoL_Text_OptAnyAbility:
	.string "Other ability...$"
DemonQoL_Text_AnyAbility:
	.string "Pick any ability.\n"
	.string "Left/Right to page, B to cancel.$"
DemonQoL_Text_OptAnyMove:
	.string "Any Move$"
DemonQoL_Text_AnyMoveLetter:
	.string "Teach which move?\nPick its first letter.$"
DemonQoL_Text_AnyMoveWhich:
	.string "Teach which move?$"
DemonQoL_Text_AnyMoveLearned:
	.string "{STR_VAR_1} learned {STR_VAR_2}!$"
DemonQoL_Text_AnyMoveKnows:
	.string "{STR_VAR_1} already knows\n{STR_VAR_2}.$"
DemonQoL_Text_AnyMoveForget:
	.string "{STR_VAR_1} already knows four moves.\nPick one to forget for {STR_VAR_2}.$"
DemonQoL_Text_AnyMoveReplaced:
	.string "{STR_VAR_1} forgot {STR_VAR_3}\nand learned {STR_VAR_2}!$"
DemonQoL_Text_OptAddItem:
	.string "Add Item$"
DemonQoL_Text_OptEvolve:
	.string "Evolve$"
DemonQoL_Text_OptClone:
	.string "Clone$"
DemonQoL_Text_AddItemLetter:
	.string "Add which item?\nPick its first letter.$"
DemonQoL_Text_AddItemWhich:
	.string "Add which item?$"
DemonQoL_Text_AddItemHowMany:
	.string "How many?\n{UP_ARROW}{DOWN_ARROW}: 1   {LEFT_ARROW}{RIGHT_ARROW}: 10   A: OK$"
DemonQoL_Text_AddItemDone:
	.string "Put {STR_VAR_2} {STR_VAR_1}\nin the Bag.$"
DemonQoL_Text_AddItemFull:
	.string "There's no room in the Bag\nfor that.$"
DemonQoL_Text_LevelSet:
	.string "{STR_VAR_1} is now Lv. {STR_VAR_2}.$"
DemonQoL_Text_NoEvo:
	.string "{STR_VAR_1} can't evolve\nany further.$"
DemonQoL_Text_CloneParty:
	.string "A copy of {STR_VAR_1}\njoined your party!$"
DemonQoL_Text_ClonePC:
	.string "A copy of {STR_VAR_1}\nwas sent to the PC!$"
DemonQoL_Text_RematchAsk:
	.string "Battle this trainer again?$"
DemonQoL_Text_OptAddMon:
	.string "Add Mon$"
DemonQoL_Text_OptLevel:
	.string "Level$"
DemonQoL_Text_OptLearnMove:
	.string "Learn Move$"
DemonQoL_Text_AddLetter:
	.string "Add which Pokémon?\nPick its first letter.$"
DemonQoL_Text_AddSpecies:
	.string "Add which Pokémon?$"
DemonQoL_Text_PickLevel:
	.string "Pick a level.\n{UP_ARROW}{DOWN_ARROW}: 1   {LEFT_ARROW}{RIGHT_ARROW}: 10   A: OK$"
DemonQoL_Text_AddGot:
	.string "{PLAYER} received {STR_VAR_1}!$"
DemonQoL_Text_AddMenu:
	.string "{STR_VAR_1}, Lv. {STR_VAR_2}\nWhat would you like to change?$"
DemonQoL_Text_AddPC:
	.string "Your party is full, so {STR_VAR_1}\nwas sent to the PC.$"
DemonQoL_Text_AddNoRoom:
	.string "There's no room in your party\nor the PC.$"
DemonQoL_Text_OptCustomize:
	.string "Customize$"
DemonQoL_Text_OptField:
	.string "Field$"
DemonQoL_Text_OptNature:
	.string "Nature$"
DemonQoL_Text_OptShiny:
	.string "Shiny$"
DemonQoL_Text_OptBall:
	.string "Ball$"
DemonQoL_Text_OptNickname:
	.string "Nickname$"
DemonQoL_Text_OptGender:
	.string "Gender$"
DemonQoL_Text_OptForm:
	.string "Form$"
DemonQoL_Text_OptDone:
	.string "Done$"
DemonQoL_Text_CustomizeWhat:
	.string "Change what about {STR_VAR_1}?$"
DemonQoL_Text_NatureSet:
	.string "{STR_VAR_1}'s nature is now\n{STR_VAR_2}!$"
DemonQoL_Text_NowIs:
	.string "{STR_VAR_1} is now {STR_VAR_2}!$"
DemonQoL_Text_BallSet:
	.string "{STR_VAR_1} now lives in\nthe {STR_VAR_2}!$"
DemonQoL_Text_OneGender:
	.string "{STR_VAR_1}'s species only\nhas one gender.$"
DemonQoL_Text_FormSet:
	.string "{STR_VAR_1} changed form!$"
DemonQoL_Text_NoForms:
	.string "{STR_VAR_1} has no other forms.$"
DemonQoL_Text_FieldWhat:
	.string "Field options$"
DemonQoL_Text_OptEncounters:
	.string "Encounters$"
DemonQoL_Text_OptTime:
	.string "Time of Day$"
DemonQoL_Text_EncountersNow:
	.string "Wild encounters are now {STR_VAR_1}.$"
DemonQoL_Text_TimeWhat:
	.string "Set the time to...$"
DemonQoL_Text_OptMorning:
	.string "Morning$"
DemonQoL_Text_OptDay:
	.string "Day$"
DemonQoL_Text_OptEvening:
	.string "Evening$"
DemonQoL_Text_OptNight:
	.string "Night$"
DemonQoL_Text_TimeSet:
	.string "The time has changed.$"
DemonQoL_Text_OptFly:
	.string "Fly$"
DemonQoL_Text_NeedFeatherBadge:
	.string "You need the Feather Badge to Fly.$"
DemonQoL_Text_CantFlyHere:
	.string "You can't Fly from here.$"
DemonQoL_Text_OptFriendship:
	.string "Friendship$"
DemonQoL_Text_OptForget:
	.string "Forget a move$"
DemonQoL_Text_OptReleaseBox:
	.string "Release box$"
DemonQoL_Text_OptWonderTrade:
	.string "Wonder Trade$"
DemonQoL_Text_WonderWhich:
	.string "Which Pokémon will you send out\n"
	.string "on a Wonder Trade?$"
DemonQoL_Text_WonderConfirm:
	.string "Trade {STR_VAR_1} for a random\n"
	.string "Pokémon? You can't undo this!$"
DemonQoL_Text_WonderDone:
	.string "{STR_VAR_1} was traded away...\n"
	.string "You received {STR_VAR_2}!$"
DemonQoL_Text_WonderLast:
	.string "You can't trade your last Pokémon!$"
DemonQoL_Text_OptCancel:
	.string "Cancel$"
DemonQoL_Text_OptMax:
	.string "Max (255)$"
DemonQoL_Text_OptZero:
	.string "Zero (0)$"
DemonQoL_Text_WhichMon:
	.string "Choose a Pokémon.$"
DemonQoL_Text_FriendshipTo:
	.string "Set {STR_VAR_1}'s\n"
	.string "friendship to what?$"
DemonQoL_Text_FriendshipMaxed:
	.string "{STR_VAR_1}'s friendship\n"
	.string "is now maxed out!$"
DemonQoL_Text_FriendshipZeroed:
	.string "{STR_VAR_1}'s friendship\n"
	.string "is now zero.$"
DemonQoL_Text_WhichMove:
	.string "Which move should be forgotten?$"
DemonQoL_Text_ConfirmForget:
	.string "{STR_VAR_1} will forget {STR_VAR_2}.\n"
	.string "Is that OK?$"
DemonQoL_Text_Forgot:
	.string "{STR_VAR_1} forgot {STR_VAR_2}.$"
DemonQoL_Text_OneMove:
	.string "That Pokémon only knows one move!$"
DemonQoL_Text_Egg:
	.string "That's an Egg!$"
DemonQoL_Text_ConfirmRelease:
	.string "Release all {STR_VAR_2} Pokémon in\n"
	.string "Box {STR_VAR_1}? This can't be undone!$"
DemonQoL_Text_Released:
	.string "Done! The box is now empty.$"
DemonQoL_Text_BoxEmpty:
	.string "Your current PC box is already empty.$"

@ ---- Banker NPC (every Poké Mart) ----
DemonQoL_EventScript_Banker::
	lock
	faceplayer
	msgbox DemonQoL_Text_BankerHello, MSGBOX_DEFAULT
	callnative Demon_ScriptMaxMoney
	playse SE_SHOP
	msgbox DemonQoL_Text_BankerDone, MSGBOX_YESNO
	goto_if_ne VAR_RESULT, YES, DemonQoL_EventScript_BankerBye
	pokemart DemonQoL_BankerStock
DemonQoL_EventScript_BankerBye::
	msgbox DemonQoL_Text_BankerBye, MSGBOX_DEFAULT
	release
	end

DemonQoL_Text_BankerHello:
	.string "I'm the Banker! Let me top up\n"
	.string "your wallet before you shop.$"
DemonQoL_Text_BankerDone:
	.string "Your money is maxed out!\p"
	.string "Want to browse my special stock?\n"
	.string "Stones, candies, Master Balls...$"
DemonQoL_Text_BankerBye:
	.string "Come back anytime!$"

	.align 2
DemonQoL_BankerStock:
	.2byte ITEM_MASTER_BALL
	.2byte ITEM_RARE_CANDY
	.2byte ITEM_PP_UP
	.2byte ITEM_PP_MAX
	.2byte ITEM_MAX_ELIXIR
	.2byte ITEM_ABILITY_CAPSULE
	.2byte ITEM_ABILITY_PATCH
	.2byte ITEM_BOTTLE_CAP
	.2byte ITEM_GOLD_BOTTLE_CAP
	.2byte ITEM_ADAMANT_MINT
	.2byte ITEM_JOLLY_MINT
	.2byte ITEM_MODEST_MINT
	.2byte ITEM_TIMID_MINT
	.2byte ITEM_BOLD_MINT
	.2byte ITEM_IMPISH_MINT
	.2byte ITEM_CALM_MINT
	.2byte ITEM_CAREFUL_MINT
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DAWN_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_OVAL_STONE
	.2byte ITEM_RAZOR_CLAW
	.2byte ITEM_RAZOR_FANG
	.2byte ITEM_KINGS_ROCK
	.2byte ITEM_METAL_COAT
	.2byte ITEM_DRAGON_SCALE
	.2byte ITEM_UPGRADE
	.2byte ITEM_DUBIOUS_DISC
	.2byte ITEM_PROTECTOR
	.2byte ITEM_ELECTIRIZER
	.2byte ITEM_MAGMARIZER
	.2byte ITEM_REAPER_CLOTH
	.2byte ITEM_PRISM_SCALE
	.2byte ITEM_SACHET
	.2byte ITEM_WHIPPED_DREAM
	.2byte ITEM_DEEP_SEA_TOOTH
	.2byte ITEM_DEEP_SEA_SCALE
	.2byte ITEM_LINKING_CORD
	.2byte ITEM_LIFE_ORB
	.2byte ITEM_LEFTOVERS
	.2byte ITEM_CHOICE_BAND
	.2byte ITEM_CHOICE_SPECS
	.2byte ITEM_CHOICE_SCARF
	.2byte ITEM_FOCUS_SASH
	.2byte ITEM_ASSAULT_VEST
	.2byte ITEM_ROCKY_HELMET
	.2byte ITEM_HEAVY_DUTY_BOOTS
	.2byte ITEM_EVIOLITE
	.2byte ITEM_EXPERT_BELT
	.2byte ITEM_WEAKNESS_POLICY
	.2byte ITEM_LIGHT_CLAY
	.2byte ITEM_AIR_BALLOON
	.2byte ITEM_LUM_BERRY
	.2byte ITEM_SITRUS_BERRY
	.2byte ITEM_LUCKY_EGG
	.2byte ITEM_NONE
	release
	end

@ ---- Item description after finding an item (VAR_0x8006 = item) ----
DemonQoL_ShowItemDesc::
	callnative Demon_ScriptBufferItemDesc
	goto_if_eq VAR_RESULT, FALSE, DemonQoL_ShowItemDescEnd
	msgbox gStringVar4, MSGBOX_DEFAULT
DemonQoL_ShowItemDescEnd::
	return

@ ---- Team Preview before trainer battles ----
DemonQoL_TeamPreview::
	setvar VAR_RESULT, 0
	callnative Demon_ScriptTeamPreview
	call_if_eq VAR_RESULT, 1, DemonQoL_TeamPreviewWait
	setvar VAR_RESULT, 2
	callnative Demon_ScriptTeamPreview
	call_if_eq VAR_RESULT, 1, DemonQoL_TeamPreviewWait
	return

DemonQoL_TeamPreviewWait::
	waitstate
	return
