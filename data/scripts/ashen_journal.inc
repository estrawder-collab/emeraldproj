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
	dynmultipush AshenJournal_Text_Ch6, 6
	dynmultipush AshenJournal_Text_ChMedals, 7
	dynmultipush AshenJournal_Text_Close, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Medals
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
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip4
	dynmultipush AshenJournal_Text_Ch3E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip4:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip5
	dynmultipush AshenJournal_Text_Ch3E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip5:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip6
	dynmultipush AshenJournal_Text_Ch3E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip6:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip7
	dynmultipush AshenJournal_Text_Ch3E7, 7
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip7:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip8
	dynmultipush AshenJournal_Text_Ch3E8, 8
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip8:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch3Skip9
	dynmultipush AshenJournal_Text_Ch3E9, 9
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip9:
	goto_if_unset FLAG_ASHEN_RESIDENCE_LETTER, AshenJournal_Ch3Skip10
	dynmultipush AshenJournal_Text_Ch3E10, 10
	addvar VAR_0x8009, 1
AshenJournal_Ch3Skip10:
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
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch3Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch3Read6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Ch3Read7
	goto_if_eq VAR_RESULT, 8, AshenJournal_Ch3Read8
	goto_if_eq VAR_RESULT, 9, AshenJournal_Ch3Read9
	goto_if_eq VAR_RESULT, 10, AshenJournal_Ch3Read10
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

AshenJournal_Ch3Read5::
	msgbox AshenJournal_Text_Ch3N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read6::
	msgbox AshenJournal_Text_Ch3N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read7::
	msgbox AshenJournal_Text_Ch3N7, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read8::
	msgbox AshenJournal_Text_Ch3N8, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read9::
	msgbox AshenJournal_Text_Ch3N9, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch3Read10::
	msgbox AshenJournal_Text_Ch3N10, MSGBOX_DEFAULT
	goto AshenJournal_Ch3

AshenJournal_Ch4::
	setvar VAR_0x8009, 0
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip0
	dynmultipush AshenJournal_Text_Ch4E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip0:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip1
	dynmultipush AshenJournal_Text_Ch4E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip1:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip2
	dynmultipush AshenJournal_Text_Ch4E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip2:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip3
	dynmultipush AshenJournal_Text_Ch4E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip3:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip4
	dynmultipush AshenJournal_Text_Ch4E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip4:
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_Ch4Skip5
	dynmultipush AshenJournal_Text_Ch4E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch4Skip5:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch4
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch4Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch4Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch4Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch4Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch4Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch4Read5
	goto AshenJournal_Chapters

AshenJournal_Ch4Read0::
	msgbox AshenJournal_Text_Ch4N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch4Read1::
	msgbox AshenJournal_Text_Ch4N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch4Read2::
	msgbox AshenJournal_Text_Ch4N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch4Read3::
	msgbox AshenJournal_Text_Ch4N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch4Read4::
	msgbox AshenJournal_Text_Ch4N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch4Read5::
	msgbox AshenJournal_Text_Ch4N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch4

AshenJournal_Ch5::
	setvar VAR_0x8009, 0
	special AshenJournalNamesCount
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch5Skip0
	dynmultipush AshenJournal_Text_Ch5E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch5Skip0:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch5
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch5Read0
	goto AshenJournal_Chapters

AshenJournal_Ch5Read0::
	special AshenJournalNamesCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch5N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch5

AshenJournal_Ch6::
	setvar VAR_0x8009, 0
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, AshenJournal_Ch6Skip0
	dynmultipush AshenJournal_Text_Ch6E0, 0
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip0:
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip1
	dynmultipush AshenJournal_Text_Ch6E1, 1
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip1:
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip2
	dynmultipush AshenJournal_Text_Ch6E2, 2
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip2:
	goto_if_eq VAR_ASHEN_PHOTOS, 0, AshenJournal_Ch6Skip3
	dynmultipush AshenJournal_Text_Ch6E3, 3
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip3:
	setvar VAR_0x8004, 15
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip4
	dynmultipush AshenJournal_Text_Ch6E4, 4
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip4:
	special AshenJournalNamesCount
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Skip5
	dynmultipush AshenJournal_Text_Ch6E5, 5
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip5:
	goto_if_lt VAR_ASHEN_STORY, 17, AshenJournal_Ch6Skip6
	dynmultipush AshenJournal_Text_Ch6E6, 6
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip6:
	goto_if_lt VAR_ASHEN_STORY, 39, AshenJournal_Ch6Skip7
	dynmultipush AshenJournal_Text_Ch6E7, 7
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip7:
	goto_if_unset FLAG_ASHEN_SHUTTLE_QUEST, AshenJournal_Ch6Skip8
	dynmultipush AshenJournal_Text_Ch6E8, 8
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip8:
	goto_if_lt VAR_ASHEN_STORY, 39, AshenJournal_Ch6Skip9
	dynmultipush AshenJournal_Text_Ch6E9, 9
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip9:
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip10
	dynmultipush AshenJournal_Text_Ch6E10, 10
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip10:
	goto_if_eq VAR_ASHEN_TOYS, 0, AshenJournal_Ch6Skip11
	dynmultipush AshenJournal_Text_Ch6E11, 11
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip11:
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Skip12
	dynmultipush AshenJournal_Text_Ch6E12, 12
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip12:
	special AshenGreenState
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Skip13
	dynmultipush AshenJournal_Text_Ch6E13, 13
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip13:
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip14
	dynmultipush AshenJournal_Text_Ch6E14, 14
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip14:
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip15
	dynmultipush AshenJournal_Text_Ch6E15, 15
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip15:
	special AshenGrottoFound
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Skip16
	dynmultipush AshenJournal_Text_Ch6E16, 16
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip16:
	goto_if_eq VAR_ASHEN_GLASS, 0, AshenJournal_Ch6Skip17
	dynmultipush AshenJournal_Text_Ch6E17, 17
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip17:
	goto_if_eq VAR_ASHEN_FISH, 0, AshenJournal_Ch6Skip18
	dynmultipush AshenJournal_Text_Ch6E18, 18
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip18:
	goto_if_eq VAR_ASHEN_GAUNTLET, 0, AshenJournal_Ch6Skip19
	dynmultipush AshenJournal_Text_Ch6E19, 19
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip19:
	goto_if_eq VAR_ASHEN_EXHIBITS, 0, AshenJournal_Ch6Skip20
	dynmultipush AshenJournal_Text_Ch6E20, 20
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip20:
	goto_if_eq VAR_ASHEN_CHALLENGE_WINS, 0, AshenJournal_Ch6Skip21
	dynmultipush AshenJournal_Text_Ch6E21, 21
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip21:
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip22
	dynmultipush AshenJournal_Text_Ch6E22, 22
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip22:
	goto_if_eq VAR_ASHEN_FOSSILS, 0, AshenJournal_Ch6Skip23
	dynmultipush AshenJournal_Text_Ch6E23, 23
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip23:
	goto_if_eq VAR_ASHEN_CLOCKS, 0, AshenJournal_Ch6Skip24
	dynmultipush AshenJournal_Text_Ch6E24, 24
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip24:
	goto_if_eq VAR_ASHEN_WANTED, 0, AshenJournal_Ch6Skip25
	dynmultipush AshenJournal_Text_Ch6E25, 25
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip25:
	goto_if_eq VAR_ASHEN_RAID_WINS, 0, AshenJournal_Ch6Skip26
	dynmultipush AshenJournal_Text_Ch6E26, 26
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip26:
	goto_if_eq VAR_ASHEN_MURAL, 0, AshenJournal_Ch6Skip27
	dynmultipush AshenJournal_Text_Ch6E27, 27
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip27:
	goto_if_eq VAR_ASHEN_WEATHER, 0, AshenJournal_Ch6Skip28
	dynmultipush AshenJournal_Text_Ch6E28, 28
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip28:
	goto_if_eq VAR_ASHEN_RECIPES, 0, AshenJournal_Ch6Skip29
	dynmultipush AshenJournal_Text_Ch6E29, 29
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip29:
	goto_if_eq VAR_ASHEN_SCHOOL, 0, AshenJournal_Ch6Skip30
	dynmultipush AshenJournal_Text_Ch6E30, 30
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip30:
	goto_if_eq VAR_ASHEN_CREW, 0, AshenJournal_Ch6Skip31
	dynmultipush AshenJournal_Text_Ch6E31, 31
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip31:
	goto_if_eq VAR_ASHEN_BARTER, 0, AshenJournal_Ch6Skip32
	dynmultipush AshenJournal_Text_Ch6E32, 32
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip32:
	goto_if_eq VAR_ASHEN_ARCHIVE, 0, AshenJournal_Ch6Skip33
	dynmultipush AshenJournal_Text_Ch6E33, 33
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip33:
	goto_if_eq VAR_ASHEN_FACTIONS, 0, AshenJournal_Ch6Skip34
	dynmultipush AshenJournal_Text_Ch6E34, 34
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip34:
	goto_if_lt VAR_ASHEN_STORY, 23, AshenJournal_Ch6Skip35
	dynmultipush AshenJournal_Text_Ch6E35, 35
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip35:
	goto_if_lt VAR_ASHEN_STORY, 4, AshenJournal_Ch6Skip36
	dynmultipush AshenJournal_Text_Ch6E36, 36
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip36:
	special AshenWynneNotesReadable
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Skip37
	dynmultipush AshenJournal_Text_Ch6E37, 37
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip37:
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE AshenJournal_Ch6Skip38
	dynmultipush AshenJournal_Text_Ch6E38, 38
	addvar VAR_0x8009, 1
AshenJournal_Ch6Skip38:
	goto_if_eq VAR_0x8009, 0, AshenJournal_Empty
	message AshenJournal_Text_Ch6
	waitmessage
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_Ch6Read0
	goto_if_eq VAR_RESULT, 1, AshenJournal_Ch6Read1
	goto_if_eq VAR_RESULT, 2, AshenJournal_Ch6Read2
	goto_if_eq VAR_RESULT, 3, AshenJournal_Ch6Read3
	goto_if_eq VAR_RESULT, 4, AshenJournal_Ch6Read4
	goto_if_eq VAR_RESULT, 5, AshenJournal_Ch6Read5
	goto_if_eq VAR_RESULT, 6, AshenJournal_Ch6Read6
	goto_if_eq VAR_RESULT, 7, AshenJournal_Ch6Read7
	goto_if_eq VAR_RESULT, 8, AshenJournal_Ch6Read8
	goto_if_eq VAR_RESULT, 9, AshenJournal_Ch6Read9
	goto_if_eq VAR_RESULT, 10, AshenJournal_Ch6Read10
	goto_if_eq VAR_RESULT, 11, AshenJournal_Ch6Read11
	goto_if_eq VAR_RESULT, 12, AshenJournal_Ch6Read12
	goto_if_eq VAR_RESULT, 13, AshenJournal_Ch6Read13
	goto_if_eq VAR_RESULT, 14, AshenJournal_Ch6Read14
	goto_if_eq VAR_RESULT, 15, AshenJournal_Ch6Read15
	goto_if_eq VAR_RESULT, 16, AshenJournal_Ch6Read16
	goto_if_eq VAR_RESULT, 17, AshenJournal_Ch6Read17
	goto_if_eq VAR_RESULT, 18, AshenJournal_Ch6Read18
	goto_if_eq VAR_RESULT, 19, AshenJournal_Ch6Read19
	goto_if_eq VAR_RESULT, 20, AshenJournal_Ch6Read20
	goto_if_eq VAR_RESULT, 21, AshenJournal_Ch6Read21
	goto_if_eq VAR_RESULT, 22, AshenJournal_Ch6Read22
	goto_if_eq VAR_RESULT, 23, AshenJournal_Ch6Read23
	goto_if_eq VAR_RESULT, 24, AshenJournal_Ch6Read24
	goto_if_eq VAR_RESULT, 25, AshenJournal_Ch6Read25
	goto_if_eq VAR_RESULT, 26, AshenJournal_Ch6Read26
	goto_if_eq VAR_RESULT, 27, AshenJournal_Ch6Read27
	goto_if_eq VAR_RESULT, 28, AshenJournal_Ch6Read28
	goto_if_eq VAR_RESULT, 29, AshenJournal_Ch6Read29
	goto_if_eq VAR_RESULT, 30, AshenJournal_Ch6Read30
	goto_if_eq VAR_RESULT, 31, AshenJournal_Ch6Read31
	goto_if_eq VAR_RESULT, 32, AshenJournal_Ch6Read32
	goto_if_eq VAR_RESULT, 33, AshenJournal_Ch6Read33
	goto_if_eq VAR_RESULT, 34, AshenJournal_Ch6Read34
	goto_if_eq VAR_RESULT, 35, AshenJournal_Ch6Read35
	goto_if_eq VAR_RESULT, 36, AshenJournal_Ch6Read36
	goto_if_eq VAR_RESULT, 37, AshenJournal_Ch6Read37
	goto_if_eq VAR_RESULT, 38, AshenJournal_Ch6Read38
	goto AshenJournal_Chapters

