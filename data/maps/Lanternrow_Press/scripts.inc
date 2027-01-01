@ Ashen Requiem: The Lantern Press (Cozmo's house layout). Story 16 -> 17: hand over the burn manifest.

Lanternrow_Press_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_Press_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Lanternrow_Press_OnFrame
	.byte 0

Lanternrow_Press_EventScript_Editor::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 20, Lanternrow_Press_EventScript_EditorPrinting
	goto_if_ge VAR_ASHEN_STORY, 17, Lanternrow_Press_EventScript_EditorWaiting
	msgbox Lanternrow_Press_Text_EditorReads, MSGBOX_DEFAULT
	setvar VAR_ASHEN_STORY, 17
	call Lanternrow_Press_EventScript_GiveLantern
	release
	end

Lanternrow_Press_EventScript_EditorWaiting::
	call Lanternrow_Press_EventScript_GiveLanternIfMissing
	msgbox Lanternrow_Press_Text_EditorWaiting, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorPrinting::
	call Lanternrow_Press_EventScript_GiveLanternIfMissing
	goto_if_ge VAR_ASHEN_STORY, 39, Lanternrow_Press_EventScript_EditorPostgame  @ finale
	msgbox Lanternrow_Press_Text_EditorPrinting, MSGBOX_DEFAULT
	release
	end

@ The STORM LANTERN lights dark caves while it's in the bag (the Catacombs under the Old Quarter, badge 7).
@ Saves made past story 17 before the lantern existed get it on the next talk.
Lanternrow_Press_EventScript_GiveLanternIfMissing::
	checkitem ITEM_STORM_LANTERN
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_NopReturn
Lanternrow_Press_EventScript_GiveLantern::
	msgbox Lanternrow_Press_Text_Lantern, MSGBOX_DEFAULT
	giveitem ITEM_STORM_LANTERN
	msgbox Lanternrow_Press_Text_LanternUse, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_Typesetter::
	msgbox Lanternrow_Press_Text_Typesetter, MSGBOX_NPC
	end

Lanternrow_Press_Text_EditorReads:
	.string "EDITOR: The LANTERN PRESS.\n"
	.string "What've you got?\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the BURN MANIFEST.\n"
	.string "The editor reads it twice.\p"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}EDITOR: CORE RESIDUE... With a\n"
	.string "HALCYON stamp.\p"
	.string "This is the biggest story since\n"
	.string "the ASHFALL itself.\p"
	.string "And if I print it, HALCYON burns\n"
	.string "this house down by morning.\p"
	.string "Unless VESPER LANE says we print.\n"
	.string "Her word keeps this street safe.\p"
	.string "Go to her parlor, the big tent.\n"
	.string "If she says yes, we roll.$"

Lanternrow_Press_Text_EditorWaiting:
	.string "EDITOR: Plates are set and the\n"
	.string "ink's mixed. We're waiting on\l"
	.string "VESPER. The big tent, kid.$"

Lanternrow_Press_Text_EditorPrinting:
	.string "EDITOR: VESPER said print it,\n"
	.string "so we're printing it. All night.\p"
	.string "By sunrise every lantern on this\n"
	.string "street will have a copy hanging\l"
	.string "under it.$"

Lanternrow_Press_Text_Typesetter:
	.string "HALCYON owns every paper in the\n"
	.string "city except ours.\p"
	.string "They tried to buy us six times.\n"
	.string "Then they tried matches.$"

Lanternrow_Press_Text_Lantern:
	.string "EDITOR: One more thing.\p"
	.string "HALCYON cuts our power every time\n"
	.string "we print something they hate.\p"
	.string "So we set type by lantern light.\n"
	.string "Take a spare.$"

Lanternrow_Press_Text_LanternUse:
	.string "EDITOR: Keep it in your bag and\n"
	.string "dark places stay lit.\p"
	.string "You'll want it if you ever go\n"
	.string "down into the CATACOMBS under\l"
	.string "the OLD QUARTER.$"

