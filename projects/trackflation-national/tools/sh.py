import sys,os;from PIL import Image,ImageDraw
F=sys.argv[2:];C=6;W=Image.new('RGB',(C*320,(len(F)+C-1)//C*300));d=ImageDraw.Draw(W)
for i,f in enumerate(F):
    try: im=Image.open(f); s=im.size; im=im.convert('RGB'); im.thumbnail((315,280)); W.paste(im,(i%C*320,i//C*300+16)); d.text((i%C*320+2,i//C*300+2),f'{os.path.basename(f)} {s}',fill='yellow')
    except Exception as e: print(f,e)
W.save(sys.argv[1])
