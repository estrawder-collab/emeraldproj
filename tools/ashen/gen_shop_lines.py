#!/usr/bin/env python3
"""Ashen Requiem: clinic medics and shop clerks talk like Cinderhall (re-runnable: replaces the strings by label).

The clinics reuse Emerald's nurse script and every mart the shared clerk lines, so the vanilla texts are rewritten in
place: data/text/pkmn_center_nurse.inc, data/scripts/mart_clerk.inc and the shop menu's lines in src/strings.c.
"""
import re

NURSE = {
    'gText_WouldYouLikeToRestYourPkmn': ['This clinic\'s still open.\\p', 'Clean water, fresh bandages and\\n',
                                         'one machine that still works.\\p', 'Shall I see to your POKéMON?$'],
    'gText_IllTakeYourPkmn': ['Hand them over. This won\'t\\n', 'take long.$'],
    'gText_RestoredPkmnToFullHealth': ['There. No burns, no fever.\\p', 'Your POKéMON are fit to\\n', 'travel again.$'],
    'gText_WeHopeToSeeYouAgain': ['Mind the ash out there.$'],
    'gText_WelcomeCutShort': ['This clinic\'s still open.\\p', 'Clean water, fresh bandages and\\n',
                              'one machine that still works.\\p', 'Shall I…$'],
    'gText_NoticesGoldCard': ['That card… four stars?\\p', 'I\'ve patched up a lot of TRAINERS\\n',
                              'on the road to the CORE, {PLAYER},\\l', 'but none who got this far.\\p',
                              'Sit down. You\'ve earned the\\n', 'good bandages.$'],
    'gText_YouWantTheUsual': ['{PLAYER}! Back again.\\n', 'The usual?$'],
    'gText_IllTakeYourPkmn2': ['Hand them over. This won\'t\\n', 'take long.$'],
    'gText_ThankYouForWaiting': ['All done.$'],
    'gText_WeHopeToSeeYouAgain2': ['Mind the ash out there.$'],
}
CLERK = {
    'gText_HowMayIServeYou': ['Supplies, while they last.\\p', 'What do you need?$'],
    'gText_PleaseComeAgain': ['Stay safe out there.$'],
}
STRINGS = {
    'gText_ThatItemIsSoldOut': "Sorry, that's run out. The next\\ntruck's overdue.{PAUSE_UNTIL_PRESS}",
    'gText_Var1CertainlyHowMany': '{STR_VAR_1}? Sure.\\nHow many? (R: all you can afford)',
    'gText_Var1CertainlyHowMany2': '{STR_VAR_1}? Sure.\\nHow many? (R: all you can afford)',
    'gText_Var1AndYouWantedVar2': '{STR_VAR_1}, times {STR_VAR_2}?\\nThat comes to ¥{STR_VAR_3}.',
    'gText_Var1IsItThatllBeVar2': "{STR_VAR_1}, is it?\\nThat's ¥{STR_VAR_2}. Deal?",
    'gText_YouWantedVar1ThatllBeVar2': "{STR_VAR_1}? That's ¥{STR_VAR_2}.\\nDeal?",
    'gText_HereYouGoThankYou': 'Here you go.\\nUse it well.',
    'gText_YouDontHaveMoney': "You're short on money.{PAUSE_UNTIL_PRESS}",
    'gText_AnythingElseICanHelp': 'Anything else you need?',
    'gText_CanIHelpWithAnythingElse': 'Anything else?',
    'gText_ThrowInPremierBall': "Have a PREMIER BALL. It's on\\nthe house.{PAUSE_UNTIL_PRESS}",
    'gText_ThrowInPremierBalls': "Have {STR_VAR_1} PREMIER BALLS.\\nThey're on the house.{PAUSE_UNTIL_PRESS}",
    'gText_CantBuyKeyItem': "{STR_VAR_2}? No, keep that.\\nYou'll need it.{PAUSE_UNTIL_PRESS}",
    'gText_HowManyToSell': '{STR_VAR_2}?\\nHow many are you selling?',
    'gText_ICanPayVar1': 'I can give you ¥{STR_VAR_1}.\\nFair?',
}


def inc(path, table):
    s = open(path).read()
    for label, lines in table.items():
        body = ''.join('\t.string "%s"\n' % l for l in lines)
        s, n = re.subn(r'(?m)^%s::\n(?:\t\.string "[^\n]*\n)+' % re.escape(label), lambda m: '%s::\n%s' % (label, body), s)
        assert n == 1, label
    open(path, 'w').write(s)


def strings():
    p = 'src/strings.c'
    s = open(p).read()
    for label, text in STRINGS.items():
        s, n = re.subn(r'(const u8 %s\[\] = _\(")[^\n]*("\);)' % re.escape(label), lambda m: m.group(1) + text + m.group(2), s)
        assert n == 1, label
    open(p, 'w').write(s)


if __name__ == '__main__':
    inc('data/text/pkmn_center_nurse.inc', NURSE)
    inc('data/scripts/mart_clerk.inc', CLERK)
    strings()
    print('clinic and shop lines written')
