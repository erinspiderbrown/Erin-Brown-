"""Shot list for "Trackflation (national lists): Is Your PR Still Fast?" (RANK format, own look, full-screen only). Each shot: anchor key value. Anchor = a caption word in that part (word#2 = 2nd time it is said), or 0.
Value: photo -> subject centre x (0-1), video -> start time."""
import json,glob,os,re,subprocess
from PIL import Image
T={p['lab']:p for p in json.load(open('work/timeline.json'))}; WD=json.load(open('work/words_final.json')); CAP=json.load(open('captions.json'))
nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
PW={}; i=0
for l in sorted(CAP):
    n=len(CAP[l].split()); PW[l]=WD[i:i+n]; i+=n
assert i==len(WD),(i,len(WD))
IDX={}; BAD=[]
for f in glob.glob('../*/broll/*.jpg')+glob.glob('../*/broll/px_*.mp4')+glob.glob('../turkey-money/broll/v_*.mp4')+glob.glob('../flojo-super-spikes/broll/vid_*vertical.mp4'): IDX.setdefault(os.path.basename(f).rsplit('.',1)[0],f)
for f in glob.glob('broll/*'): IDX[os.path.basename(f).rsplit('.',1)[0]]=f
AL={'fridge':7525448,'hurd1':30997023,'hurd2':29996514,'hurd3':30997019,'hurd4':29996518,'cars':39445420,'key':7647330,'road1':15537744,'road2':33472428,'cph':32209107,'shovel':34679723,'fridge':7525448,'num1': 31229029, 'num2': 31229035, 'num3': 31229042, 'timer': 9944854, 'watch': 36124120, 'cones': 38997490, 'whistle': 6767306, 'woods': 29142354, 'xray': 7423724, 'hat': 27529435, 'foot1': 6479608, 'foot2': 34561859, 'race': 37253080, 'clock': 11267667, 'stairs': 16554272, 'laces': 35829195, 'lap': 5528007, 'lap2': 40123799, 'grass': 36527608, 'grass2': 39917136, 'ankle': 7986040, 'water': 36044316, 'sky': 39536271, 'sky2': 12222644, 'toilet': 7593981, 'laundry': 8453549, 'locker': 9145017, 'write': 8061108, 'write2': 7953576, 'sprint': 37264421, 'run': 32240945, 'trail': 36578163, 'trail2': 31673749, 'env': 7317430, 'hall': 15365449, 'notif': 7822022, 'texting': 9898435, 'ring': 8060394, 'lanes': 37612700, 'track2': 37612709, 'track3': 37612727, 'bus': 41368156, 'feet': 6892549, 'tubes': 8381266}
def find(k):
    if k in AL: k=str(AL[k])
    for n,c in enumerate(k.split('/')):      # a/b = use a when it is there, else b
        if c.isdigit(): c='px_'+c
        m=[x for x in IDX if x==c] or [x for x in IDX if x.endswith(c)] or [x for x in IDX if c in x]
        if len(m)==1: return IDX[m[0]],n
    BAD.append((k,m)); return next(iter(IDX.values())),0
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
        if 'gx_' in f or 'gs_' in f: d['z']=[1.0,1.0]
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
titles=[dict(t=q(l),dur=1.6,n=n,y=1030,name=nm,sub='TRACKFLATION, RANKED') for l,n,nm in [('C',10,'FIELD EVENTS'),('D',9,'4X4'),('E',8,'800'),('F',7,'4X1'),('G',6,'100'),('I',5,'TWO MILE'),('J',4,'400'),('L',3,'110 HURDLES'),('M',2,'200'),('O',1,'THE MILE')]]
X=lambda l,a,dur,v,lb,y=1175,size=112: dict(t=q(l,a),dur=dur,value=v,label=lb,y=y,size=size)     # checked facts he does not say; names only over the right person or over no person
stats=[X('B1','2010',1.5,'TOP 25 LISTS','TRACK & FIELD NEWS, 2010 AND 2026',size=96),X('C','exact',1.5,'7-4\u00bc','HIGH JUMP, 2010 AND 2026'),X('C','shot#2',1.5,'69-8\u00be','RYAN CROUSER, 2010'),X('C','discus',1.6,'208-10 \u2192 225-8','BEST HS DISCUS',size=96),
 X('D','second',1.5,'3:08.42','SERRA, 2010'),X('D','used',1.6,'10TH BEST TEAM','3:13.91 \u2192 3:11.28',size=92),X('E','best',1.5,'1:48.20','SEAN KRINIK, 2010'),X('E','17',1.5,'1:42.08','COOPER LUTKENHAUS, OSLO 2026'),X('F','year',1.6,'39.70','SERVITE, BEST IN 2026'),
 X('G','year',1.5,'10.44 \u2192 10.22','10TH FASTEST, 2010 VS 2026',size=104),X('H','wind',1.5,'+1.9','CAMDEN CAPEHART. LIMIT IS +2.0'),X('I','year',1.6,'10TH BEST TIME','8:57.4 \u2192 8:45.0',size=88),X('I','Remember',1.4,'JACKSON SPENCER','HERRIMAN, UTAH',size=88),X('J','year',1.5,'JAYDEN DELEON','44.47, WORLD U20 CHAMPS',size=92),X('J','beat',1.5,'44.62','QUINCY WILSON, 2ND PLACE'),
 X('L','top#2',1.5,'ZACCHAEUS BROCKS','12.98, MICHIGAN',size=80),X('M','race',1.5,'PREFONTAINE CLASSIC','JULY 4, 2026',size=76),X('O','ran',1.4,'4:04.38','LUKAS VERZBICAS, 2010'),X('O','top',1.7,'3:57.24','JACKSON SPENCER, JUNE 4, 2026'),X('P','1964',1.5,'JIM RYUN','THE FIRST ONE, 1964'),
 X('P','legend',1.3,'3:59.70','3RD PLACE, HOKA FESTIVAL OF MILES'),X('Q','year',1.4,'4:41.93','BEST GIRL IN 2010'),X('Q','one',1.4,'4:27.65','ELLERY LINCOLN, OREGON'),X('T','Olympic',1.7,'BRALON TAPLIN','44.45, RIO 2016 FINAL',size=88)]