@ >>> finale (tools/ashen/gen_postgame_finale.py)
Lanternrow_Press_OnTransition:
	setflag FLAG_TEMP_11
	setvar VAR_TEMP_1, 0
	goto_if_lt VAR_ASHEN_STORY, 39, Lanternrow_Press_EventScript_FinaleNo
	goto_if_set FLAG_ASHEN_FINALE_DONE, Lanternrow_Press_EventScript_FinaleShowCast
	goto_if_unset FLAG_ASHEN_REACH_CALLOWAY_BEATEN, Lanternrow_Press_EventScript_FinaleNo
	goto_if_unset FLAG_ASHEN_MIRE_BOSS_BEATEN, Lanternrow_Press_EventScript_FinaleNo
	goto_if_unset FLAG_ASHEN_CINDER_BOSS_BEATEN, Lanternrow_Press_EventScript_FinaleNo
	goto_if_unset FLAG_ASHEN_RELAY_BOSS_BEATEN, Lanternrow_Press_EventScript_FinaleNo
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Lanternrow_Press_EventScript_FinaleNo
	goto_if_unset FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, Lanternrow_Press_EventScript_FinaleNo
	setvar VAR_TEMP_1, 1
Lanternrow_Press_EventScript_FinaleShowCast::
	clearflag FLAG_TEMP_11
Lanternrow_Press_EventScript_FinaleNo::
	end

Lanternrow_Press_OnFrame:
	map_script_2 VAR_TEMP_1, 1, Lanternrow_Press_EventScript_Finale
	.2byte 0

Lanternrow_Press_EventScript_Finale::
	lockall
	setvar VAR_TEMP_1, 0
	applymovement LOCALID_PLAYER, Lanternrow_Press_Movement_WalkIn
	waitmovement 0
	msgbox Lanternrow_Press_Text_FinaleWren1, MSGBOX_DEFAULT
	msgbox Lanternrow_Press_Text_FinaleEvidence, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_ILSE, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Lanternrow_Press_Text_FinaleIlse, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_CORIN, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	call_if_set FLAG_REQUIEM_BURN, Lanternrow_Press_EventScript_FinaleBurn1
	call_if_set FLAG_REQUIEM_SEAL, Lanternrow_Press_EventScript_FinaleSeal1
	applymovement LOCALID_PRESS_EDITOR, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Lanternrow_Press_Text_FinaleEditor, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_OBTAIN_TMHM
	waitfanfare
	playbgm MUS_ASHEN_REQUIEM, FALSE
	call_if_set FLAG_REQUIEM_BURN, Lanternrow_Press_EventScript_FinaleBurnHeadline
	call_if_set FLAG_REQUIEM_SEAL, Lanternrow_Press_EventScript_FinaleSealHeadline
	special BufferPlayerSurname
	msgbox Lanternrow_Press_Text_FinaleName, MSGBOX_DEFAULT
	checkitem ITEM_SHINY_CHARM
	goto_if_eq VAR_RESULT, TRUE, Lanternrow_Press_EventScript_FinaleCap
	msgbox Lanternrow_Press_Text_FinaleGift, MSGBOX_DEFAULT
	giveitem ITEM_SHINY_CHARM
	goto Lanternrow_Press_EventScript_FinaleCard
	end

Lanternrow_Press_EventScript_FinaleCap::
	msgbox Lanternrow_Press_Text_FinaleGift, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
Lanternrow_Press_EventScript_FinaleCard::
	setflag FLAG_ASHEN_FINALE_DONE
	closemessage
	fadescreen FADE_TO_BLACK
	msgbox Lanternrow_Press_Text_FinaleCard, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	fadedefaultbgm
	releaseall
	end

Lanternrow_Press_EventScript_FinaleBurn1::
	msgbox Lanternrow_Press_Text_FinaleCorinBurn, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_MARA, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Lanternrow_Press_Text_FinaleMaraBurn, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_FinaleSeal1::
	msgbox Lanternrow_Press_Text_FinaleCorinSeal, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_MARA, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Lanternrow_Press_Text_FinaleMaraSeal, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_FinaleBurnHeadline::
	msgbox Lanternrow_Press_Text_FinaleHeadlineBurn, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_FinaleSealHeadline::
	msgbox Lanternrow_Press_Text_FinaleHeadlineSeal, MSGBOX_DEFAULT
	return

Lanternrow_Press_Movement_WalkIn:
	walk_up
	walk_up
	walk_in_place_faster_up
	step_end

