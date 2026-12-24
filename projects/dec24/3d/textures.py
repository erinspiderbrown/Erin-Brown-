"""Original textures for the 3D scenes: medal relief height map, stopwatch dial, LED boards, brass plaques, track."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
I='/usr/share/fonts/opentype/inter/'
def F(s,n='InterDisplay-Black.otf'): return ImageFont.truetype(I+n,s)
def medal(num='1',fn='tex/medal_h.png'):
    N=2048; h=Image.new('L',(N,N),70); d=ImageDraw.Draw(h); c=N/2
    d.ellipse([20,20,N-20,N-20],fill=205); d.ellipse([110,110,N-110,N-110],fill=70); d.ellipse([140,140,N-140,N-140],outline=140,width=10)
    for side in (-1,1):                                   # laurel wreath, open at the top, clear of the lettering
        for k in range(13):
            a=math.radians(58-k*10.2) if side>0 else math.radians(122+k*10.2)
            for off,rr in ((-1,665),(1,775)):
                x,y=c+math.cos(a)*rr,c+math.sin(a)*rr
                leaf=Image.new('L',(230,230),0); ld=ImageDraw.Draw(leaf); ld.ellipse([78,8,152,222],fill=185+(k%2)*18); ld.line([115,16,115,214],fill=125,width=8)
                tang=math.degrees(a)+(-90 if side>0 else 90)          # direction of growth
                rot=-(tang+90)-side*off*24; leaf=leaf.rotate(rot,resample=Image.BICUBIC); h.paste(leaf,(int(x-115),int(y-115)),leaf)
    pts=[]                                                # star
    for k in range(10):
        r=215 if k%2==0 else 90; a=math.radians(-90+k*36); pts.append((c+r*math.cos(a),c-375+r*math.sin(a)))
    d.polygon(pts,fill=210)
    d.text((c,c+170),num,font=F(640),fill=215,anchor='mm')
    
    h.filter(ImageFilter.GaussianBlur(4)).save(fn)
def dial():
    N=1024; im=Image.new('RGB',(N,N),(240,238,230)); d=ImageDraw.Draw(im); c=N/2
    for k in range(100):
        a=math.radians(k*3.6-90); L=60 if k%10==0 else 38 if k%5==0 else 22
        d.line([c+math.cos(a)*(480-L),c+math.sin(a)*(480-L),c+math.cos(a)*480,c+math.sin(a)*480],fill=(20,20,20),width=9 if k%10==0 else 4)
    for k in range(10):
        a=math.radians(k*36-90); d.text((c+math.cos(a)*365,c+math.sin(a)*365),str(k if k else 10),font=F(92,'InterDisplay-Bold.otf'),fill=(20,20,20),anchor='mm')
    d.text((c,c+170),'SECONDS',font=F(34,'InterDisplay-Bold.otf'),fill=(120,30,25),anchor='mm'); im.save('tex/dial.png')
G={'0':"01110 10001 10011 10101 11001 10001 01110",'1':"00100 01100 00100 00100 00100 00100 01110",'2':"01110 10001 00001 00110 01000 10000 11111",'3':"11110 00001 00001 01110 00001 00001 11110",
'4':"00010 00110 01010 10010 11111 00010 00010",'5':"11111 10000 11110 00001 00001 10001 01110",'6':"00110 01000 10000 11110 10001 10001 01110",'7':"11111 00001 00010 00100 01000 01000 01000",
'8':"01110 10001 10001 01110 10001 10001 01110",'9':"01110 10001 10001 01111 00001 00010 01100",'N':"10001 11001 10101 10011 10001 10001 10001",'E':"11111 10000 10000 11110 10000 10000 11111",
'W':"10001 10001 10001 10101 10101 11011 10001",'R':"11110 10001 10001 11110 10100 10010 10001",'.':"00 00 00 00 00 11 11",' ':"000 000 000 000 000 000 000",'O':"01110 10001 10001 10001 10001 10001 01110",'L':"10000 10000 10000 10000 10000 10000 11111",'D':"11110 10001 10001 10001 10001 10001 11110"}
def led(rows,fn,cols=35,p=44,col=(255,176,40)):
    """dot-matrix board: black panel, unlit dots, lit amber dots"""
    H=len(rows)*9+1; im=Image.new('RGB',(cols*p,H*p),(3,3,3)); d=ImageDraw.Draw(im)
    on=np.zeros((H,cols),bool)
    for r,t in enumerate(rows):
        gl=[G[ch].split() for ch in t]; w=sum(len(g[0])+1 for g in gl)-1; x=(cols-w)//2
        for g in gl:
            for yy,row in enumerate(g):
                for xx,b in enumerate(row):
                    if b=='1': on[r*9+1+yy,x+xx]=1
            x+=len(g[0])+1
    for y in range(H):
        for x in range(cols):
            d.ellipse([x*p+6,y*p+6,x*p+p-6,y*p+p-6],fill=col if on[y,x] else (16,11,5))
    im.save(fn)
def plaque(t,sub,fn,w=1500,h=420):
    im=Image.new('L',(w,h),255); d=ImageDraw.Draw(im); d.rectangle([14,14,w-14,h-14],outline=60,width=6)
    s=150
    while F(s).getlength(t)>w-120: s-=4
    d.text((w/2,h/2-(72 if sub else 0)),t,font=F(s),fill=0,anchor='mm')
    if sub: d.text((w/2,h/2+82),sub,font=F(118,'InterDisplay-Bold.otf'),fill=0,anchor='mm')
    im.save(fn)
def track():
    W=2048; rng=np.random.default_rng(1); n=rng.normal(0,1,(W,W)); b=np.asarray(Image.fromarray((n*30+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)),np.float32)/128
    a=np.stack([150*b,42*b,28*b],-1); im=Image.fromarray(a.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,42,W],fill=(235,232,225)); im.save('tex/track.jpg',quality=95); Image.fromarray((b*110).clip(0,255).astype(np.uint8)).save('tex/track_h.png')
medal(); medal('3','tex/medal3_h.png'); dial(); track()
led(['NEW WR','9.58'],'tex/led_958.png'); led(['  '],'tex/led_off.png'); led(['WR'],'tex/led_wr2.png'); led(['9.77'],'tex/led_977.png'); led(['9.74'],'tex/led_974.png'); led(['WR'],'tex/led_wr.png',cols=17)
import random
for i in range(24): led(['NEW WR' if i==23 else '      ',f'{i*9.58/23:.2f}'],f'tex/run_{i:02d}.png')
plaque('OLYMPIC GOLD','INDIVIDUAL','tex/pl_og.png'); plaque('OLYMPIC SILVER','INDIVIDUAL','tex/pl_os.png'); plaque('WORLDS GOLD','INDIVIDUAL','tex/pl_wg.png'); plaque('WORLDS SILVER','INDIVIDUAL','tex/pl_ws.png')
plaque('WORLDS BRONZE','100 M · 2007','tex/pl_b1.png'); plaque('WORLDS BRONZE','100 M · 2009','tex/pl_b2.png'); plaque('ASAFA POWELL','','tex/pl_ap.png')
