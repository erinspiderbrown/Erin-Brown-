import sys,glob
from PIL import Image
fs=[f for s in sys.argv[2:] for f in sorted(glob.glob(f'fr/p_{s}/*.png'))]
ims=[Image.open(f).convert('RGB') for f in fs]; h=480; ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]
rows=[ims[i:i+6] for i in range(0,len(ims),6)]; W=max(sum(i.width for i in r) for r in rows); s=Image.new('RGB',(W,h*len(rows)))
for y,r in enumerate(rows):
    x=0
    for i in r: s.paste(i,(x,y*h)); x+=i.width
s.save(sys.argv[1])
