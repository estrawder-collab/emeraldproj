#!/usr/bin/env python3
"""Ashen Requiem: THE FARMHOUSE NURSERY (round 19; re-runnable). Breeding comes back to Cinderhall.

The Withered Walk farmhouse was the old day-care. GRANNY FAY never left it; she and OLD GIDEON keep POKeMON in the yard
again. FAY (by the farmhouse) takes and returns POKeMON (the vanilla day-care: levels by steps, ¥100 + ¥100 a level);
GIDEON (by the meadow gate) hands over EGGS. Egg steps, hatching, Everstone / Destiny Knot / Masuda are the engine's
own (daycare.c ticks everywhere). It opens in steps: before badge 3 (story < 10) FAY and GIDEON only say the POKeMON
stopped breeding after the ash; from badge 3 GIDEON finds a SURPRISE EGG in the straw (MAREEP, the old flock's line; once,
VAR_ASHEN_NURSERY 0x4078 = 1); from badge 5 (story 18) the nursery is fully open. Scripts between `@ >>> nursery` / `@ <<< nursery` in WitheredWalk/scripts.inc.
"""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
M = 'WitheredWalk'
gs.TAG = 'nursery'
FAY, GIDEON = 'LOCALID_NURSERY_FAY', 'LOCALID_NURSERY_GIDEON'
P = '%s_EventScript_Nursery' % M
T = '%s_Text_Nursery' % M
OPEN_EGG, OPEN_FULL = 10, 18   # badge 3, badge 5


