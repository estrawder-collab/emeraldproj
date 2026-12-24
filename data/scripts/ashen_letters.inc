@ Ashen Requiem: THE LAST POST, the last letter (tools/ashen/gen_letters.py).
EventScript_AshenLettersDone::
	msgbox AshenLetters_Text_LastIntro, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox AshenLetters_Text_LastAddress, MSGBOX_DEFAULT
	msgbox AshenLetters_Text_LastLetter, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_LETTERS_DONE
	giveitem ITEM_LEFTOVERS
	giveitem ITEM_RARE_CANDY, 5
	release
	end

AshenLetters_Text_LastIntro:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}That was the seventh. Only one\n"
	.string "letter is left in HAL's satchel.$"

AshenLetters_Text_LastAddress:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It's addressed to the {STR_VAR_1}\n"
	.string "family, OLD CINDERHALL. There's\l"
	.string "no house left to take it to. You\l"
	.string "open it.$"

AshenLetters_Text_LastLetter:
	.string "“Running late again. The vents\n"
	.string "are acting up and nobody upstairs\l"
	.string "will listen.\p"
	.string "Tell the little one I'll make it\n"
	.string "up on Sunday. Pancakes, the big\l"
	.string "ones.\p"
	.string "Love, always.“\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It was posted the evening before\n"
	.string "the ASHFALL.$"

