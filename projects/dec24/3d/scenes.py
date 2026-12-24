"""Blender (Cycles CPU) scenes for the gold-medal-vs-world-record video. All models built here in code; Poly Haven CC0 HDRIs/textures.
usage: python scenes.py <scene> <W> <H> <seconds> <out_dir> [samples=20] [step=1] [t_offset] -> PNG frames (resumable)"""
import bpy, sys, math, os, random
from mathutils import Vector
name,W,H,SEC,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
SPP=int(sys.argv[6]) if len(sys.argv)>6 else 20; STEP=int(sys.argv[7]) if len(sys.argv)>7 else 1
D=os.path.dirname(os.path.abspath(__file__)); T=lambda f:os.path.join(D,'tex',f)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; pi=math.pi
def ez(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def eo(u): u=min(1,max(0,u)); return 1-(1-u)**3
def mat(n,col=(.8,.8,.8),metal=0,rough=.4,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    if 'em' in k: p.inputs['Emission Color'].default_value=(*k['em'],1); p.inputs['Emission Strength'].default_value=k.get('es',1)
    if 'sheen' in k: p.inputs['Sheen Weight'].default_value=k['sheen']
    return m
def tex(m,f,to='Base Color',nc=True,scale=None,coord='UV',es=0):
    nt=m.node_tree; p=nt.nodes['Principled BSDF']; i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(T(f),check_existing=True)
    if nc: i.image.colorspace_settings.name='Non-Color'
    if scale or coord!='UV':
        c=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale or (1,1,1)
        nt.links.new(c.outputs[coord],mp.inputs[0]); nt.links.new(mp.outputs[0],i.inputs[0])
        if coord=='Object': i.projection='BOX'; i.projection_blend=.2
    if to=='bump':
        b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=es or .05
        nt.links.new(i.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],p.inputs['Normal'])
    elif to=='nor':
        b=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(i.outputs[0],b.inputs['Color']); nt.links.new(b.outputs[0],p.inputs['Normal'])
    else: nt.links.new(i.outputs[0],p.inputs[to])
    if es and to=='Emission Color': p.inputs['Emission Strength'].default_value=es
    return i
def add(o,m=None,par=None,bev=0,smooth=True):
    if m: o.data.materials.append(m)
    if par: o.parent=par
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    if smooth:
        for f in o.data.polygons: f.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL') if bev else None
    return o
def cyl(r,h,loc=(0,0,0),rot=(0,0,0),m=None,par=None,bev=0,v=96): bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc,rotation=rot); return add(bpy.context.object,m,par,bev)
def box(s,loc=(0,0,0),m=None,par=None,bev=0,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return add(o,m,par,bev)
def plane(w,h,loc,rot,m,par=None):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=(w,h,1); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return add(o,m,par,smooth=False)
def tor(R,r,loc=(0,0,0),rot=(0,0,0),m=None,par=None): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=20,location=loc,rotation=rot); return add(bpy.context.object,m,par)
def empty(loc=(0,0,0)): o=bpy.data.objects.new('e',None); S.collection.objects.link(o); o.location=loc; return o
def look(o,t): o.rotation_euler=(Vector(t)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def light(loc,to,e,size,col=(1,1,1),kind='AREA',spot=.6):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.shape='RECTANGLE'; l.size,l.size_y=size if isinstance(size,tuple) else (size,size)
    if kind=='SPOT': l.spot_size=spot; l.spot_blend=.6; l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; look(o,to); return o
def world(h,st,rot=0,cam_black=True):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(T(h))
    c=nt.nodes.new('ShaderNodeTexCoord'); m=nt.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rot); nt.links.new(c.outputs['Generated'],m.inputs[0]); nt.links.new(m.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=st
    if cam_black:
        lp=nt.nodes.new('ShaderNodeLightPath'); b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.004,.004,.005,1); mx=nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); S.collection.objects.link(cam); S.camera=cam; cam.data.sensor_fit='HORIZONTAL'
