#!/usr/bin/env python3
"""Ashen Requiem: battle animation colours (palettes only; the pictures keep their pixels). Re-runnable from git REV.

  IMPACT (the hit spark on every contact move): gold -> ember.   ORBS (beam / charge orbs): yellow ramp -> ember ramp.
  HOLLOW ORB: blue-grey -> warm ash.   GOLD STARS (the SHINY sparkle in battle): gold -> white-hot ember sparks.
  LETTER Z (sleep): mauve -> ash grey with a soot outline.   DUCK (confusion): yellow birds -> ash-grey birds, ember beaks.
Type colours (water blue, leaf green, electric yellow...) are left alone: they tell you what hit you.
"""
import colorsys, io, os, subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REV = 'c54e470b'
D = 'graphics/battle_anims/sprites/'


def hsv(c): return colorsys.rgb_to_hsv(*(x / 255 for x in c))
def rgb(h, s, v): return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def ember(c):
    """keep brightness; yellow..orange hues squeezed into orange..red (so a yellow-orange ramp stays a ramp)"""
    h, s, v = hsv(c)
    if s < 0.15: return c
    if h > 0.5: h = 0.0
    return rgb(0.01 + min(h, 0.2) / 0.2 * 0.1, min(1, s), v * (0.85 + 0.15 * min(h, 0.2) / 0.2))


def ash(c):
    h, s, v = hsv(c)
    return rgb(0.07, 0.12, v * 0.95)


JOBS = {
    'impact.png': {1: (214, 92, 36), 2: (246, 156, 64), 3: (255, 226, 168)},
    'orbs.png': ember,
    'hollow_orb.png': {2: (206, 196, 184)},
    'gold_stars.png': {6: (255, 240, 206), 7: (255, 168, 66), 8: (222, 82, 40)},
    'letter_z.png': ash,
    'duck.png': {2: (240, 232, 220), 4: (206, 198, 190), 5: (176, 166, 158), 6: (146, 136, 128), 7: (226, 104, 40),
                 8: (196, 74, 34), 9: (92, 66, 58), 10: (40, 28, 24)},
}


def main():
    for f, job in JOBS.items():
        im = Image.open(io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'show', '%s:%s' % (REV, D + f)])))
        pal = im.getpalette()[:48]
        cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
        used = set(im.get_flattened_data())
        for i in range(1, 16):
            if callable(job):
                if i in used: cols[i] = job(cols[i])
            elif i in job:
                cols[i] = job[i]
        if f == 'impact.png':      # impact's indices: find the three warm ones in order of brightness
            warm = sorted([i for i in used if i], key=lambda i: sum(Image.open(io.BytesIO(subprocess.check_output(
                ['git', '-C', ROOT, 'show', '%s:%s' % (REV, D + f)]))).getpalette()[i * 3:i * 3 + 3]))
            cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
            ramp = [(214, 92, 36), (246, 156, 64), (255, 226, 168)]
            for k, i in enumerate([i for i in warm if hsv(cols[i])[1] > 0.2 and hsv(cols[i])[0] < 0.2][-3:]):
                cols[i] = ramp[k]
        flat = [v for c in cols for v in c]
        im.putpalette(flat)
        im.save(os.path.join(ROOT, D + f))
        print(f)


if __name__ == '__main__':
    main()