AshenJournal_Ch6Read0::
	setvar VAR_0x8004, 0
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N0, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read1::
	setvar VAR_0x8004, 1
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N1, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read2::
	setvar VAR_0x8004, 2
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N2, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read3::
	setvar VAR_0x8004, 3
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N3, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read4::
	setvar VAR_0x8004, 4
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N4, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read5::
	setvar VAR_0x8004, 5
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N5, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read6::
	setvar VAR_0x8004, 6
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N6, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read7::
	setvar VAR_0x8004, 7
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N7, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read8::
	setvar VAR_0x8004, 8
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N8, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read9::
	setvar VAR_0x8004, 9
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N9, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read10::
	setvar VAR_0x8004, 10
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N10, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read11::
	setvar VAR_0x8004, 11
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N11, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read12::
	setvar VAR_0x8004, 13
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N12, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read13::
	setvar VAR_0x8004, 14
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N13, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read14::
	setvar VAR_0x8004, 15
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N14, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read15::
	setvar VAR_0x8004, 16
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N15, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read16::
	setvar VAR_0x8004, 17
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N16, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read17::
	setvar VAR_0x8004, 18
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N17, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read18::
	special AshenFishRecord
	msgbox AshenJournal_Text_Ch6N18, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read19::
	special AshenGauntletBest
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N19, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read20::
	setvar VAR_0x8004, 19
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N20, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read21::
	buffernumberstring STR_VAR_1, VAR_ASHEN_CHALLENGE_WINS
	msgbox AshenJournal_Text_Ch6N21, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read22::
	setvar VAR_0x8004, 20
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N22, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read23::
	setvar VAR_0x8004, 21
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N23, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read24::
	setvar VAR_0x8004, 22
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N24, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read25::
	setvar VAR_0x8004, 23
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N25, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read26::
	buffernumberstring STR_VAR_1, VAR_ASHEN_RAID_WINS
	msgbox AshenJournal_Text_Ch6N26, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read27::
	setvar VAR_0x8004, 28
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N27, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read28::
	setvar VAR_0x8004, 27
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N28, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read29::
	setvar VAR_0x8004, 26
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N29, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read30::
	setvar VAR_0x8004, 25
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N30, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read31::
	setvar VAR_0x8004, 24
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N31, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read32::
	setvar VAR_0x8004, 12
	special AshenLedgerCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N32, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read33::
	special AshenArchiveClues
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N33, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read34::
	special AshenFactionsBuffer
	msgbox AshenJournal_Text_Ch6N34, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read35::
	special AshenChoirBuffer
	msgbox AshenJournal_Text_Ch6N35, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read36::
	special AshenSuspicionBuffer
	msgbox AshenJournal_Text_Ch6N36, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read37::
	special AshenWynneNotesReadable
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N37, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Ch6Read38::
	special AshenNewcomersCaught
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenJournal_Text_Ch6N38, MSGBOX_DEFAULT
	goto AshenJournal_Ch6

AshenJournal_Empty::
	msgbox AshenJournal_Text_Empty, MSGBOX_DEFAULT
	goto AshenJournal_Chapters

AshenJournal_Medals::
	special AshenMedalCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	message AshenJournal_Text_MedalsOpen
	waitmessage
	setvar VAR_0x8004, 0
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock0
	dynmultipush AshenJournal_Text_Medal0, 0
	goto AshenJournal_MedalNext0
AshenJournal_MedalLock0:
	dynmultipush AshenJournal_Text_MedalLocked, 100
AshenJournal_MedalNext0:
	setvar VAR_0x8004, 1
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock1
	dynmultipush AshenJournal_Text_Medal1, 1
	goto AshenJournal_MedalNext1
AshenJournal_MedalLock1:
	dynmultipush AshenJournal_Text_MedalLocked, 101
AshenJournal_MedalNext1:
	setvar VAR_0x8004, 2
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock2
	dynmultipush AshenJournal_Text_Medal2, 2
	goto AshenJournal_MedalNext2
AshenJournal_MedalLock2:
	dynmultipush AshenJournal_Text_MedalLocked, 102
AshenJournal_MedalNext2:
	setvar VAR_0x8004, 3
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock3
	dynmultipush AshenJournal_Text_Medal3, 3
	goto AshenJournal_MedalNext3
AshenJournal_MedalLock3:
	dynmultipush AshenJournal_Text_MedalLocked, 103
AshenJournal_MedalNext3:
	setvar VAR_0x8004, 4
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock4
	dynmultipush AshenJournal_Text_Medal4, 4
	goto AshenJournal_MedalNext4
AshenJournal_MedalLock4:
	dynmultipush AshenJournal_Text_MedalLocked, 104
AshenJournal_MedalNext4:
	setvar VAR_0x8004, 5
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock5
	dynmultipush AshenJournal_Text_Medal5, 5
	goto AshenJournal_MedalNext5
AshenJournal_MedalLock5:
	dynmultipush AshenJournal_Text_MedalLocked, 105
AshenJournal_MedalNext5:
	setvar VAR_0x8004, 6
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock6
	dynmultipush AshenJournal_Text_Medal6, 6
	goto AshenJournal_MedalNext6
AshenJournal_MedalLock6:
	dynmultipush AshenJournal_Text_MedalLocked, 106
AshenJournal_MedalNext6:
	setvar VAR_0x8004, 7
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock7
	dynmultipush AshenJournal_Text_Medal7, 7
	goto AshenJournal_MedalNext7
AshenJournal_MedalLock7:
	dynmultipush AshenJournal_Text_MedalLocked, 107
AshenJournal_MedalNext7:
	setvar VAR_0x8004, 8
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock8
	dynmultipush AshenJournal_Text_Medal8, 8
	goto AshenJournal_MedalNext8
AshenJournal_MedalLock8:
	dynmultipush AshenJournal_Text_MedalLocked, 108
AshenJournal_MedalNext8:
	setvar VAR_0x8004, 9
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock9
	dynmultipush AshenJournal_Text_Medal9, 9
	goto AshenJournal_MedalNext9
AshenJournal_MedalLock9:
	dynmultipush AshenJournal_Text_MedalLocked, 109
AshenJournal_MedalNext9:
	setvar VAR_0x8004, 10
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock10
	dynmultipush AshenJournal_Text_Medal10, 10
	goto AshenJournal_MedalNext10
AshenJournal_MedalLock10:
	dynmultipush AshenJournal_Text_MedalLocked, 110
AshenJournal_MedalNext10:
	setvar VAR_0x8004, 11
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock11
	dynmultipush AshenJournal_Text_Medal11, 11
	goto AshenJournal_MedalNext11
AshenJournal_MedalLock11:
	dynmultipush AshenJournal_Text_MedalLocked, 111
AshenJournal_MedalNext11:
	setvar VAR_0x8004, 12
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock12
	dynmultipush AshenJournal_Text_Medal12, 12
	goto AshenJournal_MedalNext12
AshenJournal_MedalLock12:
	dynmultipush AshenJournal_Text_MedalLocked, 112
AshenJournal_MedalNext12:
	setvar VAR_0x8004, 13
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock13
	dynmultipush AshenJournal_Text_Medal13, 13
	goto AshenJournal_MedalNext13
AshenJournal_MedalLock13:
	dynmultipush AshenJournal_Text_MedalLocked, 113
AshenJournal_MedalNext13:
	setvar VAR_0x8004, 14
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock14
	dynmultipush AshenJournal_Text_Medal14, 14
	goto AshenJournal_MedalNext14
AshenJournal_MedalLock14:
	dynmultipush AshenJournal_Text_MedalLocked, 114
AshenJournal_MedalNext14:
	setvar VAR_0x8004, 15
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock15
	dynmultipush AshenJournal_Text_Medal15, 15
	goto AshenJournal_MedalNext15
AshenJournal_MedalLock15:
	dynmultipush AshenJournal_Text_MedalLocked, 115
AshenJournal_MedalNext15:
	setvar VAR_0x8004, 16
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock16
	dynmultipush AshenJournal_Text_Medal16, 16
	goto AshenJournal_MedalNext16
AshenJournal_MedalLock16:
	dynmultipush AshenJournal_Text_MedalLocked, 116
AshenJournal_MedalNext16:
	setvar VAR_0x8004, 17
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock17
	dynmultipush AshenJournal_Text_Medal17, 17
	goto AshenJournal_MedalNext17
AshenJournal_MedalLock17:
	dynmultipush AshenJournal_Text_MedalLocked, 117
AshenJournal_MedalNext17:
	setvar VAR_0x8004, 18
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock18
	dynmultipush AshenJournal_Text_Medal18, 18
	goto AshenJournal_MedalNext18
AshenJournal_MedalLock18:
	dynmultipush AshenJournal_Text_MedalLocked, 118
AshenJournal_MedalNext18:
	setvar VAR_0x8004, 19
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock19
	dynmultipush AshenJournal_Text_Medal19, 19
	goto AshenJournal_MedalNext19
AshenJournal_MedalLock19:
	dynmultipush AshenJournal_Text_MedalLocked, 119
AshenJournal_MedalNext19:
	setvar VAR_0x8004, 20
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock20
	dynmultipush AshenJournal_Text_Medal20, 20
	goto AshenJournal_MedalNext20
AshenJournal_MedalLock20:
	dynmultipush AshenJournal_Text_MedalLocked, 120
AshenJournal_MedalNext20:
	setvar VAR_0x8004, 21
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock21
	dynmultipush AshenJournal_Text_Medal21, 21
	goto AshenJournal_MedalNext21
AshenJournal_MedalLock21:
	dynmultipush AshenJournal_Text_MedalLocked, 121
AshenJournal_MedalNext21:
	setvar VAR_0x8004, 22
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock22
	dynmultipush AshenJournal_Text_Medal22, 22
	goto AshenJournal_MedalNext22
AshenJournal_MedalLock22:
	dynmultipush AshenJournal_Text_MedalLocked, 122
AshenJournal_MedalNext22:
	setvar VAR_0x8004, 23
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock23
	dynmultipush AshenJournal_Text_Medal23, 23
	goto AshenJournal_MedalNext23
AshenJournal_MedalLock23:
	dynmultipush AshenJournal_Text_MedalLocked, 123
AshenJournal_MedalNext23:
	setvar VAR_0x8004, 24
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock24
	dynmultipush AshenJournal_Text_Medal24, 24
	goto AshenJournal_MedalNext24
AshenJournal_MedalLock24:
	dynmultipush AshenJournal_Text_MedalLocked, 124
AshenJournal_MedalNext24:
	setvar VAR_0x8004, 25
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock25
	dynmultipush AshenJournal_Text_Medal25, 25
	goto AshenJournal_MedalNext25
AshenJournal_MedalLock25:
	dynmultipush AshenJournal_Text_MedalLocked, 125
AshenJournal_MedalNext25:
	setvar VAR_0x8004, 26
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock26
	dynmultipush AshenJournal_Text_Medal26, 26
	goto AshenJournal_MedalNext26
AshenJournal_MedalLock26:
	dynmultipush AshenJournal_Text_MedalLocked, 126
AshenJournal_MedalNext26:
	setvar VAR_0x8004, 27
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock27
	dynmultipush AshenJournal_Text_Medal27, 27
	goto AshenJournal_MedalNext27
AshenJournal_MedalLock27:
	dynmultipush AshenJournal_Text_MedalLocked, 127
