"""Race footage that is too small for full-screen goes on a trackside video board, at its own pixel size (never enlarged), inside a real full-screen track shot.
usage: board.py [name ...]   reads boards.json: name -> {src, ss, dur, crop [w,h,x,y], bg, bg_ss, y (top of the picture)}  -> gfx/bd_<name>.mp4 (1080x1920, silent)"""
import json,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFilter
B=json.load(open('boards.json')); DM='/tmp/claude-0/s/294193898190/scratchpad/dumb/dm/'
def frame(w,h,y,base,o):
    """steel frame with posts, everything but the picture itself"""
    L=Image.new('RGBA',(1080,1920)); x=(1080-w)//2; b=16
    s=Image.new('L',(1080,1920)); ImageDraw.Draw(s).rectangle((x-b,y-b+18,x+w+b,y+h+b+26),fill=170); L.putalpha(s.filter(ImageFilter.GaussianBlur(22)))
    d=ImageDraw.Draw(L)
    for px in (x+w*.2,x+w*.8):                       # posts down to the ground, lit from one side
        for k in range(44): v=int(58+62*max(0,1-abs(k-14)/20)); d.line((px-22+k,y+h,px-22+k,base),fill=(v,v+2,v+5,255))
        d.ellipse((px-60,base-12,px+60,base+14),fill=(20,20,20,120))
    d.rounded_rectangle((x-b,y-b,x+w+b-1,y+h+b-1),8,fill=(26,28,31,255)); d.rounded_rectangle((x-b,y-b,x+w+b-1,y+h+b-1),8,outline=(74,78,84,255),width=3)
    d.rectangle((x-3,y-3,x+w+2,y+h+2),fill=(6,6,7,255)); L.save(o)
for n in sys.argv[1:] or B:
    q=B[n]; w,h,cx,cy=q['crop']; y=q.get('y',200); f=f'work/fr_{n}.png'; frame(w,h,y,q.get('base',1500),f); src=q['src'] if '/' in q['src'] else DM+q['src']; still=q['bg'].endswith('.jpg')
    bg=['-loop','1','-i',q['bg']] if still else ['-stream_loop','-1','-ss',str(q.get('bg_ss',0)),'-i',q['bg']]
    r=subprocess.run(['ffmpeg','-v','error','-y']+bg+['-i',f,'-ss',str(q['ss']),'-i',src,'-filter_complex',
     f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:out_color_matrix=bt709,crop=1080:1920:(iw-1080)*{q.get('bx',.5)}:(ih-1920)/2,setsar=1[b];[b][1:v]overlay[c];[2:v]setpts=(PTS-STARTPTS)*{q.get('slow',1)},fps=30:start_time=0,crop={w}:{h}:{cx}:{cy},scale=out_color_matrix=bt709,setsar=1[v];[c][v]overlay=(W-w)/2:{y}:eof_action=repeat,format=yuv420p[o]",
     '-map','[o]','-t',str(q['dur']),'-r','30','-threads','2','-c:v','libx264','-crf','14','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'gfx/bd_{n}.mp4'],capture_output=True,text=True)
    print(n,r.returncode,r.stderr[-300:])
