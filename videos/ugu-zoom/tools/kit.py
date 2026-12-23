"""Small helpers shared by every level of the zoom: shader maths, mesh building, camera, renderer."""
import bpy, math, random, os, sys, numpy as np
from mathutils import Vector as V, Matrix as M
HERE = os.path.dirname(os.path.abspath(__file__))
def lin(h): return tuple((c/12.92 if c <= .04045 else ((c + .055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (0, 2, 4)))
class X:                                                          # a shader value you can do ordinary maths with
    def __init__(s, nt, k): s.nt, s.k = nt, k
    def m(s, op, *a):
        n = s.nt.nodes.new("ShaderNodeMath"); n.operation = op
        for i, q in enumerate((s, *a)):
            if isinstance(q, X): s.nt.links.new(q.k, n.inputs[i])
            else: n.inputs[i].default_value = q
        return X(s.nt, n.outputs[0])
    __add__ = __radd__ = lambda s, o: s.m("ADD", o)
    __mul__ = __rmul__ = lambda s, o: s.m("MULTIPLY", o)
    __sub__ = lambda s, o: s.m("SUBTRACT", o)
    __rsub__ = lambda s, o: (s*-1) + o
    __truediv__ = lambda s, o: s.m("DIVIDE", o)
    abs = lambda s: s.m("ABSOLUTE"); sin = lambda s: s.m("SINE"); exp = lambda s: s.m("EXPONENT"); frac = lambda s: s.m("FRACT"); pow = lambda s, o: s.m("POWER", o); min = lambda s, o: s.m("MINIMUM", o); max = lambda s, o: s.m("MAXIMUM", o)
    def ss(s, a, b, lo=0, hi=1): n = s.nt.nodes.new("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"; s.nt.links.new(s.k, n.inputs[0]); [n.inputs[i + 1].__setattr__("default_value", q) for i, q in enumerate((a, b, lo, hi))]; return X(s.nt, n.outputs[0])
def attr(nt, name): n = nt.nodes.new("ShaderNodeAttribute"); n.attribute_name = name; return n
def vec(nt, x, y, z=0):
    n = nt.nodes.new("ShaderNodeCombineXYZ")
    for i, q in enumerate((x, y, z)):
        if isinstance(q, X): nt.links.new(q.k, n.inputs[i])
        else: n.inputs[i].default_value = q
    return n.outputs[0]
def xyz(nt, v): n = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(v, n.inputs[0]); return [X(nt, n.outputs[i]) for i in range(3)]
def noise(nt, v, scale, det=4, rough=.55): n = nt.nodes.new("ShaderNodeTexNoise"); nt.links.new(v, n.inputs["Vector"]); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = det; n.inputs["Roughness"].default_value = rough; return X(nt, n.outputs[0])
def voro(nt, v, scale, feat="DISTANCE_TO_EDGE", rnd=1, dim="2D"): n = nt.nodes.new("ShaderNodeTexVoronoi"); n.voronoi_dimensions = dim; n.feature = feat; nt.links.new(v, n.inputs["Vector"]); n.inputs["Scale"].default_value = scale; n.inputs["Randomness"].default_value = rnd; return X(nt, n.outputs["Distance"]), n
def mixc(nt, f, a, b, mode="MIX"):
    n = nt.nodes.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = mode
    if isinstance(f, X): nt.links.new(f.k, n.inputs[0])
    else: n.inputs[0].default_value = f
    for i, q in ((6, a), (7, b)):
        if isinstance(q, X): nt.links.new(q.k, n.inputs[i])
        elif isinstance(q, tuple): n.inputs[i].default_value = (*q[:3], 1)
        else: nt.links.new(q, n.inputs[i])
    return n.outputs[2]
def bump(nt, h, dist, st=1.0, normal=None): n = nt.nodes.new("ShaderNodeBump"); nt.links.new(h.k, n.inputs["Height"]); n.inputs["Distance"].default_value = dist; n.inputs["Strength"].default_value = st; return n.outputs[0]
def bsdf(nt, **k):
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    for a, q in k.items():
        i = p.inputs[a.replace("_", " ")]
        if isinstance(q, X): nt.links.new(q.k, i)
        elif isinstance(q, (int, float)): i.default_value = q
        elif isinstance(q, tuple): i.default_value = (*q[:3], 1) if len(i.default_value) == 4 else q
        else: nt.links.new(q, i)
    return p.outputs[0]
def material(name, build): m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(build(nt), o.inputs[0]); return m
def mesh(name, v, f, m, smooth=True, col=None, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], f)
    if m: me.materials.append(m)
    if smooth and f: me.polygons.foreach_set("use_smooth", [True]*len(me.polygons))
    if col is not None: a = me.attributes.new("col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.asarray([(*c, 1) for c in col], np.float32).ravel())
    if uv is not None: a = me.attributes.new("mm", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", np.asarray(uv, np.float32).ravel())
    me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ball(name, m, r=1, sub=3): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.data.polygons.foreach_set("use_smooth", [True]*len(o.data.polygons)); return o
def copy(o, mat): c = bpy.data.objects.new(o.name, o.data); bpy.context.scene.collection.objects.link(c); c.matrix_world = mat; return c
def tube(pts, r, n=10):                                           # smooth pipe along points; r = number or list
    pts = [V(p) for p in pts]; rs = r if isinstance(r, (list, tuple)) else [r]*len(pts); vs, fs = [], []; u = None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); u = (u - d*u.dot(d)).normalized() if u else d.orthogonal().normalized(); w = d.cross(u); vs += [p + (u*math.cos(k*math.tau/n) + w*math.sin(k*math.tau/n))*rs[i] for k in range(n)]
    for i in range(len(pts) - 1): fs += [(i*n + k, i*n + (k+1) % n, (i+1)*n + (k+1) % n, (i+1)*n + k) for k in range(n)]
    return vs, fs + [tuple(range(n))[::-1], tuple(range((len(pts)-1)*n, len(pts)*n))]
def merge(parts):
    v, f = [], []
    for a, b in parts: n = len(v); v += list(a); f += [tuple(i + n for i in q) for q in b]
    return v, f
def renderer(size, spp, bounces=5, transm=4):
    sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = size, int(size*16/9/2)*2; r.use_persistent_data = True; c = sc.cycles; c.device = "CPU"; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .015; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.max_bounces = max(bounces, transm); c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = transm; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; c.blur_glossy = .5; r.image_settings.file_format = "OPEN_EXR"; r.image_settings.color_mode = "RGB"; r.image_settings.color_depth = "16"; sc.view_settings.view_transform = "Raw"
def camera(pos, target, roll=0):
    sc = bpy.context.scene; c = sc.camera or bpy.data.objects.new("zoomcam", bpy.data.cameras.new("zoomcam"))
    if not sc.camera: sc.collection.objects.link(c); sc.camera = c
    pos, target = V(pos), V(target); c.location = pos; c.rotation_mode = "QUATERNION"; c.rotation_quaternion = (target - pos).to_track_quat("-Z", "Y") @ M.Rotation(roll, 3, "Z").to_quaternion(); c.data.sensor_fit = "HORIZONTAL"; c.data.sensor_width = 36; c.data.clip_start = (target - pos).length*.02; c.data.clip_end = max(6000, (target-pos).length*200); return c
def shoot(path, cam, dist, width, focus=None, blur=0):            # width = how much of the target plane fits across the picture
    if os.path.exists(path): return
    cam.data.lens = 36*dist/width
    if blur: cam.data.dof.use_dof = True; cam.data.dof.focus_distance = focus or dist; cam.data.dof.aperture_fstop = cam.data.lens/1000/(blur*width) if False else max(.01, cam.data.lens*1e-3/(2*blur*width)); 
    else: cam.data.dof.use_dof = False
    bpy.context.scene.render.filepath = path + ".part.exr"; bpy.ops.render.render(write_still=True); os.replace(path + ".part.exr", path); print("done", os.path.basename(path), flush=True)
# ---------- the leaf surface, in millimetres measured from the exact point we dive into; used by the plant and by the close-up, so they match ----------
TX, TY = 13.0, 62.0                                               # where that point sits on the leaflet (from the base of the middle vein)
def leaf_look(nt, mm, close=False):
    x, y, _ = xyz(nt, mm); X0, Y0 = x + TX, y + TY; wob = noise(nt, mm, .12, 2) - .5; ax = (X0 + wob*1.2).abs()
    mid = (ax*-1).ss(-1.5, -.35); lat = ((Y0 - ax*.72 + ax*ax*.004 + wob*2.4)/11.5).frac() - .5; lat = (lat.abs()*-11.5).ss(-.62, -.10)*ax.ss(0, 24, 1, .55)
    t1, _ = voro(nt, mm, .30); t2, _ = voro(nt, mm, 1.05); t3, _ = voro(nt, mm, 3.4); v1 = (t1*-1).ss(-.085, -.012); v2 = (t2*-1).ss(-.10, -.012); v3 = (t3*-1).ss(-.12, -.01)
    vein = mid.max(lat).max(v1*.62).max(v2*.36).max(v3*.2); pat = noise(nt, mm, .06, 4)*.6 + noise(nt, mm, .9, 5)*.4
    c = mixc(nt, pat.ss(.35, .65), lin("1F5A17"), lin("3F8A22")); c = mixc(nt, vein*.85, c, lin("A9CB62"))
    h = (vein*-.35) + (t1.ss(0, .4)*.35) + (t2.ss(0, .4)*.10) + noise(nt, mm, 2.2, 1 if close else 5)*(.02 if close else .05)
    if close:                                                     # skin cells that fit together like jigsaw pieces, 0.05 mm each
        w = vec(nt, x + (noise(nt, mm, 22, 1) - .5)*.040, y + (noise(nt, vec(nt, x + 7.7, y + 3.1), 22, 1) - .5)*.040); e, _ = voro(nt, w, 19); d1, cn = voro(nt, w, 19, "F1"); wall = (e*-1).ss(-.14, -.02); tint = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(cn.outputs["Color"], tint.inputs[0]); tn = X(nt, tint.outputs[0])
        c = mixc(nt, tn*.35, c, lin("4C9A2C")); c = mixc(nt, wall*.6, c, lin("174A12")); dome = d1*d1*-.022; return c, h, dome, vein
    return c, h, None, vein
def leaf_shader(nt, mm, unit, close=False):                       # unit = metres-or-whatever per millimetre
    c, h, dome, vein = leaf_look(nt, mm, close); n = bump(nt, h, unit*.8, .9)
    if dome is not None: b = nt.nodes.new("ShaderNodeBump"); nt.links.new(dome.k, b.inputs["Height"]); b.inputs["Distance"].default_value = unit; nt.links.new(n, b.inputs["Normal"]); n = b.outputs[0]
    p = bsdf(nt, Base_Color=c, Roughness=.38, Normal=n, Coat_Weight=.25, Coat_Roughness=.25); t = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(mixc(nt, .5, c, lin("9ED02E")), t.inputs[0]); nt.links.new(n, t.inputs[1]); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = .28; nt.links.new(p, mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); return mx.outputs[0]
SUN = V((-.62, -.55, .56)).normalized()                           # direction towards the sun, the same in the street and on the leaf
ROLL = -.30                                                       # how the leaflet is turned in the picture
VIEW = V((-3.09, -3.28, .57)).normalized()                        # from the leaf towards the camera, the same in the street and close up
def leaf_frame(): r = V((0, 0, 1)).cross(VIEW).normalized(); u = VIEW.cross(r); y = (u*math.cos(ROLL) + r*math.sin(ROLL)).normalized(); return M((y.cross(VIEW), y, VIEW)).transposed()
def sky_world(path, turn, strength, W=2000):
    f = open(path, "rb"); f.readline(); w, h = map(int, f.readline().split()); f.readline(); src = np.frombuffer(f.read(), np.float32).reshape(h, w, 3); H = W//2; uu, vv = np.meshgrid((np.arange(W) + .5)/W, (np.arange(H) + .5)/H); phi = (uu - .5)*2*np.pi; el = (vv - .5)*np.pi; az = np.arctan2(np.cos(phi), -np.sin(phi))
    px = src[np.clip((np.maximum(el, 0)/(np.pi/2))**(1/1.6)*h, 0, h - 1).astype(int), (((az/np.pi + 1)/2*w).astype(int)) % w]; img = bpy.data.images.new("sky", W, H, float_buffer=True); img.colorspace_settings.name = "Linear Rec.709"; img.pixels.foreach_set(np.dstack([px, np.ones((H, W))]).astype(np.float32).ravel()); img.pack()
    wd = bpy.data.worlds.new("w"); bpy.context.scene.world = wd; wd.use_nodes = True; nt = wd.node_tree; e = nt.nodes.new("ShaderNodeTexEnvironment"); e.image = img; mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, turn); t = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(t.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], e.inputs[0]); bg = nt.nodes["Background"]; nt.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength
def dark_world(top, bottom, strength=1):                          # soft coloured room for the tiny worlds
    wd = bpy.data.worlds.new("w"); bpy.context.scene.world = wd; wd.use_nodes = True; nt = wd.node_tree; t = nt.nodes.new("ShaderNodeTexCoord"); x, y, z = xyz(nt, t.outputs["Generated"]); lp = X(nt, nt.nodes.new("ShaderNodeLightPath").outputs["Is Camera Ray"]); bg = nt.nodes["Background"]; nt.links.new(mixc(nt, (y + z*.6).ss(-1, 1), bottom, top), bg.inputs[0]); nt.links.new((lp*(.16 - 1) + 1).__mul__(strength).k, bg.inputs[1])
def sunlamp(direction, energy, col, angle=.02): su = bpy.data.lights.new("sun", "SUN"); su.energy = energy; su.angle = angle; su.color = col; o = bpy.data.objects.new("sun", su); bpy.context.scene.collection.objects.link(o); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V(direction).to_track_quat("Z", "Y")
def glassy(name, col, rim, body=.06, rough=.2, glow=0):           # thin see-through skin that is only bright at its edges
    def b(nt):
        lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .5; f = X(nt, lw.outputs["Facing"]); t = nt.nodes.new("ShaderNodeBsdfTransparent"); p = bsdf(nt, Base_Color=col, Roughness=rough, Emission_Color=rim, Emission_Strength=f.pow(3)*glow); mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new((f.pow(2.6)*.85 + body).k, mx.inputs[0]); nt.links.new(t.outputs[0], mx.inputs[1]); nt.links.new(p, mx.inputs[2]); return mx.outputs[0]
    return material(name, b)
def haze(nt, shader, near, far, col):                             # things far below fade into coloured mist
    d = X(nt, nt.nodes.new("ShaderNodeCameraData").outputs["View Z Depth"]).ss(near, far); e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*col, 1); mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(d.k, mx.inputs[0]); nt.links.new(shader, mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); return mx.outputs[0]
def sphere_pts(n, seed=0): i = np.arange(n) + .5; p = np.arccos(1 - 2*i/n); t = np.pi*(1 + 5**.5)*i + seed; return np.stack([np.cos(t)*np.sin(p), np.sin(t)*np.sin(p), np.cos(p)], 1)
def scatter(points, child):                                       # one copy of child on every point
    o = mesh("pts", points, [], None); child.parent = o; o.instance_type = "VERTS"; o.show_instancer_for_render = False; return o
def melt(parts, vox, smooth=4):                                   # balls melted into one lump; parts = [(centre, radius)]
    base = sphere_pts(90); vs, fs = [], []; import scipy.spatial as sp; hull = sp.ConvexHull(base).simplices
    for c, r in parts: n = len(vs); vs += [tuple(np.asarray(c) + q*r) for q in base]; fs += [tuple(int(k) + n for k in q) for q in hull]
    o = mesh("t", vs, fs, None); bpy.context.view_layer.objects.active = o; m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = vox; m.use_smooth_shade = True; s = o.modifiers.new("s", "SMOOTH"); s.iterations = smooth; me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; return o