def main():
    gl.place(M, FAY, 'OBJ_EVENT_GFX_OLD_WOMAN', (37, 7), P + 'Fay')
    gl.place(M, GIDEON, 'OBJ_EVENT_GFX_OLD_MAN', (47, 9), P + 'Gideon')
    b = ''
    # ---- GIDEON: eggs ----
    b += P + 'Gideon::\n\tlock\n\tfaceplayer\n'
    b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sGideonEarly\n' % (OPEN_EGG, P)
    b += '\tgoto_if_eq VAR_ASHEN_NURSERY, 0, %sSurprise\n' % P
    b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sGideonWait\n' % (OPEN_FULL, P)
    b += '\tspecial GetDaycareMonNicknames\n\tspecialvar VAR_RESULT, GetDaycareState\n'
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, %sEgg\n' % P
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_ONE_MON, %sOne\n' % P
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_TWO_MONS, %sTwo\n' % P
    b += '\tmsgbox %sSeeFay, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Egg::\n\tmsgbox %sWantEgg, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sTakeEgg\n' % (T, P)
    b += '\tmsgbox %sKeepEgg, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sTakeEgg\n' % (T, P)
    b += '\tmsgbox %sIllKeepIt, MSGBOX_DEFAULT\n\tspecial RejectEggFromDayCare\n\trelease\n\tend\n\n' % T
    b += P + 'TakeEgg::\n\tspecialvar VAR_RESULT, CalculatePlayerPartyCount\n'
    b += '\tgoto_if_ne VAR_RESULT, PARTY_SIZE, %sGiveEgg\n\tmsgbox %sNoRoomEgg, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, T)
    b += P + 'GiveEgg::\n\tmessage %sGotEgg\n\tplayfanfare MUS_LEVEL_UP\n\twaitfanfare\n\twaitbuttonpress\n' % T
    b += '\tmsgbox %sCareForIt, MSGBOX_DEFAULT\n\tspecial GiveEggFromDaycare\n\trelease\n\tend\n\n' % T
    b += P + 'One::\n\tmsgbox %sOneFine, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Two::\n\tmsgbox %sTwoFine, MSGBOX_DEFAULT\n\tspecial SetDaycareCompatibilityString\n' % T
    b += '\tspecial ShowFieldMessageStringVar4\n\twaitmessage\n\twaitbuttonpress\n\trelease\n\tend\n\n'
    # ---- before the nursery opens ----
    b += P + 'GideonEarly::\n\tmsgbox %sGideonEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'GideonWait::\n\tmsgbox %sGideonWait, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Surprise::\n\tmsgbox %sSurprise, MSGBOX_DEFAULT\n' % T
    b += '\tspecialvar VAR_RESULT, CalculatePlayerPartyCount\n'
    b += '\tgoto_if_eq VAR_RESULT, PARTY_SIZE, %sSurpriseFull\n' % P
    b += '\tgiveegg SPECIES_MAREEP\n\tsetvar VAR_ASHEN_NURSERY, 1\n'
    b += '\tmessage %sGotEgg\n\tplayfanfare MUS_LEVEL_UP\n\twaitfanfare\n\twaitbuttonpress\n' % T
    b += '\tmsgbox %sSurpriseAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'SurpriseFull::\n\tmsgbox %sSurpriseFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'FayEarly::\n\tmsgbox %sFayEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'FayMid::\n\tgoto_if_eq VAR_ASHEN_NURSERY, 0, %sFayEggHint\n' % P
    b += '\tmsgbox %sFayMid, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'FayEggHint::\n\tmsgbox %sFayEggHint, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    # ---- FAY: deposit / retrieve ----
    b += P + 'Fay::\n\tlock\n\tfaceplayer\n'
    b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sFayEarly\n' % (OPEN_EGG, P)
    b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sFayMid\n' % (OPEN_FULL, P)
    b += '\tspecialvar VAR_RESULT, GetDaycareState\n'
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, %sFayEgg\n' % P
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_ONE_MON, %sFayOne\n' % P
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_TWO_MONS, %sFayTwo\n' % P
    b += '\tmsgbox %sWelcome, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sGive\n' % (T, P)
    b += '\tmsgbox %sComeAgain, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Give::\n\tspecialvar VAR_RESULT, CountPartyNonEggMons\n\tgoto_if_eq VAR_RESULT, 1, %sOnlyOne\n' % P
    b += '\tspecialvar VAR_RESULT, CountPartyAliveNonEggMons\n\tgoto_if_eq VAR_RESULT, 2, %sOnlyTwoAlive\n' % P
    b += '\tmsgbox %sWhich, MSGBOX_DEFAULT\n\tchooseboxmon SELECT_PC_MON_DAYCARE\n\twaitstate\n' % T
    b += '\tgoto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, %sBye\n' % P
    b += '\tspecialvar VAR_RESULT, CountPartyAliveNonEggMons_IgnoreVar0x8004Slot\n\tgoto_if_eq VAR_RESULT, 0, %sNoneAlive\n' % P
    b += '\tspecialvar VAR_0x8005, GetSelectedMonNicknameAndSpecies\n\twaitse\n\tplaymoncry VAR_0x8005, CRY_MODE_NORMAL\n'
    b += '\tmsgbox %sWellRaise, MSGBOX_DEFAULT\n\twaitmoncry\n\tspecial StoreSelectedPokemonInDaycare\n' % T
    b += '\tcallnative UpdateFollowingPokemon\n\tincrementgamestat GAME_STAT_USED_DAYCARE\n'
    b += '\tspecialvar VAR_RESULT, GetDaycareState\n\tgoto_if_eq VAR_RESULT, DAYCARE_ONE_MON, %sOneMore\n\trelease\n\tend\n\n' % P
    b += P + 'Bye::\n\tmsgbox %sComeAgain, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'OneMore::\n\tmsgbox %sOneMore, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sGive\n\tgoto %sBye\n\tend\n\n' % (T, P, P)
    b += P + 'OnlyOne::\n\tmsgbox %sOnlyOne, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'NoneAlive::\n\tmsgbox %sNoneAlive, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'OnlyTwoAlive::\n\tmsgbox %sOnlyTwoAlive, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'FayEgg::\n\tmsgbox %sGideonLooking, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Levels::\n\tspecialvar VAR_RESULT, GetNumLevelsGainedFromDaycare\n'
    b += '\tcall_if_ne VAR_RESULT, 0, %sGrown\n\treturn\n\n' % P
    b += P + 'Grown::\n\tmsgbox %sGrown, MSGBOX_DEFAULT\n\treturn\n\n' % T
    b += P + 'FayOne::\n\tmsgbox %sGoodToSee, MSGBOX_DEFAULT\n\tsetvar VAR_0x8004, 0\n\tcall %sLevels\n' % (T, P)
    b += '\tmsgbox %sOneMore, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sGive\n' % (T, P)
    b += '\tmsgbox %sTakeBack, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sRetrieve\n\tgoto %sBye\n\tend\n\n' % (T, P, P)
    b += P + 'FayTwo::\n\tmsgbox %sGoodToSee, MSGBOX_DEFAULT\n\tsetvar VAR_0x8004, 0\n\tcall %sLevels\n' % (T, P)
    b += '\tsetvar VAR_0x8004, 1\n\tcall %sLevels\n' % P
    b += '\tmsgbox %sTakeBack, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sRetrieve\n\tgoto %sBye\n\tend\n\n' % (T, P, P)
    b += P + 'Retrieve::\n\tspecialvar VAR_RESULT, CalculatePlayerPartyCount\n\tgoto_if_eq VAR_RESULT, PARTY_SIZE, %sFull\n' % P
    b += '\tspecialvar VAR_RESULT, GetDaycareState\n\tsetvar VAR_0x8004, 0\n'
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_ONE_MON, %sCost\n' % P
    b += '\tspecial ShowDaycareLevelMenu\n\tcopyvar VAR_0x8004, VAR_RESULT\n'
    b += '\tgoto_if_eq VAR_RESULT, DAYCARE_EXITED_LEVEL_MENU, %sBye\n\tgoto %sCost\n\tend\n\n' % (P, P)
    b += P + 'Cost::\n\tspecial GetDaycareCostAndPrepareString\n\tmsgbox %sCost, MSGBOX_YESNO\n' % T
    b += '\tgoto_if_eq VAR_RESULT, YES, %sPay\n\tgoto %sBye\n\tend\n\n' % (P, P)
    b += P + 'Pay::\n\tspecialvar VAR_RESULT, IsEnoughForCostInVar0x8005\n\tgoto_if_eq VAR_RESULT, 1, %sHandOver\n' % P
    b += '\tmsgbox %sNoMoney, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'HandOver::\n\tapplymovement %s, %s_Movement_NurseryFetch\n\twaitmovement 0\n' % (FAY, M)
    b += '\tspecialvar VAR_RESULT, TakePokemonFromDaycare\n\tspecial SubtractMoneyFromVar0x8005\n\tplayse SE_SHOP\n'
    b += '\tmsgbox %sHeresYourMon, MSGBOX_DEFAULT\n\twaitse\n\tplaymoncry VAR_RESULT, CRY_MODE_NORMAL\n' % T
    b += '\tmsgbox %sTookBack, MSGBOX_DEFAULT\n\twaitmoncry\n' % T
    b += '\tspecialvar VAR_RESULT, GetDaycareState\n\tgoto_if_eq VAR_RESULT, DAYCARE_ONE_MON, %sOther\n\tgoto %sBye\n\tend\n\n' % (P, P)
    b += P + 'Other::\n\tmsgbox %sOther, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sRetrieve\n\tgoto %sBye\n\tend\n\n' % (T, P, P)
    b += P + 'Full::\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%s_Movement_NurseryFetch:\n\tdelay_16\n\tface_left\n\tdelay_16\n\tdelay_16\n\tface_right\n\tdelay_16\n' % M
    b += '\tdelay_16\n\tface_down\n\tstep_end\n\n'
    TX = [
        ('FayEarly', ['FAY: This was the old nursery. Twenty years we minded POKéMON here, and there was always an EGG in the straw.',
                      'Then the ash came, and they just... stopped. Not one EGG since. Not on the whole farm.']),
        ('GideonEarly', ['GIDEON: I still turn the straw every morning. Habit. The POKéMON stopped breeding the year the ash fell.',
                         'Nothing grows, nothing nests. They know something we don\'t.']),
        ('Surprise', ['GIDEON: You! Come and look at this. I was turning the straw this morning and... there.',
                      'An EGG. The first one on this farm in eight years. FERN says the soil\'s on the mend. Maybe they knew before we did.',
                      'FAY says it should go with someone who\'s out there making things better. That\'s you.']),
        ('SurpriseAfter', ['GIDEON: It\'s off the old flock\'s line, I\'d wager. Keep it warm and keep walking.',
                           'Give us a little longer to mend the pens, and we\'ll open the nursery proper.']),
        ('SurpriseFull', ['GIDEON: Your arms are full! Make some room in your party and come back for it. It\'ll keep.']),
        ('GideonWait', ['GIDEON: Did it hatch? Ha! I\'m still mending the pens. Another few weeks and we\'ll take POKéMON in again.']),
        ('FayEggHint', ['FAY: GIDEON\'s been hollering for you all morning. Something in the straw! Go on, he\'s by the meadow gate.']),
        ('FayMid', ['FAY: That EGG was the best news this farm\'s had in eight years. We\'re fixing up the old pens.',
                    'Come back when things are a little further along, and we\'ll mind your POKéMON again.']),
        ('SeeFay', ['GIDEON: Our nursery\'s open again. The yard\'s half ash, but the POKéMON don\'t mind.',
                    'Talk to FAY by the farmhouse if you want us to mind one or two.']),
        ('WantEgg', ['GIDEON: Well, now. Look what turned up in the straw this morning. An EGG!',
                     'Your two were together the whole time. Do you want it?']),
        ('KeepEgg', ['GIDEON: You\'re sure? FAY\'s knitting it a little blanket already. Take it?']),
        ('IllKeepIt', ['GIDEON: Then FAY keeps it. She\'ll be pleased, mind.']),
        ('NoRoomEgg', ['GIDEON: Your arms are full. Make room in your party and come back for it.']),
        ('GotEgg', [BLUE + '{PLAYER} received the EGG from OLD GIDEON.']),
        ('CareForIt', ['GIDEON: Keep it warm and keep walking. The first thing born on this farm in eight years.']),
        ('OneFine', ['GIDEON: Your {STR_VAR_1}\'s out in the meadow. Eating our last good grass, the rascal.']),
        ('TwoFine', ['GIDEON: Your {STR_VAR_1} and {STR_VAR_2} are out in the meadow.']),
        ('Welcome', ['FAY: This was the old nursery. When the ash came I didn\'t have the heart to shut the gate.',
                     'GIDEON and I mind POKéMON again. Shall we raise one of yours?']),
        ('ComeAgain', ['FAY: Come back any time, dear. The kettle\'s always on.']),
        ('Which', ['FAY: Which one shall we look after?']),
        ('WellRaise', ['FAY: Hello, {STR_VAR_1}. We\'ll take good care of you.', 'Come back for it later, dear.']),
        ('OneMore', ['FAY: We\'ve room for one more. Two of them keep each other company. Leave another?']),
        ('OnlyOne', ['FAY: You\'ve only the one with you. You\'d have nobody on the road!']),
        ('NoneAlive', ['FAY: And what would you battle with, dear? Visit a clinic first.']),
        ('OnlyTwoAlive', ['FAY: You\'d be left with just one that can fight. Heal your team first.']),
        ('GideonLooking', ['FAY: GIDEON\'s been looking for you! Something turned up in the straw. Go on, he\'s by the meadow.']),
        ('Grown', ['FAY: By level, your {STR_VAR_1} has grown by {STR_VAR_2}.']),
        ('GoodToSee', ['FAY: There you are! Good to see you, dear.']),
        ('TakeBack', ['FAY: Would you like yours back?']),
        ('Cost', ['FAY: If you want your {STR_VAR_1} back, it\'s ¥{STR_VAR_2}. For the feed.']),
        ('NoMoney', ['FAY: Oh dear. That\'s not quite enough for the feed.']),
        ('HeresYourMon', ['FAY: Here you are. Brushed and fed.']),
        ('TookBack', [BLUE + '{PLAYER} took back {STR_VAR_1} from GRANNY FAY.']),
        ('Other', ['FAY: And the other one too?']),
        ('Full', ['FAY: Your party\'s full, dear. Make some room first.']),
    ]
    for k, paras in TX:
        b += text(T + k, paras)
    # ---- JEM, the egg move tutor (GIDEON's grandson), from badge 5 ----
    gl.place(M, 'LOCALID_NURSERY_JEM', 'OBJ_EVENT_GFX_BOY_1', (44, 10), P + 'Jem')
    J = P + 'Jem'
    b += J + '::\n\tlock\n\tfaceplayer\n\tgoto_if_lt VAR_ASHEN_STORY, %d, %sEarly\n' % (OPEN_FULL, J)
    b += '\tmsgbox %sJemAsk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sBye\n' % (T, J)
    b += J + 'Choose::\n\tsetmoverelearnerstate MOVE_RELEARNER_EGG_MOVES\n\tmsgbox %sJemWhich, MSGBOX_DEFAULT\n' % T
    b += '\tchooseboxmon SELECT_PC_MON_MOVE_RELEARNER\n\twaitstate\n'
    b += '\tgoto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, %sBye\n' % J
    b += '\tspecial IsSelectedMonEgg\n\tgoto_if_eq VAR_RESULT, TRUE, %sEgg\n' % J
    b += '\tspecial Special_HasMoveToRelearn\n\tgoto_if_eq VAR_RESULT, FALSE, %sNone\n' % J
    b += '\tmsgbox %sJemTeach, MSGBOX_DEFAULT\n\tspecial TeachMoveRelearnerMove\n' % T
    b += '\tmsgbox %sJemAgain, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, YES, %sChoose\n' % (T, J)
    b += J + 'Bye::\n\tmsgbox %sJemBye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += J + 'Egg::\n\tmsgbox %sJemEgg, MSGBOX_DEFAULT\n\tgoto %sChoose\n\tend\n\n' % (T, J)
    b += J + 'None::\n\tmsgbox %sJemNone, MSGBOX_DEFAULT\n\tgoto %sChoose\n\tend\n\n' % (T, J)
    b += J + 'Early::\n\tmsgbox %sJemEarly, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    for k, paras in [
        ('JemEarly', ['JEM: Grandpa says I can help out once the pens are fixed. I know all the old breeding moves, every one!']),
        ('JemAsk', ['JEM: POKéMON born on a farm know tricks the wild ones never learn. EGG MOVES, Grandpa calls them.',
                    'I can teach them to yours. For free! Grandpa says it\'s good for business. Want to?']),
        ('JemWhich', ['JEM: Which one?']),
        ('JemTeach', ['JEM: Okay! Which move?']),
        ('JemAgain', ['JEM: Another one?']),
        ('JemBye', ['JEM: Come back any time! I\'m always here. Grandpa won\'t let me go past the gate.']),
        ('JemEgg', ['JEM: That\'s an EGG! It can\'t learn anything yet, silly.']),
        ('JemNone', ['JEM: Hmm... that one doesn\'t have any EGG MOVES I can teach.']),
    ]:
        b += text(T + k, paras)
    gs.put_block(M, b)
    print('nursery written')


if __name__ == '__main__':
    main()
