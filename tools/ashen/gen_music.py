#!/usr/bin/env python3
"""Ashen Requiem: music (re-runnable; run from the repo root, needs `pip install mido`).

New songs are appended to the song table after MUS_RG_TEACHY_TV_MENU (the PH_* bard phonemes after them are renumbered,
they're only used by name). Two kinds:
  REWORK:   darker copies of vanilla tracks (slower, and major keys turned into their parallel natural minor by
            flattening scale degrees 3, 6 and 7 on every pitched track; the key is found with Krumhansl profiles).
  ORIGINAL: themes written for the hack (notes below), played on voicegroup `ashen` (our own GM-style set built from
            the game's existing samples: piano, strings, choir, organ, oboe, horn, brass, bells, synth bass, drums).
Then the maps, the title screen and Halcyon battles are pointed at them (MAP_MUSIC / title_screen.c / pokemon.c).
Previews: tools/ashen/hl.c `bgm SONG` + `rec FILE.wav`.
"""
import json, os, re, sys
import mido

MID = 'sound/songs/midi'
TPB = 24

# ---------------------------------------------------------------- song registry
ENCOUNTERS = ['male', 'female', 'girl', 'suspicious', 'intense', 'cool', 'aqua', 'magma', 'swimmer', 'twins',
              'elite_four', 'hiker', 'interviewer', 'rich']
