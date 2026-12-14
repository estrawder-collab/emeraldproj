@ Ashen Requiem: the FIELD JOURNAL (tools/ashen/gen_journal.py).
EventScript_AshenJournal::
	lockall
AshenJournal_Chapters::
	message AshenJournal_Text_Open
	waitmessage
	dynmultipush AshenJournal_Text_Ch0, 0
	dynmultipush AshenJournal_Text_Ch1, 1
	dynmultipush AshenJournal_Text_Ch2, 2
	dynmultipush AshenJournal_Text_Ch3, 3
	dynmultipush AshenJournal_Text_Ch4, 4
	dynmultipush AshenJournal_Text_Ch5, 5
	dynmultipush AshenJournal_Text_Close, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch5
	closemessage
	releaseall
	end

AshenJournal_Ch0::
	setvar VAR_0x8009, 0
	setvar VAR_0x8004, 0
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip0
	dynmultipush AshenJournal_Text_Ch0E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip0:
	setvar VAR_0x8004, 1
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip1
	dynmultipush AshenJournal_Text_Ch0E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip1:
	setvar VAR_0x8004, 2
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip2
	dynmultipush AshenJournal_Text_Ch0E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip2:
	setvar VAR_0x8004, 3
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip3
	dynmultipush AshenJournal_Text_Ch0E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip3:
	setvar VAR_0x8004, 4
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip4
	dynmultipush AshenJournal_Text_Ch0E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip4:
	setvar VAR_0x8004, 5
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip5
	dynmultipush AshenJournal_Text_Ch0E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip5:
	setvar VAR_0x8004, 6
	special AshenLetterTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch0Skip6
	dynmultipush AshenJournal_Text_Ch0E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip6:
	goto_if_unset FLAG_ASHEN_LETTERS_DONE, AshenJournal_Ch0Skip7
	dynmultipush AshenJournal_Text_Ch0E7, 7
	addvar VAR_0x8009, 1
AshenJournal_Ch0Skip7:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch0
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch0Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch0Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch0Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch0Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch0Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch0Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch0Read6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Ch0Read7
	goto AshenJournal_Chapters

AshenJournal_Ch0Read0::
	msgbox AshenJournal_Text_Ch0N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read1::
	msgbox AshenJournal_Text_Ch0N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read2::
	msgbox AshenJournal_Text_Ch0N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read3::
	msgbox AshenJournal_Text_Ch0N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read4::
	msgbox AshenJournal_Text_Ch0N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read5::
	msgbox AshenJournal_Text_Ch0N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read6::
	msgbox AshenJournal_Text_Ch0N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch0Read7::
	msgbox AshenJournal_Text_Ch0N7, MSGBOX_DEFAULT
	goto AshenJournal_Ch0

AshenJournal_Ch1::
	setvar VAR_0x8009, 0
	setvar VAR_0x8004, 0
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip0
	dynmultipush AshenJournal_Text_Ch1E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip0:
	setvar VAR_0x8004, 1
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip1
	dynmultipush AshenJournal_Text_Ch1E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip1:
	setvar VAR_0x8004, 2
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip2
	dynmultipush AshenJournal_Text_Ch1E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip2:
	setvar VAR_0x8004, 3
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip3
	dynmultipush AshenJournal_Text_Ch1E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip3:
	setvar VAR_0x8004, 4
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip4
	dynmultipush AshenJournal_Text_Ch1E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip4:
	setvar VAR_0x8004, 5
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip5
	dynmultipush AshenJournal_Text_Ch1E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip5:
	setvar VAR_0x8004, 14
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch1Skip6
	dynmultipush AshenJournal_Text_Ch1E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch1Skip6:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch1
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch1Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch1Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch1Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch1Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch1Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch1Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch1Read6
	goto AshenJournal_Chapters

AshenJournal_Ch1Read0::
	msgbox AshenJournal_Text_Ch1N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read1::
	msgbox AshenJournal_Text_Ch1N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read2::
	msgbox AshenJournal_Text_Ch1N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read3::
	msgbox AshenJournal_Text_Ch1N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read4::
	msgbox AshenJournal_Text_Ch1N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read5::
	msgbox AshenJournal_Text_Ch1N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch1Read6::
	msgbox AshenJournal_Text_Ch1N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch1

