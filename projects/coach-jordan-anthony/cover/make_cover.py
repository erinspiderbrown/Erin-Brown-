"""Cover for the coach / Jordan Anthony follow-up (Dec 15, 2026).
Hero: USATF press photo of Jordan Anthony at the 2026 World Indoors (ja_press2.jpg, 4824x3216), cut out (rembg u2net_human_seg),
native resolution downscaled only. Backdrop: the same photo's arena, heavily blurred, Team USA navy/red; giant gold 6.41 behind him.
Writes cover_3x4.jpg (1080x1440) and cover.jpg (1080x1920 = the 3x4 full-width with soft edge-colour fades)."""
import os, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = Image.open('ja_press2.jpg').convert('RGB')
crop = src.crop((700, 0, 700 + 2412, 3216))                 # 3:4 window around him (2412x3216)
hero = crop.resize((1080, 1440), Image.LANCZOS)              # downscale only
if not os.path.exists('subject.png'):
    from rembg import remove, new_session
    cut = remove(hero, session=new_session('u2net_human_seg'), alpha_matting=True)
    cut.save('subject.png')
sub = Image.open('subject.png')
a = np.asarray(sub.getchannel('A'), np.float32) / 255           # tighten the matte slightly: no halo
a = np.clip((a - .12) / .8, 0, 1); sub.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)))
s = ImageEnhance.Contrast(ImageEnhance.Color(sub.convert('RGB')).enhance(1.12)).enhance(1.06)
s.putalpha(sub.getchannel('A')); s.save('subject_graded.png')
bg = ImageEnhance.Brightness(hero.filter(ImageFilter.GaussianBlur(28))).enhance(.72); bg.save('bg.jpg', quality=94)
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
html = f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:MB;src:url(file://{F}Montserrat-Black.ttf)}}
@font-face{{font-family:Anton;src:url(file://{F}Anton-Regular.ttf)}}
@font-face{{font-family:Orb;src:url(file://{F}Orbitron.ttf);font-weight:400 900}}
html,body{{margin:0;width:1080px;height:1440px;overflow:hidden;position:relative;background:#071233}}
.bg{{position:absolute;inset:0;background:url(bg.jpg) center/cover}}
.tint{{position:absolute;inset:0;background:radial-gradient(ellipse at 55% 35%,rgba(20,40,110,.15),rgba(5,12,45,.75) 75%),linear-gradient(180deg,rgba(178,20,40,.0) 55%,rgba(150,10,30,.35) 100%)}}
.big{{position:absolute;left:44px;top:720px;font-family:Anton;font-size:400px;line-height:1;letter-spacing:-4px;
  background:linear-gradient(180deg,#fff6c8 0%,#ffd23a 45%,#f2a400 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 18px 40px rgba(0,0,0,.6))}}
.sub{{position:absolute;left:0;top:0;width:1080px;height:1440px;background:url(subject_graded.png) 0 0/1080px 1440px no-repeat;
  filter:drop-shadow(0 20px 40px rgba(0,0,0,.55))}}
.kick{{position:absolute;left:52px;top:668px;font-family:Orb;font-weight:900;font-size:34px;letter-spacing:3px;color:#fff;
  text-shadow:0 3px 12px rgba(0,0,0,.8)}}
.kick b{{color:#ffd23a}}
.slab{{position:absolute;left:40px;bottom:96px;transform:skewX(-10deg);background:#e8231e;padding:18px 34px 14px;box-shadow:0 14px 40px rgba(0,0,0,.55)}}
.slab span{{display:block;transform:skewX(10deg);font-family:MB;font-size:60px;line-height:1.02;color:#fff;letter-spacing:-1px}}
.slab small{{display:block;transform:skewX(10deg);font-family:MB;font-size:34px;color:#ffe11a;letter-spacing:1px;margin-top:4px}}
.grain{{position:absolute;inset:0;opacity:.06;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=tint></div><div class=sub></div><div class=big>6.41</div>
<div class=kick><b>WORLD CHAMPION</b></div>
<div class=slab><span>COACH'S PICK RAN 6.83</span><small>…AND FINISHED 2ND</small></div><div class=grain></div></body></html>'''
open('cover_3x4.html', 'w').write(html)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(400);await p.screenshot({path:process.argv[3],type:'jpeg',quality:95});await b.close();})();"""
open('/tmp/claude-0/s/375676565483/scratchpad/shot.js', 'w').write(js)
subprocess.run(['node', '/tmp/claude-0/s/375676565483/scratchpad/shot.js', os.path.abspath('cover_3x4.html'), os.path.abspath('cover_3x4.jpg')], check=True,
               env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
c = Image.open('cover_3x4.jpg').convert('RGB')
from PIL import ImageOps
tall = ImageEnhance.Brightness(ImageOps.fit(c, (1080, 1920)).filter(ImageFilter.GaussianBlur(45))).enhance(.45)
m = np.ones((1440, 1080), np.float32); r = np.linspace(0, 1, 90)[:, None]; m[:90] *= r; m[-90:] *= r[::-1]
tall.paste(c, (0, 240), Image.fromarray((m * 255).astype(np.uint8)))
tall.save('cover.jpg', quality=95)
print('ok')
