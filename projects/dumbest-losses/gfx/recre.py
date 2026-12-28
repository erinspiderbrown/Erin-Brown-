"""Top-down recreations (labelled RECREATION in the video): cross-country stop, one lap to go, baton zone. -> gfx/re_*.mp4, 1080x1920 30 fps. usage: recre.py [xc lap zone]"""
import sys,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; rng=np.random.default_rng(4)
def noise(col,a,sc=1,soft=0):
    n=rng.normal(0,1,(H//sc+1,W//sc+1)); im=Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype(np.uint8)).resize((W,H),Image.BILINEAR)
    if soft: im=im.filter(ImageFilter.GaussianBlur(soft))
    q=np.asarray(im,np.float32); q=(q-q.mean())/q.std(); return Image.fromarray(np.clip(np.array(col,np.float32)+q[...,None]*a,0,255).astype(np.uint8))
def mix(a,b): return Image.blend(a,b,.5)
grass=lambda: mix(noise((74,118,52),13),noise((84,128,58),9,24,4)); track=lambda: mix(noise((172,62,48),11),noise((164,58,46),5,30,6))
def runner(jersey,skin,shorts,step):
    """seen from above, running up the screen"""
    k=4; L=Image.new('RGBA',(150*k,170*k)); d=ImageDraw.Draw(L); c=75*k; e=lambda x,y,a,b,f:d.ellipse((c+(x-a)*k,85*k+(y-b)*k,c+(x+a)*k,85*k+(y+b)*k),fill=f); s=math.sin(step)
    e(-11,-22*s,8,24,skin); e(11,22*s,8,24,skin); e(-11,-44*s-4,8,13,(240,240,240)); e(11,44*s-4,8,13,(240,240,240)); e(0,4,24,17,shorts)
    e(-34,20*s,8,22,skin); e(34,-20*s,8,22,skin); e(0,0,37,18,jersey); e(0,-4,15,17,(28,20,17)); return L.resize((150,170),Image.LANCZOS)
class R:
    def __init__(s,j,skin=(98,64,44),sh=(24,26,34)): s.f=[runner(j,skin,sh,i/12*2*math.pi) for i in range(12)]; s.st=runner(j,skin,sh,0); m=s.st.getchannel('A').point(lambda v:v*.42); q=Image.new('RGBA',s.st.size); q.putalpha(m); s.sh=q.filter(ImageFilter.GaussianBlur(5))
    def put(s,c,x,y,ang=0,t=0,run=True,k=1.0):
        L=s.f[int(t*18)%12] if run else s.st; S=s.sh
        if k!=1: z=(int(150*k),int(170*k)); L=L.resize(z,Image.LANCZOS); S=S.resize(z)
        L=L.rotate(-ang,Image.BICUBIC,expand=True); S=S.rotate(-ang,expand=True); c.paste(S,(int(x-S.width/2+16*k),int(y-S.height/2+20*k)),S); c.paste(L,(int(x-L.width/2),int(y-L.height/2)),L)
def enc(n,D,fn):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'gfx/re_{n}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(D*30)): p.stdin.write(fn(i/30).tobytes())
    p.stdin.close(); p.wait(); print(n)
def label(d,x,y,s,sz,f=(255,255,255),a='mm'): d.text((x,y),s,font=ImageFont.truetype(F,sz),fill=f,anchor=a)
def board(c,x,y,s,sz=54,bg=(200,30,38)):
    f=ImageFont.truetype(F,sz); w=f.getlength(s)+50; S=Image.new('L',(W,H)); ImageDraw.Draw(S).rectangle((x-w/2+8,y-sz*.75+14,x+w/2+8,y+sz*.75+14),fill=130); c.paste((0,0,0),(0,0),S.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(c); d.rectangle((x-w/2,y-sz*.75,x+w/2,y+sz*.75),fill=bg); label(d,x,y,s,sz)
L=lambda t,a,b,x,y: x+(y-x)*min(1,max(0,(t-a)/(b-a)))
def xc():
    B=grass(); d=ImageDraw.Draw(B); p=mix(noise((150,122,82),12),noise((158,128,86),8,20,4)); m=Image.new('L',(W,H)); q=ImageDraw.Draw(m); q.rectangle((250,0,830,H),fill=255); B.paste(p,(0,0),m.filter(ImageFilter.GaussianBlur(16)))
    for x in (222,858):
        d.line((x,0,x,H),fill=(236,236,232),width=9)
        for y in range(0,H,150): d.ellipse((x-13,y-13,x+13,y+13),fill=(210,40,40))
    d.rectangle((250,330,830,352),fill=(250,250,250)); board(B,540,240,'FINISH',88); board(B,960,900,'SIGNS',34,(30,70,150)); board(B,120,900,'SIGNS',34,(30,70,150))
    a=R((205,40,45)); b=R((58,140,70),(196,150,118),(170,30,34)); im=B
    def fn(t):
        c=im.copy(); d=ImageDraw.Draw(c); ya=L(t,0,2.2,1900,880); yb=L(t,.0,4.0,2700,1090)
        if t>5.4: ya=L(t,5.4,7.6,880,120); yb=L(t,5.8,8.2,1090,330)
        if 2.5<t<5.6: d.line((410,360,410,860),fill=(255,255,255),width=7); d.line((392,384,410,360,428,384),fill=(255,255,255),width=7); d.line((392,836,410,860,428,836),fill=(255,255,255),width=7); label(d,320,610,'10 m',62)
        b.put(c,640,yb,0,t,t<4 or t>5.8,1.45); a.put(c,540,ya,0,t,t<2.2 or t>5.4,1.45); return c
    enc('xc',8.2,fn)
def lap():
    B=grass(); d=ImageDraw.Draw(B); T=track(); cx,cy,hw,st=540,900,250,430       # inner lane radius / half straight
    def ov(r,**k): q=k.pop('d',d); q.rounded_rectangle((cx-r,cy-st-r,cx+r,cy+st+r),r,**k)
    m=Image.new('L',(W,H)); q=ImageDraw.Draw(m); q.rounded_rectangle((cx-hw-230,cy-st-hw-230,cx+hw+230,cy+st+hw+230),hw+230,fill=255); q.rounded_rectangle((cx-hw,cy-st-hw,cx+hw,cy+st+hw),hw,fill=0); B.paste(T,(0,0),m)
    for i in range(7): ov(hw+i*38.3,outline=(242,236,230),width=4 if i else 7)
    fy=cy-st+120; d.rectangle((cx+hw,fy-6,cx+hw+230,fy+6),fill=(255,255,255)); label(d,cx+hw-20,fy,'FINISH',40,a='rm'); P=2*(2*st)+2*math.pi*hw
    def pos(s,off):                                    # s px along the inner line from the finish, counter-clockwise (up the right side)
        s%=P; r=hw+off; u=fy-(cy-st); 
        if s<u: return cx+r,fy-s,0
        s-=u
        if s<math.pi*hw: a=s/hw; return cx+r*math.cos(a),cy-st-r*math.sin(a),-math.degrees(a)
        s-=math.pi*hw
        if s<2*st: return cx-r,cy-st+s,180
        s-=2*st
        if s<math.pi*hw: a=math.pi+s/hw; return cx+r*math.cos(a),cy+st-r*math.sin(a),-math.degrees(a)
        return cx+r,cy+st-(s-math.pi*hw),0
    a=R((30,120,60)); O=[R(c) for c in [(240,240,240),(35,70,170),(240,200,40),(200,60,60),(80,170,220),(120,60,150)]]
    def fn(t):
        c=B.copy(); d=ImageDraw.Draw(c); v=430; s=-900+v*t; ts=(900+60)/v
        board(c,cx,cy+60,'LAPS LEFT',50,(22,22,26)); D=ImageDraw.Draw(c); label(D,cx,cy+190,'1',190) if s>=0 else label(D,cx,cy+190,'2',190)
        for i,o in enumerate(O): x,y,g=pos(s-105-84*i,20+(i%2)*38); o.put(c,x,y,g,t+i*.1,True,.8)
        if t<ts: x,y,g=pos(s,20); a.put(c,x,y,g,t,True,.8)
        else:
            x,y,g=pos(60,20); q=min(1,(t-ts)/.7); a.put(c,x-150*q,y-30*q,-40*q,t,q<1,.8)
        return c
    enc('lap',6.5,fn)
def zone():
    B=track(); d=ImageDraw.Draw(B)
    for i in range(7): d.line((90+i*150,0,90+i*150,H),fill=(244,240,236),width=8)
    z0,z1=1500,560
    for i in range(6): x=165+i*150; d.polygon([(x-42,z0),(x+42,z0),(x,z0-46)],fill=(250,214,60)); d.polygon([(x-42,z1),(x+42,z1),(x,z1+46)],fill=(250,214,60))
    ov=Image.new('RGB',(W,H),(250,214,60)); m=Image.new('L',(W,H)); ImageDraw.Draw(m).rectangle((394,z1,536,z0),fill=60); B.paste(ov,(0,0),m); board(B,765,1040,'30 M ZONE',58,(22,22,26)); board(B,765,440,'TOO LATE',58)
    usa=(24,40,96); k=R(usa,(108,72,50)); c0=R(usa,(88,56,38)); X=465
    def fn(t):
        c=B.copy(); yk=1330 if t<.9 else L(t,.9,5,1330,260); yc=L(t,0,2.6,2100,yk+150) if t<2.6 else yk+128+22*math.cos((t-2.6)*3)
        c0.put(c,X,yc,0,t,True,1.25); k.put(c,X+4,yk,0,t,t>.9,1.25); D=ImageDraw.Draw(c); by=(yc-86) if t<3.9 else yk+30
        D.line((X+44,by-34,X+44,by+34),fill=(255,205,40),width=15); return c
    enc('zone',5.0,fn)
for n in sys.argv[1:] or ['xc','lap','zone']: globals()[n]()
