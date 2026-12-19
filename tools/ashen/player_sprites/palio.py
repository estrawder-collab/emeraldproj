from PIL import Image
def readpal(path):
    L = open(path).read().split('\n'); n = int(L[2]); return [tuple(map(int, L[3 + i].split())) for i in range(n)]
def save_indexed(grid, cmap, pal, path):
    h, w = len(grid), len(grid[0]); im = Image.new('P', (w, h)); flat = [c for rgb in pal for c in rgb]
    im.putpalette(flat)
    im.putdata([cmap[ch] for row in grid for ch in row]); im.save(path, bits=4)
    return im
def preview(path, out, k=8, bg=(150, 150, 160)):
    im = Image.open(path).convert('RGBA'); px = im.load(); p0 = Image.open(path).getpalette()[:3]
    for y in range(im.height):
        for x in range(im.width):
            if Image.open(path).getpixel((x, y)) == 0: px[x, y] = (0, 0, 0, 0)
    b = Image.new('RGBA', im.size, bg + (255,)); b.alpha_composite(im); b.resize((im.width * k, im.height * k), Image.NEAREST).save(out)
