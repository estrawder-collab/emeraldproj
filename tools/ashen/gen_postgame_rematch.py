"""Ashen Requiem postgame rematches (story 39). Run once from repo root, after gen_postgame_wren.py.

Every gym leader and Corin can be fought again after the Requiem choice, at levels 78-85, as often as you like
(cleartrainerflag before each battle). Each also gets a line for the Burn ending and one for the Seal ending.
Teams: Dex, Nadia, Fern, Bram and Vesper get new six-POKeMON teams (their story teams were small); the twins, Osric,
Skye, Mara, Ilse and Corin keep their story teams, raised to 78-85 with perfect IVs (Osric: 0 Speed, Trick Room).
Slots are recycled vanilla rival battles (logged in docs/ashen_requiem/trainer_slots.md).

Hooks: each leader's talk script gets `goto_if_ge VAR_ASHEN_STORY, 39, <Leader>Postgame` as its first line (Fern's is in
her lab). Ilse (Spire dock), the twins (double battle) and Corin (Brineworks pipes) get the rematch at the end of their
postgame talk. Scripts are appended to each map's scripts.inc between `@ >>> postgame rematch` / `@ <<<` markers so the
generator can be re-run.
"""
import re

def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:80], s.count(a)); wr(p, s.replace(a, b))

IV31 = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
def mon(sp, lv, item, ability, nature, moves, evs):
    return '\n'.join(['%s @ %s' % (sp, item), 'Level: %d' % lv, 'Ability: ' + ability, 'Nature: ' + nature, IV31,
                      'EVs: ' + evs] + ['- ' + m for m in moves]) + '\n'
PHYS, SPEC, BULK = '252 Atk / 252 Spe / 6 HP', '252 SpA / 252 Spe / 6 HP', '252 HP / 252 Def / 6 SpD'