REWORKS = [
    # constant, file stem, source stem, tempo factor (<1 = slower), semitones, minor
    ('MUS_ASHEN_BURNT_TOWN', 'mus_ashen_burnt_town', 'mus_fallarbor', 0.86, 0, True),
    ('MUS_ASHEN_RAILYARD', 'mus_ashen_railyard', 'mus_rustboro', 0.88, -1, True),
    ('MUS_ASHEN_ASH_ROAD', 'mus_ashen_ash_road', 'mus_route119', 0.88, 0, True),
    ('MUS_ASHEN_HIGHWAY', 'mus_ashen_highway', 'mus_route113', 0.9, 0, True),
    ('MUS_ASHEN_SKYWAY', 'mus_ashen_skyway', 'mus_fortree', 0.9, 0, True),
    ('MUS_ASHEN_FOREST_ROAD', 'mus_ashen_forest_road', 'mus_route120', 0.9, 0, True),
    ('MUS_ASHEN_GYM', 'mus_ashen_gym', 'mus_gym', 0.92, 0, True),
    # battle themes: Hoenn's are already dark and chromatic, so the key is given by hand (tonic pitch class, scale degrees
    # to flatten, in semitones above the tonic) and only notes an eighth or longer are flattened: fast chromatic runs
    # stay as they are (flattening them would turn steps into repeated notes). C with E -> C Phrygian, etc.
    ('MUS_ASHEN_VS_WILD', 'mus_ashen_vs_wild', 'mus_vs_wild', 0.97, -1, True, (0, [4])),
    ('MUS_ASHEN_VS_TRAINER', 'mus_ashen_vs_trainer', 'mus_vs_trainer', 0.97, -2, True, (0, [4])),
    ('MUS_ASHEN_VS_LEADER', 'mus_ashen_vs_leader', 'mus_vs_gym_leader', 0.96, -1, True, (0, [4])),
    ('MUS_ASHEN_VS_CORIN', 'mus_ashen_vs_corin', 'mus_vs_rival', 0.96, -2, True, (0, [9])),
    ('MUS_ASHEN_VS_ELITE', 'mus_ashen_vs_elite', 'mus_vs_elite_four', 0.95, -2, True, (2, [4, 11])),
    ('MUS_ASHEN_VS_COVENANT', 'mus_ashen_vs_covenant', 'mus_vs_aqua_magma', 0.92, -2, True, (10, [])),
    # legendary battles (the FRLG legend theme for most of ours, Kyogre/Groudon's own at the Undertow): natural minor
    ('MUS_ASHEN_VS_LEGEND', 'mus_ashen_vs_legend', 'mus_rg_vs_legend', 0.97, -1, True, (0, [11])),
    ('MUS_ASHEN_VS_TITAN', 'mus_ashen_vs_titan', 'mus_vs_kyogre_groudon', 0.95, -2, True, (0, [11])),
    # victory fanfares stay bright but lose the leading tone (major -> Mixolydian: a win, not a parade)
    ('MUS_ASHEN_VICTORY_WILD', 'mus_ashen_victory_wild', 'mus_victory_wild', 0.95, -1, True, (0, [11])),
    ('MUS_ASHEN_VICTORY_TRAINER', 'mus_ashen_victory_trainer', 'mus_victory_trainer', 0.95, -2, True, (7, [11])),
    ('MUS_ASHEN_VICTORY_LEADER', 'mus_ashen_victory_leader', 'mus_victory_gym_leader', 0.95, -1, True, (3, [11])),
    ('MUS_ASHEN_VICTORY_LEAGUE', 'mus_ashen_victory_league', 'mus_victory_league', 0.95, -1, True, (10, [11])),
    # the clinics and marts are makeshift: same tunes, slower and lower
    ('MUS_ASHEN_CLINIC', 'mus_ashen_clinic', 'mus_poke_center', 0.86, -2, True, (0, [])),
    ('MUS_ASHEN_MART', 'mus_ashen_mart', 'mus_poke_mart', 0.9, -2, True, (0, [])),
    # round 4: the vanilla map tracks still playing, the raft and the trainers' approach themes
    ('MUS_ASHEN_HALCYON_HALLS', 'mus_ashen_halcyon_halls', 'mus_aqua_magma_hideout', 0.94, -1, False),
    ('MUS_ASHEN_HARBOR', 'mus_ashen_harbor', 'mus_abandoned_ship', 0.92, -1, False),
    ('MUS_ASHEN_CIRCUIT', 'mus_ashen_circuit', 'mus_b_arena', 0.95, -2, True),
    ('MUS_ASHEN_CABLE', 'mus_ashen_cable', 'mus_cable_car', 0.9, -2, True),
    ('MUS_ASHEN_SPIRE_CITY', 'mus_ashen_spire_city', 'mus_lilycove', 0.9, -1, False),
    ('MUS_ASHEN_MUSEUM', 'mus_ashen_museum', 'mus_lilycove_museum', 0.9, -2, True),
    ('MUS_ASHEN_KILN', 'mus_ashen_kiln', 'mus_mt_chimney', 0.92, -1, True),
    ('MUS_ASHEN_CATHEDRAL', 'mus_ashen_cathedral', 'mus_mt_pyre', 0.9, -1, False),
    ('MUS_ASHEN_HOLLOW_WOOD', 'mus_ashen_hollow_wood', 'mus_petalburg_woods', 0.88, -1, True),
    ('MUS_ASHEN_OFFICE', 'mus_ashen_office', 'mus_rg_silph', 0.92, -2, False),
    ('MUS_ASHEN_OPEN_SEA', 'mus_ashen_open_sea', 'mus_sailing', 0.9, -2, True),
    ('MUS_ASHEN_DEPTHS', 'mus_ashen_depths', 'mus_sealed_chamber', 0.9, -2, False),
    ('MUS_ASHEN_UNDERWATER', 'mus_ashen_underwater', 'mus_underwater', 0.9, -2, False),
    ('MUS_ASHEN_WORKSHOP', 'mus_ashen_workshop', 'mus_verdanturf', 0.9, -1, True),
    ('MUS_ASHEN_MERIDIAN', 'mus_ashen_meridian', 'mus_victory_road', 0.95, -1, False),
    ('MUS_ASHEN_RAFT', 'mus_ashen_raft', 'mus_surf', 0.9, -2, True),
    # round 5: fanfares keep their tempo (sound.c times them in frames) and lose the leading tone ('mixo'),
    # the clinic heal and the move deleter go minor; evolution / Hall of Fame are slower; the credits keep their tempo
    # (the pages are timed to the song) and go Mixolydian.
    ('MUS_ASHEN_FF_LEVEL_UP', 'mus_ashen_ff_level_up', 'mus_level_up', 1.0, -1, 'mixo'),
    ('MUS_ASHEN_FF_OBTAIN_ITEM', 'mus_ashen_ff_obtain_item', 'mus_obtain_item', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_FF_EVOLVED', 'mus_ashen_ff_evolved', 'mus_evolved', 1.0, -1, 'mixo'),
    ('MUS_ASHEN_FF_OBTAIN_TMHM', 'mus_ashen_ff_obtain_tmhm', 'mus_obtain_tmhm', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_FF_HEAL', 'mus_ashen_ff_heal', 'mus_heal', 1.0, -2, True),
    ('MUS_ASHEN_FF_OBTAIN_BADGE', 'mus_ashen_ff_obtain_badge', 'mus_obtain_badge', 1.0, -1, 'mixo'),
    ('MUS_ASHEN_FF_MOVE_DELETED', 'mus_ashen_ff_move_deleted', 'mus_move_deleted', 1.0, -2, True),
    ('MUS_ASHEN_FF_OBTAIN_BERRY', 'mus_ashen_ff_obtain_berry', 'mus_obtain_berry', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_FF_KEY_ITEM', 'mus_ashen_ff_key_item', 'mus_rg_obtain_key_item', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_EVOLUTION', 'mus_ashen_evolution', 'mus_evolution', 0.92, -2, True),
    ('MUS_ASHEN_HALL_OF_FAME', 'mus_ashen_hall_of_fame', 'mus_hall_of_fame', 0.9, -2, True),
    ('MUS_ASHEN_HOF_ROOM', 'mus_ashen_hof_room', 'mus_hall_of_fame_room', 0.9, -2, True),
    ('MUS_ASHEN_CREDITS', 'mus_ashen_credits', 'mus_credits', 1.0, -1, 'mixo'),
    ('MUS_ASHEN_END', 'mus_ashen_end', 'mus_end', 1.0, -1, 'mixo'),
    # round 6: the opening cutscene (same tempo: the scenes are timed in frames) and the new-game narration (the hometown
    # theme, slowed: there is no home to go back to)
    ('MUS_ASHEN_INTRO', 'mus_ashen_intro', 'mus_intro', 1.0, -1, True),
    ('MUS_ASHEN_NEWGAME', 'mus_ashen_newgame', 'mus_littleroot', 0.8, -3, True),
    # round 7: the last vanilla tracks you can still hear: the catch jingle (Gotcha!) and the evolution / hatch intro
    # (both at their own tempo: the battle text and the evolution scene wait on them)
    ('MUS_ASHEN_CAUGHT', 'mus_ashen_caught', 'mus_caught', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_CAUGHT_INTRO', 'mus_ashen_caught_intro', 'mus_rg_caught_intro', 1.0, -2, 'mixo'),
    ('MUS_ASHEN_EVOLUTION_INTRO', 'mus_ashen_evolution_intro', 'mus_evolution_intro', 1.0, -2, True),
] + [('MUS_ASHEN_ENC_%s' % n.upper(), 'mus_ashen_enc_%s' % n, 'mus_encounter_%s' % n, 0.95, -1,
       n not in ('suspicious', 'intense', 'aqua', 'magma', 'elite_four'))      # the dark ones are minor already
      for n in ENCOUNTERS] + [
]
ORIGINALS = [
    ('MUS_ASHEN_TITLE', 'mus_ashen_title'),
    ('MUS_ASHEN_MEMORIAL', 'mus_ashen_memorial'),
    ('MUS_ASHEN_CORE', 'mus_ashen_core'),
    ('MUS_ASHEN_VS_HALCYON', 'mus_ashen_vs_halcyon'),
    ('MUS_ASHEN_REQUIEM', 'mus_ashen_requiem'),
    ('MUS_ASHEN_VS_AUREL', 'mus_ashen_vs_aurel'),
]
MAP_MUSIC = {
    'MUS_ASHEN_BURNT_TOWN': ['Lanternrow', 'Lanternrow_Press', 'Lanternrow_Tutor', 'Gardenshade'],
    'MUS_ASHEN_RAILYARD': ['Rustline', 'Brineworks'],
    'MUS_ASHEN_ASH_ROAD': ['WitheredWalk', 'PylonWalk', 'HollowRoad', 'Mirewood', 'Mirewood_PumpHouse'],
    'MUS_ASHEN_HIGHWAY': ['Glassfields', 'OldHighway', 'OldRailBridge'],
    'MUS_ASHEN_SKYWAY': ['Skyway', 'Skyway_Hangar', 'Skyway_House'],
    'MUS_ASHEN_FOREST_ROAD': ['FloodgateRoad', 'SpireRoad', 'NorthReach', 'Spillway'],
    'MUS_ASHEN_GYM': ['Brineworks_Gym', 'Gardenshade_Gym', 'Lanternrow_Gym', 'OldQuarter_Gym', 'Rustline_Gym',
                      'SaltgateDocks_Gym', 'Skyway_Gym', 'TheKiln_Gym_1F', 'TheKiln_Gym_B1F'],
    'MUS_ASHEN_MEMORIAL': ['OldCinderhall', 'OldCinderhall_FamilyHome', 'Catacombs_B1F', 'Catacombs_B2F'],
    'MUS_ASHEN_CORE': ['TheCore', 'FurnaceTunnels'],
    'MUS_ASHEN_HALCYON_HALLS': ['PurificationTower_1F', 'PurificationTower_2F', 'PurificationTower_3F', 'Skyway_Car',
                                'HalcyonSpire_1F', 'HalcyonSpire_2F', 'HalcyonSpire_3F', 'HalcyonSpire_4F', 'HalcyonSpire_5F',
                                'Relay_Entrance', 'Relay_Inside'],
    'MUS_ASHEN_HARBOR': ['SaltgateDocks', 'SaltgateDocks_PlayerFlat', 'Rustline_RailCar'],
    'MUS_ASHEN_CIRCUIT': ['HalcyonSpire_Circuit'],
    'MUS_ASHEN_CABLE': ['Skyway_Station', 'CoreLift_Spire', 'CoreLift_Rim'],
    'MUS_ASHEN_SPIRE_CITY': ['HalcyonSpire', 'HalcyonSpire_Roof'],
    'MUS_ASHEN_MUSEUM': ['HalcyonSpire_Museum', 'ThaneResidence'],
    'MUS_ASHEN_KILN': ['TheKiln'],
    'MUS_ASHEN_CATHEDRAL': ['OldQuarter'],
    'MUS_ASHEN_HOLLOW_WOOD': ['HollowWood'],
    'MUS_ASHEN_OFFICE': ['TheKiln_WellnessOffice'],
    'MUS_ASHEN_OPEN_SEA': ['AshenFerryDeck', 'HalcyonBay', 'HalcyonBreakwater'],
    'MUS_ASHEN_DEPTHS': ['SunkenIntake', 'Undertow'],
    'MUS_ASHEN_UNDERWATER': ['HalcyonBay_Underwater', 'SunkenIntake_Underwater'],
    'MUS_ASHEN_WORKSHOP': ['Rustline_Workshop', 'Gardenshade_Lab'],
    'MUS_ASHEN_HOF_ROOM': ['EverGrandeCity_HallOfFame'],
    'MUS_ASHEN_MERIDIAN': ['Meridian_1F', 'Meridian_2F', 'Meridian_3F', 'Meridian_4F', 'Meridian_Roof'],
}


def rd(p): return open(p).read()


def register():
    """Append the new songs to songs.h / song_table.inc (idempotent) and give each a midi.cfg line."""
    songs = [(c, f) for c, f, *_ in REWORKS] + ORIGINALS
    h = rd('include/constants/songs.h')
    h = re.sub(r'#define MUS_ASHEN_\w+ +\d+.*\n', '', h)
    m = re.search(r'#define END_MUS +(\d+)', h)
    last = int(re.search(r'#define MUS_RG_TEACHY_TV_MENU +(\d+)', h).group(1))
    n = len(songs)
    block = ''.join('#define %-27s %d // Ashen Requiem (tools/ashen/gen_music.py)\n' % (c, last + 1 + i) for i, (c, f) in enumerate(songs))
    h = re.sub(r'(#define MUS_RG_TEACHY_TV_MENU +\d+.*\n)', lambda mm: mm.group(1) + block, h, count=1)
    h = re.sub(r'#define END_MUS +\d+', '#define END_MUS                     %d' % (last + n), h)
    # renumber the PH_* phonemes that follow
    nextph = [last + n + 1]
    lines = h.split('\n')
    for i, l in enumerate(lines):
        mm = re.match(r'(#define PH_\w+ +)(\d+)(.*)', l)
        if mm:
            lines[i] = mm.group(1) + str(nextph[0]) + mm.group(3)
            nextph[0] += 1
    open('include/constants/songs.h', 'w').write('\n'.join(lines))
    t = rd('sound/song_table.inc')
    t = re.sub(r'\tsong mus_ashen_\w+, MUSIC_PLAYER_\w+, \d+\n', '', t)
    a = '\tsong mus_rg_teachy_tv_menu, MUSIC_PLAYER_BGM, 0\n'
    assert t.count(a) == 1
    player = {}
    for c, f, src, *_ in REWORKS:   # fanfares like mus_level_up / mus_heal play on SE2 with a priority: keep it
        mm = re.search(r'\tsong %s, (MUSIC_PLAYER_\w+), (\d+)\n' % src, t)
        if mm: player[f] = (mm.group(1), mm.group(2))
    t = t.replace(a, a + ''.join('\tsong %s, %s, %s\n' % ((f,) + player.get(f, ('MUSIC_PLAYER_BGM', '0'))) for c, f in songs))
    open('sound/song_table.inc', 'w').write(t)
    cfg = [l for l in rd(MID + '/midi.cfg').split('\n') if l and not l.startswith('mus_ashen_')]
    src = {l.split(':')[0]: l.split(':', 1)[1].strip() for l in cfg}
    for c, f, s, *_ in REWORKS:
        cfg.append('%-31s %s' % (f + '.mid:', src[s + '.mid']))
    vol = {'mus_ashen_vs_halcyon': 127, 'mus_ashen_core': 120, 'mus_ashen_vs_aurel': 124}
    for c, f in ORIGINALS:
        cfg.append('%-31s -E -R50 -G_ashen -V%03d' % (f + '.mid:', vol.get(f, 110)))
    open(MID + '/midi.cfg', 'w').write('\n'.join(cfg) + '\n')


# ---------------------------------------------------------------- reworks
MAJOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
MINOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]


def drum_tracks(mf):
    out = set()
    for i, tr in enumerate(mf.tracks):
        p = [m.program for m in tr if m.type == 'program_change']
        if p and p[0] == 0:
            out.add(i)
    return out


def find_key(mf, drums):
    hist = [0.0] * 12
    for i, tr in enumerate(mf.tracks):
        if i in drums: continue
        t = 0; on = {}
        for m in tr:
            t += m.time
            if m.type == 'note_on' and m.velocity:
                on[(m.channel, m.note)] = t
            elif m.type in ('note_off', 'note_on') and (m.channel, getattr(m, 'note', -1)) in on:
                s = on.pop((m.channel, m.note)); hist[m.note % 12] += t - s
    best = None
    for k in range(12):
        for mode, prof in (('major', MAJOR), ('minor', MINOR)):
            r = sum(hist[(k + i) % 12] * prof[i] for i in range(12))
            if best is None or r > best[0]: best = (r, k, mode)
    return best[1], best[2]


def rework(src, dst, factor, semis, minor, given=None):
    mf = mido.MidiFile(MID + '/' + src + '.mid', clip=True)   # a few vanilla midis carry out-of-range bytes
    drums = drum_tracks(mf)
    if given:
        key, flats = given
        shift = {(key + f) % 12: -1 for f in flats}
        minlen = mf.ticks_per_beat // 2
        for i, tr in enumerate(mf.tracks):
            ab = []; t = 0
            for m in tr: t += m.time; ab.append(t)
            open_ = {}
            short = set()
            for j, m in enumerate(tr):
                if m.type == 'note_on' and m.velocity: open_[(m.channel, m.note)] = j
                elif m.type in ('note_on', 'note_off') and (m.channel, m.note) in open_:
                    k = open_.pop((m.channel, m.note))
                    if ab[j] - ab[k] < minlen: short.update((k, j))
            for j, m in enumerate(tr):
                if m.type == 'set_tempo': m.tempo = int(m.tempo / factor)
                if i in drums: continue
                if m.type in ('note_on', 'note_off'):
                    d = 0 if j in short else shift.get(m.note % 12, 0)
                    m.note = max(0, min(127, m.note + semis + d))
        mf.save(MID + '/' + dst + '.mid')
        return key, 'given'
    key, mode = find_key(mf, drums)
    shift = {}
    if mode == 'minor':
        # Hoenn's town and route themes are all in major keys: a 'minor' reading is the relative minor of
        # the real key (the profiles confuse the two), so use the relative major.
        key, mode = (key + 3) % 12, 'major'
    if minor == 'mixo' and mode == 'major':
        shift = {(key + 11) % 12: -1}
    elif minor and mode == 'major':
        shift = {(key + 4) % 12: -1, (key + 9) % 12: -1, (key + 11) % 12: -1}
    for i, tr in enumerate(mf.tracks):
        for m in tr:
            if m.type == 'set_tempo':
                m.tempo = int(m.tempo / factor)
            if i in drums: continue
            if m.type in ('note_on', 'note_off'):
                m.note = max(0, min(127, m.note + semis + shift.get(m.note % 12, 0)))
    mf.save(MID + '/' + dst + '.mid')
    return key, mode


# ---------------------------------------------------------------- composing
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pitch(s):
    m = re.match(r'([A-G])([#b]?)(-?\d)', s)
    return 12 * (int(m.group(3)) + 1) + NOTE[m.group(1)] + {'#': 1, 'b': -1, '': 0}[m.group(2)]


def seq(text, start=0.0):
    """'D5:1.5 F5:.5 r:1 [D4,F4,A4]:2' -> [(beat, beats, [pitches])]"""
    out, t = [], start
    for tok in text.split():
        n, d = tok.rsplit(':', 1)
        d = float(d)
        if n != 'r':
            ps = [pitch(x) for x in n.strip('[]').split(',')]
            out.append((t, d, ps))
        t += d
    return out, t


CHORD = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'm7': [0, 3, 7, 10], 'sus4': [0, 5, 7], 'dim': [0, 3, 6]}


def chord(name, octave=3):
    m = re.match(r'([A-G][#b]?)(.*)', name)
    root = 12 * (octave + 1) + NOTE[m.group(1)[0]] + {'#': 1, 'b': -1}.get(m.group(1)[1:], 0)
    return [root + i for i in CHORD[m.group(2)]]


class Song:
    def __init__(self, bpm, beats_per_bar=4):
        self.bpm, self.bpb, self.tracks, self.loop = bpm, beats_per_bar, [], None

    def track(self, program, vol=100, pan=64):
        tr = {'program': program, 'vol': vol, 'pan': pan, 'notes': []}
        self.tracks.append(tr)
        return tr

    def add(self, tr, notes, vel=90, gate=1.0):
        for (t, d, ps) in notes:
            for p in ps:
                tr['notes'].append((t, d * gate, p, vel))

    def save(self, path):
        mf = mido.MidiFile(type=1, ticks_per_beat=TPB)
        t0 = mido.MidiTrack(); mf.tracks.append(t0)
        ev = [(0, mido.MetaMessage('time_signature', numerator=self.bpb, denominator=4)),
              (0, mido.MetaMessage('set_tempo', tempo=int(60000000 / self.bpm)))]
        end = max(t + d for tr in self.tracks for (t, d, p, v) in tr['notes'])
        if self.loop:
            ev += [(int(self.loop[0] * TPB), mido.MetaMessage('marker', text='[')),
                   (int(self.loop[1] * TPB), mido.MetaMessage('marker', text=']'))]
            end = self.loop[1]
        last = 0
        for tick, msg in sorted(ev, key=lambda e: e[0]):
            msg.time = tick - last; last = tick; t0.append(msg)
        t0.append(mido.MetaMessage('end_of_track', time=int(end * TPB) - last))
        for ch, tr in enumerate(self.tracks):
            mt = mido.MidiTrack(); mf.tracks.append(mt)
            c = ch if ch < 9 else ch + 1
            evs = [(0, 0, mido.Message('program_change', channel=c, program=tr['program'])),
                   (0, 0, mido.Message('control_change', channel=c, control=7, value=tr['vol'])),
                   (0, 0, mido.Message('control_change', channel=c, control=10, value=tr['pan']))]
            for (t, d, p, v) in tr['notes']:
                a = int(round(t * TPB)); b = max(a + 1, int(round((t + d) * TPB)))
                if self.loop and a >= int(self.loop[1] * TPB): continue
                if self.loop: b = min(b, int(self.loop[1] * TPB))
                evs.append((a, 2, mido.Message('note_on', channel=c, note=p, velocity=v)))
                evs.append((b, 1, mido.Message('note_off', channel=c, note=p, velocity=0)))
            last = 0
            for tick, _, msg in sorted(evs, key=lambda e: (e[0], e[1])):
                msg.time = tick - last; last = tick; mt.append(msg)
            mt.append(mido.MetaMessage('end_of_track', time=max(0, int(end * TPB) - last)))
        mf.save(path)


# voicegroup `ashen` program numbers
DRUMS, PIANO, BELL, ORGAN, GUITAR, FBASS, SBASS, PIZZ, HARP, TIMP, STRINGS, CHOIR = 0, 1, 14, 19, 24, 33, 38, 45, 46, 47, 48, 52
TRUMPET, TUBA, HORN, OBOE, FLUTE, LEAD, LEAD2, WAVE, GLOCK = 56, 58, 60, 68, 73, 80, 81, 82, 9
KICK, SNARE, CLAP, HAT, OHAT, TOM, CRASH, TAMB = 36, 38, 39, 42, 46, 45, 57, 54


def pad(song, tr, chords, bars, octave=3, vel=70, start=0.0):
    t = start
    for c in chords:
        song.add(tr, [(t, bars * song.bpb, chord(c, octave))], vel, 0.98)
        t += bars * song.bpb


def arp(song, tr, chords, bars, octave=3, vel=70, start=0.0, step=0.5, pattern=(0, 1, 2, 3, 2, 1, 0, 1)):
    t = start
    for c in chords:
        ps = chord(c, octave); ps = ps + [ps[0] + 12]
        n = int(bars * song.bpb / step)
        for i in range(n):
            song.add(tr, [(t + i * step, step, [ps[pattern[i % len(pattern)] % len(ps)]])], vel, 0.9)
        t += bars * song.bpb


def bass(song, tr, chords, bars, octave=2, vel=90, start=0.0, rhythm=((0, 2), (2, 2))):
    t = start
    for c in chords:
        r = chord(c, octave)[0]
        for bar in range(bars):
            for (o, d) in rhythm:
                song.add(tr, [(t + bar * song.bpb + o, d, [r])], vel, 0.92)
        t += bars * song.bpb


def title():
    s = Song(76)
    ch = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Gm', 'Bb', 'A']        # two bars each, 16-bar loop after a 4-bar intro
    intro = 16
    strings, piano, horn, choir, low, timp, bell = (s.track(STRINGS, 80, 50), s.track(PIANO, 78, 74), s.track(HORN, 100, 64),
        s.track(CHOIR, 70, 64), s.track(TUBA, 82, 60), s.track(TIMP, 90, 64), s.track(BELL, 80, 80))
    pad(s, strings, ['Dm', 'Bb'], 2, 3, 60)
    for b in (0, 8): s.add(bell, [(b, 6, [pitch('D5')])], 90)
    s.add(timp, [(12, 0.25, [pitch('D2')]), (12.5, 0.25, [pitch('D2')]), (13, 0.25, [pitch('D2')]), (13.5, 0.25, [pitch('A2')]),
                 (14, 2, [pitch('D2')])], 95)
    pad(s, strings, ch, 2, 3, 70, intro)
    arp(s, piano, ch, 2, 3, 70, intro)
    bass(s, low, ch, 2, 2, 85, intro, ((0, 3.5), (4, 3.5)))
    mel, _ = seq('A4:1.5 D5:.5 F5:1 E5:1 D5:3 r:1 D5:1.5 F5:.5 Bb5:1 A5:1 F5:3 r:1 C5:1.5 F5:.5 A5:1 G5:1 F5:2 E5:1 F5:1 '
                 'G5:1.5 E5:.5 C5:1 D5:1 E5:3 r:1 A5:1.5 F5:.5 D5:1 F5:1 A5:2 G5:1 F5:1 G5:1.5 Bb5:.5 D6:1 C6:1 Bb5:2 A5:1 G5:1 '
                 'F5:1 G5:1 A5:1 Bb5:1 A5:2 G5:1 F5:1 E5:1.5 F5:.5 G5:1 C#5:1 E5:3 r:1', intro)
    s.add(horn, mel, 100, 0.95)
    pad(s, choir, ch[4:], 2, 4, 62, intro + 32)
    for b in range(0, 64, 8): s.add(timp, [(intro + b, 1, [chord(ch[b // 8], 2)[0]])], 80)
    for b in (0, 32): s.add(bell, [(intro + b, 6, [pitch('D5')])], 70)
    s.loop = (intro, intro + 64)
    return s


def memorial():
    s = Song(66, 3)
    ch = ['Am', 'Am', 'F', 'F', 'C', 'C', 'G', 'E', 'Am', 'Am', 'Dm', 'Dm', 'F', 'E', 'Am', 'Am']
    harp, strings, oboe, glock, low = s.track(HARP, 84, 70), s.track(STRINGS, 66, 56), s.track(OBOE, 100, 64), s.track(GLOCK, 52, 84), s.track(PIZZ, 80, 50)
    arp(s, harp, ch, 1, 3, 72, 0, 0.5, (0, 2, 3, 2, 1, 2))
    pad(s, strings, ch, 1, 3, 58)
    bass(s, low, ch, 1, 2, 82, 0, ((0, 1),))
    mel, _ = seq('E5:2 A5:1 G5:1 E5:1 C5:1 D5:2 F5:1 E5:3 C5:2 E5:1 G5:1.5 F5:.5 E5:1 D5:2 B4:1 G#4:3 '
                 'E5:2 A5:1 B5:1 C6:1 A5:1 F5:2 D5:1 A5:1.5 G5:.5 F5:1 E5:2 C5:1 B4:2 G#4:1 A4:3 r:3')
    s.add(oboe, mel, 96, 0.96)
    # second pass: the music box answers an octave up
    s.add(glock, [(t + 48, d, [p + 12 for p in ps]) for (t, d, ps) in mel], 60, 0.5)
    arp(s, harp, ch, 1, 3, 66, 48, 0.5, (0, 2, 3, 2, 1, 2))
    pad(s, strings, ch, 1, 4, 54, 48)
    bass(s, low, ch, 1, 2, 78, 48, ((0, 1),))
    s.add(oboe, [(t + 48, d, [p - 12]) for (t, d, ps) in mel for p in ps[:1]], 70, 0.9)
    s.loop = (0, 96)
    return s


def core():
    s = Song(84)
    ch = ['Em', 'Em', 'F', 'F', 'Em', 'Em', 'Dm', 'B', 'Em', 'Em', 'F', 'F', 'C', 'C', 'B', 'B']
    lowstr, organ, choir, timp, bell, horn, drums = (s.track(STRINGS, 92, 50), s.track(ORGAN, 62, 74), s.track(CHOIR, 72, 64),
        s.track(TIMP, 96, 64), s.track(BELL, 70, 84), s.track(HORN, 96, 60), s.track(DRUMS, 70, 64))
    ost = [pitch(x) for x in 'E2 E2 F2 E2 G2 E2 F2 E2'.split()]
    for bar, c in enumerate(ch):
        root = chord(c, 2)[0]
        for i, p in enumerate(ost):
            s.add(lowstr, [(bar * 4 + i * 0.5, 0.5, [p + (root - pitch('E2')) if c in ('C', 'Dm', 'B') else p])], 84 if i % 2 == 0 else 70, 0.8)
        s.add(timp, [(bar * 4, 1, [root]), (bar * 4 + 2, 1, [root])], 92 if bar % 2 == 0 else 76)
    pad(s, organ, ch, 1, 3, 56)
    pad(s, choir, ch[8:], 1, 4, 64, 32)
    for b in (0, 16, 32, 48): s.add(bell, [(b, 3, [pitch('E4')])], 84)
    mel, _ = seq('B4:2 C5:2 B4:1 A4:1 G4:2 F4:2 E4:2 B4:4 r:4 B4:2 C5:2 D5:1 C5:1 B4:2 A4:2 G4:1 F4:1 E4:2 D#4:4 r:4', 32)
    s.add(horn, mel, 100, 0.95)
    for bar in range(16):
        b = bar * 4
        s.add(drums, [(b, 0.5, [TOM]), (b + 1.5, 0.5, [TOM]), (b + 3, 0.5, [TOM]), (b + 3.5, 0.5, [TOM])], 70)
    s.loop = (0, 64)
    return s


def vs_halcyon():
    s = Song(152)
    intro = 8
    ch = ['Cm', 'Cm', 'Ab', 'Ab', 'Bb', 'Bb', 'G', 'G', 'Cm', 'Cm', 'Fm', 'Fm', 'Ab', 'Bb', 'G', 'G']
    sb, drums, lead, brass, strings, lead2 = (s.track(SBASS, 100, 60), s.track(DRUMS, 92, 64), s.track(LEAD, 82, 70),
        s.track(TRUMPET, 92, 54), s.track(STRINGS, 62, 64), s.track(LEAD2, 60, 40))
    # intro: brass hits + drum fill
    for b, c in ((0, 'Cm'), (2.5, 'Cm'), (4, 'Ab'), (6, 'G')):
        s.add(brass, [(b, 1, chord(c, 4))], 100, 0.7)
        s.add(sb, [(b, 1, [chord(c, 2)[0]])], 100, 0.8)
    s.add(drums, [(i * 0.5, 0.5, [SNARE]) for i in range(8, 16)] + [(0, 1, [CRASH]), (4, 1, [CRASH])], 90)
    for bar, c in enumerate(ch):
        b = intro + bar * 4
        r = chord(c, 2)[0]
        for i in range(8):
            s.add(sb, [(b + i * 0.5, 0.5, [r + (12 if i in (3, 7) else 0)])], 100, 0.85)
        s.add(drums, [(b, .5, [KICK]), (b + 1, .5, [SNARE]), (b + 1.5, .5, [KICK]), (b + 2, .5, [KICK]), (b + 3, .5, [SNARE])], 96)
        s.add(drums, [(b + i * 0.5, 0.5, [HAT]) for i in range(8)], 60)
        if bar % 4 == 0: s.add(drums, [(b, 1, [CRASH])], 80)
        if bar % 2 == 0: s.add(brass, [(b, 0.5, chord(c, 4)), (b + 1.5, 0.5, chord(c, 4))], 92, 0.8)
    pad(s, strings, [c for c in ch[::2]], 2, 4, 56, intro)
    mel, _ = seq('G4:.5 C5:.5 Eb5:.5 G5:1 F5:.5 Eb5:.5 D5:.5 Eb5:1.5 C5:.5 D5:1 Bb4:1 '
                 'C5:.5 Eb5:.5 Ab5:1 G5:.5 F5:.5 Eb5:1 C5:1.5 Eb5:.5 F5:1 G5:1 '
                 'F5:.5 D5:.5 Bb4:.5 D5:.5 F5:1 Bb5:1 A5:1.5 F5:.5 D5:1 F5:1 '
                 'G5:1.5 F5:.5 Eb5:1 D5:1 B4:3 r:1 '
                 'C6:1.5 Bb5:.5 G5:1 Eb5:1 C5:2 r:.5 D5:.5 Eb5:1 '
                 'F5:1.5 Ab5:.5 C6:1 Ab5:1 G5:1.5 F5:.5 Eb5:1 C5:1 '
                 'Eb5:1 Ab5:1 G5:1 F5:1 F5:1 Bb5:1 Ab5:1 G5:1 '
                 'G5:1.5 Ab5:.5 G5:1 F5:1 D5:2 B4:2', intro)
    s.add(lead, mel, 96, 0.88)
    s.add(lead2, [(t + 0.25, d, [p - 12]) for (t, d, ps) in mel for p in ps], 70, 0.7)
    s.loop = (intro, intro + 64)
    return s


def requiem():
    s = Song(60)
    ch = ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'C', 'F', 'F']
    choir, strings, piano, flute, low, bell = (s.track(CHOIR, 84, 64), s.track(STRINGS, 72, 50), s.track(PIANO, 70, 76),
        s.track(FLUTE, 88, 64), s.track(STRINGS, 74, 40), s.track(BELL, 60, 80))
    pad(s, strings, ch, 1, 3, 62)
    arp(s, piano, ch, 1, 3, 60, 0, 1.0, (0, 1, 2, 1))
    bass(s, low, ch, 1, 2, 72, 0, ((0, 4),))
    pad(s, choir, ch[8:], 1, 4, 66, 32)
    mel, _ = seq('C5:3 A4:1 G4:4 F4:2 A4:2 D5:4 C5:3 A4:1 G4:4 F4:2 G4:1 A4:1 G4:4 '
                 'A4:2 D5:2 F5:4 C5:3 A4:1 C5:4 D5:2 C5:1 Bb4:1 A4:2 G4:2 F4:8')
    s.add(flute, mel, 92, 0.97)
    s.add(bell, [(0, 4, [pitch('F5')]), (60, 4, [pitch('F5')])], 64)
    s.loop = (0, 64)
    return s


def vs_aurel():
    """Champion AUREL: cold and relentless (D minor, 160), and in the second half the horns take up the Requiem's
    melody at half speed over the battle's pulse."""
    s = Song(160)
    intro = 16
    A = ['Dm', 'Dm', 'Bb', 'Bb', 'Gm', 'Gm', 'A', 'A', 'Dm', 'Dm', 'Bb', 'Bb', 'C', 'C', 'A', 'A']
    B = ['F', 'F', 'C', 'C', 'Dm', 'Dm', 'Bb', 'Bb', 'F', 'F', 'C', 'C', 'Bb', 'Bb', 'A7', 'A7']
    sb, drums, trumpet, horn, strings, piano, choir, timp, lead = (s.track(SBASS, 100, 60), s.track(DRUMS, 90, 64),
        s.track(TRUMPET, 96, 58), s.track(HORN, 100, 70), s.track(STRINGS, 66, 50), s.track(PIANO, 70, 80),
        s.track(CHOIR, 66, 64), s.track(TIMP, 92, 64), s.track(LEAD, 70, 40))
    # intro: timpani roll under four brass stabs, then a snare build
    for b, c in ((0, 'Dm'), (4, 'Bb'), (8, 'Gm'), (12, 'A')):
        s.add(trumpet, [(b, 1.5, chord(c, 4))], 100, 0.8)
        s.add(sb, [(b, 1.5, [chord(c, 2)[0]])], 100, 0.9)
        s.add(timp, [(b + 2 + i * 0.25, 0.25, [chord(c, 2)[0]]) for i in range(8)], 70)
    s.add(drums, [(12 + i * 0.25, 0.25, [SNARE]) for i in range(16)] + [(0, 1, [CRASH])], 84)
    chords = A + B
    for bar, c in enumerate(chords):
        b = intro + bar * 4
        r = chord(c, 2)[0]
        half = bar >= 16
        for i in range(8):
            s.add(sb, [(b + i * 0.5, 0.5, [r + (12 if i % 4 == 2 else 0)])], 100, 0.85)
        if half:   # B: half-time, the horns carry it
            s.add(drums, [(b, .5, [KICK]), (b + 2, .5, [SNARE]), (b + 2.5, .5, [KICK])], 96)
            s.add(drums, [(b + i, 1, [OHAT if i % 2 else HAT]) for i in range(4)], 56)
        else:
            s.add(drums, [(b, .5, [KICK]), (b + 1, .5, [SNARE]), (b + 2, .5, [KICK]), (b + 2.5, .5, [KICK]), (b + 3, .5, [SNARE])], 96)
            s.add(drums, [(b + i * 0.5, 0.5, [HAT]) for i in range(8)], 58)
        if bar % 8 == 0: s.add(drums, [(b, 1, [CRASH])], 82)
        if bar % 4 == 0: s.add(timp, [(b, 1, [r])], 88)
    pad(s, strings, A[::2] + B[::2], 2, 3, 62, intro)
    arp(s, piano, A, 1, 4, 62, intro, 0.5, (0, 1, 2, 3, 2, 1, 2, 1))
    pad(s, choir, B[::2], 2, 4, 60, intro + 64)
    mel, _ = seq('D5:1.5 A4:.5 D5:1 F5:1 E5:1.5 D5:.5 C#5:1 A4:1 '
                 'D5:1.5 F5:.5 Bb5:1 A5:1 G5:2 F5:1 D5:1 '
                 'G5:1.5 Bb5:.5 D6:1 C6:1 Bb5:1.5 A5:.5 G5:1 F5:1 '
                 'E5:1 F5:1 G5:1 A5:1 C#5:3 r:1 '
                 'A5:1.5 F5:.5 D5:1 A5:1 G5:1.5 F5:.5 E5:1 D5:1 '
                 'F5:1.5 D5:.5 Bb4:1 D5:1 F5:2 Bb5:2 '
                 'C6:1.5 Bb5:.5 A5:1 G5:1 E5:2 C5:2 '
                 'E5:1 C#5:1 E5:1 G5:1 A5:4', intro)
    s.add(trumpet, mel, 98, 0.9)
    s.add(lead, [(t + 0.25, d, [p - 12]) for (t, d, ps) in mel for p in ps], 62, 0.6)
    # the Requiem, half speed (its own melody, F major, over B's chords)
    req, _ = seq('C5:6 A4:2 G4:8 F4:4 A4:4 D5:8 C5:6 A4:2 G4:8 F4:4 G4:2 A4:2 G4:8', intro + 64)
    s.add(horn, req, 100, 0.97)
    s.add(trumpet, [(t, d, [p + 12]) for (t, d, ps) in req[-3:] for p in ps], 84, 0.9)
    s.loop = (intro, intro + 128)
    return s


COMPOSE = {'mus_ashen_title': title, 'mus_ashen_memorial': memorial, 'mus_ashen_core': core,
           'mus_ashen_vs_halcyon': vs_halcyon, 'mus_ashen_requiem': requiem,
           'mus_ashen_vs_aurel': vs_aurel}

VOICES = {DRUMS: '\tvoice_keysplit_all voicegroup_rs_drumset',
          PIANO: '\tvoice_keysplit voicegroup_piano_keysplit, keysplit_piano',
          GLOCK: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_glockenspiel, 255, 165, 51, 242',
          BELL: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_tubular_bell, 255, 165, 90, 216',
          ORGAN: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_organ2, 255, 0, 255, 127',
          GUITAR: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_nylon_str_guitar, 255, 249, 25, 76',
          FBASS: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 253, 0, 149',
          SBASS: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_synth_bass, 255, 252, 0, 115',
          PIZZ: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_pizzicato_strings, 255, 226, 0, 38',
          HARP: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_harp, 255, 242, 51, 242',
          TIMP: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 0, 180, 239',
          STRINGS: '\tvoice_keysplit voicegroup_strings_keysplit, keysplit_strings',
          CHOIR: '\tvoice_directsound 60, 0, DirectSoundWaveData_classical_choir_voice_ahhs, 255, 0, 255, 0',
          TRUMPET: '\tvoice_keysplit voicegroup_trumpet_keysplit, keysplit_trumpet',
          TUBA: '\tvoice_keysplit voicegroup_tuba_keysplit, keysplit_tuba',
          HORN: '\tvoice_keysplit voicegroup_french_horn_keysplit, keysplit_french_horn',
          OBOE: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_oboe, 255, 0, 255, 165',
          FLUTE: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_flute, 255, 0, 255, 165',
          LEAD: '\tvoice_square_1_alt 60, 0, 0, 2, 0, 1, 6, 2',
          LEAD2: '\tvoice_square_2_alt 60, 0, 2, 0, 1, 6, 0',
          WAVE: '\tvoice_programmable_wave_alt 60, 0, ProgrammableWaveData_2, 0, 7, 15, 0'}


def voicegroup():
    filler = '\tvoice_square_1 60, 0, 0, 2, 0, 0, 15, 0'
    lines = ['voice_group ashen'] + [VOICES.get(i, filler) for i in range(128)]
    open('sound/voicegroups/ashen.inc', 'w').write('\n'.join(lines) + '\n')
    v = rd('sound/voice_groups.inc')
    if 'voicegroups/ashen.inc' not in v:
        a = '.include "sound/voicegroups/title.inc"\n'
        assert a in v
        v = v.replace(a, a + '.include "sound/voicegroups/ashen.inc"\n')
        open('sound/voice_groups.inc', 'w').write(v)


def wire():
    # round 7: catch jingle and evolution / hatch intro. {PLAY_BGM X} in a battle string needs X in charmap.txt
    num = int(re.search(r'#define MUS_ASHEN_CAUGHT +(\d+)', rd('include/constants/songs.h')).group(1))
    cm = re.sub(r'MUS_ASHEN_CAUGHT = .*\n', '', rd('charmap.txt'))
    cm = cm.replace('MUS_CAUGHT = 60 01\n', 'MUS_CAUGHT = 60 01\nMUS_ASHEN_CAUGHT = %02X %02X\n' % (num & 0xFF, num >> 8), 1)
    open('charmap.txt', 'w').write(cm)
    for p, a, b in (('src/battle_message.c', '{PLAY_BGM MUS_CAUGHT}', '{PLAY_BGM MUS_ASHEN_CAUGHT}'),
                    ('src/evolution_scene.c', 'PlaySE(MUS_EVOLUTION_INTRO);', 'PlaySE(MUS_ASHEN_EVOLUTION_INTRO);'),
                    ('src/egg_hatch.c', 'PlayBGM(MUS_EVOLUTION_INTRO);', 'PlayBGM(MUS_ASHEN_EVOLUTION_INTRO);'),
                    ('src/battle_anim_throw.c', 'PlaySE(MUS_RG_CAUGHT_INTRO);', 'PlaySE(MUS_ASHEN_CAUGHT_INTRO);')):
        t = rd(p)
        open(p, 'w').write(t.replace(a, b))
    for song, maps in MAP_MUSIC.items():
        for m in maps:
            p = 'data/maps/%s/map.json' % m
            j = json.load(open(p))
            j['music'] = song
            open(p, 'w').write(json.dumps(j, indent=2) + '\n')
    # the Requiem: Maelis's choice at the Core and the Last Edition's ending card
    p = 'data/maps/TheCore/scripts.inc'; s = rd(p)
    if 'MUS_ASHEN_REQUIEM' not in s:
        s = s.replace('TheCore_EventScript_Requiem::\n\tmsgbox TheCore_Text_RequiemIntro, MSGBOX_DEFAULT\n',
                      'TheCore_EventScript_Requiem::\n\tplaybgm MUS_ASHEN_REQUIEM, FALSE\n\tmsgbox TheCore_Text_RequiemIntro, MSGBOX_DEFAULT\n', 1)
        s = s.replace('\tmsgbox TheCore_Text_TakeYourTime, MSGBOX_DEFAULT\n\trelease\n',
                      '\tmsgbox TheCore_Text_TakeYourTime, MSGBOX_DEFAULT\n\tfadedefaultbgm\n\trelease\n', 1)
        s = s.replace('\twaitfanfare\n\twaitbuttonpress\n\trelease\n', '\twaitfanfare\n\twaitbuttonpress\n\tfadedefaultbgm\n\trelease\n', 1)
        assert s.count('MUS_ASHEN_REQUIEM') == 1 and s.count('fadedefaultbgm') >= 2
        open(p, 'w').write(s)
    for p, P in (('data/maps/Lanternrow_Press/scripts.inc', 'Lanternrow_Press'), ('tools/ashen/gen_postgame_finale.py', '%(P)s')):
        s = rd(p)
        if 'MUS_ASHEN_REQUIEM' not in s:
            a = '\tplayfanfare MUS_OBTAIN_TMHM\n\twaitfanfare\n'
            assert s.count(a) == 1, p
            s = s.replace(a, a + '\tplaybgm MUS_ASHEN_REQUIEM, FALSE\n')
            a = '\tfadescreen FADE_FROM_BLACK\n\treleaseall\n\tend\n\n%s_EventScript_FinaleBurn1::' % P
            assert s.count(a) == 1, p
            s = s.replace(a, '\tfadescreen FADE_FROM_BLACK\n\tfadedefaultbgm\n\treleaseall\n\tend\n\n%s_EventScript_FinaleBurn1::' % P)
            open(p, 'w').write(s)
    p = 'src/title_screen.c'; s = rd(p)
    s = s.replace('m4aSongNumStart(MUS_TITLE);', 'm4aSongNumStart(MUS_ASHEN_TITLE); // Ashen Requiem: own title theme', 1)
    open(p, 'w').write(s)
    # legendary + victory music (gen_music.py round 3)
    p = 'src/pokemon.c'; s = rd(p)
    if 'MUS_ASHEN_VS_LEGEND' not in s:
        for a, b in (('            return MUS_VS_KYOGRE_GROUDON;\n', '            return MUS_ASHEN_VS_TITAN;\n'),
                     ('        default:\n            return MUS_RG_VS_LEGEND;\n', '        default:\n            return MUS_ASHEN_VS_LEGEND;\n')):
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        open(p, 'w').write(s)
    p = 'src/battle_setup.c'; s = rd(p)
    if 'MUS_ASHEN_VS_LEGEND' not in s:
        s = s.replace('MUS_VS_KYOGRE_GROUDON', 'MUS_ASHEN_VS_TITAN').replace('MUS_RG_VS_LEGEND', 'MUS_ASHEN_VS_LEGEND')
        open(p, 'w').write(s)
    for p in ('src/battle_main.c', 'src/battle_script_commands.c'):
        s = rd(p)
        for a, b in (('PlayBGM(MUS_VICTORY_GYM_LEADER)', 'PlayBGM(MUS_ASHEN_VICTORY_LEADER)'),
                     ('PlayBGM(MUS_VICTORY_TRAINER)', 'PlayBGM(MUS_ASHEN_VICTORY_TRAINER)'),
                     ('PlayBGM(MUS_VICTORY_LEAGUE)', 'PlayBGM(MUS_ASHEN_VICTORY_LEAGUE)'),
                     ('PlayBGM(MUS_VICTORY_AQUA_MAGMA)', 'PlayBGM(MUS_ASHEN_VICTORY_TRAINER)'),
                     ('PlayBGM(MUS_VICTORY_WILD)', 'PlayBGM(MUS_ASHEN_VICTORY_WILD)'),
                     ('B_COMM_TO_CONTROLLER, MUS_VICTORY_TRAINER, TRUE)', 'B_COMM_TO_CONTROLLER, MUS_ASHEN_VICTORY_TRAINER, TRUE)')):
            s = s.replace(a, b)
        open(p, 'w').write(s)
    # our clinics and marts
    for m in json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']:
        f = 'data/maps/%s/map.json' % m
        j = json.load(open(f))
        want = 'MUS_ASHEN_CLINIC' if m.endswith('_Clinic') else 'MUS_ASHEN_MART' if m.endswith('_Mart') else None
        if want and j.get('music') != want:
            j['music'] = want
            open(f, 'w').write(json.dumps(j, indent=2) + '\n')
    p = 'src/pokemon.c'; s = rd(p)
    if 'MUS_ASHEN_VS_WILD' not in s:   # the rest of the battle themes (see REWORKS / vs_aurel)
        for a, b in (('            return MUS_VS_AQUA_MAGMA_LEADER;\n', '            return MUS_ASHEN_VS_COVENANT;\n'),
                     ('            return MUS_VS_AQUA_MAGMA;\n', '            return MUS_ASHEN_VS_COVENANT;\n'),
                     ('            return MUS_VS_GYM_LEADER;\n', '            return MUS_ASHEN_VS_LEADER;\n'),
                     ('            return MUS_VS_CHAMPION;\n', '            return MUS_ASHEN_VS_AUREL;\n'),
                     ('            return MUS_VS_ELITE_FOUR;\n', '            return MUS_ASHEN_VS_ELITE;\n'),
                     ('            return MUS_VS_FRONTIER_BRAIN;\n', '            return MUS_ASHEN_VS_ELITE;\n'),
                     ('            return MUS_VS_RIVAL;\n        case TRAINER_CLASS_ELITE_FOUR:', '            return MUS_ASHEN_VS_CORIN;\n        case TRAINER_CLASS_ELITE_FOUR:'),
                     ('            else\n                return MUS_VS_TRAINER;\n', '            else\n                return MUS_ASHEN_VS_TRAINER;\n'),
                     ('        else\n            return MUS_VS_WILD;\n', '        else\n            return MUS_ASHEN_VS_WILD;\n'),
                     ('        case TRAINER_CLASS_TEAM_AQUA:\n', '        case TRAINER_CLASS_CHANNELER_FRLG: // Ashen Requiem: SISTER (Covenant)\n        case TRAINER_CLASS_TEAM_AQUA:\n')):
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        open(p, 'w').write(s)
    # round 4: the raft, underwater, and the trainers' approach themes
    for p in ('src/overworld.c', 'src/field_effect.c'):
        t = rd(p)
        t = re.sub(r'\bMUS_SURF\b', 'MUS_ASHEN_RAFT', t)
        t = re.sub(r'\bMUS_UNDERWATER\b', 'MUS_ASHEN_UNDERWATER', t)
        open(p, 'w').write(t)
    p = 'src/data/trainer_approach_music.h'; t = rd(p)
    for n in ENCOUNTERS:
        t = re.sub(r'= MUS_ENCOUNTER_%s,' % n.upper(), '= MUS_ASHEN_ENC_%s,' % n.upper(), t)
    open(p, 'w').write(t)
    # round 5: fanfares (played by sound.c through AshenFanfareSong), evolution, Hall of Fame, credits
    p = 'src/sound.c'; t = rd(p)
    if 'AshenFanfareSong' not in t:
        pairs = [('MUS_LEVEL_UP', 'MUS_ASHEN_FF_LEVEL_UP'), ('MUS_OBTAIN_ITEM', 'MUS_ASHEN_FF_OBTAIN_ITEM'),
                 ('MUS_EVOLVED', 'MUS_ASHEN_FF_EVOLVED'), ('MUS_OBTAIN_TMHM', 'MUS_ASHEN_FF_OBTAIN_TMHM'),
                 ('MUS_HEAL', 'MUS_ASHEN_FF_HEAL'), ('MUS_OBTAIN_BADGE', 'MUS_ASHEN_FF_OBTAIN_BADGE'),
                 ('MUS_MOVE_DELETED', 'MUS_ASHEN_FF_MOVE_DELETED'), ('MUS_OBTAIN_BERRY', 'MUS_ASHEN_FF_OBTAIN_BERRY'),
                 ('MUS_RG_OBTAIN_KEY_ITEM', 'MUS_ASHEN_FF_KEY_ITEM')]
        fn = ('// Ashen Requiem: the fanfares are reworked copies (tools/ashen/gen_music.py); scripts still name the vanilla ones\n'
              'static u16 AshenFanfareSong(u16 songNum)\n{\n    switch (songNum)\n    {\n' +
              ''.join('    case %s: return %s;\n' % pr for pr in pairs) + '    default: return songNum;\n    }\n}\n\n')
        a = 'void PlayFanfareByFanfareNum(u8 fanfareNum)\n'
        assert t.count(a) == 1
        t = t.replace(a, fn + a)
        a = '    songNum = sFanfares[fanfareNum].songNum;\n'
        assert t.count(a) == 1
        t = t.replace(a, '    songNum = AshenFanfareSong(sFanfares[fanfareNum].songNum);\n')
        open(p, 'w').write(t)
    for p in ('src/evolution_scene.c', 'src/egg_hatch.c', 'src/trade.c'):
        t = rd(p)
        t = re.sub(r'\bMUS_EVOLUTION\b', 'MUS_ASHEN_EVOLUTION', t)
        t = t.replace('PlayBGM(MUS_EVOLVED)', 'PlayBGM(MUS_ASHEN_FF_EVOLVED)')
        open(p, 'w').write(t)
    for p in ('src/hall_of_fame.c',):
        t = rd(p); t = re.sub(r'\bMUS_HALL_OF_FAME\b', 'MUS_ASHEN_HALL_OF_FAME', t); open(p, 'w').write(t)
    p = 'src/intro.c'; t = rd(p)
    t = t.replace('m4aSongNumStart(MUS_INTRO);', 'm4aSongNumStart(MUS_ASHEN_INTRO);'); open(p, 'w').write(t)
    p = 'src/main_menu.c'; t = rd(p)
    t = t.replace('PlayBGM(MUS_MT_PYRE); // Ashen Requiem: somber intro (was MUS_ROUTE122)',
                  'PlayBGM(MUS_ASHEN_NEWGAME); // Ashen Requiem: the hometown theme, slowed (was MUS_ROUTE122)')
    open(p, 'w').write(t)
    p = 'src/credits.c'; t = rd(p)
    t = t.replace('m4aSongNumStart(MUS_CREDITS);', 'm4aSongNumStart(MUS_ASHEN_CREDITS);')
    t = t.replace('m4aSongNumStart(MUS_END);', 'm4aSongNumStart(MUS_ASHEN_END);')
    open(p, 'w').write(t)
    if 'MUS_ASHEN_VS_HALCYON' not in s:
        a = '        case TRAINER_CLASS_TEAM_AQUA:\n'
        assert s.count(a) == 1
        s = s.replace(a, '        case TRAINER_CLASS_TEAM_ROCKET_FRLG: // Ashen Requiem: HALCYON\n            return MUS_ASHEN_VS_HALCYON;\n' + a)
        open(p, 'w').write(s)


# round 6: common sound effects, reworked IN PLACE (same song ids, so every call site keeps working): lower and a touch
# slower, read from the vanilla midi at git SFX_REV so a re-run doesn't stack the change
SFX_REV = 'c54e470b'
SFX = [('se_door', -3, 0.95), ('se_exit', -3, 0.95), ('se_pc_on', -4, 0.9), ('se_pc_login', -4, 0.9),
       ('se_pc_off', -4, 0.9), ('se_select', -2, 1.0), ('se_win_open', -2, 1.0), ('se_ledge', -2, 1.0),
       ('se_ding_dong', -3, 0.9), ('se_use_item', -3, 0.95), ('se_repel', -3, 0.95),
       # round 7, battle: throws, ball, catch clicks, tray, faint, low HP, hit feedback, flee, shiny, stats, Exp.
       ('se_ball_throw', -2, 1.0), ('se_ball_open', -3, 1.0), ('se_ball', -3, 1.0), ('se_ball_bounce_1', -2, 1.0),
       ('se_ball_bounce_2', -2, 1.0), ('se_ball_bounce_3', -2, 1.0), ('se_ball_bounce_4', -2, 1.0),
       ('se_ball_tray_enter', -3, 1.0), ('se_ball_tray_ball', -3, 1.0), ('se_ball_tray_exit', -3, 1.0),
       ('se_faint', -3, 0.92), ('se_low_health', -4, 0.9), ('se_effective', -2, 1.0), ('se_super_effective', -3, 1.0),
       ('se_not_effective', -3, 1.0), ('se_flee', -3, 0.95), ('se_shiny', -2, 0.95), ('se_m_stat_increase', -3, 1.0),
       ('se_m_stat_decrease', -3, 1.0), ('se_exp', -3, 1.0), ('se_exp_max', -3, 0.95),
       # round 7, menus and field: save, bag pocket switch, bump, warps, shop, dex, card, clicks, success/fail, unlock,
       # Geiger counter (itemfinder), sliding door, rotating gate
       ('se_save', -3, 0.92), ('se_switch', -2, 1.0), ('se_wall_hit', -3, 1.0), ('se_warp_in', -4, 0.92),
       ('se_warp_out', -4, 0.92), ('se_shop', -3, 0.95), ('se_dex_page', -2, 1.0), ('se_dex_scroll', -2, 1.0),
       ('se_card', -3, 1.0), ('se_click', -2, 1.0), ('se_success', -3, 0.95), ('se_failure', -3, 0.95),
       ('se_unlock', -3, 0.95), ('se_itemfinder', -5, 1.0), ('se_sliding_door', -3, 0.95), ('se_rotating_gate', -3, 1.0),
       # round 8, weather and ambience (slower, darker loops)
       ('se_rain', -3, 0.9), ('se_rain_stop', -3, 0.9), ('se_downpour', -3, 0.9), ('se_downpour_stop', -3, 0.9),
       ('se_thunder', -4, 0.95), ('se_thunder2', -4, 0.95), ('se_thunderstorm', -3, 0.9), ('se_thunderstorm_stop', -3, 0.9),
       # round 8, the most used move sounds (battle_anim_scripts.s): darker, same tempo (the animations are timed in frames)
       ('se_m_explosion', -2, 1.0),
       ('se_m_comet_punch', -2, 1.0),
       ('se_m_flame_wheel', -2, 1.0),
       ('se_m_vital_throw2', -2, 1.0),
       ('se_m_rock_throw', -2, 1.0),
       ('se_m_self_destruct', -2, 1.0),
       ('se_m_mega_kick2', -2, 1.0),
       ('se_m_crabhammer', -2, 1.0),
       ('se_m_icy_wind', -2, 1.0),
       ('se_m_thunderbolt2', -2, 1.0),
       ('se_m_jump_kick', -2, 1.0),
       ('se_m_double_team', -2, 1.0),
       ('se_m_swagger', -2, 1.0),
       ('se_m_charge', -2, 1.0),
       ('se_m_bubble3', -2, 1.0),
       ('se_m_double_slap', -2, 1.0),
       ('se_m_swift', -2, 1.0),
       ('se_m_razor_wind', -2, 1.0),
       ('se_m_horn_attack', -2, 1.0),
       ('se_m_dragon_rage', -2, 1.0),
       ('se_m_psybeam', -2, 1.0),
       ('se_m_mega_kick', -2, 1.0),
       ('se_m_take_down', -2, 1.0),
       ('se_m_tail_whip', -2, 1.0),
       ('se_m_supersonic', -2, 1.0),
       ('se_m_razor_wind2', -2, 1.0),
       ('se_m_scratch', -2, 1.0),
       ('se_m_cut', -2, 1.0),
       ('se_m_flame_wheel2', -2, 1.0),
       ('se_m_bubble', -2, 1.0),
       ('se_m_detect', -2, 1.0),
       ('se_m_petal_dance', -2, 1.0),
       # round 9, the next most used move sounds
       ('se_m_reversal', -2, 1.0),
       ('se_m_morning_sun', -2, 1.0),
       ('se_m_flamethrower', -2, 1.0),
       ('se_m_dig', -2, 1.0),
       ('se_m_attract', -2, 1.0),
       ('se_m_vital_throw', -2, 1.0),
       ('se_m_teleport', -2, 1.0),
       ('se_m_swagger2', -2, 1.0),
       ('se_m_nightmare', -2, 1.0),
       ('se_m_giga_drain', -2, 1.0),
       ('se_m_poison_powder', -2, 1.0),
       ('se_m_headbutt', -2, 1.0),
       ('se_m_toxic', -2, 1.0),
       ('se_m_thunder_wave', -2, 1.0),
       ('se_m_strength', -2, 1.0),
       ('se_m_bind', -2, 1.0),
       ('se_m_solar_beam', -2, 1.0),
       ('se_m_sacred_fire2', -2, 1.0),
       ('se_m_leer', -2, 1.0),
       ('se_m_fly', -2, 1.0),
       ('se_m_tri_attack2', -2, 1.0),
       ('se_m_psybeam2', -2, 1.0),
       ('se_m_hyper_beam', -2, 1.0),
       ('se_m_gust', -2, 1.0),
       ('se_m_bubble2', -2, 1.0),
       ('se_m_brick_break', -2, 1.0),
       ('se_m_uproar', -2, 1.0),
       ('se_m_thunderbolt', -2, 1.0),
       ('se_m_reflect', -2, 1.0),
       ('se_m_heal_bell', -2, 1.0),
       ('se_m_charm', -2, 1.0),
       ('se_m_sand_attack', -2, 1.0),
       ('se_m_mist', -2, 1.0),
       ('se_m_wing_attack', -2, 1.0),
       ('se_m_harden', -2, 1.0),
       ('se_m_fire_punch', -2, 1.0),
       ('se_m_string_shot2', -2, 1.0),
       ('se_m_minimize', -2, 1.0),
       ('se_m_metronome', -2, 1.0),
       ('se_m_dive', -2, 1.0),
       ('se_m_waterfall', -2, 1.0),
       ('se_m_hydro_pump', -2, 1.0),
       ('se_m_gust2', -2, 1.0),
       ('se_m_faint_attack', -2, 1.0),
       ('se_m_bite', -2, 1.0),
       ('se_m_belly_drum', -2, 1.0),
       ('se_m_teeter_dance', -2, 1.0),
       ('se_m_surf', -2, 1.0)]


def sfx():
    import io, subprocess
    for stem, semis, factor in SFX:
        data = subprocess.run(['git', 'show', '%s:%s/%s.mid' % (SFX_REV, MID, stem)], capture_output=True, check=True).stdout
        mf = mido.MidiFile(file=io.BytesIO(data), clip=True)
        for tr in mf.tracks:
            for m in tr:
                if m.type == 'set_tempo': m.tempo = int(m.tempo / factor)
                if m.type in ('note_on', 'note_off'): m.note = max(0, min(127, m.note + semis))
        mf.save(MID + '/' + stem + '.mid')


if __name__ == '__main__':
    register()
    sfx()
    for c, f, src, fac, semis, minor, *given in REWORKS:
        k, mode = rework(src, f, fac, semis, minor, given[0] if given else None)
        print('%-24s from %-16s key %s %s' % (f, src, 'C C# D Eb E F F# G Ab A Bb B'.split()[k], mode))
    for c, f in ORIGINALS:
        COMPOSE[f]().save(MID + '/' + f + '.mid')
        print('composed', f)
    voicegroup()
    wire()
    print('ok')
