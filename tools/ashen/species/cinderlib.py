"""Shared helpers for the art scripts of the Cinderhall species (tools/ashen/species/<name>/art.py).

A species folder holds src/front.png and src/back.png: the 64x64 drafts with a see-through backdrop. Its art.py turns
them into every game graphic in graphics/pokemon/<name>/ (docs/ashen_requiem/cinderhall_species.md has the sizes):
front picture with a second frame, back picture, normal + shiny palettes, menu icon, footprint, map sprite.

What is automatic here: one 15-colour palette for front + back (quantize), the half-size pictures the menu icon and the
map sprite start from (half), the fit to one of the six shared icon palettes (fit). What a species' art.py adds by
hand: the second frame, pixel fixes, the icon's colour choices, the shiny colours, the footprint.
Every script takes the repo to write into as its first argument (default: the repo this file is in)."""
from PIL import Image
import os, sys, tempfile, colorsys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = next((a for a in sys.argv[1:] if not a.startswith('--')), None) or os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TMP = tempfile.gettempdir()      # previews go here unless --preview= names a file; never into the repo
BG = (152, 208, 160)             # index 0, see-through (the usual mint)

# ---------------------------------------------------------------------------------------------- colour maths
def lab(c):
    r, g, b = [x / 255.0 for x in c]
    def f(u): return ((u + 0.055) / 1.055) ** 2.4 if u > 0.04045 else u / 12.92
    r, g, b = f(r), f(g), f(b)
    X = r * 0.4124 + g * 0.3576 + b * 0.1805; Y = r * 0.2126 + g * 0.7152 + b * 0.0722; Z = r * 0.0193 + g * 0.1192 + b * 0.9505
    def h(t): return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = h(X / 0.95047), h(Y), h(Z / 1.08883)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))

def d2(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))

def gba(c):
    """snap a colour to the GBA's 5 bits per channel"""
    return tuple(min(248, int(round(v / 8.0)) * 8) for v in c)

def recolour(c, hue=None, sat=1.0, val=1.0, add=0.0, set_sat=None):
    """shift a colour in HSV: hue = new hue (0-1) or None to keep, sat / val = factors, add = added to the value,
    set_sat = a saturation to use whatever it had (for greys and whites)"""
    h, s, v = colorsys.rgb_to_hsv(*[x / 255.0 for x in c])
    if hue is not None: h = hue
    s = set_sat if set_sat is not None else s * sat
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, max(0.0, min(1.0, s)), max(0.0, min(1.0, v * val + add)))
    return gba((r * 255, g * 255, b * 255))

# ---------------------------------------------------------------------------------------------- loading + palette
def load_rgb(path):
    """PNG with a see-through backdrop -> rows of (r, g, b) or None"""
    im = Image.open(path).convert('RGBA'); px = im.load()
    return [[(px[x, y][:3] if px[x, y][3] else None) for x in range(im.width)] for y in range(im.height)]

