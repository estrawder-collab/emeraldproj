@ >>> family home (tools/ashen/gen_family_home.py)
OldCinderhall_FamilyHome_MapScripts::
	.byte 0

EventScript_AshenParentPage1::
	lockall
	playse SE_SELECT
	msgbox OldCinderhall_FamilyHome_Text_Page1, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_PAGE_1
	removeobject VAR_LAST_TALKED
	goto EventScript_AshenParentPageCount

EventScript_AshenParentPage2::
	lockall
	playse SE_SELECT
	msgbox OldCinderhall_FamilyHome_Text_Page2, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_PAGE_2
	removeobject VAR_LAST_TALKED
	goto EventScript_AshenParentPageCount

EventScript_AshenParentPage3::
	lockall
	playse SE_SELECT
	msgbox OldCinderhall_FamilyHome_Text_Page3, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_PAGE_3
	removeobject VAR_LAST_TALKED
	goto EventScript_AshenParentPageCount

EventScript_AshenParentPage4::
	lockall
	playse SE_SELECT
	msgbox OldCinderhall_FamilyHome_Text_Page4, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_PAGE_4
	removeobject VAR_LAST_TALKED
	goto EventScript_AshenParentPageCount

EventScript_AshenParentPageCount::
	call EventScript_AshenCountPages
	goto_if_eq VAR_0x8004, 4, EventScript_AshenParentPageAll
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox OldCinderhall_FamilyHome_Text_Count, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenParentPageAll::
	msgbox OldCinderhall_FamilyHome_Text_CountAll, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenCountPages::
	setvar VAR_0x8004, 0
	goto_if_unset FLAG_ASHEN_PAGE_1, EventScript_AshenCountPages1
	addvar VAR_0x8004, 1
EventScript_AshenCountPages1:
	goto_if_unset FLAG_ASHEN_PAGE_2, EventScript_AshenCountPages2
	addvar VAR_0x8004, 1
EventScript_AshenCountPages2:
	goto_if_unset FLAG_ASHEN_PAGE_3, EventScript_AshenCountPages3
	addvar VAR_0x8004, 1
EventScript_AshenCountPages3:
	goto_if_unset FLAG_ASHEN_PAGE_4, EventScript_AshenCountPages4
	addvar VAR_0x8004, 1
EventScript_AshenCountPages4:
	return

OldCinderhall_FamilyHome_EventScript_Desk::
	lockall
	goto_if_set FLAG_ASHEN_HOME_LETTER, OldCinderhall_FamilyHome_EventScript_DeskAgain
	msgbox OldCinderhall_FamilyHome_Text_Desk, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox OldCinderhall_FamilyHome_Text_Letter, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_HOME_LETTER
	goto_if_set FLAG_REQUIEM_SEAL, OldCinderhall_FamilyHome_EventScript_DeskSeal
	msgbox OldCinderhall_FamilyHome_Text_LetterBurn, MSGBOX_DEFAULT
	releaseall
	end

OldCinderhall_FamilyHome_EventScript_DeskSeal::
	msgbox OldCinderhall_FamilyHome_Text_LetterSeal, MSGBOX_DEFAULT
	releaseall
	end

OldCinderhall_FamilyHome_EventScript_DeskAgain::
	msgbox OldCinderhall_FamilyHome_Text_LetterAgain, MSGBOX_DEFAULT
	releaseall
	end

OldCinderhall_FamilyHome_EventScript_Drawing::
	msgbox OldCinderhall_FamilyHome_Text_Drawing, MSGBOX_SIGN
	end

OldCinderhall_FamilyHome_EventScript_TV::
	msgbox OldCinderhall_FamilyHome_Text_TV, MSGBOX_SIGN
	end

OldCinderhall_FamilyHome_EventScript_Arcanine::
	lock
	faceplayer
	playmoncry SPECIES_ARCANINE, CRY_MODE_NORMAL
	msgbox OldCinderhall_FamilyHome_Text_Arcanine, MSGBOX_DEFAULT
	waitmoncry
	msgbox OldCinderhall_FamilyHome_Text_ArcanineJoin, MSGBOX_DEFAULT
	givemon SPECIES_ARCANINE, 65
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, OldCinderhall_FamilyHome_EventScript_ArcanineNoRoom
	setflag FLAG_ASHEN_HOME_ARCANINE
	playfanfare MUS_OBTAIN_ITEM
	message OldCinderhall_FamilyHome_Text_GotArcanine
	waitmessage
	waitfanfare
	removeobject LOCALID_HOME_ARCANINE
	msgbox OldCinderhall_FamilyHome_Text_Home, MSGBOX_DEFAULT
	release
	end

