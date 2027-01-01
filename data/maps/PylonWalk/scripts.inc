@ Ashen Requiem: Pylon Walk (Route 102 layout). The service road under the dead monorail, from the Old Quarter's
@ east gate up to the Skyway. Halcyon sentries and bird keepers.

PylonWalk_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, PylonWalk_OnTransitionStray
	.byte 0

PylonWalk_EventScript_Phil::
	trainerbattle_single TRAINER_PYLON_PHIL, PylonWalk_Text_PhilIntro, PylonWalk_Text_PhilDefeat
	msgbox PylonWalk_Text_PhilPost, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_Doran::
	trainerbattle_single TRAINER_PYLON_DORAN, PylonWalk_Text_DoranIntro, PylonWalk_Text_DoranDefeat
	msgbox PylonWalk_Text_DoranPost, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_Jenna::
	trainerbattle_single TRAINER_PYLON_JENNA, PylonWalk_Text_JennaIntro, PylonWalk_Text_JennaDefeat
	msgbox PylonWalk_Text_JennaPost, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_Maris::
	trainerbattle_single TRAINER_PYLON_MARIS, PylonWalk_Text_MarisIntro, PylonWalk_Text_MarisDefeat
	msgbox PylonWalk_Text_MarisPost, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, PylonWalk_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, PylonWalk_EventScript_Kid_Seal2  @ requiem2
	msgbox PylonWalk_Text_Kid, MSGBOX_NPC
	end

PylonWalk_EventScript_Scavenger::
	goto_if_set FLAG_REQUIEM_BURN, PylonWalk_EventScript_Scavenger_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, PylonWalk_EventScript_Scavenger_Seal  @ requiem
	msgbox PylonWalk_Text_Scavenger, MSGBOX_NPC
	end

PylonWalk_EventScript_WestSign::
	msgbox PylonWalk_Text_WestSign, MSGBOX_SIGN
	end

PylonWalk_EventScript_EastSign::
	msgbox PylonWalk_Text_EastSign, MSGBOX_SIGN
	end

PylonWalk_Text_PhilIntro:
	.string "My birds nest on the dead pylons.\n"
	.string "Nobody else is mad enough to go\l"
	.string "near them.$"

PylonWalk_Text_PhilDefeat:
	.string "Grounded! Ha!$"

PylonWalk_Text_PhilPost:
	.string "The monorail used to run right\n"
	.string "over my head. Now it's just wind\l"
	.string "and my birds.$"

PylonWalk_Text_DoranIntro:
	.string "HALCYON property past this point.\n"
	.string "Turn around, kid.$"

PylonWalk_Text_DoranDefeat:
	.string "...Fine. They said you'd be\n"
	.string "stubborn.$"

PylonWalk_Text_DoranPost:
	.string "Somebody up top wants to talk to\n"
	.string "you. I'm just the fence.$"

PylonWalk_Text_JennaIntro:
	.string "I count the flocks for the\n"
	.string "RANGERS. They're coming back to\l"
	.string "the burn zone! You're scaring\l"
	.string "them!$"

PylonWalk_Text_JennaDefeat:
	.string "Okay, okay! You win! Shh!$"

PylonWalk_Text_JennaPost:
	.string "The flocks came back after the\n"
	.string "trains stopped. Funny, isn't it?\p"
	.string "The city died and the sky got\n"
	.string "busier.$"

PylonWalk_Text_MarisIntro:
	.string "You're the engineer's kid.\n"
	.string "Your face is on our briefing.$"

PylonWalk_Text_MarisDefeat:
	.string "That's going in my report.$"

PylonWalk_Text_MarisPost:
	.string "Go on up to the SKYWAY. Someone\n"
	.string "important is expecting you.\p"
	.string "I'd be nervous, if I were you.$"

PylonWalk_Text_Kid:
	.string "Look up! See the rail? Grandpa\n"
	.string "says trains used to fly on it.\p"
	.string "Now it just hums when the wind\n"
	.string "blows.$"

PylonWalk_Text_Scavenger:
	.string "Copper wire off the pylons sells\n"
	.string "well in the BRINEWORKS.\p"
	.string "HALCYON shoots at you if they see\n"
	.string "you, though. So don't tell 'em.$"