Lanternrow_Press_EventScript_FinaleWren::
	msgbox Lanternrow_Press_Text_AfterWren, MSGBOX_NPC
	end

Lanternrow_Press_EventScript_FinaleIlse::
	msgbox Lanternrow_Press_Text_AfterIlse, MSGBOX_NPC
	end

Lanternrow_Press_EventScript_FinaleCorin::
	msgbox Lanternrow_Press_Text_AfterCorin, MSGBOX_NPC
	end

Lanternrow_Press_EventScript_FinaleMara::
	msgbox Lanternrow_Press_Text_AfterMara, MSGBOX_NPC
	end

@ the editor after the Requiem: counts the stories you've brought in and hints at the rest
Lanternrow_Press_EventScript_EditorPostgame::
	goto_if_set FLAG_ASHEN_FINALE_DONE, Lanternrow_Press_EventScript_EditorSoldOut
	setvar VAR_0x8004, 0
	call_if_set FLAG_ASHEN_REACH_CALLOWAY_BEATEN, Lanternrow_Press_EventScript_EditorCount
	call_if_set FLAG_ASHEN_MIRE_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorCount
	call_if_set FLAG_ASHEN_CINDER_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorCount
	call_if_set FLAG_ASHEN_RELAY_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorCount
	call_if_set FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Lanternrow_Press_EventScript_EditorCount
	call_if_set FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorCount
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox Lanternrow_Press_Text_EditorCount, MSGBOX_DEFAULT
	goto_if_unset FLAG_ASHEN_REACH_CALLOWAY_BEATEN, Lanternrow_Press_EventScript_EditorHint0
	goto_if_unset FLAG_ASHEN_MIRE_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorHint1
	goto_if_unset FLAG_ASHEN_CINDER_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorHint2
	goto_if_unset FLAG_ASHEN_RELAY_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorHint3
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Lanternrow_Press_EventScript_EditorHint4
	goto_if_unset FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, Lanternrow_Press_EventScript_EditorHint5
	release
	end

Lanternrow_Press_EventScript_EditorHint0::
	msgbox Lanternrow_Press_Text_EditorHint0, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorHint1::
	msgbox Lanternrow_Press_Text_EditorHint1, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorHint2::
	msgbox Lanternrow_Press_Text_EditorHint2, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorHint3::
	msgbox Lanternrow_Press_Text_EditorHint3, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorHint4::
	msgbox Lanternrow_Press_Text_EditorHint4, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorHint5::
	msgbox Lanternrow_Press_Text_EditorHint5, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_EditorCount::
	addvar VAR_0x8004, 1
	return

Lanternrow_Press_EventScript_EditorSoldOut::
	msgbox Lanternrow_Press_Text_EditorSoldOut, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_Text_FinaleWren1:
	.string "WREN: There you are! Sit down,\n"
	.string "CHAMPION. Everybody's here, and\l"
	.string "the press is warm.$"

Lanternrow_Press_Text_FinaleEvidence:
	.string "WREN: Look at it all. CALLOWAY's\n"
	.string "confession. HALCYON's outfall log\l"
	.string "from the swamp. The demolition\l"
	.string "order for OLD CINDERHALL.\p"
	.string "HALCYON NET's drives. The siren\n"
	.string "on the MERIDIAN that never\l"
	.string "sounded. And THANE's launch,\l"
	.string "fuelled at 02:40.$"

Lanternrow_Press_Text_FinaleIlse:
	.string "ILSE: Every piece says the same\n"
	.string "thing. He knew. He planned it,\l"
	.string "and he planned to leave before it\l"
	.string "went.$"

Lanternrow_Press_Text_FinaleCorinBurn:
	.string "CORIN: The COVENANT will say the\n"
	.string "fire was right. Maybe it was. But\l"
	.string "now everybody knows why it had to\l"
	.string "burn.$"

Lanternrow_Press_Text_FinaleMaraBurn:
	.string "MARA: My father's name goes on\n"
	.string "the memorial stone, under the\l"
	.string "412. So nobody forgets who put\l"
	.string "them there.$"

Lanternrow_Press_Text_FinaleCorinSeal:
	.string "CORIN: The CORE's sealed, and now\n"
	.string "the truth's out too. Feels like I\l"
	.string "can finally breathe.$"

