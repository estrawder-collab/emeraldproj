#!/usr/bin/env python3
"""gen_badges.py: Ashen Requiem's ten badges as 16x16 pixel art on one shared 16-colour palette.

Writes graphics/trainer_card/badges.png (160x16, badge i at x = 16*i): the trainer card shows all ten from it, and the
badge popup in each gym (src/ashen_badge_popup.c) uses the same picture. Run from the repo root.
    python3 tools/ashen/gen_badges.py [--preview out.png]
"""
import sys
from PIL import Image

PAL = {
    '.': (0, 0, 0),        # 0 transparent (the card's badge row shows through)
    'k': (32, 32, 48),     # 1 outline
    'w': (248, 248, 248),  # 2 white
    'l': (200, 200, 216),  # 3 light grey
    'g': (144, 144, 160),  # 4 mid grey
    'd': (88, 88, 104),    # 5 dark grey
    'b': (120, 192, 248),  # 6 light blue
    'B': (40, 96, 208),    # 7 deep blue
    'e': (104, 200, 88),   # 8 green
    'E': (32, 120, 56),    # 9 dark green
    'o': (248, 152, 48),   # 10 orange
    'r': (208, 56, 40),    # 11 red
    'y': (248, 224, 80),   # 12 yellow
    'p': (192, 144, 240),  # 13 lilac
    'P': (104, 64, 160),   # 14 violet
    'n': (248, 160, 200),  # 15 pink
}

BADGES = {
    # 1 TIDE (Dex Harrow, Water): a breaking wave
    'TIDE': '''
................
......kkkkk.....
....kkbbbbbkk...
...kbbwwwwbbBk..
..kbbwkkkkwbBk..
..kbwk....kbBk..
.kbbwk...kbbBk..
.kbbbwkkkbbBk...
.kbbbbbbbbBk....
kbwbbbbbBBBkkk..
kbwwbbbbBBBBBBk.
kBbwwbbbbBBBBBBk
kBBbwwwbbbbbwwBk
.kBBBbbwwwwwbBk.
..kkkkkkkkkkkk..
................''',
    # 2 RIVET (Nadia, Steel): a domed rivet in a steel plate
    'RIVET': '''
................
..kkkkkkkkkkkk..
.kllllllllllggk.
.klkkllllllkkgk.
.klkdlkkkkldkgk.
.kll.kgwwlgk.gk.
.kllkgwwllggkgk.
.kllkgwllgggkgk.
.kllkglllggdkgk.
.kllkgggggddkgk.
.kll.kggddddk.gk
.klkdlkkkkldkgk.
.klkkllllllkkgk.
.kgggggggggggdk.
..kkkkkkkkkkkk..
................''',
    # 3 THORN (Fern, Grass): a thorned vine curled into a ring
    'THORN': '''
................
......k..k......
....kkEkkEkk....
...kEeeEEeeEk...
..kEe.kkkk.eEk..
.kkEkk....kkEkk.
..kEk......kEk..
.kEek......keEk.
.kEek......keEk.
..kEk......kEk..
.kkEkk....kkEkk.
..kEe.kkkk.eEk..
...kEeeEEeeEk...
....kkEkkEkk....
......k..k......
................''',
    # 4 FORGE (Bram, Fire): an anvil under a flame
    'FORGE': '''
.......k........
......kok.......
.....koyok......
....kooyyok.....
....koyyyrk.....
.....kroork.....
..kkkkkkkkkkkk..
.kllllllllllggk.
.kwwllllllllgdk.
..kkgllllllgkk..
....kgggggdk....
....kgggggdk....
...kgggggggdk...
..kddddddddddk..
..kkkkkkkkkkkk..
................''',
    # 5 VEIL (Vesper, Psychic): a hooded veil with one open eye
    'VEIL': '''
................
......kkkk......
....kkppppkk....
...kppppppppk...
..kpppPPPPpppk..
..kppPkkkkPppk..
.kppPkwwwwkPppk.
.kppPkwPPwkPppk.
.kppPkwPPwkPppk.
.kppPkkwwkkPppk.
.kpppPkkkkPpppk.
.kppppPPPPppppk.
.kpPppppppppPpk.
.kPkpPpkkpPpkPk.
..k.kkk..kkk.k..
................''',
    # 6 CURRENT (the twins, Electric): a bolt across a ring of current
    'CURRENT': '''
................
.....kkkkkk.....
...kkBB..kkBk...
..kBk...kyk.Bk..
..kB...kyyk..Bk.
.kB...kyyk...Bk.
.kB..kyyyk...Bk.
.kB.kyyyyyyk.Bk.
.kB.kkkyyyyk.Bk.
.kB...kyyyk..Bk.
.kB..kyyk...kBk.
..kBkyyk...kBk..
..kBkyk..kkBk...
...kkk.kkBBk....
.....kkkkkk.....
................''',
    # 7 VIGIL (Osric, Ghost): a candle burning in the dark
    'VIGIL': '''
.......k........
......kyk.......
.....kyoyk......
.....kowok......
.....kyoyk......
......kyk.......
....kkkdkkk.....
....kwllllk.....
....kwllldk.....
....kwllldk.....
....kwllldk.....
....kwllldk.....
..kkPPPPPPPkk...
.kPPpppppppPPk..
..kkkkkkkkkkk...
................''',
    # 8 GALE (Skye, Flying): a swept wing of feathers
    'GALE': '''
................
..........kkk...
........kkwwbk..
......kkwwbbbk..
.....kwwbbbbk...
....kwbbbbkk....
...kwbbbkkbk....
..kwbbkkbbbk....
..kbbkbbbbk.....
.kbbkbbbkkbk....
.kbkbbbkbbbk....
.kbkbbkbbbk.....
.kbkbkbbkk......
..kkbkkk........
...kk...........
................''',
    # 9 BLOOM (Mara, Fairy): a five-petal blossom
    'BLOOM': '''
................
......kkkk......
.....knwwnk.....
..kk.knnnnk.kk..
.knnkknnnnkknnk.
.knwnnkkkknnwnk.
.knnnkyyyyknnnk.
..kknkyowykkkk..
..kknkyyoyknkk..
.knnnkyyyyknnnk.
.knwnnkkkknnwnk.
.knnkknnnnkknnk.
..kk.knnnnk.kk..
.....knwwnk.....
......kkkk......
................''',
    # 10 ASH (Ilse, the Core): a cinder still glowing through its cracks
    'ASH': '''
................
......kkkk......
....kkddddkk....
...kdgggdddok...
..kdgllgddorddk.
..kdglgdddroddk.
.kddggddddoddddk
.kdddddroodddddk
.kddddorddrodddk
.kdooroddddrdgdk
.kddddrdddddgldk
..kddddoddddgdk.
..kdddddrdddddk.
...kkdddoddkkk..
.....kkkkkk.....
................''',
}


