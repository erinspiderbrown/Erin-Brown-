"""34 s style sample: old 400m voice (no new voice generated), existing footage only."""
import json, subprocess, re
A='../400m-body/'; N='../bryshon-nellum/broll/px_'; R='../reaction-time/clips/'; K='../kenya-distance/broll/'; L='../lyles-photo-finish/broll/'; E='../erase-the-records/broll/'; F='../flojo-super-spikes/broll/'
cuts=[(0.1,13.6),(239.2,259.6)]; D=round(sum(b-a for a,b in cuts),2)
ws=[]; off=0
for a,b in cuts:
    for w in json.load(open(A+'work/words_final.json')):
        if a<=w['s']<b-.05: ws.append(dict(w=w['w'],s=round(w['s']-a+off,3),e=round(min(w['e'],b)-a+off,3)))
    off+=b-a
f=f"[0:a]asplit=2[p][q];[p]atrim={cuts[0][0]}:{cuts[0][1]},asetpts=N/SR/TB[a];[q]atrim={cuts[1][0]}:{cuts[1][1]},asetpts=N/SR/TB[b];[a][b]concat=n=2:v=0:a=1,aresample=48000[v];[1:a]atrim=0:{D},loudnorm=I=-27:TP=-3,aresample=48000,aformat=channel_layouts=mono,afade=t=out:st={D-1}:d=1[m];[v][m]amix=inputs=2:normalize=0:duration=first[o]"
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'work/voice.wav','-i',A+'music/M4.mp3','-filter_complex',f,'-map','[o]','-c:a','pcm_s24le','work/sample_audio.wav'],check=True)
s=[(0,N+'37264419.mp4',3),(1.5,A+'clips/s8_collapse.mp4',2),(3.0,N+'32067871.mp4',2),(4.4,N+'32240945.mp4',9),(5.6,A+'clips/test1_bear_hook.mp4',1),(7.9,A+'clips/s10_bearend.mp4',1.5),(9.2,A+'clips/s7_nerves.mp4',1),(10.0,A+'clips/s6_brain.mp4',2),(11.2,N+'31229029.mp4',1),(12.3,F+'img_paris2024_100m_women_vertical.jpg',0),
(13.55,A+'clips/test2_muscle_fuel.mp4',1),(14.9,A+'clips/s5_heartlungs.mp4',1),(16.0,A+'clips/s9_jog.mp4',1),(17.6,L+'wc_felix_2021.jpg',0),(18.9,N+'37264421.mp4',1.5),(20.0,A+'clips/s4_engine.mp4',2),(21.4,N+'30352920.mp4',3),(22.6,R+'n1_falsestart.mp4',.5),(23.7,L+'wc_kerley_usaindoor2018.jpg',0),(25.0,A+'clips/s3_blocks.mp4',1),(26.0,A+'clips/s8_collapse.mp4',.3),(27.3,K+'wc_rudisha_london2012_800final.jpg',0),(28.7,E+'wc_werro_euro2026_800final1_v.jpg',0),(30.4,A+'clips/s10_bearend.mp4',3.5),(31.5,L+'wc_athletics_paris2024_vert.jpg',0),(32.8,A+'clips/s6_brain.mp4',2.4)]
P=dict(audio='work/sample_audio.wav',words=ws,duration=D,output='out/style_sample.mp4',
 shots=[dict(t=t,src=p,ss=q) for t,p,q in s],
 titles=[dict(t=0,dur=1.5,n=1,name='THE 400')],
 stats=[dict(t=24.0,dur=.95,value='11.1',label='LACTATE AFTER A 100'),dict(t=26.1,dur=1.15,value='18.3',label='LACTATE AFTER A 400')],
 circles=[dict(t=27.6,dur=1.0,x=505,y=1050,rx=150,ry=265)],
 credits=[dict(t0=12.3,t1=13.55,text='ERIC SALARD, CC BY-SA 2.0'),dict(t0=17.6,t1=18.9,text='JENARAGON94, CC BY 2.0'),dict(t0=23.7,t1=25,text='JENARAGON94, CC BY 2.0'),dict(t0=27.3,t1=28.7,text='PAUL ROWLETT, CC BY 2.0'),dict(t0=28.7,t1=30.4,text='FILIP BOSSUYT, CC BY 4.0'),dict(t0=31.5,t1=32.8,text='INDIGO NOLAN, CC BY 2.0')])
json.dump(P,open('sample.json','w'),indent=1); print(D,len(s))