PylonWalk_Text_WestSign:
	.string "PYLON WALK\n"
	.string "{LEFT_ARROW} OLD QUARTER$"

PylonWalk_Text_EastSign:
	.string "PYLON WALK\n"
	.string "{RIGHT_ARROW} SKYWAY STATION$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

PylonWalk_EventScript_Scavenger_Burn::
	msgbox PylonWalk_Text_ScavengerBurn, MSGBOX_NPC
	end

PylonWalk_EventScript_Scavenger_Seal::
	msgbox PylonWalk_Text_ScavengerSeal, MSGBOX_NPC
	end

PylonWalk_Text_ScavengerBurn:
	.string "SCAVENGER: Copper's worthless\n"
	.string "now. The Covenant only wants\l"
	.string "stone. Go figure.$"

PylonWalk_Text_ScavengerSeal:
	.string "SCAVENGER: The city pays for\n"
	.string "salvage now. Legit work! My mom's\l"
	.string "proud.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
PylonWalk_EventScript_Static::
	msgbox PylonWalk_Text_Static, MSGBOX_NPC
	end

PylonWalk_Text_Static:
	.string "Fine tuning, from the STATIC.\n"
	.string "NOEXP stops your POKéMON gaining\l"
	.string "Exp. STOPGAINS stops their EVs.\p"
	.string "OPP0IV and OPP0EV weaken\n"
	.string "trainers. HIGHSTANDARD gives them\l"
	.string "31 IVs. FLATEVS gives them 85\l"
	.string "EVs.\p"
	.string "Type any of them again to turn it\n"
	.string "off.$"

@ <<< static


@ >>> strays (tools/ashen/gen_strays.py)
PylonWalk_OnTransitionStray::
	call PylonWalk_EventScript_FactionsTransition
	call PylonWalk_OnTransitionRecipe
	call PylonWalk_OnTransitionRoamer
	setvar VAR_0x8004, 4
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, PylonWalk_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
PylonWalk_OnTransitionStrayEnd::
	return

PylonWalk_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_PIKACHU, CRY_MODE_NORMAL
	msgbox PylonWalk_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox PylonWalk_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, PylonWalk_EventScript_StrayNoTags
	msgbox PylonWalk_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_PYLON_WALK
	msgbox PylonWalk_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

PylonWalk_EventScript_StrayNoTags::
	msgbox PylonWalk_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

PylonWalk_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PIKACHU gnawing on a loose\n"
	.string "cable end. Sparks. It looks\l"
	.string "pleased with itself.$"

PylonWalk_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“VOLT. Do NOT let him chew\l"
	.string "cables. The DRAYTON family, Pylon\l"
	.string "Cottages.”$"

PylonWalk_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

PylonWalk_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}VOLT sniffs the tag, looks at\n"
	.string "you, and sets off down the road\l"
	.string "toward SALTGATE.$"

PylonWalk_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
PylonWalk_EventScript_Tf2Lineworker::
	goto_if_set FLAG_REQUIEM_BURN, PylonWalk_EventScript_Tf2LineworkerBurn
	goto_if_set FLAG_REQUIEM_SEAL, PylonWalk_EventScript_Tf2LineworkerSeal
	msgbox PylonWalk_Text_Tf2Lineworker, MSGBOX_NPC
	end

PylonWalk_EventScript_Tf2LineworkerBurn::
	msgbox PylonWalk_Text_Tf2LineworkerBurn, MSGBOX_NPC
	end

PylonWalk_EventScript_Tf2LineworkerSeal::
	msgbox PylonWalk_Text_Tf2LineworkerSeal, MSGBOX_NPC
	end

PylonWalk_Text_Tf2Lineworker:
	.string "LINEWORKER: These pylons still\n"
	.string "carry power. To the SPIRE. Only\l"
	.string "to the SPIRE.\p"
	.string "The towns they cross get none of\n"
	.string "it. We string it right over their\l"
	.string "roofs.$"

PylonWalk_Text_Tf2LineworkerBurn:
	.string "LINEWORKER: The SPIRE's dark half\n"
	.string "the night now. The COVENANT cut a\l"
	.string "line. I didn't see who. Honest.$"

