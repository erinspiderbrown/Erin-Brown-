"""Dumbest losses VO, YouTube chat recipe (owner, Dec 28, 2026): Erin Brown Real, eleven_v4, stab .35, sim .95, laid-back tag, long parts.
Picked takes PASS accent_gate.py raw. Repeats cut in silence (safe_point), then match_rhythm.py (raw speed, pauses ~0.70 s). -> voice_yt/parts"""
import sys,subprocess,json,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); YT='/home/user/erinspiderbrown/youtube-/tools'; sys.path.insert(0,YT); from safe_cuts import safe_point
SR=44100; J=json.load(open('voice_yt/picks.json')); os.makedirs('voice_yt/parts',exist_ok=True); os.makedirs('work',exist_ok=True)
for lab,(f,keep) in J.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voice_yt/raw/{f}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy(); dur=len(x)/SR; S=[]
    for a,b in keep or [[0,None]]:
        a=0 if not a else safe_point(x,SR,a,search=.25); b=dur if b is None else safe_point(x,SR,b,search=.25); y=x[int(a*SR):int(b*SR)].copy(); fl=int(.015*SR); y[:fl]*=np.linspace(0,1,fl); y[-fl:]*=np.linspace(1,0,fl); S.append(y)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','work/_p.wav'],input=np.concatenate(S).tobytes(),check=True)
    print(lab,f,keep or '',subprocess.run([sys.executable,YT+'/match_rhythm.py','work/_p.wav',f'voice_yt/parts/{lab}.mp3'],capture_output=True,text=True,check=True).stdout.strip())
