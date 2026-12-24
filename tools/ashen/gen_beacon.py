#!/usr/bin/env python3
"""Ashen Requiem: THE FLARE RUN, a time trial on the OLD HIGHWAY (round 42; re-runnable; run after the other quest
generators, since it places things the same way and avoids theirs).

The night of the ASHFALL the sirens never sounded. VESNA, a Lantern Press runner, lit road flares down the whole highway to
turn the traffic back from the burning city. She runs it again every day, and from story 16 she'll time you:
light the five ROAD FLARES set out along the road (any order: walk up to one and press A, no text while the clock runs),
then come back and talk to her. The clock counts game frames (`AshenBeaconTick` from OverworldBasic, once per pass, so
GAME SPEED changes nothing and battles stop it). Leaving the highway calls the run off. Par times come from the shortest
tour (BFS over the finished map, start -> every flare -> back): GOLD needs the bike, SILVER running, BRONZE walking.
Each tier pays once (BRONZE Rare Candy x2, SILVER Quick Claw + Ability Capsule, GOLD Choice Scarf; a faster tier also
pays the slower ones you haven't had), and any finish within BRONZE pays a Rare Candy once a day (FLAG_DAILY_ASHEN_RUN).
Flares: LOCALID_FLARE_1-5 = OBJ_EVENT_GFX_VAR_1-5 (unlit / lit candle), set on transition and swapped when lit.
State: VAR_ASHEN_RUN (= VAR_PETALBURG_CITY_STATE 0x4057, vanilla-only): lit 0-4, tiers paid 8-10, called off 12, met 13,
running 15; VAR_ASHEN_RUN_TIME (= VAR_SLATEPORT_CITY_STATE 0x4058) frames; VAR_ASHEN_RUN_BEST (= VAR_RUSTBORO_CITY_STATE
0x405A) frames, 0 = none. src/ashen_beacon.c (written here). Scripts sit between `@ >>> flare run` / `@ <<< flare run`.
"""
import json, re, sys
from collections import deque
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'flare run'
gs.TAG = TAG
M = 'OldHighway'
VESNA = ('LOCALID_FLARE_VESNA', 'OBJ_EVENT_GFX_RUNNING_TRIATHLETE_F', (5, 6))
FLARES = [(20, 13), (38, 6), (58, 13), (78, 6), (95, 13)]
STORY = 16
# frames per tile: bike (Mach) ~4, running 8, walking 16; par = tour * factor + slack for talking and turns
# gold (6, 330) since round 43: a headless Mach Bike run of the 220-tile tour has 38 turns and each turn costs the bike
# its speed (a perfect line ~1320 frames, a careful one ~1650, running ~1850), so (5, 240) = 1340 needed a perfect run
PAR = {'gold': (6, 330), 'silver': (9, 300), 'bronze': (17, 420)}

