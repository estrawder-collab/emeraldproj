import sys, os
from PIL import Image
R='/home/claude/emeraldproj'
def jasc(p):
    L=open(p).read().split('\n')[3:]
    return [tuple(int(v) for v in l.split()) for l in L if l.strip()]
def sprite(png, pal, crop=None):
    im=Image.open(png); pal=jasc(pal)
    out=Image.new('RGBA',im.size,(0,0,0,0))
    px=im.load(); o=out.load()
    for y in range(im.height):
        for x in range(im.width):
            v=px[x,y]
            if v: o[x,y]=pal[v]+(255,)
    if crop: out=out.crop(crop)
    return out
def boy(alt=False): return sprite(f'{R}/graphics/trainers/front_pics/brendan{"_alt" if alt else ""}.png', f'{R}/graphics/trainers/palettes/brendan.pal')
def girl(alt=False): return sprite(f'{R}/graphics/trainers/front_pics/may{"_alt" if alt else ""}.png', f'{R}/graphics/trainers/palettes/may.pal')
def mon(name, frame=0): return sprite(f'{R}/graphics/pokemon/{name}/anim_front.png', f'{R}/graphics/pokemon/{name}/normal.pal',(0,64*frame,64,64*frame+64))
if __name__=='__main__':
    names=['lamentalon','charbrock','stubblaze','pyrigami','vitriarch','treadnought','chalkula','mournaven']
    ims=[boy(),girl()]+[mon(n) for n in names]
    sheet=Image.new('RGBA',(64*len(ims)*3,64*3),(40,30,28,255))
    for i,s in enumerate(ims): sheet.paste(s.resize((192,192),Image.NEAREST),(i*192,0),s.resize((192,192),Image.NEAREST))
    sheet.save('sheet.png')
