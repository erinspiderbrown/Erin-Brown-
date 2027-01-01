"""Shot list for the passport-leak video (RANK style). Each shot: anchor key value. Anchor = a caption word in that part (word#2 = 2nd time it is said), or seconds.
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
for f in glob.glob('../*/broll/*.jpg')+glob.glob('gfx/*.png'): IDX.setdefault(os.path.basename(f).rsplit('.',1)[0],f)
for f in glob.glob('broll/*'): IDX[os.path.basename(f).rsplit('.',1)[0]]=f
def find(k):
    for n,c in enumerate(k.split('/')):      # a/b = use a when it is there, else b
        if c.isdigit(): c='px_'+c
        m=[x for x in IDX if x==c] or [x for x in IDX if x.endswith(c)] or [x for x in IDX if c in x]
        if len(m)==1: return IDX[m[0]],n
    BAD.append((k,m)); return IDX['sheetA_all'],0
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
        if 'sheet' in f or 'ruling' in f: d['z']=[1.0,1.05]
        sh.append(d); used.append(os.path.basename(f))
assert not BAD,'\n'.join(map(str,BAD))
D=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','work/audio_final.wav'],capture_output=True,text=True).stdout),2)
sh[0]['t']=0
for d in sh:
    if d['t']>0: d['t']=round(d['t']-.06,2)
CL=[(a,b) for a,b in zip(sh,sh[1:]) if b['t']-a['t']<=.35]; assert not CL,'\n'.join(map(str,CL))
q=lambda l,a='0': round(at(l,a)-.06,2)
titles=[dict(t=q(l),dur=d,n=n,name=nm) for l,d,n,nm in [('05',1.8,6,'MO FARAH'),('07',1.7,5,'SIFAN HASSAN'),('08',1.7,4,'EVAN JAGER'),('09',2.2,3,'HENRIK INGEBRIGTSEN'),('12',1.7,2,'GALEN RUPP'),('17',2.0,1,'ASBEL KIPROP')]]
X=lambda l,a,dur,v,lb,y=1080: dict(t=q(l,a),dur=dur,value=v,label=lb,y=y)
stats=[X('05','Olympic',1.6,'LONDON + RIO','5K AND 10K, 2012 AND 2016'),X('06','April',1.6,'APRIL 2016','THE FOLLOW-UP SHEET',620),X('07','Olympic',1.8,'TOKYO + PARIS','2021 AND 2024'),
 X('08','silver',1.7,'RIO 2016','3000M STEEPLECHASE, 8:04.28'),X('10','18',1.7,'OCT 2019','NORWAY MAKES PARENTS SIGN OFF'),
 X('15','20',1.7,'1 LITER','THE LIMIT WAS 50 ML'),X('16','trials',1.5,'FEB 29','2020 OLYMPIC TRIALS MARATHON'),X('17','titles',1.8,'WORLD 1500','2011, 2013, 2015'),
 X('20','best',1.7,'KENYA','BLOOD TESTS, 2016'),X('21','lab',2.0,'SEPT 2018','KENYA GETS ITS OWN BLOOD LAB'),X('22','people',1.6,'2011 STUDY','UP TO 12 WEEKS OF SMALL DOSES'),
 X('24','country',1.7,'RUSSIA','CASES SAT FROM 2011'),X('26','guilty',1.8,'SEPT 2020','4 YEARS, 2 OF THEM SUSPENDED')]
e=T['29']['t0']
lists=[dict(t=round(T['29']['t1']+.25,2),dur=round(D-T['29']['t1']-.25,2),title='STILL BELIEVE?',y=640,ty=200,step=230,x=300,times=[T['29']['t1']+.5,T['29']['t1']+1.1],rows=[['A','YES'],['B','NO']])]
CR={}
for f in glob.glob('../*/broll/credits.json')+['broll/credits.json']:
    for k,v in json.load(open(f)).items(): CR[k]=(v['by'],v['lic'])
LC={'img_spikes_nike.jpg':('Santeri Viinamäki','CC BY-SA 4.0'),'wc_iten_gate.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_gate2.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_iten_hill_ten.jpg':('Toby Tanser','CC BY-SA 3.0'),'wc_iten_keiyo_escarpment_v.jpg':('Dun Sang','CC BY-SA 4.0'),
 'wc_iten_trees_champions.jpg':('edskoch','CC BY 2.0'),'wc_iten_viewpoint.jpg':('Shadychiri','CC BY-SA 4.0'),'wc_riftvalley_subukia.jpg':('Daniel Case','CC BY-SA 4.0'),'wc_kerio_valley.jpg':('Brian Rutto','CC BY-SA 4.0'),'wc_kipyegon_budapest2023_5000b.jpg':('filip bossuyt','CC BY 2.0'),'wc_stade_paris2024.jpg':('Rmpb','CC BY-SA 4.0')}
for k,v in LC.items(): CR.setdefault(k,v)
credits=[]; miss=set()
for i,d in enumerate(sh):
    b=os.path.basename(d['src']); t1=sh[i+1]['t'] if i+1<len(sh) else D
    if 'sheet' in b: credits.append(dict(t0=d['t'],t1=t1,text='REDRAWN FROM THE LEAKED SHEET')); continue
    if 'ruling' in b: credits.append(dict(t0=d['t'],t1=t1,text='QUOTE FROM THE RULING, PAGE REDRAWN')); continue
    if not b.endswith('.jpg'): continue
    if b not in CR: miss.add(b); continue
    credits.append(dict(t0=d['t'],t1=t1,text=f"{re.sub(' from .*|, Wikimedia.*','',CR[b][0])[:44]}, {CR[b][1]}".upper()))
print('no credit:',sorted(miss)); G=[round(b['t']-a['t'],2) for a,b in zip(sh,sh[1:]+[dict(t=D)])]
print(D,len(sh),'shots, mean',round(D/len(sh),2),'max',max(G),[(round(sh[i]['t'],1),g) for i,g in enumerate(G) if g>3],'| distinct',len(set(used)))
from collections import Counter; print(Counter(used).most_common(14))
json.dump(dict(audio='work/audio_final.wav',words=WD,duration=D,output='out/passport_leak_master.mp4',sfx_level=.08,crf=16,jobs=3,shots=sh,titles=titles,stats=stats,circles=[],bars=[],lists=lists,credits=credits),open('plan.json','w'),indent=1)
