"""Miniature LA block at 2 a.m. (Oct 31, 2008, 29th St near Vermont): empty sidewalk, one streetlight, parked cars, a car's headlights come on.
A model-set recreation: no people hurt, no weapon, no shooters shown."""
from lib import *
N = 300
s = reset('street', N, spp=12, exposure=.35)
random.seed(4)
world((.012, .018, .035), 1)
road = mat('road', (.035, .036, .04), .33, bump=.35, bscale=9); walk = mat('walk', (.23, .22, .2), .8, bump=.25, bscale=30)
curb = mat('curb', (.3, .29, .27), .7); wall = mat('wall', (.42, .30, .20), .85, bump=.2, bscale=40); wall2 = mat('wall2', (.26, .30, .30), .85, bump=.2, bscale=40)
dark = mat('dark', (.03, .03, .035), .5); trunk = mat('trunk', (.16, .11, .07), .9); leaf = mat('leaf', (.035, .09, .035), .7)
lawn = mat('lawn', (.03, .06, .022), .95, bump=.6, bscale=25); [box((sg * 11.7, 0, -.02), (10, 60, .1), lawn) for sg in (-1, 1)]
line = mat('line', (.7, .55, .12), .6); metal = mat('metal', (.12, .13, .13), .45, .6)
warm = mat('warm', (1, .62, .28), emit=5); lamp = mat('lamp', (1, .66, .32), emit=60); orange = mat('pump', (.85, .28, .04), .5)
box((0, 0, -.05), (9, 60, .1), road)
for y in range(-14, 15): box((0, y * 1.9, .003), (.09, 1.0, .006), line)
for sx in (-1, 1):
    box((sx * 5.6, 0, .02), (2.2, 60, .16), walk, .02); box((sx * 4.47, 0, .02), (.12, 60, .18), curb, .02)
    for y in range(-28, 29, 1): box((sx * 5.6, y * 1.0, .101), (2.2, .012, .003), dark)
def house(x, y, w, d, h, m, lit):
    sg = 1 if x > 0 else -1
    box((x, y, h / 2), (w, d, h), m, .03); box((x, y, h + .06), (w + .3, d + .3, .14), dark, .02)
    f = x - sg * w / 2
    for k, wy in enumerate((-d * .28, d * .28)):
        box((f - sg * .01, y + wy, h * .55), (.05, d * .2 + .1, h * .32 + .1), dark); box((f - sg * .03, y + wy, h * .55), (.04, d * .2, h * .32), warm if (k + lit) % 3 == 0 and lit else dark)
    box((f - sg * .03, y, h * .35), (.06, .55, h * .7), dark); box((f - sg * .5, y, .12), (1, .9, .2), walk, .02)
for i, y in enumerate((-22, -14, -6.5, 1.5, 9, 16.5, 24)):
    house(9.8, y, 4.2, 5.6, 2.7 + .7 * (i % 3), (wall, wall2)[i % 2], (i * 2 + 1) % 3); house(-9.8, y + 1.5, 4.2, 5.4, 2.9 + .6 * ((i + 1) % 3), (wall2, wall)[i % 2], i % 3)
def palm(x, y, h):
    p = [(x, y, 0)]; lx = random.uniform(-.3, .3)
    for k in range(6): a = p[-1]; b = (x + lx * ((k + 1) / 6) ** 2, y, h * (k + 1) / 6); cyl(a, b, .14 - .012 * k, trunk, .128 - .012 * k, 10); p.append(b)
    t = Vector(p[-1])
    for k in range(15):
        a = 2 * math.pi * k / 15 + random.uniform(-.1, .1); L = random.uniform(1.3, 1.8); up = random.uniform(-.1, .6); d = Vector((math.cos(a), math.sin(a), 0)); sd = Vector((-d.y, d.x, 0)); v, f = [], []
        for j in range(7):
            q = j / 6; c = t + d * L * q + Vector((0, 0, up * q * 1.6 - 1.5 * q * q)); wd = .17 * math.sin(math.pi * min(1, .15 + q * .85)); v += [tuple(c - sd * wd - Vector((0, 0, wd * .5))), tuple(c), tuple(c + sd * wd - Vector((0, 0, wd * .5)))]
            if j: b = 3 * j; f += [(b - 3, b - 2, b + 1, b), (b - 2, b - 1, b + 2, b + 1)]
        me = bpy.data.meshes.new('fr'); me.from_pydata(v, [], f); me.update(); obj(me, leaf)
