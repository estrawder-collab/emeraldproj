# Ashen Requiem: front box art (1440x1680) from the title background, the protagonists and three Cinderhall originals.
# Run from any folder: writes AshenRequiem-BoxArt.png and AshenRequiem-BoxArt-art.png (no text) there.
import sys, os, random, math
sys.path.insert(0,'/home/claude/emeraldproj/tools/ashen')
cwd=os.getcwd(); os.chdir('/home/claude/emeraldproj')
import gen_title as gt
os.chdir(cwd)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from box_art_assets import boy, girl, mon
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
SERIF_R='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
W,H=1440,1680
S=7
bg=gt.background(); bg.putpalette([v for c in gt.P14 for v in c]); bg=bg.convert('RGB')
big=bg.resize((240*S,160*S),Image.NEAREST)
cx=240
canvas=Image.new('RGB',(W,H),(0,0,0))
# sky extension above: repeat the top row colour, darker toward the top
top=bg.getpixel((10,0))
d=ImageDraw.Draw(canvas)
BGY=230
for y in range(BGY):
    t=y/BGY
    c=tuple(int(v*(0.55+0.45*t)) for v in top)
    d.line((0,y,W,y),fill=c)
# split the title background: the sky alone (same dither as gen_title) and everything drawn over it
raw=gt.background()
sky=Image.new('P',(240,160)); sp=sky.load()
bayer=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
for y in range(160):
    t=max(0.0,min(1.0,y/124))**1.35*(len(gt.SKY)-1); i=int(t); f=t-i
    for x in range(240):
        sp[x,y]=gt.SKY[min(i+(1 if f*16>bayer[y%4][x%4] else 0),len(gt.SKY)-1)]
fgmask=Image.new('L',(240,160),0); fm=fgmask.load(); rp=raw.load()
for y in range(160):
    for x in range(240):
        if rp[x,y]!=sp[x,y]: fm[x,y]=255
sky.putpalette([v for c in gt.P14 for v in c]); sky=sky.convert('RGB')
skybig=sky.resize((240*S,160*S),Image.NEAREST).crop((cx,0,cx+W,160*S))
fgbig=big.crop((cx,0,cx+W,160*S)).convert('RGBA')
fgbig.putalpha(fgmask.resize((240*S,160*S),Image.NEAREST).crop((cx,0,cx+W,160*S)))
canvas.paste(skybig,(0,BGY))
groundY=BGY+160*S-6*S   # bottom of the skyline
# ground: dark ash field
for y in range(groundY,H):
    t=(y-groundY)/(H-groundY)
    c=(int(22-8*t),int(15-6*t),int(14-6*t))
    d.line((0,y,W,y),fill=c)
canvas=canvas.convert('RGBA')

def glow(im, cxy, r, col, a):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    x,y=cxy
    for i in range(24,0,-1):
        rr=r*i/24; aa=int(a*(1-i/24)**1.6)
        gd.ellipse((x-rr,y-rr,x+rr,y+rr),fill=col+(aa,))
    g=g.filter(ImageFilter.GaussianBlur(r/10))
    return Image.alpha_composite(im,g)


def rim(sp, side='right', col=(255,150,60), k=0.75):
    sp=sp.copy(); px=sp.load(); w,h=sp.size
    src=sp.copy().load()
    for y in range(h):
        for x in range(w):
            if src[x,y][3]==0: continue
            nx=x+1 if side=='right' else x-1
            if nx<0 or nx>=w or src[nx,y][3]==0:
                r,g,b,a=src[x,y]
                px[x,y]=(int(r+(col[0]-r)*k),int(g+(col[1]-g)*k),int(b+(col[2]-b)*k),a)
    return sp
def shade(sp, f):
    sp=sp.copy(); px=sp.load()
    for y in range(sp.height):
        for x in range(sp.width):
            r,g,b,a=px[x,y]
            if a: px[x,y]=(int(r*f[0]),int(g*f[1]),int(b*f[2]),a)
    return sp
def place(im, sp, scale, x, y, anchor='bottom'):
    s=sp.resize((sp.width*scale,sp.height*scale),Image.NEAREST)
    bb=s.getbbox(); s=s.crop(bb)
    if anchor=='bottom': pos=(int(x-s.width/2), int(y-s.height))
    else: pos=(int(x-s.width/2), int(y-s.height/2))
    layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.paste(s,pos,s)
    return Image.alpha_composite(im,layer), pos, s.size