def quantize(grids, n=15, merge=None, pins=()):
    """One palette of n colours for all the pictures in grids (rows of RGB / None).
    merge = {source colour: source colour} is applied first (stray colours of a draft); pins = source colours that
    must keep a palette entry of their own. Clusters are joined by the smallest loss (Ward), in Lab.
    Returns (palette: n colours dark -> light, snapped to GBA colours; cmap: source colour -> index 1..n)."""
    merge = merge or {}
    cnt = {}
    for g in grids:
        for row in g:
            for c in row:
                if c is not None:
                    c = merge.get(c, c); cnt[c] = cnt.get(c, 0) + 1
    cl = [{'cols': {c: k}, 'n': k, 'lab': lab(c), 'pin': c in pins} for c, k in sorted(cnt.items())]
    while len(cl) > n:
        best = None
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                a, b = cl[i], cl[j]
                if a['pin'] and b['pin']: continue
                cost = (a['n'] * b['n'] / float(a['n'] + b['n'])) * d2(a['lab'], b['lab'])
                if best is None or cost < best[0]: best = (cost, i, j)
        _, i, j = best; a, b = cl[i], cl[j]; n2 = a['n'] + b['n']
        cols = dict(a['cols']); cols.update(b['cols'])
        m = {'cols': cols, 'n': n2, 'pin': a['pin'] or b['pin'],
             'lab': tuple((x * a['n'] + y * b['n']) / float(n2) for x, y in zip(a['lab'], b['lab']))}
        cl = [c for k, c in enumerate(cl) if k not in (i, j)] + [m]
    pal = []
    for c in cl:
        tot = float(sum(c['cols'].values()))
        pal.append(gba(tuple(sum(col[k] * w for col, w in c['cols'].items()) / tot for k in range(3))))
    order = sorted(range(len(cl)), key=lambda i: (lab(pal[i])[0], pal[i]))
    cmap = {}
    for new, i in enumerate(order):
        for col in cl[i]['cols']: cmap[col] = new + 1
    for a, b in merge.items(): cmap[a] = cmap[b]
    return [pal[i] for i in order], cmap

def index(grid, cmap):
    return [[cmap[c] if c is not None else 0 for c in row] for row in grid]

# ---------------------------------------------------------------------------------------------- writing
def to_img(grid, pal):
    """pal = the 16 colours of the file (index 0 = see-through)"""
    im = Image.new('P', (len(grid[0]), len(grid)))
    flat = []
    for c in pal: flat += list(c)
    im.putpalette(flat + [0, 0, 0] * (16 - len(pal)))
    im.putdata([v for row in grid for v in row])
    return im

def save_png(grid, path, pal):
    assert max(max(r) for r in grid) < 16
    to_img(grid, pal).save(path, bits=4)     # 16-colour indexed PNG

def save_pal(path, pal):
    with open(path, 'w', newline='') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n')
        for i in range(16):
            f.write('%d %d %d\r\n' % (pal[i] if i < len(pal) else (0, 0, 0)))

def bbox(grid):
    ys = [y for y, row in enumerate(grid) if any(row)]
    xs = [x for row in grid for x, v in enumerate(row) if v]
    return min(xs), min(ys), max(xs), max(ys)

def footprint(art):
    """16 lines of 16 characters, '#' = ink -> 1-bit picture"""
    art = art.strip('\n').split('\n')
    assert len(art) == 16 and all(len(r) == 16 for r in art), [len(r) for r in art]
    im = Image.new('P', (16, 16)); im.putpalette([255, 255, 255, 0, 0, 0] + [0] * 6)
    im.putdata([1 if c == '#' else 0 for r in art for c in r])
    return im

# ---------------------------------------------------------------------------------------------- small pictures
def half(grid, pal):
    """64x64 index grid -> 32x32. pal = colours of indices 1.. (index 0 see-through).
    A 2x2 block with fewer than two inked pixels goes see-through; a block on the edge of the picture takes its
    darkest colour (that keeps a one-pixel outline); an inside block takes its commonest colour, a tie going to the
    one nearest the block's mean."""
    labs = [None] + [lab(c) for c in pal]
    H, W = len(grid) // 2, len(grid[0]) // 2
    out = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            blk = [grid[2 * y + j][2 * x + i] for j in (0, 1) for i in (0, 1)]
            op = [v for v in blk if v]
            if len(op) < 2: continue
            if len(op) < 4:
                out[y][x] = min(op, key=lambda v: labs[v][0]); continue
            cnt = {}
            for v in op: cnt[v] = cnt.get(v, 0) + 1
            top = max(cnt.values()); cands = sorted(v for v, k in cnt.items() if k == top)
            if len(cands) == 1: out[y][x] = cands[0]
            else:
                mean = [sum(labs[v][k] for v in op) / 4.0 for k in range(3)]
                out[y][x] = min(cands, key=lambda v: d2(labs[v], mean))
    return out