NEW_TEAMS = {
 'DEX': [
    mon('Pelipper', 78, 'Damp Rock', 'Drizzle', 'Bold', ('Hurricane', 'Scald', 'U-turn', 'Roost'), BULK),
    mon('Floatzel', 78, 'Mystic Water', 'Swift Swim', 'Adamant', ('Liquidation', 'Ice Punch', 'Crunch', 'Aqua Jet'), PHYS),
    mon('Ludicolo', 79, 'Life Orb', 'Swift Swim', 'Modest', ('Hydro Pump', 'Giga Drain', 'Ice Beam', 'Focus Blast'), SPEC),
    mon('Drednaw', 79, 'White Herb', 'Swift Swim', 'Adamant', ('Liquidation', 'Stone Edge', 'Crunch', 'Shell Smash'), PHYS),
    mon('Kingdra', 80, 'Choice Specs', 'Swift Swim', 'Modest', ('Hydro Pump', 'Draco Meteor', 'Ice Beam', 'Hurricane'), SPEC),
    mon('Barraskewda', 80, 'Choice Band', 'Swift Swim', 'Adamant', ('Liquidation', 'Close Combat', 'Psychic Fangs', 'Aqua Jet'), PHYS)],
 'NADIA': [
    mon('Bronzong', 78, 'Leftovers', 'Levitate', 'Relaxed', ('Gyro Ball', 'Earthquake', 'Stealth Rock', 'Hypnosis'), BULK),
    mon('Magnezone', 78, 'Choice Specs', 'Magnet Pull', 'Modest', ('Flash Cannon', 'Thunderbolt', 'Volt Switch', 'Body Press'), SPEC),
    mon('Scizor', 79, 'Choice Band', 'Technician', 'Adamant', ('Bullet Punch', 'U-turn', 'Close Combat', 'Knock Off'), PHYS),
    mon('Kingambit', 79, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance'), PHYS),
    mon('Metagross', 79, 'Life Orb', 'Clear Body', 'Jolly', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'), PHYS),
    mon('Klinklang', 80, 'Life Orb', 'Clear Body', 'Adamant', ('Shift Gear', 'Gear Grind', 'Wild Charge', 'Substitute'), PHYS)],
 'FERN': [
    mon('Vileplume', 79, 'Black Sludge', 'Effect Spore', 'Calm', ('Giga Drain', 'Sludge Bomb', 'Strength Sap', 'Sleep Powder'), BULK),
    mon('Ferrothorn', 79, 'Leftovers', 'Iron Barbs', 'Relaxed', ('Power Whip', 'Gyro Ball', 'Leech Seed', 'Spikes'), BULK),
    mon('Victreebel', 79, 'Life Orb', 'Chlorophyll', 'Adamant', ('Power Whip', 'Sludge Bomb', 'Sucker Punch', 'Sleep Powder'), PHYS),
    mon('Breloom', 80, 'Focus Sash', 'Technician', 'Jolly', ('Mach Punch', 'Bullet Seed', 'Rock Tomb', 'Spore'), PHYS),
    mon('Venusaur', 80, 'Life Orb', 'Chlorophyll', 'Modest', ('Giga Drain', 'Sludge Bomb', 'Earth Power', 'Sleep Powder'), SPEC),
    mon('Lilligant-Hisui', 81, 'Choice Scarf', 'Chlorophyll', 'Jolly', ('Close Combat', 'Leaf Blade', 'Ice Spinner', 'Victory Dance'), PHYS)],
 'BRAM': [
    mon('Torkoal', 79, 'Heat Rock', 'Drought', 'Bold', ('Lava Plume', 'Body Press', 'Stealth Rock', 'Yawn'), BULK),
    mon('Magcargo', 79, 'Leftovers', 'Flame Body', 'Modest', ('Lava Plume', 'Power Gem', 'Recover', 'Shell Smash'), SPEC),
    mon('Coalossal', 80, 'Heavy-Duty Boots', 'Steam Engine', 'Quiet', ('Heat Wave', 'Rapid Spin', 'Will-O-Wisp', 'Stone Edge'), BULK),
    mon('Centiskorch', 80, 'Choice Band', 'Flash Fire', 'Adamant', ('Fire Lash', 'Leech Life', 'Crunch', 'Power Whip'), PHYS),
    mon('Houndoom', 80, 'Life Orb', 'Flash Fire', 'Timid', ('Fire Blast', 'Dark Pulse', 'Sludge Bomb', 'Nasty Plot'), SPEC),
    mon('Turtonator', 81, 'White Herb', 'Shell Armor', 'Modest', ('Shell Smash', 'Flamethrower', 'Draco Meteor', 'Earthquake'), SPEC)],
 'VESPER': [
    mon('Xatu', 80, 'Sitrus Berry', 'Magic Bounce', 'Timid', ('Psychic', 'Air Slash', 'Heat Wave', 'Roost'), SPEC),
    mon('Medicham', 80, 'Choice Band', 'Pure Power', 'Jolly', ('High Jump Kick', 'Zen Headbutt', 'Bullet Punch', 'Ice Punch'), PHYS),
    mon('Farigiraf', 81, 'Sitrus Berry', 'Armor Tail', 'Modest', ('Twin Beam', 'Hyper Voice', 'Calm Mind', 'Thunderbolt'), SPEC),
    mon('Reuniclus', 81, 'Life Orb', 'Magic Guard', 'Modest', ('Psychic', 'Focus Blast', 'Shadow Ball', 'Calm Mind'), SPEC),
    mon('Espeon', 81, 'Twisted Spoon', 'Magic Bounce', 'Timid', ('Expanding Force', 'Shadow Ball', 'Dazzling Gleam', 'Morning Sun'), SPEC),
    mon('Hatterene', 82, 'Life Orb', 'Magic Bounce', 'Quiet', ('Expanding Force', 'Dazzling Gleam', 'Mystical Fire', 'Calm Mind'), SPEC)],
}
# story teams raised by `add` levels
RAISED = {'JUNO_AND_TAL': ('TRAINER_JUNO_AND_TAL_1', 38), 'OSRIC': ('TRAINER_FATHER_OSRIC_1', 33), 'SKYE': ('TRAINER_SKYE_ARDEN_1', 27),
          'MARA': ('TRAINER_MARA_THANE_1', 22), 'ILSE': ('TRAINER_ILSE_MARROW_1', 17),
          'CORIN_TINKATON': ('TRAINER_CORIN_CORE_TINKATON', 19), 'CORIN_CHANDELURE': ('TRAINER_CORIN_CORE_CHANDELURE', 19)}
STORY = {'DEX': 'TRAINER_DEX_HARROW_1', 'NADIA': 'TRAINER_NADIA_KURZ_1', 'FERN': 'TRAINER_FERN_OKONKWO_1',
         'BRAM': 'TRAINER_BRAM_HOLLOWAY_1', 'VESPER': 'TRAINER_VESPER_LANE_1'}
SLOTS = {'DEX': 'TRAINER_MAY_ROUTE_103_MUDKIP', 'NADIA': 'TRAINER_MAY_ROUTE_103_TREECKO', 'FERN': 'TRAINER_MAY_ROUTE_103_TORCHIC',
         'BRAM': 'TRAINER_MAY_ROUTE_110_MUDKIP', 'VESPER': 'TRAINER_MAY_ROUTE_110_TREECKO', 'JUNO_AND_TAL': 'TRAINER_MAY_ROUTE_110_TORCHIC',
         'OSRIC': 'TRAINER_MAY_ROUTE_119_MUDKIP', 'SKYE': 'TRAINER_MAY_ROUTE_119_TREECKO', 'MARA': 'TRAINER_MAY_ROUTE_119_TORCHIC',
         'ILSE': 'TRAINER_BRENDAN_ROUTE_103_MUDKIP', 'CORIN_TINKATON': 'TRAINER_BRENDAN_ROUTE_103_TREECKO',
         'CORIN_CHANDELURE': 'TRAINER_BRENDAN_ROUTE_103_TORCHIC'}
WHERE = {'DEX': 'Saltgate gym', 'NADIA': 'Rustline gym', 'FERN': 'Gardenshade lab', 'BRAM': 'The Kiln gym', 'VESPER': 'Lanternrow gym',
         'JUNO_AND_TAL': 'Brineworks, Purification Tower door (double)', 'OSRIC': 'Old Quarter gym', 'SKYE': 'Skyway gym',
         'MARA': 'Halcyon Spire roof', 'ILSE': 'Halcyon Spire dock', 'CORIN_TINKATON': 'Brineworks pipes (player chose Litwick)',
         'CORIN_CHANDELURE': 'Brineworks pipes (player chose Shroodle/Tinkatink)'}

op = rd('include/constants/opponents.h')
def resolve(alias):
    m = re.search(r'#define %s\s+(\w+)' % alias, op); v = m.group(1)
    return alias if v.isdigit() else v
tp = rd('src/data/trainers.party')
def block_of(const):
    """The block's own text, without a trailing '/* recycled as ... */' note that belongs to the next block."""
    i = tp.index('=== %s ===\n' % const); j = tp.find('\n=== ', i + 1)
    b = tp[i:(len(tp) if j == -1 else j + 1)]
    return re.sub(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', '', b)
def header_of(block):
    return block[:block.index('\n\n') + 2].split('\n', 1)[1]   # without the === line

blocks = {}
for k, team in NEW_TEAMS.items():
    blocks[k] = header_of(block_of(resolve(STORY[k]))) + '\n'.join(team)
for k, (alias, add) in RAISED.items():
    b = block_of(resolve(alias)).split('\n', 1)[1]
    b = re.sub(r'^Level: (\d+)$', lambda m: 'Level: %d' % (int(m.group(1)) + add), b, flags=re.M)
    iv = IV31.replace('31 Spe', '0 Spe') if k == 'OSRIC' else IV31
    b = re.sub(r'^IVs: .*$', iv, b, flags=re.M)
    blocks[k] = b if b.endswith('\n') else b + '\n'

# radioactive items (gen_rad_items.py), tier by the leader's town: Dim outer, Glowing burn zone, Molten near the Core
RAD = {
 'DEX': {'Floatzel': 'Dim Core Shard', 'Ludicolo': 'Dim Rad Tonic'},
 'NADIA': {'Metagross': 'Dim Core Shard', 'Bronzong': 'Dim Rad Tonic'},
 'FERN': {'Victreebel': 'Dim Core Shard', 'Venusaur': 'Dim Rad Stim'},
 'BRAM': {'Houndoom': 'Glowing Core Shard', 'Centiskorch': 'Glowing Rad Stim'},
 'VESPER': {'Reuniclus': 'Glowing Core Shard', 'Xatu': 'Glowing Rad Tonic'},          # Magic Guard: no burn
 'JUNO_AND_TAL': {'Vikavolt': 'Glowing Core Shard', 'Ampharos': 'Glowing Rad Tonic'},
 'OSRIC': {'Golurk': 'Molten Core Shard', 'Spiritomb': 'Molten Rad Tonic'},
 'SKYE': {'Noivern': 'Molten Core Shard', 'Hawlucha': 'Molten Rad Stim'},             # Unburden fires when it's used
 'MARA': {'Clefable': 'Molten Core Shard'},                                           # Magic Guard
 'ILSE': {'Lucario': 'Molten Core Shard', 'Weavile': 'Molten Rad Stim', 'Gyarados': 'Molten Rad Tonic'},
 'CORIN_TINKATON': {'Houndoom': 'Glowing Core Shard', 'Honchkrow': 'Glowing Rad Tonic'},
 'CORIN_CHANDELURE': {'Houndoom': 'Glowing Core Shard', 'Honchkrow': 'Glowing Rad Tonic'},
}
for k, swaps in RAD.items():
    for sp, item in swaps.items():
        blocks[k], n = re.subn(r'^%s @ .*$' % re.escape(sp), '%s @ %s' % (sp, item), blocks[k], flags=re.M)
        assert n == 1, (k, sp, n)

for k, body in blocks.items():
    const = SLOTS[k]; alias = 'TRAINER_%s_REMATCH' % k
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])   # the next block's note: keep it
    if tail: j -= len(tail.group(0))
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    pre = tp[:i]
    if pre.endswith(note): pre = pre[:-len(note)]
    tp = pre + note + '=== %s ===\n' % const + body.rstrip('\n') + '\n\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % ('TRAINER_%s_REMATCH' % k, SLOTS[k]) for k in SLOTS if 'TRAINER_%s_REMATCH' % k not in op)
if add: edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for k, c in SLOTS.items():
    a = 'TRAINER_%s_REMATCH' % k
    if a not in doc: doc += '| %s | %s | postgame rematch: %s |\n' % (c, a, WHERE[k])
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- scripts ----------------
def s_(text):   # one .string per line; \\p / \\n / \\l already in text
    out = []
    for line in text.split('\n'):
        out.append('\t.string "%s"' % line)
    return '\n'.join(out)

# map, talk label (hook goes right under it), prefix, rematch kind, texts
L = {
 'DEX': ('SaltgateDocks_Gym', 'SaltgateDocks_Gym_EventScript_Dex', 'single', {
   'hello': "DEX: Champion! Still smells like\\nrain in here, doesn't it?$",
   'burn': "DEX: Ash on the water again. The\\nferries run full anyway.\\p"
           "Half the city wants out. The other\\nhalf wants in, to see it burn.$",
   'seal': "DEX: First ferry full of tourists\\ndocked this morning.\\p"
           "Tourists! In SALTGATE! I nearly\\nfell off the pier.$",
   'ask': "DEX: My crew's grown up since our\\nfirst fight. Want to see?$",
   'intro': "DEX: Batten down! Here comes\\nthe storm!$",
   'defeat': "DEX: Washed out, again!$",
   'no': "DEX: Tide'll still be here\\ntomorrow.$",
   'won': "DEX: Come back when it rains.\\nWe're better in the rain.$"}),
 'NADIA': ('Rustline_Gym', 'Rustline_Gym_EventScript_Nadia', 'single', {
   'hello': "NADIA: The rail yard's never been\\nthis busy. Feels good.$",
   'burn': "NADIA: The CORE SHUTTLE line is gone\\nfor good. The fire took it.\\p"
           "So we're laying new track around\\nthe burn. Longer. Safer.$",
   'seal': "NADIA: They're reopening the CORE\\nSHUTTLE line.\\p"
           "My father drove that train. I'm\\ndriving the first one back.$",
   'ask': "NADIA: I rebuilt my whole team\\nfrom the frame up. Test run?$",
   'intro': "NADIA: All gears engaged.\\nFull speed!$",
   'defeat': "NADIA: Derailed! Good run.$",
   'no': "NADIA: The yard's open whenever\\nyou want a ride.$",
   'won': "NADIA: Back to the workbench.\\nI know what to fix.$"}),
 'FERN': ('Gardenshade_Lab', 'Gardenshade_Lab_EventScript_Fern', 'single', {
   'hello': "FERN: {PLAYER}! Mind the samples.\\nThere are a lot more now.\\p"
            "We broke the concrete off the old\\ntunnel. MIREWOOD is past it.\\p"
            "HALCYON drained the CORE's coolant\\nout there for eight years. Go look.$",
   'burn': "FERN: The readings in the soil are\\nclimbing again, with the fire.\\p"
           "But this time they get published.\\nEvery number.$",
   'seal': "FERN: The radiation in the soil is\\nfalling. Slowly.\\p"
           "Things will grow here again in my\\nlifetime. I didn't think so before.$",
   'ask': "FERN: My POKéMON need the exercise.\\nA rematch? Out back?$",
   'intro': "FERN: Roots deep, {PLAYER}!$",
   'defeat': "FERN: Pruned, again.$",
   'no': "FERN: Another time, then.\\nThe garden keeps.$",
   'won': "FERN: Lovely fight. Now wash your\\nhands before you touch anything.$"}),
 'BRAM': ('TheKiln_Gym_1F', 'TheKiln_Gym_EventScript_Bram', 'single', {
   'hello': "BRAM: Champion. The furnace is\\nstill burning. Some things should.$",
   'burn': "BRAM: Every furnace worker in THE\\nKILN gets a checkup now. Free.\\p"
           "HALCYON's paying, by court order.\\nTook a fire to get it.$",
   'seal': "BRAM: The cement crews at the CORE\\nwere KILN folk.\\p"
           "They sealed it with their own\\nhands. Proudest I've ever been.$",
   'ask': "BRAM: Fires are banked high today.\\nCare to step into the heat?$",
   'intro': "BRAM: Stoke it! All the way up!$",
   'defeat': "BRAM: Ha! Burned down to\\nthe coals!$",
   'no': "BRAM: The furnace waits for\\nnobody, but I'll wait for you.$",
   'won': "BRAM: Good heat. Come back and\\nforge some more.$"}),
 'VESPER': ('Lanternrow_Gym', 'Lanternrow_Gym_EventScript_Vesper', 'single', {
   'hello': "VESPER: I knew you'd come today.\\nI drew your card this morning.$",
   'burn': "VESPER: I saw a fire in the cards,\\nthat night. I never said whose.\\p"
           "It turned out to be the right one.$",
   'seal': "VESPER: The cards keep showing a\\ndoor closing.\\p"
           "A door. Not a coffin. That's the\\nbest card in the deck.$",
   'ask': "VESPER: The cards say we fight.\\nShall we prove them right?$",
   'intro': "VESPER: I already know how this\\nends. Do you?$",
   'defeat': "VESPER: ...I misread the cards.\\nHow delightful.$",
   'no': "VESPER: Then the cards lied.\\nThey do that.$",
   'won': "VESPER: Same time next week.\\nThe cards insist.$"}),
 'OSRIC': ('OldQuarter_Gym', 'OldQuarter_Gym_EventScript_Osric', 'single', {
   'hello': "OSRIC: Welcome back, child. The\\ncandles are lit for you.$",
   'burn': "OSRIC: MAELIS and I agree on very\\nlittle. On the dead, we do.\\p"
           "The fire is their requiem. Let it\\nburn as long as it must.$",
   'seal': "OSRIC: Sealed, but not forgotten.\\p"
           "Every year, we will read all four\\nhundred and twelve names aloud.$",
   'ask': "OSRIC: Will you test your faith\\nagainst mine once more?$",
   'intro': "OSRIC: Time runs backwards in\\nthis house. Come.$",
   'defeat': "OSRIC: Amen. Well fought.$",
   'no': "OSRIC: Go in peace. The door is\\nnever locked.$",
   'won': "OSRIC: Light a candle on your\\nway out. For them.$"}),
 'SKYE': ('Skyway_Gym', 'Skyway_Gym_EventScript_Skye', 'single', {
   'hello': "SKYE: Hey, Champion! The express\\nstill flies, sort of.$",
   'burn': "SKYE: I flew over the CORE last\\nnight. You can see the glow from\\l"
           "the coast.\\p"
           "Ugly. Honest, though.$",
   'seal': "SKYE: Flew over the CORE yesterday.\\nIt's just a gray lid now.\\p"
           "Ugly. Wonderful.$",
   'ask': "SKYE: Tailwind's up. Feel like\\ncatching it with me?$",
   'intro': "SKYE: Clear skies! Full throttle!$",
   'defeat': "SKYE: Grounded! Ha, fair enough.$",
   'no': "SKYE: The wind'll keep. Fly\\nsafe!$",
   'won': "SKYE: Next time I'm taking the\\nhigh route.$"}),
 'MARA': ('HalcyonSpire_Roof', 'HalcyonSpire_Roof_EventScript_Mara', 'single', {
   'hello': "MARA: {PLAYER}. I still come up\\nhere to think. It's quiet.$",
   'burn': "MARA: Dad watched the fire on the\\nnews, in his cell.\\p"
           "He didn't say anything. He didn't\\nhave to.$",
   'seal': "MARA: Dad asked to see the seal.\\nThey let him look through a\\l"
           "window.\\p"
           "I think he cried. I hope he did.$",
   'ask': "MARA: Would you battle me? I need\\nsomething to make sense today.$",
   'intro': "MARA: Don't go easy on me.$",
   'defeat': "MARA: ...Thank you. I needed that.$",
   'no': "MARA: That's all right. I'll be\\nhere a while.$",
   'won': "MARA: Come back sometime. I like\\nhaving someone to lose to.$"}),
}
EXTRA = {   # rematch only (lines already exist): script appended to a postgame talk
 'JUNO_AND_TAL': ('Brineworks', 'double', {
   'ask': "JUNO: Miss the GYM already?\\nTAL: We could go a round. Two on two?$",
   'intro': "JUNO: Two currents...\\nTAL: ...one circuit! Again!$",
   'defeat': "JUNO: Shorted out...\\nTAL: ...together, at least.$",
   'needtwo': "TAL: Two currents need two\\nPOKéMON. Come back with a pair!$",
   'no': "TAL: The tower needs us anyway.$",
   'won': "JUNO: Good match. The water's\\ncleaner than our battling, though.$"}),
 'CORIN': ('Brineworks', 'single', {
   'ask': "CORIN: ...Want to battle?\\nNo grudges this time. Just a fight.$",
   'intro': "CORIN: Don't hold back. I won't.$",
   'defeat': "CORIN: Ha. Still you. Always you.$",
   'no': "CORIN: Yeah. Pipes first.$",
   'won': "CORIN: Thanks. That felt... clean.$"}),
 'ILSE': ('HalcyonSpire', 'single', {
   'ask': "ILSE: If you want to battle, I'm\\nhere. I owe you that much.$",
   'intro': "ILSE: No more lies between us.\\nOnly this.$",
   'defeat': "ILSE: You're stronger than the\\nCORE ever was.$",
   'no': "ILSE: Another day, then.$",
   'won': "ILSE: Come back whenever you\\nwant. I'm not going anywhere.$"}),
}
START, END = '@ >>> postgame rematch (gen_postgame_rematch.py)\n', '@ <<< postgame rematch\n'
def strip_old(s):
    if START in s: s = s[:s.index(START)] + s[s.index(END) + len(END):]
    return s.rstrip('\n') + '\n'
def rematch_body(P, k, kind, t, rematch):
    """The ask -> battle -> won/no part, reached with lock held."""
    out = ['%s_EventScript_%sRematchAsk::' % (P, k),
           '\tmsgbox %s_Text_%sRematchAsk, MSGBOX_YESNO' % (P, k),
           '\tgoto_if_eq VAR_RESULT, NO, %s_EventScript_%sRematchNo' % (P, k)]
    if k == 'CORIN':
        out += ['\tgoto_if_eq VAR_STARTER_MON, 0, %s_EventScript_CorinRematchTinkaton' % P,
                '\tcleartrainerflag TRAINER_CORIN_CHANDELURE_REMATCH',
                '\ttrainerbattle_single TRAINER_CORIN_CHANDELURE_REMATCH, %s_Text_CorinRematchIntro, %s_Text_CorinRematchDefeat, %s_EventScript_CorinRematchWon, NO_MUSIC' % (P, P, P),
                '\trelease', '\tend', '',
                '%s_EventScript_CorinRematchTinkaton::' % P,
                '\tcleartrainerflag TRAINER_CORIN_TINKATON_REMATCH',
                '\ttrainerbattle_single TRAINER_CORIN_TINKATON_REMATCH, %s_Text_CorinRematchIntro, %s_Text_CorinRematchDefeat, %s_EventScript_CorinRematchWon, NO_MUSIC' % (P, P, P)]
    elif kind == 'double':
        out += ['\tcleartrainerflag %s' % rematch,
                '\ttrainerbattle_double %s, %s_Text_%sRematchIntro, %s_Text_%sRematchDefeat, %s_Text_%sRematchNeedTwo, %s_EventScript_%sRematchWon, NO_MUSIC'
                % (rematch, P, k, P, k, P, k, P, k)]
    else:
        out += ['\tcleartrainerflag %s' % rematch,
                '\ttrainerbattle_single %s, %s_Text_%sRematchIntro, %s_Text_%sRematchDefeat, %s_EventScript_%sRematchWon, NO_MUSIC'
                % (rematch, P, k, P, k, P, k)]
    out += ['\trelease', '\tend', '',
            '%s_EventScript_%sRematchNo::' % (P, k), '\tmsgbox %s_Text_%sRematchNo, MSGBOX_DEFAULT' % (P, k), '\trelease', '\tend', '',
            '%s_EventScript_%sRematchWon::' % (P, k), '\tmsgbox %s_Text_%sRematchWon, MSGBOX_DEFAULT' % (P, k), '\trelease', '\tend', '']
    for key, name in (('ask', 'RematchAsk'), ('intro', 'RematchIntro'), ('defeat', 'RematchDefeat'), ('needtwo', 'RematchNeedTwo'),
                      ('no', 'RematchNo'), ('won', 'RematchWon')):
        if key in t:
            out += ['%s_Text_%s%s:' % (P, k, name), s_(t[key]), '']
    return out

for k, (m, label, kind, t) in L.items():
    p = 'data/maps/%s/scripts.inc' % m; s = strip_old(rd(p))
    hook = '\tgoto_if_ge VAR_ASHEN_STORY, 39, %s_EventScript_%sPostgame\n' % (m, k.title())
    if hook not in s:
        assert s.count(label + '::\n') == 1, (m, label)
        s = s.replace(label + '::\n', label + '::\n' + hook)
    P, K = m, k.title()
    out = [START.rstrip('\n'), '%s_EventScript_%sPostgame::' % (P, K), '\tlock', '\tfaceplayer',
           '\tmsgbox %s_Text_%sPostgame, MSGBOX_DEFAULT' % (P, K),
           '\tcall_if_set FLAG_REQUIEM_BURN, %s_EventScript_%sPostgameBurn' % (P, K),
           '\tcall_if_set FLAG_REQUIEM_SEAL, %s_EventScript_%sPostgameSeal' % (P, K),
           '\tgoto %s_EventScript_%sRematchAsk' % (P, K), '\tend', '',
           '%s_EventScript_%sPostgameBurn::' % (P, K), '\tmsgbox %s_Text_%sPostgameBurn, MSGBOX_DEFAULT' % (P, K), '\treturn', '',
           '%s_EventScript_%sPostgameSeal::' % (P, K), '\tmsgbox %s_Text_%sPostgameSeal, MSGBOX_DEFAULT' % (P, K), '\treturn', '']
    out += rematch_body(P, K, kind, t, 'TRAINER_%s_REMATCH' % k)
    for key, name in (('hello', 'Postgame'), ('burn', 'PostgameBurn'), ('seal', 'PostgameSeal')):
        out += ['%s_Text_%s%s:' % (P, K, name), s_(t[key]), '']
    out.append(END.rstrip('\n'))
    wr(p, s + '\n' + '\n'.join(out) + '\n')

# twins, Corin, Ilse: append the rematch body and send their postgame talk into it
for k, (m, kind, t) in EXTRA.items():
    p = 'data/maps/%s/scripts.inc' % m; s = rd(p)
    # strip this key's previous block
    st, en = '@ >>> postgame rematch %s\n' % k, '@ <<< postgame rematch %s\n' % k
    if st in s: s = s[:s.index(st)] + s[s.index(en) + len(en):]
    s = re.sub(r'\n{3,}', '\n\n', s)
    K = {'JUNO_AND_TAL': 'Twins', 'CORIN': 'Corin', 'ILSE': 'Ilse'}[k]
    out = [st.rstrip('\n')] + rematch_body(m, K if k != 'CORIN' else 'CORIN', kind, t, 'TRAINER_%s_REMATCH' % k) + [en.rstrip('\n')]
    if k == 'CORIN':   # rematch_body uses the literal key CORIN for the Corin labels
        out = [x.replace('_EventScript_CORIN', '_EventScript_Corin').replace('_Text_CORIN', '_Text_Corin') for x in out]
    wr(p, s.rstrip('\n') + '\n\n' + '\n'.join(out) + '\n')

edit_pairs = [
 ('data/maps/Brineworks/scripts.inc',
  "\tcall_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_PostTwinsSeal\n\trelease\n\tend\n",
  "\tcall_if_set FLAG_REQUIEM_SEAL, Brineworks_EventScript_PostTwinsSeal\n\tgoto Brineworks_EventScript_TwinsRematchAsk\n\tend\n"),
 ('data/maps/Brineworks/scripts.inc',
  "\tmsgbox Brineworks_Text_PostCorinWren, MSGBOX_DEFAULT\n\trelease\n\tend\n",
  "\tmsgbox Brineworks_Text_PostCorinWren, MSGBOX_DEFAULT\n\tgoto Brineworks_EventScript_CorinRematchAsk\n\tend\n"),
 ('data/maps/HalcyonSpire/scripts.inc',
  "HalcyonSpire_EventScript_BeachIlseHint::\n\tmsgbox HalcyonSpire_Text_BeachIlseWhere, MSGBOX_DEFAULT\n\trelease\n\tend\n",
  "HalcyonSpire_EventScript_BeachIlseHint::\n\tmsgbox HalcyonSpire_Text_BeachIlseWhere, MSGBOX_DEFAULT\n\tgoto HalcyonSpire_EventScript_IlseRematchAsk\n\tend\n"),
 ('data/maps/HalcyonSpire/scripts.inc',
  "HalcyonSpire_EventScript_BeachIlseFound::\n\tmsgbox HalcyonSpire_Text_BeachIlseFound, MSGBOX_DEFAULT\n\trelease\n\tend\n",
  "HalcyonSpire_EventScript_BeachIlseFound::\n\tmsgbox HalcyonSpire_Text_BeachIlseFound, MSGBOX_DEFAULT\n\tgoto HalcyonSpire_EventScript_IlseRematchAsk\n\tend\n"),
]
for p, a, b in edit_pairs:
    s = rd(p)
    if b not in s: edit(p, a, b)
print('ok')
