"""Shot list for the pain ranking (RANK style). Offsets are seconds from the start of each voice part. 2nd value: photo -> subject centre x (0-1), video -> start time."""
import json,glob,os
from PIL import Image
import subprocess
T={p['lab']:p for p in json.load(open('work/timeline.json'))}; WD=json.load(open('work/words_final.json'))
IDX={}; BAD=[]
for f in [x for x in glob.glob('../*/broll/*.jpg')+glob.glob('../*/broll/*.mp4')+glob.glob('../400m-body/clips/*.mp4')+glob.glob('../reaction-time/clips/n*.mp4')]:
    k=os.path.basename(f).rsplit('.',1)[0]; IDX.setdefault(k,f)
for f in glob.glob('broll/*'): IDX[os.path.basename(f).rsplit('.',1)[0]]=f
def find(k):
    if k.isdigit(): k='px_'+k
    m=[x for x in IDX if x==k] or [x for x in IDX if x.endswith(k)] or [x for x in IDX if k in x]
    if len(m)!=1: BAD.append((k,m)); return IDX['px_6631154']
    return IDX[m[0]]
S='''
00a | 0 s8_collapse 2.4 | 1.2 paris2024_100m_women_vertical .5 | 2.7 37264419 7.6 | 3.9 bor_rio_28974473681 .55 | 4.9 WKBO3597 .5 | 5.4 kebinatshipi_tokyo2025 .5 | 6.5 rudisha_london2012 .5 | 7.3 WKBO3651 .6
01a | 0 shotput_istaf2019 .5 | 1.6 discus_matembe .5 | 2.9 shotput_istanbul2023 .6 | 4.2 hammer_rogers2023b .5
01b | 0 Athletics_539133 .53 | 1.8 31229036 2 | 3.2 31229031 .2 | 4.6 Athletics_539133 .56 | 6.7 30352920 4 | 8.1 41679036 6 | 9.4 41679036 1 | 11.0 41679036 9 | 11.7 30352920 8
01c | 0 discus_rsa .5 | 1.6 wc_shotput_mafogang_v .5 | 2.8 31229030 7
02a | 0 lyles_paris2024_a .45 | 2.3 thompson_paris2024_b .5 | 3.4 seville_paris2024 .4 | 4.6 thompson_paris2024_a .4 | 6.2 lyles_paris2024_b .55 | 7.7 6388409 1 | 9.2 thompson_paris2024_a .45 | 10.5 6388409 4.2
03a | 0 lyles_xie .4 | 2.4 bednarek_zurich .5 | 3.7 37264421 2 | 4.9 32240945 9 | 6.0 tebogo_paris2024 .4 | 6.9 37264419 5.5 | 7.6 9945022 0
03b | 0 lyles_paris2024_c .5 | 1.1 lyles_paris2024_b .5 | 2.6 tebogo_greene .6 | 3.8 lyles_usatf2019 .3 | 5.2 29241126 2 | 6.4 lyles_paris2024_c .45 | 7.8 6520246 7
03c | 0 32067871 3 | 1.2 36109130 9 | 2.5 kerley_usaindoor .5 | 3.2 7673610 2
04a | 0 Final_2012_Olympics_4 .5 | 1.8 cheptegei_budapest .6 | 3.4 kipyegon_budapest2023_5000b .3
04b | 0 6631154 3 | 1.3 8381266 2 | 2.8 cheptegei_goldcoast .65 | 4.0 6631154 8 | 5.6 kipyegon_budapest2023_5000b .7 | 6.9 Final_2012_Olympics_3 .45
04c | 0 Final_2012_Olympics_2 .4 | 1.7 Final_2012_Olympics_4 .3 | 3.1 Farah_celebrates_10000_m_1 .5 | 5.1 s8_collapse 3 | 6.0 37264419 8 | 6.8 41368156 3 
05a | 0 11123558 2 | 1.5 kipyegon_budapest2023_1500 .5 | 2.9 HockerNur .5 | 4.4 Arkansas .6
05b | 0 WKB2023_2665 .8 | 1.5 paris1500_02 .75 | 2.9 paris1500_06 .75 | 4.3 WKBO3604 .7 | 5.8 paris1500_05 .7
05c | 0 WKB2023_2665 .72 | 1.6 WKBO3597 .55 | 3.0 hocker_zurich_02 .7 | 4.1 paris1500_01 .4 | 5.9 hocker_zurich_01 .5 | 7.2 kipyegon_paris2024_1500final .55 | 8.2 37264419 7
06a | 0 steeple_rio2016_final .75 | 3.0 bor_rio_28764418450 .4 | 4.3 Heats3000mSteepleRio2016_004 .5 | 6.1 Benard_Keter .48 | 7.5 bor_rio_28432947363 .4 | 8.8 bor_rio_28974473681 .7 | 10.4 Benard_Keter .35 | 11.7 29996518 .3 | 12.7 bor_rio_29050875765 .55 | 13.9 bor_rio_28974472321 .35
06c | 0 steeple_rio2016_final .5 | 2.4 Heats3000mSteepleRio2016_005 .4 | 4.2 6688197 4 | 5.7 6520442 5 | 6.8 6520442 9 | 7.9 6520246 9 | 9.0 steeple_rio2016_heat .5 | 10.4 bor_rio_28764418450 .55
07a | 0 37737708 2 | 1.9 Callum_Hawkins*5033 .65 | 3.2 Callum_Hawkins*5031 .52 | 5.5 kenyan_marathoner .5 | 7.1 2016_London_Marathon .7 | 8.3 Callum_Hawkins*5031 .5
07b | 0 37467577 2 | 1.1 kiptum_chicago .45 | 2.1 37467577 8 | 3.3 radcliffe_berlin2011_v .5 | 4.9 kipchoge_berlin .5 | 6.1 20427895 2 | 7.6 8484855 3 | 9.0 7263153 5 | 10.4 20427895 8 | 11.4 37737708 6
08a | 0 rudisha_london2012 .5 | 1.9 werro_euro2026_800final3 .5 | 3.3 s3_blocks 3.5 | 4.2 rudisha_heusden .5 | 6.2 rudisha_london2012 .45 | 8.3 37253080 1 | 9.6 37253080 4 | 10.4 werro_tokyo2025 .45 | 11.4 wanyonyi .5
08c | 0 werro_euro2026_800final3 .6 | 1.3 6892549 1 | 2.7 35808808 3 | 3.9 werro_tokyo2025 .7 | 4.9 s5_heartlungs 2.5 | 6.9 s5_heartlungs 4 | 8.4 7673610 5 | 9.6 werro_euro2026_800final1 .55
09a | 0 30997023 .3 | 2.6 9898435 1 | 4.1 9898435 5 | 5.2 dossantos_wr_09 .47 | 6.6 37264419 7 | 7.7 WKBO3651 .45 | 9.2 Bislett_Games_2024_400_meter_hekk_menn_5 .35 | 10.1 mclaughlin_mtsac .5
09b | 0 WKBO3651 .5 | 1.4 29996514 3.5 | 2.7 30352920 12 | 4.2 Bislett_Games_2024_400_meter_hekk_menn_5 .77 | 5.6 WKBO3651 .62 | 7.6 dossantos_wr_08 .3 | 9.4 s7_nerves 3 | 10.3 WKBO3651 .68
09c | 0 dossantos_wr_08 .5 | 1.7 dossantos_wr_05 .5 | 3.4 dossantos_wr_04 .5 | 4.6 37264421 2.5 | 6.0 32240945 8 | 7.4 dossantos_wr_01 .6
10a | 0 36109138 6 | 1.3 9898435 3 | 2.3 finish_kalevan .5 | 3.5 9898435 7
11a | 0 paulino_bislett2024_400 .17 | 2.6 32067871 5 | 4.2 37264421 3 | 5.4 felix_2021 .5 | 6.6 kebinatshipi_tokyo2025 .5
11b | 0 6631154 2 | 1.5 8381266 4 | 2.7 kerley_usaindoor .55 | 3.7 6631154 6 | 5.0 dossantos_wr_09 .5 | 5.9 8381266 1
11c | 0 8381266 2 | 1.4 6631154 1 | 3.0 kebinatshipi_tokyo2025 .5
11d | 0 WKBO3651 .4 | 1.3 30997020 1 | 2.7 mclaughlin_usa4x400 .5 | 3.7 kerley_usaindoor .5 | 5.0 31229029 1 | 6.1 s3_blocks 4 | 7.4 athletics_paris2024_vert .5
11e | 0 vanniekerk_brussels .5 | 1.7 37264421 1.5 | 2.9 31229029 1 | 4.1 vanniekerk_brussels .45 | 5.3 37264419 8 | 7.0 6520442 4 | 8.2 6520246 6.5 | 9.5 vanniekerk_brussels .55
11f | 0 35829195 1 | 1.2 32240945 9 | 2.4 s8_collapse 3.5 | 3.4 34479229 .6 | 4.6 32731604 2 | 5.2 s10_bearend 4
11g | 0 37612700 2 | 1.6 dossantos_wr_09 .5 | 2.9 rudisha_london2012 .45 | 4.0 paulino_bislett2024_400 .17 | 6.1 kebinatshipi_tokyo2025 .5 | 7.7 dossantos_wr_09 .47 | 9.0 werro_euro2026_800final1 .5 | 11.2 kerley_usaindoor .5 | 13.4 WKBO3651 .6 | 15.2 rudisha_london2012 .45
'''
import fnmatch
sh=[]; used=[]
for ln in S.strip().splitlines():
    lab,*xs=[x.strip() for x in ln.split('|')]
    for x in xs:
        o,k,v=x.split()
        if '*' in k: a,b=k.split('*'); m=[f for f in IDX if a in f and b in f]; assert len(m)==1,(k,m); f=IDX[m[0]]
        else: f=find(k)
        d=dict(t=round(T[lab]['t0']+float(o),2),src=f)
        if f.endswith('.jpg'):
            im=Image.open(f); r=max(1080/im.width,1920/im.height); w=im.width*r; d['focus']=[round(min(1,max(0,(float(v)*w-540)/max(1,w-1080))),3),.35]
        else: d['ss']=float(v)
        sh.append(d); used.append(os.path.basename(f))
