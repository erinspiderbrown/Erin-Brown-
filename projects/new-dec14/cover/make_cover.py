"""Cover: Getty photo of Lee Fryer (via TMZ) as a glowing card over the blurred Paris 2024 arena (Commons, Chabe01).
Downscale only. No censored word needed: the cover says '17 CHARGES'. Renders cover.jpg + cover_3x4.jpg"""
import os, subprocess
from PIL import Image, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
a = Image.open('../br/commons_cangbr01_bercy_arena.jpg').convert('RGB')          # 4032x3024
a = a.crop((1170, 0, 2871, 3024)).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
ImageEnhance.Brightness(a).enhance(.55).save('bg.jpg', quality=92)
Image.open('../br/photo_tmz_fryer_shooting_closeup_2048.jpg').convert('RGB').crop((200, 0, 1960, 1536)).save('card.jpg', quality=95)
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
def page(H):
    tall = H == 1920
    cw = 960 if tall else 760; top = 190 if tall else 120
    return f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Arch;src:url(file://{F}ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Unb;src:url(file://{F}Unboundedwght.ttf);font-weight:200 900}}
@font-face{{font-family:Orb;src:url(file://{F}Orbitron.ttf);font-weight:400 900}}
html,body{{margin:0;width:1080px;height:{H}px;overflow:hidden;position:relative;background:#06122e}}
.bg{{position:absolute;left:0;top:{0 if tall else -240}px;width:1080px;height:1920px;background:url(bg.jpg) 50% 0/cover}}
.card{{position:absolute;left:{(1080-cw)//2}px;top:{top}px;width:{cw}px;height:{int(cw*1536/1760)}px;background:url(card.jpg) 50% 50%/cover;
 border:4px solid #3df2ff;box-shadow:0 0 40px rgba(61,242,255,.55),0 30px 60px rgba(0,0,0,.7)}}
.chip{{position:absolute;left:50px;top:{top-70}px;font-family:Arch;font-size:{36 if tall else 32}px;color:#0b0b0b;background:#3df2ff;padding:8px 22px;transform:rotate(-3deg);z-index:3}}
.h{{position:absolute;left:50px;right:40px;top:{top+int(cw*1536/1760)+40}px;font-family:Unb;font-weight:900;font-size:{118 if tall else 96}px;line-height:1.0;color:#fff;letter-spacing:-3px;text-shadow:0 8px 30px rgba(0,0,40,.9),0 0 4px #000}}
.h b{{color:#ffe500;display:block}}
.slab{{display:inline-block;margin-top:26px;font-family:Orb;font-weight:900;font-size:{40 if tall else 34}px;color:#fff;background:#ff4655;padding:12px 26px;transform:skew(-8deg);letter-spacing:1px;text-shadow:none}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=card></div>
<div class=chip>PARIS 2024 SILVER MEDALIST</div>
<div class=h>LEE FRYER<b>17 CHARGES</b><span class=slab>TRIAL: MARCH 2027</span></div>
<div class=grain></div></body></html>'''
open('cover.html', 'w').write(page(1920)); open('cover_3x4.html', 'w').write(page(1440))
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const [f,h] of [['cover',1920],['cover_3x4',1440]]){const p=await b.newPage({viewport:{width:1080,height:h}});
await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(800);await p.screenshot({path:f+'.png'});}
await b.close();})();'''
open('/tmp/claude-0/s/964645147061/scratchpad/shot_cover.js', 'w').write(js)
subprocess.run(['node', '/tmp/claude-0/s/964645147061/scratchpad/shot_cover.js'], check=True)
for f in ['cover', 'cover_3x4']:
    Image.open(f + '.png').convert('RGB').save(f + '.jpg', quality=93); os.remove(f + '.png')
