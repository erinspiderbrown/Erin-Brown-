"""Cover: real Bolt photo (Brunel University, CC BY 2.0) cut out with isnet over blurred London 2012 photo. Renders cover.jpg + cover_3x4.jpg"""
import os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = '/home/user/Erin-Brown-/editor/assets/fonts/'
def page(H):
    tall = H == 1920
    bw = 1020 if tall else 700          # cut-out width (source 1600+ px wide: downscale only)
    btop = 560 if tall else 330
    return f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Arch;src:url(file://{F}ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Unb;src:url(file://{F}Unboundedwght.ttf);font-weight:200 900}}
html,body{{margin:0;width:1080px;height:{H}px;overflow:hidden;position:relative;background:#06122e}}
.bg{{position:absolute;inset:-30px;background:url(bg.jpg) 50% 40%/cover;filter:blur(7px) saturate(1.4) brightness(.85)}}
.tint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,20,90,.75) 0%,rgba(0,30,120,.25) 38%,rgba(0,20,90,.25) 60%,rgba(0,8,50,.85) 100%)}}
.chip{{position:absolute;left:60px;top:{80 if tall else 50}px;font-family:Arch;font-size:{40 if tall else 34}px;color:#0b0b0b;background:#00f0ff;padding:10px 22px;transform:rotate(-3deg)}}
.num{{position:absolute;left:40px;top:{150 if tall else 100}px;font-family:Unb;font-weight:900;font-size:{300 if tall else 210}px;line-height:1;color:#ff2bd6;letter-spacing:-10px;text-shadow:0 10px 40px rgba(0,0,40,.6)}}
.num i{{position:absolute;left:-10px;right:-20px;top:52%;height:{30 if tall else 22}px;background:#ffe500;transform:rotate(-7deg);box-shadow:0 6px 0 rgba(0,0,0,.35)}}
.q{{position:absolute;right:50px;top:{445 if tall else 165}px;font-family:Unb;font-weight:900;font-size:{110 if tall else 90}px;color:#ffe500;transform:rotate(6deg);text-shadow:6px 6px 0 #ff2bd6}}
.bolt{{position:absolute;left:{(1080-bw)//2 + 20}px;top:{btop}px;width:{bw}px;
  filter:drop-shadow(0 0 0 #fff) drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(18px 14px 0 #ff2bd6) drop-shadow(-16px 10px 0 #00f0ff) drop-shadow(0 30px 40px rgba(0,0,30,.6))}}
.h{{position:absolute;left:50px;right:40px;bottom:{215 if tall else 70}px;font-family:Unb;font-weight:900;font-size:{100 if tall else 92}px;line-height:1.0;white-space:nowrap;color:#fff;letter-spacing:-4px;text-shadow:0 8px 30px rgba(0,0,40,.9),0 0 4px #000}}
.h b{{color:#ffe500;font-weight:900;display:block}}
.pill{{position:absolute;left:50px;bottom:80px}}
.pill span{{display:inline-block;font-family:Unb;font-weight:900;font-size:58px;color:#0b0b0b;background:#ffe500;padding:16px 36px;transform:rotate(-2deg);box-shadow:8px 8px 0 #ff2bd6}}
.grain{{position:absolute;inset:0;opacity:.08;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=tint></div>
<div class=chip>USAIN BOLT · BERLIN 2009</div>
<div class=num>9.58<i></i></div><div class=q>9.4?</div>
<img class=bolt src=bolt.png>
<div class=h>PRIME BOLT IN<b>SUPER SPIKES</b></div>
{'<div class=pill><span>HOW FAST?</span></div>' if tall else ''}
<div class=grain></div></body></html>'''
open('cover.html', 'w').write(page(1920)); open('cover_3x4.html', 'w').write(page(1440))
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const [f,h] of [['cover',1920],['cover_3x4',1440]]){const p=await b.newPage({viewport:{width:1080,height:h}});
await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(800);await p.screenshot({path:f+'.png'});}
await b.close();})();'''
open('/tmp/claude-0/s/964645147061/scratchpad/shot_cover.js', 'w').write(js)
subprocess.run(['node', '/tmp/claude-0/s/964645147061/scratchpad/shot_cover.js'], check=True)
for f in ['cover', 'cover_3x4']:
    subprocess.run(['python3', '-c', f"from PIL import Image;Image.open('{f}.png').convert('RGB').save('{f}.jpg',quality=93)"], check=True); os.remove(f + '.png')
