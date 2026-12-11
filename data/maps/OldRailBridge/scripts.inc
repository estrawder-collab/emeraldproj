@ Ashen Requiem: the Old Rail Bridge (Route 110 layout). The elevated line is dead; the ground path
@ below it links Saltgate Docks to Rustline.

OldRailBridge_MapScripts::
	.byte 0

OldRailBridge_EventScript_Kaleb::
	trainerbattle_single TRAINER_RAILBRIDGE_KALEB, OldRailBridge_Text_KalebIntro, OldRailBridge_Text_KalebDefeat
	msgbox OldRailBridge_Text_KalebPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Timmy::
	trainerbattle_single TRAINER_RAILBRIDGE_TIMMY, OldRailBridge_Text_TimmyIntro, OldRailBridge_Text_TimmyDefeat
	msgbox OldRailBridge_Text_TimmyPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Joseph::
	trainerbattle_single TRAINER_RAILBRIDGE_JOSEPH, OldRailBridge_Text_JosephIntro, OldRailBridge_Text_JosephDefeat
	msgbox OldRailBridge_Text_JosephPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Edward::
	trainerbattle_single TRAINER_RAILBRIDGE_EDWARD, OldRailBridge_Text_EdwardIntro, OldRailBridge_Text_EdwardDefeat
	msgbox OldRailBridge_Text_EdwardPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Dale::
	trainerbattle_single TRAINER_RAILBRIDGE_DALE, OldRailBridge_Text_DaleIntro, OldRailBridge_Text_DaleDefeat
	msgbox OldRailBridge_Text_DalePost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_OldWorker::
	goto_if_set FLAG_REQUIEM_BURN, OldRailBridge_EventScript_OldWorker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldRailBridge_EventScript_OldWorker_Seal  @ requiem
	msgbox OldRailBridge_Text_OldWorker, MSGBOX_NPC
	end

OldRailBridge_EventScript_Scavenger::
	msgbox OldRailBridge_Text_Scavenger, MSGBOX_NPC
	end

OldRailBridge_EventScript_SouthSign::
	msgbox OldRailBridge_Text_SouthSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_NorthSign::
	msgbox OldRailBridge_Text_NorthSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_GateClosed::
	msgbox OldRailBridge_Text_GateClosed, MSGBOX_SIGN
	end

OldRailBridge_EventScript_SignalBox::
	msgbox OldRailBridge_Text_SignalBox, MSGBOX_SIGN
	end

OldRailBridge_EventScript_CanalSign::
	msgbox OldRailBridge_Text_CanalSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_HalcyonNotice::
	msgbox OldRailBridge_Text_HalcyonNotice, MSGBOX_SIGN
	end

OldRailBridge_EventScript_TrainerTip::
	msgbox OldRailBridge_Text_TrainerTip, MSGBOX_SIGN
	end

OldRailBridge_EventScript_FadedSign::
	msgbox OldRailBridge_Text_FadedSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_VandalizedSign::
	msgbox OldRailBridge_Text_VandalizedSign, MSGBOX_SIGN
	end

OldRailBridge_Text_KalebIntro:
	.string "Copper wire, brake shoes, rivets...\n"
	.string "This bridge is a gold mine.\p"
	.string "And you're standing on my claim.$"

OldRailBridge_Text_KalebDefeat:
	.string "Fine! Take the scrap!$"

OldRailBridge_Text_KalebPost:
	.string "HALCYON pays by the kilo for the\n"
	.string "old line's steel. Funny, huh?\l"
	.string "They're buying back their own mess.$"

OldRailBridge_Text_TimmyIntro:
	.string "I know every train that ran on\n"
	.string "this line! All of them!$"

OldRailBridge_Text_TimmyDefeat:
	.string "Derailed...$"

OldRailBridge_Text_TimmyPost:
	.string "The last train out was the\n"
	.string "CORE SHUTTLE. It never arrived.\p"
	.string "My dad says it's still in a\n"
	.string "depot somewhere in RUSTLINE.$"

OldRailBridge_Text_JosephIntro:
	.string "HALCYON SECURITY. This span is\n"
	.string "slated for demolition.\p"
	.string "Turn around, or get escorted.$"