def icon_palette(k):
    """one of the six shared menu-icon palettes (graphics/pokemon/icon_palettes/pal<k>.pal): 16 colours"""
    lines = open(os.path.join(REPO, 'graphics', 'pokemon', 'icon_palettes', 'pal%d.pal' % k)).read().split('\n')
    return [tuple(int(v) for v in l.split()) for l in lines[3:19]]

def fit(grid, pal, target, force=None):
    """index grid in pal (colours of 1..) -> the nearest colours of a 16-colour target palette (its index 0 is
    see-through and never used). force = {index in pal: index in target} overrides the nearest match."""
    labs = [lab(c) for c in target]; force = force or {}
    m = {}
    for v in range(1, len(pal) + 1):
        m[v] = force[v] if v in force else min(range(1, 16), key=lambda i: d2(labs[i], lab(pal[v - 1])))
    return [[m[v] if v else 0 for v in row] for row in grid]

def place(grid, w=32, h=32, dx=0, bottom=None):
    """centre a small grid on a w x h canvas; bottom = the row its lowest inked row lands on (default: as it is)"""
    x0, y0, x1, y1 = bbox(grid)
    cw = x1 - x0 + 1
    ox = (w - cw) // 2 + dx - x0
    oy = (bottom - y1) if bottom is not None else 0
    out = [[0] * w for _ in range(h)]
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if v and 0 <= x + ox < w and 0 <= y + oy < h: out[y + oy][x + ox] = v
    return out

def shifted(grid, dx=0, dy=0, rows=None, cols=None):
    """a copy with the pixels inside rows / cols (inclusive ranges, default all) moved by dx, dy; the rest stays"""
    H, W = len(grid), len(grid[0])
    r0, r1 = rows if rows else (0, H - 1); c0, c1 = cols if cols else (0, W - 1)
    out = [row[:] for row in grid]
    for y in range(r0, r1 + 1):
        for x in range(c0, c1 + 1): out[y][x] = 0
    for y in range(r0, r1 + 1):
        for x in range(c0, c1 + 1):
            v = grid[y][x]
            if v and 0 <= x + dx < W and 0 <= y + dy < H: out[y + dy][x + dx] = v
    return out

def move_under(grid, mask, dx, dy, clip=None):
    """move the pixels where mask(x, y) is true by (dx, dy). They pass UNDER everything that stays (a moved pixel only
    lands on a cell that is see-through once the moved ones are lifted) and are cut to clip = (x0, y0, x1, y1)."""
    H, W = len(grid), len(grid[0])
    out = [row[:] for row in grid]
    moved = [(x, y, grid[y][x]) for y in range(H) for x in range(W) if grid[y][x] and mask(x, y)]
    for x, y, v in moved: out[y][x] = 0
    for x, y, v in moved:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < W and 0 <= ny < H): continue
        if clip and not (clip[0] <= nx <= clip[2] and clip[1] <= ny <= clip[3]): continue
        if out[ny][nx] == 0: out[ny][nx] = v
    return out

def flare(grid, colours, into=(0,), rows=None, cols=None):
    """a copy in which every pixel of a flame colour grows one pixel upwards, where the pixel above is see-through or
    one of the numbers in `into` (a second frame for anything that burns); rows / cols = inclusive ranges"""
    H, W = len(grid), len(grid[0])
    r0, r1 = rows if rows else (1, H - 1); c0, c1 = cols if cols else (0, W - 1)
    out = [row[:] for row in grid]
    for y in range(max(r0, 1), r1 + 1):
        for x in range(c0, c1 + 1):
            if grid[y][x] in colours and grid[y - 1][x] in into: out[y - 1][x] = grid[y][x]
    return out

