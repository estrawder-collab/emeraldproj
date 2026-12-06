import sys
from PIL import Image
paths=sys.argv[2:]; ims=[Image.open(p).convert('RGB') for p in paths]
w,h=ims[0].size; cols=min(3,len(ims)); rows=(len(ims)+cols-1)//cols
c=Image.new('RGB',(cols*(w+6),rows*(h+6)),'white')
for i,im in enumerate(ims): c.paste(im,((i%cols)*(w+6),(i//cols)*(h+6)))
c=c.resize((c.width*2,c.height*2),Image.NEAREST); c.save(sys.argv[1])
