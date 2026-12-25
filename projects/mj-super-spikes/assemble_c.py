"""Assemble the voice-C MJ VO the way the YouTube chat does (assemble_vo.py, Sydney): per-part loudnorm -16, trim, 0.55 s gap inside a section, 0.95 s between sections."""
import subprocess,json,re,numpy as np
S="/tmp/claude-0/s/294193898190/scratchpad/mjc"; SR=48000
LABS=list(json.load(open("parts_c.json")))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,mode="same")); on=np.where(e>0.01)[0]
    return x[max(0,on[0]-int(0.06*SR)):min(len(x),on[-1]+int(0.12*SR))]
sec=lambda l: re.match(r"\d+",l).group()
out,offs,t=[],{},0.0
for i,lab in enumerate(LABS):
    x=trim(load(f"{S}/proc/{lab}.mp3"))
    if i:
        g=0.55 if sec(lab)==sec(LABS[i-1]) else 0.95; out.append(np.zeros(int(g*SR),np.float32)); t+=g
    offs[lab]=round(t,2); out.append(x); t+=len(x)/SR
y=np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","work/voice_c.wav"],input=y.tobytes(),check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","work/voice_c.wav","-af","loudnorm=I=-14:TP=-1","-ar","48000","-c:a","aac","-b:a","256k","vo_c/voiceover_c_preview.m4a"],check=True)
json.dump(offs,open("vo_c/parts_off.json","w"),indent=1); print(round(t,1))
