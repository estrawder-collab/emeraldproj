import subprocess, numpy as np, cv2, sys
from PIL import Image
sys.path.insert(0, 'tools/ashen/player_sprites'); from palio import readpal, save_indexed
pal = readpal('graphics/trainers/palettes/brendan.pal')
K = 8; S = 64 * K
COL = {'skin': 2, 'skinD': 3, 'hair': 4, 'coat': 6, 'coatD': 7, 'out': 8, 'scarf': 9, 'scarfD': 5, 'ember': 10, 'emberD': 11}
def svg(arm):
    # arm: (elbow, hand) for the throwing arm (viewer's right)
    (ex, ey), (hx, hy) = arm
    parts = [
      ('body', 'coat', '<path d="M96 512 L104 380 Q112 330 170 318 L330 318 Q392 330 404 384 L412 512 Z"/>'),
      ('armL', 'coat', '<path d="M118 360 Q86 420 84 512 L140 512 Q140 440 156 392 Z"/>'),
      ('strap', 'ember', '<path d="M150 330 L180 322 L380 512 L336 512 Z"/>'),
      ('scarftail', 'scarf', '<path d="M196 334 Q178 380 186 440 L214 436 Q208 384 224 340 Z"/>'),
      ('scarf', 'scarf', '<path d="M168 300 Q250 276 334 300 Q344 330 330 344 Q250 362 172 344 Q158 330 168 300 Z"/>'),
      ('neck', 'skinD', '<rect x="214" y="268" width="72" height="44"/>'),
      ('head', 'hair', '<path d="M150 196 Q146 110 216 96 Q232 70 256 88 Q282 68 296 94 Q356 110 352 196 Q352 262 302 290 Q250 304 200 290 Q150 262 150 196 Z"/>'),
      ('ears', 'skin', '<ellipse cx="150" cy="214" rx="14" ry="22"/><ellipse cx="352" cy="214" rx="14" ry="22"/>'),
      ('band', 'out', '<path d="M146 178 Q250 160 356 178 L356 198 Q250 180 146 198 Z"/>'),
      ('armR', 'coat', '<path d="M%d %d L%d %d L%d %d" fill="none" stroke="#000" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/>' % (372, 372, ex, ey, hx, hy)),
      ('cuff', 'ember', '<circle cx="%d" cy="%d" r="34"/>' % (hx + (ex - hx) * 0.18, hy + (ey - hy) * 0.18)),
      ('hand', 'skin', '<circle cx="%d" cy="%d" r="30"/>' % (hx, hy)),
    ]
    return parts
def raster(parts):
    idx = np.zeros((S, S), np.uint8); shade_key = {}
    for pid, col, body in parts:
        open('_b.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 512 512"><g fill="#000">%s</g></svg>' % (S, S, body))
        subprocess.run(['rsvg-convert', '_b.svg', '-o', '_b.png'], check=True)
        a = np.asarray(Image.open('_b.png').convert('RGBA'))[..., 3].astype(np.float32) / 255
        m = a > 0.5
        # cel light from the upper right: the left/lower side of each part takes the darker tone
        h = cv2.GaussianBlur(a, (0, 0), 18); gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=5)
        dark = (gx * 0.8 - gy * 0.6) > 0.02 * np.abs(gx).max()
        base = COL[col]; dk = {6: 7, 9: 5, 2: 3, 4: 4, 10: 11}.get(base, base)
        layer = np.where(dark, dk, base).astype(np.uint8)
        idx[m] = layer[m]
    # downsample: majority slot per 8x8 block, transparent if mostly empty
    g = np.zeros((64, 64), np.uint8)
    for y in range(64):
        for x in range(64):
            blk = idx[y*K:(y+1)*K, x*K:(x+1)*K].ravel()
            if (blk > 0).mean() < 0.5: continue
            v = blk[blk > 0]; g[y, x] = np.bincount(v).argmax()
    m = g > 0; p = np.pad(m, 1); nb = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    g[nb & ~m] = 8
    # outline only where it doesn't fall off the bottom edge
    return g
FR = [((420, 330), (432, 452)),    # 0: standing, arm down at side
      ((452, 236), (420, 150)),    # 1: wind-up, arm cocked back
      ((410, 210), (360, 120)),    # 2: release, arm swung forward
      ((400, 300), (330, 380))]    # 3: follow-through
frames = [raster(svg(a)) for a in FR]
sheet = np.vstack(frames)
chars = '0123456789abcdef'
grid = [''.join(chars[v] for v in row) for row in sheet]
M = {c: i for i, c in enumerate(chars)}
save_indexed(grid, M, pal, 'tools/ashen/player_sprites/back_pic.png')
im = Image.open('tools/ashen/player_sprites/back_pic.png').convert('RGBA'); px = im.load(); src = Image.open('tools/ashen/player_sprites/back_pic.png')
for y in range(256):
    for x in range(64):
        if src.getpixel((x, y)) == 0: px[x, y] = (0, 0, 0, 0)
strip = Image.new('RGBA', (256 + 30, 64), (150, 150, 160, 255))
for i in range(4): strip.alpha_composite(im.crop((0, i * 64, 64, i * 64 + 64)), (i * 74, 0))
strip.resize((strip.width * 4, 256), Image.NEAREST).save('tools/ashen/player_sprites/back_check.png')
