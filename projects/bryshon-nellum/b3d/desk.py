"""Real photos as glossy prints on a dark wooden desk under one lamp (stills, moved in 2D by moves.py). TV: dark living room, screen left black;
moves.py lays the 736x416 NBC interview on it at native size.  usage: python desk.py <still> [SCALE=..]"""
from lib import *
C = os.environ.get('CBS', '/tmp/claude-0/s/294193898190/scratchpad/cbs/'); PH = os.path.join(HERE, '..', 'photos', '')
ST = {  # name: [(file, x, y, width, rot deg)], last = on top
 'poly':  [(PH + 'usc_relay_fox.jpg', .55, -.62, .9, -14), (PH + 'beijing2006_fox.jpg', 0, .02, 1.14, 3)],
 'usc':   [(PH + 'beijing2006_fox.jpg', -.5, .66, .9, 12), (PH + 'usc_relay_fox.jpg', .0, .0, 1.14, -3)],
 'london':[(C + '150221741_10.jpg', .45, .68, .9, 9), (C + '150223560_10.jpg', 0, 0, 1.14, -3)],
 'flags': [(C + '150228280.jpg', -.5, .68, .9, -10), (C + '150223856_10.jpg', 0, 0, 1.14, 2.5)],
 'fire':  [(C + '150223856_10.jpg', .5, .7, .9, 11), (C + '150229453.jpg', 0, 0, 1.14, -2.5)]}
name = sys.argv[1]; s = reset(name, 1, res=(1242, 2208), spp=28, exposure=.1)
if name != 'tv':
    world((.02, .025, .04), .6)
    m = mat('wood', (.075, .032, .014), .42, bump=.25, bscale=9, coat=.25); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, .7, 1); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.2; no.inputs['Detail'].default_value = 9
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .32; cr.color_ramp.elements[1].position = .7; cr.color_ramp.elements[0].color = (.022, .009, .004, 1); cr.color_ramp.elements[1].color = (.12, .052, .022, 1)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs['Fac'], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    box((0, 0, -.05), (6, 6, .1), m); pw = mat('paper', (.86, .85, .82), .5)
    for i, (f, x, y, w, r) in enumerate(ST[name]):
        im = bpy.data.images.load(f); h = w * im.size[1] / im.size[0]; z = .004 + i * .012; rr = (0, 0, math.radians(r)); bd = .035
        box((x, y, z), (w + 2 * bd, h + 2 * bd, .004), pw, .002, rr)
        me = bpy.data.meshes.new('p'); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)])
        uv = me.uv_layers.new(); [setattr(uv.data[k], 'uv', p) for k, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.update(); obj(me, image_mat(f, .32), (x, y, z + .0035), rr)
    blk = mat('pen', (.01, .01, .012), .25, coat=.5); gd = mat('clip', (.7, .5, .2), .25, 1)
    cyl((-.55, -.72, .025), (-.18, -.98, .025), .02, blk); cyl((-.18, -.98, .025), (-.13, -1.015, .025), .02, gd, .004)
    light('AREA', (-1.9, 1.5, 1.9), 95, (1, .82, .60), .5, (0, .05, 0)); light('AREA', (1.6, -1.4, 1.6), 9, (.55, .7, 1), 1.2, (0, 0, 0))
    camera(lambda u: ((0, -.78, 2.75), (0, -.04, 0)), 1, 48, 5.6)
else:
    world((.02, .026, .05), 1); wall = mat('wall', (.10, .10, .12), .9, bump=.1); box((0, 1.0, 1), (6, .1, 5), wall); light('AREA', (1.6, -1.2, 2.2), 26, (.45, .55, 1), 1.5, (0, .8, .4)); light('POINT', (-.86, .75, .45), 9, (1, .58, .28), .15); box((0, -3, -.8), (8, 10, .1), mat('floor', (.07, .04, .025), .5, coat=.2))
    wd = mat('cab', (.10, .045, .02), .4, coat=.3); box((0, .65, -.52), (2.3, .5, .46), wd, .01); box((0, .39, -.52), (.012, .02, .44), mat('gap', (.01, .01, .01)))
    sc = 1.30; sh = sc * 416 / 736; blk = mat('bez', (.012, .012, .014), .3, coat=.5); box((0, .62, .18), (sc + .06, .05, sh + .06), blk, .008); box((0, .62, -.27), (.4, .2, .03), blk, .005); box((0, .62, -.23), (.08, .04, .1), blk)
    box((0, .5935, .18), (sc, .002, sh), mat('scr', (.0, .0, .0), .35))
    l = light('AREA', (0, .56, .18), 7, (.62, .76, 1), 1.1, (0, -2, -.1)); light('AREA', (0, .30, -.1), 2.5, (.62, .76, 1), 1.2, (0, .45, -1)); l.visible_camera = False
    lamp = mat('lamp', (1, .62, .30), emit=7); cyl((-.86, .62, -.03), (-.86, .62, .20), .13, lamp, .09); cyl((-.86, .62, -.29), (-.86, .62, -.02), .015, blk); light('POINT', (-.86, .5, .1), 5, (1, .6, .3), .1)
    pot = mat('pot', (.5, .48, .44), .6); cyl((.86, .6, -.29), (.86, .6, -.12), .07, pot, .09); lf = mat('leaf', (.03, .10, .035), .5); random.seed(4)
    for i in range(16): a = random.uniform(0, 6.28); r = random.uniform(.08, .2); cyl((.86, .6, -.13), (.86 + r * math.cos(a), .6 + r * .5 * math.sin(a), random.uniform(.05, .35)), .004, lf, .012, 6)
    camera(lambda u: ((0, -4.8, .16), (0, .6, .02)), 1, 50, None)
    from bpy_extras.object_utils import world_to_camera_view as wv
    import json; bpy.context.view_layer.update(); json.dump([v for x, z in ((-1, 1), (1, -1)) for v in tuple(wv(s, s.camera, Vector((x * sc / 2, .592, .18 + z * sh / 2))))[:2]], open(os.path.join(HERE, '..', 'work', 'tv_screen.json'), 'w'))
go(arg=os.environ.get('FR', '1-1'))
