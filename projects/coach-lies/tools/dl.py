"""Download Pexels clips (id=url file part) -> broll/px_<id>.mp4, skipping any already there or smaller than 1080x1920."""
import subprocess,sys,os,json
from concurrent.futures import ThreadPoolExecutor as T
def g(u):
    i=u.split('/')[0]; o=f'broll/px_{i}.mp4'
    if os.path.exists(o): return i,'have'
    r=subprocess.run(['curl','-sfL','--max-time','90','-A','Mozilla/5.0','-o',o,'https://videos.pexels.com/video-files/'+u]); 
    if r.returncode: return i,'FAIL'
    return i,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,duration','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip()
for r in T(6).map(g,sys.argv[1:]): print(*r)
