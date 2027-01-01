"""MJ VO, voice C (YouTube chat's default): Erin Brown Real, eleven_v4, stab 0.35, sim 0.95, tag at start of every part.
Picked takes all PASS accent_gate.py. v4 repeats cut in measured silence (safe_point), then atempo 0.94 + match_rhythm."""
import sys,subprocess,json,os,numpy as np
YT="/home/user/erinspiderbrown/youtube-/tools"; sys.path.insert(0,YT); from safe_cuts import safe_point
S="/tmp/claude-0/s/294193898190/scratchpad/mjc"; SR=44100
PICK={"1a":"1a_t1","1b":"1b_t1","1c":"1c_t1","1d":"1d_t1","2a":"2a_t1","2b":"2b_t2","2c":"2c_t1","2c2":"2c2_t3","2d":"2d_t2",
 "3a":"3a_t2","3b":"3b_t2","4a":"4a_t1","4b":"4b_t2","4c":"4c_t1","5a":"5a_t1","5b":"5b_t2","5c":"5c_t1","6a":"6a_t1","6b":"6b_t1",
 "6c":"6c_t1","7a":"7a_t2","7a2":"7a2_t4","7b":"7b_t2","7c":"7c_t2","8a":"8a_t1","8b":"8b_t2","8c":"8c_t1","9a":"9a_t2","9b":"9b_t1","9c":"9c_t1","10":"10_t2"}
KEEP={"1a":[(0,10.1)],"1b":[(0,4.03)],"3b":[(0,8.1)],"6a":[(3.7,None)],"7a2":[(0,3.1),(4.6,None)],"8a":[(0,7.68)],"8b":[(0,9.04)],"9c":[(6.48,None)]}
for lab,k in PICK.items():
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
os.remove(f"{S}/proc/_t.mp3"); json.dump(PICK,open(f"{S}/picks.json","w"))
