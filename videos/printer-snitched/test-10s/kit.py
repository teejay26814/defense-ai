"""Shared pieces: materials, boxes, lights, furniture, people helpers."""
import sys; S_ = '/tmp/claude-0/s/858827397796/scratchpad/b3/'; sys.path.insert(0, S_ + 'src'); import bpy, math, random
bpy.ops.wm.read_factory_settings(use_empty=True)
from hair import *
O = S_ + 'out/'; SC = bpy.context.scene; col = SC.collection; src = open(S_ + 'src/office.py').read(); a_ = src.index('def m(name'); b_ = src.index('DESK = .74'); exec(src[a_:b_]); DESK = .74
c_ = src.index('wood = m('); exec(src[c_:src.index("box('desk'")]); warmw = m('warmw', (.30, .15, .07), .42, wood=True, coat=.15); carpet = m('carpet', (.022, .025, .036), .95, bump=.3); ceil = m('ceil', (.10, .11, .13), .9)
V3 = Vector; lerp = lambda a, b, t: V3(a)*(1 - t) + V3(b)*t; cl = lambda x: max(0., min(1., x)); ease = lambda x: cl(x)**2*(3 - 2*cl(x))
def glass(n='glass', c=(.8, .9, 1), a=.06):
    g = bpy.data.materials.new(n); g.use_nodes = True; N, L = g.node_tree.nodes, g.node_tree.links; N.remove(N['Principled BSDF']); t = N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (*[1 - (1 - x)*.3 for x in c], 1); r = N.new('ShaderNodeBsdfGlossy'); r.inputs[1].default_value = .03; x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = a; L.new(t.outputs[0], x.inputs[1]); L.new(r.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0]); return g
def chair(x, y, yaw=0, mt=None):
    R_ = Matrix.Rotation(yaw, 3, 'Z'); p = lambda a, b, c: tuple(R_ @ V3((a, b, c)) + V3((x, y, 0))); k = mt or m('chair', (.03, .035, .045), .7, bump=.15)
    return [box('seat', p(0, 0, .46), (.48, .46, .07), k, .03, (0, 0, yaw)), box('back', p(0, .25, .80), (.44, .055, .50), k, .025, (-.10, 0, yaw)), cyl('post', p(0, 0, .10), p(0, 0, .43), .025, metal), *[cyl('leg', p(0, 0, .09), p(.28*math.cos(a), .28*math.sin(a), .05), .018, metal, v=12) for a in np.arange(5)*1.2566]]
def screen(n, f, c, w, h, rot, es): return plane(n, c, (w, h), m(n, (0, 0, 0), .35, tex=f, es=es), rot)
def monitor(x, y, face=1, tex=None, es=2.2, w=.60, h=.36, z=1.10):          # face=1 looks towards +y
    o = [box('mon', (x, y, z), (w + .03, .028, h + .03), black, .008), box('st', (x, y - .03*face, .90), (.05, .03, .30), dark), box('ft', (x, y - .02*face, DESK + .008), (.24, .18, .014), dark, .005)]
    if tex: o.append(screen('scr_' + tex, tex, (x, y + .0152*face, z), w, h, (math.pi/2, 0, math.pi if face > 0 else 0), es))
    return o
def keyboard(x, y, yaw=0):
    box('kb', (x, y, DESK + .010), (.40, .135, .018), dark, .006, (0, 0, yaw)); c, s = math.cos(yaw), math.sin(yaw)
    k = box('key', (0, 0, 0), (.022, .022, .008), grey, .003)
    for i in range(14):
        for j in range(4): o = k if i == j == 0 else k.copy(); (o is not k) and col.objects.link(o); a, b = (i - 6.5)*.0275, (j - 1.5)*.029; o.location = (x + a*c - b*s, y + a*s + b*c, DESK + .023); o.rotation_euler = (0, 0, yaw)
def person(n, race='african', sex='male', hair=None, outfit='male_casualsuit05', skin=None, shoes='shoes01', haircol=(.02, .016, .014), tint=None, curls=False, macro=None, brows='eyebrow002', eyes='brown', sub=1):
    P = Person(n, macro or MAN(race, .3, 0, .15), skin or f'young_{race}_{sex}', hair, outfit, shoes, eyes, brows, haircol=haircol, tint=tint, sub=sub)
    if curls: crop_hair(P)
    P.rest = {b.name: b.matrix_basis.copy() for b in P.arm.pose.bones}; return P
def begin(P):                       # clean pose, meshes asleep so posing is quick
    for o in P.ob.values():
        for md in o.modifiers: md.show_viewport = False
    for b in P.arm.pose.bones: b.matrix_basis = Matrix()
    bpy.context.view_layer.update()
