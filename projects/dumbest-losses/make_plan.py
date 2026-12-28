"""Shot list for "I Ranked the Dumbest Ways to Lose a Race" (RANK style, own look). Each shot: anchor key value. Anchor = a caption word in that part (word#2 = 2nd time it is said), or seconds.
Value: photo -> subject centre x (0-1), video -> start time. Owner, Dec 28, 2026: no stock clips of random people, so B-roll is the athletes, the places, the redrawn sheets and objects only."""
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
    BAD.append((k,m)); return IDX['bd_w2'],0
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
        if '/bd_' in f or '/re_' in f or '/ph_' in f: d['z']=[1.0,1.02]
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
titles=[dict(t=q(l),dur=d,n=n,name=nm,sub='DUMBEST WAYS TO LOSE') for l,d,n,nm in [('03',1.9,10,'STOP BEFORE THE LINE'),('05',1.7,9,'FOLLOW THE MOTORCYCLE'),('07',1.6,8,"DON'T SIGN UP"),('09',1.9,7,'THE U.S. MEN + A BATON'),('11',1.8,6,"CAN'T COUNT LAPS"),('14',2.1,5,'ARMS UP AT MILE 26'),('16',1.6,4,'GRAB THE FLAG'),('18',1.6,3,'WAVE AT THE CROWD'),('20',1.9,2,'YOUR OWN TEAMMATE'),('22',1.8,1,'TAKE YOUR SHIRT OFF')]]
X=lambda l,a,dur,v,lb,y=1175,size=112: dict(t=q(l,a),dur=dur,value=v,label=lb,y=y,size=size)     # names and checked facts he does not say
stats=[X('03','medal',2.0,'ABEL MUTAI','LONDON 2012 BRONZE, STEEPLECHASE'),X('04','second',1.7,'IVÁN FERNÁNDEZ ANAYA','BURLADA, DECEMBER 2012'),X('05','Big',1.5,'VENICE MARATHON','OCTOBER 2017'),X('06','won',1.8,'EYOB FANIEL','WON IT IN 2:12:16'),
 X('07','This',1.7,'FAVOUR OFILI','NIGERIA'),X('07','Olympics',1.5,'PARIS 2024',"WOMEN'S 100M"),X('09','Last',1.5,'PARIS 2024','4X100M FINAL'),X('11','This',1.7,'HAGOS GEBRHIWET','LAUSANNE, JULY 2019'),X('12','finished',2.0,'13:09.59','THE WINNER RAN 13:00.56'),
 X('14','took',2.2,'0.95 SECONDS','2:43:13.51 TO 2:43:14.46'),X('16','bronze',1.7,'LAURA GARCÍA-CARO','ROME 2024, 20KM WALK'),X('16','homegirl',1.8,'LYUDMYLA OLYANOVSKA','TOOK THE BRONZE'),X('18','This',1.7,'TANGUY PEPIOT','PEPSI TEAM INVITATIONAL, 2015'),X('18','Washington',1.6,'MERON SIMON','3000M STEEPLECHASE'),
 X('19','Lost',2.0,'8:57.86','PEPIOT RAN 8:57.96'),X('20','World',1.6,'BEIJING 2015',"WOMEN'S 10,000M"),X('21','hundredths',1.8,'31:43.49','HUDDLE RAN 31:43.58'),X('22','This',1.8,'MAHIEDINE MEKHISSI','EUROPEAN CHAMPIONSHIPS, ZURICH 2014'),X('23','lose',1.7,'YOANN KOWAL','MOVED UP TO THE GOLD'),X('24','won',1.4,'3:45.60','EUROPEAN 1500M CHAMPION')]
e=q('25','A'); lists=[dict(t=e,dur=round(D-e,2),title='Which one is dumber?',y=470,card=True,times=[e+.25,q('25','Or')],rows=[['A','Take your shirt off'],['B','Your teammate gets you']])]
CR={}
for f in glob.glob('../*/broll/credits.json')+['broll/credits.json']:
    for k,v in json.load(open(f)).items(): CR[k]=(v['by'],v['lic'])
