"""Every wp-content/original photo URL on a page, thumbnails' -WxH suffix removed, downloaded and measured. og.py outdir url..."""
import re,subprocess,sys,html,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
o=sys.argv[1]; os.makedirs(o,exist_ok=True); UA='Mozilla/5.0 (compatible; photo-research/1.0)'
def g(u): return html.unescape(subprocess.run(['curl','-sSL','-m','20','-A',UA,u],capture_output=True).stdout.decode(errors='ignore')).replace('\\/','/')
U=[]
with ThreadPoolExecutor(5) as e:
    for u,s in zip(sys.argv[2:],e.map(g,sys.argv[2:])):
        m=re.search(r'og:image"[^>]*content="([^"]+)',s) or re.search(r'content="([^"]+)"[^>]*og:image"',s)
        L=([m[1]] if m else [])+[x for x in re.findall(r'https?://[^"\'\s<>()\\,]+?\.(?:jpe?g|webp)',s) if re.search(r'camp|hibb|stona|shot|jaydon|afp|triple|2026/0[4-9]|2025/06',x,re.I)][:40]
        print('==',u[:90],m and m[1][:200]); U+=[(re.sub(r'-\d+x\d+(?=\.\w+$)','',x)) for x in L]
U=list(dict.fromkeys(U))[:60]
def d(t):
    i,u=t; f=f'{o}/{i}.jpg'; subprocess.run(['curl','-sSL','-m','25','-A',UA,'-o',f,u])
    try: s=Image.open(f).size
    except Exception: return
    if min(s)<1000: os.remove(f); return i,s,u[-90:],'x'
    return i,s,u[-120:]
with ThreadPoolExecutor(5) as e:
    for r in e.map(d,enumerate(U)):
        if r: print(r)
print(len(U),'tried')
