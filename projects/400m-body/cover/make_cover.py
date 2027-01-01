"""9:16 cover from a native 1080x1920 frame of the bear shot (clips/test1_bear_hook.mp4 @1.9 s), in the owner's own cover style:
full-bleed picture, a two-line slanted heavy headline (white line + red line), hard drop shadow, nothing else.  usage: python3 make_cover.py"""
import os
import json, subprocess
H = os.path.dirname(os.path.abspath(__file__))
ANTON = '/home/user/erinspiderbrown/youtube-/tools/fonts/Anton-Regular.ttf'
V = {'a': ('THE 400M', 'BEAR', 150, 270), 'b': ('WHAT A 400', 'DOES TO YOU', 150, 168)}
CSS = """@font-face{font-family:A;src:url(file://%s)}
*{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#000}
.bg{position:absolute;inset:0;background:url(file://%s/bear.png);background-size:1080px 1920px;filter:contrast(1.06) saturate(1.05)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 85%% 70%% at 50%% 42%%,transparent 55%%,rgba(0,0,0,.55));}
.low{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(transparent,rgba(0,0,0,.55))}
.h{position:absolute;right:40px;bottom:300px;text-align:right;font-family:A;line-height:.9;transform:skewX(-9deg);text-transform:uppercase}
.w{color:#fff;font-size:%dpx;-webkit-text-stroke:3px #000;text-shadow:0 10px 0 #000,0 14px 30px rgba(0,0,0,.8)}
.r{color:#ff1f1a;font-size:%dpx;-webkit-text-stroke:3px #000;text-shadow:0 12px 0 #000,0 16px 34px rgba(0,0,0,.85)}"""
pages = []
for k, (l1, l2, s1, s2) in V.items():
    open(f'{H}/cover_{k}.html', 'w').write(f"<html><head><style>{CSS % (ANTON, H, s1, s2)}</style></head><body><div class=bg></div><div class=vig></div><div class=low></div>"
                                           f"<div class=h><div class=w>{l1}</div><div class=r>{l2}</div></div></body></html>")
    pages.append([f'{H}/cover_{k}.html', f'{H}/cover_{k}.png'])
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [h,o] of %s){await p.goto('file://'+h);await p.waitForTimeout(500);await p.screenshot({path:o});}await b.close();})();""" % json.dumps(pages)
subprocess.run(['node', '-e', JS], check=True)
for k in V:
    os.system(f'ffmpeg -v error -y -i {H}/cover_{k}.png -q:v 2 {H}/cover_{k}.jpg')