# the crow, far off: flipped to face the Core, faded into the haze behind the skyline
crow=mon('lamentalon').transpose(Image.FLIP_LEFT_RIGHT)
crow=shade(rim(crow,'right',(255,120,60),0.55),(0.42,0.34,0.40))
cs=crow.resize((crow.width*11,crow.height*11),Image.NEAREST); cs=cs.crop(cs.getbbox())
a=cs.getchannel('A').point(lambda v: int(v*0.62)); cs.putalpha(a)
cl=Image.new('RGBA',(W,H),(0,0,0,0))
shadow=Image.new('RGBA',cs.size,(10,4,8,0)); shadow.putalpha(cs.getchannel('A').point(lambda v:int(v*0.7)))
cpos=(400-cs.width//2, BGY+128*S-cs.height)
cl.paste(shadow,(cpos[0]+18,cpos[1]+14),shadow); cl=cl.filter(ImageFilter.GaussianBlur(14))
cl.alpha_composite(cs,cpos)
canvas=Image.alpha_composite(canvas,cl)
fl=Image.new('RGBA',(W,H),(0,0,0,0)); fl.paste(fgbig,(0,BGY),fgbig)
canvas=Image.alpha_composite(canvas,fl)
tower=(184*S-cx, BGY+88*S)
canvas=glow(canvas,tower,460,(255,140,50),130)
canvas=glow(canvas,(tower[0],tower[1]-10),170,(255,200,110),120)
# ground shadow line under the people
gs=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gs).ellipse((150,groundY+250-30,1050,groundY+250+40),fill=(0,0,0,150))
canvas=Image.alpha_composite(canvas,gs.filter(ImageFilter.GaussianBlur(18)))
# companions and the two
fox=rim(mon('stubblaze'),'right'); canvas,_,_=place(canvas,fox,5,215,groundY+262)
b=rim(boy(),'right'); canvas,_,_=place(canvas,b,6,470,groundY+262)
g=rim(girl(),'right'); canvas,_,_=place(canvas,g,6,780,groundY+262)
moth=rim(mon('pyrigami'),'right'); canvas,mp,ms=place(canvas,moth,4,1000,groundY+40,'center')
canvas=glow(canvas,(mp[0]+ms[0]//2,mp[1]+int(ms[1]*0.78)),150,(255,170,80),110)

# ash and embers on a 4 px grid
random.seed(7); ad=ImageDraw.Draw(canvas)
for i in range(520):
    x=random.randrange(0,W,4); y=random.randrange(0,H,4); s=random.choice((4,4,4,8))
    if random.random()<0.16: c=(random.randint(230,255),random.randint(110,170),50,230)
    else: v=random.randint(110,175); c=(v,v-10,v-18,random.randint(110,200))
    ad.rectangle((x,y,x+s-1,y+s-1),fill=c)

# vignette
vg=Image.new('L',(W,H),0); vd=ImageDraw.Draw(vg)
vd.rectangle((0,0,W,H),fill=255); vg=Image.new('L',(W,H),0)
m=Image.new('L',(W//8,H//8),0); mp_=m.load()
for y in range(H//8):
    for x in range(W//8):
        dx=(x-W/16)/(W/16); dy=(y-H/16)/(H/16)
        mp_[x,y]=int(max(0,min(255,(dx*dx*0.55+dy*dy*0.45-0.35)*260)))
vg=m.resize((W,H),Image.BILINEAR)
dark=Image.new('RGBA',(W,H),(8,5,5,255)); dark.putalpha(vg)
canvas=Image.alpha_composite(canvas,dark)

# logo
lg=gt.logo(); bn=gt.banner()
L=Image.new('RGBA',(256,82),(0,0,0,0))
for y in range(64):
    for x in range(256):
        v=lg.getpixel((x,y))
        if v: L.putpixel((x,y),gt.LOGO_PAL[v]+(255,))
for y in range(32):
    for x in range(128):
        v=bn.getpixel((x,y))
        if v: L.putpixel((x+27,y+50),gt.BAN_PAL[v]+(255,))
L=L.crop(L.getbbox()); L=L.resize((L.width*5,L.height*5),Image.NEAREST)
lx=(W-L.width)//2; ly=70
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.paste((0,0,0,200),(lx+10,ly+12),L)
canvas=Image.alpha_composite(canvas,sh.filter(ImageFilter.GaussianBlur(10)))
canvas=glow(canvas,(W//2,ly+L.height//2),560,(230,110,40),55)
canvas.paste(L,(lx,ly),L)

def text_c(im, y, txt, size, col, font=SERIF, glowc=(230,110,40,160), spacing=0):
    f=ImageFont.truetype(font,size)
    bb=f.getbbox(txt); x=(W-(bb[2]-bb[0]))//2-bb[0]
    if glowc:
        gg=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gg).text((x,y-bb[1]),txt,font=f,fill=glowc)
        im=Image.alpha_composite(im,gg.filter(ImageFilter.GaussianBlur(max(2,size//6))))
    ImageDraw.Draw(im).text((x,y-bb[1]),txt,font=f,fill=col)
    return im
canvas.convert('RGB').save('AshenRequiem-BoxArt-art.png')
full=canvas
canvas=text_c(canvas,ly+L.height+34,'Eight years after the Ashfall, you come home.',40,(242,230,212))
# bottom band
band=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(band)
bd.rectangle((0,H-112,W,H),fill=(14,9,8,235)); bd.line((0,H-112,W,H-112),fill=(214,110,50,255),width=3)
canvas=Image.alpha_composite(canvas,band)
canvas=text_c(canvas,H-90,'TEN GYMS  ·  TWO ENDINGS  ·  A CITY THAT REMEMBERS',30,(232,150,80),SERIF,None)
canvas=text_c(canvas,H-46,'A fan-made ROM hack by Demon_Quingar91',24,(214,196,170),SERIF_R,None)
canvas.convert('RGB').save('AshenRequiem-BoxArt.png')
print('saved')