AshenJournal_MedalNext27:
	setvar VAR_0x8004, 28
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock28
	dynmultipush AshenJournal_Text_Medal28, 28
	goto AshenJournal_MedalNext28
AshenJournal_MedalLock28:
	dynmultipush AshenJournal_Text_MedalLocked, 128
AshenJournal_MedalNext28:
	setvar VAR_0x8004, 29
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock29
	dynmultipush AshenJournal_Text_Medal29, 29
	goto AshenJournal_MedalNext29
AshenJournal_MedalLock29:
	dynmultipush AshenJournal_Text_MedalLocked, 129
AshenJournal_MedalNext29:
	setvar VAR_0x8004, 30
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock30
	dynmultipush AshenJournal_Text_Medal30, 30
	goto AshenJournal_MedalNext30
AshenJournal_MedalLock30:
	dynmultipush AshenJournal_Text_MedalLocked, 130
AshenJournal_MedalNext30:
	setvar VAR_0x8004, 31
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock31
	dynmultipush AshenJournal_Text_Medal31, 31
	goto AshenJournal_MedalNext31
AshenJournal_MedalLock31:
	dynmultipush AshenJournal_Text_MedalLocked, 131
AshenJournal_MedalNext31:
	setvar VAR_0x8004, 32
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock32
	dynmultipush AshenJournal_Text_Medal32, 32
	goto AshenJournal_MedalNext32
AshenJournal_MedalLock32:
	dynmultipush AshenJournal_Text_MedalLocked, 132
AshenJournal_MedalNext32:
	setvar VAR_0x8004, 33
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock33
	dynmultipush AshenJournal_Text_Medal33, 33
	goto AshenJournal_MedalNext33
AshenJournal_MedalLock33:
	dynmultipush AshenJournal_Text_MedalLocked, 133
AshenJournal_MedalNext33:
	setvar VAR_0x8004, 34
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock34
	dynmultipush AshenJournal_Text_Medal34, 34
	goto AshenJournal_MedalNext34
AshenJournal_MedalLock34:
	dynmultipush AshenJournal_Text_MedalLocked, 134
AshenJournal_MedalNext34:
	setvar VAR_0x8004, 35
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock35
	dynmultipush AshenJournal_Text_Medal35, 35
	goto AshenJournal_MedalNext35
AshenJournal_MedalLock35:
	dynmultipush AshenJournal_Text_MedalLocked, 135
AshenJournal_MedalNext35:
	setvar VAR_0x8004, 36
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock36
	dynmultipush AshenJournal_Text_Medal36, 36
	goto AshenJournal_MedalNext36
AshenJournal_MedalLock36:
	dynmultipush AshenJournal_Text_MedalLocked, 136
AshenJournal_MedalNext36:
	setvar VAR_0x8004, 37
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock37
	dynmultipush AshenJournal_Text_Medal37, 37
	goto AshenJournal_MedalNext37
AshenJournal_MedalLock37:
	dynmultipush AshenJournal_Text_MedalLocked, 137
AshenJournal_MedalNext37:
	setvar VAR_0x8004, 38
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock38
	dynmultipush AshenJournal_Text_Medal38, 38
	goto AshenJournal_MedalNext38
AshenJournal_MedalLock38:
	dynmultipush AshenJournal_Text_MedalLocked, 138
AshenJournal_MedalNext38:
	setvar VAR_0x8004, 39
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock39
	dynmultipush AshenJournal_Text_Medal39, 39
	goto AshenJournal_MedalNext39
AshenJournal_MedalLock39:
	dynmultipush AshenJournal_Text_MedalLocked, 139
AshenJournal_MedalNext39:
	setvar VAR_0x8004, 40
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock40
	dynmultipush AshenJournal_Text_Medal40, 40
	goto AshenJournal_MedalNext40
AshenJournal_MedalLock40:
	dynmultipush AshenJournal_Text_MedalLocked, 140
AshenJournal_MedalNext40:
	setvar VAR_0x8004, 41
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock41
	dynmultipush AshenJournal_Text_Medal41, 41
	goto AshenJournal_MedalNext41
AshenJournal_MedalLock41:
	dynmultipush AshenJournal_Text_MedalLocked, 141
AshenJournal_MedalNext41:
	setvar VAR_0x8004, 42
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock42
	dynmultipush AshenJournal_Text_Medal42, 42
	goto AshenJournal_MedalNext42
AshenJournal_MedalLock42:
	dynmultipush AshenJournal_Text_MedalLocked, 142
AshenJournal_MedalNext42:
	setvar VAR_0x8004, 43
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock43
	dynmultipush AshenJournal_Text_Medal43, 43
	goto AshenJournal_MedalNext43
AshenJournal_MedalLock43:
	dynmultipush AshenJournal_Text_MedalLocked, 143
AshenJournal_MedalNext43:
	setvar VAR_0x8004, 44
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock44
	dynmultipush AshenJournal_Text_Medal44, 44
	goto AshenJournal_MedalNext44
AshenJournal_MedalLock44:
	dynmultipush AshenJournal_Text_MedalLocked, 144
AshenJournal_MedalNext44:
	setvar VAR_0x8004, 45
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock45
	dynmultipush AshenJournal_Text_Medal45, 45
	goto AshenJournal_MedalNext45
AshenJournal_MedalLock45:
	dynmultipush AshenJournal_Text_MedalLocked, 145
AshenJournal_MedalNext45:
	setvar VAR_0x8004, 46
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock46
	dynmultipush AshenJournal_Text_Medal46, 46
	goto AshenJournal_MedalNext46
AshenJournal_MedalLock46:
	dynmultipush AshenJournal_Text_MedalLocked, 146
AshenJournal_MedalNext46:
	setvar VAR_0x8004, 47
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock47
	dynmultipush AshenJournal_Text_Medal47, 47
	goto AshenJournal_MedalNext47
AshenJournal_MedalLock47:
	dynmultipush AshenJournal_Text_MedalLocked, 147
AshenJournal_MedalNext47:
	setvar VAR_0x8004, 48
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock48
	dynmultipush AshenJournal_Text_Medal48, 48
	goto AshenJournal_MedalNext48
AshenJournal_MedalLock48:
	dynmultipush AshenJournal_Text_MedalLocked, 148
AshenJournal_MedalNext48:
	setvar VAR_0x8004, 49
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock49
	dynmultipush AshenJournal_Text_Medal49, 49
	goto AshenJournal_MedalNext49
AshenJournal_MedalLock49:
	dynmultipush AshenJournal_Text_MedalLocked, 149
AshenJournal_MedalNext49:
	setvar VAR_0x8004, 50
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock50
	dynmultipush AshenJournal_Text_Medal50, 50
	goto AshenJournal_MedalNext50
AshenJournal_MedalLock50:
	dynmultipush AshenJournal_Text_MedalLocked, 150
AshenJournal_MedalNext50:
	setvar VAR_0x8004, 51
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock51
	dynmultipush AshenJournal_Text_Medal51, 51
	goto AshenJournal_MedalNext51
AshenJournal_MedalLock51:
	dynmultipush AshenJournal_Text_MedalLocked, 151
AshenJournal_MedalNext51:
	setvar VAR_0x8004, 52
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock52
	dynmultipush AshenJournal_Text_Medal52, 52
	goto AshenJournal_MedalNext52
AshenJournal_MedalLock52:
	dynmultipush AshenJournal_Text_MedalLocked, 152
AshenJournal_MedalNext52:
	setvar VAR_0x8004, 53
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock53
	dynmultipush AshenJournal_Text_Medal53, 53
	goto AshenJournal_MedalNext53
AshenJournal_MedalLock53:
	dynmultipush AshenJournal_Text_MedalLocked, 153
AshenJournal_MedalNext53:
	setvar VAR_0x8004, 54
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock54
	dynmultipush AshenJournal_Text_Medal54, 54
	goto AshenJournal_MedalNext54
AshenJournal_MedalLock54:
	dynmultipush AshenJournal_Text_MedalLocked, 154
AshenJournal_MedalNext54:
	setvar VAR_0x8004, 55
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock55
	dynmultipush AshenJournal_Text_Medal55, 55
	goto AshenJournal_MedalNext55
AshenJournal_MedalLock55:
	dynmultipush AshenJournal_Text_MedalLocked, 155
AshenJournal_MedalNext55:
	setvar VAR_0x8004, 56
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock56
	dynmultipush AshenJournal_Text_Medal56, 56
	goto AshenJournal_MedalNext56
AshenJournal_MedalLock56:
	dynmultipush AshenJournal_Text_MedalLocked, 156
AshenJournal_MedalNext56:
	setvar VAR_0x8004, 57
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock57
	dynmultipush AshenJournal_Text_Medal57, 57
	goto AshenJournal_MedalNext57
AshenJournal_MedalLock57:
	dynmultipush AshenJournal_Text_MedalLocked, 157
AshenJournal_MedalNext57:
	setvar VAR_0x8004, 58
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock58
	dynmultipush AshenJournal_Text_Medal58, 58
	goto AshenJournal_MedalNext58
AshenJournal_MedalLock58:
	dynmultipush AshenJournal_Text_MedalLocked, 158
AshenJournal_MedalNext58:
	setvar VAR_0x8004, 59
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock59
	dynmultipush AshenJournal_Text_Medal59, 59
	goto AshenJournal_MedalNext59
AshenJournal_MedalLock59:
	dynmultipush AshenJournal_Text_MedalLocked, 159
AshenJournal_MedalNext59:
	setvar VAR_0x8004, 60
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock60
	dynmultipush AshenJournal_Text_Medal60, 60
	goto AshenJournal_MedalNext60
AshenJournal_MedalLock60:
	dynmultipush AshenJournal_Text_MedalLocked, 160
AshenJournal_MedalNext60:
	setvar VAR_0x8004, 61
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock61
	dynmultipush AshenJournal_Text_Medal61, 61
	goto AshenJournal_MedalNext61
AshenJournal_MedalLock61:
	dynmultipush AshenJournal_Text_MedalLocked, 161
AshenJournal_MedalNext61:
	setvar VAR_0x8004, 62
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock62
	dynmultipush AshenJournal_Text_Medal62, 62
	goto AshenJournal_MedalNext62
AshenJournal_MedalLock62:
	dynmultipush AshenJournal_Text_MedalLocked, 162
AshenJournal_MedalNext62:
	setvar VAR_0x8004, 63
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock63
	dynmultipush AshenJournal_Text_Medal63, 63
	goto AshenJournal_MedalNext63
AshenJournal_MedalLock63:
	dynmultipush AshenJournal_Text_MedalLocked, 163
AshenJournal_MedalNext63:
	setvar VAR_0x8004, 64
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock64
	dynmultipush AshenJournal_Text_Medal64, 64
	goto AshenJournal_MedalNext64
AshenJournal_MedalLock64:
	dynmultipush AshenJournal_Text_MedalLocked, 164
AshenJournal_MedalNext64:
	setvar VAR_0x8004, 65
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock65
	dynmultipush AshenJournal_Text_Medal65, 65
	goto AshenJournal_MedalNext65
AshenJournal_MedalLock65:
	dynmultipush AshenJournal_Text_MedalLocked, 165
AshenJournal_MedalNext65:
	setvar VAR_0x8004, 66
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock66
	dynmultipush AshenJournal_Text_Medal66, 66
	goto AshenJournal_MedalNext66
AshenJournal_MedalLock66:
	dynmultipush AshenJournal_Text_MedalLocked, 166
AshenJournal_MedalNext66:
	setvar VAR_0x8004, 67
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock67
	dynmultipush AshenJournal_Text_Medal67, 67
	goto AshenJournal_MedalNext67
AshenJournal_MedalLock67:
	dynmultipush AshenJournal_Text_MedalLocked, 167
AshenJournal_MedalNext67:
	setvar VAR_0x8004, 68
	special AshenMedalTest
	goto_if_eq VAR_RESULT, FALSE, AshenJournal_MedalLock68
	dynmultipush AshenJournal_Text_Medal68, 68
	goto AshenJournal_MedalNext68
AshenJournal_MedalLock68:
	dynmultipush AshenJournal_Text_MedalLocked, 168