OldCinderhall_FamilyHome_EventScript_ArcanineNoRoom::
	msgbox OldCinderhall_FamilyHome_Text_ArcanineNoRoom, MSGBOX_DEFAULT
	release
	end

OldCinderhall_FamilyHome_Text_Count:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You fold the page in with the\n"
	.string "others. {STR_VAR_1} of 4 pages of\l"
	.string "your mom's notebook.$"


OldCinderhall_FamilyHome_Text_CountAll:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You fold the page in with the\n"
	.string "others. That's all four pages of\l"
	.string "your mom's notebook.\p"
	.string "The last one ends with the family\n"
	.string "home in OLD CINDERHALL.$"


OldCinderhall_FamilyHome_Text_Desk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom's desk. Drawings of\n"
	.string "valves and pipe runs, a coffee\l"
	.string "ring on every one. Your dad's\l"
	.string "spare work jacket hangs on the\l"
	.string "chair.\p"
	.string "An envelope sits on top,\n"
	.string "addressed in her hand: TO MY KID,\l"
	.string "IF I'M LATE.$"


OldCinderhall_FamilyHome_Text_Letter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}“02:50. I'm going in to open VENT\n"
	.string "VALVE 3 by hand. The safeties are\l"
	.string "locked to the DIRECTOR'S KEY, and\l"
	.string "he isn't answering.\p"
	.string "Your dad's on the night crew with\n"
	.string "me. He'll tell me not to go. Then\l"
	.string "he'll come with me. He always\l"
	.string "does.\p"
	.string "If you're reading this, we didn't\n"
	.string "get it open. Don't let anyone\l"
	.string "tell you it was an accident.\p"
	.string "And don't let anyone burn the\n"
	.string "rest of the city to prove it\l"
	.string "either. Grief is a fire too. It\l"
	.string "doesn't get to decide for you.\p"
	.string "Whatever you choose, choose it\n"
	.string "for the people who are still\l"
	.string "here.\p"
	.string "The dog will need walking. We\n"
	.string "love you. Always.”\p"
	.string "Signed with the family name:\n"
	.string "{STR_VAR_1}.$"


OldCinderhall_FamilyHome_Text_LetterBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You think of the fire you chose\n"
	.string "at the CORE. The letter doesn't\l"
	.string "forgive you or blame you. It just\l"
	.string "asks you to look after the\l"
	.string "living.\p"
	.string "You fold it into your bag.$"


OldCinderhall_FamilyHome_Text_LetterSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You think of the seal you chose\n"
	.string "at the CORE, and the names on the\l"
	.string "stone. The letter asks you to\l"
	.string "look after the living. You have\l"
	.string "been.\p"
	.string "You fold it into your bag.$"


OldCinderhall_FamilyHome_Text_LetterAgain:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom's desk. The letter is in\n"
	.string "your bag now. The coffee rings\l"
	.string "are still here, and your dad's\l"
	.string "jacket.$"


OldCinderhall_FamilyHome_Text_Drawing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A child's crayon drawing taped to\n"
	.string "the wall: a cooling tower, a\l"
	.string "shuttle, and two stick figures\l"
	.string "holding hands.\p"
	.string "Yours, from before.$"


OldCinderhall_FamilyHome_Text_TV:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An old TV. The last thing on it,\n"
	.string "eight years ago, was the 03:00\l"
	.string "news.$"


OldCinderhall_FamilyHome_Text_Arcanine:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An old ARCANINE lies by the cold\n"
	.string "stove, grey at the muzzle. It\l"
	.string "lifts its head as you come in.\p"
	.string "It sniffs your hand for a long\n"
	.string "time. Then its tail thumps the\l"
	.string "floor, once, twice.\p"
	.string "It kept the house for eight\n"
	.string "years. It knows who you are.$"


OldCinderhall_FamilyHome_Text_ArcanineJoin:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ARCANINE gets up, stiff in the\n"
	.string "legs, and walks to the door. It\l"
	.string "looks back at you.\p"
	.string "It's ready to go.$"