for x, y, h in ((5.9, -9, 6.2), (5.9, 5, 6.8), (5.9, 19, 6.4), (-5.9, -3, 6.6), (-5.9, 12, 7), (-5.9, 24, 6.2)): palm(x, y, h)
def post(x, y, on, sg):
    cyl((x, y, .1), (x, y, 4.6), .06, metal, .045); cyl((x, y, 4.55), (x - sg * 1.3, y, 4.8), .035, metal); box((x - sg * 1.4, y, 4.78), (.5, .22, .1), metal, .03)
    if on: box((x - sg * 1.4, y, 4.72), (.36, .15, .03), lamp); light('SPOT', (x - sg * 1.4, y, 4.66), 1500, (1, .63, .30), .08, (x - sg * 1.2, y, 0), 118, .8)
post(5.1, 0, True, 1); post(-5.1, 17, True, -1); post(5.1, -19, False, 1)
def car(x, y, col, heading=1, on=False, nm='c'):
    m = mat('car' + nm, col, .25, .2, coat=1); gl = mat('glass', (.01, .012, .015), .08); ty = mat('tyre', (.012, .012, .012), .8); rim = mat('rim', (.5, .5, .5), .3, 1)
    P = [(-2.1, .35), (-2.12, .72), (-1.75, .86), (-1.05, .90), (-.55, 1.30), (.70, 1.32), (1.35, .92), (2.05, .82), (2.12, .5), (2.08, .33)]
    v = [(px * heading * 0 + (sd * (.86 if pz < 1 else .66)), px * heading, pz) for sd in (-1, 1) for px, pz in P]; n = len(P)
    f = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('car'); me.from_pydata(v, [], f); me.update(); import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); o = obj(me, m, (x, y, 0)); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3
    for sd in (-1, 1): box((x + sd * .745, y + .05 * heading, 1.1), (.03, 1.45, .26), gl, .01, (0, sd * -.33, 0))
    box((x, y + 1.02 * heading, 1.12), (1.2, .03, .46), gl, .01, (-.98 * heading, 0, 0)); box((x, y - .82 * heading, 1.1), (1.2, .03, .46), gl, .01, (.88 * heading, 0, 0))
    for sd in (-1, 1):
        for wy in (-1.35, 1.38): cyl((x + sd * .7, y + wy, .33), (x + sd * .9, y + wy, .33), .33, ty, n=28); cyl((x + sd * .88, y + wy, .33), (x + sd * .91, y + wy, .33), .2, rim, n=20)
        hl = mat('head' + nm, (1, .93, .78), .2, emit=.01 if on else 0); box((x + sd * .6, y + 2.1 * heading, .66), (.36, .07, .14), hl, .02); box((x + sd * .62, y - 2.12 * heading, .68), (.32, .05, .12), mat('tail', (.35, .01, .01), .3), .02)
    return hl
car(3.35, -7.5, (.10, .12, .16), -1, nm='a'); car(3.35, 22, (.35, .34, .32), -1, nm='b'); car(-3.35, 9.5, (.16, .03, .03), 1, nm='d'); car(3.35, 15.5, (.04, .07, .05), -1, nm='e'); car(-3.35, -9, (.3, .3, .33), 1, nm='f')
hl = car(-1.55, 13, (.02, .02, .022), -1, True, 'x')            # the car: dark, then its headlights come on
b = hl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; ON = int(N * .62)
for f, v in ((ON - 1, 0), (ON, 90)): b.default_value = v; b.keyframe_insert('default_value', frame=f)
for sd in (-1, 1):
    l = light('SPOT', (-1.55 + sd * .6, 10.8, .66), 0, (1, .92, .78), .05, (-1.55 + sd * 1.0, -3, .25), 46, .5)
    for f, v in ((ON - 1, 0), (ON, 5200)): l.data.energy = v; l.data.keyframe_insert('energy', frame=f)
for x, y in ((7.35, 1.0), (7.3, 1.55), (-7.4, 3.2)):           # Halloween: jack-o'-lanterns on the steps
    ball((x, y, .34), .2, orange, (1, 1, .82)); ball((x - .16 * (1 if x > 0 else -1), y, .34), .07, warm); light('POINT', (x - .3 * (1 if x > 0 else -1), y, .4), 5, (1, .5, .15), .05)
for (x, y, r) in ((4.95, -1.6, .2), (6.2, -4.4, .15)): cyl((x, y, .1), (x, y, .1 + r * 3.4), r, dark, r * 1.15)
light('AREA', (-14, -6, 16), 420, (.35, .5, 1), 12, (0, 6, 0))   # moon
# fog((0, 4, 5), (30, 62, 10.4), .016, (.8, .86, 1), .45)
def cam(u):
    e = smooth(u); return lerp((5.35, -11.8, 1.35), (5.2, -5.2, 1.05), e), lerp((3.2, 4, 1.9), (.9, 12, 1.2), e), lerp((5.2, 0, 1), (2, 12, 1), e)
camera(cam, N, 30, 2.2)
for l in bpy.data.actions:
    pass
go()