def dof(d,f): cam.data.dof.use_dof=True; cam.data.dof.focus_distance=d; cam.data.dof.aperture_fstop=f
GOLD=(1.0,.60,.17); SILV=(.78,.79,.82); BRZ=(.70,.32,.13)
def medal(par,col=GOLD,ribbon=True,r=1.0,hm='medal_h.png'):
    """disc facing -Y, relief from the height map as real displacement + bump"""
    m=mat('medal',col,1,.2); tex(m,hm,'bump',es=.035)
    side=mat('side',col,1,.25)
    cyl(r,.13*r,rot=(pi/2,0,0),m=side,par=par,bev=.03*r,v=192)
    for s in (-1,1):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=220,size=2*r*.985,location=(0,s*.066*r,0),rotation=(pi/2,0,0 if s<0 else pi)); o=add(bpy.context.object,m,par)
        import numpy as np
        im=bpy.data.images.load(T(hm),check_existing=True)
        t=bpy.data.textures.get('mh') or bpy.data.textures.new('mh','IMAGE'); t.image=im
        d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.texture_coords='UV'; d.strength=.05*r; d.mid_level=.25
        me=o.data; bpy.context.view_layer.objects.active=o
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.length>r*.972],context='VERTS'); bm.to_mesh(me); bm.free()
    tor(.13*r,.032*r,(0,0,1.10*r),(pi/2,0,0),side,par); box((.16*r,.09*r,.12*r),(0,0,1.0*r),side,par,.02*r)
    if ribbon:
        rb=mat('rib',(.30,.004,.01),0,.7,sheen=.15); wh=mat('ribw',(.75,.72,.66),0,.6,sheen=.5)
        for s in (-1,1):
            for w,off,mm in ((.40,0,rb),(.07,.13,wh)):
                g=box((w*r,.018*r,3.6*r),(s*.62*r,.03*r*s-(.012*r if mm is wh else 0)*1,2.82*r),mm,par,0,rot=(0,s*.345,0))
                if mm is wh: g.location.x+=0
def clock(par,f,w=2.6,h=1.42,es=7):
    hs=mat('hous',(.012,.012,.014),.3,.35); box((w+.22,.42,h+.22),(0,.22,0),hs,par,.04)
    red=mat('trim',(.55,.02,.02),.1,.3); box((w+.24,.44,.06),(0,.22,h/2+.16),red,par,.015)
    m=mat('led',(0,0,0),0,.25); i=tex(m,f,'Emission Color',False,es=es); plane(w,h,(0,-.005,0),(pi/2,0,0),m,par); return i
def key(o,*p):
    for x in p: o.keyframe_insert(x)
FR=max(1,round(SEC*30)); imgs=[]; anim=None; swap=None
floor=lambda m,z=0: plane(60,60,(0,0,z),(0,0,0),m)
if name=='medal':          # slow heavy turn out of the dark
    world('studio_small_09.hdr',.35,1.2); p=empty(); medal(p); light((3,-3,3),(0,0,.4),260,(.5,3)); light((-3.4,-1.6,.8),(0,0,0),150,(.3,3.2),(1,.86,.7)); light((0,3,2.5),(0,0,.3),260,(2.5,.6),(.8,.88,1))
    dof(4.0,3.2); cam.data.lens=50
    def anim(t):
        u=t/SEC; p.rotation_euler=(0,0,-1.15+1.35*eo(u*1.05)+.12*u); key(p,'rotation_euler'); cam.location=(.25-.25*u,-4.55+.75*ez(u),.10+.35*(1-u)); look(cam,(0,0,.16)); key(cam,'location','rotation_euler')
elif name=='medals':       # a row of golds
    world('studio_small_09.hdr',.35,1.2); ps=[]
    for k in range(5): q=empty(((k-1.2)*2.25,k*1.5,0)); medal(q); ps.append(q)
    light((3,-4,3),(1,0,.4),420,(.6,3)); light((-3.6,-2.5,.8),(0,0,0),260,(.4,3.2),(1,.86,.7)); light((2,8,3),(2,2,.3),700,(5,.8),(.8,.88,1)); dof(5,2.0); cam.data.lens=44
    def anim(t):
        u=t/SEC
        for k,q in enumerate(ps): q.rotation_euler=(.03*math.sin(t*1.6+k),.02*math.sin(t*1.3+k*2),-.35+.16*math.sin(t*1.1+k*1.3)+.25*u); key(q,'rotation_euler')
        cam.location=(-3.2+1.5*u,-4.9+.2*u,.45); look(cam,(-1.0+1.5*u,1,.12)); key(cam,'location','rotation_euler'); cam.data.dof.focus_distance=5.1+1.2*ez((u-.35)*2.2); cam.data.dof.keyframe_insert('focus_distance')