Lanternrow_Press_Text_FinaleMaraSeal:
	.string "MARA: My father will answer for\n"
	.string "every line of it. In court, in\l"
	.string "daylight. I'll be there.$"

Lanternrow_Press_Text_FinaleEditor:
	.string "EDITOR: Stop the press! Pull the\n"
	.string "front page. Here's tomorrow's!$"

Lanternrow_Press_Text_FinaleHeadlineBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE LANTERN PRESS: CINDERHALL\n"
	.string "REMEMBERS. THE DIRECTOR KNEW.$"

Lanternrow_Press_Text_FinaleHeadlineSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE LANTERN PRESS: THE WHOLE\n"
	.string "TRUTH. HALCYON PLANNED IT, AND\l"
	.string "PLANNED TO RUN.$"

Lanternrow_Press_Text_FinaleName:
	.string "WREN: Read the first line.\n"
	.string "Engineer {STR_VAR_1}. Cleared.\l"
	.string "Tried to vent the CORE, locked\l"
	.string "out by the DIRECTOR'S KEY.\p"
	.string "In print, where everybody can\n"
	.string "read it. Eight years late, but\l"
	.string "it's there.$"

Lanternrow_Press_Text_FinaleGift:
	.string "WREN: The LANTERN PRESS wants you\n"
	.string "to have this. You found every\l"
	.string "story. You might as well find the\l"
	.string "rare ones too.$"

Lanternrow_Press_Text_FinaleCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The last edition went out at\n"
	.string "dawn. By noon, every town from\l"
	.string "SALTGATE to the SPIRE had read\l"
	.string "it.\p"
	.string "ASHEN REQUIEM. Thank you for\n"
	.string "playing.$"

Lanternrow_Press_Text_AfterWren:
	.string "WREN: First print run sold out by\n"
	.string "lunch. Second one too. The\l"
	.string "BRINEWORKS kids are selling them\l"
	.string "door to door.$"

Lanternrow_Press_Text_AfterIlse:
	.string "ILSE: I signed my name to a lie\n"
	.string "once. This time it's under the\l"
	.string "truth. That helps more than I\l"
	.string "thought.$"

Lanternrow_Press_Text_AfterCorin:
	.string "CORIN: Hey, battle me again\n"
	.string "sometime? Just for fun. That's\l"
	.string "allowed now, right?$"

Lanternrow_Press_Text_AfterMara:
	.string "MARA: I keep a copy on the roof\n"
	.string "garden. It's the only thing my\l"
	.string "father ever built that I'm proud\l"
	.string "of.$"

Lanternrow_Press_Text_EditorCount:
	.string "EDITOR: After the REQUIEM, one\n"
	.string "story's not enough. We have\l"
	.string "{STR_VAR_1} of the six we need for\l"
	.string "the last edition.$"

Lanternrow_Press_Text_EditorSoldOut:
	.string "EDITOR: The last edition sold out\n"
	.string "twice. We're printing a third.\l"
	.string "Thank you, CHAMPION.$"

Lanternrow_Press_Text_EditorHint0:
	.string "EDITOR: CALLOWAY was seen running\n"
	.string "north of the BRINEWORKS.$"

Lanternrow_Press_Text_EditorHint1:
	.string "EDITOR: Something's wrong with\n"
	.string "the swamp behind GARDENSHADE's\l"
	.string "old tunnel.$"

Lanternrow_Press_Text_EditorHint2:
	.string "EDITOR: The old town above the\n"
	.string "SPIRE has visitors again.$"

Lanternrow_Press_Text_EditorHint3:
	.string "EDITOR: The STATIC says HALCYON\n"
	.string "NET is still running under the\l"
	.string "SPIRE's harbor.$"

Lanternrow_Press_Text_EditorHint4:
	.string "EDITOR: AUREL was taken up the\n"
	.string "old siren mast behind the MUSEUM.$"

Lanternrow_Press_Text_EditorHint5:
	.string "EDITOR: A cave in the sea cliff\n"
	.string "east of the SPIRE. HALCYON fenced\l"
	.string "it off.$"

@ <<< finale

