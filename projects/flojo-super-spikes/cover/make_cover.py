"""Covers for the Flo-Jo super-spikes video: 9:16 cover.jpg, 3:4 cover_3x4.jpg, 16:9 YouTube thumb_16x9.jpg.
Real photos only: Flo-Jo in the Oval Office, 24 Oct 1988 (White House Photographic Office, public domain), cut out with rembg u2net_human_seg; background is
Seoul Olympic Stadium (Seoul Museum of History, KOGL Type 1), blurred and darkened. Photos are only ever downscaled."""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
# clean cut-out: largest component only, cut the blurred foreground at the bottom with a fade
cut = Image.open('fj_cut.png'); a = np.array(cut.split()[3]) > 40
lab, n = ndimage.label(a); keep = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
al = np.array(cut.split()[3]).astype(float) * keep
H0 = al.shape[0]; y0, y1 = int(H0 * .86), int(H0 * .97)
ramp = np.ones(H0); ramp[y0:y1] = np.linspace(1, 0, y1 - y0); ramp[y1:] = 0; al *= ramp[:, None]
cut.putalpha(Image.fromarray(al.astype('uint8'))); cut.crop((0, 520, cut.width, y1)).save('fj.png')
Image.open('../broll/img_seoul_olympicstadium_opening1984.jpg').convert('RGB').save('bg.jpg', quality=92)

GRAIN = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>\")"
def page(Wd, Ht, L):
    return f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:MB;src:url(file://{F}Montserrat-Black.ttf)}}
@font-face{{font-family:Mono;src:url(file://{F}IBMPlexMono-Medium.ttf)}}
html,body{{margin:0;width:{Wd}px;height:{Ht}px;overflow:hidden;position:relative;background:#05070c}}
.bg{{position:absolute;inset:-40px;background:url(bg.jpg) {L['bgpos']}/cover;filter:blur(9px) saturate(1.15) brightness(.55) contrast(1.1)}}
.tint{{position:absolute;inset:0;background:radial-gradient(ellipse at {L['glow']},rgba(255,200,61,.28),rgba(0,0,0,0) 55%),linear-gradient(180deg,rgba(5,7,12,.55),rgba(5,7,12,.05) 35%,rgba(5,7,12,.2) 60%,rgba(5,7,12,.95))}}
.kick{{position:absolute;{L['kick']};font-family:Mono;font-size:{L['ks']}px;letter-spacing:.32em;color:#e8edf5;text-shadow:0 2px 8px #000}}
.kick b{{color:#ffc83d;font-weight:normal}}
.big{{position:absolute;{L['big']};font-family:MB;font-size:{L['bs']}px;line-height:.86;letter-spacing:-.03em;transform:skewX(-8deg);
  background:linear-gradient(180deg,#fff6c9 0%,#ffd84a 45%,#ff9f1a 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 14px 30px rgba(0,0,0,.7))}}
.mj{{position:absolute;{L['mj']};filter:drop-shadow(0 0 2px #fff) drop-shadow(0 30px 50px rgba(0,0,0,.75)) contrast(1.08) saturate(1.1)}}
.h{{position:absolute;{L['h']};font-family:MB;font-size:{L['hs']}px;line-height:.98;transform:skewX(-8deg);white-space:nowrap;
  color:#fff;-webkit-text-stroke:{L['st']}px #000;paint-order:stroke fill;text-shadow:0 10px 26px rgba(0,0,0,.85)}}
.h b{{display:block;color:#ffd23a}}
.swipe{{position:absolute;{L['sw']};height:{L['swh']}px;background:linear-gradient(90deg,rgba(232,35,30,0),#e8231e 18%,#e8231e 80%,rgba(232,35,30,0));
  clip-path:polygon(0 60%,8% 20%,100% 0,96% 70%,10% 100%);transform:rotate(-3deg)}}
.slab{{position:absolute;{L['slab']};font-family:MB;font-size:{L['ss']}px;color:#fff;background:#e8231e;padding:{L['sp']};transform:skewX(-10deg) rotate(-2deg);
  box-shadow:0 12px 30px rgba(0,0,0,.55)}}
.q{{position:absolute;{L['q']};font-family:MB;font-size:{L['qs']}px;color:#ffc83d;letter-spacing:.04em;text-shadow:0 3px 10px #000}}
.grain{{position:absolute;inset:0;opacity:.11;mix-blend-mode:overlay;background:{GRAIN}}}
</style></head><body><div class=bg></div><div class=tint></div>
<div class=kick>FLORENCE GRIFFITH JOYNER · <b>10.49</b> · <b>21.34</b></div>
<div class=big>{L['bigtxt']}</div>
<img class=mj src=fj.png>
<div class=swipe></div>
<div class=h>PRIME FLO-JO IN<b>SUPER SPIKES</b></div>
<div class=slab>{L['slabtxt']}</div>
<div class=q>{L['qtxt']}</div>
<div class=grain></div></body></html>'''

V = dict(bgpos='45% 50%', glow='60% 35%', kick='left:56px;top:70px', ks=24, big='left:40px;top:140px', bs=265, bigtxt='10.4<br>FLAT?',
         mj='left:150px;top:560px;width:1000px', h='left:44px;bottom:330px', hs=104, st=8, sw='left:20px;right:40px;bottom:300px', swh=70,
         slab='left:60px;bottom:170px', ss=62, sp='14px 34px', slabtxt='38 YEARS UNTOUCHED', q='left:66px;bottom:92px', qs=40, qtxt='WE RAN THE NUMBERS')
T = dict(V, kick='left:56px;top:46px', ks=26, big='left:30px;top:96px', bs=215, mj='left:470px;top:330px;width:700px', h='left:46px;bottom:250px', hs=104,
         sw='left:10px;right:200px;bottom:224px', swh=60, slab='left:56px;bottom:118px', ss=54, q='left:60px;bottom:48px', qs=34)
Y = dict(V, bgpos='50% 45%', glow='72% 40%', kick='left:70px;top:58px', ks=30, big='left:60px;top:110px', bs=230, bigtxt='10.4<br>FLAT?',
         mj='left:1180px;top:90px;width:760px', h='left:64px;bottom:290px', hs=124, sw='left:30px;width:1080px;bottom:262px', swh=74,
         slab='left:70px;bottom:130px', ss=66, sp='14px 36px', q='left:76px;bottom:60px', qs=40)
JOBS = [('cover', 1080, 1920, V), ('cover_3x4', 1080, 1440, T), ('thumb_16x9', 1920, 1080, Y)]
for f, w, h, L in JOBS: open(f + '.html', 'w').write(page(w, h, L))
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [f,w,h] of %s){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(900);await p.screenshot({path:f+'.png'});}await b.close();})();" % str([[f, w, h] for f, w, h, _ in JOBS])
open('shot.js', 'w').write(js); subprocess.run(['node', 'shot.js'], check=True); os.remove('shot.js')
for f, *_ in JOBS: Image.open(f + '.png').convert('RGB').save(f + '.jpg', quality=93); os.remove(f + '.png')
print('ok')
