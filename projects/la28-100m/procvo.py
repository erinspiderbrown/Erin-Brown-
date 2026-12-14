"""LA28 VO, voice C (Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, tag at start of every part).
Every picked raw take PASSes accent_gate.py. v4 repeats cut in measured silence (safe_point), then atempo 0.94 + match_rhythm."""
import sys,subprocess,json,os,numpy as np
YT="/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0,YT); from safe_cuts import safe_point
S="/tmp/claude-0/s/375676565483/scratchpad/la28vo"; SR=44100; os.makedirs(f"{S}/proc",exist_ok=True)
PICK=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"vo/picks.json")))
KEEP={"1a":[(0,5.0),(10.3,None)],"1b":[(0,4.65),(9.1,None)],"2b":[(0,4.3)],"8a":[(0,10.6)],"9a":[(0,10.0)],"10d":[(0,10.1)],"4b":[(0,3.2)],"8b3":[(0,5.2)]}
only=sys.argv[1:]
for lab,k in PICK.items():
    if only and lab not in only: continue
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{S}/raw/{k}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
    if lab in KEEP:
        segs=[]
        for a,b in KEEP[lab]:
            a=0 if a==0 else safe_point(x,SR,a,search=0.25); b=len(x)/SR if b is None else safe_point(x,SR,b,search=0.25)
            y=x[int(a*SR):int(b*SR)].copy(); f=int(.015*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); segs.append(y)
            print(lab,"keep",round(a,2),round(b,2))
        x=np.concatenate(segs)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],input=x.tobytes(),check=True)
    subprocess.run(["python3",f"{YT}/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
