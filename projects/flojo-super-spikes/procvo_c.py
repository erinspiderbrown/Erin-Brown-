"""Flo-Jo VO, voice C at the owner's Dec 15 "normal energy" setting: Erin Brown Real, eleven_v4, stab 0.35, sim 0.95,
tag "[casual Black Texas accent, talkin' to his boy, normal energy, into it, words run together, regular voice, not proper]".
Picked takes all PASS accent_gate.py; v4 repeats cut in measured silence (safe_point). Generated speed kept: no atempo, no match_rhythm."""
import sys,subprocess,json,numpy as np
YT="/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0,YT); from safe_cuts import safe_point
S="/tmp/claude-0/s/294193898190/scratchpad/flojo/raw"; SR=44100
PICK=dict(x.split(':') for x in """1a:t1 1a2:t2 1b:t1 1c:t2 2a:t5 2b:t2 2c:t1 2c2:t3 3a:t2 3a2:t2 3b:t2 3b2:t2 3c:t2 4a:t1 4b:t2 4c:t1 4d:t2
5a:t1 5b:t3 5c:t1 6a:t2 6b:t2 6c:t1 6c2:t1 7a:t2 7b:t2 8a:t1 8b:t1 8c:t1 8d:t2 9a:t1 9b:t2 9b2:t1 9c:t2 10a:t4 10a2:t1 10b:t2 10c:t2 11:t2""".split())
KEEP={"2a":[(0,11.6)],"3a2":[(0,5.5)],"4a":[(0,5.6),(11.7,None)],"4c":[(0,7.3)],"4d":[(0,11.1)],"5c":[(0,5.35)],
 "6b":[(0,3.8),(7.5,13.9)],"6c2":[(0,6.0),(11.8,None)],"7a":[(0,8.75)],"8b":[(0,3.6),(7.5,None)],"10b":[(5.0,None)],"11":[(0,7.85)]}
P=json.load(open("parts_c.json")); assert set(P)==set(PICK), set(P)^set(PICK)
for lab,t in PICK.items():
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{S}/{lab}_{t}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
    if lab in KEEP:
        segs=[]
        for a,b in KEEP[lab]:
            a=0 if a==0 else safe_point(x,SR,a,search=0.25); b=len(x)/SR if b is None else safe_point(x,SR,b,search=0.25)
            y=x[int(a*SR):int(b*SR)].copy(); f=int(.015*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); segs.append(y)
            print(lab,"keep",round(a,2),round(b,2))
        x=np.concatenate(segs)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",f"vo_c/parts/{lab}.mp3"],input=x.tobytes(),check=True)
json.dump({k:f"{k}_{v}" for k,v in PICK.items()},open("vo_c/picks.json","w"),indent=0)