elif name in('board','board97','boardoff'):   # stadium record clock
    world('stadium_01.hdr',.05,2.2,True); p=empty((0,0,1.5)); p.rotation_euler=(0,0,.28)
    if name=='board': img=clock(p,'run_00.png',2.6,1.41)
    else: img=clock(p,'led_977.png' if name=='board97' else 'led_wr2.png',2.6,.76)
    leg=mat('leg',(.02,.02,.022),.6,.35)
    hh=.7 if name=='board' else .38
    for s in(-1,1): box((.12,.12,1.5-hh),(s*1.0,.22,-1.5+(1.5-hh)/2),leg,p,.01)
    fl=mat('trk',(.3,.05,.03),0,.32); tex(fl,'track.jpg','Base Color',False,(8,8,8)); tex(fl,'track_h.png','bump',True,(8,8,8),es=.02); floor(fl)
    rnd=random.Random(3)
    for k in range(46):                                   # floodlights / crowd bokeh far behind
        e=mat('bk',(0,0,0),0,1,em=rnd.choice([(1,.93,.8),(.8,.9,1),(1,.75,.5)]),es=rnd.uniform(1.2,5)); a=rnd.uniform(-12,12)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=rnd.uniform(.10,.22),location=(a,20+rnd.random()*6,rnd.uniform(2.2,15))); add(bpy.context.object,e)
    light((2.5,-3,5),(0,0,1.2),260,1.2,(1,.95,.88)); light((-4,2,3.2),(0,0,1.4),300,(.4,3),(.7,.84,1))
    dof(4.4,.55); cam.data.lens=47 if name=='board' else 50
    def anim(t):
        u=t/SEC; cam.location=(-1.1+.95*ez(u),-5.0+.75*ez(u),.75+.55*u); look(cam,(0,0,1.36)); key(cam,'location','rotation_euler')
    if name=='board':
        fr=[bpy.data.images.load(T(f'run_{i:02d}.png')) for i in range(24)]
        def swap(t): img.image=fr[min(23,int(23*eo(t/(SEC*.55))))]
    elif name=='boardoff':
        a,b=[bpy.data.images.load(T(x)) for x in('led_wr2.png','led_off.png')]
        def swap(t): img.image=a if (t<.55 or .62<t<.70 or .80<t<.84) else b
    else:
        a,b=[bpy.data.images.load(T(x)) for x in('led_977.png','led_974.png')]
        def swap(t): img.image=a if t<SEC*.5 else b