AshenJournal_MedalNext68:
	dynmultipush AshenJournal_Text_Back, 99
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 0, AshenJournal_MedalRead0
	goto_if_eq VAR_RESULT, 100, AshenJournal_MedalHint0
	goto_if_eq VAR_RESULT, 1, AshenJournal_MedalRead1
	goto_if_eq VAR_RESULT, 101, AshenJournal_MedalHint1
	goto_if_eq VAR_RESULT, 2, AshenJournal_MedalRead2
	goto_if_eq VAR_RESULT, 102, AshenJournal_MedalHint2
	goto_if_eq VAR_RESULT, 3, AshenJournal_MedalRead3
	goto_if_eq VAR_RESULT, 103, AshenJournal_MedalHint3
	goto_if_eq VAR_RESULT, 4, AshenJournal_MedalRead4
	goto_if_eq VAR_RESULT, 104, AshenJournal_MedalHint4
	goto_if_eq VAR_RESULT, 5, AshenJournal_MedalRead5
	goto_if_eq VAR_RESULT, 105, AshenJournal_MedalHint5
	goto_if_eq VAR_RESULT, 6, AshenJournal_MedalRead6
	goto_if_eq VAR_RESULT, 106, AshenJournal_MedalHint6
	goto_if_eq VAR_RESULT, 7, AshenJournal_MedalRead7
	goto_if_eq VAR_RESULT, 107, AshenJournal_MedalHint7
	goto_if_eq VAR_RESULT, 8, AshenJournal_MedalRead8
	goto_if_eq VAR_RESULT, 108, AshenJournal_MedalHint8
	goto_if_eq VAR_RESULT, 9, AshenJournal_MedalRead9
	goto_if_eq VAR_RESULT, 109, AshenJournal_MedalHint9
	goto_if_eq VAR_RESULT, 10, AshenJournal_MedalRead10
	goto_if_eq VAR_RESULT, 110, AshenJournal_MedalHint10
	goto_if_eq VAR_RESULT, 11, AshenJournal_MedalRead11
	goto_if_eq VAR_RESULT, 111, AshenJournal_MedalHint11
	goto_if_eq VAR_RESULT, 12, AshenJournal_MedalRead12
	goto_if_eq VAR_RESULT, 112, AshenJournal_MedalHint12
	goto_if_eq VAR_RESULT, 13, AshenJournal_MedalRead13
	goto_if_eq VAR_RESULT, 113, AshenJournal_MedalHint13
	goto_if_eq VAR_RESULT, 14, AshenJournal_MedalRead14
	goto_if_eq VAR_RESULT, 114, AshenJournal_MedalHint14
	goto_if_eq VAR_RESULT, 15, AshenJournal_MedalRead15
	goto_if_eq VAR_RESULT, 115, AshenJournal_MedalHint15
	goto_if_eq VAR_RESULT, 16, AshenJournal_MedalRead16
	goto_if_eq VAR_RESULT, 116, AshenJournal_MedalHint16
	goto_if_eq VAR_RESULT, 17, AshenJournal_MedalRead17
	goto_if_eq VAR_RESULT, 117, AshenJournal_MedalHint17
	goto_if_eq VAR_RESULT, 18, AshenJournal_MedalRead18
	goto_if_eq VAR_RESULT, 118, AshenJournal_MedalHint18
	goto_if_eq VAR_RESULT, 19, AshenJournal_MedalRead19
	goto_if_eq VAR_RESULT, 119, AshenJournal_MedalHint19
	goto_if_eq VAR_RESULT, 20, AshenJournal_MedalRead20
	goto_if_eq VAR_RESULT, 120, AshenJournal_MedalHint20
	goto_if_eq VAR_RESULT, 21, AshenJournal_MedalRead21
	goto_if_eq VAR_RESULT, 121, AshenJournal_MedalHint21
	goto_if_eq VAR_RESULT, 22, AshenJournal_MedalRead22
	goto_if_eq VAR_RESULT, 122, AshenJournal_MedalHint22
	goto_if_eq VAR_RESULT, 23, AshenJournal_MedalRead23
	goto_if_eq VAR_RESULT, 123, AshenJournal_MedalHint23
	goto_if_eq VAR_RESULT, 24, AshenJournal_MedalRead24
	goto_if_eq VAR_RESULT, 124, AshenJournal_MedalHint24
	goto_if_eq VAR_RESULT, 25, AshenJournal_MedalRead25
	goto_if_eq VAR_RESULT, 125, AshenJournal_MedalHint25
	goto_if_eq VAR_RESULT, 26, AshenJournal_MedalRead26
	goto_if_eq VAR_RESULT, 126, AshenJournal_MedalHint26
	goto_if_eq VAR_RESULT, 27, AshenJournal_MedalRead27
	goto_if_eq VAR_RESULT, 127, AshenJournal_MedalHint27
	goto_if_eq VAR_RESULT, 28, AshenJournal_MedalRead28
	goto_if_eq VAR_RESULT, 128, AshenJournal_MedalHint28
	goto_if_eq VAR_RESULT, 29, AshenJournal_MedalRead29
	goto_if_eq VAR_RESULT, 129, AshenJournal_MedalHint29
	goto_if_eq VAR_RESULT, 30, AshenJournal_MedalRead30
	goto_if_eq VAR_RESULT, 130, AshenJournal_MedalHint30
	goto_if_eq VAR_RESULT, 31, AshenJournal_MedalRead31
	goto_if_eq VAR_RESULT, 131, AshenJournal_MedalHint31
	goto_if_eq VAR_RESULT, 32, AshenJournal_MedalRead32
	goto_if_eq VAR_RESULT, 132, AshenJournal_MedalHint32
	goto_if_eq VAR_RESULT, 33, AshenJournal_MedalRead33
	goto_if_eq VAR_RESULT, 133, AshenJournal_MedalHint33
	goto_if_eq VAR_RESULT, 34, AshenJournal_MedalRead34
	goto_if_eq VAR_RESULT, 134, AshenJournal_MedalHint34
	goto_if_eq VAR_RESULT, 35, AshenJournal_MedalRead35
	goto_if_eq VAR_RESULT, 135, AshenJournal_MedalHint35
	goto_if_eq VAR_RESULT, 36, AshenJournal_MedalRead36
	goto_if_eq VAR_RESULT, 136, AshenJournal_MedalHint36
	goto_if_eq VAR_RESULT, 37, AshenJournal_MedalRead37
	goto_if_eq VAR_RESULT, 137, AshenJournal_MedalHint37
	goto_if_eq VAR_RESULT, 38, AshenJournal_MedalRead38
	goto_if_eq VAR_RESULT, 138, AshenJournal_MedalHint38
	goto_if_eq VAR_RESULT, 39, AshenJournal_MedalRead39
	goto_if_eq VAR_RESULT, 139, AshenJournal_MedalHint39
	goto_if_eq VAR_RESULT, 40, AshenJournal_MedalRead40
	goto_if_eq VAR_RESULT, 140, AshenJournal_MedalHint40
	goto_if_eq VAR_RESULT, 41, AshenJournal_MedalRead41
	goto_if_eq VAR_RESULT, 141, AshenJournal_MedalHint41
	goto_if_eq VAR_RESULT, 42, AshenJournal_MedalRead42
	goto_if_eq VAR_RESULT, 142, AshenJournal_MedalHint42
	goto_if_eq VAR_RESULT, 43, AshenJournal_MedalRead43
	goto_if_eq VAR_RESULT, 143, AshenJournal_MedalHint43
	goto_if_eq VAR_RESULT, 44, AshenJournal_MedalRead44
	goto_if_eq VAR_RESULT, 144, AshenJournal_MedalHint44
	goto_if_eq VAR_RESULT, 45, AshenJournal_MedalRead45
	goto_if_eq VAR_RESULT, 145, AshenJournal_MedalHint45
	goto_if_eq VAR_RESULT, 46, AshenJournal_MedalRead46
	goto_if_eq VAR_RESULT, 146, AshenJournal_MedalHint46
	goto_if_eq VAR_RESULT, 47, AshenJournal_MedalRead47
	goto_if_eq VAR_RESULT, 147, AshenJournal_MedalHint47
	goto_if_eq VAR_RESULT, 48, AshenJournal_MedalRead48
	goto_if_eq VAR_RESULT, 148, AshenJournal_MedalHint48
	goto_if_eq VAR_RESULT, 49, AshenJournal_MedalRead49
	goto_if_eq VAR_RESULT, 149, AshenJournal_MedalHint49
	goto_if_eq VAR_RESULT, 50, AshenJournal_MedalRead50
	goto_if_eq VAR_RESULT, 150, AshenJournal_MedalHint50
	goto_if_eq VAR_RESULT, 51, AshenJournal_MedalRead51
	goto_if_eq VAR_RESULT, 151, AshenJournal_MedalHint51
	goto_if_eq VAR_RESULT, 52, AshenJournal_MedalRead52
	goto_if_eq VAR_RESULT, 152, AshenJournal_MedalHint52
	goto_if_eq VAR_RESULT, 53, AshenJournal_MedalRead53
	goto_if_eq VAR_RESULT, 153, AshenJournal_MedalHint53
	goto_if_eq VAR_RESULT, 54, AshenJournal_MedalRead54
	goto_if_eq VAR_RESULT, 154, AshenJournal_MedalHint54
	goto_if_eq VAR_RESULT, 55, AshenJournal_MedalRead55
	goto_if_eq VAR_RESULT, 155, AshenJournal_MedalHint55
	goto_if_eq VAR_RESULT, 56, AshenJournal_MedalRead56
	goto_if_eq VAR_RESULT, 156, AshenJournal_MedalHint56
	goto_if_eq VAR_RESULT, 57, AshenJournal_MedalRead57
	goto_if_eq VAR_RESULT, 157, AshenJournal_MedalHint57
	goto_if_eq VAR_RESULT, 58, AshenJournal_MedalRead58
	goto_if_eq VAR_RESULT, 158, AshenJournal_MedalHint58
	goto_if_eq VAR_RESULT, 59, AshenJournal_MedalRead59
	goto_if_eq VAR_RESULT, 159, AshenJournal_MedalHint59
	goto_if_eq VAR_RESULT, 60, AshenJournal_MedalRead60
	goto_if_eq VAR_RESULT, 160, AshenJournal_MedalHint60
	goto_if_eq VAR_RESULT, 61, AshenJournal_MedalRead61
	goto_if_eq VAR_RESULT, 161, AshenJournal_MedalHint61
	goto_if_eq VAR_RESULT, 62, AshenJournal_MedalRead62
	goto_if_eq VAR_RESULT, 162, AshenJournal_MedalHint62
	goto_if_eq VAR_RESULT, 63, AshenJournal_MedalRead63
	goto_if_eq VAR_RESULT, 163, AshenJournal_MedalHint63
	goto_if_eq VAR_RESULT, 64, AshenJournal_MedalRead64
	goto_if_eq VAR_RESULT, 164, AshenJournal_MedalHint64
	goto_if_eq VAR_RESULT, 65, AshenJournal_MedalRead65
	goto_if_eq VAR_RESULT, 165, AshenJournal_MedalHint65
	goto_if_eq VAR_RESULT, 66, AshenJournal_MedalRead66
	goto_if_eq VAR_RESULT, 166, AshenJournal_MedalHint66
	goto_if_eq VAR_RESULT, 67, AshenJournal_MedalRead67
	goto_if_eq VAR_RESULT, 167, AshenJournal_MedalHint67
	goto_if_eq VAR_RESULT, 68, AshenJournal_MedalRead68
	goto_if_eq VAR_RESULT, 168, AshenJournal_MedalHint68
	goto AshenJournal_Chapters

