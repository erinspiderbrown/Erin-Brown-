"""Photos on article pages, ranked by real size. art.py outdir label=url ...   Keeps files with height >= 1300."""
import re,subprocess,sys,html,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
o=sys.argv[1]; os.makedirs(o,exist_ok=True); UA='Mozilla/5.0 (compatible; photo-research/1.0)'
def big(x):
    x=re.sub(r'-\d+x\d+(?=\.\w+$)','',x)
    x=re.sub(r'(dims4/[^?]*?)resize/\d+x\d+[!%A-Z0-9]*/','\\1',x); x=re.sub(r'\?(w|width|resize|quality|fit|h|crop|auto|ve|tl)=.*$','',x) if not re.search('dims4|foxnews',x) else x
    x=re.sub(r'/t_[^/]+(/|(?=,))','/t_fit-3000w\\1',x) if 'nbcnews' in x else x
    return x
def one(a):
    l,u=a.split('=',1); r=subprocess.run(['curl','-sSL','-m','20','-w','%{http_code}','-A',UA,u],capture_output=True); s=html.unescape(r.stdout.decode(errors='ignore')).replace('\\/','/').replace('\\u002F','/')
    m=re.findall(r'og:image"[^>]*content="([^"]+)|content="([^"]+)"[^>]*og:image"',s); L=[x or y for x,y in m]+[x for x in re.findall(r'https?://[^"\'\s<>()\\]+?\.(?:jpe?g|webp|png)(?:\?[^"\'\s<>()\\,]*)?',s) if not re.search('logo|icon|avatar|sponsor|pixel|flag|author|headshot',x,re.I)]
    out=[f'== {l} {s[-3:]} {len(L)}']; seen=set()
    for x in L[:30]:
        x=big(x)
        if x in seen or len(seen)>11: continue
        seen.add(x); f=f'{o}/{l}_{len(seen)}.jpg'; subprocess.run(['curl','-sSL','-m','20','-A',UA,'-o',f,x],capture_output=True)
        try: im=Image.open(f); z=im.size
        except Exception: os.path.exists(f) and os.remove(f); continue
        if z[1]<1200: os.remove(f); 
        out.append(f'  {"KEEP" if z[1]>=1200 else "small"} {f.split("/")[-1]} {z} {x[-90:]}')
    return '\n'.join(out)
with ThreadPoolExecutor(6) as e:
    for r in e.map(one,sys.argv[2:]): print(r,flush=True)