assert not BAD,'\n'.join(map(str,BAD))
sh[0]['t']=0; D=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','work/audio_final.wav'],capture_output=True,text=True).stdout),2)
for d in sh:       # a clip shot starts at the previous word; land title shots just before the number is said
    if d['t']>0: d['t']=round(d['t']-.06,2)
for a,b in zip(sh,sh[1:]): assert b['t']-a['t']>.3,(a,b)
q=lambda l,o=0: round(T[l]['t0']+o-.06,2)
titles=[dict(t=q(l),dur=d,n=n,name=nm) for l,d,n,nm in [('01a',1.6,10,'FIELD EVENTS'),('02a',2.2,9,'THE 100'),('03a',2.3,8,'THE 200'),('04a',1.8,7,'5K + 10K'),('05a',1.5,6,'MILE / 1500'),('06a',2.9,5,'STEEPLE'),('07a',1.8,4,'MARATHON'),('08a',1.8,3,'THE 800'),('09a',2.5,2,'400 HURDLES'),('11a',2.5,1,'OPEN 400')]]
stats=[dict(t=q('01b',5.2),dur=2.6,value='15X',label='BODY WEIGHT, ONE LEG'),dict(t=q('01b',9.6),dur=1.4,value='2,400 LB',label='IF YOU WEIGH 160'),
 dict(t=q('02a',6.4),dur=1.3,value='9.784 / 9.789',label='LYLES / THOMPSON, PARIS'),dict(t=q('03b',1.1),dur=1.5,value='19.70',label='LYLES, PARIS 2024'),
 dict(t=q('04b',2.9),dur=2.4,value='8.7',label='MMOL/L LACTATE, 5K'),dict(t=q('04c',3.6),dur=1.4,value='27:05.17',label='FARAH, RIO 2016'),
 dict(t=q('05b',3.2),dur=1.1,value='54.9',label='FIRST 400, PARIS FINAL'),dict(t=q('05c',4.1),dur=1.75,value='3:28.24',label='4TH, 1500 FINAL, PARIS'),
 dict(t=q('06a',6.2),dur=3.4,value='28 + 7',label='BARRIERS + WATER JUMPS'),dict(t=q('06c',.6),dur=1.7,value='7:52.11',label='GIRMA, WORLD RECORD'),
 dict(t=q('08a',7.5),dur=1.7,value='49.28',label='RUDISHA, FIRST LAP'),dict(t=q('08c',7.0),dur=1.3,value='-24%',label='OXYGEN USED, 5 RUNNERS'),
 dict(t=q('09b',6.4),dur=1.4,value='45.94',label='WARHOLM, TOKYO 2021'),dict(t=q('09c',2.1),dur=1.7,value='45.80',label='DOS SANTOS, ZURICH 2026'),
 dict(t=q('11b',5.8),dur=2.3,value='18.8 VS 16.1',label='400 FLAT / 400 HURDLES'),dict(t=q('11e',4.1),dur=1.2,value='43.48',label='VAN NIEKERK, BEIJING 2015')]
