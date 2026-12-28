"""Gallery grabber for ksl.com AP stories: small previews + contact sheet. ksl.py SHEET.jpg id id ..."""
import re,collections,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
UA='Mozilla/5.0 (compatible; photo-research/1.0)'; ids=sys.argv[2:]; os.makedirs('dl/ksl/im',exist_ok=True)
def page(i): return subprocess.run(['curl','-sSL','-m','25','-A',UA,'https://www.ksl.com/article/'+i],capture_output=True).stdout.decode(errors='ignore').replace('\\/','/')
with ThreadPoolExecutor(6) as e: P=dict(zip(ids,e.map(page,ids)))
D={i:set(re.findall(r'https://img\.ksl\.com/slc/\d+/\d+/\d+\.jpe?g',s)) for i,s in P.items()}
al=collections.Counter(u for l in D.values() for u in l); lim=max(2,len(ids)-1)
J=sorted({(u.split('/')[-1],u) for l in D.values() for u in l if al[u]<lim})
def g(j):
    o='dl/ksl/im/'+j[0]
    if not os.path.exists(o): subprocess.run(['curl','-sS','-m','40','-A',UA,'-o',o,j[1]])
    return o
with ThreadPoolExecutor(6) as e: F=list(e.map(g,J))
from PIL import Image,ImageDraw; Image.MAX_IMAGE_PIXELS=None
W=Image.new('RGB',(8*240,(len(F)+7)//8*190)); d=ImageDraw.Draw(W)
for i,f in enumerate(F):
    try: im=Image.open(f); s=im.size; im.draft('RGB',(480,360)); im=im.convert('RGB'); im.thumbnail((236,168)); W.paste(im,(i%8*240,i//8*190+16)); d.text((i%8*240+2,i//8*190+2),os.path.basename(f)+f' {s[0]}x{s[1]}',fill=(255,255,0))
    except Exception as x: print(f,x)
W.save(sys.argv[1]); print(len(F))
for i,s in P.items(): print(i,len(s),len(D[i]))
