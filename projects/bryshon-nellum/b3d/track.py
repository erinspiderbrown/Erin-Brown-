"""Miniature home straight. Scene 'trials': 2012 US Olympic Trials 400 m final, last ~3 s, slowed 2.6x. The gaps are the REAL finishing times
(44.12, 44.49, 44.80, 44.88, 44.96, 45.24) at 8.0 m/s; lane order is illustrative. Scene 'relay': London heat anchor, USA and Bahamas level (both 2:58.87).
usage: SCENE=trials|relay python track.py [frames]"""
from lib import *
SC = os.environ.get('SCENE', 'trials'); N = 255 if SC == 'trials' else 135
s = reset(SC, N, spp=int(os.environ.get('SPP', 10)), exposure=.0); random.seed(2)
world((.010, .014, .028), 1)
red = mat('track', (.20, .030, .018), .85, bump=.5, bscale=70); white = mat('white', (.82, .82, .80), .6); grass = mat('grass', (.035, .11, .03), .9, bump=.6, bscale=30); conc = mat('conc', (.16, .16, .17), .8)
LW = 1.22; X = lambda l: (l - 4.5) * LW
box((0, -15, -.05), (8 * LW + .8, 75, .1), red)
for i in range(9): box((-4 * LW + i * LW, -15, .002), (.055, 75, .006), white)
box((0, 0, .003), (8 * LW, .07, .008), white)
box((-4 * LW - 8.4, -15, -.06), (16, 75, .1), grass); box((4 * LW + 8.4, -15, -.06), (16, 75, .1), conc)
for l in range(1, 9): text(str(l), (X(l), 1.0, .008), .75, white, (0, 0, math.pi if SC == 'trials' else 0), ext=.001)
st = mat('stand', (.05, .055, .07), .8); crowd = [mat(f'cr{i}', c, .8) for i, c in enumerate(((.42, .36, .30), (.12, .16, .3), (.4, .08, .07), (.5, .5, .48), (.45, .33, .06), (.05, .05, .06)))]
import bmesh
for sg in (1,):
    for r in range(11): box((sg * (9.2 + r * .85), -14, .35 + r * .42), (.85, 64, .7 + r * .1), st)
    groups = {m: [] for m in range(6)}
    for r in range(11):
        for k in range(105):
            if random.random() < .86: groups[random.randrange(6)].append((sg * (9.1 + r * .85) + random.uniform(-.1, .1), -44 + k * .58 + random.uniform(-.12, .12), .95 + r * .42 + r * .05 + random.uniform(-.05, .08)))
    _po = ball((0, 0, 0), 1, None, n=8); proto = _po.data; bpy.data.objects.remove(_po)
    for g, pts in groups.items():
        bm = bmesh.new()
        for p in pts:
            for (dz, rr, zz) in ((0, .2, .3), (.38, .12, .14)):
                b0 = len(bm.verts); me = proto.copy()
                from mathutils import Matrix
                me.transform(Matrix.Translation((p[0], p[1], p[2] + dz)) @ Matrix.Diagonal((rr, rr, zz, 1))); bm.from_mesh(me); bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new('crowd'); bm.to_mesh(me); obj(me, crowd[g])
box((4 * LW + 1.3, -15, .45), (.1, 75, .9), mat('board', (.05, .07, .16), .5))
em = mat('flood', (1, .95, .86), emit=45)
for y in (-34, -12, 10):
    for x in (-15, 19): cyl((x, y, 0), (x, y, 11), .12, conc); [box((x + dx * .5, y, 11 + dz * .45), (.4, .12, .34), em) for dx in (-1.5, -.5, .5, 1.5) for dz in (0, 1)]
light('AREA', (-13, 6, 12), 3600, (1, .95, .88), 3, (0, -8, 0)); light('AREA', (15, -12, 12), 3000, (.82, .9, 1), 3, (0, -6, 0)); light('AREA', (-6, -34, 10), 2600, (1, .85, .7), 3, (0, -8, .5))
K = 8
ivory = mat('ivory', (.62, .58, .50), .5); brown = mat('skin', (.17, .075, .035), .45); hair = mat('hair', (.012, .010, .009), .7)
card = mat('cardinal', (.36, .012, .018), .42); gold = mat('gold', (.80, .46, .03), .4); goldb = mat('goldb', (.75, .45, .08), .25, .8); blk = mat('base', (.03, .03, .035), .3, coat=.6)
navy = mat('navy', (.012, .025, .11), .42); usr = mat('usred', (.5, .02, .02), .45); aqua = mat('aqua', (.0, .32, .40), .42); yel = mat('yel', (.8, .55, .02), .42)
F1 = [figure_mesh(2 * math.pi * i / K, baton=SC == 'relay') for i in range(K)]
nell = (brown, card, card, gold, hair, gold); man = (brown, card, card, white, hair, gold); iv = (ivory,) * 6
V, SLOW = 8.0, 2.6
if SC == 'trials':
    R = [(5, 44.12, iv, 0), (6, 44.49, iv, 3), (4, 44.80, nell, 1), (3, 44.88, man, 5), (7, 44.96, iv, 6), (2, 45.24, iv, 2)]
    T0 = 45.02 - (N - 1) / FPS / SLOW; run = [(Runner(F1, X(l), m, goldb if m is nell else blk, p), t) for l, t, m, p in R]
    def hook(f):
        t = T0 + (f - 1) / FPS / SLOW
        for r, tt in run: r.set((t - tt) * V if t < tt else (t - tt) * V * .92, (f - 1) // 4)
    def cam(u):
        t = T0 + u * (N - 1) / FPS / SLOW; y = (t - 44.80) * V; e = smooth((u - .42) / .5)
        yy = y if y < 0 else 1.1 * (1 - math.exp(-y / 1.1))
        a = ((X(4) - 1.9, yy + 4.5, .75), (X(4) + .22, yy, 1.02)); b = ((X(4) - 3.1, yy + 4.6, 1.5), (X(4) + .55, yy - .5, .72))
        return lerp(a[0], b[0], e), lerp(a[1], b[1], e), (X(4), y, 1)
    camera(cam, N, 38, 2.2)
else:
    a = Runner(F1, X(5), (brown, navy, usr, white, hair, gold), goldb, 0); b = Runner(F1, X(4), (brown, aqua, aqua, yel, hair, gold), blk, 4); c = [Runner(F1, X(l), iv, blk, p) for l, p in ((3, 2), (6, 5))]
    def hook(f):
        t = (f - 1) / FPS / SLOW; d = N / FPS / SLOW; y = (t - d + .10) * V
        a.set(y, (f - 1) // 4); b.set(y, (f - 1) // 4); [r.set(y - 24 + i * 3, (f - 1) // 4) for i, r in enumerate(c)]
    def cam(u):
        d = N / FPS / SLOW; y = (u * d - d + .10) * V; e = smooth(u)
        return (X(4.5) + 2.0 - .9 * e, y + 5.0 - 1.1 * e, .6 + .3 * e), (X(4.5), y - .1, .98), (X(4.6), y, 1.05)
    camera(cam, N, 34, 2.4)
go(hook=hook)
