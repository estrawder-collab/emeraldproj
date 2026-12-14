EventScript_UseSurf::
	checkfieldmove FIELD_MOVE_SURF
	goto_if_eq VAR_RESULT, PARTY_SIZE, EventScript_UseRaft
	bufferpartymonnick STR_VAR_1, VAR_RESULT
	setfieldeffectargument 0, VAR_RESULT
	lockall
	msgbox gText_WantToUseSurf, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ReleaseUseSurf
	msgbox gText_PlayerUsedSurf, MSGBOX_DEFAULT
	dofieldeffect FLDEFF_USE_SURF
EventScript_ReleaseUseSurf::
	releaseall
EventScript_EndUseSurf::
	end

@ Ashen Requiem: no POKéMON knows SURF, but the player has the RAFT
EventScript_UseRaft::
	checkitem ITEM_RAFT
	goto_if_eq VAR_RESULT, FALSE, EventScript_EndUseSurf
	lockall
	msgbox Text_WantToUseRaft, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ReleaseUseSurf
	msgbox Text_PlayerUsedRaft, MSGBOX_DEFAULT
	setfieldeffectargument 0, PARTY_SIZE
	dofieldeffect FLDEFF_USE_SURF
	releaseall
	end

Text_WantToUseRaft:
	.string "The water is grey and still.\n"
	.string "Would you like to use the RAFT?$"

Text_PlayerUsedRaft:
	.string "{PLAYER} pushed off on WREN's RAFT!$"

EventScript_CurrentTooFast::
	lockall
	checkfieldmove FIELD_MOVE_SURF
	goto_if_eq VAR_RESULT, FALSE, EventScript_CurrentTooFastEndMsg
	playse SE_SELECT
	msgbox Text_CurrentTooFast
EventScript_CurrentTooFastEndMsg::
	releaseall
	end