def sit(P, x, y, yaw=0, hip=.56, lean=0, feet=((-.13, -.42), (.13, -.42))):
    begin(P); P.arm.rotation_euler = (0, 0, yaw); P.arm.location = (x, y, 0); bpy.context.view_layer.update(); P.arm.location.z = hip - P.hd('upperleg01.L').z; bpy.context.view_layer.update(); R_ = Matrix.Rotation(yaw, 3, 'Z')
    if lean: [P.spin(b, Quaternion(R_ @ V3((1, 0, 0)), math.radians(lean*k))) for b, k in (('spine05', .4), ('spine03', .35), ('spine01', .25))]
    for s, (a, b) in zip('RL', feet): f = R_ @ V3((a, b, 0)) + V3((x, y, .10)); P.leg_to(s, f, R_ @ V3((a, b - .3, 1.2)) + V3((x, y, 0)))
    P.F = R_
def stand(P, x, y, yaw=0, lean=0, dz=0):
    begin(P); P.arm.rotation_euler = (0, 0, yaw); P.arm.location = (x, y, 0); bpy.context.view_layer.update(); P.arm.location.z = .085 - P.hd('foot.L').z + dz; bpy.context.view_layer.update(); P.F = Matrix.Rotation(yaw, 3, 'Z')
    if lean: [P.spin(b, Quaternion(P.F @ V3((1, 0, 0)), math.radians(lean*k))) for b, k in (('spine05', .4), ('spine03', .35), ('spine01', .25))]
def look(P, tgt, k=.7, eyes=True):  # head follows, eyes finish the turn
    tgt = V3(tgt); h = P.hd('head'); f = P.F @ V3((0, -1, 0)) if not hasattr(P, 'hf') else P.hf; e = (P.hd('eye.L') + P.hd('eye.R'))/2; now = ((P.tl('eye.L') - P.hd('eye.L')) + (P.tl('eye.R') - P.hd('eye.R'))).normalized(); q = now.rotation_difference((tgt - e).normalized())
    for b, w in (('neck01', .25), ('neck03', .3), ('head', .45)): P.spin(b, Quaternion().slerp(q, w*k))
    if eyes:
        for s in 'LR': P.aim(f'eye.{s}', lambda s=s: P.tl(f'eye.{s}'), tgt)
def key_face(P, **u):
    for o in P.ob.values():
        if o.data.shape_keys:
            for k in o.data.shape_keys.key_blocks:
                if k.name.replace('-', '_') in u: k.value = u[k.name.replace('-', '_')]
def camera(p, t, lens=35, f=2.8, foc=None, roll=0):
    if not SC.camera: d = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', d); col.objects.link(o); SC.camera = o; d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.dof.use_dof = True
    o = SC.camera; p, t = V3(p), V3(t); o.location = p; o.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler(); o.rotation_euler.rotate_axis('Z', roll); o.data.lens = lens; o.data.dof.aperture_fstop = f; o.data.dof.focus_distance = (V3(foc or t) - p).length
def world(c=(.05, .07, .14), k=.1): W = bpy.data.worlds.new('w'); SC.world = W; W.use_nodes = True; b = W.node_tree.nodes['Background']; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = k
def city(y=7.2, es=2.6): plane('city', (.2, y, 1.7), (12, 6), m('city', (0, 0, 0), 1, tex='city.png', es=es), (math.pi/2, 0, 0))
def windows(y, x0=-4.8, x1=4.9):
    for x in np.arange(x0, x1, 1.2): box('mul', (x, y, 1.6), (.05, .08, 3.2), dark, .004)
    for z in (.82, 2.75): box('rail', (0, y, z), (x1 - x0, .09, .06), dark, .004)
    box('sill', (0, y + .02, .4), (x1 - x0, .1, .8), wall, 0)
def printer(PX, PY):
    box('cab', (PX, PY, .36), (.62, .52, .72), grey, .01); box('pr', (PX, PY, .88), (.56, .46, .30), white, .025); box('pr2', (PX, PY + .02, 1.06), (.52, .40, .09), dark, .02); box('slot', (PX, PY - .225, .90), (.42, .03, .05), black, .004); box('tray', (PX, PY - .29, .862), (.40, .20, .012), white, .005); box('pan', (PX - .12, PY - .215, 1.055), (.22, .03, .12), black, .006, (-.35, 0, 0)); box('led', (PX + .08, PY - .232, 1.05), (.022, .012, .012), m('led', em=(.1, 1, .45), es=14), .003)