AshenJournal_Ch2::
	setvar VAR_0x8009, 0
	goto_if_lt VAR_ASHEN_STORY, 6, AshenJournal_Ch2Skip0
	dynmultipush AshenJournal_Text_Ch2E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip0:
	goto_if_lt VAR_ASHEN_STORY, 19, AshenJournal_Ch2Skip1
	dynmultipush AshenJournal_Text_Ch2E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip1:
	goto_if_unset FLAG_ASHEN_PAGE_1, AshenJournal_Ch2Skip2
	dynmultipush AshenJournal_Text_Ch2E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip2:
	goto_if_unset (FLAG_ASHEN_PAGE_1+1), AshenJournal_Ch2Skip3
	dynmultipush AshenJournal_Text_Ch2E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip3:
	goto_if_unset (FLAG_ASHEN_PAGE_1+2), AshenJournal_Ch2Skip4
	dynmultipush AshenJournal_Text_Ch2E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip4:
	goto_if_unset (FLAG_ASHEN_PAGE_1+3), AshenJournal_Ch2Skip5
	dynmultipush AshenJournal_Text_Ch2E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip5:
	goto_if_unset FLAG_ASHEN_FOUND_RECORDER, AshenJournal_Ch2Skip6
	dynmultipush AshenJournal_Text_Ch2E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip6:
	goto_if_unset FLAG_ASHEN_HOME_LETTER, AshenJournal_Ch2Skip7
	dynmultipush AshenJournal_Text_Ch2E7, 7
	addvar VAR_0x8009, 1
AshenJournal_Ch2Skip7:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch2
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch2Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch2Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch2Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch2Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch2Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch2Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch2Read6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Ch2Read7
	goto AshenJournal_Chapters

AshenJournal_Ch2Read0::
	msgbox AshenJournal_Text_Ch2N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read1::
	msgbox AshenJournal_Text_Ch2N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read2::
	msgbox AshenJournal_Text_Ch2N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read3::
	msgbox AshenJournal_Text_Ch2N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read4::
	msgbox AshenJournal_Text_Ch2N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read5::
	msgbox AshenJournal_Text_Ch2N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read6::
	msgbox AshenJournal_Text_Ch2N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch2Read7::
	msgbox AshenJournal_Text_Ch2N7, MSGBOX_DEFAULT
	goto AshenJournal_Ch2

AshenJournal_Ch3::
	setvar VAR_0x8009, 0
	goto_if_lt VAR_ASHEN_STORY, 11, AshenJournal_Ch3Skip0
	dynmultipush AshenJournal_Text_Ch3E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip0:
	goto_if_lt VAR_ASHEN_STORY, 14, AshenJournal_Ch3Skip1
	dynmultipush AshenJournal_Text_Ch3E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip1:
	goto_if_lt VAR_ASHEN_STORY, 25, AshenJournal_Ch3Skip2
	dynmultipush AshenJournal_Text_Ch3E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip2:
	goto_if_lt VAR_ASHEN_STORY, 33, AshenJournal_Ch3Skip3
	dynmultipush AshenJournal_Text_Ch3E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip3:
	goto_if_unset FLAG_ASHEN_RESIDENCE_LETTER, AshenJournal_Ch3Skip4
	dynmultipush AshenJournal_Text_Ch3E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip4:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch3
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch3Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch3Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch3Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch3Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch3Read4
	goto AshenJournal_Chapters

AshenJournal_Ch3Read0::
	msgbox AshenJournal_Text_Ch3N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read1::
	msgbox AshenJournal_Text_Ch3N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read2::
	msgbox AshenJournal_Text_Ch3N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read3::
	msgbox AshenJournal_Text_Ch3N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read4::
	msgbox AshenJournal_Text_Ch3N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch4::
	setvar VAR_0x8009, 0
	special AshenJournalNamesCount
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch4Skip0
	dynmultipush AshenJournal_Text_Ch4E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip0:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch4
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch4Read0
	goto AshenJournal_Chapters

