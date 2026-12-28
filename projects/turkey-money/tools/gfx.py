"""Two full-frame objects drawn for the jokes: an empty inbox and a marked-up test paper."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,os
os.makedirs('gfx',exist_ok=True); F='/usr/share/fonts/opentype/inter/Inter'; f=lambda n,s:ImageFont.truetype(f'{F}-{n}.otf' if n!='D' else F+'Display-Black.otf',s)
im=Image.new('RGB',(1080,1920),(255,255,255)); d=ImageDraw.Draw(im)
d.text((60,250),'< Mailboxes',font=f('Medium',44),fill=(20,110,240)); d.text((960,250),'Edit',font=f('Medium',44),fill=(20,110,240),anchor='ra')
d.text((60,350),'Inbox',font=f('D',110),fill=(18,18,20)); d.rounded_rectangle((60,510,1020,600),24,fill=(236,236,240)); d.text((130,555),'congratulations',font=f('Regular',44),fill=(40,40,44),anchor='lm'); d.ellipse((84,540,106,562),outline=(120,120,126),width=5); d.line((103,560,114,572),fill=(120,120,126),width=5)
d.line((60,660,1020,660),fill=(224,224,228),width=3)
x,y=540,880; d.rounded_rectangle((x-120,y-80,x+120,y+80),20,outline=(176,176,184),width=12); d.line((x-112,y-70,x,y+18,x+112,y-70),fill=(176,176,184),width=12,joint='curve')
d.text((540,1040),'No Results',font=f('Bold',76),fill=(18,18,20),anchor='mm'); d.text((540,1125),'0 messages',font=f('Regular',46),fill=(130,130,136),anchor='mm'); im.save('gfx/gx_inbox.png')
P=Image.new('RGB',(1080,1920),(250,249,244)); d=ImageDraw.Draw(P)
for y in range(200,1920,86): d.line((0,y,1080,y),fill=(196,214,232),width=3)
d.line((130,0,130,1920),fill=(232,150,150),width=4)
L=Image.new('RGBA',(1080,1920)); e=ImageDraw.Draw(L); e.text((170,250),'FINAL EXAM',font=f('D',96),fill=(24,24,28)); e.text((170,390),'Name:  already turned in',font=f('Medium',50),fill=(40,60,140))
for k,(q,a) in enumerate([('1.  Can you switch teams?','YES'),('2.  Did you follow the rules?','YES'),('3.  Which rules?','')]):
    y=560+k*190; e.text((170,y),q,font=f('Bold',56),fill=(24,24,28)); e.text((250,y+80),a,font=f('Bold',62),fill=(40,60,140))
R=(214,30,36); e.line((165,975,650,975),fill=R,width=10); e.text((250,1020),'NEW RULES',font=f('D',88),fill=R); e.ellipse((720,215,1010,400),outline=R,width=12); e.text((865,308),'F',font=f('D',150),fill=R,anchor='mm')
P.paste(L.rotate(1.6,Image.BICUBIC),(0,0),L.rotate(1.6,Image.BICUBIC)); a=np.asarray(P,np.float32); yy,xx=np.mgrid[0:1920,0:1080]; g=np.random.default_rng(4).normal(0,1.6,(1920,1080)); sh=1-.10*((xx/1080-.4)**2+(yy/1920-.4)**2)
Image.fromarray(np.clip(a*sh[...,None]+g[...,None],0,255).astype(np.uint8)).save('gfx/gx_exam.png')
S=Image.new('RGB',(540,480)); [S.paste(Image.open(f'gfx/gx_{n}.png').resize((270,480)),(i*270,0)) for i,n in enumerate(['inbox','exam'])]; S.save('work/gx.jpg')
