"""Cover for the Camryn Dailey 7.09 video (Dec 21, 2026). Hero: the owner-supplied portrait (Track Gazette graphic, 1080x1350), top
part above its burned-in text, cut out (rembg u2net_human_seg) at native size. Circle inset: her New Balance Nationals finish photo
(1440x1920, downscaled). Backdrop: the portrait's track, heavily blurred. Giant gold 7.09 behind her.
Writes cover_3x4.jpg (1080x1440) and cover.jpg (1080x1920)."""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = Image.open('tg_graphic.jpg').convert('RGB')
hero = src.crop((0, 0, 1080, 880))
if not os.path.exists('subject.png'):
    from rembg import remove, new_session
    remove(hero, session=new_session('u2net_human_seg'), alpha_matting=True).save('subject.png')
sub = Image.open('subject.png')
a = np.asarray(sub.getchannel('A'), np.float32) / 255
a = np.clip((a - .3) / .65, 0, 1)
fade = np.ones_like(a); fade[-160:] = np.linspace(1, 0, 160)[:, None]; a *= fade      # soft bottom edge (crop line at her arms)
rgb = np.asarray(sub.convert('RGB'), np.float32)
g_lim = np.maximum(rgb[..., 0], rgb[..., 2]) * 1.02                      # despill the green trees from the edges
rgb[..., 1] = np.where(a < .98, np.minimum(rgb[..., 1], g_lim), rgb[..., 1])
s = ImageEnhance.Contrast(ImageEnhance.Color(Image.fromarray(rgb.astype(np.uint8))).enhance(1.1)).enhance(1.05)
s.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))); s.save('subject_graded.png')
bg = ImageOps.fit(src.crop((0, 0, 1080, 900)), (1080, 1440)).filter(ImageFilter.GaussianBlur(30))
ImageEnhance.Brightness(bg).enhance(.6).save('bg.jpg', quality=94)
ins = Image.open('nb_finish.jpg').convert('RGB').crop((150, 250, 1350, 1450)).resize((420, 420), Image.LANCZOS); ins.save('inset.jpg', quality=95)
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
html = f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:MB;src:url(file://{F}Montserrat-Black.ttf)}}
@font-face{{font-family:Anton;src:url(file://{F}Anton-Regular.ttf)}}
@font-face{{font-family:Orb;src:url(file://{F}Orbitron.ttf);font-weight:400 900}}
html,body{{margin:0;width:1080px;height:1440px;overflow:hidden;position:relative;background:#0b1a3a}}
.bg{{position:absolute;inset:0;background:url(bg.jpg) center/cover}}
.tint{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,rgba(60,80,200,.12),rgba(8,14,50,.78) 78%)}}
.big{{position:absolute;left:0;right:0;text-align:center;top:800px;font-family:Anton;font-size:330px;line-height:1;letter-spacing:-4px;
  background:linear-gradient(180deg,#fff6c8 0%,#ffd23a 45%,#f2a400 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 18px 40px rgba(0,0,0,.6))}}
.sub{{position:absolute;left:0;top:60px;width:1080px;height:880px;background:url(subject_graded.png) 0 0/1080px 880px no-repeat;
  filter:drop-shadow(0 20px 40px rgba(0,0,0,.5))}}
.ring{{position:absolute;right:40px;top:70px;width:300px;height:300px;border-radius:50%;border:12px solid #5b6cff;overflow:hidden;
  background:url(inset.jpg) center/cover;box-shadow:0 0 40px rgba(91,108,255,.7),0 16px 40px rgba(0,0,0,.6)}}
.kick{{position:absolute;left:0;right:0;text-align:center;top:1150px;font-family:Orb;font-weight:900;font-size:38px;letter-spacing:4px;color:#fff;
  text-shadow:0 3px 12px rgba(0,0,0,.85)}}
.kick b{{color:#ffd23a}}
.slab{{position:absolute;left:50%;bottom:70px;transform:translateX(-50%) skewX(-10deg);background:#e8231e;padding:18px 40px 14px;box-shadow:0 14px 40px rgba(0,0,0,.55);white-space:nowrap}}
.slab span{{display:block;transform:skewX(10deg);font-family:MB;font-size:62px;line-height:1.02;color:#fff;letter-spacing:-1px;text-align:center}}
.slab small{{display:block;transform:skewX(10deg);font-family:MB;font-size:34px;color:#ffe11a;letter-spacing:1px;margin-top:4px;text-align:center}}
.grain{{position:absolute;inset:0;opacity:.06;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=tint></div><div class=sub></div><div class=big>7.09</div><div class=ring></div>
<div class=kick><b>9TH GRADER</b> · 60 METRES</div>
<div class=slab><span>0.03 OFF MY PR</span><small>IN HER FIRST HIGH SCHOOL MEET</small></div><div class=grain></div></body></html>'''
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
