@ Ashen Requiem: the Hollow Wood bug contest (tools/ashen/gen_bugcontest.py)
EventScript_AshenBugContestTimeUp::
	lockall
	playse SE_DING_DONG
	msgbox EventScript_AshenBugContestText_TimeUp, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenBugContestLeft::
	lockall
	msgbox EventScript_AshenBugContestText_Left, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenBugContestText_TimeUp:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A whistle shrills through the\n"
	.string "wood. Time's up! Take your catch\l"
	.string "to BARNABY at the north glade.$"

EventScript_AshenBugContestText_Left:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You left HOLLOW WOOD, so the bug\n"
	.string "contest is over. BARNABY at the\l"
	.string "north glade will still judge your\l"
	.string "best catch.$"

