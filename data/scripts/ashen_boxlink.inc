@ Ashen Requiem (round 32 QoL): the BOX LINK, PC storage from the bag or SELECT (ItemUseOutOfBattle_BoxLink).
EventScript_AshenBoxLink::
	lockall
	playse SE_PC_LOGIN
	msgbox AshenBoxLink_Text_Open, MSGBOX_DEFAULT
	special ShowPokemonStorageSystemPC
	playse SE_PC_OFF
	releaseall
	end

AshenBoxLink_Text_Open:
	.string "The BOX LINK crackles onto\n"
	.string "HALCYON NET's storage line.$"
