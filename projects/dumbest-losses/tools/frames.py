"""Preview: render one mid-shot frame per shot straight from plan.json through rank.py's own frame code. usage: frames.py out_prefix [shot,numbers,only]"""
import sys,os,json,subprocess
sys.path.insert(0,'../../editor'); import rank
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
P=json.load(open('plan.json')); sh=P['shots']; D=P['duration']; PH=rank.phrases(P['words']); T=[x['t'] for x in P['titles']]
def one(i):
    a=sh[i]['t']; b=sh[i+1]['t'] if i+1<len(sh) else D; t=round(min(a+(b-a)*.72,b-.1)*30)/30; o=f'work/pv/{i:03d}.mp4'
    r=subprocess.run([sys.executable,'-c',f"import sys,json;sys.path.insert(0,'../../editor');import rank;P=json.load(open('plan.json'));s=P['shots'][{i}];s['ss']=s.get('ss',0)+{t-a};s['t']={t};P['shots']=[x for j,x in enumerate(P['shots']) if j<={i}+1 and j>={i}];rank.frames(P,rank.phrases(P['words']),[x['t'] for x in P['titles']],{t},{t}+.034,'{o}')"],capture_output=True,text=True)
    j=o[:-3]+'jpg'; subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-frames:v','1','-vf','scale=216:-2',j]); return i,t,r.returncode,r.stderr[-300:]
if __name__=='__main__':
    os.makedirs('work/pv',exist_ok=True)
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(sh))))
    for r in R:
        if r[2]: print(r)
    n=45
    for k in range(0,len(R),n):
        S=Image.new('RGB',(9*220,5*400)); d=ImageDraw.Draw(S)
        for q,r in enumerate(R[k:k+n]):
            f=f'work/pv/{r[0]:03d}.jpg'
            if os.path.exists(f): S.paste(Image.open(f),(q%9*220,q//9*400+14))
            d.text((q%9*220,q//9*400+1),f'{r[0]} {r[1]:.1f} {os.path.basename(sh[r[0]]["src"])[:24]}',fill=(255,255,0))
        S.save(f'{sys.argv[1]}{k//n}.jpg',quality=85)
    print(len(R))
