from PIL import Image
PAL = {
 '.':(115,197,164), 'o':(38,32,32), 'D':(78,72,70), 'M':(112,106,102), 'L':(150,144,136), 'W':(188,182,172),
 'S':(26,22,22), 's':(226,182,146), 'k':(176,124,96), 'c':(184,154,104), 'E':(226,112,44), 'e':(150,60,30), 'H':(56,50,48),
}
DOWN = """
......oooo......
.....oMLLMo.....
....oMLWWLMo....
...oMLWWWWLMo...
...oLHHHHHHLo...
..oMHSSSSSSHMo..
..oMHSSSSSSHMo..
..oMHSsssskHMo..
..oMLHssskHLMo..
.oMLLLHHHHLLLMo.
oMLLLLLLLLLLLMMo
oDMMLLLLLLLLMMDo
.ooDMMMMMMMMDoo.
.oDoMMccccMMoDo.
.oDoMMMssMMMoDo.
.ooMMMMMMMMMMoo.
..oDMMMLMMMMDo..
..oDMMMLMMMMDo..
..oDDMMLMMMDDo..
..ooDDDDDDDDoo..
.....oo..oo.....
"""
UP = """
......oooo......
.....oMLLMo.....
....oMLWWLMo....
...oMLWWWWLMo...
...oMLWWWWLMo...
..oMLLWWWWLLMo..
..oMLLLWWLLLMo..
..oMMLLLLLLMMo..
..oMMMLLLLMMMo..
.oMLLMMLLMMLLMo.
oMLLLLMMMMLLLMMo
oDMMLLLMMLLLMMDo
.ooDMMMMMMMMDoo.
.oDoMMMMMMMMoDo.
.oDoMMMMMMMMoDo.
.ooMMMMMMMMMMoo.
..oDMMMMMMMMDo..
..oDMMMLMMMMDo..
..oDDMMLMMMDDo..
..ooDDDDDDDDoo..
.....oo..oo.....
"""
LEFT = """
......oooo......
.....oMLLMo.....
....oMLWWLMo....
...oHLWWWLLMo...
..oHSHLWWLLMo...
..oSSHLLLLLMMo..
..oSSHLLLLLMMo..
..osSHLLLLLMMo..
...okHLLLLMMMo..
...oHLLLLLMMMo..
..oMLLLLLLMMMMo.
..oMLLLLLLMMMDo.
..ooDMMMMMMMDoo.
..osDoMccMMMDo..
..ooDoMMMMMMDo..
...oMMMMMMMMDo..
...oDMMMMMMMDo..
...oDMMLMMMDDo..
...oDDMLMMDDDo..
...ooDDDDDDDoo..
....oo...oo.....
"""
def grid(s): return [r for r in s.strip('\n').split('\n')]
def walk(rows, feetA):
    # body bobs down one pixel; the hem swings and one foot steps out
    out=['.'*16]+rows[:-2]+[feetA]
    return out
def img(rows):
    rows=['.'*16]*(32-len(rows))+rows
    im=Image.new('RGB',(16,32)); 
    for y,r in enumerate(rows):
        assert len(r)==16,(y,r,len(r))
        for x,ch in enumerate(r): im.putpixel((x,y),PAL[ch])
    return im
d,u,l=grid(DOWN),grid(UP),grid(LEFT)
def step(rows, feet):
    return rows[:-1]+[feet]
frames=[d,u,l,
 step(d,".....oo.........."[:16]), step(d,".........oo....."),
 step(u,".....oo........."), step(u,".........oo....."),
 step(l,"....oo.........."), step(l,".........oo.....")]
sheet=Image.new('RGB',(16*9,32))
for i,f in enumerate(frames): sheet.paste(img(f),(i*16,0))
sheet.save('robe_rgb.png')
sheet.resize((16*9*8,32*8),0).save('/tmp/robe_big.png')