AshenJournal_Ch4Read0::
	special AshenJournalNamesCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch4N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch5::
	setvar VAR_0x8009, 0
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, AshenJournal_Ch5Skip0
	dynmultipush AshenJournal_Text_Ch5E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip0:
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch5Skip1
	dynmultipush AshenJournal_Text_Ch5E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip1:
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch5Skip2
	dynmultipush AshenJournal_Text_Ch5E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip2:
	goto_if_eq VAR_ASHEN_PHOTOS, 0, AshenJournal_Ch5Skip3
	dynmultipush AshenJournal_Text_Ch5E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip3:
	setvar VAR_0x8004, 15
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch5Skip4
	dynmultipush AshenJournal_Text_Ch5E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip4:
	special AshenJournalNamesCount
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch5Skip5
	dynmultipush AshenJournal_Text_Ch5E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip5:
	goto_if_lt VAR_ASHEN_STORY, 17, AshenJournal_Ch5Skip6
	dynmultipush AshenJournal_Text_Ch5E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip6:
	goto_if_lt VAR_ASHEN_STORY, 39, AshenJournal_Ch5Skip7
	dynmultipush AshenJournal_Text_Ch5E7, 7
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip7:
	goto_if_unset FLAG_ASHEN_SHUTTLE_QUEST, AshenJournal_Ch5Skip8
	dynmultipush AshenJournal_Text_Ch5E8, 8
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip8:
	goto_if_lt VAR_ASHEN_STORY, 39, AshenJournal_Ch5Skip9
	dynmultipush AshenJournal_Text_Ch5E9, 9
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip9:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch5
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch5Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch5Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch5Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch5Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch5Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch5Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch5Read6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Ch5Read7
	goto_if_eq VAR_RESULT, 8, AshenJournal_Ch5Read8
	goto_if_eq VAR_RESULT, 9, AshenJournal_Ch5Read9
	goto AshenJournal_Chapters

AshenJournal_Ch5Read0::
	setvar VAR_0x8004, 0
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read1::
	setvar VAR_0x8004, 1
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read2::
	setvar VAR_0x8004, 2
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read3::
	setvar VAR_0x8004, 3
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read4::
	setvar VAR_0x8004, 4
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read5::
	setvar VAR_0x8004, 5
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read6::
	setvar VAR_0x8004, 6
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read7::
	setvar VAR_0x8004, 7
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N7, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read8::
	setvar VAR_0x8004, 8
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N8, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch5Read9::
	setvar VAR_0x8004, 9
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N9, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Empty::
	msgbox AshenJournal_Text_Empty, MSGBOX_DEFAULT
	goto AshenJournal_Chapters

AshenJournal_Text_Ch0E0:
	.string "To MRS. ODELL$"

AshenJournal_Text_Ch0N0:
	.string "From TOMAS, CORE maintenance:\n"
	.string "home Thursday, doubles until the\l"
	.string "vents are fixed.\p"
	.string "He never came home.$"

AshenJournal_Text_Ch0E1:
	.string "To MAE$"

AshenJournal_Text_Ch0N1:
	.string "From JORAN, welding crew: the\n"
	.string "alarm panel was “down for\l"
	.string "maintenance” that week.$"

AshenJournal_Text_Ch0E2:
	.string "To BROTHER AMMON$"

AshenJournal_Text_Ch0N2:
	.string "From a HALCYON clerk, “E.”: they\n"
	.string "shredded the inspection reports\l"
	.string "the day before 03:12.$"

AshenJournal_Text_Ch0E3:
	.string "To SIGNALMAN PIKE$"

AshenJournal_Text_Ch0N3:
	.string "A rail rota: a double shift on\n"
	.string "the express line, 03:00 to 07:00.\l"
	.string "It never reached him.$"

AshenJournal_Text_Ch0E4:
	.string "To SMITH TOVE$"

AshenJournal_Text_Ch0N4:
	.string "An apprentice's bellows design.\n"
	.string "“Can we build it Monday, boss?”$"

AshenJournal_Text_Ch0E5:
	.string "To OLD ROWAN$"

AshenJournal_Text_Ch0N5:
	.string "Blue tomato seeds from his\n"
	.string "sister's allotment. Still sealed.$"

AshenJournal_Text_Ch0E6:
	.string "To CONDUCTOR AMSEL$"

AshenJournal_Text_Ch0N6:
	.string "CORE SHUTTLE operations: service\n"
	.string "suspended after the 02:30 run.\l"
	.string "They knew at half past two.$"

AshenJournal_Text_Ch0E7:
	.string "The last letter$"

AshenJournal_Text_Ch0N7:
	.string "To your family, posted the\n"
	.string "evening before: the vents acting\l"
	.string "up, nobody listening. Pancakes on\n"
	.string "Sunday.$"

