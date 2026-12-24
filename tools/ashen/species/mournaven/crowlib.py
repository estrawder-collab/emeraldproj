"""MOURNAVEN, the mourning crow: shared palette + helpers for the art scripts in this folder.
The two source pictures in src/ are the 64x64 drafts (front, back) the game art is built from.
Every script takes the repo to write into as its first argument (default: the repo this file is in)."""
from PIL import Image
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
REPO = next((a for a in sys.argv[1:] if not a.startswith('--')), None) or os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TMP = tempfile.gettempdir()      # previews (when a script is run by itself) go here, never into the repo

BG = (152, 208, 160)          # index 0, transparent (the usual mint)
# index -> colour (all multiples of 8 = exact GBA colours)
PAL = [
    BG,
    (8, 8, 16),       # 1 outline / deepest folds
    (16, 24, 40),     # 2 slate, darkest
    (32, 40, 56),     # 3
    (40, 48, 64),     # 4
    (56, 64, 80),     # 5
    (72, 88, 104),    # 6
    (104, 120, 128),  # 7 slate, lightest
    (152, 160, 152),  # 8 bone shade
    (208, 200, 168),  # 9 bone (beak mask, eye)
    (64, 48, 56),     # 10 ember shadow (mauve)
    (128, 72, 56),    # 11 ember glow, dim
    (168, 72, 40),    # 12 ember, deep
    (208, 96, 56),    # 13 ember
    (232, 152, 104),  # 14 ember, hot
    (248, 216, 152),  # 15 ember core (second frame only)
]
# source colour -> palette index (front + back drafts)
MAP = {
    (0, 0, 0): 1, (0, 0, 1): 1, (0, 1, 2): 1, (0, 1, 3): 1, (2, 3, 5): 1,
    (7, 10, 19): 1, (8, 13, 23): 1,
    (17, 22, 36): 2, (21, 28, 44): 2,
    (26, 33, 50): 3, (33, 42, 60): 3,
    (39, 50, 67): 4, (44, 52, 65): 4,
    (54, 65, 80): 5, (60, 72, 86): 5,
    (75, 87, 99): 6, (83, 95, 107): 6,
    (104, 115, 121): 7, (113, 123, 129): 7,
    (155, 159, 152): 8,
    (210, 198, 170): 9,
    (65, 49, 60): 10,
    (131, 75, 58): 11,
    (165, 74, 40): 12, (133, 42, 36): 12,
    (209, 93, 53): 13, (226, 102, 52): 13,
    (235, 152, 106): 14,
}

def load_idx(name):
    """exact/<name>.png (RGBA) -> 64x64 list of rows of palette indices."""
    im = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA')
    px = im.load()
    g = [[0] * im.width for _ in range(im.height)]
    for y in range(im.height):
        for x in range(im.width):
            r, gg, b, a = px[x, y]
            g[y][x] = MAP[(r, gg, b)] if a else 0
    return g

def to_img(grid, pal=PAL):
    h, w = len(grid), len(grid[0])
    im = Image.new('P', (w, h))
    flat = []
    for c in pal:
        flat += list(c)
    flat += [0, 0, 0] * (16 - len(pal))
    im.putpalette(flat)
    im.putdata([v for row in grid for v in row])
    return im

def save_png(grid, path, pal=PAL):
    im = to_img(grid, pal)
    im.save(path, bits=4)     # 16-colour indexed PNG

def save_pal(path, pal=PAL):
    with open(path, 'w', newline='') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n')
        for i in range(16):
            c = pal[i] if i < len(pal) else (0, 0, 0)
            f.write('%d %d %d\r\n' % c)

def bbox(grid):
    ys = [y for y, row in enumerate(grid) if any(row)]
    xs = [x for row in grid for x, v in enumerate(row) if v]
    return min(xs), min(ys), max(xs), max(ys)

def preview(grids, path, scale=6, bg=(196, 188, 160), pal=PAL, gap=8):
    """grids: list of index grids (any sizes) -> one row of enlarged pictures."""
    W = sum(len(g[0]) * scale + gap for g in grids) + gap
    H = max(len(g) for g in grids) * scale + 2 * gap
    out = Image.new('RGB', (W, H), bg)
    x = gap
    for g in grids:
        im = to_img(g, pal).convert('RGBA')
        px = im.load()
        for yy in range(im.height):
            for xx in range(im.width):
                if g[yy][xx] == 0:
                    px[xx, yy] = (0, 0, 0, 0)
        big = im.resize((im.width * scale, im.height * scale), 0)
        out.paste(big, (x, gap), big)
        x += im.width * scale + gap
    out.save(path)
