@ Ashen Requiem: Old Highway (Route 113 layout). Ash-buried road from the Glassfields west to Lanternrow.

OldHighway_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldHighway_OnTransitionPhoto
	.byte 0

@ ---------------- trainers ----------------
OldHighway_EventScript_Wyatt::
	trainerbattle_single TRAINER_HIGHWAY_WYATT, OldHighway_Text_WyattIntro, OldHighway_Text_WyattDefeat
	msgbox OldHighway_Text_WyattPost, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_Lung::
	trainerbattle_single TRAINER_HIGHWAY_LUNG, OldHighway_Text_LungIntro, OldHighway_Text_LungDefeat
	msgbox OldHighway_Text_LungPost, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_Jaylen::
	trainerbattle_single TRAINER_HIGHWAY_JAYLEN, OldHighway_Text_JaylenIntro, OldHighway_Text_JaylenDefeat
	msgbox OldHighway_Text_JaylenPost, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_Dillon::
	trainerbattle_single TRAINER_HIGHWAY_DILLON, OldHighway_Text_DillonIntro, OldHighway_Text_DillonDefeat
	msgbox OldHighway_Text_DillonPost, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_Sophie::
	trainerbattle_single TRAINER_HIGHWAY_SOPHIE, OldHighway_Text_SophieIntro, OldHighway_Text_SophieDefeat
	msgbox OldHighway_Text_SophiePost, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_Coby::
	trainerbattle_single TRAINER_HIGHWAY_COBY, OldHighway_Text_CobyIntro, OldHighway_Text_CobyDefeat
	msgbox OldHighway_Text_CobyPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people / signs ----------------
OldHighway_EventScript_Drifter::
	goto_if_set FLAG_REQUIEM_BURN, OldHighway_EventScript_Drifter_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldHighway_EventScript_Drifter_Seal  @ requiem
	msgbox OldHighway_Text_Drifter, MSGBOX_NPC
	end

OldHighway_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, OldHighway_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, OldHighway_EventScript_Kid_Seal2  @ requiem2
	msgbox OldHighway_Text_Kid, MSGBOX_NPC
	end

OldHighway_EventScript_EastSign::
	msgbox OldHighway_Text_EastSign, MSGBOX_SIGN
	end

OldHighway_EventScript_WestSign::
	msgbox OldHighway_Text_WestSign, MSGBOX_SIGN
	end

OldHighway_EventScript_AshTip::
	msgbox OldHighway_Text_AshTip, MSGBOX_SIGN
	end

OldHighway_EventScript_WorkshopSign::
	msgbox OldHighway_Text_WorkshopSign, MSGBOX_SIGN
	end

OldHighway_EventScript_WorkshopDoor::
	msgbox OldHighway_Text_WorkshopDoor, MSGBOX_SIGN
	end

@ ---------------- text ----------------
OldHighway_Text_WyattIntro:
	.string "I collect POKéMON that live on\n"
	.string "ash. Want to see my collection?$"

OldHighway_Text_WyattDefeat:
	.string "My collection... crumbled.$"

OldHighway_Text_WyattPost:
	.string "Steel POKéMON eat the slag out\n"
	.string "here. Tough as old girders.$"

OldHighway_Text_LungIntro:
	.string "I was hiding under the ash!\n"
	.string "Surprise!$"

OldHighway_Text_LungDefeat:
	.string "Dusted...$"

OldHighway_Text_LungPost:
	.string "Covenant robes are grey so they\n"
	.string "blend into the ash. I learned\l"
	.string "my hiding from them.$"

OldHighway_Text_JaylenIntro:
	.string "The highway's open again for the\n"
	.string "first time in eight years! First\l"
	.string "one through battles me!$"

OldHighway_Text_JaylenDefeat:
	.string "Wow, you drive the ash off fast.$"

OldHighway_Text_JaylenPost:
	.string "Before the CORE, cars drove this\n"
	.string "road all night. Now it's just\l"
	.string "us and the ash.$"

OldHighway_Text_DillonIntro:
	.string "Going to LANTERNROW? Pay the\n"
	.string "toll! The toll is a battle!$"

OldHighway_Text_DillonDefeat:
	.string "Toll paid, I guess.$"

OldHighway_Text_DillonPost:
	.string "LANTERNROW never sleeps. The\n"
	.string "lanterns keep the ash away, they\l"
	.string "say. They don't, really.$"

OldHighway_Text_SophieIntro:
	.string "I'm picking ash-berries for the\n"
	.string "market! Battle first!$"

OldHighway_Text_SophieDefeat:
	.string "Berries everywhere...$"

OldHighway_Text_SophiePost:
	.string "VESPER LANE told my fortune\n"
	.string "once. Everything came true.\p"
	.string "Even the parts I didn't want.$"

OldHighway_Text_CobyIntro:
	.string "I ride this highway every day.\n"
	.string "Ash in my teeth, wind in my face!$"

OldHighway_Text_CobyDefeat:
	.string "Flat tire!$"

OldHighway_Text_CobyPost:
	.string "COVENANT folks walk this road\n"
	.string "at night, carrying torches.\p"
	.string "They say the city should burn\n"
	.string "clean. Gives me chills.$"

