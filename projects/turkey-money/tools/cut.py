"""Campbell and Hibbert: no full-size photos exist publicly, so each is cut out at the photo's own size (never enlarged) and stands at the bottom of a plain full-frame backdrop. Captions go above the head on these shots (cap_y)."""
import numpy as np
from PIL import Image,ImageFilter,ImageOps
from rembg import remove,new_session
S=new_session('u2net_human_seg')
L=[('ct_wave','web/camp_bru_afp',(.25,0,1,1),(12,98,60)),('ct_glas','web/es',(.15,0,.85,1),(190,140,20)),('ct_polo','p/camp_jop',(.3,0,1,1),(12,98,60)),('ct_poloc','p/camp_jop',(.3,0,1,1),(46,50,56)),('ct_polor','p/camp_jop',(.3,0,1,1),(160,24,28)),('ct_yell','web/gl1',(.38,0,.95,1),(46,50,56)),('ct_head','p/hib_ark',(0,0,1,1),(190,140,20))]
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); g=np.random.default_rng(3).normal(0,2.2,(1920,1080))
for n,f,(a,t,b,u),col in L:
    im=Image.open(f'dl/{f}.jpg').convert('RGB'); W,H=im.size; im=im.crop((int(a*W),0,int(b*W),H)); c=remove(im,session=S,post_process_mask=True,alpha_matting=False); A=np.asarray(c.getchannel('A').filter(ImageFilter.GaussianBlur(.8)),np.float32); c.putalpha(Image.fromarray(np.clip((A-40)*255/200,0,255).astype(np.uint8)))
    x0,y0,x1,y1=c.getchannel('A').point(lambda v:255*(v>60)).getbbox(); c=c.crop((x0,y0,x1,c.height))
    l=np.exp(-(((xx-540)/700)**2+((yy-900)/900)**2)); B=np.array(col,np.float32)*(.42+.85*l)[...,None]+g[...,None]; B=Image.fromarray(np.clip(B,0,255).astype(np.uint8))
    X=1080-c.width if n=='ct_wave' else (1080-c.width)//2; Y=1920-c.height; sh=Image.new('L',(1080,1920)); sh.paste(c.getchannel('A'),(X+14,Y+18)); sh=sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.55)); B.paste((0,0,0),(0,0),sh); B.paste(c,(X,Y),c)
    B.save(f'broll/{n}.jpg',quality=95); print(n,c.size,'top',Y)
