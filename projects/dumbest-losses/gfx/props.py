"""Two props: the cross-country clip playing at its own size in a text thread on a phone (gfx/ph_mutai.mp4), and an entry list with one empty line (gfx/list_gone.png)."""
import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
I='/usr/share/fonts/opentype/inter/'; f=lambda n,s:ImageFont.truetype(I+n+'.otf',s)
subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i','../pain-ranking/broll/px_9898435.mp4','-frames:v','1','-vf','crop=1080:1920:0:64','work/ph0.png'])
im=Image.open('work/ph0.png').convert('RGB'); d=ImageDraw.Draw(im); d.ellipse((722,513,816,607),fill=(176,180,190)); g=(236,238,245); d.ellipse((752,532,786,566),fill=g); d.pieslice((736,570,802,640),180,360,fill=g); d.ellipse((722,607,816,700),fill=im.getpixel((690,640))); d.rectangle((730,600,808,632),fill=im.getpixel((690,640))); d.arc((722,513,816,607),0,360,fill=(176,180,190),width=6)
w,h,a=270,308,-4.6; m=Image.new('L',(w*4,h*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*4-1,h*4-1),100,fill=255); m.resize((w,h),Image.LANCZOS).save('work/phm.png')
im.save('work/ph1.png'); src='/tmp/claude-0/s/294193898190/scratchpad/dumb/dm/x30t1v5.mp4'
print(subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i','work/ph1.png','-ss','12.4','-i',src,'-loop','1','-i','work/phm.png','-filter_complex',f'[1:v]setpts=PTS-STARTPTS,fps=30,crop={w}:{h}:181:0,format=yuva444p[v];[2:v]format=gray[m];[v][m]alphamerge,format=rgba,rotate=4.6*PI/180:ow=310:oh=340:c=none[r];[0:v]fps=30[b];[b][r]overlay=705:815,scale=out_color_matrix=bt709,format=yuv420p','-t','8','-c:v','libx264','-crf','14','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','gfx/ph_mutai.mp4'],capture_output=True,text=True).stderr)
B=Image.open('work/bg_blue.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(5)); P=Image.new('RGB',(900,1240),(250,250,247)); d=ImageDraw.Draw(P)
d.text((60,60),"WOMEN'S 100 METERS",font=f('InterDisplay-Black',64),fill=(18,18,20)); d.text((60,142),'Entry list',font=f('InterDisplay-Bold',46),fill=(110,110,116)); d.line((60,220,840,220),fill=(18,18,20),width=5)
W=[330,410,290,380,0,350,440,300,370]
for i,q in enumerate(W):
    y=290+i*100; d.text((60,y),str(i+1),font=f('InterDisplay-Bold',44),fill=(60,60,66),anchor='lm'); d.line((60,y+50,840,y+50),fill=(214,214,212),width=2)
    if q: d.rounded_rectangle((140,y-15,140+q,y+15),15,fill=(150,152,158)); d.rounded_rectangle((730,y-15,830,y+15),15,fill=(190,192,196))
import math
pts=[(450+400*(1+.03*j/60)*math.cos(-2.4+j/60*6.8),690+58*(1+.1*j/60)*math.sin(-2.4+j/60*6.8)) for j in range(61)]; d.line(pts,fill=(214,32,38),width=9,joint='curve')
q=P.convert('RGBA').rotate(3,Image.BICUBIC,expand=True); s=Image.new('L',(1080,1920)); s.paste(q.getchannel('A'),(70,130)); s=s.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.55)); B.paste((0,0,0),(8,22),s); B.paste(q,(60,110),q); B.save('gfx/list_gone.png')
