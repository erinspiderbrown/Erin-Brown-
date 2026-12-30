import json,re,glob,subprocess,sys,html
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='/tmp/claude-0/s/294193898190/scratchpad/ln/'
M={}
for f in glob.glob(S+'ap/m_*.json'): M.update(json.load(open(f)))
N=dict(hall_0='hall_overhead',hallb_0='hall_line',hallb_7='hall_flag',hallb_8='hall_floor',mj_4='mj_arms',mj_8='mj_clock',dg_0='tok21_200',dg_5='dg_smile',dg_6='dg_point',dg_7='dg_yell',dg_8='tok21_flag',eug_0='noah_rip',eug_5='noah_rip2',eug_6='noah_rip3',syd_0='syd_hands',syd_2='syd_run',syd_3='syd_line',syd_5='noah_tok25',sydb_4='syd_rain',sydb_5='syd_blocks',sydb_6='syd_flag',top24_7='hug24')
def g(a):
    k,n=a; u=M[k+'.jpg'][2]; w,h=Image.open(S+'ap/'+k+'.jpg').size; f=f'broll/ap_{n}.jpg'
    if h<1920:
        r=1.5; u=re.sub(r'w_\d+',f'w_{int(w*r)}',u,count=1); u=re.sub(r'h_\d+',f'h_{int(h*r)}',u,count=1)
        subprocess.run(['curl','-sSL','-m','40','-A','Mozilla/5.0 (compatible; photo-research/1.0)','-o',f,u])
    else: Image.open(S+'ap/'+k+'.jpg').save(f,quality=94)
    im=Image.open(f); z=im.size
    return n,z,'SMALL' if z[1]<1920 else 'ok'
with ThreadPoolExecutor(4) as e:
    for r in e.map(g,N.items()): print(*r)
json.dump({f'ap_{n}.jpg':dict(by='AP Photo',lic='',src=M[k+'.jpg'][2].split('?')[0]) for k,n in N.items()},open('broll/credits.json','w'),indent=1)
