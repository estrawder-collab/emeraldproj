import sys
sys.path.insert(0,'.')
import robe
from PIL import Image
ORDER=['.','o','D','M','L','W','H','S','s','k','c','E','e']
pal=[robe.PAL[c] for c in ORDER]+[(0,0,0)]*(16-len(ORDER))
def masked(rows, edits):
    rows=[list(r) for r in rows]
    for (y,x,ch) in edits:
        if rows[y][x] not in 'o.': rows[y][x]=ch
    return [''.join(r) for r in rows]
d,u,l=robe.grid(robe.DOWN),robe.grid(robe.UP),robe.grid(robe.LEFT)
# ember mask eyes
d=masked(d,[(6,5,'E'),(6,10,'E')]); l=masked(l,[(6,3,'E')])
def frames_of(d,u,l):
    st=robe.step
    return [d,u,l, st(d,".....oo........."), st(d,".........oo....."), st(u,".....oo........."), st(u,".........oo....."),
            st(l,"....oo.........."), st(l,".........oo.....")]
def stole(d,u,l):
    d2=masked(d,[(y,5,'E') for y in range(10,19)]+[(y,10,'E') for y in range(10,19)]+[(4,4,'E'),(4,11,'E')])
    u2=masked(u,[(y,3,'E') for y in range(9,12)]+[(y,12,'E') for y in range(9,12)])
    l2=masked(l,[(y,5,'E') for y in range(9,19)])
    return d2,u2,l2
def sheet(fr):
    im=Image.new('P',(16*9,32)); im.putpalette([v for c in pal for v in c])
    for i,rows in enumerate(fr):
        rows=['.'*16]*(32-len(rows))+rows
        for y,r in enumerate(rows):
            for x,ch in enumerate(r): im.putpixel((i*16+x,y),ORDER.index(ch))
    return im
a=sheet(frames_of(d,u,l)); b=sheet(frames_of(*stole(d,u,l)))
a.save('ashen_robe.png'); b.save('ashen_robe_rank.png')
with open('ashen_robe.pal','w') as f:
    f.write('JASC-PAL\n0100\n16\n'+''.join('%d %d %d\n'%c for c in pal))
prev=Image.new('RGB',(16*9*8,64*8)); prev.paste(a.convert('RGB').resize((16*9*8,32*8),0),(0,0)); prev.paste(b.convert('RGB').resize((16*9*8,32*8),0),(0,256)); prev.save('/tmp/robe_big.png')
