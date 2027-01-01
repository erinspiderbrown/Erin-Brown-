"""Shared Blender (bpy, Cycles CPU) helpers for the Nellum documentary: a lit miniature model set.
Run with the scratch venv that has bpy:  bv/bin/python b3d/<scene>.py [frame|a-b|all]  -> b3d/out/<scene>/####.png"""
import bpy, math, sys, os, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
def reset(name, n, res=(1080, 1920), spp=24, exposure=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = spp; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.06
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.denoising_quality = 'FAST'; s.cycles.denoising_prefilter = 'FAST'
    s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.transmission_bounces = 2; s.cycles.volume_bounces = 0
    s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.render.fps = FPS; s.frame_start, s.frame_end = 1, n
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    s.view_settings.exposure = exposure
    s.render.image_settings.file_format = 'PNG'
    s['name'] = name; return s
_m = {}
def mat(name, col, rough=.7, metal=0, emit=0, bump=0, bscale=60, coat=0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = (*col, 1); b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .15
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 6
        tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
def obj(me, m, loc=(0, 0, 0), rot=(0, 0, 0), name='o'):
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if m: me.materials.append(m)
    return o
def box(c, s, m, bevel=0, rot=(0, 0, 0), name='box'):
    x, y, z = [v / 2 for v in s]
    v = [(a * x, b * y, d * z) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update(); o = obj(me, m, c, rot, name)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    return o
def cyl(a, b, r, m, r2=None, n=16, name='cyl'):
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y'); r2 = r if r2 is None else r2; L = d.length
    v = [(r * math.cos(t), r * math.sin(t), 0) for t in [2 * math.pi * i / n for i in range(n)]] + [(r2 * math.cos(t), r2 * math.sin(t), L) for t in [2 * math.pi * i / n for i in range(n)]]
    f = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.shade_smooth() if hasattr(me, 'shade_smooth') else None; me.update()
    o = obj(me, m, a, (0, 0, 0), name); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; return o
def ball(c, r, m, sc=(1, 1, 1), n=20, name='ball'):
    v, f = [(0, 0, 1)], []; R = n // 2
    for i in range(1, R):
        p = math.pi * i / R
        for j in range(n): t = 2 * math.pi * j / n; v.append((math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)))
    v.append((0, 0, -1)); k = lambda i, j: 1 + (i - 1) * n + j % n
    for j in range(n):
        f.append((0, k(1, j), k(1, j + 1))); f.append((len(v) - 1, k(R - 1, j + 1), k(R - 1, j)))
        for i in range(1, R - 1): f.append((k(i, j), k(i + 1, j), k(i + 1, j + 1), k(i, j + 1)))
    me = bpy.data.meshes.new(name); me.from_pydata([(x * r * sc[0], y * r * sc[1], z * r * sc[2]) for x, y, z in v], [], f); me.shade_smooth(); me.update()
    return obj(me, m, c, name=name)
def light(kind, loc, e, col=(1, 1, 1), size=.5, target=None, spot=60, blend=.6, name='L'):
    l = bpy.data.lights.new(name, kind); l.energy = e; l.color = col
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    if kind == 'SPOT': l.spot_size = math.radians(spot); l.spot_blend = blend
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); o.location = loc
    if target is not None: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
def world(col, s=1):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = s
def fog(c, s, dens, col=(1, 1, 1), aniso=.3):
    o = box(c, s, None, name='fog'); m = bpy.data.materials.new('fog'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    v = nt.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = dens; v.inputs['Color'].default_value = (*col, 1); v.inputs['Anisotropy'].default_value = aniso
    out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(v.outputs[0], out.inputs['Volume']); o.data.materials.append(m); return o
smooth = lambda u: (lambda u: u * u * (3 - 2 * u))(min(max(u, 0), 1))
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def camera(fn, n, lens=50, fstop=None, every=1):
    """fn(u) -> (loc, target[, focus_point]); keyed every frame"""
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .01
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    o.rotation_mode = 'QUATERNION'; pq = None
    for f in range(1, n + 1, every):
        r = fn((f - 1) / max(1, n - 1)); loc, tgt = Vector(r[0]), Vector(r[1]); fo = Vector(r[2]) if len(r) > 2 else tgt
        q = (tgt - loc).to_track_quat('-Z', 'Y')
        if pq and pq.dot(q) < 0: q.negate()
        pq = q; o.location = loc; o.rotation_quaternion = q; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
        if fstop: c.dof.focus_distance = (fo - loc).length; c.dof.keyframe_insert('focus_distance', frame=f)
    return o
def text(s, loc, size, m, rot=(0, 0, 0), align='CENTER', font='/usr/share/fonts/opentype/inter/Inter-Bold.otf', ext=0):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = align; c.align_y = 'CENTER'; c.extrude = ext
    if font: c.font = bpy.data.fonts.load(font, check_existing=True)
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; c.materials.append(m); return o
def image_mat(path, rough=.35, emit=0):
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if emit: nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m
def go(arg=None, scale=100, hook=None):
    import time
    s = bpy.context.scene; name = s['name']; arg = arg or (sys.argv[1] if len(sys.argv) > 1 else '1'); scale = int(os.environ.get('SCALE', scale)); s.render.resolution_percentage = scale
    out = os.path.join(HERE, 'out', name); os.makedirs(out, exist_ok=True)
    if arg == 'all': fr = range(s.frame_start, s.frame_end + 1)
    elif '-' in arg: a, b = map(int, arg.split(':')[0].split('-')); fr = range(a, b + 1, int(arg.split(':')[1]) if ':' in arg else 1)
    else: fr = [int(x) for x in arg.split(',')]
    for f in fr:
        p = f'{out}/{f:04d}.png' if scale == 100 and '-' in arg + ('-' if arg == 'all' else '') else f'{out}/test_{f:04d}.png'
        if 'test_' not in p and os.path.exists(p) and os.path.getsize(p) > 1000: continue
        t = time.time(); s.frame_set(f); hook and hook(f); s.render.filepath = p; bpy.ops.render.render(write_still=True); print(name, f, round(time.time() - t, 1), 's', flush=True)

# ---------------- cast-resin runner figurines ----------------
import numpy as np
def limb_pts(ph):
    """joint positions of a sprinter at stride phase ph (radians), facing +Y, pelvis height ~.98"""
    J = {}; bob = .03 * math.cos(2 * ph); hip = Vector((0, 0, .98 + bob)); lean = math.radians(9)
    up = Vector((0, math.sin(lean), math.cos(lean))); neck = hip + up * .54; J['hip'], J['neck'] = hip, neck
    J['head'] = neck + Vector((0, .05, .17)); J['chest'] = hip + up * .36
    for sd, off in ((1, 0), (-1, math.pi)):
        p = ph + off; h = hip + Vector((sd * .09, 0, -.02)); th = math.radians(14 + 47 * math.sin(p)); kn = math.radians(22 + 78 * max(0, math.sin(p + 1.15)) ** 1.2 if math.cos(p) > -.35 or math.sin(p) < 0 else 22 + 30 * max(0, math.sin(p)))
        k = h + Vector((0, math.sin(th), -math.cos(th))) * .45; sh = th - kn; a = k + Vector((0, math.sin(sh), -math.cos(sh))) * .44; ft = sh + math.radians(62)
        J[f'h{sd}'], J[f'k{sd}'], J[f'a{sd}'] = h, k, a; J[f't{sd}'] = a + Vector((0, math.sin(ft), -math.cos(ft))) * .19
        s = neck + Vector((sd * .165, 0, -.075)); ar = math.radians(-8 - 48 * math.sin(p)); e = s + Vector((sd * .04, math.sin(ar), -math.cos(ar))) * .29
        fa = ar + math.radians(92 - 12 * math.sin(p)); w = e + Vector((-sd * .10, math.sin(fa), -math.cos(fa))) * .25
        J[f's{sd}'], J[f'e{sd}'], J[f'w{sd}'] = s, e, w
    return J
def figure_mesh(ph, kit=1, baton=False):
    """returns mesh with material slots: 0 skin, 1 top, 2 shorts, 3 shoes, 4 hair, 5 baton"""
    J = limb_pts(ph); P = []       # (a, b, ra, rb, slot)
    P += [(J['hip'] + Vector((0, 0, .02)), J['chest'], .115, .15, 1), (J['chest'], J['neck'] - Vector((0, 0, .06)), .15, .12, 1), (J['neck'] - Vector((0, 0, .05)), J['head'] - Vector((0, .02, .06)), .055, .055, 0),
          (J['head'], J['head'] + Vector((0, 0, .05)), .098, .098, 0), (J['head'] + Vector((0, -.018, .06)), J['head'] + Vector((0, -.018, .07)), .095, .095, 4), (J['s1'], J['s-1'], .056, .056, 1), (J['h1'], J['h-1'], .088, .088, 2)]
    for sd in (1, -1):
        m = J[f'h{sd}'].lerp(J[f'k{sd}'], .55); P += [(J[f'h{sd}'], m, .092, .078, 2), (m, J[f'k{sd}'], .08, .058, 0), (J[f'k{sd}'], J[f'k{sd}'].lerp(J[f'a{sd}'], .35), .057, .064, 0), (J[f'k{sd}'].lerp(J[f'a{sd}'], .35), J[f'a{sd}'], .064, .036, 0),
              (J[f'a{sd}'], J[f't{sd}'], .045, .035, 3), (J[f's{sd}'], J[f'e{sd}'], .052, .041, 0), (J[f'e{sd}'], J[f'w{sd}'], .042, .032, 0), (J[f'w{sd}'], J[f'w{sd}'] + (J[f'w{sd}'] - J[f'e{sd}']).normalized() * .06, .038, .036, 0)]
    if baton: w = J['w1']; d = (J['w1'] - J['e1']).normalized(); u = Vector((0, d.z, -d.y)); P.append((w + d * .04 - u * .13, w + d * .04 + u * .16, .022, .022, 5))
    A = np.array([p[0] for p in P]); B = np.array([p[1] for p in P]); ra = np.array([p[2] for p in P]); rb = np.array([p[3] for p in P]); sl = [p[4] for p in P]
    import bmesh; bm = bmesh.new(); tmp = []
    for a, b, r1, r2, _ in P:
        o1 = cyl(a, b if (Vector(b) - Vector(a)).length > .002 else Vector(b) + Vector((0, 0, .003)), r1, None, r2, 14); o2, o3 = ball(a, r1, None, n=14), ball(b, r2, None, n=14); tmp += [o1, o2, o3]
    bpy.context.view_layer.update()
    for o in tmp: me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me)
    for o in tmp: bpy.data.objects.remove(o)
    me = bpy.data.meshes.new('fig'); bm.to_mesh(me); o = obj(me, None); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .014; sm = o.modifiers.new('s', 'SMOOTH'); sm.factor = .5; sm.iterations = 5
    dg = bpy.context.evaluated_depsgraph_get(); out = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    C = np.array([p.center[:] for p in out.polygons]); D = B - A; L = np.maximum((D ** 2).sum(1), 1e-9); t = np.clip(((C[:, None] - A) * D).sum(2) / L, 0, 1); dist = np.linalg.norm(C[:, None] - (A + D * t[..., None]), axis=2) - (ra + (rb - ra) * t)
    ix = np.array(sl)[dist.argmin(1)]; out.polygons.foreach_set('material_index', ix.astype(np.int32)); out.polygons.foreach_set('use_smooth', np.ones(len(C), bool)); out.update()
    for _ in range(6): out.materials.append(None)
    return out
class Runner:
    """a painted figurine on a small round base; stride advances 'on twos' like stop motion"""
    def __init__(s, meshes, x, mats, base, phase0=0, h=1.0):
        s.m = meshes; s.o = bpy.data.objects.new('run', meshes[0]); bpy.context.collection.objects.link(s.o); s.x = x; s.p0 = phase0; s.z = [min(v.co.z for v in m.vertices) for m in meshes]; s.o.scale = (h, h, h)
        for i, m in enumerate(mats): s.o.material_slots[i].link = 'OBJECT'; s.o.material_slots[i].material = m
        s.b = cyl((x, 0, 0), (x, 0, .035), .3, base, n=40); s.b.rotation_mode = 'XYZ'
    def set(s, y, k):
        s.o.data = s.m[(k + s.p0) % len(s.m)]; s.o.location = (s.x, y, .034 - s.z[(k + s.p0) % len(s.m)] * s.o.scale[2]); s.b.location = (s.x, y, .002)
