"""Build every game graphic of MOURNAVEN into graphics/pokemon/mournaven/ (re-runnable).
    python3 tools/ashen/species/mournaven/build_all.py [REPO] [--preview=sheet.png]"""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crowlib import *
from step2 import front_frames
from icon_art import icon_frames, ICONPAL, ICON_PAL_INDEX
from ow_art import frames as ow_frames, OWPAL
from PIL import Image

FOLDER = 'mournaven'
OUT = os.path.join(REPO, 'graphics', 'pokemon', FOLDER)

# shiny: an ash-white shawl, bronze beak ridge and eye, a cold teal ember
SHINY = [
    BG,
    (24, 24, 32),     # 1 outline
    (72, 72, 80),     # 2
    (104, 104, 112),  # 3
    (128, 128, 136),  # 4
    (160, 160, 160),  # 5
    (192, 192, 184),  # 6
    (224, 224, 208),  # 7
    (120, 96, 56),    # 8 bronze shade
    (184, 144, 80),   # 9 bronze
    (40, 64, 72),     # 10
    (32, 96, 104),    # 11
    (32, 136, 144),   # 12
    (64, 184, 184),   # 13
    (152, 224, 216),  # 14
    (224, 248, 240),  # 15
]
OW_SHINY = [
    BG, (24, 24, 32), (80, 80, 88), (112, 112, 120), (136, 136, 144), (168, 168, 168), (200, 200, 192), (232, 232, 216),
    (120, 96, 56), (192, 152, 88), (40, 64, 72), (32, 104, 112), (32, 144, 152), (64, 192, 192), (152, 232, 224), (224, 248, 240),
]

def back_grid():
    b = load_idx('crow_back')
    # stray pixels in the draft's outline
    for (x, y, v) in ((52, 14, 1), (11, 52, 1), (10, 56, 1), (14, 45, 1), (14, 46, 1)):
        b[y][x] = v
    return b

def footprint():
    art = """
................
................
................
....#......#....
....#......#....
.....#....#.....
.....#....#.....
......#..#......
......#..#......
.......##.......
.......##.......
.......##.......
........#.......
.......##.......
................
................
""".strip('\n').split('\n')
    art = """
................
................
.......##.......
.......##.......
...#...##...#...
...##..##..##...
....##.##.##....
.....######.....
......####......
.......##.......
.......##.......
.......##.......
......###.......
................
................
................
""".strip('\n').split('\n')
    assert len(art) == 16 and all(len(r) == 16 for r in art)
    im = Image.new('P', (16, 16)); im.putpalette([255, 255, 255, 0, 0, 0] + [0] * 6)
    im.putdata([1 if c == '#' else 0 for r in art for c in r])
    return im

def main():
    os.makedirs(OUT, exist_ok=True)
    f1, f2 = front_frames()
    save_png(f1 + f2, os.path.join(OUT, 'anim_front.png'))            # 64x128
    b = back_grid()
    save_png(b, os.path.join(OUT, 'back.png'))
    save_pal(os.path.join(OUT, 'normal.pal'), PAL)
    save_pal(os.path.join(OUT, 'shiny.pal'), SHINY)
    a, a2 = icon_frames()
    save_png(a + a2, os.path.join(OUT, 'icon.png'), ICONPAL)          # 32x64
    footprint().save(os.path.join(OUT, 'footprint.png'), bits=1)
    fr = ow_frames()
    sheet = [sum((fr[i][y] for i in range(6)), []) for y in range(32)]  # 192x32
    save_png(sheet, os.path.join(OUT, 'overworld.png'), OWPAL)
    save_pal(os.path.join(OUT, 'overworld_normal.pal'), OWPAL)
    save_pal(os.path.join(OUT, 'overworld_shiny.pal'), OW_SHINY)
    print('front bbox', bbox(f1), 'frame2', bbox(f2), 'back bbox', bbox(b))
    for n in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, n)
        if n.endswith('.png'):
            im = Image.open(p); print(n, im.size, im.mode, 'colours used', len(set(im.getdata())))
        else: print(n, os.path.getsize(p))
    # one preview sheet: normal + shiny battle art, icon, small sprite
    S = 4
    sheet_im = Image.new('RGB', (64 * S * 3 + 4 * 10, 64 * S * 2 + 3 * 10 + 80), (196, 188, 160))
    def paste(grid, pal, x, y, sc):
        im = to_img(grid, pal).convert('RGBA'); px = im.load()
        for yy in range(im.height):
            for xx in range(im.width):
                if grid[yy][xx] == 0: px[xx, yy] = (0, 0, 0, 0)
        im = im.resize((im.width * sc, im.height * sc), 0); sheet_im.paste(im, (x, y), im)
    for r, pal in enumerate((PAL, SHINY)):
        for c, g in enumerate((f1, f2, b)):
            paste(g, pal, 10 + c * (64 * S + 10), 10 + r * (64 * S + 10), S)
    y0 = 2 * (64 * S + 10) + 10
    paste(a, ICONPAL, 10, y0, 2); paste(a2, ICONPAL, 80, y0, 2)
    for i in range(6): paste(fr[i], OWPAL, 160 + i * 68, y0, 2)
    for a_ in sys.argv[1:]:
        if a_.startswith('--preview='): sheet_im.save(a_[len('--preview='):])

if __name__ == '__main__':
    main()