AshenJournal_MedalRead0::
	msgbox AshenJournal_Text_MedalN0, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint0::
	msgbox AshenJournal_Text_MedalH0, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead1::
	msgbox AshenJournal_Text_MedalN1, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint1::
	msgbox AshenJournal_Text_MedalH1, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead2::
	msgbox AshenJournal_Text_MedalN2, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint2::
	msgbox AshenJournal_Text_MedalH2, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead3::
	msgbox AshenJournal_Text_MedalN3, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint3::
	msgbox AshenJournal_Text_MedalH3, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead4::
	msgbox AshenJournal_Text_MedalN4, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint4::
	msgbox AshenJournal_Text_MedalH4, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead5::
	msgbox AshenJournal_Text_MedalN5, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint5::
	msgbox AshenJournal_Text_MedalH5, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead6::
	msgbox AshenJournal_Text_MedalN6, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint6::
	msgbox AshenJournal_Text_MedalH6, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead7::
	msgbox AshenJournal_Text_MedalN7, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint7::
	msgbox AshenJournal_Text_MedalH7, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead8::
	msgbox AshenJournal_Text_MedalN8, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint8::
	msgbox AshenJournal_Text_MedalH8, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead9::
	msgbox AshenJournal_Text_MedalN9, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint9::
	msgbox AshenJournal_Text_MedalH9, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead10::
	msgbox AshenJournal_Text_MedalN10, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint10::
	msgbox AshenJournal_Text_MedalH10, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead11::
	msgbox AshenJournal_Text_MedalN11, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint11::
	msgbox AshenJournal_Text_MedalH11, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead12::
	msgbox AshenJournal_Text_MedalN12, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint12::
	msgbox AshenJournal_Text_MedalH12, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead13::
	msgbox AshenJournal_Text_MedalN13, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint13::
	msgbox AshenJournal_Text_MedalH13, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead14::
	msgbox AshenJournal_Text_MedalN14, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint14::
	msgbox AshenJournal_Text_MedalH14, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead15::
	msgbox AshenJournal_Text_MedalN15, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint15::
	msgbox AshenJournal_Text_MedalH15, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead16::
	msgbox AshenJournal_Text_MedalN16, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint16::
	msgbox AshenJournal_Text_MedalH16, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead17::
	msgbox AshenJournal_Text_MedalN17, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint17::
	msgbox AshenJournal_Text_MedalH17, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead18::
	msgbox AshenJournal_Text_MedalN18, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint18::
	msgbox AshenJournal_Text_MedalH18, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead19::
	msgbox AshenJournal_Text_MedalN19, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint19::
	msgbox AshenJournal_Text_MedalH19, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead20::
	msgbox AshenJournal_Text_MedalN20, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint20::
	msgbox AshenJournal_Text_MedalH20, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead21::
	msgbox AshenJournal_Text_MedalN21, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint21::
	msgbox AshenJournal_Text_MedalH21, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead22::
	msgbox AshenJournal_Text_MedalN22, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint22::
	msgbox AshenJournal_Text_MedalH22, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead23::
	msgbox AshenJournal_Text_MedalN23, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint23::
	msgbox AshenJournal_Text_MedalH23, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead24::
	msgbox AshenJournal_Text_MedalN24, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint24::
	msgbox AshenJournal_Text_MedalH24, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead25::
	msgbox AshenJournal_Text_MedalN25, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint25::
	msgbox AshenJournal_Text_MedalH25, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead26::
	msgbox AshenJournal_Text_MedalN26, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint26::
	msgbox AshenJournal_Text_MedalH26, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead27::
	msgbox AshenJournal_Text_MedalN27, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint27::
	msgbox AshenJournal_Text_MedalH27, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead28::
	msgbox AshenJournal_Text_MedalN28, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint28::
	msgbox AshenJournal_Text_MedalH28, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead29::
	msgbox AshenJournal_Text_MedalN29, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint29::
	msgbox AshenJournal_Text_MedalH29, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead30::
	msgbox AshenJournal_Text_MedalN30, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint30::
	msgbox AshenJournal_Text_MedalH30, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead31::
	msgbox AshenJournal_Text_MedalN31, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint31::
	msgbox AshenJournal_Text_MedalH31, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead32::
	msgbox AshenJournal_Text_MedalN32, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint32::
	msgbox AshenJournal_Text_MedalH32, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead33::
	msgbox AshenJournal_Text_MedalN33, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint33::
	msgbox AshenJournal_Text_MedalH33, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead34::
	msgbox AshenJournal_Text_MedalN34, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint34::
	msgbox AshenJournal_Text_MedalH34, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead35::
	msgbox AshenJournal_Text_MedalN35, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint35::
	msgbox AshenJournal_Text_MedalH35, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead36::
	msgbox AshenJournal_Text_MedalN36, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint36::
	msgbox AshenJournal_Text_MedalH36, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead37::
	msgbox AshenJournal_Text_MedalN37, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint37::
	msgbox AshenJournal_Text_MedalH37, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead38::
	msgbox AshenJournal_Text_MedalN38, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint38::
	msgbox AshenJournal_Text_MedalH38, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead39::
	msgbox AshenJournal_Text_MedalN39, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint39::
	msgbox AshenJournal_Text_MedalH39, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead40::
	msgbox AshenJournal_Text_MedalN40, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint40::
	msgbox AshenJournal_Text_MedalH40, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead41::
	msgbox AshenJournal_Text_MedalN41, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint41::
	msgbox AshenJournal_Text_MedalH41, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead42::
	msgbox AshenJournal_Text_MedalN42, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint42::
	msgbox AshenJournal_Text_MedalH42, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead43::
	msgbox AshenJournal_Text_MedalN43, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint43::
	msgbox AshenJournal_Text_MedalH43, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead44::
	msgbox AshenJournal_Text_MedalN44, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint44::
	msgbox AshenJournal_Text_MedalH44, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead45::
	msgbox AshenJournal_Text_MedalN45, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint45::
	msgbox AshenJournal_Text_MedalH45, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead46::
	msgbox AshenJournal_Text_MedalN46, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint46::
	msgbox AshenJournal_Text_MedalH46, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead47::
	msgbox AshenJournal_Text_MedalN47, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint47::
	msgbox AshenJournal_Text_MedalH47, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead48::
	msgbox AshenJournal_Text_MedalN48, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint48::
	msgbox AshenJournal_Text_MedalH48, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead49::
	msgbox AshenJournal_Text_MedalN49, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint49::
	msgbox AshenJournal_Text_MedalH49, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead50::
	msgbox AshenJournal_Text_MedalN50, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint50::
	msgbox AshenJournal_Text_MedalH50, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead51::
	msgbox AshenJournal_Text_MedalN51, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint51::
	msgbox AshenJournal_Text_MedalH51, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead52::
	msgbox AshenJournal_Text_MedalN52, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint52::
	msgbox AshenJournal_Text_MedalH52, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead53::
	msgbox AshenJournal_Text_MedalN53, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint53::
	msgbox AshenJournal_Text_MedalH53, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead54::
	msgbox AshenJournal_Text_MedalN54, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint54::
	msgbox AshenJournal_Text_MedalH54, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead55::
	msgbox AshenJournal_Text_MedalN55, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint55::
	msgbox AshenJournal_Text_MedalH55, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead56::
	msgbox AshenJournal_Text_MedalN56, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint56::
	msgbox AshenJournal_Text_MedalH56, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead57::
	msgbox AshenJournal_Text_MedalN57, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint57::
	msgbox AshenJournal_Text_MedalH57, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead58::
	msgbox AshenJournal_Text_MedalN58, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint58::
	msgbox AshenJournal_Text_MedalH58, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead59::
	msgbox AshenJournal_Text_MedalN59, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint59::
	msgbox AshenJournal_Text_MedalH59, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead60::
	msgbox AshenJournal_Text_MedalN60, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint60::
	msgbox AshenJournal_Text_MedalH60, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead61::
	msgbox AshenJournal_Text_MedalN61, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint61::
	msgbox AshenJournal_Text_MedalH61, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead62::
	msgbox AshenJournal_Text_MedalN62, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint62::
	msgbox AshenJournal_Text_MedalH62, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead63::
	msgbox AshenJournal_Text_MedalN63, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint63::
	msgbox AshenJournal_Text_MedalH63, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead64::
	msgbox AshenJournal_Text_MedalN64, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint64::
	msgbox AshenJournal_Text_MedalH64, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead65::
	msgbox AshenJournal_Text_MedalN65, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint65::
	msgbox AshenJournal_Text_MedalH65, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead66::
	msgbox AshenJournal_Text_MedalN66, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint66::
	msgbox AshenJournal_Text_MedalH66, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead67::
	msgbox AshenJournal_Text_MedalN67, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint67::
	msgbox AshenJournal_Text_MedalH67, MSGBOX_DEFAULT
	goto AshenJournal_Medals

AshenJournal_MedalRead68::
	msgbox AshenJournal_Text_MedalN68, MSGBOX_DEFAULT
	goto AshenJournal_Medals
AshenJournal_MedalHint68::
	msgbox AshenJournal_Text_MedalH68, MSGBOX_DEFAULT
	goto AshenJournal_Medals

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
	.string "the day before the ASHFALL.$"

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
	.string "up, nobody listening. Pancakes on\l"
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
	.string "maintenance records. One page\l"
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
	.string "nobody stopped him. Filed with\l"
	.string "the PRESS.$"

AshenJournal_Text_Ch1:
	.string "WITNESSES$"

AshenJournal_Text_Ch2E0:
	.string "Dad's ID$"

AshenJournal_Text_Ch2N0:
	.string "Found in the wrecked CORE SHUTTLE\n"
	.string "car in RUSTLINE: your dad's\l"
	.string "night-shift maintenance ID. “THEY\l"
	.string "KNEW” scratched on the back.$"

AshenJournal_Text_Ch2E1:
	.string "The vision$"

AshenJournal_Text_Ch2N1:
	.string "VESPER's reading: your mom at the\n"
	.string "console, trying to vent the CORE,\l"
	.string "and your dad following her down\l"
	.string "into the pit. The safeties locked\l"
	.string "under “the DIRECTOR'S KEY.”$"

AshenJournal_Text_Ch2E2:
	.string "Notebook page 1$"

AshenJournal_Text_Ch2N2:
	.string "A page from your mom's notebook,\n"
	.string "found in the shuttle wreck.$"

AshenJournal_Text_Ch2E3:
	.string "Notebook page 2$"

AshenJournal_Text_Ch2N3:
	.string "A page from your mom's notebook,\n"
	.string "found at the CORE's control\l"
	.string "housing.$"

AshenJournal_Text_Ch2E4:
	.string "Notebook page 3$"

AshenJournal_Text_Ch2N4:
	.string "A page from your mom's notebook,\n"
	.string "found in the SUNKEN INTAKE.$"

AshenJournal_Text_Ch2E5:
	.string "Notebook page 4$"

AshenJournal_Text_Ch2N5:
	.string "A page from your mom's notebook,\n"
	.string "found at the UNDERTOW berth.$"

AshenJournal_Text_Ch2E6:
	.string "The recorder$"

AshenJournal_Text_Ch2N6:
	.string "The CORE's control recorder,\n"
	.string "cemented into a HALCYON crate:\l"
	.string "your mom's last words, and the\l"
	.string "order that overrode them.$"

AshenJournal_Text_Ch2E7:
	.string "The desk letter$"

AshenJournal_Text_Ch2N7:
	.string "On the desk at home, 02:50 that\n"
	.string "night. The last thing your mom\l"
	.string "wrote.$"

AshenJournal_Text_Ch2:
	.string "THE NIGHT SHIFT$"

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
	.string "03:12, keyed by DIRECTOR'S KEY:\l"
	.string "A. THANE.$"

AshenJournal_Text_Ch3E3:
	.string "Renewal Plan$"

AshenJournal_Text_Ch3N3:
	.string "From the Director's desk: the\n"
	.string "CINDERHALL RENEWAL PLAN, dated\l"
	.string "six months before the ASHFALL.$"

AshenJournal_Text_Ch3E4:
	.string "Shuttle log$"

AshenJournal_Text_Ch3N4:
	.string "Nobody schedules maintenance for\n"
	.string "half past two in the morning.\l"
	.string "They cleared the line first.$"

AshenJournal_Text_Ch3E5:
	.string "Raw soil data$"

AshenJournal_Text_Ch3N5:
	.string "The KILN's WELLNESS OFFICE saw\n"
	.string "this reading. They signed\l"
	.string "something else.$"

AshenJournal_Text_Ch3E6:
	.string "Airspace order$"

AshenJournal_Text_Ch3N6:
	.string "That's an hour before 03:12.\n"
	.string "Someone cleared the sky before\l"
	.string "there was a fire to fly over.$"

AshenJournal_Text_Ch3E7:
	.string "Siren grid$"

AshenJournal_Text_Ch3N7:
	.string "The sirens didn't fail. They were\n"
	.string "switched off, an hour early, from\l"
	.string "this floor.$"