AshenJournal_Text_Ch0:
	.string "LETTERS$"

AshenJournal_Text_Ch1E0:
	.string "DORA, signals$"

AshenJournal_Text_Ch1N0:
	.string "The shuttle board read ALL CLEAR\n"
	.string "all night. The last trip left at\l"
	.string "02:30. No stop order came.$"

AshenJournal_Text_Ch1E1:
	.string "HUGH, engineer$"

AshenJournal_Text_Ch1N1:
	.string "Coolant pressure fell off a cliff\n"
	.string "at 02:51. HALCYON took the\l"
	.string "logbook next morning.$"

AshenJournal_Text_Ch1E2:
	.string "NELL, farmer$"

AshenJournal_Text_Ch1N2:
	.string "No sirens, before or after. A\n"
	.string "bang at 03:12 and a white sky.$"

AshenJournal_Text_Ch1E3:
	.string "ABEL, sexton$"

AshenJournal_Text_Ch1N3:
	.string "412 death certificates, signed in\n"
	.string "one night. Every one says “fire.”$"

AshenJournal_Text_Ch1E4:
	.string "RHYS, stoker$"

AshenJournal_Text_Ch1N4:
	.string "Three days after, the furnace\n"
	.string "crews burned boxes of CORE\l"
	.string "maintenance records. One page\n"
	.string "survived: FAILED.$"

AshenJournal_Text_Ch1E5:
	.string "OONA, keyclerk$"

AshenJournal_Text_Ch1N5:
	.string "The DIRECTOR'S KEY went out at\n"
	.string "02:58 and came back at 03:20.$"

AshenJournal_Text_Ch1E6:
	.string "SOLANGE's file$"

AshenJournal_Text_Ch1N6:
	.string "He knew. He went down there, came\n"
	.string "back eight minutes after, and\l"
	.string "nobody stopped him. Filed with\n"
	.string "the PRESS.$"

AshenJournal_Text_Ch1:
	.string "WITNESSES$"

AshenJournal_Text_Ch2E0:
	.string "Engineer's ID$"

AshenJournal_Text_Ch2N0:
	.string "Found in the wrecked CORE SHUTTLE\n"
	.string "car in RUSTLINE: your parent's\l"
	.string "CORE engineer ID.$"

AshenJournal_Text_Ch2E1:
	.string "The vision$"

AshenJournal_Text_Ch2N1:
	.string "VESPER's reading: your parent at\n"
	.string "the console, trying to vent the\l"
	.string "CORE. The safeties locked under\n"
	.string "“the DIRECTOR'S KEY.”$"

AshenJournal_Text_Ch2E2:
	.string "Notebook page 1$"

AshenJournal_Text_Ch2N2:
	.string "A page from your parent's\n"
	.string "notebook, found in the shuttle\l"
	.string "wreck.$"

AshenJournal_Text_Ch2E3:
	.string "Notebook page 2$"

AshenJournal_Text_Ch2N3:
	.string "A page from your parent's\n"
	.string "notebook, found at the CORE's\l"
	.string "control housing.$"

AshenJournal_Text_Ch2E4:
	.string "Notebook page 3$"

AshenJournal_Text_Ch2N4:
	.string "A page from your parent's\n"
	.string "notebook, found in the SUNKEN\l"
	.string "INTAKE.$"

AshenJournal_Text_Ch2E5:
	.string "Notebook page 4$"

AshenJournal_Text_Ch2N5:
	.string "A page from your parent's\n"
	.string "notebook, found at the UNDERTOW\l"
	.string "berth.$"

AshenJournal_Text_Ch2E6:
	.string "The recorder$"

AshenJournal_Text_Ch2N6:
	.string "The CORE's control recorder,\n"
	.string "cemented into a HALCYON crate:\l"
	.string "your parent's last words, and the\n"
	.string "order that overrode them.$"

AshenJournal_Text_Ch2E7:
	.string "The desk letter$"

AshenJournal_Text_Ch2N7:
	.string "On the desk at home, 02:50 that\n"
	.string "night. The last thing your parent\l"
	.string "wrote.$"

AshenJournal_Text_Ch2:
	.string "THE PARENT$"

AshenJournal_Text_Ch3E0:
	.string "Soil report$"

