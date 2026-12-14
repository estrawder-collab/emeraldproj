#!/usr/bin/env python3
"""Ashen Requiem: THE LANTERN PRESS RAFFLE, daily (round 21; re-runnable). Every edition of the LANTERN PRESS prints a
five-digit raffle number; TILLY at the Press (Lanternrow_Press) draws it once a day and checks it against the ID No. of
every POKeMON you own (party and PC: the vanilla lottery corner, src/lottery_corner.c). Matching last digits pay:
2 PP Up, 3 Bottle Cap, 4 Gold Bottle Cap, all 5 a Master Ball. Uses FLAG_DAILY_PICKED_LOTO_TICKET and
VAR_POKELOT_PRIZE_ITEM / _PLACE (a prize that didn't fit in the bag is kept for you).
Scripts between `@ >>> raffle` / `@ <<< raffle`.
"""
import sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'raffle'
M = 'Lanternrow_Press'
P, T = '%s_EventScript_Raffle' % M, '%s_Text_Raffle' % M


def main():
    # TILLY stands at 12,4 facing left (placed by hand: the room has no spot place() accepts)
    b = P + '::\n\tlock\n\tfaceplayer\n\tdotimebasedevents\n'
    b += '\tgoto_if_ne VAR_POKELOT_PRIZE_ITEM, ITEM_NONE, %sHeld\n' % P
    b += '\tgoto_if_set FLAG_DAILY_PICKED_LOTO_TICKET, %sTomorrow\n' % P
    b += '\tmsgbox %sIntro, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sNo\n' % (T, P)
    b += '\tsetflag FLAG_DAILY_PICKED_LOTO_TICKET\n'
    b += '\tspecial RetrieveLotteryNumber\n\tcopyvar VAR_0x8008, VAR_RESULT\n\tspecial BufferLottoTicketNumber\n'
    b += '\tmsgbox %sNumber, MSGBOX_DEFAULT\n\tplayse SE_PC_ON\n\twaitse\n\tdelay 30\n\tplayse SE_SELECT\n\tdelay 20\n\tplayse SE_SELECT\n\tdelay 40\n' % T
    b += '\tcopyvar VAR_RESULT, VAR_0x8008\n\tspecial PickLotteryCornerTicket\n'
    b += '\tgoto_if_eq VAR_0x8004, 0, %sNoMatch\n' % P
    b += '\tincrementgamestat GAME_STAT_WON_POKEMON_LOTTERY\n'
    b += '\tcall_if_eq VAR_0x8006, 0, %sParty\n\tcall_if_eq VAR_0x8006, 1, %sPC\n' % (P, P)
    b += '\tbufferitemname STR_VAR_1, VAR_0x8005\n'
    for k in range(1, 5):
        b += '\tcall_if_eq VAR_0x8004, %d, %sDigits%d\n' % (k, P, k)
    b += '\tgiveitem VAR_0x8005\n\tgoto_if_eq VAR_RESULT, FALSE, %sNoRoom\n' % P
    b += '\tmsgbox %sBye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Party::\n\tmsgbox %sParty, MSGBOX_DEFAULT\n\treturn\n\n' % T
    b += P + 'PC::\n\tmsgbox %sPC, MSGBOX_DEFAULT\n\treturn\n\n' % T
    for k, n in ((1, 'two'), (2, 'three'), (3, 'four'), (4, 'all five')):
        b += P + 'Digits%d::\n\tmsgbox %sDigits%d, MSGBOX_DEFAULT\n\treturn\n\n' % (k, T, k)
        b += text(T + 'Digits%d' % k, ['TILLY: %s digits match! That wins the %s prize: one {STR_VAR_1}!' %
                                      (n[0].upper() + n[1:], ['fourth', 'third', 'second', 'first'][k - 1])])
    b += P + 'NoMatch::\n\tmsgbox %sNoMatch, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'NoRoom::\n\tcopyvar VAR_POKELOT_PRIZE_PLACE, VAR_0x8004\n\tcopyvar VAR_POKELOT_PRIZE_ITEM, VAR_0x8005\n'
    b += '\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Held::\n\tmsgbox %sHeld, MSGBOX_DEFAULT\n\tgiveitem VAR_POKELOT_PRIZE_ITEM\n' % T
    b += '\tgoto_if_eq VAR_RESULT, FALSE, %sStillNoRoom\n' % P
    b += '\tsetvar VAR_POKELOT_PRIZE_ITEM, ITEM_NONE\n\tsetvar VAR_POKELOT_PRIZE_PLACE, 0\n\trelease\n\tend\n\n'
    b += P + 'StillNoRoom::\n\tmsgbox %sNoRoom, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'Tomorrow::\n\tmsgbox %sTomorrow, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += P + 'No::\n\tmsgbox %sNo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'Intro', ['TILLY: Every edition of the PRESS prints a raffle number at the bottom of page four. Folk check it against the ID No. on their POKeMON.',
                            'Match the last digits of any POKeMON you own, in your party or in a PC box, and you win. Shall I draw today\'s number?'])
    b += text(T + 'Number', ['TILLY: Today\'s number is {STR_VAR_1}. Let me check it against the ledger of your POKeMON...'])
    b += text(T + 'Party', ['TILLY: Your {STR_VAR_1}\'s ID No. matches!'])
    b += text(T + 'PC', ['TILLY: The ID No. of your {STR_VAR_1}, in a PC box, matches!'])
    b += text(T + 'NoMatch', ['TILLY: No luck, I\'m afraid. Not even two digits. There\'s always tomorrow\'s edition.'])
    b += text(T + 'Bye', ['TILLY: Congratulations! The PRESS will print your name on page four tomorrow.'])
    b += text(T + 'NoRoom', ['TILLY: Your BAG is full! I\'ll keep the prize behind the counter for you. Come back with some room.'])
    b += text(T + 'Held', ['TILLY: Here\'s the prize I kept for you!'])
    b += text(T + 'Tomorrow', ['TILLY: Today\'s number\'s been drawn. New edition, new number: come back tomorrow.'])
    b += text(T + 'No', ['TILLY: Fair enough. The number\'s on page four if you change your mind.'])
    gs.put_block(M, b)
    print('raffle written')


if __name__ == '__main__':
    main()
