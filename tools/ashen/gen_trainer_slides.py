#!/usr/bin/env python3
"""Ashen Requiem: mid-battle lines for the leaders, Corin, the League and the postgame bosses (Dec 2026, re-runnable).

Expansion's trainer slides: the trainer slides back in and says a line when they send out their LAST POKeMON, or
use their gimmick (Mega Evolution / Z-Move / Dynamax / Tera). Written into src/trainer_slide.c's sTrainerSlides between
`// >>> ashen slides` / `// <<< ashen slides`. Keys are the trainer constants (our TRAINER_* aliases of recycled
vanilla slots). Each line must fit the battle message box: two lines of 208 px in FONT_NORMAL (checked here).
    python3 tools/ashen/gen_trainer_slides.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'species'))
from add_species import px_width

LAST, LOW, MEGA, Z, DYNA, TERA = ('TRAINER_SLIDE_SELF_LAST_SWITCHIN', 'TRAINER_SLIDE_SELF_LAST_LOW_HP',
    'TRAINER_SLIDE_SELF_MEGA_EVOLUTION', 'TRAINER_SLIDE_SELF_Z_MOVE', 'TRAINER_SLIDE_SELF_DYNAMAX', 'TRAINER_SLIDE_SELF_TERA')

SLIDES = {
    # ---- the story: leaders (gimmick from Nadia on), Corin, Calloway, Ilse
    'TRAINER_DEX_HARROW_1': {LAST: "The tide's going out on me.\nOne more cast, then."},
    'TRAINER_NADIA_KURZ_1': {Z: "Every rivet in this yard,\nall at once!",
                             LAST: "Down to the last girder.\nIt'll hold. It has to."},
    'TRAINER_FERN_OKONKWO_1': {Z: "Roots under ash still grow.\nWatch them push through!",
                               LAST: "One bed left. I've coaxed\ngreen out of worse soil."},
    'TRAINER_BRAM_HOLLOWAY_1': {DYNA: "Stoke it! Let the whole\nKILN see this fire!",
                                LAST: "Last coal in the furnace.\nIt burns the hottest."},
    'TRAINER_CORIN_LANTERN_TINKATUFF': {TERA: "Don't look at me like that.\nI'm not done yet!"},
    'TRAINER_CORIN_LANTERN_LAMPENT': {TERA: "Don't look at me like that.\nI'm not done yet!"},
    'TRAINER_VESPER_LANE_1': {MEGA: "I read this turn a week ago.\nIt ends the same way.",
                              LAST: "The cards are thin now.\nOne left to turn."},
    'TRAINER_CORIN_TOWER_TINKATON': {MEGA: "The COVENANT says burn it.\nMaybe they're right!"},
    'TRAINER_CORIN_TOWER_CHANDELURE': {MEGA: "The COVENANT says burn it.\nMaybe they're right!"},
    'TRAINER_JUNO_AND_TAL_1': {MEGA: "JUNO: Full current!\nTAL: Every line live!",
                               LAST: "TAL: Last circuit.\nJUNO: Then we overload it!"},
    'TRAINER_FATHER_OSRIC_1': {TERA: "Let the vigil candle\nburn through the dark.",
                               LAST: "One soul still kneels.\nThe vigil isn't over."},
    'TRAINER_SKYE_ARDEN_1': {DYNA: "Full throttle! Clear the\nsky over the SKYWAY!",
                             LAST: "Last plane in the air.\nI've landed on less."},
    'TRAINER_SPIRE_CALLOWAY': {MEGA: "The DIRECTOR pays for the\nbest. Let me show you why."},
    'TRAINER_MARA_THANE_1': {TERA: "My father built this city.\nI'll be the one to mend it.",
                             LAST: "Last bloom on the roof.\nIt's still standing."},
    'TRAINER_CORIN_CORE_TINKATON': {DYNA: "If the CORE goes, I go with\nit. Hit me with everything!",
                                    LAST: "Last one. Don't you dare\nhold back. Not now."},
    'TRAINER_CORIN_CORE_CHANDELURE': {DYNA: "If the CORE goes, I go with\nit. Hit me with everything!",
                                      LAST: "Last one. Don't you dare\nhold back. Not now."},
    'TRAINER_ILSE_MARROW_1': {MEGA: "I signed that report. I won't\nsign away this fight.",
                              LAST: "That's my last. Whatever\nhappens, you've earned it."},
    # ---- the League
    'TRAINER_ELITE_SABLE': {MEGA: "The badge says stand down.\nI don't take orders from it.",
                            LAST: "Last one left on patrol.\nNo backup is coming."},
    'TRAINER_ELITE_MOIRA': {MEGA: "Four hundred and twelve.\nI signed every one.",
                            LAST: "One more name to write.\nDon't let it be yours."},
    'TRAINER_ELITE_VERA': {MEGA: "One key, one lock. I kept it\nsimple. That was the flaw.",
                           LAST: "Down to the last seal.\nIt holds. It always held."},
    'TRAINER_ELITE_VARRICK': {MEGA: "I cleared the sky that night.\nNow I'll clear this field.",
                              LAST: "Last wing in the air.\nHold formation."},
    'TRAINER_CHAMPION_AUREL': {DYNA: "HALCYON doesn't lose.\nIt outlasts.",
                               LAST: "One left. CINDERHALL was\nbuilt on less than this."},
    # ---- the postgame: the Meridian's Elites and Aurel, rematches, bosses
    'TRAINER_MERIDIAN_SABLE': {MEGA: "Off duty or not,\nI still hit hard."},
    'TRAINER_MERIDIAN_MOIRA': {MEGA: "The ledger's closed.\nI'm still counting."},
    'TRAINER_MERIDIAN_VERA': {MEGA: "I rebuilt the safety.\nTwo keys this time."},
    'TRAINER_MERIDIAN_VARRICK': {MEGA: "No orders up here.\nJust the wind and me."},
    'TRAINER_MERIDIAN_AUREL': {DYNA: "The siren never sounded.\nHear this instead!",
                               LAST: "Last card, at the top\nof the mast."},
    'TRAINER_DEX_REMATCH': {LAST: "Rain's back in SALTGATE.\nSo am I. Last cast!"},
    'TRAINER_NADIA_REMATCH': {LAST: "The yard's got new steel.\nLast girder going up!"},
    'TRAINER_FERN_REMATCH': {LAST: "MIREWOOD is still black.\nI'll make it green yet."},
    'TRAINER_BRAM_REMATCH': {LAST: "Fires out at the KILN?\nNot this one."},
    'TRAINER_VESPER_REMATCH': {MEGA: "I didn't read you right\nthe first time. Now I do.",
                               LAST: "The last card. I never\nlike turning it over."},
    'TRAINER_JUNO_AND_TAL_REMATCH': {MEGA: "JUNO: Grid's still live!\nTAL: For one more round!",
                                     LAST: "TAL: Last circuit.\nJUNO: Then we overload it!"},
    'TRAINER_OSRIC_REMATCH': {MEGA: "Every candle is lit now.\nOne more vigil.",
                              LAST: "One soul still kneels.\nThe vigil isn't over."},
    'TRAINER_SKYE_REMATCH': {DYNA: "Last run before landing.\nStrap in!"},
    'TRAINER_MARA_REMATCH': {TERA: "My father's gone.\nThe garden stays.",
                             LAST: "Last bloom on the roof.\nIt's still standing."},
    'TRAINER_ILSE_REMATCH': {MEGA: "An old woman's last stand.\nDon't you dare go easy.",
                             LAST: "That's my last. Make\nit count."},
    'TRAINER_CORIN_TINKATON_REMATCH': {MEGA: "The pipes can wait.\nThis can't!"},
    'TRAINER_CORIN_CHANDELURE_REMATCH': {MEGA: "The pipes can wait.\nThis can't!"},
    'TRAINER_WREN_1': {LAST: "Last bit of scrap in the heap.\nI can build anything from it."},
    'TRAINER_CALLOWAY_REACH_BURN': {MEGA: "Still the best money\ncan buy. Watch.",
                                    LAST: "Nowhere left to run.\nSo I'll stand."},
    'TRAINER_CALLOWAY_REACH_SEAL': {MEGA: "Still the best money\ncan buy. Watch.",
                                    LAST: "Nowhere left to run.\nSo I'll stand."},
    'TRAINER_MIRE_MAELIS': {LAST: "The fire wants one more.\nI'll give it."},
    'TRAINER_MIRE_VOSS': {LAST: "Decon protocol says fall\nback. I'm not falling back."},
    'TRAINER_CINDER_EMBRY': {LAST: "The keeper's flame doesn't\ngo out. Not tonight."},
    'TRAINER_CINDER_PELL': {LAST: "The demolition order stands.\nOne more signature."},
    'TRAINER_RELAY_KINDLE': {LAST: "Burn the drives.\nBurn all of it!"},
    'TRAINER_RELAY_HASK': {LAST: "One partition left.\nI'll wipe it myself."},
    'TRAINER_UNDERTOW_VARN': {LAST: "The ground remembers the\nheat. So do I."},
    'TRAINER_UNDERTOW_REIN': {LAST: "Counsel moves for\na final motion."},
    'TRAINER_RESIDENCE_HERALD': {LAST: "Hear me, little ember!\nOne more sermon!"},
    'TRAINER_RESIDENCE_HOLLIS': {LAST: "One asset left. I'll\nliquidate it myself."},
    'TRAINER_BREAKWATER_ODO': {LAST: "Last lamp on the\nbreakwater. Keep it lit."},
    'TRAINER_BREAKWATER_QUENT': {LAST: "The harbor closes at dusk.\nYou're out of time."},
    'TRAINER_CAMP_SELWYN': {LAST: "Detainee 214, last verse.\nSing it with me."},
    'TRAINER_CAMP_VALE': {LAST: "Name, number, release.\nYou're not released yet."},
    'TRAINER_STACK_MAGDA': {LAST: "Stoke the stack!\nOne more burn!"},
    'TRAINER_STACK_TARRANT': {LAST: "Three failed inspections.\nThis one I'll pass."},
    'TRAINER_CIRCUIT_LIORA': {LAST: "Final bout of the set!\nGive the crowd a show!"},
}


def check():
    bad = []
    for t, d in SLIDES.items():
        for k, text in d.items():
            lines = text.split('\n')
            if len(lines) > 2: bad.append((t, k, 'more than two lines'))
            for l in lines:
                w = px_width(l)
                if w > 208: bad.append((t, k, l, w))
    assert not bad, bad


def block():
    out = ['        // >>> ashen slides (tools/ashen/gen_trainer_slides.py)']
    for t, d in SLIDES.items():
        out.append('        [%s] =' % t)
        out.append('        {')
        for k, text in d.items():
            out.append('            [%s] = COMPOUND_STRING("%s{PAUSE_UNTIL_PRESS}"),' % (k, text.replace('\n', '\\n')))
        out.append('        },')
    out.append('        // <<< ashen slides')
    return '\n'.join(out) + '\n'


def main():
    check()
    p = 'src/trainer_slide.c'
    s = open(p).read()
    m = re.search(r'        // >>> ashen slides.*?// <<< ashen slides\n', s, re.S)
    if m:
        s = s[:m.start()] + block() + s[m.end():]
    else:
        old = 'static const u8* const sTrainerSlides[DIFFICULTY_COUNT][TRAINER_PARTNER(PARTNER_COUNT)][TRAINER_SLIDE_COUNT] =\n{\n    [DIFFICULTY_NORMAL] =\n    {\n'
        assert s.count(old) == 1
        s = s.replace(old, old + block())
    open(p, 'w').write(s)
    print('trainer slides:', len(SLIDES), 'trainers,', sum(len(d) for d in SLIDES.values()), 'lines')


if __name__ == '__main__':
    main()
