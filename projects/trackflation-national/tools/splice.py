"""Build one candidate part from [take,from,to] pieces with the same safe cuts procvo uses -> work/sp/NAME.mp3 (to gate). usage: splice.py NAME take:a:b ..."""
import sys,subprocess,os,numpy as np
sys.path.insert(0,'/home/user/erinspiderbrown/youtube-/tools'); from safe_cuts import safe_point
SR=44100; os.makedirs('work/sp',exist_ok=True); S=[]
for p in sys.argv[2:]:
    f,a,b=p.split(':'); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voice_yt/raw/{f}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
    a=safe_point(x,SR,float(a),search=.25) if float(a or 0) else 0; b=safe_point(x,SR,float(b),search=.25) if b else len(x)/SR
    if S: S.append(np.zeros(int(.3*SR),np.float32))
    S.append(x[int(a*SR):int(b*SR)]); print(f,round(a,2),round(b,2))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'work/sp/{sys.argv[1]}.mp3'],input=np.concatenate(S).tobytes(),check=True)