OldHighway_Text_Drifter:
	.string "I used to run a glass workshop\n"
	.string "here. Ash glass, very pretty.\p"
	.string "Then the GLASSFIELDS happened.\n"
	.string "Nobody wanted glass after that.$"

OldHighway_Text_Kid:
	.string "If you dig in the ash you find\n"
	.string "stuff! Coins, keys, spoons...\p"
	.string "I found a HALCYON badge once.\n"
	.string "Mom made me throw it away.$"

OldHighway_Text_EastSign:
	.string "OLD HIGHWAY\n"
	.string "{RIGHT_ARROW} GLASSFIELDS$"

OldHighway_Text_WestSign:
	.string "OLD HIGHWAY\n"
	.string "{LEFT_ARROW} LANTERNROW$"

OldHighway_Text_AshTip:
	.string "Ash drifts fill tall grass.\n"
	.string "Watch for POKéMON hiding in it.$"

OldHighway_Text_WorkshopSign:
	.string "ASHGLASS WORKSHOP\n"
	.string "CLOSED$"

OldHighway_Text_WorkshopDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. Dusty glass\n"
	.string "flutes line the window.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

OldHighway_EventScript_Drifter_Burn::
	msgbox OldHighway_Text_DrifterBurn, MSGBOX_NPC
	end

OldHighway_EventScript_Drifter_Seal::
	msgbox OldHighway_Text_DrifterSeal, MSGBOX_NPC
	end

OldHighway_Text_DrifterBurn:
	.string "DRIFTER: Ash on the highway, ash\n"
	.string "in my boots. The Covenant calls\l"
	.string "it a blessing. They call a lot of\l"
	.string "things that.$"

OldHighway_Text_DrifterSeal:
	.string "DRIFTER: Cars on the old highway!\n"
	.string "Real cars, with people in them!$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
OldHighway_EventScript_Static::
	msgbox OldHighway_Text_Static, MSGBOX_NPC
	end

OldHighway_Text_Static:
	.string "HALCYON security trained new\n"
	.string "hires against LITEMODE: trainers\l"
	.string "with no IVs and no EVs at all.\p"
	.string "The veterans got FULLEVS. Every\n"
	.string "stat maxed.\p"
	.string "The STATIC leaked both. Pick your\n"
	.string "poison at any PC.$"

@ <<< static


@ >>> last post (tools/ashen/gen_letters.py)
OldHighway_EventScript_Gale::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_LETTERS_DONE, OldHighway_EventScript_GaleDone
	goto_if_set FLAG_ASHEN_LETTERS_STARTED, OldHighway_EventScript_GaleCount
	msgbox OldHighway_Text_GaleIntro, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_LETTERS_STARTED
	playfanfare MUS_OBTAIN_ITEM
	msgbox OldHighway_Text_GaleGot, MSGBOX_DEFAULT
	waitfanfare
	msgbox OldHighway_Text_GaleGo, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleCount::
	special AshenLetterCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldHighway_Text_GaleCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, OldHighway_EventScript_GaleHint0
	goto_if_eq VAR_0x8005, 1, OldHighway_EventScript_GaleHint1
	goto_if_eq VAR_0x8005, 2, OldHighway_EventScript_GaleHint2
	goto_if_eq VAR_0x8005, 3, OldHighway_EventScript_GaleHint3
	goto_if_eq VAR_0x8005, 4, OldHighway_EventScript_GaleHint4
	goto_if_eq VAR_0x8005, 5, OldHighway_EventScript_GaleHint5
	goto_if_eq VAR_0x8005, 6, OldHighway_EventScript_GaleHint6
	release
	end

OldHighway_EventScript_GaleHint0::
	msgbox OldHighway_Text_GaleHint0, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint1::
	msgbox OldHighway_Text_GaleHint1, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint2::
	msgbox OldHighway_Text_GaleHint2, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint3::
	msgbox OldHighway_Text_GaleHint3, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint4::
	msgbox OldHighway_Text_GaleHint4, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint5::
	msgbox OldHighway_Text_GaleHint5, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleHint6::
	msgbox OldHighway_Text_GaleHint6, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_GaleDone::
	msgbox OldHighway_Text_GaleDone, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_GaleIntro:
	.string "GALE: This is where my HAL went\n"
	.string "off the road. Last mail van out\l"
	.string "of CINDERHALL, the night of the\l"
	.string "ASHFALL.\p"
	.string "I come out here every year. This\n"
	.string "time I found his satchel, wedged\l"
	.string "under what's left of the seat.\p"
	.string "Eight letters, posted the evening\n"
	.string "before. Nobody ever got them.\p"
	.string "My knees won't take me to every\n"
	.string "town. Would you carry them? The\l"
	.string "names are on the envelopes.$"

OldHighway_Text_GaleGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You were handed HAL's mail\n"
	.string "satchel.$"

OldHighway_Text_GaleGo:
	.string "GALE: Seven of them go to people\n"
	.string "still in the burn zone. The\l"
	.string "eighth... read the address and\l"
	.string "you'll see.\p"
	.string "HAL always said a letter isn't\n"
	.string "finished until somebody reads it.$"

OldHighway_Text_GaleCount:
	.string "GALE: {STR_VAR_1} of the seven\n"
	.string "delivered.$"

