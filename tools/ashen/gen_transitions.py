#!/usr/bin/env python3
"""Ashen Requiem: battle transitions without Poke Balls (re-runnable).

- pokeball.png (the ball that rolls across the screen in the POKEBALLS_TRAIL wipe) -> a glowing CINDER.
- big_pokeball.png + big_pokeball_map.bin (the BIG_POKEBALL weave) -> one big cinder over the screen.
- team_magma (+ .bin) -> the COVENANT SIGIL (a flame inside a broken ring) over ash shards, team_aqua -> HALCYON's mark
  (a sun over three waves in a teal ring). GetTrainerBattleTransition (battle_setup.c) shows the sigil for the
  Magma/Aqua classes and SISTER (CHANNELER_FRLG), the mark for HALCYON (TEAM_ROCKET_FRLG). evil_team.pal: pink -> ember,
  6-8 -> teal.
Each picture is drawn full size, then cut into 8x8 tiles (duplicates and flipped duplicates shared, tile 0 blank).
`--preview DIR` writes the full-size pictures only.
"""
import math, random, struct, sys
from PIL import Image, ImageDraw

T = 'graphics/battle_transitions/'


def jasc(path):
    l = open(path).read().replace('\r', '').split('\n')
    return [tuple(int(v) for v in l[3 + i].split()) for i in range(int(l[2]))]


def write_jasc(path, cols):
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def tile_of(im, tx, ty):
    return tuple(im.getpixel((tx * 8 + x, ty * 8 + y)) for y in range(8) for x in range(8))


def flips(t):
    rows = [t[i * 8:i * 8 + 8] for i in range(8)]
    h = tuple(p for r in rows for p in r[::-1])
    v = tuple(p for r in rows[::-1] for p in r)
    hv = tuple(p for r in rows[::-1] for p in r[::-1])
    return [(t, 0), (h, 1), (v, 2), (hv, 3)]


def cut(im, w, h, palbits):
    """im: P image w*8 x h*8 -> (tiles, map entries)"""
    tiles = [tuple([0] * 64)]
    seen = {tiles[0]: (0, 0)}
    entries = []
    for ty in range(h):
        for tx in range(w):
            t = tile_of(im, tx, ty)
            if t not in seen:
                seen_f = None
                for ft, f in flips(t):
                    if ft in seen: seen_f = (seen[ft][0], f ^ seen[ft][1]); break
                if seen_f is None:
                    tiles.append(t); seen[t] = (len(tiles) - 1, 0); seen_f = seen[t]
                seen[t] = seen_f
            i, f = seen[t]
            entries.append(i | f << 10 | palbits << 12)
    return tiles, entries


