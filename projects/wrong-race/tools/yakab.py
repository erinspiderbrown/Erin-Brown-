"""Is Jakob said YAH-kab, not JAY-kub? Onset frication (>3 kHz share; "j" is noisy, "y" is not) and first-vowel F1/F2 (AH: F1 ~700+, F2 ~1200; AY: F1 ~450, F2 ~2000)."""
import json,subprocess,numpy as np,re,sys
W=json.load(open('work/wh.json')); SR=16000
def lpc(x,n=18):
    x=np.append(x[0],x[1:]-.97*x[:-1])*np.hamming(len(x)); r=np.correlate(x,x,'full')[len(x)-1:][:n+1]; R=np.array([[r[abs(i-j)] for j in range(n)] for i in range(n)])+np.eye(n)*r[0]*1e-6
    z=np.roots(np.append(1,-np.linalg.solve(R,r[1:]))); z=z[z.imag>0]; f=np.angle(z)*SR/2/np.pi; b=-np.log(abs(z))*SR/np.pi; return sorted(int(a) for a,c in zip(f,b) if a>200 and c<500)[:3]
for k in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voice_yt/raw/{k}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    for w,a,b in W[k+'.mp3']:
        if re.match(r'(ja[ck]o|ya)',w,re.I):
            q=[]
            for t in np.arange(a-.04,a+.10,.02):
                s=x[int(t*SR):int((t+.025)*SR)]
                if len(s)<400 or t<0: continue
                P=abs(np.fft.rfft(s*np.hanning(len(s))))**2; f=np.fft.rfftfreq(len(s),1/SR); q.append(round(float(P[f>3000].sum()/P.sum()),2))
            print(k,w,a,b,'HF',q,'formants',[lpc(x[int(t*SR):int((t+.03)*SR)]) for t in (a+(b-a)*.25,a+(b-a)*.35,a+(b-a)*.45)])
