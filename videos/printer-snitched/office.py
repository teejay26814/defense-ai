import sys; S_='/tmp/claude-0/s/858827397796/scratchpad/b3/'; sys.path.insert(0, S_ + 'src'); import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
from person import *
O = S_ + 'out/'; SC = bpy.context.scene; col = SC.collection
def m(name, c=(.5, .5, .5), r=.5, met=0, em=None, es=1., tex=None, bump=0, wood=False, coat=0):
    a = bpy.data.materials.new(name); a.use_nodes = True; N, L = a.node_tree.nodes, a.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = met; b.inputs['Coat Weight'].default_value = coat
    if em: b.inputs['Emission Color'].default_value = (*em, 1); b.inputs['Emission Strength'].default_value = es
    if tex: t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(O + tex, check_existing=True); L.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = es
    if wood:
        co = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 14, 14); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = 1.2; cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].position = .72; cr.color_ramp.elements[0].color = (*[x*.45 for x in c], 1); cr.color_ramp.elements[1].color = (*c, 1); L.new(co.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector']); L.new(n.outputs[0], cr.inputs[0]); L.new(cr.outputs[0], b.inputs['Base Color']); bump = bump or .08; nn = n
    if bump:
        if not wood: nn = N.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 180; nn.inputs['Detail'].default_value = 4
        u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .004; L.new(nn.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    return a
def box(n, c, s, mt, bev=.006, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.name = n; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(mt)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; bpy.ops.object.shade_auto_smooth()
    return o
def plane(n, c, s, mt, rot=(0, 0, 0)): bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.name = n; o.scale = (*s, 1); o.data.materials.append(mt); return o
def cyl(n, a, b, r, mt, r2=None, v=40):
    a, b = Vector(a), Vector(b); d = b - a; bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2 or r, depth=d.length, location=(a + b)/2, rotation=d.to_track_quat('Z', 'Y').to_euler()); o = bpy.context.object; o.name = n; o.data.materials.append(mt); bpy.ops.object.shade_auto_smooth(); q = o.modifiers.new('b', 'BEVEL'); q.width = .0015; q.segments = 2; return o
def light(n, k, loc, to, e, c, size=.5, sy=None, blend=.5, ang=40):
    l = bpy.data.lights.new(n, k); l.energy = e; l.color = c; o = bpy.data.objects.new(n, l); col.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if k == 'AREA': l.size = size; l.shape = 'RECTANGLE' if sy else 'DISK'; l.size_y = sy or size
    if k == 'SPOT': l.spot_size = math.radians(ang); l.spot_blend = blend; l.shadow_soft_size = size
    return o
DESK = .74
wood = m('desk', (.20, .095, .042), .38, wood=True, coat=.08); dark = m('dark', (.018, .02, .026), .45); grey = m('grey', (.12, .13, .15), .5, bump=.05); white = m('white', (.55, .56, .58), .45, bump=.03); wall = m('wall', (.045, .055, .075), .9, bump=.15); metal = m('metal', (.05, .05, .055), .28, 1.); black = m('black', (.006, .006, .008), .22, coat=.4)
box('desk', (0, 0, DESK - .02), (2.1, .86, .04), wood, .008); box('floor', (0, 3, -.02), (9, 9, .04), m('carpet', (.02, .024, .034), .95, bump=.3), 0)
# the wall of windows, blinds half up, and the city
city = plane('city', (.2, 7.2, 1.7), (9.6, 4.8), m('city', (0, 0, 0), 1, tex='city.png', es=2.6), (math.pi/2, 0, 0))
for x in np.arange(-3.6, 3.7, 1.2): box('mul', (x, 3.6, 1.6), (.05, .08, 3.2), dark, .004)
for z in (.82, 2.75): box('rail', (0, 3.6, z), (8, .09, .06), dark, .004)
box('sill', (0, 3.62, .4), (8, .1, .8), wall, 0); [box('slat', (0, 3.52, 2.72 - i*.045), (8, .035, .003), grey, 0, (.5, 0, 0)) for i in range(11)]; box('ceil', (0, 3, 2.95), (9, 9, .04), wall, 0); box('sidewall', (2.3, 2.2, 1.5), (.08, 4.2, 3), wall, 0)
# other desks, everybody has gone home
for dx, dy in ((-1.65, 2.35), (.95, 2.75)):
    box('d2', (dx, dy, .72), (1.3, .6, .035), wood); box('mon', (dx, dy - .02, 1.05), (.56, .025, .33), black, .006); box('st', (dx, dy + .03, .82), (.05, .03, .2), dark); box('ch', (dx + .1, dy - .62, .78), (.44, .06, .5), dark, .025)
# the printer
PX, PY = .80, 1.02; box('cab', (PX, PY, .36), (.62, .52, .72), grey, .01); box('pr', (PX, PY, .88), (.56, .46, .30), white, .025); box('pr2', (PX, PY + .02, 1.06), (.52, .40, .09), dark, .02); box('slot', (PX, PY - .225, .90), (.42, .03, .05), black, .004); box('tray', (PX, PY - .27, .865), (.40, .15, .012), white, .005); plane('outpage', (PX, PY - .275, .876), (.21, .15), m('pg', (.8, .8, .78), .8)); box('pan', (PX - .12, PY - .215, 1.055), (.22, .03, .12), black, .006, (-.35, 0, 0)); plane('scr', (PX - .12, PY - .235, 1.058), (.185, .098), m('scr', (0, 0, 0), .3, tex='screen.png', es=3.2), (math.pi/2 - .35, 0, 0)); box('led', (PX + .08, PY - .232, 1.05), (.022, .012, .012), m('led', em=(.1, 1, .45), es=14), .003)
# desk things
box('kb', (-.47, -.02, DESK + .012), (.34, .13, .02), dark, .006, (0, 0, .25)); [box('key', (-.47 + math.cos(.25)*(i - 5)*.027 - math.sin(.25)*(j - 1.5)*.028, -.02 + math.sin(.25)*(i - 5)*.027 + math.cos(.25)*(j - 1.5)*.028, DESK + .026), (.021, .021, .008), grey, .003, (0, 0, .25)) for i in range(11) for j in range(4)]
cyl('mug', (.50, .10, DESK), (.50, .10, DESK + .095), .042, m('mug', (.45, .07, .03), .3, coat=.5)); cyl('cof', (.50, .10, DESK + .094), (.50, .10, DESK + .0965), .037, m('cof', (.02, .008, .004), .1))
# ---- the letter: blue light shows the dots
PG = Vector((.03, -.13, DESK + .0025)); PR = -.10; page = plane('letter', PG, (.27, .382), m('tmp'), (0, 0, PR)); a = page.data.materials[0]; N, L = a.node_tree.nodes, a.node_tree.links; b = N['Principled BSDF']; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(O + 'letter.png'); d = N.new('ShaderNodeTexImage'); d.image = bpy.data.images.load(O + 'dots.png'); d.image.colorspace_settings.name = 'Non-Color'; b.inputs['Roughness'].default_value = .8; dk = N.new('ShaderNodeMix'); dk.data_type = 'RGBA'; dk.blend_type = 'MULTIPLY'; dk.inputs[0].default_value = 1; dk.inputs[7].default_value = (.40, .42, .55, 1); L.new(t.outputs[0], dk.inputs[6]); dm = N.new('ShaderNodeMix'); dm.data_type = 'RGBA'; dm.inputs[7].default_value = (.02, .012, 0, 1); L.new(dk.outputs[2], dm.inputs[6]); L.new(dm.outputs[2], b.inputs['Base Color'])
g = N.new('ShaderNodeNewGeometry'); v = N.new('ShaderNodeVectorMath'); v.operation = 'DISTANCE'; v.inputs[1].default_value = PG + Vector((.0, .035, 0)); L.new(g.outputs['Position'], v.inputs[0]); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = .15; r.inputs[2].default_value = .055; L.new(v.outputs['Value'], r.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(r.outputs[0], mu.inputs[0]); L.new(d.outputs[0], mu.inputs[1]); L.new(mu.outputs[0], dm.inputs[0]); m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = 5.; L.new(mu.outputs[0], m2.inputs[0]); b.inputs['Emission Color'].default_value = (1., .62, .0, 1); L.new(m2.outputs[0], b.inputs['Emission Strength'])
# ---- the person
P = Person('you', MAN('african', .3, 0, .15), 'young_african_male', 'short04', 'male_casualsuit05', haircol=(.02, .016, .014), tint=None); P.arm.location = (0, .56, .42); bpy.context.view_layer.update()
P.face({'eyebrows-left-inner-up': .5, 'eyebrows-right-inner-up': .5, 'eyebrows-left-up': .7, 'eyebrows-right-up': .7, 'mouth-open': .22, 'eye-left-opened-up': .6, 'eye-right-opened-up': .6})
for bn, dg in (('spine05', 14), ('spine03', 12), ('spine01', 8), ('neck01', 0), ('neck03', 0), ('head', -4)): P.rot(bn, (1, 0, 0), dg)
P.rot('head', (0, 0, 1), -6); P.rot('head', (0, 1, 0), 4)
P.rot('clavicle.R', (0, 1, 0), 0)
WRr = Vector((-.23, .02, .99)); P.arm_to('R', WRr, (-.75, .35, .75)); ax0 = (PG - Vector((-.17, -.03, .96))).normalized(); fR = Vector((.62, -.62, .30)); fR = (fR - ax0*fR.dot(ax0)).normalized(); P.hand('R', fR, fR.cross(ax0)); P.curl('R', 66, split=(.95, 1.15, .8))
P.arm_to('L', (.27, .12, DESK + .080), (.62, .45, .80)); P.hand('L', (-.60, -.80, -.12), (0, 0, -1)); P.curl('L', -10, split=(1, 1, .5))
TG = PG + Vector((0, .035, 0)); 
for e in 'LR': P.aim(f'eye.{e}', lambda e=e: P.tl(f'eye.{e}'), P.hd(f'eye.{e}') + Vector((.06, -.60, -.42)))
# torch in the fist, shining out below the little finger
c1 = (P.hd('finger2-2.R') + P.hd('finger2-1.R') + P.hd('finger2-3.R'))/3; c2 = (P.hd('finger5-2.R') + P.hd('finger5-1.R') + P.hd('finger5-3.R'))/3; mid = (c1 + c2)/2 ; pw = (P.hd('wrist.R') + mid)/2; mid = mid + (pw - mid)*.12; ax = (TG - mid).normalized(); print('fist axis vs beam', round(math.degrees((c2 - c1).angle(ax))), 'mid', [round(x, 3) for x in mid])
cyl('torch', mid - ax*.075, mid + ax*.055, .0135, metal); cyl('torch2', mid + ax*.055, mid + ax*.082, .0135, metal, .021); cyl('torch3', mid + ax*.082, mid + ax*.108, .021, metal); cyl('lens', mid + ax*.1078, mid + ax*.1088, .018, m('lens', em=(.16, .22, 1), es=14)); tip = mid + ax*.112
# ---- light
light('uv', 'SPOT', tip, TG, 8.5, (.02, .045, 1.), .006, blend=.75, ang=62); light('bounce', 'AREA', PG + Vector((0, .02, .03)), P.hd('eye.L'), 20, (.20, .30, 1.), .22)
light('rimwarm', 'AREA', (1.5, 1.25, 1.75), (0, .42, 1.2), 34, (1., .55, .22), .5, 1.2); light('rimcool', 'AREA', (-1.5, 1.7, 2.0), (0, .45, 1.2), 30, (.35, .55, 1.), .8, 1.4); light('fill', 'AREA', (-.9, -1.3, 1.9), (0, .1, 1.25), 26, (.55, .66, 1.), 1.2); light('prn', 'AREA', (PX - .3, .45, 1.6), (PX, PY, .95), 5, (.6, .8, 1.), .5); light('moon', 'AREA', (0, 3.3, 2.6), (0, 1.6, .6), 40, (.3, .45, .9), 5, .8)
W = bpy.data.worlds.new('w'); SC.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.05, .07, .14, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .10
# ---- camera
cam = bpy.data.cameras.new('c'); C = bpy.data.objects.new('c', cam); col.objects.link(C); C.location = (-.27, -1.00, 1.42); LK = Vector((.045, .12, 1.0)); C.rotation_euler = (LK - C.location).to_track_quat('-Z', 'Y').to_euler(); cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.lens = 33.5; cam.dof.use_dof = True; cam.dof.focus_distance = 1.18; cam.dof.aperture_fstop = 2.8; SC.camera = C

print('head', [round(x,2) for x in P.hd('head')], 'top', [round(x,2) for x in P.tl('head')], 'foot', round(P.hd('foot.L').z,2), 'wristR', [round(x,2) for x in P.hd('wrist.R')], 'eye', [round(x,2) for x in P.hd('eye.L')])

print('finger tips L', [round(P.tl(f'finger{i}-3.L').z - DESK, 3) for i in (1,2,3,4,5)])

bm = bpy.data.materials.new('beam'); bm.use_nodes = True; N, L = bm.node_tree.nodes, bm.node_tree.links; N.remove(N['Principled BSDF']); D = (TG - tip).length; tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.10, .18, 1, 1); ad = N.new('ShaderNodeAddShader'); co = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'], sx.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -D/2; mr.inputs[2].default_value = D/2; mr.inputs[3].default_value = .55; mr.inputs[4].default_value = .05; L.new(sx.outputs[2], mr.inputs[0]); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L.new(lw.outputs['Facing'], iv.inputs[1]); pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.6; L.new(iv.outputs[0], pw.inputs[0]); mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L.new(pw.outputs[0], mm.inputs[0]); L.new(mr.outputs[0], mm.inputs[1]); L.new(mm.outputs[0], em.inputs[1]); L.new(tr.outputs[0], ad.inputs[0]); L.new(em.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], N['Material Output'].inputs[0])
bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=.018, radius2=.105, depth=D, end_fill_type='NOTHING', location=(tip + TG)/2, rotation=(TG - tip).to_track_quat('Z', 'Y').to_euler()); bo = bpy.context.object; bo.name = 'beam'; bo.data.materials.append(bm); bpy.ops.object.shade_smooth(); bo.visible_shadow = False; bo.visible_diffuse = False; bo.visible_glossy = False