@ >>> static (tools/ashen/gen_static.py)
Lanternrow_Press_EventScript_Static::
	lock
	faceplayer
	call EventScript_AshenStaticScrub
	msgbox Lanternrow_Press_Text_Static, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_Text_Static:
	.string "STATIC OPERATOR: So you found us.\n"
	.string "The STATIC is the LANTERN PRESS's\l"
	.string "quiet half.\p"
	.string "The editors print what HALCYON\n"
	.string "did. We take what HALCYON built\l"
	.string "and hand it back to the city.\p"
	.string "Every password is one of their\n"
	.string "back doors, left open. Some come\l"
	.string "in packs: EASYMODE, HARDMODE,\l"
	.string "QOL, CASSPACK.\p"
	.string "WONDER TRADE runs on their\n"
	.string "network too. Type MONO and a\l"
	.string "type, like MONOFIRE, and it only\l"
	.string "sends you that type.\p"
	.string "Our founder signed every leak\n"
	.string "with one name. When HALCYON\l"
	.string "falls, ask the STATIC in the\l"
	.string "SPIRE district.$"

@ <<< static

@ >>> raffle (tools/ashen/gen_strays.py)
Lanternrow_Press_EventScript_Raffle::
	lock
	faceplayer
	dotimebasedevents
	goto_if_ne VAR_POKELOT_PRIZE_ITEM, ITEM_NONE, Lanternrow_Press_EventScript_RaffleHeld
	goto_if_set FLAG_DAILY_PICKED_LOTO_TICKET, Lanternrow_Press_EventScript_RaffleTomorrow
	msgbox Lanternrow_Press_Text_RaffleIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Lanternrow_Press_EventScript_RaffleNo
	setflag FLAG_DAILY_PICKED_LOTO_TICKET
	special RetrieveLotteryNumber
	copyvar VAR_0x8008, VAR_RESULT
	special BufferLottoTicketNumber
	msgbox Lanternrow_Press_Text_RaffleNumber, MSGBOX_DEFAULT
	playse SE_PC_ON
	waitse
	delay 30
	playse SE_SELECT
	delay 20
	playse SE_SELECT
	delay 40
	copyvar VAR_RESULT, VAR_0x8008
	special PickLotteryCornerTicket
	goto_if_eq VAR_0x8004, 0, Lanternrow_Press_EventScript_RaffleNoMatch
	incrementgamestat GAME_STAT_WON_POKEMON_LOTTERY
	call_if_eq VAR_0x8006, 0, Lanternrow_Press_EventScript_RaffleParty
	call_if_eq VAR_0x8006, 1, Lanternrow_Press_EventScript_RafflePC
	bufferitemname STR_VAR_1, VAR_0x8005
	call_if_eq VAR_0x8004, 1, Lanternrow_Press_EventScript_RaffleDigits1
	call_if_eq VAR_0x8004, 2, Lanternrow_Press_EventScript_RaffleDigits2
	call_if_eq VAR_0x8004, 3, Lanternrow_Press_EventScript_RaffleDigits3
	call_if_eq VAR_0x8004, 4, Lanternrow_Press_EventScript_RaffleDigits4
	giveitem VAR_0x8005
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Press_EventScript_RaffleNoRoom
	msgbox Lanternrow_Press_Text_RaffleBye, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_RaffleParty::
	msgbox Lanternrow_Press_Text_RaffleParty, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_RafflePC::
	msgbox Lanternrow_Press_Text_RafflePC, MSGBOX_DEFAULT
	return

Lanternrow_Press_EventScript_RaffleDigits1::
	msgbox Lanternrow_Press_Text_RaffleDigits1, MSGBOX_DEFAULT
	return

Lanternrow_Press_Text_RaffleDigits1:
	.string "TILLY: Two digits match! That\n"
	.string "wins the fourth prize: one\l"
	.string "{STR_VAR_1}!$"

Lanternrow_Press_EventScript_RaffleDigits2::
	msgbox Lanternrow_Press_Text_RaffleDigits2, MSGBOX_DEFAULT
	return

Lanternrow_Press_Text_RaffleDigits2:
	.string "TILLY: Three digits match! That\n"
	.string "wins the third prize: one\l"
	.string "{STR_VAR_1}!$"