OldHighway_Text_GaleHint0:
	.string "GALE: There's still one for\n"
	.string "LANTERNROW, to MRS. ODELL.$"

OldHighway_Text_GaleHint1:
	.string "GALE: There's still one for the\n"
	.string "BRINEWORKS docks, to MAE.$"

OldHighway_Text_GaleHint2:
	.string "GALE: There's still one for the\n"
	.string "OLD QUARTER, to BROTHER AMMON.$"

OldHighway_Text_GaleHint3:
	.string "GALE: There's still one for the\n"
	.string "SKYWAY, to SIGNALMAN PIKE.$"

OldHighway_Text_GaleHint4:
	.string "GALE: There's still one for the\n"
	.string "KILN, to SMITH TOVE.$"

OldHighway_Text_GaleHint5:
	.string "GALE: There's still one for\n"
	.string "GARDENSHADE, to OLD ROWAN.$"

OldHighway_Text_GaleHint6:
	.string "GALE: There's still one for\n"
	.string "RUSTLINE, to CONDUCTOR AMSEL.$"

OldHighway_Text_GaleDone:
	.string "GALE: All of them read, at last.\n"
	.string "Thank you. HAL's round is\l"
	.string "finished.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
OldHighway_OnTransitionPhoto::
	call OldHighway_EventScript_FactionsTransition
	call OldHighway_OnTransitionMegaStone
	call OldHighway_OnTransitionFlareRun
	call OldHighway_OnTransitionRecipe
	call OldHighway_OnTransitionGhost
	call OldHighway_OnTransitionRoamer
	call OldHighway_OnTransitionVigil
	setvar VAR_0x8004, 3
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, OldHighway_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
OldHighway_OnTransitionPhotoEnd::
	return

OldHighway_EventScript_Photo::
	lock
	msgbox OldHighway_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox OldHighway_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_OLD_HIGHWAY
	msgbox OldHighway_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

OldHighway_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Four lanes of Friday traffic\n"
	.string "heading north. A school bus with\l"
	.string "a banner: SUMMER CAMP!\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “THE\n"
	.string "NORTH ROAD, FRIDAY. INES, for the\l"
	.string "PRESS.”$"

OldHighway_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
OldHighway_EventScript_Tf2Hitcher::
	goto_if_set FLAG_REQUIEM_BURN, OldHighway_EventScript_Tf2HitcherBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldHighway_EventScript_Tf2HitcherSeal
	msgbox OldHighway_Text_Tf2Hitcher, MSGBOX_NPC
	end

OldHighway_EventScript_Tf2HitcherBurn::
	msgbox OldHighway_Text_Tf2HitcherBurn, MSGBOX_NPC
	end

OldHighway_EventScript_Tf2HitcherSeal::
	msgbox OldHighway_Text_Tf2HitcherSeal, MSGBOX_NPC
	end

OldHighway_Text_Tf2Hitcher:
	.string "HITCHER: Been waiting for a ride\n"
	.string "north since spring.\p"
	.string "Only trucks on this road are\n"
	.string "HALCYON's, and they don't stop\l"
	.string "for anybody.$"

OldHighway_Text_Tf2HitcherBurn:
	.string "HITCHER: The COVENANT convoys\n"
	.string "stop. They want you to walk the\l"
	.string "rest of the way, though. Penance.$"

OldHighway_Text_Tf2HitcherSeal:
	.string "HITCHER: Got a ride yesterday,\n"
	.string "first in a year. Nice fellow. I\l"
	.string "got out here to wait for another,\l"
	.string "just to feel it again.$"

OldHighway_EventScript_Tf2Signpainter::
	goto_if_set FLAG_REQUIEM_BURN, OldHighway_EventScript_Tf2SignpainterBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldHighway_EventScript_Tf2SignpainterSeal
	msgbox OldHighway_Text_Tf2Signpainter, MSGBOX_NPC
	end

OldHighway_EventScript_Tf2SignpainterBurn::
	msgbox OldHighway_Text_Tf2SignpainterBurn, MSGBOX_NPC
	end

OldHighway_EventScript_Tf2SignpainterSeal::
	msgbox OldHighway_Text_Tf2SignpainterSeal, MSGBOX_NPC
	end

OldHighway_Text_Tf2Signpainter:
	.string "SIGN PAINTER: I painted every\n"
	.string "road sign in CINDERHALL. Every\l"
	.string "one.\p"
	.string "Now they're all pointing at towns\n"
	.string "that aren't there. I keep meaning\l"
	.string "to paint them over.$"

OldHighway_Text_Tf2SignpainterBurn:
	.string "SIGN PAINTER: The COVENANT asked\n"
	.string "me to paint “NORTH” on\l"
	.string "everything. Just “NORTH”. I did\l"
	.string "it. It pays.$"

OldHighway_Text_Tf2SignpainterSeal:
	.string "SIGN PAINTER: New signs! Real\n"
	.string "names, real distances. My hands\l"
	.string "shook doing the first one.$"

@ <<< townsfolk2

@ >>> stakes (tools/ashen/gen_strays.py)
OldHighway_EventScript_Stake1::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, OldHighway_EventScript_Stake1Idle
	goto_if_lt VAR_RESULT, 1, OldHighway_EventScript_Stake1Early
	goto_if_gt VAR_RESULT, 1, OldHighway_EventScript_Stake1Done
	playse SE_RG_CARD_FLIP
	msgbox OldHighway_Text_Stake1Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenStakeSet
	releaseall
	end