AshenJournal_Text_Ch3E8:
	.string "Spire feed$"

AshenJournal_Text_Ch3N8:
	.string "The CORE never went dark. It's\n"
	.string "still feeding the SPIRE. And\l"
	.string "something down there is still\l"
	.string "being kept in.$"

AshenJournal_Text_Ch3E9:
	.string "Deep outfall$"

AshenJournal_Text_Ch3N9:
	.string "HALCYON drained the swamp to keep\n"
	.string "whatever sleeps in the CORE\l"
	.string "asleep.$"

AshenJournal_Text_Ch3E10:
	.string "Thane's letter$"

AshenJournal_Text_Ch3N10:
	.string "Unsent, in the THANE RESIDENCE.\n"
	.string "Addressed to MARA.$"

AshenJournal_Text_Ch3:
	.string "HALCYON PAPERS$"

AshenJournal_Text_Ch4E0:
	.string "RIVETPUP$"

AshenJournal_Text_Ch4N0:
	.string "POKéDEX entry restored from the\n"
	.string "shuttle log. HALCYON had it as:\l"
	.string "“rail scavenger, harmless. Feeds\l"
	.string "on scrap left when the line\l"
	.string "closed for routine upgrades. No\l"
	.string "link to the INCIDENT.”$"

AshenJournal_Text_Ch4E1:
	.string "STRAWISP$"

AshenJournal_Text_Ch4N1:
	.string "POKéDEX entry restored from the\n"
	.string "raw soil data. HALCYON had it as:\l"
	.string "“straw spirit. Its smoulder dates\l"
	.string "from a BRUSH FIRE on WITHERED\l"
	.string "WALK. Soil tests normal. The\l"
	.string "fields may be replanted.”$"

AshenJournal_Text_Ch4E2:
	.string "MOURNAVEN$"

AshenJournal_Text_Ch4N2:
	.string "POKéDEX entry restored from the\n"
	.string "airspace order. HALCYON had it\l"
	.string "as: “carrion crow, drawn to\l"
	.string "memorial sites. Flocks were\l"
	.string "grounded by smoke after the\l"
	.string "INCIDENT. A nuisance. Do not\l"
	.string "feed.”$"

AshenJournal_Text_Ch4E3:
	.string "KLAXOWL$"

AshenJournal_Text_Ch4N3:
	.string "POKéDEX entry restored from the\n"
	.string "siren grid. HALCYON had it as:\l"
	.string "“horned owl. Its call mimics\l"
	.string "civil sirens. Tales of it calling\l"
	.string "the night of the INCIDENT are\l"
	.string "unreliable. Do not repeat them.”$"

AshenJournal_Text_Ch4E4:
	.string "HEARTHULK$"

AshenJournal_Text_Ch4N4:
	.string "POKéDEX entry restored from the\n"
	.string "spire feed. HALCYON had it as:\l"
	.string "“stone warden, a relic of the old\l"
	.string "CORE plant. The CORE is fully\l"
	.string "shut down. Specimens are inert\l"
	.string "and no danger to anyone.”$"

AshenJournal_Text_Ch4E5:
	.string "NEWTRON$"

AshenJournal_Text_Ch4N5:
	.string "POKéDEX entry restored from the\n"
	.string "deep outfall. HALCYON had it as:\l"
	.string "“cold newt, native to MIREWOOD's\l"
	.string "marsh. Water there meets every\l"
	.string "standard. Report any sighting\l"
	.string "near the PUMP HOUSE.”$"

AshenJournal_Text_Ch4:
	.string "UNREDACTED LOG$"

AshenJournal_Text_Ch5E0:
	.string "Chalk lists$"

AshenJournal_Text_Ch5N0:
	.string "Lists of the dead chalked on\n"
	.string "walls across the burn zone. You\l"
	.string "have copied {STR_VAR_1} of the\l"
	.string "twelve.$"

AshenJournal_Text_Ch5:
	.string "THE NAMES$"

AshenJournal_Text_Ch6E0:
	.string "THE LAST POST$"

AshenJournal_Text_Ch6N0:
	.string "{STR_VAR_1} of GALE's 7 letters\n"
	.string "delivered.$"

AshenJournal_Text_Ch6E1:
	.string "THE STRAYS$"

AshenJournal_Text_Ch6N1:
	.string "{STR_VAR_1} of BRIGID's 6 strays\n"
	.string "tagged and sent home.$"

AshenJournal_Text_Ch6E2:
	.string "THE INQUIRY$"

AshenJournal_Text_Ch6N2:
	.string "{STR_VAR_1} of SOLANGE's 6\n"
	.string "witness statements taken.$"

AshenJournal_Text_Ch6E3:
	.string "BEFORE$"

AshenJournal_Text_Ch6N3:
	.string "{STR_VAR_1} of INES's 6 prints\n"
	.string "recovered.$"

AshenJournal_Text_Ch6E4:
	.string "THE RETURN$"

AshenJournal_Text_Ch6N4:
	.string "{STR_VAR_1} of ODALYS's 6\n"
	.string "returning kinds caught.$"

AshenJournal_Text_Ch6E5:
	.string "THE 412 NAMES$"

AshenJournal_Text_Ch6N5:
	.string "{STR_VAR_1} of the 12 chalk lists\n"
	.string "copied.$"

AshenJournal_Text_Ch6E6:
	.string "BOUNTIES$"

AshenJournal_Text_Ch6N6:
	.string "{STR_VAR_1} of the 7 HALCYON\n"
	.string "bounties paid out at the PRESS.$"

AshenJournal_Text_Ch6E7:
	.string "THE FAMILY HOME$"

AshenJournal_Text_Ch6N7:
	.string "{STR_VAR_1} of your mom's 4\n"
	.string "notebook pages found.$"

AshenJournal_Text_Ch6E8:
	.string "THE CORE SHUTTLE$"

AshenJournal_Text_Ch6N8:
	.string "{STR_VAR_1} of the 7 shuttle\n"
	.string "stops repaired.$"

AshenJournal_Text_Ch6E9:
	.string "ASHEN CIRCUIT$"

AshenJournal_Text_Ch6N9:
	.string "Best winning streak in the ring:\n"
	.string "{STR_VAR_1}.$"

AshenJournal_Text_Ch6E10:
	.string "THE PIRATE SET$"

AshenJournal_Text_Ch6N10:
	.string "{STR_VAR_1} of CROFT's 5 radio\n"
	.string "parts found.$"

AshenJournal_Text_Ch6E11:
	.string "THE TOY BOX$"

AshenJournal_Text_Ch6N11:
	.string "{STR_VAR_1} of TEACHER HARTE's 6\n"
	.string "dolls found.$"

AshenJournal_Text_Ch6E12:
	.string "THE SURVEY STAKES$"

AshenJournal_Text_Ch6N12:
	.string "{STR_VAR_1} of RAINE's 6 survey\n"
	.string "stakes copied.$"

AshenJournal_Text_Ch6E13:
	.string "GREEN AGAIN$"

AshenJournal_Text_Ch6N13:
	.string "{STR_VAR_1} of ALBA's 6 places\n"
	.string "green again.$"

AshenJournal_Text_Ch6E14:
	.string "THE VIGIL$"

AshenJournal_Text_Ch6N14:
	.string "{STR_VAR_1} of MERE's 6 vigil\n"
	.string "candles lit.$"

AshenJournal_Text_Ch6E15:
	.string "THE SIRENS$"

AshenJournal_Text_Ch6N15:
	.string "{STR_VAR_1} of TAMSIN's 6 sirens\n"
	.string "spliced back in.$"

AshenJournal_Text_Ch6E16:
	.string "HIDDEN GROTTOS$"

AshenJournal_Text_Ch6N16:
	.string "{STR_VAR_1} of 9 hidden grottos\n"
	.string "found.$"

AshenJournal_Text_Ch6E17:
	.string "THE ROSE WINDOW$"

AshenJournal_Text_Ch6N17:
	.string "{STR_VAR_1} of ODILE's 6 window\n"
	.string "panels found.$"

AshenJournal_Text_Ch6E18:
	.string "THE WEIGH-IN$"

AshenJournal_Text_Ch6N18:
	.string "Your heaviest winner on BRISBY's\n"
	.string "scale: {STR_VAR_3}.$"

AshenJournal_Text_Ch6E19:
	.string "THE GAUNTLET$"

AshenJournal_Text_Ch6N19:
	.string "Most bosses beaten in one\n"
	.string "GAUNTLET: {STR_VAR_1} of 6.$"

AshenJournal_Text_Ch6E20:
	.string "THE LOST EXHIBITS$"

AshenJournal_Text_Ch6N20:
	.string "{STR_VAR_1} of TOMAS's 6 exhibits\n"
	.string "found.$"

AshenJournal_Text_Ch6E21:
	.string "THE DAILY BOUT$"

AshenJournal_Text_Ch6N21:
	.string "ORLEN's daily bouts won:\n"
	.string "{STR_VAR_1}.$"

AshenJournal_Text_Ch6E22:
	.string "THE BRASS BAND$"

AshenJournal_Text_Ch6N22:
	.string "{STR_VAR_1} of PIM's 6 players\n"
	.string "signed up.$"

AshenJournal_Text_Ch6E23:
	.string "THE FOSSIL BENCH$"

AshenJournal_Text_Ch6N23:
	.string "{STR_VAR_1} of 11 kinds of fossil\n"
	.string "revived by NAOMI.$"

AshenJournal_Text_Ch6E24:
	.string "THE STOPPED CLOCKS$"

AshenJournal_Text_Ch6N24:
	.string "{STR_VAR_1} of IVO's 6 town\n"
	.string "clocks going again.$"

AshenJournal_Text_Ch6E25:
	.string "MOST WANTED$"

AshenJournal_Text_Ch6N25:
	.string "{STR_VAR_1} of the 7 signatories\n"
	.string "paid out.$"

AshenJournal_Text_Ch6E26:
	.string "THE CORE TITAN$"

AshenJournal_Text_Ch6N26:
	.string "Titans brought down at THE CORE:\n"
	.string "{STR_VAR_1}.$"

AshenJournal_Text_Ch6E27:
	.string "THE COLOR WALL$"

AshenJournal_Text_Ch6N27:
	.string "{STR_VAR_1} of LUCE's 6 colors\n"
	.string "painted.$"

AshenJournal_Text_Ch6E28:
	.string "THE WEATHER LOG$"

AshenJournal_Text_Ch6N28:
	.string "{STR_VAR_1} of AUDRA's 6 weather\n"
	.string "cards read.$"

AshenJournal_Text_Ch6E29:
	.string "THE LOST RECIPES$"

AshenJournal_Text_Ch6N29:
	.string "{STR_VAR_1} of MARGO's 6 recipe\n"
	.string "cards found.$"

AshenJournal_Text_Ch6E30:
	.string "THE NIGHT SCHOOL$"

AshenJournal_Text_Ch6N30:
	.string "{STR_VAR_1} of ADAEZE's 6 lessons\n"
	.string "passed.$"

AshenJournal_Text_Ch6E31:
	.string "THE NIGHT CREW$"

AshenJournal_Text_Ch6N31:
	.string "{STR_VAR_1} of the night crew's 6\n"
	.string "signatures on BECK's roster.$"

AshenJournal_Text_Ch6E32:
	.string "THE LONG TRADE$"

AshenJournal_Text_Ch6N32:
	.string "{STR_VAR_1} of the 7 trades made.$"

AshenJournal_Text_Ch6E33:
	.string "THE ARCHIVE$"

AshenJournal_Text_Ch6N33:
	.string "{STR_VAR_1} of 6 HALCYON\n"
	.string "partitions decrypted.$"

AshenJournal_Text_Ch6E34:
	.string "RUSTBREAKERS$"

AshenJournal_Text_Ch6N34:
	.string "{STR_VAR_1} of 3 RUSTBREAKER\n"
	.string "camps found, {STR_VAR_2} reported\l"
	.string "to HALCYON.$"

AshenJournal_Text_Ch6E35:
	.string "THE CHOIR$"

AshenJournal_Text_Ch6N35:
	.string "{STR_VAR_1} of 3 terminals saved\n"
	.string "from the MYCELIAL CHOIR.\l"
	.string "{STR_VAR_2}$"

AshenJournal_Text_Ch6E36:
	.string "HALCYON FILE$"

