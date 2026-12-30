"""Every photo SI pages show, at the full size the page's own crop names, with nearby caption. si.py outdir url ..."""
import re,sys,subprocess,html,os,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
o=sys.argv[1]; os.makedirs(o,exist_ok=True); UA='Mozilla/5.0 (compatible; photo-research/1.0)'
def cu(u,f=None): return subprocess.run(['curl','-sSL','-m','25','-A',UA]+(['-o',f] if f else [])+[u],capture_output=True).stdout.decode(errors='ignore')
C={}
def page(u):
    s=html.unescape(cu(u)).replace('\\/','/').replace('\\u002F','/').replace('%2F','/'); r=[]
    for m in re.finditer(r'(https://images2\.minutemediacdn\.com/image/upload/)c_crop,([^/]*)/[^"\s]*?((?:v\d+/)?images/[\w/]+/(\w{20,}))',s):
        c=dict(re.findall(r'([wh])_(\d+)',m[2])); w,h=int(c.get('w',0)),int(c.get('h',0))
        if w*h>2e6: r.append((m[4],m[1],m[2],m[3],w,h))
    caps=re.findall(r'(?:alt|caption)="?:?"?([^"<>]{40,400})',s); return u,r,list(dict.fromkeys(caps))[:12]
with ThreadPoolExecutor(5) as e:
    for u,r,caps in e.map(page,sys.argv[2:]):
        print('==',u[24:110],len(r))
        for x in caps: print('   cap',x[:260])
        for k in r: C.setdefault(k[0],k+(u,))
def g(k):
    i,b,crop,p,w,h,u=k; f=f'{o}/{i}.jpg'
    W=min(w,3800); cu(f'{b}{"c_crop,"+crop}/c_fill,w_{W},f_jpg,q_90/{p}.jpg',f)
    try: z=Image.open(f).size
    except Exception: z='BAD'; os.path.exists(f) and os.remove(f)
    return i,(w,h),z,u[24:90]
with ThreadPoolExecutor(5) as e:
    for r in e.map(g,C.values()): print(*r)
json.dump({k:v for k,v in C.items()},open(f'{o}/m.json','w'))
