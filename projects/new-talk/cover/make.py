import sys
def page(H):
    s = 1 if H==1920 else .75
    card_top = int(600*s) if H==1920 else 440
    return f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Arch;src:url(file:///home/user/Erin-Brown-/editor/assets/fonts/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:Unb;src:url(file:///home/user/Erin-Brown-/editor/assets/fonts/Unboundedwght.ttf);font-weight:200 900}}
html,body{{margin:0;width:1080px;height:{H}px;overflow:hidden;position:relative;background:#06122e}}
.bg{{position:absolute;inset:-30px;background:url(stadium.jpg) 50% 60%/cover;filter:blur(5px) saturate(1.35) brightness(1.0)}}
.tint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,30,120,.6) 0%,rgba(0,30,120,.15) 40%,rgba(0,20,90,.2) 62%,rgba(0,10,60,.7) 100%)}}
.chip{{position:absolute;left:60px;top:{int(80*s)}px;font-family:Arch;font-size:40px;color:#0b0b0b;background:#00f0ff;padding:10px 22px;transform:rotate(-3deg)}}
.num{{position:absolute;left:44px;top:{int(140*s)}px;font-family:Unb;font-weight:900;font-size:{int(330*s) if H==1920 else 240}px;line-height:1;color:#ff2bd6;letter-spacing:-10px;text-shadow:0 10px 40px rgba(0,0,40,.6)}}
.num i{{position:absolute;left:-10px;right:-20px;top:50%;height:{int(34*s)}px;background:#ffe500;transform:rotate(-8deg);box-shadow:0 6px 0 rgba(0,0,0,.35)}}
.card{{position:absolute;left:40px;top:{card_top}px;width:1000px;border:14px solid #fff;transform:rotate(-2.5deg);box-shadow:0 30px 60px rgba(0,0,30,.6)}}
.card img{{display:block;width:1000px}}
.ring{{position:absolute;left:740px;top:40px;width:250px;height:520px;border:9px solid #00f0ff;border-radius:50%;box-shadow:0 0 30px #00f0ff}}
.h{{position:absolute;left:50px;top:{card_top+720 if H==1920 else card_top+690}px;font-family:Unb;font-weight:900;font-size:{118 if H==1920 else 96}px;line-height:1.0;color:#fff;letter-spacing:-4px;text-shadow:0 8px 30px rgba(0,0,40,.7)}}
.h b{{color:#ffe500;font-weight:900}}
.pill{{position:absolute;left:50px;bottom:{70 if H==1920 else 40}px}}
.pill span{{display:inline-block;font-family:Unb;font-weight:900;font-size:{62 if H==1920 else 50}px;color:#0b0b0b;background:#ffe500;padding:16px 36px;transform:rotate(-2deg);box-shadow:8px 8px 0 #ff2bd6}}
.grain{{position:absolute;inset:0;opacity:.08;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
</style></head><body><div class=bg></div><div class=tint></div>
<div class=chip>BEN JOHNSON · SEOUL 1988</div>
<div class=num>9.79<i></i></div>
<div class=card><img src=race88.jpg><div class=ring></div></div>
<div class=h>THEN THEY<br><b>TOOK IT ALL.</b></div>
{'<div class=pill><span>WHY ONLY HIM?</span></div>' if H==1920 else ''}
<div class=grain></div></body></html>'''
open('cover.html','w').write(page(1920)); open('cover_3x4.html','w').write(page(1440))
