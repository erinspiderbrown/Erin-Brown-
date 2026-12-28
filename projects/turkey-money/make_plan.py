"""Shot list for "Turkey Offered Them $300,000 to Quit Their Country" (RANK format, own look, full-screen only). Each shot: anchor key value. Anchor = a caption word in that part (word#2 = 2nd time it is said), or 0.
Value: photo -> subject centre x (0-1), video -> start time. B-roll is the athletes, the places and objects only."""
import json,glob,os,re,subprocess
from PIL import Image
T={p['lab']:p for p in json.load(open('work/timeline.json'))}; WD=json.load(open('work/words_final.json')); CAP=json.load(open('captions.json'))
nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
PW={}; i=0
for l in sorted(CAP):
    n=len(CAP[l].split()); PW[l]=WD[i:i+n]; i+=n
assert i==len(WD),(i,len(WD))
IDX={}; BAD=[]
for f in glob.glob('../*/broll/*.jpg')+glob.glob('../*/broll/px_*.mp4')+glob.glob('gfx/*.png')+glob.glob('gfx/*.mp4'): IDX.setdefault(os.path.basename(f).rsplit('.',1)[0],f)
for f in glob.glob('broll/*'): IDX[os.path.basename(f).rsplit('.',1)[0]]=f
def find(k):
    for n,c in enumerate(k.split('/')):      # a/b = use a when it is there, else b
        if c.isdigit(): c='px_'+c
        m=[x for x in IDX if x==c] or [x for x in IDX if x.endswith(c)] or [x for x in IDX if c in x]
        if len(m)==1: return IDX[m[0]],n
    BAD.append((k,m)); return IDX['st_flag'],0
def at(l,a):
    if re.fullmatch(r'[\d.]+s?',a) and not a.endswith('s'): return T[l]['t0']+float(a) if '.' in a or a=='0' else word(l,a)
    return word(l,a)
def word(l,a):
    a,_,n=a.partition('#'); h=[w for w in PW[l] if nz(w['w'])==nz(a)]
    if len(h)<int(n or 1): BAD.append((l,a,[w['w'] for w in PW[l]])); return T[l]['t0']
    return h[int(n or 1)-1]['s']
S=open('shots.txt').read()
sh=[]; used=[]
for ln in S.strip().splitlines():
    if ln.startswith('#') or not ln.strip(): continue
    lab,*xs=[x.strip() for x in ln.split('|')]
    for x in xs:
        o,k,v=x.split(); f,n=find(k); v=(v.split('/')*2)[n]; d=dict(t=round(at(lab,o),2),src=f)
        if not f.endswith('.mp4'):
            im=Image.open(f); r=max(1080/im.width,1920/im.height); w=im.width*r; d['focus']=[round(min(1,max(0,(float(v)*w-540)/max(1,w-1080))),3) if w>1081 else .5,.35]
        else: d['ss']=float(v)
        if 'gx_' in f: d['z']=[1.0,1.0]
        if '/ct_' in f: d['z']=[1.0,1.03]; d['cap_y']=610 if 'polo' not in f and 'head' not in f else 560 if 'polo' in f else 490
        sh.append(d); used.append(os.path.basename(f))
assert not BAD,'\n'.join(map(str,BAD))
D=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','work/audio_final.wav'],capture_output=True,text=True).stdout),2)
sh[0]['t']=0
for d in sh:
    if d['t']>0: d['t']=round(d['t']-.06,2)
CL=[(a,b) for a,b in zip(sh,sh[1:]) if b['t']-a['t']<=.35]; assert not CL,'\n'.join(map(str,CL))
DU={}
for a,b in zip(sh,sh[1:]+[dict(t=D)]):       # no clip may run out before its shot ends
    if 'ss' in a:
        f=a['src']; DU[f]=DU.get(f) or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
        if a['ss']+b['t']-a['t']>DU[f]+.02: print('RUNS OUT',a['t'],round(b['t']-a['t'],2),f,a['ss'],DU[f])
