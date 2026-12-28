"""Sharp 9:16 crops from the big originals: name, source, centre x, centre y, share of the height kept. Never enlarged here (rank.py does the plain fit)."""
import os,glob;from PIL import Image,ImageOps;Image.MAX_IMAGE_PIXELS=None
L='''st_throw1 keep/stona1 .5 .5 1
st_throw1t keep/stona1 .5 .42 .72
st_board keep/stona2 .54 .5 1
st_flex keep/stona2 .83 .4 .75
st_flag keep/stona3 .47 .5 1
st_flagt keep/stona3 .47 .4 .6
st_roar keep/stona4 .57 .45 .85
st_roart keep/stona4 .57 .3 .5
st_look keep/stona5 .42 .45 .85
st_wind keep/stona6 .58 .45 .85
st_face keep/stona7 .5 .5 1
st_facet keep/stona7 .5 .4 .7
pn_jump keep/30046471 .56 .45 .9
pn_jumpt keep/30046471 .56 .42 .69
pn_sand keep/30046472 .7 .5 1
pn_sandt keep/30046472 .76 .45 .73
ks_win p/kos_ds .43 .5 1
yv_arms p/yavi_ev .43 .5 1
yv_armst p/yavi_ev .43 .35 .65
yv_yell p/yavi_ntv .47 .5 1
of_heat keep/30033544 .48 .5 1
of_heatt keep/30033544 .48 .42 .7
co_desk keep/30057500 .5 .5 1
co_deskt keep/30057500 .5 .4 .7
co_podium keep/30467488 .58 .5 1
co_podiumt keep/30467488 .58 .4 .7
co_full keep/30057231 .5 .55 .85
sd_burst keep/30045963 .45 .5 1
gn_london keep/45385163_26283633 .45 .5 1
gn_lanes keep/45385163_26283632 .5 .5 1
gn_buda keep/50717859_29448878 .5 .5 1
gn_ring keep/51089319_30040141 .66 .5 1
gn_ringt keep/51089319_30040141 .66 .5 .7
gn_shot keep/kov .2 .42 .7
gn_hurd keep/46648692_27592292 .5 .5 1
gn_mara keep/50737245_29489136 .5 .5 1
gn_fb1 keep/32118753 .45 .5 1
gn_fb2 keep/51089319_32119040 .45 .5 1
gn_fb3 keep/50737245_32118419 .45 .5 1'''
for l in L.splitlines():
    n,s,cx,cy,h=l.split(); f=[g for g in glob.glob(f'dl/{s}.*') if not g.endswith('html')][0]; im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); W,H=im.size
    ch=H*float(h); cw=ch*9/16*1.04
    if cw>W: cw=W; ch=min(H,W*16/9)
    x=min(max(0,float(cx)*W-cw/2),W-cw); y=min(max(0,float(cy)*H-ch/2),H-ch); im=im.crop((int(x),int(y),int(x+cw),int(y+ch)))
    if im.height>2300: im=im.resize((int(im.width*2300/im.height),2300),Image.LANCZOS)
    im.save(f'broll/{n}.jpg',quality=93); print(n,im.size,round(max(1080/im.width,1920/im.height),2)) if max(1080/im.width,1920/im.height)>1.05 else None
F=[l.split()[0] for l in L.splitlines()]; S=Image.new('RGB',(16*120,3*216))
from PIL import ImageDraw; d=ImageDraw.Draw(S)
for i,n in enumerate(F): t=Image.open(f'broll/{n}.jpg'); t.thumbnail((118,210)); S.paste(t,(i%16*120,i//16*216)); d.text((i%16*120+2,i//16*216+2),n,fill='yellow')
S.save('work/prep.jpg')
