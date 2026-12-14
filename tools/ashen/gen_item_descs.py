#!/usr/bin/env python3
"""Ashen Requiem: descriptions of the vanilla items you can get in Cinderhall, in its voice (re-runnable; repo root).

Only items our maps give, sell or hide (and the rods/charms the story hands out); TMs keep their move text, our own items
(field tools, radioactive items, MON TOOLS, the journal) were written with them. Each text is three lines of at most 19
characters, the bag's description box. The game's effect wording stays accurate: numbers are the real ones.
"""
import re

D = {
    # medicine
    'POTION': "Clinic-issue spray.|Restores 20 HP to|one POKéMON.",
    'SUPER_POTION': "A stronger spray,|rationed since the|fire. Heals 60 HP.",
    'HYPER_POTION': "Hard to find in the|burn zone. Restores|120 HP.",
    'MAX_POTION': "Restores all HP of|one POKéMON. Worth|more than rent.",
    'FULL_RESTORE': "Restores all HP and|cures every status.|HALCYON stock.",
    'REVIVE': "Revives a fainted|POKéMON with half|its HP.",
    'MAX_REVIVE': "Revives a fainted|POKéMON with all|its HP.",
    'ANTIDOTE': "A bitter tonic that|cures poison. Sold|by every clinic.",
    'BURN_HEAL': "A cool salve that|heals a burn. Every|house keeps one.",
    'PARALYZE_HEAL': "A spray that cures|paralysis.",
    'AWAKENING': "A sharp smelling|salt that wakes a|sleeping POKéMON.",
    'FULL_HEAL': "Cures every status|problem of one|POKéMON.",
    'FRESH_WATER': "Bottled before the|ash. Restores 30 HP.|Clean water is rare.",
    'SACRED_ASH': "Ash from the CORE|that revives every|fainted POKéMON.",
    'ETHER': "Restores 10 PP of|one move.",
    'MAX_ETHER': "Restores all PP of|one move.",
    'ELIXIR': "Restores 10 PP of|every move of one|POKéMON.",
    'MAX_ELIXIR': "Restores all PP of|every move of one|POKéMON.",
    'RARE_CANDY': "A sugared tablet|that raises a level.|Stops at the cap.",
    'PP_UP': "Raises the most PP|of one move.",
    'PP_MAX': "Raises the PP of a|move to its maximum.",
    'HP_UP': "A HALCYON vitamin.|Raises the base HP|of one POKéMON.",
    'PROTEIN': "A HALCYON vitamin.|Raises the base|ATTACK stat.",
    'CARBOS': "A HALCYON vitamin.|Raises the base|SPEED stat.",
    'ZINC': "A HALCYON vitamin.|Raises the base|SP. DEF stat.",
    'ABILITY_CAPSULE': "Swaps a POKéMON's|ability for its|other one.",
    'ABILITY_PATCH': "Gives a POKéMON its|rare hidden ability.",
    'BOTTLE_CAP': "A shiny cap. Trade|it for one perfect|stat.",
    'GOLD_BOTTLE_CAP': "A gold cap. Trade|it for perfect|stats in every way.",
    'EXP_CHARM': "A charm Brigid's|strays carried.|More Exp. in battle.",
    # battle items
    'X_ATTACK': "Raises ATTACK in|battle. The effect|fades on switching.",
    'X_DEFENSE': "Raises DEFENSE in|battle. The effect|fades on switching.",
    'X_SPEED': "Raises SPEED in|battle. The effect|fades on switching.",
    'X_SP_DEF': "Raises SP. DEF in|battle. The effect|fades on switching.",
    'X_ACCURACY': "Raises accuracy in|battle. The effect|fades on switching.",
    'DIRE_HIT': "Raises the critical|hit ratio in battle.",
    # balls
    'POKE_BALL': "A worn BALL from|the clinic stall.|Catches POKéMON.",
    'GREAT_BALL': "A better BALL. Odds|are better than a|POKé BALL's.",
    'ULTRA_BALL': "HALCYON surplus.|Better than a|GREAT BALL.",
    'MASTER_BALL': "The best BALL there|is. It never fails|to catch.",
    'NET_BALL': "Works well on WATER|and BUG POKéMON.|Dock crews love it.",
    'NEST_BALL': "Works better the|lower the wild|POKéMON's level.",
    'DUSK_BALL': "Works well at night|and in caves, where|the ash settles.",
    'QUICK_BALL': "Works best on the|first turn of a|battle.",
    'TIMER_BALL': "Works better the|longer the battle|goes on.",
    'LUXURY_BALL': "A plush BALL from|the Spire. Makes a|POKéMON friendlier.",
    # field
    'REPEL': "Keeps weak wild|POKéMON away for|100 steps.",
    'SUPER_REPEL': "Keeps weak wild|POKéMON away for|200 steps.",
    'MAX_REPEL': "Keeps weak wild|POKéMON away for|250 steps.",
    'ESCAPE_ROPE': "A climbing rope. Use|it to get out of a|cave or building.",
    'OLD_ROD': "An old fishing rod.|Something still|bites in the ash.",
    'GOOD_ROD': "A sturdier rod from|the FLOODGATE ROAD|angler.",
    'SUPER_ROD': "The best rod, from|the Spire harbor.|Deep water bites.",
    'EXP_SHARE': "Switch it on and the|whole party shares|the Exp. from a win.",
    'TOWN_MAP': "The LANDLADY's old|map of CINDERHALL.|Where you are, now.",
    'SHINY_CHARM': "The LAST EDITION's|gift. Rare colours|turn up more often.",
    'LUCKY_EGG': "Held: the holder|gets more Exp.",
    'AMULET_COIN': "Held: doubles the|prize money from a|trainer battle.",
    'SOOTHE_BELL': "Held: a gentle bell|that makes its|holder friendlier.",
    'LINKING_CORD': "A cable from the|old rail line. Some|POKéMON evolve.",
    # held items
    'LEFTOVERS': "Held: the holder|restores a little HP|every turn.",
    'LIFE_ORB': "Held: moves hit|harder, but each|one costs some HP.",
    'CHOICE_BAND': "Held: raises ATTACK|but locks the user|into one move.",
    'CHOICE_SPECS': "Held: raises SP.ATK|but locks the user|into one move.",
    'CHOICE_SCARF': "Held: raises SPEED|but locks the user|into one move.",
    'FOCUS_SASH': "Held: at full HP,|the holder survives|a KO hit with 1 HP.",
    'ASSAULT_VEST': "Held: raises SP.DEF|but only attacking|moves can be used.",
    'EXPERT_BELT': "Held: moves that|are super effective|hit harder.",
    'WEAKNESS_POLICY': "Held: if hit super|effectively, ATK|and SP.ATK soar.",
    'ROCKY_HELMET': "Held: a foe that|makes contact is|hurt too.",
    'HEAVY_DUTY_BOOTS': "Held: the holder|ignores traps like|STEALTH ROCK.",
    'CLEAR_AMULET': "Held: foes can't|lower the holder's|stats.",
    'LOADED_DICE': "Held: moves that hit|several times hit|more often.",
    'SHELL_BELL': "Held: the holder|heals a little of|the damage it deals.",
    'BLACK_SLUDGE': "Held: heals POISON|types each turn,|hurts the rest.",
    'TOXIC_ORB': "Held: badly poisons|the holder during|battle.",
    'BOOSTER_ENERGY': "Held: powers up a|POKéMON with the|right ability.",
    'ELECTRIC_SEED': "Held: on ELECTRIC|TERRAIN, raises the|holder's DEFENSE.",
    'MAGNET': "Held: ELECTRIC|moves hit harder.|Pulled off a pylon.",
    'CELL_BATTERY': "Held: being hit by|an ELECTRIC move|raises ATTACK.",
    # evolution items (used from the bag: no trading in Cinderhall)
    'FIRE_STONE': "A stone that glows|like an ember. Some|POKéMON evolve.",
    'METAL_COAT': "Rail-steel plating.|Use it to evolve|some POKéMON.",
    'KINGS_ROCK': "A crowned rock. Use|it to evolve some|POKéMON.",
    'UPGRADE': "A HALCYON chip.|Use it to evolve|PORYGON.",
    'DUBIOUS_DISC': "A cracked HALCYON|disc. Use it to|evolve PORYGON2.",
    'DRAGON_SCALE': "A tough scale. Use|it to evolve SEADRA.",
    'PROTECTOR': "Heavy armor. Use it|to evolve RHYDON.",
    'ELECTIRIZER': "A box of charge. Use|it to evolve|ELECTABUZZ.",
    'MAGMARIZER': "A box of heat. Use|it to evolve MAGMAR.",
    'REAPER_CLOTH': "A cloth from the|catacombs. Use it|to evolve DUSCLOPS.",
    'DEEP_SEA_TOOTH': "A fang from the|deep. Use it to|evolve CLAMPERL.",
    'DEEP_SEA_SCALE': "A scale from the|deep. Use it to|evolve CLAMPERL.",
    'PRISM_SCALE': "A rainbow scale.|Use it to evolve|FEEBAS.",
    'SACHET': "A scented pouch.|Use it to evolve|SPRITZEE.",
    'WHIPPED_DREAM': "A sweet cream. Use|it to evolve|SWIRLIX.",
    # valuables
    'NUGGET': "A lump of gold. A|shop pays well for|it.",
    'BIG_NUGGET': "A big lump of gold.|Sells for a lot.",
    'PEARL': "A pearl from the|bay. Sells for a|fair price.",
    'STARDUST': "Red sand that fell|with the ash. Sells|for a little.",
    'TINY_MUSHROOM': "A small mushroom|that grows in ash.|Sells for a little.",
    'HEART_SCALE': "A pretty scale. The|black-market tutor|takes it.",
}