PylonWalk_Text_Tf2LineworkerSeal:
	.string "LINEWORKER: We're running taps\n"
	.string "down to the towns. First house\l"
	.string "lit up last week. Whole street\l"
	.string "came out to look.$"

PylonWalk_EventScript_Tf2KiteGirl::
	goto_if_set FLAG_REQUIEM_BURN, PylonWalk_EventScript_Tf2KiteGirlBurn
	goto_if_set FLAG_REQUIEM_SEAL, PylonWalk_EventScript_Tf2KiteGirlSeal
	msgbox PylonWalk_Text_Tf2KiteGirl, MSGBOX_NPC
	end

PylonWalk_EventScript_Tf2KiteGirlBurn::
	msgbox PylonWalk_Text_Tf2KiteGirlBurn, MSGBOX_NPC
	end

PylonWalk_EventScript_Tf2KiteGirlSeal::
	msgbox PylonWalk_Text_Tf2KiteGirlSeal, MSGBOX_NPC
	end

PylonWalk_Text_Tf2KiteGirl:
	.string "GIRL: I fly my kite between the\n"
	.string "pylons. Mom says not to, because\l"
	.string "of the wires.\p"
	.string "But up there the wind's clean.\n"
	.string "You can feel it on the string.$"

PylonWalk_Text_Tf2KiteGirlBurn:
	.string "GIRL: The wind smells like a\n"
	.string "campfire every day now. My kite's\l"
	.string "gone grey.$"

PylonWalk_Text_Tf2KiteGirlSeal:
	.string "GIRL: I made a new kite! It's\n"
	.string "blue. Like the sky is now. Did\l"
	.string "you know the sky is blue?$"

@ <<< townsfolk2

@ >>> stakes (tools/ashen/gen_strays.py)
PylonWalk_EventScript_Stake5::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, PylonWalk_EventScript_Stake5Idle
	goto_if_lt VAR_RESULT, 5, PylonWalk_EventScript_Stake5Early
	goto_if_gt VAR_RESULT, 5, PylonWalk_EventScript_Stake5Done
	playse SE_RG_CARD_FLIP
	msgbox PylonWalk_Text_Stake5Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 6
	special AshenStakeSet
	releaseall
	end

PylonWalk_EventScript_Stake5Idle::
	msgbox PylonWalk_Text_Stake5Idle, MSGBOX_DEFAULT
	releaseall
	end

PylonWalk_EventScript_Stake5Early::
	msgbox PylonWalk_Text_Stake5Early, MSGBOX_DEFAULT
	releaseall
	end

PylonWalk_EventScript_Stake5Done::
	msgbox PylonWalk_Text_Stake5Done, MSGBOX_DEFAULT
	releaseall
	end

PylonWalk_Text_Stake5Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 5. 2.2 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “Beside the\n"
	.string "pond on SPIRE ROAD where pilgrims\l"
	.string "stop to wash.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

PylonWalk_Text_Stake5Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

PylonWalk_Text_Stake5Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

PylonWalk_Text_Stake5Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 5. 2.2 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> bounty
PylonWalk_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, PylonWalk_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, PylonWalk_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_MERRIT, PylonWalk_Text_BountyIntro, PylonWalk_Text_BountyDefeat
	msgbox PylonWalk_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_6, PylonWalk_EventScript_BountyTomorrow
	msgbox PylonWalk_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PylonWalk_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_MERRIT
	trainerbattle_single TRAINER_BOUNTY_MERRIT, PylonWalk_Text_BountyRehiredIntro, PylonWalk_Text_BountyRehiredDefeat, PylonWalk_EventScript_BountyRehiredWon
	release
	end

PylonWalk_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_6
	msgbox PylonWalk_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

PylonWalk_EventScript_BountyNotToday::
	msgbox PylonWalk_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

PylonWalk_EventScript_BountyTomorrow::
	msgbox PylonWalk_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

PylonWalk_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

PylonWalk_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

PylonWalk_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

PylonWalk_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

PylonWalk_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

PylonWalk_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

PylonWalk_EventScript_BountyEarly::
	msgbox PylonWalk_Text_BountyEarly, MSGBOX_NPC
	end

