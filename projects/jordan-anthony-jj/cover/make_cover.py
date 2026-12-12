"""Cover: USATF press photo of Jordan Anthony (Errol Anderson, World Indoors 2026), full-bleed 9:16 crop. Renders cover.jpg + cover_3x4.jpg"""
import os, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im = Image.open('ja_press.jpg').convert('RGB')          # 4000x2000
im.crop((1390, 0, 2515, 2000)).resize((1080, 1920), Image.LANCZOS).save('photo.jpg', quality=95)   # downscale only
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
def page(H):
    tall = H == 1920
    return f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Arch;src:url(file://{F}ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Unb;src:url(file://{F}Unboundedwght.ttf);font-weight:200 900}}
@font-face{{font-family:Orb;src:url(file://{F}Orbitron.ttf);font-weight:400 900}}
html,body{{margin:0;width:1080px;height:{H}px;overflow:hidden;position:relative;background:#06122e}}
.ph{{position:absolute;left:0;top:{0 if tall else -60}px;width:1080px;height:1920px;background:url(photo.jpg) 50% 0/cover;filter:saturate(1.15) contrast(1.05)}}
.tint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,10,40,.55) 0%,rgba(0,10,40,0) 22%,rgba(0,10,40,0) 50%,rgba(0,8,30,.92) 78%,rgba(0,5,20,.97) 100%)}}
.chip{{position:absolute;left:50px;top:{70 if tall else 50}px;font-family:Arch;font-size:{38 if tall else 34}px;color:#0b0b0b;background:#3df2ff;padding:10px 22px;transform:rotate(-3deg)}}
.h{{position:absolute;left:50px;right:40px;bottom:{430 if tall else 330}px;font-family:Unb;font-weight:900;font-size:{92 if tall else 84}px;line-height:1.0;color:#fff;letter-spacing:-3px;text-shadow:0 8px 30px rgba(0,0,40,.9),0 0 4px #000}}
.h b{{color:#ffe500;display:block}}
.vs{{position:absolute;left:50px;right:50px;bottom:{170 if tall else 80}px;display:flex;gap:26px;align-items:stretch}}
.c{{flex:1;border:3px solid #3df2ff;background:rgba(0,10,30,.75);padding:16px 22px}}
.c.r{{border-color:#ff4655}}
.c small{{display:block;font-family:Orb;font-weight:900;font-size:30px;color:#3df2ff;letter-spacing:1px}}
.c.r small{{color:#ff4655}}
.c span{{display:block;font-family:Unb;font-weight:900;font-size:110px;color:#fff;line-height:1.05;letter-spacing:-4px}}
.c em{{font-style:normal;font-family:Orb;font-size:28px;color:#aab}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=ph></div><div class=tint></div>
<div class=chip>COACH: "YOU COULD BEAT HIM"</div>
<div class=h>J JOHNSON BEAT<b>JORDAN ANTHONY?</b></div>
<div class=vs><div class=c><small>ANTHONY · 2026</small><span>6.41</span><em>WORLD CHAMPION</em></div>
<div class="c r"><small>J JOHNSON · PB</small><span>6.74</span><em>SET IN 2018</em></div></div>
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
