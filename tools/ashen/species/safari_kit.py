"""Shared build for the Breeders' Preserve species (round of 30 Dec 2026): every graphic from the two drafts, with the
small pictures (map sprite, menu icon) shrunk from the drafts instead of drawn by hand.
    from safari_kit import build_species
    build_species(HERE, 'blossalope', shiny=lambda pal: ..., foot=FOOT, bob_rows=(0, 30))
The map sprite: south and west = the front draft (it faces left), north = the back draft, each shrunk to about 22
pixels (a block takes its commonest colour, a block on the edge of the picture its darkest, so the outline stays);
the second frame of each view bobs the top part by a pixel. Front frame 2: the top `bob_rows` dip a pixel."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinderlib import *


def shrink(grid, pal, target_h=22, max_w=30):
    """index grid -> a smaller grid about target_h pixels tall (block vote, outline kept)"""
    labs = [None] + [lab(c) for c in pal]
    x0, y0, x1, y1 = bbox(grid)
    h, w = y1 - y0 + 1, x1 - x0 + 1
    s = max(h / float(target_h), w / float(max_w))
    oh, ow = max(1, int(round(h / s))), max(1, int(round(w / s)))
    out = [[0] * ow for _ in range(oh)]
    for oy in range(oh):
        for ox in range(ow):
            ya, yb = y0 + int(oy * s), y0 + max(int(oy * s) + 1, int((oy + 1) * s))
            xa, xb = x0 + int(ox * s), x0 + max(int(ox * s) + 1, int((ox + 1) * s))
            blk = [grid[y][x] for y in range(ya, min(yb, y1 + 1)) for x in range(xa, min(xb, x1 + 1))]
            op = [v for v in blk if v]
            if len(op) * 2 < len(blk): continue
            if len(op) < len(blk):
                out[oy][ox] = min(op, key=lambda v: labs[v][0]); continue
            cnt = {}
            for v in op: cnt[v] = cnt.get(v, 0) + 1
            out[oy][ox] = max(sorted(cnt), key=lambda v: cnt[v])
    # a one-pixel outline in the darkest colour where an inked pixel touches see-through
    dark = min(range(1, len(pal) + 1), key=lambda v: labs[v][0])
    H, W = len(out), len(out[0])
    edge = []
    for y in range(H):
        for x in range(W):
            if not out[y][x]: continue
            if any(not (0 <= x + dx < W and 0 <= y + dy < H) or not out[y + dy][x + dx]
                   for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                edge.append((x, y))
    for x, y in edge:
        if labs[out[y][x]][0] > labs[dark][0] + 25: out[y][x] = dark
    return out


def bob(grid, upto):
    """the second frame of a view: everything above row `upto` rises a pixel, the legs stretch (cinderlib.step)"""
    g = [[0] * len(grid[0])] + [row[:] for row in grid]       # a spare row on top to rise into
    return step(g, legs_from=upto + 1)


def build_species(here, folder, shiny, foot, bob_rows=(0, 30), merge=None, fix=None, ow_h=22):
    f = load_rgb(os.path.join(here, 'src', 'front.png')); b = load_rgb(os.path.join(here, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15, merge=merge)
    f1, back = index(f, cmap), index(b, cmap)
    if fix: f1, back = fix(f1, back, pal)
    f2 = shifted(f1, dy=1, rows=bob_rows)
    s = shrink(f1, pal, ow_h); n = shrink(back, pal, ow_h)
    # the north view faces away: mirror the back draft if it looks right (most face up-right)
    w = s
    mid = lambda g: len(g) * 2 // 3
    frames = [s, bob(s, mid(s)), n, bob(n, mid(n)), w, bob(w, mid(w))]
    ow = [place(g, bottom=29) for g in frames]
    ic = shrink(f1, pal, 24, 28)
    k, a = best_icon(ic, pal)
    bb = fit(bob(ic, mid(ic)), pal, icon_palette(k), force={1: min(range(1, 16), key=lambda i: lab(icon_palette(k)[i])[0])})
    print('  menu icon on shared palette', k)
    d = dict(folder=folder, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=place(a, bottom=26),
             icon2=place(bb, bottom=26), icon_pal=icon_palette(k), foot=footprint(foot), ow_frames=ow)
    run(d)
    return d
