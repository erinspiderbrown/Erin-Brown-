"""Download finished ElevenLabs takes named by saved run-status JSON files into vo_c/raw/<label>_tN.mp3 (existing takes kept)."""
import json,sys,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('parts_c.json')); inv={v:k for k,v in P.items()}
idx='vo_c/gens.json'; G=json.load(open(idx)) if os.path.exists(idx) else {}
jobs=[]
for f in sys.argv[1:]:
    d=json.load(open(f)); print(f[-20:],d.get('status_counts'))
    for m in d.get('media',[]):
        lab=inv.get(m['prompt'].split('] ',1)[1]); g=m['generation_id']
        if not lab: print('no label',m['prompt'][110:170]); continue
        if g in G: continue
        n=1+sum(1 for v in G.values() if v.rsplit('_t',1)[0]==lab); G[g]=f'{lab}_t{n}'; jobs.append((m['master_url'],G[g]))
def dl(j):
    r=subprocess.run(['curl','-sSf','-m','40','-o',f'vo_c/raw/{j[1]}.mp3',j[0]],capture_output=True,text=True); return j[1],r.returncode,r.stderr
with ThreadPoolExecutor(6) as ex:
    for n,c,e in ex.map(dl,jobs):
        if c: print('FAIL',n,e)
json.dump(G,open(idx,'w'),indent=0)
have=set(v.rsplit('_t',1)[0] for v in G.values()); print(len(G),'takes; short:',[k for k in P if sum(v.rsplit('_t',1)[0]==k for v in G.values())<2])
