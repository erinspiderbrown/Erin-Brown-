"""Ask the AP image host for the photo's own larger size (c_lfill never enlarges) for every photo under 1920 high."""
import json,re,glob,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
C=json.load(open('broll/credits.json'))
def g(f):
    n=os.path.basename(f); w,h=Image.open(f).size; u=C.get(n,{}).get('src','')
    if h>=1920 or 'bc.gmg.io' not in u: return None
    u=re.sub(r'w_\d+',f'w_{round(w*1.52)}',u); u=re.sub(r'h_\d+',f'h_{round(h*1.52)}',u); t='work/big_'+n
    subprocess.run(['curl','-sSL','-m','45','-A','Mozilla/5.0 (compatible; photo-research/1.0)','-o',t,u])
    try: im=Image.open(t).convert('RGB')
    except Exception as e: return n,'bad'
    if im.height>=1920: im.save(f,quality=95); C[n]['src']=u
    os.remove(t); return n,(w,h),im.size
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,glob.glob('broll/*.jpg')):
        if r: print(*r)
json.dump(C,open('broll/credits.json','w'),indent=1)