elif name=='scale':        # brass balance: medal vs record clock
    world('studio_small_09.hdr',.4,.4); br=mat('brass',(.86,.56,.2),1,.2); dk=mat('wood',(.05,.02,.01),0,.3); tex(dk,'dark_wood_Diffuse.jpg','Base Color',False,(.9,.9,.9),'Object'); tex(dk,'dark_wood_Rough.jpg','Roughness',True,(.9,.9,.9),'Object')
    fl=mat('fl',(.012,.012,.014),0,.22); floor(fl); box((2.2,1.1,.22),(0,0,.11),dk,None,.05); cyl(.42,.1,(0,0,.27),m=br,bev=.03); cyl(.07,3.0,(0,0,1.8),m=br); 
    for z in(.5,1.6,3.0): bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(0,0,z),segments=48,ring_count=24); add(bpy.context.object,br)
    b=empty((0,0,3.3)); box((3.5,.07,.10),(0,0,0),br,b,.025); bpy.ops.mesh.primitive_cone_add(radius1=.09,depth=.3,location=(0,0,.2)); add(bpy.context.object,br,b); cyl(.13,.2,rot=(pi/2,0,0),m=br,par=b,bev=.02)
    pans=[]
    for s in(-1,1):
        q=empty((s*1.7,0,3.3)); pans.append((s,q)); tor(.07,.018,(0,0,-.04),(pi/2,0,0),br,q)
        for k in range(3):
            a=k*2*pi/3+pi/2; e=Vector((.78*math.cos(a),.78*math.sin(a),-1.9)); o=cyl(.011,e.length,e/2,m=br,par=q,v=12); o.rotation_euler=e.to_track_quat('Z','Y').to_euler()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1.25,segments=96,ring_count=48,location=(0,0,-.93)); o=bpy.context.object
        import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>-.98],context='VERTS'); bm.to_mesh(o.data); bm.free(); add(o,br,q); o.modifiers.new('s','SOLIDIFY').thickness=.03
        tor(.785,.022,(0,0,-1.9),m=br,par=q)
    mp=empty((0,-.05,-1.47)); mp.parent=pans[0][1]; medal(mp,ribbon=False,r=.56); mp.rotation_euler=(-.16,0,.16)
    ck=empty((0,-.05,-1.62)); ck.parent=pans[1][1]; ck.scale=(.46,.46,.46); clock(ck,'led_958.png',2.6,1.41,6); ck.rotation_euler=(0,0,-.16)
    light((3,-4,5),(0,0,2),420,(1.2,2.5),(1,.95,.88)); light((-4,-2,3),(0,0,2),240,(.5,3)); light((0,4,4),(0,0,2.4),420,(4,.6),(.75,.86,1)); dof(7.6,2.8); cam.data.lens=46 if W>=H or W/H>1 else 36
    def anim(t):
        u=t/SEC; a=.15*math.sin(t*1.5+.6)*math.exp(-t*.10); b.rotation_euler=(0,a,0); key(b,'rotation_euler')
        for s,q in pans: q.location=(s*1.7*math.cos(a),0,3.3-s*1.7*math.sin(a)); key(q,'location')
        y=-7.9 if W/H>1 else -9.6; cam.location=(-.9+1.8*ez(u),y+.5*u,2.5); look(cam,(0,0,2.02)); key(cam,'location','rotation_euler')
elif name=='hurdles':      # low flight down a floodlit hurdle lane
    world('stadium_01.hdr',.10,1.0,True); fl=mat('trk',(.3,.05,.03),0,.62); tex(fl,'track.jpg','Base Color',False,(1,40,1)); tex(fl,'track_h.png','bump',True,(1,40,1),es=.02)
    for k in range(-4,5): plane(1.22,60,(k*1.22+.02,24,0),(0,0,0),fl)
    wd=mat('w',(.86,.85,.82),0,.3); bk=mat('b',(.02,.02,.022),0,.35); st=mat('st',(.75,.76,.78),1,.22)
    for k in range(-3,4):
        for j in range(6):
            x=k*1.22+.02; y=3+j*8.5/1.7
            box((1.16,.025,.07),(x,y,.80),wd,bev=.006)
            for i in range(5): box((.232,.027,.071),(x-.464+i*.232,y-.001,.80),bk if i%2==0 else wd)
            for s in(-1,1): cyl(.016,.78,(x+s*.5,y,.39),m=st,v=20); box((.035,.62,.03),(x+s*.5,y-.28,.02),st,bev=.008)
            cyl(.012,1.0,(x,y,.42),(0,pi/2,0),st,v=16)
    rnd=random.Random(5)
    for k in range(170):
        e=mat('bk',(0,0,0),0,1,em=rnd.choice([(1,.93,.8),(.8,.9,1),(1,.75,.5)]),es=rnd.uniform(1,6)); bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=rnd.uniform(.05,.11),location=(rnd.uniform(-18,18),51+rnd.random()*8,rnd.uniform(2.5,10))); add(bpy.context.object,e)
    for x in(-7,7): light((x,20,9),(0,9,0),2300,(3,2),(.86,.93,1)); 
    light((0,-3,4),(0,6,.4),170,2,(1,.85,.7)); cam.data.lens=26; dof(5,1.1)
    sd=mat('stand',(.012,.014,.02),0,.6)
    for j in range(9): box((60,1.4,.5),(0,52+j*1.4,1.2+j*.95),sd)
    for x in range(-3,4):
        for a in range(6):
            for b_ in range(2):
                e=mat('fl',(0,0,0),0,1,em=(.88,.94,1),es=16); bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.24,location=(x*7.5+a*.62-1.5,58,17.5+b_*.7)); add(bpy.context.object,e)
    def anim(t):
        u=t/SEC; cam.location=(.55-.5*ez(u),-1.6+5.6*u,.62+.86*ez(u*1.25)); look(cam,(0,14,1.6-.5*u)); key(cam,'location','rotation_euler'); cam.data.dof.focus_distance=4.4; 