AshenJournal_Text_Ch3N0:
	.string "OKONKWO's lab in GARDENSHADE: the\n"
	.string "soil isn't burnt. It's\l"
	.string "irradiated.$"

AshenJournal_Text_Ch3E1:
	.string "Burn manifest$"

AshenJournal_Text_Ch3N1:
	.string "VOSS's manifest from the FURNACE\n"
	.string "TUNNELS: what HALCYON burned, and\l"
	.string "when.$"

AshenJournal_Text_Ch3E2:
	.string "Control log$"

AshenJournal_Text_Ch3N2:
	.string "Shown by SISTER MAELIS in the\n"
	.string "CATACOMBS: a manual override at\l"
	.string "03:12, keyed by DIRECTOR'S KEY:\n"
	.string "A. THANE.$"

AshenJournal_Text_Ch3E3:
	.string "Renewal Plan$"

AshenJournal_Text_Ch3N3:
	.string "From the Director's desk: the\n"
	.string "CINDERHALL RENEWAL PLAN, dated\l"
	.string "six months before the disaster.$"

AshenJournal_Text_Ch3E4:
	.string "Thane's letter$"

AshenJournal_Text_Ch3N4:
	.string "Unsent, in the THANE RESIDENCE.\n"
	.string "Addressed to MARA.$"

AshenJournal_Text_Ch3:
	.string "HALCYON PAPERS$"

AshenJournal_Text_Ch4E0:
	.string "Chalk lists$"

AshenJournal_Text_Ch4N0:
	.string "Lists of the dead chalked on\n"
	.string "walls across the burn zone. You\l"
	.string "have copied {STR_VAR_1} of the\n"
	.string "twelve.$"

AshenJournal_Text_Ch4:
	.string "THE NAMES$"

AshenJournal_Text_Ch5E0:
	.string "THE LAST POST$"

AshenJournal_Text_Ch5N0:
	.string "{STR_VAR_1} of GALE's 7 letters\n"
	.string "delivered.$"

AshenJournal_Text_Ch5E1:
	.string "THE STRAYS$"

AshenJournal_Text_Ch5N1:
	.string "{STR_VAR_1} of BRIGID's 6 strays\n"
	.string "tagged and sent home.$"

AshenJournal_Text_Ch5E2:
	.string "THE INQUIRY$"

AshenJournal_Text_Ch5N2:
	.string "{STR_VAR_1} of SOLANGE's 6\n"
	.string "witness statements taken.$"

AshenJournal_Text_Ch5E3:
	.string "BEFORE$"

AshenJournal_Text_Ch5N3:
	.string "{STR_VAR_1} of INES's 6 prints\n"
	.string "recovered.$"

AshenJournal_Text_Ch5E4:
	.string "THE RETURN$"

AshenJournal_Text_Ch5N4:
	.string "{STR_VAR_1} of ODALYS's 6\n"
	.string "returning kinds caught.$"

AshenJournal_Text_Ch5E5:
	.string "THE 412 NAMES$"

AshenJournal_Text_Ch5N5:
	.string "{STR_VAR_1} of the 12 chalk lists\n"
	.string "copied.$"

AshenJournal_Text_Ch5E6:
	.string "BOUNTIES$"

AshenJournal_Text_Ch5N6:
	.string "{STR_VAR_1} of the 7 HALCYON\n"
	.string "bounties paid out at the PRESS.$"

AshenJournal_Text_Ch5E7:
	.string "THE FAMILY HOME$"

AshenJournal_Text_Ch5N7:
	.string "{STR_VAR_1} of your parent's 4\n"
	.string "notebook pages found.$"

AshenJournal_Text_Ch5E8:
	.string "THE CORE SHUTTLE$"

AshenJournal_Text_Ch5N8:
	.string "{STR_VAR_1} of the 7 shuttle\n"
	.string "stops repaired.$"

AshenJournal_Text_Ch5E9:
	.string "ASHEN CIRCUIT$"

AshenJournal_Text_Ch5N9:
	.string "Best winning streak in the ring:\n"
	.string "{STR_VAR_1}.$"

AshenJournal_Text_Ch5:
	.string "LEDGER$"

AshenJournal_Text_Close:
	.string "CLOSE$"

AshenJournal_Text_Back:
	.string "BACK$"

AshenJournal_Text_Open:
	.string "The FIELD JOURNAL. Which chapter?$"

AshenJournal_Text_Empty:
	.string "Nothing written in this chapter\n"
	.string "yet.$"