def best_icon(grid, pal, force_dark=(1,)):
    """the shared menu-icon palette (0-5) that draws this small picture best: (k, grid in that palette).
    Indices in force_dark go to the icon palette's darkest colour (the outline)."""
    best = None
    used = sorted(set(v for row in grid for v in row if v))
    for k in range(6):
        t = icon_palette(k); labs = [lab(c) for c in t]
        dark = min(range(1, 16), key=lambda i: labs[i][0])
        err = sum(min(d2(labs[i], lab(pal[v - 1])) for i in range(1, 16)) * sum(row.count(v) for row in grid) for v in used)
        if best is None or err < best[0]: best = (err, k, fit(grid, pal, t, force={v: dark for v in force_dark}))
    return best[1], best[2]

def mirror(art):
    """hand-drawn art given as its left half and middle column -> the whole picture"""
    return '\n'.join(r + r[-2::-1] for r in art.strip('\n').split('\n'))

def parse(art):
    """hand-drawn art: one hex digit per pixel = palette number, '.' = see-through"""
    rows = art.strip('\n').split('\n'); w = max(len(r) for r in rows)
    bad = [(i, len(r)) for i, r in enumerate(rows) if len(r) != w]
    assert not bad, ('rows of another width than %d' % w, bad)
    return [[0 if c == '.' else int(c, 16) for c in r] for r in rows]

def step(art, legs_from=None, lift=None):
    """walking frame of a small sprite: everything above row legs_from moves up a pixel (the legs stretch; None = no
    stretch), and the foot in columns lift = (x0, x1) leaves the ground"""
    h, w = len(art), len(art[0])
    out = [row[:] for row in art]
    if legs_from is not None:
        out = [[0] * w for _ in range(h)]
        for y in range(1, legs_from): out[y - 1] = list(art[y])
        out[legs_from - 1] = list(art[legs_from])
        for y in range(legs_from, h): out[y] = list(art[y])
    if lift:
        a, b = lift
        for x in range(a, b + 1):
            out[h - 1][x] = 0
            if out[h - 2][x]: out[h - 2][x] = 1
    return out

def paint(grid, patch):
    """patch = [(x, y, index), ...] or {(x, y): index}"""
    items = patch.items() if isinstance(patch, dict) else [((x, y), v) for x, y, v in patch]
    for (x, y), v in items: grid[y][x] = v
    return grid