def tilesheet(tiles, pal, per_row=16):
    rows = (len(tiles) + per_row - 1) // per_row
    im = Image.new('P', (per_row * 8, rows * 8), 0)
    flat = []
    for c in pal: flat += list(c)
    im.putpalette(flat + [0] * (768 - len(flat)))
    for k, t in enumerate(tiles):
        ox, oy = (k % per_row) * 8, (k // per_row) * 8
        for j, p in enumerate(t): im.putpixel((ox + j % 8, oy + j // 8), p)
    return im


def cinder(size, r, cx, cy, seed, cracks=7, glow=None):
    """Indices from field_effects/palettes/pokeball.pal: 15 black, 10 grey, 9 dark red, 1 red, 14/13/12/11 ochre to
    pale gold, 4 white."""
    rnd = random.Random(seed)
    im = Image.new('P', size, 0)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=15)
    crust = max(2, r // 7)
    # ash crust: grey band with black pits
    for a in range(0, 360 * 4):
        t = math.radians(a / 4)
        for k in range(crust):
            rr = r - 1 - k
            x, y = cx + rr * math.cos(t), cy + rr * math.sin(t)
            if rnd.random() < 0.75 - 0.08 * k: im.putpixel((int(round(x)), int(round(y))), 10)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=15, width=max(1, r // 30))
    # cracks: jagged lines from near the centre to the crust, red with a dark-red rim, ochre at the hot centre
    for c in range(cracks):
        ang = 2 * math.pi * c / cracks + rnd.uniform(-0.3, 0.3)
        pts = [(cx, cy)]
        rr = 0.0
        while rr < r - crust - r / 9 - 2:
            rr += r / 9
            ang += rnd.uniform(-0.45, 0.45)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
            if rnd.random() < 0.3 and rr > r * 0.3:  # a branch
                b = ang + rnd.choice((-1, 1)) * rnd.uniform(0.5, 0.9)
                q = pts[-1]
                e = (q[0] + r / 5 * math.cos(b), q[1] + r / 5 * math.sin(b))
                if math.hypot(e[0] - cx, e[1] - cy) < r - crust - 2: d.line([q, e], fill=9, width=max(1, r // 30))
        w = max(1, r // 24)
        d.line(pts, fill=9, width=w + (2 if r > 30 else 0))
        d.line(pts, fill=1, width=w)
    g = glow or r // 6
    for rad, col in ((g + 3, 14), (g, 13), (g * 2 // 3, 12), (g // 3, 11)):
        d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=col)
    return im


def sigil(swap, seed):
    """256x256 picture for a 32x32 tilemap; screen = top-left 240x160. evil_team.pal: 0 clear, 1 black, 2 dim grey,
    3 grey, 4 pale grey, 5 dark grey, 13 deep ember, 14 ember, 15 white."""
    rnd = random.Random(seed)
    im = Image.new('P', (256, 256), 0)
    d = ImageDraw.Draw(im)
    cx, cy = 120, 80
    # ash shards: slanted quads in greys, thicker away from the sigil
    for k in range(26):
        x = rnd.randrange(-20, 250); y = rnd.randrange(-10, 170)
        if (x - cx) ** 2 + (y - cy) ** 2 < 70 ** 2: continue
        l = rnd.randrange(24, 60); w = rnd.randrange(6, 14)
        a = math.radians(rnd.choice((-35, -30, 150, 145)) + rnd.uniform(-6, 6))
        dx, dy = l * math.cos(a), l * math.sin(a)
        nx, ny = -w * math.sin(a), w * math.cos(a)
        col = rnd.choice((5, 2, 2, 3))
        d.polygon([(x, y), (x + dx, y + dy), (x + dx + nx, y + dy + ny), (x + nx, y + ny)], fill=col)
    ring, flame, core = (14, 3, 15) if not swap else (3, 14, 15)
    edge = 13 if not swap else 5
    # broken ring
    d.ellipse((cx - 66, cy - 66, cx + 66, cy + 66), fill=1)
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=edge)
    d.ellipse((cx - 59, cy - 59, cx + 59, cy + 59), fill=ring)
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=edge)
    d.ellipse((cx - 47, cy - 47, cx + 47, cy + 47), fill=1)
    for g0, g1 in ((-100, -80), (35, 50), (195, 208)):  # the breaks
        pts = [(cx, cy)] + [(cx + 70 * math.cos(math.radians(a)), cy + 70 * math.sin(math.radians(a)))
                            for a in range(g0, g1 + 1, 3)]
        d.polygon(pts, fill=0)
    d.ellipse((cx - 47, cy - 47, cx + 47, cy + 47), fill=1)
    # flame: three tongues
    def tongue(bx, by, h, w, lean, col):
        pts = []
        for i in range(0, 181, 10):
            t = math.radians(i)
            pts.append((bx + w * math.cos(t), by + w * 0.6 * math.sin(t)))
        top = (bx + lean, by - h)
        pts = [(bx - w, by), (bx - w * 0.8, by - h * 0.35), (bx + lean * 0.4 - w * 0.3, by - h * 0.75), top,
               (bx + lean * 0.5 + w * 0.35, by - h * 0.65), (bx + w * 0.9, by - h * 0.3), (bx + w, by)] + pts[::-1][1:]
        d.polygon(pts, fill=col)
    tongue(cx, cy + 32, 76, 26, 4, edge)
    tongue(cx, cy + 30, 70, 22, 4, flame)
    tongue(cx - 13, cy + 28, 38, 9, -10, edge); tongue(cx - 13, cy + 26, 34, 7, -10, flame)
    tongue(cx + 14, cy + 28, 44, 9, 12, edge); tongue(cx + 14, cy + 26, 40, 7, 12, flame)
    tongue(cx + 1, cy + 30, 34, 11, 2, core)
    d.ellipse((cx - 5, cy + 18, cx + 7, cy + 30), fill=core)
    return im


def halcyon(seed):
    """HALCYON's mark for the corporation's battles: a pale sun rising over three teal waves inside a teal ring
    (halcyon days: the calm sea). evil_team.pal 6/7/8 = teal light/mid/dark."""
    rnd = random.Random(seed)
    im = Image.new('P', (256, 256), 0)
    d = ImageDraw.Draw(im)
    cx, cy = 120, 80
    for k in range(22):  # thin grey grid lines, like an office window wall
        x = rnd.randrange(0, 240); y = rnd.randrange(0, 160)
        if (x - cx) ** 2 + (y - cy) ** 2 < 72 ** 2: continue
        if rnd.random() < 0.5: d.rectangle((x, y, x + rnd.randrange(30, 70), y + 2), fill=rnd.choice((5, 2)))
        else: d.rectangle((x, y, x + 2, y + rnd.randrange(20, 50)), fill=rnd.choice((5, 2)))
    d.ellipse((cx - 66, cy - 66, cx + 66, cy + 66), fill=1)
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=8)
    d.ellipse((cx - 58, cy - 58, cx + 58, cy + 58), fill=7)
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=8)
    d.ellipse((cx - 47, cy - 47, cx + 47, cy + 47), fill=1)
    d.pieslice((cx - 30, cy - 22, cx + 30, cy + 38), 180, 360, fill=15)     # the sun
    d.pieslice((cx - 24, cy - 16, cx + 24, cy + 32), 180, 360, fill=4)
    for k, yy in enumerate((cy + 10, cy + 20, cy + 30)):                  # the waves
        half = int(math.sqrt(max(0, 47 ** 2 - (yy - cy) ** 2))) - 4
        pts = [(x, yy + 3 * math.sin((x - cx) / 7 + k)) for x in range(cx - half, cx + half + 1)]
        d.line(pts, fill=6 if k == 0 else 7, width=4)
    return im


def main(preview=None):
    fpal = jasc('graphics/field_effects/palettes/pokeball.pal')
    epal = jasc(T + 'evil_team.pal')
    epal[13], epal[14] = (150, 40, 22), (236, 112, 42)
    epal[6], epal[7], epal[8] = (120, 214, 204), (40, 150, 146), (18, 84, 84)
    small = cinder((32, 32), 14, 15.5, 15.5, 7, cracks=5, glow=2)
    big = cinder((240, 160), 74, 120, 80, 11, cracks=8)
    mag, aqu = sigil(False, 3), halcyon(5)
    if preview:
        for n, im, pal in (('small', small, fpal), ('big', big, fpal), ('magma', mag, epal), ('aqua', aqu, epal)):
            flat = []
            for c in pal: flat += list(c)
            im.putpalette(flat + [0] * (768 - len(flat)))
            im.convert('RGB').resize((im.width * 2, im.height * 2), Image.NEAREST).save('%s/%s.png' % (preview, n))
        return
    flat = []
    for c in fpal: flat += list(c)
    small.putpalette(flat + [0] * (768 - len(flat)))
    small.save(T + 'pokeball.png')
    tiles, ent = cut(big, 30, 20, 0)
    assert len(tiles) < 400, len(tiles)
    tilesheet(tiles, fpal).save(T + 'big_pokeball.png')
    open(T + 'big_pokeball_map.bin', 'wb').write(struct.pack('<600H', *ent))
    write_jasc(T + 'evil_team.pal', epal)
    for name, im in (('team_magma', mag), ('team_aqua', aqu)):
        tiles, ent = cut(im, 32, 32, 15)
        assert len(tiles) < 400, len(tiles)
        tilesheet(tiles, epal).save(T + name + '.png')
        open(T + name + '.bin', 'wb').write(struct.pack('<1024H', *ent))
        print(name, len(tiles), 'tiles')
    print('transitions written')


if __name__ == '__main__':
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--preview' else None)