def body(text):
    lines = text.split('|')
    assert len(lines) <= 3 and all(len(l.replace('é', 'e')) <= 20 for l in lines), text
    from check_desc_width import width     # the shop's description window is 112 px; printed at x 3, keep a margin
    assert all(width(l) <= 104 for l in lines), (text, [width(l) for l in lines])
    return '\n'.join('            "%s%s"' % (l, '\\n' if i < len(lines) - 1 else '') for i, l in enumerate(lines))


def main():
    p = 'src/data/items.h'
    s = open(p).read()
    n = 0
    for k, t in D.items():
        m = re.search(r'\n    \[ITEM_%s\] =\n    \{\n(.*?)\n    \},' % k, s, re.S)
        assert m, k
        entry = m.group(1)
        a = entry.index('        .description =')
        nxt = re.search(r'\n(?:        \.(?!description)|    #)', entry[a + 1:])
        b = a + 1 + nxt.start() if nxt else len(entry)
        region = entry[a:b]
        opens = len(re.findall(r'^\s*#if', region, re.M)); ends = len(re.findall(r'^\s*#endif', region, re.M))
        assert opens == ends, (k, region)
        new = entry[:a] + '        .description = COMPOUND_STRING(\n%s),' % body(t) + entry[b:]
        s = s[:m.start(1)] + new + s[m.end(1):]
        n += 1
    open(p, 'w').write(s)
    print('item descriptions: %d' % n)


if __name__ == '__main__':
    main()