C = r'''// Ashen Requiem: THE FLARE RUN, a time trial on the OLD HIGHWAY (tools/ashen/gen_beacon.py writes this file).
// VAR_ASHEN_RUN: lit 0-4, tiers paid 8-10 (gold, silver, bronze), called off 12, met 13, running 15.
// VAR_ASHEN_RUN_TIME = frames so far (game frames: counted once per overworld pass), VAR_ASHEN_RUN_BEST = best (0 none).
#include "global.h"
#include "event_data.h"
#include "string_util.h"
#include "text.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/vars.h"

#define FLARE_COUNT   5
#define RUN_RUNNING   (1 << 15)
#define RUN_MET       (1 << 13)
#define RUN_CALLED    (1 << 12)
#define RUN_PAID(t)   (1 << (8 + (t)))
#define PAR_GOLD      %(gold)d
#define PAR_SILVER    %(silver)d
#define PAR_BRONZE    %(bronze)d

static u32 LitCount(u32 v)
{
    u32 i, n = 0;
    for (i = 0; i < FLARE_COUNT; i++)
        n += (v >> i) & 1;
    return n;
}

static void SetFlareGfx(u32 v)
{
    u32 i;
    for (i = 0; i < FLARE_COUNT; i++)
        VarSet(VAR_OBJ_GFX_ID_1 + i, ((v & RUN_RUNNING) && ((v >> i) & 1)) ? OBJ_EVENT_GFX_ASHEN_CANDLE
                                                                           : OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT);
}

// once per overworld pass: the clock, and leaving the highway calls the run off
void AshenBeaconTick(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), t;
    if (!(v & RUN_RUNNING))
        return;
    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_OLD_HIGHWAY)
     || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLD_HIGHWAY))
    {
        VarSet(VAR_ASHEN_RUN, (v & ~RUN_RUNNING) | RUN_CALLED);
        return;
    }
    t = VarGet(VAR_ASHEN_RUN_TIME);
    if (t < 0xFFFF)
        VarSet(VAR_ASHEN_RUN_TIME, t + 1);
}

// ON_TRANSITION: the flares' look
void AshenBeaconSetGfx(void)
{
    SetFlareGfx(VarGet(VAR_ASHEN_RUN));
}

static void BufferTime(u8 *dst, u32 frames)
{
    u32 tenths = frames * 10 / 60, min = tenths / 600, sec = (tenths / 10) %% 60;
    u8 *p = ConvertIntToDecimalStringN(dst, min, STR_CONV_MODE_LEFT_ALIGN, 2);
    *p++ = CHAR_COLON;
    p = ConvertIntToDecimalStringN(p, sec, STR_CONV_MODE_LEADING_ZEROS, 2);
    *p++ = CHAR_PERIOD;
    ConvertIntToDecimalStringN(p, tenths %% 10, STR_CONV_MODE_LEFT_ALIGN, 1);
}

// VAR_RESULT = 0 idle, 1 running, 2 called off (the note is cleared); VAR_0x8005 = flares lit; STR_VAR_1 = time so far,
// STR_VAR_2 = best (or "--"), VAR_0x8006 = TRUE if there is a best
void AshenBeaconStatus(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), best = VarGet(VAR_ASHEN_RUN_BEST);
    gSpecialVar_0x8005 = LitCount(v);
    BufferTime(gStringVar1, VarGet(VAR_ASHEN_RUN_TIME));
    gSpecialVar_0x8006 = best != 0;
    if (best)
        BufferTime(gStringVar2, best);
    else
        StringCopy(gStringVar2, COMPOUND_STRING("--"));
    if (v & RUN_RUNNING)
        gSpecialVar_Result = 1;
    else if (v & RUN_CALLED)
    {
        VarSet(VAR_ASHEN_RUN, v & ~RUN_CALLED);
        gSpecialVar_Result = 2;
    }
    else
        gSpecialVar_Result = 0;
}

void AshenBeaconMeet(void)
{
    VarSet(VAR_ASHEN_RUN, VarGet(VAR_ASHEN_RUN) | RUN_MET);
}

// GO: flares out, clock at zero
void AshenBeaconStart(void)
{
    u32 v = (VarGet(VAR_ASHEN_RUN) & ~(0x1F | RUN_CALLED)) | RUN_RUNNING;
    VarSet(VAR_ASHEN_RUN, v);
    VarSet(VAR_ASHEN_RUN_TIME, 0);
    SetFlareGfx(v);
}

// VAR_0x8004 = flare -> lights it during a run: VAR_RESULT = flares lit now; 0xFF if no run or already lit
void AshenBeaconLight(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), i = gSpecialVar_0x8004;
    if (!(v & RUN_RUNNING) || i >= FLARE_COUNT || ((v >> i) & 1))
    {
        gSpecialVar_Result = 0xFF;
        return;
    }
    v |= 1 << i;
    VarSet(VAR_ASHEN_RUN, v);
    SetFlareGfx(v);
    gSpecialVar_Result = LitCount(v);
}

// all five lit: the run ends. STR_VAR_1 = time, STR_VAR_2 = best, VAR_RESULT = tier (0 gold, 1 silver, 2 bronze,
// 3 none), VAR_0x8006 = TRUE for a new best
void AshenBeaconFinish(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN), t = VarGet(VAR_ASHEN_RUN_TIME), best = VarGet(VAR_ASHEN_RUN_BEST);
    VarSet(VAR_ASHEN_RUN, v & ~RUN_RUNNING);
    gSpecialVar_0x8006 = (best == 0 || t < best);
    if (gSpecialVar_0x8006)
        VarSet(VAR_ASHEN_RUN_BEST, best = t);
    BufferTime(gStringVar1, t);
    BufferTime(gStringVar2, best);
    gSpecialVar_Result = t <= PAR_GOLD ? 0 : t <= PAR_SILVER ? 1 : t <= PAR_BRONZE ? 2 : 3;
}

// VAR_0x8004 = tier reached -> VAR_RESULT = the slowest tier at or above it not yet paid (marked paid now), 3 if none
void AshenBeaconNextReward(void)
{
    u32 v = VarGet(VAR_ASHEN_RUN);
    s32 t;
    for (t = 2; t >= (s32)gSpecialVar_0x8004; t--)
    {
        if (!(v & RUN_PAID(t)))
        {
            VarSet(VAR_ASHEN_RUN, v | RUN_PAID(t));
            gSpecialVar_Result = t;
            return;
        }
    }
    gSpecialVar_Result = 3;
}

// STR_VAR_1 / _2 / _3 = the gold / silver / bronze par times
void AshenBeaconBufferPars(void)
{
    BufferTime(gStringVar1, PAR_GOLD);
    BufferTime(gStringVar2, PAR_SILVER);
    BufferTime(gStringVar3, PAR_BRONZE);
}
'''
SPECIALS = ['Status', 'Meet', 'Start', 'Light', 'Finish', 'NextReward', 'BufferPars', 'SetGfx']