for x in stats: x['y']=1080
e=q('11g')
bars=[dict(t=q('11c',3.0),dur=T['11c']['t1']-T['11c']['t0']-2.7,title='PEAK LACTATE (MMOL/L)',hi=2,src='GUPTA 2021, 58 U20 MEN',rows=[['100',11.05],['200',14.42],['400',18.27],['400H',16.25],['800',15.53],['1500',14.71],['STEEPLE',11.87],['5K',8.65]])]
lists=[dict(t=e+.3,dur=5.7,title='THE LIST',x=210,rows=[['1','OPEN 400'],['2','400 HURDLES'],['3','THE 800'],['4','MARATHON'],['5','STEEPLE'],['6','MILE / 1500'],['7','5K + 10K'],['8','THE 200'],['9','THE 100'],['10','FIELD EVENTS']],hi=0),
 dict(t=round(e+6.05,2),dur=round(D-e-6.05,2),title="WHAT'S REALLY #1?",y=560,ty=130,step=200,x=200,times=[e+6.3,e+7.7,e+9.0],rows=[['A','OPEN 400'],['B','400 HURDLES'],['C','THE 800']])]
import re
CR={}
for f in glob.glob('broll/credits.json'):
    for k,v in json.load(open(f)).items(): CR[k]=(v['by'],v['lic'])
CR.update(json.load(open('credits_old.json')) if os.path.exists('credits_old.json') else {})
credits=[]; miss=set()
for i,d in enumerate(sh):
    b=os.path.basename(d['src'])
    if not b.endswith('.jpg'): continue
    if b not in CR: miss.add(b); continue
    credits.append(dict(t0=d['t'],t1=sh[i+1]['t'] if i+1<len(sh) else D,text=f"{re.sub(' from .*|, Wikimedia.*','',CR[b][0])}, {CR[b][1]}".upper()))
print('no credit:',sorted(miss)); print(D,len(sh),'shots, mean',round(D/len(sh),2),'max',max(round(b['t']-a['t'],2) for a,b in zip(sh,sh[1:]+[dict(t=D)])),'| distinct sources',len(set(used)))
json.dump(dict(audio='work/audio_final.wav',words=WD,duration=D,output='out/pain_ranking_master.mp4',sfx_level=.08,crf=16,jobs=3,shots=sh,titles=titles,stats=stats,circles=[],bars=bars,lists=lists,credits=credits),open('plan.json','w'),indent=1)