def dump(grid, x0=0, y0=0, x1=None, y1=None):
    """print a grid as hex digits ('.' = see-through), with coordinates: for working out pixel fixes"""
    x1 = len(grid[0]) - 1 if x1 is None else x1; y1 = len(grid) - 1 if y1 is None else y1
    print('    ' + ''.join('%d' % ((x // 10) % 10) for x in range(x0, x1 + 1)))
    print('    ' + ''.join('%d' % (x % 10) for x in range(x0, x1 + 1)))
    for y in range(y0, y1 + 1):
        print('%3d ' % y + ''.join('.' if not grid[y][x] else '%x' % grid[y][x] for x in range(x0, x1 + 1)))

# ---------------------------------------------------------------------------------------------- previews
def rgba(grid, pal):
    im = to_img(grid, pal).convert('RGBA'); px = im.load()
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if not v: px[x, y] = (0, 0, 0, 0)
    return im

def sheet(rows, path, scale=4, bg=(196, 188, 160), gap=8):
    """rows = [[(grid, 16-colour palette), ...], ...] -> one picture"""
    widths = [sum(len(g[0]) * scale + gap for g, _ in r) + gap for r in rows]
    heights = [max(len(g) for g, _ in r) * scale + gap for r in rows]
    out = Image.new('RGB', (max(widths), sum(heights) + gap), bg)
    y = gap
    for r, h in zip(rows, heights):
        x = gap
        for g, pal in r:
            im = rgba(g, pal); im = im.resize((im.width * scale, im.height * scale), 0)
            out.paste(im, (x, y), im); x += im.width + gap
        y += h
    out.save(path)

def preview_arg(default_name):
    for a in sys.argv[1:]:
        if a.startswith('--preview='): return a[len('--preview='):]
    return os.path.join(TMP, default_name)

def write_all(folder, pal, shiny, front1, front2, back, icon1, icon2, icon_pal, foot, ow_frames, ow_pal=None, ow_shiny=None):
    """write every file of graphics/pokemon/<folder>/ and print what was written.
    pal / shiny = 15 colours (indices 1..15); icon_pal = the 16 colours of the shared icon palette;
    ow_frames = six 32x32 grids: south, south 2, north, north 2, west, west 2 (drawn with ow_pal, default pal)."""
    out = os.path.join(REPO, 'graphics', 'pokemon', folder)
    os.makedirs(out, exist_ok=True)
    P, S = [BG] + list(pal), [BG] + list(shiny)
    OP = [BG] + list(ow_pal) if ow_pal else P
    OS = [BG] + list(ow_shiny) if ow_shiny else S
    assert len(P) == 16 and len(S) == 16 and len(OP) == 16 and len(OS) == 16
    save_png(front1 + front2, os.path.join(out, 'anim_front.png'), P)       # 64x128
    save_png(back, os.path.join(out, 'back.png'), P)
    save_pal(os.path.join(out, 'normal.pal'), P); save_pal(os.path.join(out, 'shiny.pal'), S)
    save_png(icon1 + icon2, os.path.join(out, 'icon.png'), icon_pal)        # 32x64
    foot.save(os.path.join(out, 'footprint.png'), bits=1)
    strip = [sum((ow_frames[i][y] for i in range(6)), []) for y in range(32)]   # 192x32
    save_png(strip, os.path.join(out, 'overworld.png'), OP)
    save_pal(os.path.join(out, 'overworld_normal.pal'), OP); save_pal(os.path.join(out, 'overworld_shiny.pal'), OS)
    for n in sorted(os.listdir(out)):
        p = os.path.join(out, n)
        if n.endswith('.png'):
            im = Image.open(p); print('  %-22s %s %s, %d colours used' % (n, im.size, im.mode, len(set(im.getdata()))))
    print('  front', bbox(front1), 'frame 2', bbox(front2), 'back', bbox(back))
    return P, S, OP, OS

def run(d):
    """write a species' graphics (unless --no-write) and, with --preview=FILE, one sheet of everything"""
    P, S = [BG] + list(d['pal']), [BG] + list(d['shiny'])
    OP = [BG] + list(d['ow_pal']) if d.get('ow_pal') else P
    OS = [BG] + list(d['ow_shiny']) if d.get('ow_shiny') else S
    if '--no-write' not in sys.argv:
        write_all(d['folder'], d['pal'], d['shiny'], d['front1'], d['front2'], d['back'], d['icon1'], d['icon2'],
                  d['icon_pal'], d['foot'], d['ow_frames'], d.get('ow_pal'), d.get('ow_shiny'))
    path = next((a[len('--preview='):] for a in sys.argv[1:] if a.startswith('--preview=')), None)
    if not path: return
    S4, G = 4, 8
    W = 3 * 64 * S4 + 4 * G
    H = 2 * (64 * S4 + G) + G + (32 * S4 + G) + 2 * (32 * 2 + G)
    out = Image.new('RGB', (W, H), (196, 188, 160))
    def put(g, pal, x, y, sc):
        im = rgba(g, pal); im = im.resize((im.width * sc, im.height * sc), 0); out.paste(im, (x, y), im)
    for r, pal in enumerate((P, S)):
        for c, g in enumerate((d['front1'], d['front2'], d['back'])):
            put(g, pal, G + c * (64 * S4 + G), G + r * (64 * S4 + G), S4)
    y = 2 * (64 * S4 + G) + G
    out.paste((98, 156, 131), (0, y - G // 2, W, H))            # the small pictures on a field green
    for i, g in enumerate(d['ow_frames']): put(g, OP, G + i * (32 * S4 + 2), y, S4)
    y += 32 * S4 + G
    put(d['icon1'], d['icon_pal'], G, y, 2); put(d['icon2'], d['icon_pal'], G + 70, y, 2)
    for i, g in enumerate(d['ow_frames']): put(g, OP, 160 + i * 66, y, 2)
    y += 64 + G
    for i, g in enumerate(d['ow_frames']): put(g, OS, 160 + i * 66, y, 2)
    out.save(path)

# ---------------------------------------------------------------------------------------------- later additions
def hsv(c):
    return colorsys.rgb_to_hsv(*[x / 255.0 for x in c])

def pick(pal, hue=None, sat=None, val=None):
    """the palette numbers (1..) whose colour lies inside the given HSV ranges, each (lo, hi) in 0-1;
    a hue range with lo > hi wraps round red"""
    out = []
    for i, c in enumerate(pal, 1):
        h, s, v = hsv(c)
        if hue is not None and not ((hue[0] <= h <= hue[1]) if hue[0] <= hue[1] else (h >= hue[0] or h <= hue[1])): continue
        if sat is not None and not (sat[0] <= s <= sat[1]): continue
        if val is not None and not (val[0] <= v <= val[1]): continue
        out.append(i)
    return out

def holes(grid):
    """the see-through pixels that the picture encloses (not joined to the edge of the canvas): [(x, y), ...]"""
    H, W = len(grid), len(grid[0]); seen = [[False] * W for _ in range(H)]; st = []
    for x in range(W): st += [(x, 0), (x, H - 1)]
    for y in range(H): st += [(0, y), (W - 1, y)]
    while st:
        x, y = st.pop()
        if not (0 <= x < W and 0 <= y < H) or seen[y][x] or grid[y][x]: continue
        seen[y][x] = True; st += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return [(x, y) for y in range(H) for x in range(W) if not grid[y][x] and not seen[y][x]]

def fill_holes(grid, value, box=None):
    """paint the enclosed see-through pixels inside box = (x0, y0, x1, y1) (default: everywhere) with a palette number"""
    for x, y in holes(grid):
        if box is None or (box[0] <= x <= box[2] and box[1] <= y <= box[3]): grid[y][x] = value
    return grid

def swapped(grid, m, rows=None, cols=None):
    """a copy with the palette numbers in m = {old: new} exchanged inside rows / cols (inclusive ranges, default all)"""
    H, W = len(grid), len(grid[0])
    r0, r1 = rows if rows else (0, H - 1); c0, c1 = cols if cols else (0, W - 1)
    return [[m.get(v, v) if (r0 <= y <= r1 and c0 <= x <= c1) else v for x, v in enumerate(row)] for y, row in enumerate(grid)]

def centred(art, w=None):
    """hand-drawn art whose rows are written without their side padding: every row centred on width w (default: the
    widest row). A row whose width differs from w by an odd number is refused (it could not sit in the middle)."""
    rows = [r.replace(' ', '.') for r in art.strip('\n').split('\n')]
    w = w or max(len(r) for r in rows)
    bad = [(i, len(r)) for i, r in enumerate(rows) if (w - len(r)) % 2 or len(r) > w]
    assert not bad, ('rows that cannot be centred on %d' % w, bad)
    return '\n'.join(r.center(w, '.') for r in rows)

def padded(art):
    """hand-drawn art whose rows are written without their trailing see-through pixels: every row filled out to the
    widest one"""
    rows = [r.replace(' ', '.') for r in art.strip('\n').split('\n')]
    w = max(len(r) for r in rows)
    return '\n'.join(r.ljust(w, '.') for r in rows)

def headroom(grid, n=1):
    """a copy with n empty rows added above (step() moves a sprite's upper part up a pixel and needs the room)"""
    return [[0] * len(grid[0]) for _ in range(n)] + [row[:] for row in grid]

def rise(art, legs_from, lift=None):
    """step() for art that touches its top row: everything above row legs_from moves up a pixel, the row stretches,
    and the foot in columns lift leaves the ground. The result is one row taller than the art."""
    return step(headroom(art), legs_from + 1, lift)