def plumbing(pars):
    p = 'include/constants/vars.h'; s = open(p).read()
    if 'VAR_ASHEN_RUN ' in s: s = None          # already there: leave vars.h alone (a header change rebuilds everything)
    else: s = re.sub(r'\n// Ashen Requiem: THE FLARE RUN.*?\n(?=\n|#)', '\n', s, flags=re.S)
    if s is not None: s = re.sub(r'\n#define VAR_ASHEN_RUN(_TIME|_BEST)? .*', '', s)
    add = ('\n// Ashen Requiem: THE FLARE RUN (gen_beacon.py) on vanilla-only state vars\n'
           '#define VAR_ASHEN_RUN       VAR_PETALBURG_CITY_STATE // lit 0-4, paid 8-10, called off 12, met 13, running 15\n'
           '#define VAR_ASHEN_RUN_TIME  VAR_SLATEPORT_CITY_STATE // frames this run\n'
           '#define VAR_ASHEN_RUN_BEST  VAR_RUSTBORO_CITY_STATE  // best frames, 0 = none\n')
    if s is not None:
        s = s.replace('\n#define VAR_ROUTE101_STATE ', add + '\n#define VAR_ROUTE101_STATE ', 1)
        assert 'VAR_ASHEN_RUN ' in s
        open(p, 'w').write(s)
    p = 'include/constants/flags.h'; s = open(p).read()
    s = s.replace('#define FLAG_UNUSED_0x933                           (DAILY_FLAGS_START + 0x13) // Unused Flag',
                  '#define FLAG_DAILY_ASHEN_RUN                        (DAILY_FLAGS_START + 0x13) // Ashen Requiem: the flare run (gen_beacon.py)')
    assert 'FLAG_DAILY_ASHEN_RUN' in s; open(p, 'w').write(s)
    open('src/ashen_beacon.c', 'w').write(C % pars)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenBeaconStatus' not in s:
        s = s.replace('\tdef_special AshenStrayNextReward\n', '\tdef_special AshenStrayNextReward\n' + ''.join(
            '\tdef_special AshenBeacon%s\n' % n for n in SPECIALS), 1)
        assert 'AshenBeaconStatus' in s
    open(p, 'w').write(s)
    p = 'src/overworld.c'; s = open(p).read()
    if 'AshenBeaconTick' not in s:
        s = s.replace('void AshenUncaughtMarkUpdate(void);\n', 'void AshenUncaughtMarkUpdate(void);\nvoid AshenBeaconTick(void);\n', 1)
        s = s.replace('    AshenUncaughtMarkUpdate();\n', '    AshenUncaughtMarkUpdate();\n    AshenBeaconTick();\n', 1)
        assert 'AshenBeaconTick();' in s
    open(p, 'w').write(s)
    p = 'src/start_menu.c'; s = open(p).read()
    if 'FLAG_DAILY_ASHEN_RUN' not in s:
        s = s.replace('    {COMPOUND_STRING("BUGS"),   FLAG_DAILY_ASHEN_BUG,          23},\n',
                      '    {COMPOUND_STRING("BUGS"),   FLAG_DAILY_ASHEN_BUG,          23},\n'
                      '    {COMPOUND_STRING("RUN"),    FLAG_DAILY_ASHEN_RUN,          %d},\n' % STORY, 1)
        assert 'FLAG_DAILY_ASHEN_RUN' in s
    open(p, 'w').write(s)


