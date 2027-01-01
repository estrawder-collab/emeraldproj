@ Ashen Requiem: SUSPICION, the HALCYON file (src/ashen_suspicion.c). The clinic's check and the STATIC's scrub.

@ From Common_EventScript_PkmnCenterNurse: WATCHED = a warning, then the usual; FLAGGED = a screening fee first
EventScript_AshenNurseSuspicion::
	specialvar VAR_RESULT, AshenSuspicionTier
	goto_if_eq VAR_RESULT, 2, EventScript_AshenNurseFlagged
	goto_if_eq VAR_RESULT, 1, EventScript_AshenNurseWatched
	return

EventScript_AshenNurseWatched::
	msgbox Text_AshenNurseWatched, MSGBOX_DEFAULT
	return

EventScript_AshenNurseFlagged::
	special AshenSuspicionFee
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenNurseFlaggedBroke
	msgbox Text_AshenNurseFlagged, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenNurseRefused
	special AshenSuspicionPayFee
	playse SE_SHOP
	msgbox Text_AshenNursePaid, MSGBOX_DEFAULT
	goto EventScript_AshenNurseHealNow

EventScript_AshenNurseFlaggedBroke::
	msgbox Text_AshenNurseBroke, MSGBOX_DEFAULT
EventScript_AshenNurseHealNow::
	setvar VAR_0x8004, 0
	goto EventScript_PkmnCenterNurse_HealPkmn

EventScript_AshenNurseRefused::
	msgbox Text_AshenNurseRefused, MSGBOX_DEFAULT
	release
	end

@ The STATIC OPERATOR at the Lantern Press (gen_static.py HOOK): "loses" a WATCHED or FLAGGED file for ¥3000
EventScript_AshenStaticScrub::
	specialvar VAR_RESULT, AshenSuspicionTier
	goto_if_eq VAR_RESULT, 0, EventScript_AshenStaticScrub_Ret
	msgbox Text_AshenStaticScrubOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenStaticScrub_Ret
	special AshenSuspicionScrub
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenStaticScrub_Broke
	playse SE_PC_LOGIN
	msgbox Text_AshenStaticScrubbed, MSGBOX_DEFAULT
	return

EventScript_AshenStaticScrub_Broke::
	msgbox Text_AshenStaticScrubBroke, MSGBOX_DEFAULT
EventScript_AshenStaticScrub_Ret::
	return

Text_AshenNurseWatched:
	.string "Your HALCYON file has a mark on it.\n"
	.string "Digging, distilling... people talk.\p"
	.string "I'm only telling you because the\n"
	.string "next nurse might not treat you.$"

Text_AshenNurseFlagged:
	.string "Your file's FLAGGED. HALCYON wants\n"
	.string "flagged patients screened first.\p"
	.string "The screening fee is ¥{STR_VAR_1}.\n"
	.string "Pay it, and I can treat them?$"

Text_AshenNursePaid:
	.string "That's logged. The mark's a little\n"
	.string "lighter now. Let's see your team.$"

Text_AshenNurseBroke:
	.string "Your file's FLAGGED... and you can't\n"
	.string "cover the screening fee.\p"
	.string "I'm not sending hurt POKéMON away.\n"
	.string "Don't tell HALCYON I said that.$"

Text_AshenNurseRefused:
	.string "Then I can't treat them. Rules.\p"
	.string "Lie low a few days and the mark\n"
	.string "fades. Or find the STATIC.$"

Text_AshenStaticScrubOffer:
	.string "STATIC OPERATOR: Your HALCYON file's\n"
	.string "getting thick.\p"
	.string "¥3000 and it goes missing from\n"
	.string "their servers. Deal?$"

Text_AshenStaticScrubbed:
	.string "...There. As far as HALCYON NET\n"
	.string "knows, you've never dug a thing.$"

Text_AshenStaticScrubBroke:
	.string "You're short. Come back with ¥3000.$"