OldHighway_EventScript_Stake1Idle::
	msgbox OldHighway_Text_Stake1Idle, MSGBOX_DEFAULT
	releaseall
	end

OldHighway_EventScript_Stake1Early::
	msgbox OldHighway_Text_Stake1Early, MSGBOX_DEFAULT
	releaseall
	end

OldHighway_EventScript_Stake1Done::
	msgbox OldHighway_Text_Stake1Done, MSGBOX_DEFAULT
	releaseall
	end

OldHighway_Text_Stake1Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 1. 4.1 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “Where the\n"
	.string "old pier pokes out into the\l"
	.string "FLOODGATE ROAD canal.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

OldHighway_Text_Stake1Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

OldHighway_Text_Stake1Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

OldHighway_Text_Stake1Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 1. 4.1 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> bounty
OldHighway_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, OldHighway_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, OldHighway_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_FENWICK, OldHighway_Text_BountyIntro, OldHighway_Text_BountyDefeat
	msgbox OldHighway_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_3, OldHighway_EventScript_BountyTomorrow
	msgbox OldHighway_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldHighway_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_FENWICK
	trainerbattle_single TRAINER_BOUNTY_FENWICK, OldHighway_Text_BountyRehiredIntro, OldHighway_Text_BountyRehiredDefeat, OldHighway_EventScript_BountyRehiredWon
	release
	end

OldHighway_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_3
	msgbox OldHighway_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

OldHighway_EventScript_BountyNotToday::
	msgbox OldHighway_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_BountyTomorrow::
	msgbox OldHighway_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

OldHighway_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

OldHighway_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

OldHighway_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

OldHighway_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

OldHighway_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

OldHighway_EventScript_BountyEarly::
	msgbox OldHighway_Text_BountyEarly, MSGBOX_NPC
	end

OldHighway_Text_BountyIntro:
	.string "These cars were people's homes\n"
	.string "for a year. Now they're “debris”.\l"
	.string "My signature makes it so.\p"
	.string "You want to argue with a\n"
	.string "signature?$"

OldHighway_Text_BountyDefeat:
	.string "My pen ran out.$"

OldHighway_Text_BountyAfter:
	.string "The wrecks stay. I'll write that\n"
	.string "they're too heavy to move.$"

OldHighway_Text_BountyEarly:
	.string "Debris survey. Don't touch the\n"
	.string "cars.$"

@ <<< bounty

@ >>> vigil (tools/ashen/gen_strays.py)
OldHighway_OnTransitionVigil::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 2
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, OldHighway_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
OldHighway_OnTransitionVigilEnd::
	return

OldHighway_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 2
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_EventScript_VigilLit
	msgbox OldHighway_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, OldHighway_EventScript_VigilNoCandle
	msgbox OldHighway_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldHighway_EventScript_VigilEnd
	setvar VAR_0x8004, 2
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_OLD_HIGHWAY
	addobject LOCALID_VIGIL_OLD_HIGHWAY
	playse SE_M_EMBER
	waitse
	msgbox OldHighway_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_VigilNoCandle::
	msgbox OldHighway_Text_VigilNoCandle, MSGBOX_DEFAULT
OldHighway_EventScript_VigilEnd::
	release
	end

OldHighway_EventScript_VigilLit::
	msgbox OldHighway_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the toll\l"
	.string "booth. The candle in it was never\l"
	.string "lit.$"

OldHighway_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

OldHighway_Text_VigilAsk:
	.string "Light a vigil candle here?$"

OldHighway_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The night attendant kept the\n"
	.string "barrier up and waved every car\l"
	.string "through without a ticket. Then\l"
	.string "the road burned.$"

OldHighway_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the toll booth.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

OldHighway_EventScript_Kid_Burn2::
	msgbox OldHighway_Text_KidBurn2, MSGBOX_NPC
	end

OldHighway_EventScript_Kid_Seal2::
	msgbox OldHighway_Text_KidSeal2, MSGBOX_NPC
	end

OldHighway_Text_KidBurn2:
	.string "I found another HALCYON badge in\n"
	.string "the ash! Mom let me throw it in\l"
	.string "the Covenant fire. It went POP.$"

OldHighway_Text_KidSeal2:
	.string "I found a coin with the old city\n"
	.string "on it! The PRESS lady said it's\l"
	.string "from before. I'm keeping it\l"
	.string "forever.$"

@ <<< requiem towns 2

@ >>> roamer (tools/ashen/gen_strays.py)
OldHighway_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, OldHighway_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
OldHighway_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> ghost (tools/ashen/gen_strays.py)
OldHighway_OnTransitionGhost::
	setflag FLAG_TEMP_17
	goto_if_lt VAR_ASHEN_STORY, 26, OldHighway_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldHighway_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_OnTransitionGhostEnd
	special AshenIsNightNow
	goto_if_eq VAR_RESULT, FALSE, OldHighway_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
OldHighway_OnTransitionGhostEnd::
	return