LC={'img_spikes_nike.jpg':('Santeri Viinamäki','CC BY-SA 4.0'),'wc_iten_gate.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_gate2.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_hill_ten.jpg':('Toby Tanser','CC BY-SA 3.0'),'wc_iten_keiyo_escarpment_v.jpg':('Dun Sang','CC BY-SA 4.0'),
 'wc_iten_trees_champions.jpg':('edskoch','CC BY 2.0'),'wc_iten_viewpoint.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_riftvalley_subukia.jpg':('Daniel Case','CC BY-SA 4.0'),'wc_kerio_valley.jpg':('Brian Rutto','CC BY-SA 4.0'),'wc_kipyegon_budapest2023_5000b.jpg':('filip bossuyt','CC BY 2.0'),'wc_stade_paris2024.jpg':('Rmpb','CC BY-SA 4.0')}
LC.update({'wc_athletics_paris2024_relay.jpg':('Indigo Nolan','CC BY 2.0'),'wc_kerley_relay_budapest2023.jpg':('Filip Bossuyt','CC BY 2.0'),'wc_simbine_relay_paris2024.jpg':('Daieuxetdailleurs','CC BY 4.0'),'img_bednarek_zurich2026_vertical.jpg':('Quejaytee','CC BY-SA 4.0'),'wc_usa4x400_gold_paris2024.jpg':('Citizen59','CC0')})
LC['wc_paris_olympics_20240802.jpg']=('Aschutz57','CC BY-SA 2.0')
for k,v in LC.items(): CR.setdefault(k,v)
SRC=[('bd_w','RTVE TELEDEPORTE'),('bd_j','PAC-12 NETWORK'),('bd_l','FRANCE TELEVISIONS'),('bd_m','FRANCE TELEVISIONS'),('bd_k4','GETTY IMAGES, VIA THE FUMBLE'),('bd_k5','GETTY IMAGES, VIA THE FUMBLE'),('bd_k','EUROSPORT'),('bd_d1','MARCA'),('bd_d','BFM'),('bd_v','EURONEWS'),('bd_o','BRUT'),('re_','RECREATION'),('ph_','VIDEO: JB, VIA DAILYMOTION'),('list_','ILLUSTRATION')]
credits=[]; miss=set()
for i,d in enumerate(sh):
    b=os.path.basename(d['src']); t1=sh[i+1]['t'] if i+1<len(sh) else D
    n=os.path.basename(d['src'])[:-4]; w=next((x for p,x in SRC if n.startswith(p)),None)
    if w: credits.append(dict(t0=d['t'],t1=t1,text=w,**({'y':1530} if n.startswith('list_') else {}))); continue
    if not b.endswith('.jpg'): continue
    if b not in CR: miss.add(b); continue
    credits.append(dict(t0=d['t'],t1=t1,text=f"{re.sub(' from .*|, Wikimedia.*','',CR[b][0])[:44]}, {CR[b][1]}".upper()))
print('no credit:',sorted(miss)); G=[round(b['t']-a['t'],2) for a,b in zip(sh,sh[1:]+[dict(t=D)])]
print(D,len(sh),'shots, mean',round(D/len(sh),2),'max',max(G),[(round(sh[i]['t'],1),g) for i,g in enumerate(G) if g>3],'| distinct',len(set(used)))
from collections import Counter; print(Counter(used).most_common(14))
json.dump(dict(audio='work/audio_final.wav',words=WD,duration=D,output='out/dumbest_losses_master.mp4',sfx_level=.08,accent=[15,92,63],crf=16,jobs=3,shots=sh,titles=titles,stats=stats,circles=[],bars=[],lists=lists,credits=credits),open('plan.json','w'),indent=1)