PylonWalk_Text_BountyIntro:
	.string "These pylons still carry the\n"
	.string "Core's old line. I'm here to cut\l"
	.string "the record of where it ran.\p"
	.string "No line, no lawsuit. Simple.$"

PylonWalk_Text_BountyDefeat:
	.string "Short circuit.$"

PylonWalk_Text_BountyAfter:
	.string "The record stays. I'll send a\n"
	.string "copy to the PRESS myself.$"

PylonWalk_Text_BountyEarly:
	.string "Line inspection. Stay off the\n"
	.string "wires.$"

@ <<< bounty

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

PylonWalk_EventScript_Kid_Burn2::
	msgbox PylonWalk_Text_KidBurn2, MSGBOX_NPC
	end

PylonWalk_EventScript_Kid_Seal2::
	msgbox PylonWalk_Text_KidSeal2, MSGBOX_NPC
	end

PylonWalk_Text_KidBurn2:
	.string "The rail doesn't hum anymore.\n"
	.string "Grandpa says the wires came down\l"
	.string "in the burn. I miss the humming.$"

PylonWalk_Text_KidSeal2:
	.string "The rail hums all day now!\n"
	.string "They're running power back to the\l"
	.string "SKYWAY. Grandpa says trains next!$"

@ <<< requiem towns 2


@ >>> roamer (tools/ashen/gen_strays.py)
PylonWalk_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, PylonWalk_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
PylonWalk_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> grotto (tools/ashen/gen_grottos.py)
PylonWalk_EventScript_GrottoGap::
	lockall
	msgbox PylonWalk_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox PylonWalk_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PylonWalk_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 26
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_PYLON_WALK, 7, 11
	waitstate
PylonWalk_EventScript_GrottoGapEnd::
	releaseall
	end

PylonWalk_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A loose wire runs down into the\n"
	.string "roots of this tree and disappears\l"
	.string "through a gap. The air hums.$"

PylonWalk_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> recipes (tools/ashen/gen_strays.py)
PylonWalk_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, PylonWalk_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
PylonWalk_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

PylonWalk_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 13
	special AshenBitSet
	removeobject LOCALID_RECIPE_PYLON_WALK
	setflag FLAG_TEMP_15
	msgbox PylonWalk_Text_Recipe, MSGBOX_DEFAULT
	release
	end

PylonWalk_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “HEARTH BREAD,” in a\l"
	.string "careful hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “Bake it slow. Wild\n"
	.string "things come out of the woods for\l"
	.string "the smell, the odd ones too.” It\l"
	.string "is signed “MUM - THE LANTERN.”$"

@ <<< recipes

@ >>> factions
PylonWalk_EventScript_FactionsTransition::
	call PylonWalk_EventScript_PatrolTransition
	return

PylonWalk_EventScript_PatrolTransition::
	setvar VAR_0x8004, 2
	special AshenPatrolOut
	goto_if_eq VAR_RESULT, FALSE, PylonWalk_EventScript_PatrolHide
	clearflag FLAG_TEMP_11
	cleartrainerflag TRAINER_PATROL_PYLON
	return
PylonWalk_EventScript_PatrolHide::
	setflag FLAG_TEMP_11
	return

PylonWalk_EventScript_Patrol::
	trainerbattle_single TRAINER_PATROL_PYLON, PylonWalk_Text_PatrolIntro, PylonWalk_Text_PatrolDefeat, PylonWalk_EventScript_PatrolWon
	msgbox PylonWalk_Text_PatrolAfter, MSGBOX_AUTOCLOSE
	end

PylonWalk_EventScript_PatrolWon::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 11
	special AshenBitTest
	call_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_PatrolDrop
	setvar VAR_0x8004, 2
	special AshenPatrolBeaten
	msgbox PylonWalk_Text_PatrolAfter, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_PATROL_PYLON_WALK
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	releaseall
	end

PylonWalk_Text_PatrolIntro:
	.string "HALCYON QUARANTINE PATROL. The\n"
	.string "SPIRE wants a word with you. I'm\l"
	.string "the word.$"

PylonWalk_Text_PatrolDefeat:
	.string "The SPIRE won't like this.$"

PylonWalk_Text_PatrolAfter:
	.string "I'll tell them the pylons were\n"
	.string "quiet today.$"

@ <<< factions