t0=q('S','Take'); t1=round(T['S']['t1'],2); lists=[dict(t=t0,dur=round(t1-t0,2),title='10TH IN THE U.S.',y=330,x=130,step=110,times=[q('S',a) for a in ('Take','Take#2','Take#3','Almost','eight')],rows=[['100',' 10.44 \u2192 10.22'],['200',' 21.16 \u2192 20.65'],['400',' 47.10 \u2192 46.00'],['800',' 1:50.4 \u2192 1:48.6'],['Mile',' 4:08.5 \u2192 4:00.7']])]
e=T['U']['t1']+.7; lists.append(dict(t=round(e,2),dur=round(D-e,2),title='Your PR in 2026?',y=1010,card=True,times=[e+.3,e+.9],rows=[['A','Still fast'],['B','Rolled']]))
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
LC.update({'img_thompsonherah_brussels2017_vertical.jpg':('Arian Zwegers','CC BY 2.0'),'img_fraserpryce_brussels2013_vertical.jpg':('Arian Zwegers','CC BY 2.0'),'img_shericka_jackson_lausanne_vertical.jpg':('Quejaytee','CC BY-SA 4.0'),'img_jeffersonwooden_zurich2026_vertical.jpg':('Quejaytee','CC BY-SA 4.0'),'img_jeffersonwooden_zurich2026_vertical2.jpg':('Quejaytee','CC BY-SA 4.0'),'img_richardson_trials2021.jpg':('jenaragon94','CC BY 2.0')})
LC.update({'img_bolt_brussels2013_vertical.jpg':('Arian Zwegers','CC BY 2.0'),'img_bolt_2011.jpg':('Stephane Kempinaire','CC BY 3.0'),'img_vanniekerk_brussels2015_vertical.jpg':('Arian Zwegers','CC BY 2.0')})
for k,v in LC.items(): CR.setdefault(k,v)
SRC=[('gx_','ILLUSTRATION'),('gs_sheet','SOURCE: MUNRO, PLOS ONE 2022'),('gs_draw','SOURCE: WORLD ATHLETICS')]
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
json.dump(dict(audio='work/audio_final.wav',words=WD,duration=D,output='out/trackflation_v2_master.mp4',sfx_level=.08,accent=[176,46,34],crf=16,jobs=3,shots=sh,titles=titles,stats=stats,circles=[],bars=[],lists=lists,credits=credits),open('plan.json','w'),indent=1)