OldHighway_EventScript_Ghost::
	lock
	delay 20
	applymovement LOCALID_GHOST_OLD_HIGHWAY, Common_Movement_FacePlayer
	waitmovement 0
	msgbox OldHighway_Text_Ghost, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_OLD_HIGHWAY, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_OLD_HIGHWAY
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 4
	special AshenBitSet
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldHighway_Text_GhostGone, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_Ghost:
	.string "LIDA: I wrote my name, you know.\n"
	.string "On the wall, low down, where I\l"
	.string "could reach. In the chapel under\l"
	.string "the ossuary.\p"
	.string "Will you go and read it? Then\n"
	.string "someone will have.$"

OldHighway_Text_GhostGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She was there, and then she\n"
	.string "wasn't. Only the smell of lamp\l"
	.string "oil stays. ({STR_VAR_1} of 5)$"

@ <<< ghost

@ >>> grotto (tools/ashen/gen_grottos.py)
OldHighway_EventScript_GrottoGap::
	lockall
	msgbox OldHighway_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox OldHighway_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldHighway_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 42
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_OLD_HIGHWAY, 7, 11
	waitstate
OldHighway_EventScript_GrottoGapEnd::
	releaseall
	end

OldHighway_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Behind this tree there's a gap in\n"
	.string "the roots, and the smell of oil.\l"
	.string "Something inside is idling.$"

OldHighway_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> recipes (tools/ashen/gen_strays.py)
OldHighway_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
OldHighway_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

OldHighway_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 10
	special AshenBitSet
	removeobject LOCALID_RECIPE_OLD_HIGHWAY
	setflag FLAG_TEMP_15
	msgbox OldHighway_Text_Recipe, MSGBOX_DEFAULT
	release
	end

OldHighway_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “SEA SALT CRUST,” in a\l"
	.string "careful hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “Salt from the\n"
	.string "BRINEWORKS pans. Rub it in, then\l"
	.string "rest the dough an hour.” It is\l"
	.string "signed “MUM - THE LANTERN.”$"

@ <<< recipes

@ >>> flare run (tools/ashen/gen_strays.py)
OldHighway_OnTransitionFlareRun::
	special AshenBeaconSetGfx
	return

OldHighway_EventScript_FlareRunFlare1::
	lock
	setvar VAR_0x8004, 0
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, OldHighway_EventScript_FlareRunFlareIdle
	removeobject LOCALID_FLARE_1
	addobject LOCALID_FLARE_1
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, OldHighway_EventScript_FlareRunFlareAll
	release
	end

OldHighway_EventScript_FlareRunFlare2::
	lock
	setvar VAR_0x8004, 1
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, OldHighway_EventScript_FlareRunFlareIdle
	removeobject LOCALID_FLARE_2
	addobject LOCALID_FLARE_2
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, OldHighway_EventScript_FlareRunFlareAll
	release
	end

OldHighway_EventScript_FlareRunFlare3::
	lock
	setvar VAR_0x8004, 2
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, OldHighway_EventScript_FlareRunFlareIdle
	removeobject LOCALID_FLARE_3
	addobject LOCALID_FLARE_3
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, OldHighway_EventScript_FlareRunFlareAll
	release
	end

OldHighway_EventScript_FlareRunFlare4::
	lock
	setvar VAR_0x8004, 3
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, OldHighway_EventScript_FlareRunFlareIdle
	removeobject LOCALID_FLARE_4
	addobject LOCALID_FLARE_4
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, OldHighway_EventScript_FlareRunFlareAll
	release
	end

OldHighway_EventScript_FlareRunFlare5::
	lock
	setvar VAR_0x8004, 4
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, OldHighway_EventScript_FlareRunFlareIdle
	removeobject LOCALID_FLARE_5
	addobject LOCALID_FLARE_5
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, OldHighway_EventScript_FlareRunFlareAll
	release
	end

OldHighway_EventScript_FlareRunFlareAll::
	waitse
	msgbox OldHighway_Text_FlareRunAllLit, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunFlareIdle::
	special AshenBeaconStatus
	goto_if_eq VAR_RESULT, 1, OldHighway_EventScript_FlareRunFlareEnd
	msgbox OldHighway_Text_FlareRunFlare, MSGBOX_DEFAULT
OldHighway_EventScript_FlareRunFlareEnd::
	release
	end

OldHighway_EventScript_FlareRun::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 16, OldHighway_EventScript_FlareRunEarly
	special AshenBeaconStatus
	goto_if_eq VAR_RESULT, 1, OldHighway_EventScript_FlareRunRunning
	goto_if_eq VAR_RESULT, 2, OldHighway_EventScript_FlareRunCalledOff
	setvar VAR_0x8005, VAR_ASHEN_RUN
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_EventScript_FlareRunAsk
	msgbox OldHighway_Text_FlareRunIntro, MSGBOX_DEFAULT
	special AshenBeaconMeet
OldHighway_EventScript_FlareRunAsk::
	special AshenBeaconStatus
	goto_if_eq VAR_0x8006, FALSE, OldHighway_EventScript_FlareRunAskNoBest
	msgbox OldHighway_Text_FlareRunBest, MSGBOX_DEFAULT