OldCinderhall_FamilyHome_Text_GotArcanine:
	.string "{PLAYER} took the family's ARCANINE\n"
	.string "along!$"


OldCinderhall_FamilyHome_Text_ArcanineNoRoom:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}ARCANINE noses at your bag of\n"
	.string "POKé BALLS, then lies back down.\l"
	.string "(Your party and boxes are full.)$"


OldCinderhall_FamilyHome_Text_Home:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The house is quiet. Somewhere\n"
	.string "outside, a kettle in another life\l"
	.string "is still whistling.$"


OldCinderhall_FamilyHome_Text_DoorHint1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom kept notes on\n"
	.string "everything. If anything opens\l"
	.string "this door, it's in that notebook.\p"
	.string "You remember the CORE SHUTTLE\n"
	.string "wreck in RUSTLINE. Your dad's ID\l"
	.string "was in there. Maybe more.$"


OldCinderhall_FamilyHome_Text_DoorHint2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom kept notes on\n"
	.string "everything. If anything opens\l"
	.string "this door, it's in that notebook.\p"
	.string "You think of the old control\n"
	.string "housing at THE CORE, where ILSE\l"
	.string "used to stand.$"


OldCinderhall_FamilyHome_Text_DoorHint3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom kept notes on\n"
	.string "everything. If anything opens\l"
	.string "this door, it's in that notebook.\p"
	.string "You think of the recorder in the\n"
	.string "SUNKEN INTAKE, under HALCYON BAY.\l"
	.string "Your mom hid things there.$"


OldCinderhall_FamilyHome_Text_DoorHint4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your mom kept notes on\n"
	.string "everything. If anything opens\l"
	.string "this door, it's in that notebook.\p"
	.string "You think of the DIRECTOR's\n"
	.string "private berth: the UNDERTOW, in\l"
	.string "the sea cliff east of the SPIRE.$"


OldCinderhall_FamilyHome_Text_DoorCount:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You have {STR_VAR_1} of 4 pages of the\n"
	.string "notebook.$"


OldCinderhall_FamilyHome_Text_DoorOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The last page: “the house door\n"
	.string "sticks, lift it as you push.”\p"
	.string "You lift the handle and put your\n"
	.string "shoulder to it. The door scrapes,\l"
	.string "sticks, and swings open.$"


OldCinderhall_FamilyHome_Text_DoorStands:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door of your family's home\n"
	.string "stands open.$"


OldCinderhall_FamilyHome_Text_Page1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A torn notebook page, folded\n"
	.string "small. Your mom's handwriting:\p"
	.string "“Shift log. VENT VALVE 3 sticks\n"
	.string "under 40%. Ticket filed. HALCYON\l"
	.string "says next quarter.\p"
	.string "Kids asleep on the 6:10 shuttle\n"
	.string "again. Have to stop bringing them\l"
	.string "to work.”$"


OldCinderhall_FamilyHome_Text_Page2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A notebook page, wedged under the\n"
	.string "control housing's plate. Your\l"
	.string "mom's handwriting:\p"
	.string "“Asked for a second key on the\n"
	.string "safeties. The DIRECTOR said one\l"
	.string "key keeps it clean.\p"
	.string "VERA signed off. I keep a copy of\n"
	.string "every override in the recorder\l"
	.string "now. Just in case.”$"


OldCinderhall_FamilyHome_Text_Page3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A notebook page in a sealed bag,\n"
	.string "taped to the recorder's crate.\l"
	.string "Your mom's handwriting:\p"
	.string "“They pump the coolant out at\n"
	.string "night. Into the old marsh past\l"
	.string "GARDENSHADE.\p"
	.string "Logged it. If they ask, I saw\n"
	.string "nothing. If something happens, I\l"
	.string "saw everything.”$"


OldCinderhall_FamilyHome_Text_Page4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A notebook page, pinned under the\n"
	.string "berth's fuel log. Your mom's\l"
	.string "handwriting:\p"
	.string "“His launch is fuelled every\n"
	.string "night now. He knows what's\l"
	.string "coming, and he means to sail.\p"
	.string "I'm going in at three to vent it\n"
	.string "by hand.\p"
	.string "If I'm late: the house door\n"
	.string "sticks, lift it as you push. Look\l"
	.string "after the old dog.”$"


@ <<< family home
