import json,re,glob,subprocess,sys,html
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='/tmp/claude-0/s/294193898190/scratchpad/ln/'
M={}
for f in glob.glob(S+'ap2/m_*.json'): M.update(json.load(open(f)))
N=dict(b1_0='bolt_pose',b1_2='bolt_pose2',b1_3='bolt_talk',t1_0='par200_lanes',t1_7='noah_five',t1_8='noah_wheel',t2_0='noah_maskwave',t2_3='noah_bronze',t3_7='par200_side')
def g(a):
    k,n=a; u=M[k+'.jpg'][2]; w,h=Image.open(S+'ap2/'+k+'.jpg').size; f=f'broll/ap_{n}.jpg'
    if h<1920:
        r=1.5; u=re.sub(r'w_\d+',f'w_{int(w*r)}',u,count=1); u=re.sub(r'h_\d+',f'h_{int(h*r)}',u,count=1)
        subprocess.run(['curl','-sSL','-m','40','-A','Mozilla/5.0 (compatible; photo-research/1.0)','-o',f,u])
    else: Image.open(S+'ap2/'+k+'.jpg').save(f,quality=94)
    im=Image.open(f); z=im.size
    return n,z,'SMALL' if z[1]<1920 else 'ok'
with ThreadPoolExecutor(4) as e:
    for r in e.map(g,N.items()): print(*r)
C=json.load(open('broll/credits.json')); C.update({f'ap_{n}.jpg':dict(by='AP Photo',lic='',src=M[k+'.jpg'][2].split('?')[0]) for k,n in N.items()}); json.dump(C,open('broll/credits.json','w'),indent=1)