def build():
    names = list(BADGES)
    keys = list(PAL)
    img = Image.new('P', (16 * len(names), 16))
    flat = []
    for k in keys:
        flat += PAL[k]
    img.putpalette(flat + [0] * (768 - len(flat)))
    for i, n in enumerate(names):
        rows = [r for r in BADGES[n].strip('\n').split('\n')]
        assert len(rows) == 16, (n, len(rows))
        for y, r in enumerate(rows):
            r = r[:16].ljust(16, '.')
            for x, c in enumerate(r):
                img.putpixel((16 * i + x, y), keys.index(c))
    return img


if __name__ == '__main__':
    img = build()
    if '--preview' in sys.argv:
        out = sys.argv[sys.argv.index('--preview') + 1]
        bg = Image.new('RGB', img.size, (200, 232, 184))
        rgb = img.convert('RGBA')
        a = Image.new('L', img.size, 0)
        a.putdata([0 if p == 0 else 255 for p in img.get_flattened_data()])
        bg.paste(rgb, (0, 0), a)
        bg.resize((img.width * 8, img.height * 8), Image.NEAREST).save(out)
    else:
        img.save('graphics/trainer_card/badges.png')
        print('wrote graphics/trainer_card/badges.png', img.size)
        # the in-gym popup: each badge doubled to 32x32, stacked so every badge is 16 tiles in sprite order
        import os
        os.makedirs('graphics/ashen_badges', exist_ok=True)
        n = img.width // 16
        big = Image.new('P', (32, 32 * n))
        big.putpalette(img.getpalette())
        for i in range(n):
            big.paste(img.crop((16 * i, 0, 16 * i + 16, 16)).resize((32, 32), Image.NEAREST), (0, 32 * i))
        big.save('graphics/ashen_badges/badges_big.png')
        print('wrote graphics/ashen_badges/badges_big.png', big.size)