AshenJournal_Text_Ch6N36:
	.string "What HALCYON NET has on you:\n"
	.string "{STR_VAR_3}. Digging and\l"
	.string "distilling leave marks; quiet\l"
	.string "days fade them.$"

AshenJournal_Text_Ch6E37:
	.string "WYNNE'S NOTES$"

AshenJournal_Text_Ch6N37:
	.string "{STR_VAR_1} of WYNNE's 31 field\n"
	.string "notes readable in your POKéDEX.\l"
	.string "SELECT on an entry.$"

AshenJournal_Text_Ch6E38:
	.string "THE NEW KINDS$"

AshenJournal_Text_Ch6N38:
	.string "{STR_VAR_1} of the 31 new kinds\n"
	.string "caught for HAWSER's mooring book.$"

AshenJournal_Text_Ch6:
	.string "LEDGER$"

AshenJournal_Text_Medal0:
	.string "FIRST PARTNER$"

AshenJournal_Text_MedalN0:
	.string "FIRST PARTNER. Choose a POKéMON\n"
	.string "on the pier. Earned.$"

AshenJournal_Text_MedalH0:
	.string "Not yet earned. Choose a POKéMON\n"
	.string "on the pier.$"

AshenJournal_Text_Medal1:
	.string "TIDE TURNED$"

AshenJournal_Text_MedalN1:
	.string "TIDE TURNED. Win your first\n"
	.string "badge. Earned.$"

AshenJournal_Text_MedalH1:
	.string "Not yet earned. Win your first\n"
	.string "badge.$"

AshenJournal_Text_Medal2:
	.string "HALFWAY ROUND$"

AshenJournal_Text_MedalN2:
	.string "HALFWAY ROUND. Hold five badges.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH2:
	.string "Not yet earned. Hold five badges.$"

AshenJournal_Text_Medal3:
	.string "ASH BADGE$"

AshenJournal_Text_MedalN3:
	.string "ASH BADGE. Hold all ten badges.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH3:
	.string "Not yet earned. Hold all ten\n"
	.string "badges.$"

AshenJournal_Text_Medal4:
	.string "CHAMPION$"

AshenJournal_Text_MedalN4:
	.string "CHAMPION. Win at the LEAGUE.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH4:
	.string "Not yet earned. Win at the\n"
	.string "LEAGUE.$"

AshenJournal_Text_Medal5:
	.string "REQUIEM$"

AshenJournal_Text_MedalN5:
	.string "REQUIEM. Make the choice at the\n"
	.string "CORE. Earned.$"

AshenJournal_Text_MedalH5:
	.string "Not yet earned. Make the choice\n"
	.string "at the CORE.$"

AshenJournal_Text_Medal6:
	.string "LAST EDITION$"

AshenJournal_Text_MedalN6:
	.string "LAST EDITION. See the PRESS print\n"
	.string "its last edition. Earned.$"

AshenJournal_Text_MedalH6:
	.string "Not yet earned. See the PRESS\n"
	.string "print its last edition.$"

AshenJournal_Text_Medal7:
	.string "FIELD NOTES$"

AshenJournal_Text_MedalN7:
	.string "FIELD NOTES. Catch 50 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH7:
	.string "Not yet earned. Catch 50 kinds of\n"
	.string "POKéMON.$"

AshenJournal_Text_Medal8:
	.string "CENSUS TAKER$"

AshenJournal_Text_MedalN8:
	.string "CENSUS TAKER. Catch 150 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH8:
	.string "Not yet earned. Catch 150 kinds\n"
	.string "of POKéMON.$"

AshenJournal_Text_Medal9:
	.string "WIDE EYES$"

AshenJournal_Text_MedalN9:
	.string "WIDE EYES. See 300 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH9:
	.string "Not yet earned. See 300 kinds of\n"
	.string "POKéMON.$"

AshenJournal_Text_Medal10:
	.string "LETTER CARRIER$"

AshenJournal_Text_MedalN10:
	.string "LETTER CARRIER. Deliver every\n"
	.string "letter in HAL's satchel. Earned.$"

AshenJournal_Text_MedalH10:
	.string "Not yet earned. Deliver every\n"
	.string "letter in HAL's satchel.$"

AshenJournal_Text_Medal11:
	.string "KENNEL HAND$"

AshenJournal_Text_MedalN11:
	.string "KENNEL HAND. Bring all of\n"
	.string "BRIGID's strays home. Earned.$"

AshenJournal_Text_MedalH11:
	.string "Not yet earned. Bring all of\n"
	.string "BRIGID's strays home.$"

AshenJournal_Text_Medal12:
	.string "WITNESS$"

AshenJournal_Text_MedalN12:
	.string "WITNESS. Close SOLANGE's inquiry.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH12:
	.string "Not yet earned. Close SOLANGE's\n"
	.string "inquiry.$"

AshenJournal_Text_Medal13:
	.string "BEFORE$"

AshenJournal_Text_MedalN13:
	.string "BEFORE. Find all of INES's\n"
	.string "prints. Earned.$"

AshenJournal_Text_MedalH13:
	.string "Not yet earned. Find all of\n"
	.string "INES's prints.$"

AshenJournal_Text_Medal14:
	.string "THE RETURN$"

AshenJournal_Text_MedalN14:
	.string "THE RETURN. Catch every kind on\n"
	.string "ODALYS's census. Earned.$"

AshenJournal_Text_MedalH14:
	.string "Not yet earned. Catch every kind\n"
	.string "on ODALYS's census.$"

AshenJournal_Text_Medal15:
	.string "TOY BOX$"

AshenJournal_Text_MedalN15:
	.string "TOY BOX. Find all of TEACHER\n"
	.string "HARTE's dolls. Earned.$"

AshenJournal_Text_MedalH15:
	.string "Not yet earned. Find all of\n"
	.string "TEACHER HARTE's dolls.$"

AshenJournal_Text_Medal16:
	.string "LONG TRADER$"

AshenJournal_Text_MedalN16:
	.string "LONG TRADER. Finish the trade\n"
	.string "that starts with CULL. Earned.$"

AshenJournal_Text_MedalH16:
	.string "Not yet earned. Finish the trade\n"
	.string "that starts with CULL.$"

AshenJournal_Text_Medal17:
	.string "ON AIR$"

AshenJournal_Text_MedalN17:
	.string "ON AIR. Help CROFT build a radio.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH17:
	.string "Not yet earned. Help CROFT build\n"
	.string "a radio.$"

AshenJournal_Text_Medal18:
	.string "BOUNTY HUNTER$"

AshenJournal_Text_MedalN18:
	.string "BOUNTY HUNTER. Collect every\n"
	.string "HALCYON bounty. Earned.$"

AshenJournal_Text_MedalH18:
	.string "Not yet earned. Collect every\n"
	.string "HALCYON bounty.$"

AshenJournal_Text_Medal19:
	.string "KEEPER OF NAMES$"

AshenJournal_Text_MedalN19:
	.string "KEEPER OF NAMES. Copy all twelve\n"
	.string "chalk lists. Earned.$"

AshenJournal_Text_MedalH19:
	.string "Not yet earned. Copy all twelve\n"
	.string "chalk lists.$"

AshenJournal_Text_Medal20:
	.string "HOMECOMING$"

AshenJournal_Text_MedalN20:
	.string "HOMECOMING. Read the letter on\n"
	.string "the desk at home. Earned.$"

AshenJournal_Text_MedalH20:
	.string "Not yet earned. Read the letter\n"
	.string "on the desk at home.$"

AshenJournal_Text_Medal21:
	.string "LINE RESTORED$"

AshenJournal_Text_MedalN21:
	.string "LINE RESTORED. Repair every CORE\n"
	.string "SHUTTLE stop. Earned.$"

AshenJournal_Text_MedalH21:
	.string "Not yet earned. Repair every CORE\n"
	.string "SHUTTLE stop.$"

AshenJournal_Text_Medal22:
	.string "RINGSIDE$"

AshenJournal_Text_MedalN22:
	.string "RINGSIDE. Win seven in a row in\n"
	.string "the ASHEN CIRCUIT. Earned.$"

AshenJournal_Text_MedalH22:
	.string "Not yet earned. Win seven in a\n"
	.string "row in the ASHEN CIRCUIT.$"

AshenJournal_Text_Medal23:
	.string "UNBROKEN$"

AshenJournal_Text_MedalN23:
	.string "UNBROKEN. Win 21 in a row in the\n"
	.string "ASHEN CIRCUIT. Earned.$"

AshenJournal_Text_MedalH23:
	.string "Not yet earned. Win 21 in a row\n"
	.string "in the ASHEN CIRCUIT.$"

AshenJournal_Text_Medal24:
	.string "IRON WILL$"

AshenJournal_Text_MedalN24:
	.string "IRON WILL. Become CHAMPION with\n"
	.string "the nuzlocke password on. Earned.$"

AshenJournal_Text_MedalH24:
	.string "Not yet earned. Become CHAMPION\n"
	.string "with the nuzlocke password on.$"

AshenJournal_Text_Medal25:
	.string "WELL OFF$"

AshenJournal_Text_MedalN25:
	.string "WELL OFF. Save up ¥500,000.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH25:
	.string "Not yet earned. Save up ¥500,000.$"

AshenJournal_Text_Medal26:
	.string "LONG ROAD$"

AshenJournal_Text_MedalN26:
	.string "LONG ROAD. Play for 20 hours.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH26:
	.string "Not yet earned. Play for 20\n"
	.string "hours.$"

AshenJournal_Text_Medal27:
	.string "SURVEYOR$"

AshenJournal_Text_MedalN27:
	.string "SURVEYOR. Follow RAINE's survey\n"
	.string "stakes to the end. Earned.$"

AshenJournal_Text_MedalH27:
	.string "Not yet earned. Follow RAINE's\n"
	.string "survey stakes to the end.$"

AshenJournal_Text_Medal28:
	.string "COLLECTOR$"

AshenJournal_Text_MedalN28:
	.string "COLLECTOR. Catch 250 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH28:
	.string "Not yet earned. Catch 250 kinds\n"
	.string "of POKéMON.$"

AshenJournal_Text_Medal29:
	.string "WIDE NET$"

AshenJournal_Text_MedalN29:
	.string "WIDE NET. See 500 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH29:
	.string "Not yet earned. See 500 kinds of\n"
	.string "POKéMON.$"

AshenJournal_Text_Medal30:
	.string "RINGMASTER$"

AshenJournal_Text_MedalN30:
	.string "RINGMASTER. Win 49 in a row in\n"
	.string "the ASHEN CIRCUIT. Earned.$"

AshenJournal_Text_MedalH30:
	.string "Not yet earned. Win 49 in a row\n"
	.string "in the ASHEN CIRCUIT.$"

AshenJournal_Text_Medal31:
	.string "SCRAPHEAP$"

AshenJournal_Text_MedalN31:
	.string "SCRAPHEAP. Beat WREN in the\n"
	.string "BRINEWORKS gym. Earned.$"

AshenJournal_Text_MedalH31:
	.string "Not yet earned. Beat WREN in the\n"
	.string "BRINEWORKS gym.$"

AshenJournal_Text_Medal32:
	.string "SPILLWAY$"

AshenJournal_Text_MedalN32:
	.string "SPILLWAY. Catch the legend at the\n"
	.string "head of the falls. Earned.$"

AshenJournal_Text_MedalH32:
	.string "Not yet earned. Catch the legend\n"
	.string "at the head of the falls.$"

AshenJournal_Text_Medal33:
	.string "THE GROVE$"

AshenJournal_Text_MedalN33:
	.string "THE GROVE. Catch the legend in\n"
	.string "NORTH REACH's grove. Earned.$"

AshenJournal_Text_MedalH33:
	.string "Not yet earned. Catch the legend\n"
	.string "in NORTH REACH's grove.$"

AshenJournal_Text_Medal34:
	.string "HOUSE CALL$"

AshenJournal_Text_MedalN34:
	.string "HOUSE CALL. Bring the family\n"
	.string "ARCANINE home with you. Earned.$"

AshenJournal_Text_MedalH34:
	.string "Not yet earned. Bring the family\n"
	.string "ARCANINE home with you.$"

AshenJournal_Text_Medal35:
	.string "THE FOUNDER$"

AshenJournal_Text_MedalN35:
	.string "THE FOUNDER. Meet the man behind\n"
	.string "HALCYON NET's back doors. Earned.$"

