"""Largest AP photo files on WTOP / Graham Media article pages, with alt text. ap.py outdir label=url ..."""
import re,subprocess,sys,html,os,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
o=sys.argv[1]; os.makedirs(o,exist_ok=True); UA='Mozilla/5.0 (compatible; photo-research/1.0)'
def cu(u,f=None): return subprocess.run(['curl','-sSL','-m','30','-A',UA]+(['-o',f] if f else [])+[u],capture_output=True).stdout
def one(a):
    l,u=a.split('=',1); s=html.unescape(cu(u).decode(errors='ignore')).replace('\\/','/').replace('\\u002F','/'); C={}
    if 'wtop.com' in u:
        for m in re.finditer(r'https://wtop\.com/wp-content/uploads/(\d{4}/\d\d)/([^"\'\s,<>]+?)(?:-\d+x\d+|-scaled)?(\.(?:jpe?g))',s):
            k=f'https://wtop.com/wp-content/uploads/{m[1]}/{m[2]}{m[3]}'; t=re.search(r'alt="([^"]*)"',s[max(0,m.start()-600):m.end()+600]); C.setdefault(k,t[1] if t else '')
        ym=re.search(r'/(20\d\d/\d\d)/',u)[1]; C={k:v for k,v in C.items() if ym in k and not re.search('Getty|sponsor|banner|logo|headshot',k,re.I)}
    else:
        R={}
        for m in re.finditer(r'https?://[^"\'\s<>]+?/media/gmg/([A-Z0-9]{26})\.jpe?g[^"\'\s<>]*',s):
            w=re.search(r'w_(\d+)',m[0]); w=int(w[1]) if w else 0
            if w>=R.get(m[1],(0,))[0]: R[m[1]]=(w,m[0].rstrip(',')) 
        for k,(w,x) in list(R.items())[:9]:
            i=s.find(k); t=re.findall(r'"(?:caption|alt|description|subtitle)":"([^"]{20,300})',s[max(0,i-1500):i+1500]); C[x]=(t or [''])[0]
    r=[]
    for n,(x,t) in enumerate(list(C.items())[:9]):
        f=f'{o}/{l}_{n}.jpg'; cu(x,f)
        try: z=Image.open(f).size
        except Exception: os.path.exists(f) and os.remove(f); continue
        if z[1]<1200: os.remove(f); continue
        r.append((os.path.basename(f),z,t[:200],x))
    return l,len(C),r
M={}
with ThreadPoolExecutor(6) as e:
    for l,n,r in e.map(one,sys.argv[2:]):
        print('==',l,n)
        for x in r: M[x[0]]=x[1:]; print('  ',x[0],x[1],x[2][:170],flush=True)
json.dump(M,open(f'{o}/m_{sys.argv[2].split("=")[0]}.json','w'))
