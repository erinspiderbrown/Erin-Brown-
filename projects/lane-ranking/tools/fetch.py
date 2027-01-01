"""Download finished ElevenLabs takes from saved run-status files into voice_yt/raw/<part>_tN.mp3 and music/. usage: fetch.py status.txt ..."""
import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('parts_yt.json')); idx='voice_yt/gens.json'; G=json.load(open(idx)) if os.path.exists(idx) else {}; J=[]
for f in sys.argv[1:]:
    d=json.load(open(f)); print(d['status_counts']); L={g['generation_id']:g['download_url'] for g in d['generation_links']}
    for m in d['generations']:
        g=m['id']
        if g in G or g not in L: continue
        if 'music' in m['model_id']: n=f"music/M{1+sum(v.startswith('music') for v in G.values())}.mp3"
        else:
            k=m['prompt'].split('] ',1)[1][:60]; lab=next((l for l,t in P.items() if t.split('] ',1)[1].startswith(k)),'X'); n=f"voice_yt/raw/{lab}_t{1+sum(v.startswith(f'voice_yt/raw/{lab}_') for v in G.values())}.mp3"
        G[g]=n; J.append((L[g],n))
def dl(j): return j[1],subprocess.run(['curl','-sSf','-m','50','-o',j[1],j[0]],capture_output=True,text=True)
with ThreadPoolExecutor(6) as ex:
    for n,r in ex.map(dl,J):
        if r.returncode: print('FAIL',n,r.stderr)
json.dump(G,open(idx,'w'),indent=0); print(len(G))