OldHighway_EventScript_FlareRunAskNoBest::
	special AshenBeaconBufferPars
	msgbox OldHighway_Text_FlareRunPars, MSGBOX_DEFAULT
	msgbox OldHighway_Text_FlareRunAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldHighway_EventScript_FlareRunNo
	msgbox OldHighway_Text_FlareRunReady, MSGBOX_DEFAULT
	special AshenBeaconStart
	removeobject LOCALID_FLARE_1
	addobject LOCALID_FLARE_1
	removeobject LOCALID_FLARE_2
	addobject LOCALID_FLARE_2
	removeobject LOCALID_FLARE_3
	addobject LOCALID_FLARE_3
	removeobject LOCALID_FLARE_4
	addobject LOCALID_FLARE_4
	removeobject LOCALID_FLARE_5
	addobject LOCALID_FLARE_5
	playse SE_BALL_OPEN
	release
	end

OldHighway_EventScript_FlareRunNo::
	msgbox OldHighway_Text_FlareRunNo, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunEarly::
	msgbox OldHighway_Text_FlareRunEarly, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunCalledOff::
	msgbox OldHighway_Text_FlareRunCalledOff, MSGBOX_DEFAULT
	goto OldHighway_EventScript_FlareRunAsk

OldHighway_EventScript_FlareRunRunning::
	goto_if_eq VAR_0x8005, 5, OldHighway_EventScript_FlareRunFinish
	buffernumberstring STR_VAR_3, VAR_0x8005
	msgbox OldHighway_Text_FlareRunKeepGoing, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunFinish::
	special AshenBeaconFinish
	copyvar VAR_0x8009, VAR_RESULT
	playfanfare MUS_OBTAIN_ITEM
	msgbox OldHighway_Text_FlareRunTime, MSGBOX_DEFAULT
	waitfanfare
	goto_if_eq VAR_0x8006, FALSE, OldHighway_EventScript_FlareRunTier
	msgbox OldHighway_Text_FlareRunRecord, MSGBOX_DEFAULT
OldHighway_EventScript_FlareRunTier::
	goto_if_eq VAR_0x8009, 0, OldHighway_EventScript_FlareRunGold
	goto_if_eq VAR_0x8009, 1, OldHighway_EventScript_FlareRunSilver
	goto_if_eq VAR_0x8009, 2, OldHighway_EventScript_FlareRunBronze
	msgbox OldHighway_Text_FlareRunSlow, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunGold::
	msgbox OldHighway_Text_FlareRunGold, MSGBOX_DEFAULT
	goto OldHighway_EventScript_FlareRunPayLoop
OldHighway_EventScript_FlareRunSilver::
	msgbox OldHighway_Text_FlareRunSilver, MSGBOX_DEFAULT
	goto OldHighway_EventScript_FlareRunPayLoop
OldHighway_EventScript_FlareRunBronze::
	msgbox OldHighway_Text_FlareRunBronze, MSGBOX_DEFAULT
OldHighway_EventScript_FlareRunPayLoop::
	copyvar VAR_0x8004, VAR_0x8009
	special AshenBeaconNextReward
	goto_if_eq VAR_RESULT, 2, OldHighway_EventScript_FlareRunPayBronze
	goto_if_eq VAR_RESULT, 1, OldHighway_EventScript_FlareRunPaySilver
	goto_if_eq VAR_RESULT, 0, OldHighway_EventScript_FlareRunPayGold
	goto_if_set FLAG_DAILY_ASHEN_RUN, OldHighway_EventScript_FlareRunBye
	setflag FLAG_DAILY_ASHEN_RUN
	msgbox OldHighway_Text_FlareRunDaily, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY
OldHighway_EventScript_FlareRunBye::
	msgbox OldHighway_Text_FlareRunBye, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_FlareRunPayBronze::
	msgbox OldHighway_Text_FlareRunPayBronze, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	goto OldHighway_EventScript_FlareRunPayLoop
OldHighway_EventScript_FlareRunPaySilver::
	msgbox OldHighway_Text_FlareRunPaySilver, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_CLAW
	giveitem ITEM_ABILITY_CAPSULE
	goto OldHighway_EventScript_FlareRunPayLoop
OldHighway_EventScript_FlareRunPayGold::
	msgbox OldHighway_Text_FlareRunPayGold, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SCARF
	goto OldHighway_EventScript_FlareRunPayLoop

OldHighway_Text_FlareRunEarly:
	.string "VESNA: Not now. I run this road\n"
	.string "at night, alone, and I don't talk\l"
	.string "about why.$"

OldHighway_Text_FlareRunIntro:
	.string "VESNA: You're the one the PRESS\n"
	.string "keeps writing about. I'm VESNA. I\l"
	.string "carried their papers before they\l"
	.string "had a press.\p"
	.string "VESNA: The night of the ASHFALL\n"
	.string "the sirens never sounded. Cars\l"
	.string "kept coming up this highway,\l"
	.string "straight into the fire.\p"
	.string "VESNA: So I took a crate of road\n"
	.string "flares and ran. Five of them, all\l"
	.string "the way down the road, and back\l"
	.string "to warn the next lot.\p"
	.string "VESNA: Every car that saw a flare\n"
	.string "turned round. I run it again\l"
	.string "every day so my legs remember.\p"
	.string "VESNA: Want to try? I've set the\n"
	.string "five flares out. Light them all,\l"
	.string "any order, and come back to me.\l"
	.string "I'll time you.$"