elif name=='watches':      # exactly 97 stopwatches, every hand stopped before 10
    world('studio_small_09.hdr',.22,.5); ch=mat('ch',(.82,.83,.85),1,.16); dm=mat('dial',(1,1,1),0,.4); tex(dm,'dial.png','Base Color',False); dm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.2; hn=mat('hand',(.6,.01,.01),0,.35); wl=mat('wall',(.018,.018,.021),0,.45); plane(40,40,(0,.35,0),(pi/2,0,0),wl)
    pos=[(c,r) for r in range(14) for c in range(7)][:98]; pos.remove((6,13)); assert len(pos)==97
    base=None; rnd=random.Random(7); hands=[]; parts=[]
    proto=[cyl(.44,.16,rot=(pi/2,0,0),m=ch,bev=.03),tor(.41,.035,(0,-.08,0),(pi/2,0,0),ch),cyl(.07,.12,(0,0,.50),m=ch,bev=.012,v=40),cyl(.045,.09,(.31,0,.36),(0,pi/4,0),ch,v=32)]
    bpy.ops.mesh.primitive_circle_add(vertices=96,radius=.40,fill_type='NGON',calc_uvs=True,location=(0,-.085,0),rotation=(pi/2,0,0)); proto.append(add(bpy.context.object,dm,smooth=False))
    ph=box((.012,.008,.36),(0,-.1,.14),hn); proto_hub=cyl(.03,.03,(0,-.1,0),(pi/2,0,0),hn,v=32)
    lit=[]
    for n,(c,r) in enumerate(pos):
        e=empty(((c-3)*1.06,0,(6.5-r)*1.22)); 
        for q in proto+[proto_hub]:
            o=q.copy(); o.parent=e; S.collection.objects.link(o)
        h=empty((0,0,0)); h.parent=e; o=ph.copy(); o.parent=h; S.collection.objects.link(o); hands.append((h,2*pi*(.974+.0245*rnd.random()),n))
    for q in proto+[ph,proto_hub]: q.location.y=-500
    light((5,-6,9),(0,0,0),1500,(2,5),(1,.95,.86)); light((-7,-4,2),(0,0,0),700,(1,9),(.72,.84,1)); cam.data.lens=40; dof(4,2.8)
    def anim(t):
        u=t/SEC; k=ez(u*1.12); cam.location=(-2.1*(1-k),-3.0-8.6*k,5.2*(1-k)+.1); look(cam,(-1.6*(1-k),0,5.0*(1-k)+.1)); key(cam,'location','rotation_euler'); cam.data.dof.focus_distance=max(2.8,-cam.location.y); cam.data.dof.keyframe_insert('focus_distance')
        for h,a,n in hands: h.rotation_euler=(0,a*eo((t-.15-.006*n)/1.1),0); key(h,'rotation_euler')
