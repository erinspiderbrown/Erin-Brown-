"""Cover for the Nike / Kevin Durant video (Dec 23, 2026). Hero: Kevin Durant, Reuters photo (Petre Thomas-Imagn Images) used as SI's lead image, 6006x4004,
cropped and downscaled, cut out (rembg u2net_human_seg). Circle inset: LeBron James from the Paris 2024 photo Heavy used as its lead
image (3943x2629, face crop, downscaled). Backdrop: the hero photo's arena, heavily blurred, Rockets red tint.
Writes cover_3x4.jpg (1080x1440) and cover.jpg (1080x1920)."""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = Image.open('kd_reuters_si.jpg').convert('RGB')
hero = src.crop((1000, 0, 4900, 4004)).resize((1080, 1109), Image.LANCZOS)
if not os.path.exists('subject.png'):
    from rembg import remove, new_session
    remove(hero, session=new_session('u2net_human_seg'), alpha_matting=True).save('subject.png')
sub = Image.open('subject.png')
a = np.asarray(sub.getchannel('A'), np.float32) / 255
a = np.clip((a - .3) / .65, 0, 1)
fade = np.ones_like(a); fade[-200:] = np.linspace(1, 0, 200)[:, None]; a *= fade
s = ImageEnhance.Contrast(ImageEnhance.Color(sub.convert('RGB')).enhance(1.12)).enhance(1.06)
s.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))); s.save('subject_graded.png')
bg = ImageOps.fit(src, (1080, 1440)).filter(ImageFilter.GaussianBlur(34))
ImageEnhance.Brightness(bg).enhance(.55).save('bg.jpg', quality=94)
lb = Image.open('kd_lebron_heavy.jpg').convert('RGB'); W0 = lb.width
ins = lb.crop((int(W0 * .475), int(lb.height * .14), int(W0 * .475) + 760, int(lb.height * .14) + 760)).resize((420, 420), Image.LANCZOS); ins.save('inset.jpg', quality=95)
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
html = f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:MB;src:url(file://{F}Montserrat-Black.ttf)}}
@font-face{{font-family:Anton;src:url(file://{F}Anton-Regular.ttf)}}
@font-face{{font-family:Orb;src:url(file://{F}Orbitron.ttf);font-weight:400 900}}
html,body{{margin:0;width:1080px;height:1440px;overflow:hidden;position:relative;background:#2a0508}}
.bg{{position:absolute;inset:0;background:url(bg.jpg) center/cover}}
.tint{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,rgba(206,17,65,.18),rgba(30,2,8,.82) 78%)}}
.big{{position:absolute;left:0;right:0;text-align:center;top:150px;font-family:Anton;font-size:300px;line-height:1;letter-spacing:-4px;
  background:linear-gradient(180deg,#ffffff 0%,#ffd0d0 40%,#e8231e 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 18px 40px rgba(0,0,0,.6))}}
.sub{{position:absolute;left:0;top:200px;width:1080px;height:1109px;background:url(subject_graded.png) 0 0/1080px 1109px no-repeat;
  filter:drop-shadow(0 20px 40px rgba(0,0,0,.5))}}
.ring{{position:absolute;right:36px;top:560px;width:300px;height:300px;border-radius:50%;border:12px solid #ffe11a;overflow:hidden;
  background:url(inset.jpg) center/cover;box-shadow:0 0 40px rgba(255,225,26,.6),0 16px 40px rgba(0,0,0,.6)}}
.kick{{position:absolute;left:0;right:0;text-align:center;top:70px;font-family:Orb;font-weight:900;font-size:38px;letter-spacing:4px;color:#fff;
  text-shadow:0 3px 12px rgba(0,0,0,.85)}}
.kick b{{color:#ff4a3d}}
.lbl{{position:absolute;right:36px;width:324px;top:880px;text-align:center;font-family:MB;font-size:40px;color:#ffe11a;text-shadow:0 3px 12px rgba(0,0,0,.9)}}
.slab{{position:absolute;left:50%;bottom:70px;transform:translateX(-50%) skewX(-10deg);background:#e8231e;padding:18px 40px 14px;box-shadow:0 14px 40px rgba(0,0,0,.55);white-space:nowrap}}
.slab span{{display:block;transform:skewX(10deg);font-family:MB;font-size:62px;line-height:1.02;color:#fff;letter-spacing:-1px;text-align:center}}
.slab small{{display:block;transform:skewX(10deg);font-family:MB;font-size:34px;color:#ffe11a;letter-spacing:1px;margin-top:4px;text-align:center}}
.grain{{position:absolute;inset:0;opacity:.06;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=tint></div><div class=big>DROPPED</div><div class=sub></div><div class=ring></div>
<div class=kick><b>NIKE</b> × KEVIN DURANT · <b>19 YEARS</b></div><div class=lbl>LEBRON NEXT?</div>
<div class=slab><span>LIFETIME DEAL: GONE</span><small>OVER A YOUTH LEAGUE</small></div><div class=grain></div></body></html>'''
open('cover_3x4.html', 'w').write(html)
js = '/tmp/claude-0/s/375676565483/scratchpad/shot.js'
open(js, 'w').write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(400);await p.screenshot({path:process.argv[3],type:'jpeg',quality:95});await b.close();})();""")
subprocess.run(['node', js, os.path.abspath('cover_3x4.html'), os.path.abspath('cover_3x4.jpg')], check=True,
               env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
c = Image.open('cover_3x4.jpg').convert('RGB')
tall = ImageEnhance.Brightness(ImageOps.fit(c, (1080, 1920)).filter(ImageFilter.GaussianBlur(45))).enhance(.45)
m = np.ones((1440, 1080), np.float32); r = np.linspace(0, 1, 90)[:, None]; m[:90] *= r; m[-90:] *= r[::-1]
tall.paste(c, (0, 240), Image.fromarray((m * 255).astype(np.uint8)))
tall.save('cover.jpg', quality=95)
print('ok')
