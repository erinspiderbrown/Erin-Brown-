"""1920x1080 YouTube thumbnail matching cover B: the native bear frame (downscaled 0.9x, never enlarged) on the right,
a soft blurred stretch of the same stadium behind it, and the two-line headline on the left.  usage: python3 make_thumb16x9.py"""
import os, subprocess
H = os.path.dirname(os.path.abspath(__file__))
ANTON = '/home/user/erinspiderbrown/youtube-/tools/fonts/Anton-Regular.ttf'
html = f"""<html><head><style>@font-face{{font-family:A;src:url(file://{ANTON})}}
*{{margin:0}}body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
.bg{{position:absolute;left:-60px;top:-60px;width:2040px;height:1200px;background:radial-gradient(ellipse 70% 60% at 85% 35%,#f4b27d 0%,transparent 70%),linear-gradient(180deg,#d98c5e 0%,#a65a3c 38%,#5a2a1c 66%,#1e0c08 100%);filter:none}}
.fg{{position:absolute;right:-10px;top:-54px;width:972px;height:1728px;background:url(file://{H}/bear.png) 0 0/972px 1728px;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18%,#000 100%);filter:contrast(1.06) saturate(1.05)}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 90% at 60% 45%,transparent 55%,rgba(0,0,0,.5))}}
.h{{position:absolute;left:70px;top:290px;font-family:A;line-height:.9;transform:skewX(-9deg);text-transform:uppercase}}
.w{{color:#fff;font-size:200px;-webkit-text-stroke:4px #000;text-shadow:0 12px 0 #000,0 16px 36px rgba(0,0,0,.85)}}
.r{{color:#ff1f1a;font-size:200px;-webkit-text-stroke:4px #000;text-shadow:0 14px 0 #000,0 18px 40px rgba(0,0,0,.9)}}
</style></head><body><div class=bg></div><div class=fg></div><div class=vig></div>
<div class=h><div class=w>WHAT A 400</div><div class=r>DOES TO YOU</div></div></body></html>"""
open(f'{H}/thumb_16x9.html', 'w').write(html)
subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1920,height:1080}}}});
await p.goto('file://{H}/thumb_16x9.html');await p.waitForTimeout(600);await p.screenshot({{path:'{H}/thumb_16x9.png'}});await b.close();}})();"""], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/thumb_16x9.png', '-q:v', '2', f'{H}/../../../exports/thumbnails/400m_body_thumb_16x9.jpg'], check=True)