elif name in('case','case2'):   # Asafa's individual cabinet: four empty stands, two bronzes
    world('studio_small_09.hdr',.10,.8); wd=mat('wd',(.1,.05,.02),0,.3); tex(wd,'dark_wood_Diffuse.jpg','Base Color',False,(.35,.35,.35),'Object'); tex(wd,'dark_wood_Rough.jpg','Roughness',True,(.35,.35,.35),'Object')
    vv=mat('vv',(.055,.002,.006),0,.95,sheen=.12); tex(vv,'velour_velvet_nor_gl.jpg','nor',True,(1,1,1),'Object'); br=mat('brass',(.86,.56,.2),1,.25)
    box((4.2,.12,7.2),(0,.75,3.3),vv)
    for x in(-2.15,2.15): box((.2,1.7,7.6),(x,0,3.4),wd,bev=.03)
    for z in(-.35,1.95,4.25,6.95): box((4.3,1.7,.16),(0,0,z),wd,bev=.03)
    box((4.75,1.9,.30),(0,-.02,7.15),wd,bev=.08); box((4.75,1.9,.34),(0,-.02,-.58),wd,bev=.08); wl=mat('wl',(.010,.013,.016),0,.7); plane(40,40,(0,.95,3),(pi/2,0,0),wl)
    rows=[(4.33,'og','os',None),(2.03,'wg','ws',None),(-.27,'b1','b2',BRZ)]
    for z,a,b_,mm in rows:
        for s,pl in((-1,a),(1,b_)):
            x=s*1.02; o=cyl(.72,.1,(x,.28,z+.95),(pi/2-.18,0,0),vv,bev=.03); box((.5,.5,.12),(x,.35,z+.1),wd,bev=.02); tor(.74,.02,(x,.225,z+.965),(pi/2-.18,0,0),br)
            if mm: q=empty((x,.10,z+.93)); q.rotation_euler=(-.18,0,0); medal(q,mm,False,.60,'medal3_h.png')
            m=mat('pl'+pl,(.86,.56,.2),1,.3); i=tex(m,f'pl_{pl}.png','Base Color',False)
            nt=m.node_tree; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.02,.012,.006,1); mx.inputs[7].default_value=(.90,.62,.25,1); nt.links.new(i.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color'])
            plane(1.5,.32,(x,-.862,z-.082+.0),(pi/2,0,0),m) if False else plane(1.5,.42,(x,-.45,z+.25),(pi/2-.35,0,0),m)
        for s in(-1,1): light((s*1.02,-.55,z+2.0),(s*1.02,.3,z+.8),105 if mm is None else 70,.05,(1,.82,.58),'SPOT',1.15)
    light((-3.5,-6,6),(0,0,3),130,(.5,4),(.7,.82,1)); light((0,-5,3),(0,0,3),40,3,(1,.9,.8)); cam.data.lens=42; dof(5,2.2)
    if name=='case2':      # softbox the bronzes can reflect
        light((-1.2,-5.5,2.6),(0,0,.6),210,(4.5,2.2),(1,.93,.84))
        for s in(-1,1): light((s*1.02,-2.6,2.4),(s*1.02,.1,.66),55,.3,(1,.88,.7),'SPOT',.5)
    seg=0 if name=='case' else 1
    def anim(t):
        u=ez(t/SEC)
        if seg==0: z=5.45-2.35*u; cam.location=(-.55+.9*u,-5.9+.1*u,z+.15); look(cam,(0,0,z-.15))
        else: z=3.0-2.15*u; cam.location=(.35-.35*u,-5.8-.2*u,z+.25); look(cam,(0,0,z-.1))
        key(cam,'location','rotation_euler'); cam.data.dof.focus_distance=5.8
S.frame_start=0; S.frame_end=FR
for f in range(FR+1):
    S.frame_set(f); anim(f/30)
R=S.render; S.cycles.samples=SPP if True else 0
R.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.07; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'; c.max_bounces=5; c.glossy_bounces=4; c.diffuse_bounces=2; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
R.resolution_x=W; R.resolution_y=H; R.use_persistent_data=True; R.use_motion_blur=name in('hurdles','medal','watches'); R.motion_blur_shutter=.45
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; S.view_settings.exposure=.6 if 'case' in name else .15
R.image_settings.file_format='PNG'; os.makedirs(OUT,exist_ok=True)
import time
for f in range(0,FR,STEP):
    p=f'{OUT}/{f:04d}.png'
    if os.path.exists(p): continue
    S.frame_set(f); swap and swap(f/30); R.filepath=p; t=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