Lanternrow_Press_EventScript_RaffleDigits3::
	msgbox Lanternrow_Press_Text_RaffleDigits3, MSGBOX_DEFAULT
	return

Lanternrow_Press_Text_RaffleDigits3:
	.string "TILLY: Four digits match! That\n"
	.string "wins the second prize: one\l"
	.string "{STR_VAR_1}!$"

Lanternrow_Press_EventScript_RaffleDigits4::
	msgbox Lanternrow_Press_Text_RaffleDigits4, MSGBOX_DEFAULT
	return

Lanternrow_Press_Text_RaffleDigits4:
	.string "TILLY: All five digits match!\n"
	.string "That wins the first prize: one\l"
	.string "{STR_VAR_1}!$"

Lanternrow_Press_EventScript_RaffleNoMatch::
	msgbox Lanternrow_Press_Text_RaffleNoMatch, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_RaffleNoRoom::
	copyvar VAR_POKELOT_PRIZE_PLACE, VAR_0x8004
	copyvar VAR_POKELOT_PRIZE_ITEM, VAR_0x8005
	msgbox Lanternrow_Press_Text_RaffleNoRoom, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_RaffleHeld::
	msgbox Lanternrow_Press_Text_RaffleHeld, MSGBOX_DEFAULT
	giveitem VAR_POKELOT_PRIZE_ITEM
	goto_if_eq VAR_RESULT, FALSE, Lanternrow_Press_EventScript_RaffleStillNoRoom
	setvar VAR_POKELOT_PRIZE_ITEM, ITEM_NONE
	setvar VAR_POKELOT_PRIZE_PLACE, 0
	release
	end

Lanternrow_Press_EventScript_RaffleStillNoRoom::
	msgbox Lanternrow_Press_Text_RaffleNoRoom, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_RaffleTomorrow::
	msgbox Lanternrow_Press_Text_RaffleTomorrow, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_EventScript_RaffleNo::
	msgbox Lanternrow_Press_Text_RaffleNo, MSGBOX_DEFAULT
	release
	end

Lanternrow_Press_Text_RaffleIntro:
	.string "TILLY: Every edition of the PRESS\n"
	.string "prints a raffle number at the\l"
	.string "bottom of page four. Folk check\l"
	.string "it against the ID No. on their\l"
	.string "POKeMON.\p"
	.string "Match the last digits of any\n"
	.string "POKeMON you own, in your party or\l"
	.string "in a PC box, and you win. Shall I\l"
	.string "draw today's number?$"

Lanternrow_Press_Text_RaffleNumber:
	.string "TILLY: Today's number is\n"
	.string "{STR_VAR_1}. Let me check it\l"
	.string "against the ledger of your\l"
	.string "POKeMON...$"

Lanternrow_Press_Text_RaffleParty:
	.string "TILLY: Your {STR_VAR_1}'s ID No.\n"
	.string "matches!$"

Lanternrow_Press_Text_RafflePC:
	.string "TILLY: The ID No. of your\n"
	.string "{STR_VAR_1}, in a PC box,\l"
	.string "matches!$"

Lanternrow_Press_Text_RaffleNoMatch:
	.string "TILLY: No luck, I'm afraid. Not\n"
	.string "even two digits. There's always\l"
	.string "tomorrow's edition.$"

Lanternrow_Press_Text_RaffleBye:
	.string "TILLY: Congratulations! The PRESS\n"
	.string "will print your name on page four\l"
	.string "tomorrow.$"

Lanternrow_Press_Text_RaffleNoRoom:
	.string "TILLY: Your BAG is full! I'll\n"
	.string "keep the prize behind the counter\l"
	.string "for you. Come back with some\l"
	.string "room.$"

Lanternrow_Press_Text_RaffleHeld:
	.string "TILLY: Here's the prize I kept\n"
	.string "for you!$"

Lanternrow_Press_Text_RaffleTomorrow:
	.string "TILLY: Today's number's been\n"
	.string "drawn. New edition, new number:\l"
	.string "come back tomorrow.$"

Lanternrow_Press_Text_RaffleNo:
	.string "TILLY: Fair enough. The number's\n"
	.string "on page four if you change your\l"
	.string "mind.$"

@ <<< raffle