OldHighway_Text_FlareRunBest:
	.string "VESNA: Your best is {STR_VAR_2}.$"

OldHighway_Text_FlareRunPars:
	.string "VESNA: GOLD under {STR_VAR_1}.\n"
	.string "SILVER under {STR_VAR_2}. BRONZE\l"
	.string "under {STR_VAR_3}.\p"
	.string "VESNA: I won't say how. But a\n"
	.string "bike would help.$"

OldHighway_Text_FlareRunAsk:
	.string "VESNA: Ready to run?$"

OldHighway_Text_FlareRunReady:
	.string "VESNA: Clock starts when I say\n"
	.string "go. Leave the highway and it's\l"
	.string "off.\p"
	.string "VESNA: Three... two... one... GO!$"

OldHighway_Text_FlareRunNo:
	.string "VESNA: Stretch first, then. I'll\n"
	.string "be here.$"

OldHighway_Text_FlareRunFlare:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A ROAD FLARE on a stake. VESNA\n"
	.string "sets them out along the highway\l"
	.string "for her run.$"

OldHighway_Text_FlareRunAllLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}All five flares are burning! Back\n"
	.string "to VESNA!$"

OldHighway_Text_FlareRunKeepGoing:
	.string "VESNA: {STR_VAR_3} of 5 lit,\n"
	.string "{STR_VAR_1} on the clock. Don't\l"
	.string "stop to chat!$"

OldHighway_Text_FlareRunCalledOff:
	.string "VESNA: You left the highway, so\n"
	.string "that run's off. The flares will\l"
	.string "keep.$"

OldHighway_Text_FlareRunTime:
	.string "VESNA: Stop! {STR_VAR_1}.$"

OldHighway_Text_FlareRunRecord:
	.string "VESNA: That's your best yet!$"

OldHighway_Text_FlareRunSlow:
	.string "VESNA: You made it. That's the\n"
	.string "main thing. Run it again when\l"
	.string "you've got your breath back.$"

OldHighway_Text_FlareRunBronze:
	.string "VESNA: BRONZE. Any car on this\n"
	.string "road would have seen your flares\l"
	.string "in time.$"

OldHighway_Text_FlareRunSilver:
	.string "VESNA: SILVER! That's close to\n"
	.string "what I did that night.$"

OldHighway_Text_FlareRunGold:
	.string "VESNA: GOLD... You beat my time.\n"
	.string "Nobody's done that.$"

OldHighway_Text_FlareRunPayBronze:
	.string "VESNA: For the first BRONZE.\n"
	.string "Something to keep you going.$"

OldHighway_Text_FlareRunPaySilver:
	.string "VESNA: For the first SILVER. A\n"
	.string "runner's claw, and something for\l"
	.string "the head.$"

OldHighway_Text_FlareRunPayGold:
	.string "VESNA: For the first GOLD. The\n"
	.string "scarf I wore that night. It's\l"
	.string "faster than I am now.$"

OldHighway_Text_FlareRunDaily:
	.string "VESNA: A good run today. Have one\n"
	.string "of these.$"

OldHighway_Text_FlareRunBye:
	.string "VESNA: Same time tomorrow?$"

@ <<< flare run

@ >>> megastones (tools/ashen/gen_strays.py)
OldHighway_OnTransitionMegaStone::
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 7
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_OnTransitionMegaStoneHide
	clearflag FLAG_TEMP_13
	return
OldHighway_OnTransitionMegaStoneHide::
	setflag FLAG_TEMP_13
	return

OldHighway_EventScript_MegaStone::
	lock
	msgbox OldHighway_Text_MegaStone, MSGBOX_DEFAULT
	giveitem ITEM_TREADNOUGHTITE
	goto_if_eq VAR_RESULT, FALSE, OldHighway_EventScript_MegaStoneFull
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 7
	special AshenBitSet
	removeobject LOCALID_MEGASTONE_OLD_HIGHWAY
	setflag FLAG_TEMP_13
	release
	end
OldHighway_EventScript_MegaStoneFull::
	call Common_EventScript_BagIsFull
	release
	end

OldHighway_Text_MegaStone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON specimen case, dented\n"
	.string "and full of ash. The tag reads:\l"
	.string "“MEGA STONE - TREADNOUGHT,\l"
	.string "highway armadillo. Do not stand\l"
	.string "in front.”$"

@ <<< megastones

@ >>> factions
OldHighway_EventScript_FactionsTransition::
	call OldHighway_EventScript_RustTransition
	call OldHighway_EventScript_PatrolTransition
	return

OldHighway_EventScript_RustTransition::
	setvar VAR_0x8004, 2
	special AshenCampStands
	goto_if_eq VAR_RESULT, FALSE, OldHighway_EventScript_RustHide
	clearflag FLAG_TEMP_11
	return
OldHighway_EventScript_RustHide::
	setflag FLAG_TEMP_11
	return

OldHighway_EventScript_RustDealer::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_EventScript_RustMenu
	setvar VAR_0x8004, 2
	special AshenCampFound
	msgbox OldHighway_Text_RustIntro, MSGBOX_DEFAULT