def make_static(lid, gfx):
    j = json.load(open('data/maps/%s/map.json' % M))
    for o in j['object_events']:
        if o.get('local_id') == lid:
            o['movement_type'] = 'MOVEMENT_TYPE_NONE' if gfx else 'MOVEMENT_TYPE_FACE_DOWN'
            if gfx: o['graphics_id'] = gfx
    open('data/maps/%s/map.json' % M, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    cr._maps[M] = j


def tour_length(start, flares):
    """shortest walk start -> every flare (stand next to it) -> back next to the start, by BFS + best order"""
    import itertools
    j = cr.map_json(M)
    L, beh = cr.layout(j['layout'])
    occ = {(o['x'], o['y']) for o in j['object_events']}
    def free(x, y):
        return 0 <= x < L.W and 0 <= y < L.H and L.get(x, y)[1] == 0 and (x, y) not in occ and \
            not any(w in beh[(x, y)] for w in cr.SURF) and beh[(x, y)] not in cr.JUMP
    def dist(a):
        D = {a: 0}; q = deque([a])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                if n not in D and free(*n):
                    D[n] = D[(x, y)] + 1; q.append(n)
        return D
    def near(p):
        return [(p[0] + dx, p[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if free(p[0] + dx, p[1] + dy)]
    pts = [near(start)[0]] + [near(f) for f in flares]
    Ds = {}
    def d(a, b):
        if a not in Ds: Ds[a] = dist(a)
        return min(Ds[a].get(c, 10 ** 6) for c in b) if isinstance(b, list) else Ds[a].get(b, 10 ** 6)
    best = None
    for order in itertools.permutations(range(len(flares))):
        cur, tot = pts[0], 0
        for k in order:
            cands = pts[k + 1]
            step = min(cands, key=lambda c: d(cur, c))
            tot += d(cur, step); cur = step
        tot += d(cur, pts[0])
        best = tot if best is None or tot < best else best
    return best


def main():
    S0 = '%s_EventScript_FlareRun' % M
    T0 = '%s_Text_FlareRun' % M
    for i, target in enumerate(FLARES):
        lid = 'LOCALID_FLARE_%d' % (i + 1)
        gl.place(M, lid, 'OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT', target, '%sFlare%d' % (S0, i + 1))
        make_static(lid, 'OBJ_EVENT_GFX_VAR_%d' % (i + 1))
    lid, gfx, target = VESNA
    gl.place(M, lid, gfx, target, S0)
    make_static(lid, None)
    j = cr.map_json(M)
    pos = {o['local_id']: (o['x'], o['y']) for o in j['object_events'] if o.get('local_id', '').startswith('LOCALID_FLARE_')}
    tour = tour_length(pos['LOCALID_FLARE_VESNA'], [pos['LOCALID_FLARE_%d' % (i + 1)] for i in range(5)])
    pars = {k: tour * f + slack for k, (f, slack) in PAR.items()}
    print('tour %d tiles, pars %s' % (tour, pars))
    plumbing(pars)
    gs.add_transition(M, '%s_OnTransitionFlareRun' % M)
    blk = '%s_OnTransitionFlareRun::\n\tspecial AshenBeaconSetGfx\n\treturn\n\n' % M
    for i in range(5):
        S = '%sFlare%d' % (S0, i + 1)
        blk += '''%(S)s::
	lock
	setvar VAR_0x8004, %(i)d
	special AshenBeaconLight
	goto_if_eq VAR_RESULT, 0xFF, %(S0)sFlareIdle
	removeobject LOCALID_FLARE_%(n)d
	addobject LOCALID_FLARE_%(n)d
	playse SE_M_EMBER
	goto_if_eq VAR_RESULT, 5, %(S0)sFlareAll
	release
	end

''' % {'S': S, 'S0': S0, 'i': i, 'n': i + 1}
    blk += '''%(S0)sFlareAll::
	waitse
	msgbox %(T0)sAllLit, MSGBOX_DEFAULT
	release
	end

%(S0)sFlareIdle::
	special AshenBeaconStatus
	goto_if_eq VAR_RESULT, 1, %(S0)sFlareEnd
	msgbox %(T0)sFlare, MSGBOX_DEFAULT
%(S0)sFlareEnd::
	release
	end

%(S0)s::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, %(story)d, %(S0)sEarly
	special AshenBeaconStatus
	goto_if_eq VAR_RESULT, 1, %(S0)sRunning
	goto_if_eq VAR_RESULT, 2, %(S0)sCalledOff
	setvar VAR_0x8005, VAR_ASHEN_RUN
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, %(S0)sAsk
	msgbox %(T0)sIntro, MSGBOX_DEFAULT
	special AshenBeaconMeet
%(S0)sAsk::
	special AshenBeaconStatus
	goto_if_eq VAR_0x8006, FALSE, %(S0)sAskNoBest
	msgbox %(T0)sBest, MSGBOX_DEFAULT
%(S0)sAskNoBest::
	special AshenBeaconBufferPars
	msgbox %(T0)sPars, MSGBOX_DEFAULT
	msgbox %(T0)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S0)sNo
	msgbox %(T0)sReady, MSGBOX_DEFAULT
	special AshenBeaconStart
''' % {'S0': S0, 'T0': T0, 'story': STORY}
    for i in range(5):
        blk += '\tremoveobject LOCALID_FLARE_%d\n\taddobject LOCALID_FLARE_%d\n' % (i + 1, i + 1)
    blk += '''	playse SE_BALL_OPEN
	release
	end

%(S0)sNo::
	msgbox %(T0)sNo, MSGBOX_DEFAULT
	release
	end

%(S0)sEarly::
	msgbox %(T0)sEarly, MSGBOX_DEFAULT
	release
	end

%(S0)sCalledOff::
	msgbox %(T0)sCalledOff, MSGBOX_DEFAULT
	goto %(S0)sAsk

%(S0)sRunning::
	goto_if_eq VAR_0x8005, 5, %(S0)sFinish
	buffernumberstring STR_VAR_3, VAR_0x8005
	msgbox %(T0)sKeepGoing, MSGBOX_DEFAULT
	release
	end

%(S0)sFinish::
	special AshenBeaconFinish
	copyvar VAR_0x8009, VAR_RESULT
	playfanfare MUS_OBTAIN_ITEM
	msgbox %(T0)sTime, MSGBOX_DEFAULT
	waitfanfare
	goto_if_eq VAR_0x8006, FALSE, %(S0)sTier
	msgbox %(T0)sRecord, MSGBOX_DEFAULT
%(S0)sTier::
	goto_if_eq VAR_0x8009, 0, %(S0)sGold
	goto_if_eq VAR_0x8009, 1, %(S0)sSilver
	goto_if_eq VAR_0x8009, 2, %(S0)sBronze
	msgbox %(T0)sSlow, MSGBOX_DEFAULT
	release
	end

%(S0)sGold::
	msgbox %(T0)sGold, MSGBOX_DEFAULT
	goto %(S0)sPayLoop
%(S0)sSilver::
	msgbox %(T0)sSilver, MSGBOX_DEFAULT
	goto %(S0)sPayLoop
%(S0)sBronze::
	msgbox %(T0)sBronze, MSGBOX_DEFAULT
%(S0)sPayLoop::
	copyvar VAR_0x8004, VAR_0x8009
	special AshenBeaconNextReward
	goto_if_eq VAR_RESULT, 2, %(S0)sPayBronze
	goto_if_eq VAR_RESULT, 1, %(S0)sPaySilver
	goto_if_eq VAR_RESULT, 0, %(S0)sPayGold
	goto_if_set FLAG_DAILY_ASHEN_RUN, %(S0)sBye
	setflag FLAG_DAILY_ASHEN_RUN
	msgbox %(T0)sDaily, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY
%(S0)sBye::
	msgbox %(T0)sBye, MSGBOX_DEFAULT
	release
	end

%(S0)sPayBronze::
	msgbox %(T0)sPayBronze, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	goto %(S0)sPayLoop
%(S0)sPaySilver::
	msgbox %(T0)sPaySilver, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_CLAW
	giveitem ITEM_ABILITY_CAPSULE
	goto %(S0)sPayLoop
%(S0)sPayGold::
	msgbox %(T0)sPayGold, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SCARF
	goto %(S0)sPayLoop

''' % {'S0': S0, 'T0': T0}
    V = 'VESNA: '
    blk += text(T0 + 'Early', [V + 'Not now. I run this road at night, alone, and I don\'t talk about why.'])
    blk += text(T0 + 'Intro', [V + 'You\'re the one the PRESS keeps writing about. I\'m VESNA. I carried their papers before they had a press.',
                               V + 'The night of the ASHFALL the sirens never sounded. Cars kept coming up this highway, straight into the fire.',
                               V + 'So I took a crate of road flares and ran. Five of them, all the way down the road, and back to warn the next lot.',
                               V + 'Every car that saw a flare turned round. I run it again every day so my legs remember.',
                               V + 'Want to try? I\'ve set the five flares out. Light them all, any order, and come back to me. I\'ll time you.'])
    blk += text(T0 + 'Best', [V + 'Your best is {STR_VAR_2}.'])
    blk += text(T0 + 'Pars', [V + 'GOLD under {STR_VAR_1}. SILVER under {STR_VAR_2}. BRONZE under {STR_VAR_3}.',
                              V + 'I won\'t say how. But a bike would help.'])
    blk += text(T0 + 'Ask', [V + 'Ready to run?'])
    blk += text(T0 + 'Ready', [V + 'Clock starts when I say go. Leave the highway and it\'s off.', V + 'Three... two... one... GO!'])
    blk += text(T0 + 'No', [V + 'Stretch first, then. I\'ll be here.'])
    blk += text(T0 + 'Flare', [BLUE + 'A ROAD FLARE on a stake. VESNA sets them out along the highway for her run.'])
    blk += text(T0 + 'AllLit', [BLUE + 'All five flares are burning! Back to VESNA!'])
    blk += text(T0 + 'KeepGoing', [V + '{STR_VAR_3} of 5 lit, {STR_VAR_1} on the clock. Don\'t stop to chat!'])
    blk += text(T0 + 'CalledOff', [V + 'You left the highway, so that run\'s off. The flares will keep.'])
    blk += text(T0 + 'Time', [V + 'Stop! {STR_VAR_1}.'])
    blk += text(T0 + 'Record', [V + 'That\'s your best yet!'])
    blk += text(T0 + 'Slow', [V + 'You made it. That\'s the main thing. Run it again when you\'ve got your breath back.'])
    blk += text(T0 + 'Bronze', [V + 'BRONZE. Any car on this road would have seen your flares in time.'])
    blk += text(T0 + 'Silver', [V + 'SILVER! That\'s close to what I did that night.'])
    blk += text(T0 + 'Gold', [V + 'GOLD... You beat my time. Nobody\'s done that.'])
    blk += text(T0 + 'PayBronze', [V + 'For the first BRONZE. Something to keep you going.'])
    blk += text(T0 + 'PaySilver', [V + 'For the first SILVER. A runner\'s claw, and something for the head.'])
    blk += text(T0 + 'PayGold', [V + 'For the first GOLD. The scarf I wore that night. It\'s faster than I am now.'])
    blk += text(T0 + 'Daily', [V + 'A good run today. Have one of these.'])
    blk += text(T0 + 'Bye', [V + 'Same time tomorrow?'])
    gs.put_block(M, blk)
    print('flare run written')


if __name__ == '__main__':
    main()