AshenJournal_Text_MedalH35:
	.string "Not yet earned. Meet the man\n"
	.string "behind HALCYON NET's back doors.$"

AshenJournal_Text_Medal36:
	.string "GREEN AGAIN$"

AshenJournal_Text_MedalN36:
	.string "GREEN AGAIN. Grow a SITRUS in all\n"
	.string "six of ALBA's places. Earned.$"

AshenJournal_Text_MedalH36:
	.string "Not yet earned. Grow a SITRUS in\n"
	.string "all six of ALBA's places.$"

AshenJournal_Text_Medal37:
	.string "HOMESTEAD$"

AshenJournal_Text_MedalN37:
	.string "HOMESTEAD. Open the door of the\n"
	.string "family home. Earned.$"

AshenJournal_Text_MedalH37:
	.string "Not yet earned. Open the door of\n"
	.string "the family home.$"

AshenJournal_Text_Medal38:
	.string "DEEP WATER$"

AshenJournal_Text_MedalN38:
	.string "DEEP WATER. Find what HALCYON\n"
	.string "sank in the bay. Earned.$"

AshenJournal_Text_MedalH38:
	.string "Not yet earned. Find what HALCYON\n"
	.string "sank in the bay.$"

AshenJournal_Text_Medal39:
	.string "FIELD KIT$"

AshenJournal_Text_MedalN39:
	.string "FIELD KIT. Carry all eight field\n"
	.string "tools. Earned.$"

AshenJournal_Text_MedalH39:
	.string "Not yet earned. Carry all eight\n"
	.string "field tools.$"

AshenJournal_Text_Medal40:
	.string "SCRAP RIDER$"

AshenJournal_Text_MedalN40:
	.string "SCRAP RIDER. Get the SCRAP BIKE\n"
	.string "from WREN's uncle. Earned.$"

AshenJournal_Text_MedalH40:
	.string "Not yet earned. Get the SCRAP\n"
	.string "BIKE from WREN's uncle.$"

AshenJournal_Text_Medal41:
	.string "GONE FISHING$"

AshenJournal_Text_MedalN41:
	.string "GONE FISHING. Own the SUPER ROD.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH41:
	.string "Not yet earned. Own the SUPER\n"
	.string "ROD.$"

AshenJournal_Text_Medal42:
	.string "ARCHIVIST$"

AshenJournal_Text_MedalN42:
	.string "ARCHIVIST. Catch 400 kinds of\n"
	.string "POKéMON. Earned.$"

AshenJournal_Text_MedalH42:
	.string "Not yet earned. Catch 400 kinds\n"
	.string "of POKéMON.$"

AshenJournal_Text_Medal43:
	.string "OLD HAND$"

AshenJournal_Text_MedalN43:
	.string "OLD HAND. Play for 50 hours.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH43:
	.string "Not yet earned. Play for 50\n"
	.string "hours.$"

AshenJournal_Text_Medal44:
	.string "FULL PURSE$"

AshenJournal_Text_MedalN44:
	.string "FULL PURSE. Save up ¥999,999.\n"
	.string "Earned.$"

AshenJournal_Text_MedalH44:
	.string "Not yet earned. Save up ¥999,999.$"

AshenJournal_Text_Medal45:
	.string "VIGIL$"

AshenJournal_Text_MedalN45:
	.string "VIGIL. Light all six of MERE's\n"
	.string "vigil candles. Earned.$"

AshenJournal_Text_MedalH45:
	.string "Not yet earned. Light all six of\n"
	.string "MERE's vigil candles.$"

AshenJournal_Text_Medal46:
	.string "DOUBLE TIME$"

AshenJournal_Text_MedalN46:
	.string "DOUBLE TIME. Win 21 in a row in\n"
	.string "CIRCUIT doubles. Earned.$"

AshenJournal_Text_MedalH46:
	.string "Not yet earned. Win 21 in a row\n"
	.string "in CIRCUIT doubles.$"

AshenJournal_Text_Medal47:
	.string "ALL CLEAR$"

AshenJournal_Text_MedalN47:
	.string "ALL CLEAR. Bring all six of\n"
	.string "TAMSIN's sirens back. Earned.$"

AshenJournal_Text_MedalH47:
	.string "Not yet earned. Bring all six of\n"
	.string "TAMSIN's sirens back.$"

AshenJournal_Text_Medal48:
	.string "BORROWED FISTS$"

AshenJournal_Text_MedalN48:
	.string "BORROWED FISTS. Win 7 in a row\n"
	.string "with CIRCUIT rentals. Earned.$"

AshenJournal_Text_MedalH48:
	.string "Not yet earned. Win 7 in a row\n"
	.string "with CIRCUIT rentals.$"

AshenJournal_Text_Medal49:
	.string "GREEN HOLLOWS$"

AshenJournal_Text_MedalN49:
	.string "GREEN HOLLOWS. Find all three\n"
	.string "hidden grottos. Earned.$"

AshenJournal_Text_MedalH49:
	.string "Not yet earned. Find all three\n"
	.string "hidden grottos.$"

AshenJournal_Text_Medal50:
	.string "DEEP ROOTS$"

AshenJournal_Text_MedalN50:
	.string "DEEP ROOTS. Find six hidden\n"
	.string "grottos. Earned.$"

AshenJournal_Text_MedalH50:
	.string "Not yet earned. Find six hidden\n"
	.string "grottos.$"

AshenJournal_Text_Medal51:
	.string "ROSE WINDOW$"

AshenJournal_Text_MedalN51:
	.string "ROSE WINDOW. Bring ODILE all six\n"
	.string "window panels. Earned.$"

AshenJournal_Text_MedalH51:
	.string "Not yet earned. Bring ODILE all\n"
	.string "six window panels.$"

AshenJournal_Text_Medal52:
	.string "BIG CATCH$"

AshenJournal_Text_MedalN52:
	.string "BIG CATCH. Win BRISBY's weigh-in\n"
	.string "on FLOODGATE ROAD. Earned.$"

AshenJournal_Text_MedalH52:
	.string "Not yet earned. Win BRISBY's\n"
	.string "weigh-in on FLOODGATE ROAD.$"

AshenJournal_Text_Medal53:
	.string "THE GAUNTLET$"

AshenJournal_Text_MedalN53:
	.string "THE GAUNTLET. Beat the CIRCUIT's\n"
	.string "GAUNTLET. Earned.$"

AshenJournal_Text_MedalH53:
	.string "Not yet earned. Beat the\n"
	.string "CIRCUIT's GAUNTLET.$"

AshenJournal_Text_Medal54:
	.string "CURATOR$"

AshenJournal_Text_MedalN54:
	.string "CURATOR. Bring TOMAS all six lost\n"
	.string "exhibits. Earned.$"

AshenJournal_Text_MedalH54:
	.string "Not yet earned. Bring TOMAS all\n"
	.string "six lost exhibits.$"

AshenJournal_Text_Medal55:
	.string "LEGEND ON THE ROAD$"

AshenJournal_Text_MedalN55:
	.string "LEGEND ON THE ROAD. Catch the\n"
	.string "roaming legend. Earned.$"

AshenJournal_Text_MedalH55:
	.string "Not yet earned. Catch the roaming\n"
	.string "legend.$"

AshenJournal_Text_Medal56:
	.string "BY THE RULES$"

AshenJournal_Text_MedalN56:
	.string "BY THE RULES. Win seven of\n"
	.string "ORLEN's daily bouts. Earned.$"

AshenJournal_Text_MedalH56:
	.string "Not yet earned. Win seven of\n"
	.string "ORLEN's daily bouts.$"

AshenJournal_Text_Medal57:
	.string "GREEN THUMB$"

AshenJournal_Text_MedalN57:
	.string "GREEN THUMB. Turn over WILLA's\n"
	.string "greenhouse beds. Earned.$"

AshenJournal_Text_MedalH57:
	.string "Not yet earned. Turn over WILLA's\n"
	.string "greenhouse beds.$"

AshenJournal_Text_Medal58:
	.string "ENCORE$"

AshenJournal_Text_MedalN58:
	.string "ENCORE. Get PIM's brass band back\n"
	.string "together. Earned.$"

AshenJournal_Text_MedalH58:
	.string "Not yet earned. Get PIM's brass\n"
	.string "band back together.$"

AshenJournal_Text_Medal59:
	.string "BONE DRY$"

AshenJournal_Text_MedalN59:
	.string "BONE DRY. Revive five kinds of\n"
	.string "fossil. Earned.$"

AshenJournal_Text_MedalH59:
	.string "Not yet earned. Revive five kinds\n"
	.string "of fossil.$"

AshenJournal_Text_Medal60:
	.string "HOMEMAKER$"

AshenJournal_Text_MedalN60:
	.string "HOMEMAKER. Order four pieces from\n"
	.string "the catalogue. Earned.$"

AshenJournal_Text_MedalH60:
	.string "Not yet earned. Order four pieces\n"
	.string "from the catalogue.$"

AshenJournal_Text_Medal61:
	.string "TITAN FALL$"

AshenJournal_Text_MedalN61:
	.string "TITAN FALL. Bring down a CORE\n"
	.string "TITAN. Earned.$"

AshenJournal_Text_MedalH61:
	.string "Not yet earned. Bring down a CORE\n"
	.string "TITAN.$"

AshenJournal_Text_Medal62:
	.string "CLOCKWORK$"

AshenJournal_Text_MedalN62:
	.string "CLOCKWORK. Wind all six town\n"
	.string "clocks for IVO. Earned.$"

AshenJournal_Text_MedalH62:
	.string "Not yet earned. Wind all six town\n"
	.string "clocks for IVO.$"

AshenJournal_Text_Medal63:
	.string "FIRST LIGHT$"

AshenJournal_Text_MedalN63:
	.string "FIRST LIGHT. Hatch an EGG from\n"
	.string "the farmhouse nursery. Earned.$"

AshenJournal_Text_MedalH63:
	.string "Not yet earned. Hatch an EGG from\n"
	.string "the farmhouse nursery.$"

AshenJournal_Text_Medal64:
	.string "MOST WANTED$"

AshenJournal_Text_MedalN64:
	.string "MOST WANTED. Find all seven\n"
	.string "signatories. Earned.$"

AshenJournal_Text_MedalH64:
	.string "Not yet earned. Find all seven\n"
	.string "signatories.$"

AshenJournal_Text_Medal65:
	.string "UNDERGROWTH$"

AshenJournal_Text_MedalN65:
	.string "UNDERGROWTH. Find all nine hidden\n"
	.string "grottos. Earned.$"

AshenJournal_Text_MedalH65:
	.string "Not yet earned. Find all nine\n"
	.string "hidden grottos.$"

AshenJournal_Text_Medal66:
	.string "NIGHT CREW$"

AshenJournal_Text_MedalN66:
	.string "NIGHT CREW. Get all six\n"
	.string "night-crew signatures. Earned.$"

AshenJournal_Text_MedalH66:
	.string "Not yet earned. Get all six\n"
	.string "night-crew signatures.$"

AshenJournal_Text_Medal67:
	.string "GRADUATE$"

AshenJournal_Text_MedalN67:
	.string "GRADUATE. Pass all six\n"
	.string "night-school lessons. Earned.$"

AshenJournal_Text_MedalH67:
	.string "Not yet earned. Pass all six\n"
	.string "night-school lessons.$"

AshenJournal_Text_Medal68:
	.string "MOORING BOOK$"

AshenJournal_Text_MedalN68:
	.string "MOORING BOOK. Catch every new\n"
	.string "kind for HAWSER. Earned.$"

AshenJournal_Text_MedalH68:
	.string "Not yet earned. Catch every new\n"
	.string "kind for HAWSER.$"

AshenJournal_Text_MedalLocked:
	.string "??? (locked)$"

AshenJournal_Text_ChMedals:
	.string "MEDALS$"

AshenJournal_Text_MedalsOpen:
	.string "MEDALS: {STR_VAR_1} of 69 earned.$"

AshenJournal_Text_Close:
	.string "CLOSE$"

AshenJournal_Text_Back:
	.string "BACK$"

AshenJournal_Text_Open:
	.string "The FIELD JOURNAL. Which chapter?$"

AshenJournal_Text_Empty:
	.string "Nothing written in this chapter\n"
	.string "yet.$"