OldHighway_EventScript_RustMenu::
	message OldHighway_Text_RustWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, AshenRust_Text_Trade, AshenRust_Text_Drive, AshenRust_Text_Burner, gText_Cancel2
	switch VAR_RESULT
	case 0, OldHighway_EventScript_RustTrade
	case 1, OldHighway_EventScript_RustDrive
	case 2, OldHighway_EventScript_RustBurner
	msgbox AshenRust_Text_Bye, MSGBOX_DEFAULT
	release
	end

OldHighway_EventScript_RustTrade::
	message AshenRust_Text_Stock
	waitmessage
	special AshenBlackMarketOpen
	pokemart OldHighway_RustStock
	special AshenBlackMarketClose
	goto OldHighway_EventScript_RustMenu

OldHighway_EventScript_RustBurner::
	call AshenRust_EventScript_Burner
	goto OldHighway_EventScript_RustMenu

OldHighway_EventScript_RustDrive::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldHighway_EventScript_RustDriveAgain
	specialvar VAR_RESULT, AshenCampSnitch
	goto_if_eq VAR_RESULT, TRUE, AshenRust_EventScript_Snitch
	msgbox OldHighway_Text_RustDrive, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldHighway_EventScript_RustMenu
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_NoMoney
	removemoney 2000
	playse SE_SHOP
	waitse
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 8
	special AshenBitSet
OldHighway_EventScript_RustDriveRead::
	playse SE_PC_LOGIN
	msgbox AshenRust_Text_Plug, MSGBOX_DEFAULT
	msgbox Text_AshenTerminal_2, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 2
	special AshenBitSet
	goto OldHighway_EventScript_RustMenu

OldHighway_EventScript_RustDriveAgain::
	msgbox AshenRust_Text_DriveAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, OldHighway_EventScript_RustDriveRead
	goto OldHighway_EventScript_RustMenu

OldHighway_EventScript_RustMedic::
	lock
	faceplayer
	msgbox OldHighway_Text_RustMedic, MSGBOX_DEFAULT
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox AshenRust_Text_Healed, MSGBOX_DEFAULT
	release
	end

	.align 2
OldHighway_RustStock:
	.2byte ITEM_TM_SHADOW_BALL
	.2byte ITEM_TM_GIGA_DRAIN
	.2byte ITEM_TM_FIRE_BLAST
	.2byte ITEM_TM_BLIZZARD
	.2byte ITEM_TM_THUNDER
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_SAFETY_GOGGLES
	.2byte ITEM_GLOWING_CORE_SHARD
	.2byte ITEM_GLOWING_ASH_CANDY
	.2byte ITEM_DECON_SPRAY
	.2byte ITEM_FILTERED_RATIONS
	.2byte ITEM_LEAD_LINED_VEST
	.2byte ITEM_OVERCLOCKED_CAPACITOR
	pokemartlistend

OldHighway_Text_RustIntro:
	.string "DOYLE: Every wreck on this\n"
	.string "highway had something in the\l"
	.string "boot. We got there before\l"
	.string "HALCYON's trucks.\p"
	.string "RUSTBREAKER prices. No file, no\n"
	.string "questions. Buying?$"

OldHighway_Text_RustWhat:
	.string "DOYLE: What'll it be?$"

OldHighway_Text_RustDrive:
	.string "DOYLE: From a HALCYON flight van\n"
	.string "that never made it off the\l"
	.string "highway. A flight order, timed.\l"
	.string "¥2000 and it's yours. Deal?$"

OldHighway_Text_RustMedic:
	.string "BRACE: Camp rules. Nobody bleeds\n"
	.string "here, file or no file. Let's see\l"
	.string "them.$"

OldHighway_EventScript_PatrolTransition::
	setvar VAR_0x8004, 1
	special AshenPatrolOut
	goto_if_eq VAR_RESULT, FALSE, OldHighway_EventScript_PatrolHide
	clearflag FLAG_TEMP_12
	cleartrainerflag TRAINER_PATROL_HIGHWAY
	return
OldHighway_EventScript_PatrolHide::
	setflag FLAG_TEMP_12
	return

OldHighway_EventScript_Patrol::
	trainerbattle_single TRAINER_PATROL_HIGHWAY, OldHighway_Text_PatrolIntro, OldHighway_Text_PatrolDefeat, OldHighway_EventScript_PatrolWon
	msgbox OldHighway_Text_PatrolAfter, MSGBOX_AUTOCLOSE
	end

OldHighway_EventScript_PatrolWon::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 10
	special AshenBitTest
	call_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_PatrolDrop
	setvar VAR_0x8004, 1
	special AshenPatrolBeaten
	msgbox OldHighway_Text_PatrolAfter, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_PATROL_OLD_HIGHWAY
	setflag FLAG_TEMP_12
	fadescreen FADE_FROM_BLACK
	releaseall
	end

OldHighway_Text_PatrolIntro:
	.string "HALCYON QUARANTINE PATROL.\n"
	.string "Flagged file, flagged face.\l"
	.string "You're coming in for screening.$"

OldHighway_Text_PatrolDefeat:
	.string "Stand down... standing down.$"

OldHighway_Text_PatrolAfter:
	.string "Go on, then. The report says the\n"
	.string "road was empty.$"

@ <<< factions
