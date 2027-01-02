"""Ashen Requiem: art of the eight Cinderhall mutant forms (approved by the owner, 1 Jan 2027). Re-runnable.
    python3 tools/ashen/species/cinderhall_forms/gen_art.py [--preview=sheet.png]
Drafts: src/<name>_front.png / _back.png (Retro Diffusion rd_lite 64x64; backs drawn from the fronts; Marowak's back
club hand-painted to the front's charred ember club; the untouched draft is src/marowak_back_draft.png). The drafts were
read back from 8x browser captures and snapped to each output's exact colours. Each front + back -> one 15-colour palette in
graphics/pokemon/<base>/cinderhall/ (front.png, back.png, normal.pal, shiny.pal). Backs are moved down to touch the
bottom row (they sit on the battle box). The shiny palette follows the base species' shiny (as gimmick_forms/gen.py).
The menu icon stays the base's placeholder (tools/ashen/gen_form_gfx.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *            # noqa: F401,F403
HERE = os.path.dirname(os.path.abspath(__file__))
from PIL import Image

# (draft name in src/, base folder whose shiny the shiny palette follows, output subfolder of the base)
FORMS = [('weezing', 'weezing'), ('muk', 'muk'), ('parasect', 'parasect'), ('skarmory', 'skarmory'),
         ('lanturn', 'lanturn'), ('marowak', 'marowak'), ('porygonz', 'porygon_z'), ('tangrowth', 'tangrowth')]
FORMS = [(n, b, 'cinderhall') for n, b in FORMS] + [
    # round 2 (approved 1 Jan 2027): three first stages, two Megas, four G-Max forms. Tangela's greens were pulled to
    # Tangrowth's dark moss (its untouched drafts are src/tangela_*_draft.png).
    ('grimer', 'grimer', 'cinderhall'), ('tangela', 'tangela', 'cinderhall'), ('chinchou', 'chinchou', 'cinderhall'),
    ('weezing_mega', 'weezing', 'cinderhall_mega'), ('marowak_mega', 'marowak', 'cinderhall_mega'),
    ('tangrowth_gmax', 'tangrowth', 'cinderhall_gmax'), ('parasect_gmax', 'parasect', 'cinderhall_gmax'),
    ('muk_gmax', 'muk', 'cinderhall_gmax'), ('lanturn_gmax', 'lanturn', 'cinderhall_gmax'),
    # round 3 (2 Jan 2027): the first stages of the Weezing, Parasect, Skarmory, Marowak and Porygon lines
    ('koffing', 'koffing', 'cinderhall'), ('paras', 'paras', 'cinderhall'), ('rookidee', 'rookidee', 'cinderhall'),
    ('cubone', 'cubone', 'cinderhall'), ('porygon', 'porygon', 'cinderhall'), ('porygon2', 'porygon2', 'cinderhall')]

def read_pal(p):
    v = open(p).read().split()
    return [tuple(int(x) for x in v[3 + i * 3:6 + i * 3]) for i in range(16)]

def drop(grid):
    rows = [y for y, r in enumerate(grid) if any(c is not None for c in r)]
    k = 63 - rows[-1]
    return [[None] * 64 for _ in range(k)] + grid[:64 - k] if k else grid

def prereduce(a, b, n=40):
    """the drafts came back through a screenshot (thousands of near colours): median-cut both to n first"""
    im = Image.new('RGB', (128, 64), (255, 0, 255))
    for ox, g in ((0, a), (64, b)):
        for y in range(64):
            for x in range(64):
                if g[y][x] is not None: im.putpixel((ox + x, y), g[y][x])
    q = im.quantize(n + 1, method=Image.Quantize.MEDIANCUT); pal = q.getpalette(); qp = q.load()
    def look(ox, g):
        return [[(tuple(pal[qp[ox + x, y] * 3:qp[ox + x, y] * 3 + 3]) if g[y][x] is not None else None)
                 for x in range(64)] for y in range(64)]
    return look(0, a), look(64, b)

def main():
    sheet = []
    for name, base, sub in FORMS:
        fr = load_rgb(os.path.join(HERE, 'src', name + '_front.png'))
        bk = drop(load_rgb(os.path.join(HERE, 'src', name + '_back.png')))
        if len({c for g in (fr, bk) for r in g for c in r if c}) > 64:
            fr, bk = prereduce(fr, bk)
        pal, cmap = quantize([fr, bk], 15)
        front, back = index(fr, cmap), index(bk, cmap)
        bn = read_pal(os.path.join(REPO, 'graphics', 'pokemon', base, 'normal.pal'))[1:]
        bs = read_pal(os.path.join(REPO, 'graphics', 'pokemon', base, 'shiny.pal'))[1:]
        shiny = []
        for c in pal:
            j = min(range(15), key=lambda k: d2(lab(c), lab(bn[k])))
            shiny.append(gba(tuple(max(0, min(255, c[k] + bs[j][k] - bn[j][k])) for k in range(3))))
        P, S = [BG] + pal, [BG] + shiny
        out = os.path.join(REPO, 'graphics', 'pokemon', base, sub)
        os.makedirs(out, exist_ok=True)
        save_png(front, os.path.join(out, 'front.png'), P)
        save_png(back, os.path.join(out, 'back.png'), P)
        save_pal(os.path.join(out, 'normal.pal'), P)
        save_pal(os.path.join(out, 'shiny.pal'), S)
        sheet.append((front, back, P, S))
        print(base, sub, 'ok')
    for a in sys.argv[1:]:
        if a.startswith('--preview='):
            im = Image.new('RGB', (len(sheet) * 64, 256), (70, 60, 55))
            for i, (f, b, P, S) in enumerate(sheet):
                for r, (g, pal) in enumerate(((f, P), (b, P), (f, S), (b, S))):
                    for y in range(64):
                        for x in range(64):
                            if g[y][x]: im.putpixel((i * 64 + x, r * 64 + y), pal[g[y][x]][:3])
            im.resize((im.width * 2, im.height * 2), Image.NEAREST).save(a.split('=', 1)[1])

if __name__ == '__main__':
    main()