q=lambda l,a='0': round(at(l,a)-.06,2)
titles=[]
X=lambda l,a,dur,v,lb,y=1175,size=112: dict(t=q(l,a),dur=dur,value=v,label=lb,y=y,size=size)     # names and checked facts he does not say
stats=[X('02','dude',1.9,'RAJINDRA CAMPBELL','SHOT PUT, JAMAICA'),X('03','zero',2.0,'8 MEDALS','3 SILVER, 5 BRONZE'),X('05','Olympic',1.9,'ROJÉ STONA','PARIS 2024 GOLD, DISCUS'),X('05','Wayne',2.1,'WAYNE PINNOCK','PARIS 2024 SILVER, LONG JUMP'),X('05','Campbell',2.1,'RAJINDRA CAMPBELL','PARIS 2024 BRONZE, SHOT PUT'),
 X('06','0',2.2,'JAYDON HIBBERT','TRIPLE JUMP'),X('07','one',1.8,'BRIGID KOSGEI','2:14:04, WORLD RECORD 2019'),X('07','Nigerian',2.0,'FAVOUR OFILI','NIGERIA'),X('08','0',1.9,'SOPHIA YAKUSHINA','HEPTATHLON'),X('09','man',1.8,'ÖNDER ÖZBİLEN','SPOKE TO AFP'),
 X('14','40',2.0,"CAMPBELL'S CLAIM",'ABOUT HIS FEDERATION'),X('15','worlds',1.3,'BUDAPEST 2023','SILVER'),X('15','Olympics',1.4,'PARIS 2024','SILVER'),X('21','0',1.6,'APRIL 16, 2026','THE DECISION'),X('23','gold',2.0,'WINFRED YAVI','PARIS 2024 GOLD, BAHRAIN'),X('23','man',2.2,'RAMIL GULIYEV','LONDON 2017, RAN FOR AZERBAIJAN'),X('24','0',2.0,'AMSTERDAM 2016','EUROPEAN CHAMPIONSHIPS'),
 X('26','president',2.0,'SEBASTIAN COE','WORLD ATHLETICS'),X('27','world',1.6,'TOKYO 2025','WORLD CHAMPIONSHIPS'),X('29','2308',2.2,'4TH ALL TIME','BRUSSELS, SEPTEMBER 2026'),X('30','0',1.6,'JULY 2026','SIGNED WITH NIKE')]
e=q('35','takin'+"'"); lists=[dict(t=e,dur=round(D-e,2),title='$300,000 or your country?',y=470,card=True,times=[e+.2,q('35','stayin'+"'")],rows=[['A','Take the money'],['B','Stay home']])]
for x in stats:
    k=max(i for i,d in enumerate(sh) if d['t']<=x['t']+.1); n=sh[k+1]['t'] if k+1<len(sh) else D
    if 'cap_y' in sh[k]: x['y']=300; x['dur']=round(min(x['dur'],n-x['t']),2) if n-x['t']>.7 else x['dur']
CR={}
for f in glob.glob('../*/broll/credits.json')+['broll/credits.json']:
    for k,v in json.load(open(f)).items(): CR[k]=(v['by'],v.get('lic',''))
LC={'img_spikes_nike.jpg':('Santeri Viinamäki','CC BY-SA 4.0'),'wc_iten_gate.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_gate2.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_hill_ten.jpg':('Toby Tanser','CC BY-SA 3.0'),'wc_iten_keiyo_escarpment_v.jpg':('Dun Sang','CC BY-SA 4.0'),
 'wc_iten_trees_champions.jpg':('edskoch','CC BY 2.0'),'wc_iten_viewpoint.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_riftvalley_subukia.jpg':('Daniel Case','CC BY-SA 4.0'),'wc_kerio_valley.jpg':('Brian Rutto','CC BY-SA 4.0'),'wc_kipyegon_budapest2023_5000b.jpg':('filip bossuyt','CC BY 2.0'),'wc_stade_paris2024.jpg':('Rmpb','CC BY-SA 4.0')}
LC.update({'wc_athletics_paris2024_relay.jpg':('Indigo Nolan','CC BY 2.0'),'wc_kerley_relay_budapest2023.jpg':('Filip Bossuyt','CC BY 2.0'),'wc_simbine_relay_paris2024.jpg':('Daieuxetdailleurs','CC BY 4.0'),'img_bednarek_zurich2026_vertical.jpg':('Quejaytee','CC BY-SA 4.0'),'wc_usa4x400_gold_paris2024.jpg':('Citizen59','CC0')})
LC['wc_paris_olympics_20240802.jpg']=('Aschutz57','CC BY-SA 2.0')
for k,v in LC.items(): CR.setdefault(k,v)
SRC=[('gx_','ILLUSTRATION')]
credits=[]; miss=set()
for i,d in enumerate(sh):
    b=os.path.basename(d['src']); t1=sh[i+1]['t'] if i+1<len(sh) else D
    n=os.path.basename(d['src'])[:-4]; w=next((x for p,x in SRC if n.startswith(p)),None)
    if w: credits.append(dict(t0=d['t'],t1=t1,text=w,**({'y':1560} if n.startswith('gx_') else {}))); continue
    if not b.endswith('.jpg'): continue
    if b not in CR: miss.add(b); continue
    credits.append(dict(t0=d['t'],t1=t1,text=', '.join(x for x in (re.sub(' from .*|, Wikimedia.*','',CR[b][0])[:44],CR[b][1]) if x).upper()))
print('no credit:',sorted(miss)); G=[round(b['t']-a['t'],2) for a,b in zip(sh,sh[1:]+[dict(t=D)])]
print(D,len(sh),'shots, mean',round(D/len(sh),2),'max',max(G),[(round(sh[i]['t'],1),g) for i,g in enumerate(G) if g>3],'| distinct',len(set(used)))
from collections import Counter; print(Counter(used).most_common(14))
json.dump(dict(audio='work/audio_final.wav',words=WD,duration=D,output='out/turkey_money_master.mp4',sfx_level=.08,accent=[15,92,63],crf=16,jobs=3,shots=sh,titles=titles,stats=stats,circles=[],bars=[],lists=lists,credits=credits),open('plan.json','w'),indent=1)