OldRailBridge_Text_JosephDefeat:
	.string "...Report that I let you pass,\n"
	.string "and we'll both be fired.$"

OldRailBridge_Text_JosephPost:
	.string "The bridge isn't safe. That's all\n"
	.string "they told us. That's all I need.$"

OldRailBridge_Text_EdwardIntro:
	.string "Surveying for redevelopment.\n"
	.string "You're interfering with my\l"
	.string "measurements.$"

OldRailBridge_Text_EdwardDefeat:
	.string "Measurement error, clearly.$"

OldRailBridge_Text_EdwardPost:
	.string "My readings say the rust here\n"
	.string "isn't from rain.\p"
	.string "...You didn't hear that from a\n"
	.string "HALCYON employee.$"

OldRailBridge_Text_DaleIntro:
	.string "Nothing bites in this canal but\n"
	.string "the water itself. Want to try?$"

OldRailBridge_Text_DaleDefeat:
	.string "Reeled in. By a kid.$"

OldRailBridge_Text_DalePost:
	.string "The old timers say BARBOACH can\n"
	.string "feel tremors coming.\p"
	.string "They all went to the canal bed\n"
	.string "the week before the CORE blew.$"

OldRailBridge_Text_OldWorker:
	.string "Forty years I drove trains over\n"
	.string "that bridge.\p"
	.string "Now the only thing that moves up\n"
	.string "there is the wind.$"

OldRailBridge_Text_Scavenger:
	.string "Stay off the high line. Half the\n"
	.string "rivets are gone and the other\l"
	.string "half are thinking about it.$"

OldRailBridge_Text_SouthSign:
	.string "OLD RAIL BRIDGE\n"
	.string "{DOWN_ARROW} SALTGATE DOCKS$"

OldRailBridge_Text_NorthSign:
	.string "OLD RAIL BRIDGE\n"
	.string "{UP_ARROW} RUSTLINE RAIL YARDS$"

OldRailBridge_Text_GateClosed:
	.string "HIGH LINE ACCESS - CLOSED\n"
	.string "Structural failure. By order of\l"
	.string "HALCYON INDUSTRIES.$"

OldRailBridge_Text_SignalBox:
	.string "SIGNAL BOX 3\n"
	.string "The door is rusted shut.$"

OldRailBridge_Text_CanalSign:
	.string "WEST CANAL PATH\n"
	.string "Flooded since the blast.$"

OldRailBridge_Text_HalcyonNotice:
	.string "HALCYON INDUSTRIES - NOTICE\n"
	.string "This line will be demolished to\l"
	.string "make way for the CINDERHALL OF\l"
	.string "TOMORROW. Thank you for your\l"
	.string "patience.$"

OldRailBridge_Text_TrainerTip:
	.string "TRAINER TIPS\n"
	.string "STEEL POKéMON shrug off POISON\l"
	.string "completely. FIRE and GROUND moves\l"
	.string "are your best bet.$"

OldRailBridge_Text_FadedSign:
	.string "The sign is too scorched to read.$"

OldRailBridge_Text_VandalizedSign:
	.string "Someone painted over the sign:\n"
	.string "“THE CITY DIDN'T BURN.\l"
	.string "IT WAS BURNED.”$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

OldRailBridge_EventScript_OldWorker_Burn::
	msgbox OldRailBridge_Text_OldWorkerBurn, MSGBOX_NPC
	end

OldRailBridge_EventScript_OldWorker_Seal::
	msgbox OldRailBridge_Text_OldWorkerSeal, MSGBOX_NPC
	end

OldRailBridge_Text_OldWorkerBurn:
	.string "OLD WORKER: The rail crews quit\n"
	.string "when the CORE went up. Covenant\l"
	.string "folk walk the tracks now,\l"
	.string "carrying stones north.$"

OldRailBridge_Text_OldWorkerSeal:
	.string "OLD WORKER: They're relaying the\n"
	.string "line to the CORE district. A\l"
	.string "memorial train will run on the\l"
	.string "anniversary.$"

@ <<< requiem towns
