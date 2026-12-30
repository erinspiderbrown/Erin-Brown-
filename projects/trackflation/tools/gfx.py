"""Full-frame printed props: a workout card, a relay heat sheet and a cross country score sheet. No real names or results."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,os
os.makedirs('gfx',exist_ok=True); F='/usr/share/fonts/opentype/inter/Inter'; f=lambda n,s:ImageFont.truetype(f'{F}-{n}.otf' if n!='D' else F+'Display-Black.otf',s)
INK=(24,24,28); PEN=(34,58,150); RED=(208,30,36)
def page(col=(250,249,244)): return Image.new('RGB',(1080,1920),col),Image.new('RGBA',(1080,1920))
def fin(P,L,ang,out,seed):
    L=L.rotate(ang,Image.BICUBIC); P.paste(L,(0,0),L); a=np.asarray(P,np.float32); yy,xx=np.mgrid[0:1920,0:1080]; g=np.random.default_rng(seed).normal(0,1.6,(1920,1080)); sh=1.02-.14*((xx/1080-.4)**2+(yy/1920-.35)**2)
    Image.fromarray(np.clip(a*sh[...,None]+g[...,None],0,255).astype(np.uint8)).save(out)
# workout card
P,L=page((247,244,232)); d=ImageDraw.Draw(P)
for y in range(420,1920,96): d.line((0,y,1080,y),fill=(170,196,220),width=3)
d.line((0,330,1080,330),fill=(226,140,140),width=5)
e=ImageDraw.Draw(L); e.text((110,215),'WEDNESDAY',font=f('D',104),fill=INK)
for k,s in enumerate(['Warm up  800','6 x 200   rest 2:00','4 x 100   strides','Core','Cool down  800']): e.text((130,455+k*192),s,font=f('Bold',68),fill=PEN)
e.line((120,722,640,706),fill=RED,width=11); e.text((790,585),'?',font=f('D',120),fill=RED)
fin(P,L,1.4,'gfx/gx_workout.png',1)
# heat sheet
P,L=page(); e=ImageDraw.Draw(L); e.text((90,190),'HEAT SHEET',font=f('D',104),fill=INK); e.text((92,315),"Men's 4 x 400 Relay",font=f('Medium',50),fill=(80,80,86))
for x,t in ((90,'LAST YEAR'),(570,'THIS YEAR')):
    e.rectangle((x,430,x+420,520),fill=(222,224,228)); e.text((x+24,475),t,font=f('Bold',46),fill=INK,anchor='lm')
    for k,s in enumerate(['Senior','Senior','Junior','His son']):
        y=560+k*130; e.text((x+24,y),f'{k+1}',font=f('D',56),fill=INK); e.text((x+90,y+2),s if x==90 or s=='His son' else {'Senior':'Same dude','Junior':'Same dude'}[s],font=f('Medium',50),fill=INK); e.line((x,y+92,x+420,y+92),fill=(200,200,206),width=3)
e.text((92,1100),'Alternate',font=f('Bold',50),fill=INK); e.text((350,1100),'You',font=f('Bold',54),fill=PEN); e.ellipse((320,1075,480,1190),outline=RED,width=10)
fin(P,L,-1.5,'gfx/gx_heat.png',2)
# cross country score sheet
P,L=page(); e=ImageDraw.Draw(L); e.text((90,190),'TEAM SCORE',font=f('D',104),fill=INK); e.text((92,315),'Cross country, 3 miles',font=f('Medium',50),fill=(80,80,86))
for k,(a,b) in enumerate([('Distance kid','4'),('Distance kid','9'),('Distance kid','15'),('Distance kid','22'),('','')]):
    y=450+k*140; e.text((100,y),str(k+1),font=f('D',66),fill=INK); e.text((210,y+4),a,font=f('Medium',56),fill=INK); e.text((970,y+4),b,font=f('Bold',56),fill=INK,anchor='ra'); e.line((90,y+104,990,y+104),fill=(196,196,202),width=3)
e.text((210,1008),'a sprinter??',font=f('Bold',64),fill=PEN); e.rounded_rectangle((185,985,690,1100),40,outline=RED,width=10)
fin(P,L,1.2,'gfx/gx_score.png',3)
S=Image.new('RGB',(1080,640)); [S.paste(Image.open(f'gfx/gx_{n}.png').resize((360,640)),(i*360,0)) for i,n in enumerate(['workout','heat','score'])]; S.save('work/gx.jpg')
