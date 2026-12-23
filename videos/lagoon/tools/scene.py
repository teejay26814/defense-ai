"""A street of stilt houses on the lagoon at sunset, built and lit entirely by code.
python scene.py SKY.pfm OUTDIR [--still 100] [--size 540] [--spp 24] [--from 0 --to 192 --step 1]"""
import bpy, sys, math, random, os, numpy as np, argparse
from mathutils import Vector as V, Matrix as M
ap = argparse.ArgumentParser(); ap.add_argument("sky"); ap.add_argument("out"); ap.add_argument("--still", type=int); ap.add_argument("--size", type=int, default=540); ap.add_argument("--spp", type=int, default=24)
ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=192); ap.add_argument("--step", type=int, default=1); ap.add_argument("--crop", type=float, nargs=4); A = ap.parse_args()
FPS = 24; R = random.Random(11); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; os.makedirs(A.out, exist_ok=True)
def lin(h): return tuple(((int(h[i:i+2], 16)/255 + .055)/1.055)**2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16)/255/12.92 for i in (0, 2, 4))
def jit(c, a=.18): k = 1 + R.uniform(-a, a); return tuple(max(0, x*k*(1 + R.uniform(-.05, .05))) for x in c)

# ---------- materials: every surface fades into warm haze with distance ----------
def mat(name, build, haze=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial"); sh = build(nt)
    if haze:
        lp = nt.nodes.new("ShaderNodeLightPath"); d = nt.nodes.new("ShaderNodeMath"); d.operation = "MULTIPLY"; d.inputs[1].default_value = -1/900; nt.links.new(lp.outputs["Ray Length"], d.inputs[0])
        e = nt.nodes.new("ShaderNodeMath"); e.operation = "EXPONENT"; nt.links.new(d.outputs[0], e.inputs[0]); em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (.36, .135, .10, 1); em.inputs[1].default_value = .55
        mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(e.outputs[0], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(sh, mx.inputs[2]); sh = mx.outputs[0]
    nt.links.new(sh, out.inputs[0]); return m
def surf(rough, metal=0, grain=(3, 3, .35), dirt=.55, rust=0, scale=9, bump=.25):
    def b(nt):
        N, L = nt.nodes, nt.links; at = N.new("ShaderNodeAttribute"); at.attribute_name = "col"; g = N.new("ShaderNodeNewGeometry"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = grain; L.new(g.outputs["Position"], mp.inputs[0])
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 6; n.inputs["Roughness"].default_value = .65; L.new(mp.outputs[0], n.inputs["Vector"])
        r = N.new("ShaderNodeMapRange"); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - dirt; r.inputs[4].default_value = 1.25; L.new(n.outputs[0], r.inputs[0])
        mu = N.new("ShaderNodeMix"); mu.data_type = "RGBA"; mu.blend_type = "MULTIPLY"; mu.inputs[0].default_value = 1; L.new(at.outputs["Color"], mu.inputs[6]); L.new(r.outputs[0], mu.inputs[7]); col = mu.outputs[2]
        p = N.new("ShaderNodeBsdfPrincipled"); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
        if rust:
            q = N.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = 1.3; q.inputs["Detail"].default_value = 8; q.inputs["Roughness"].default_value = .7; L.new(g.outputs["Position"], q.inputs["Vector"])
            k = N.new("ShaderNodeMapRange"); k.inputs[1].default_value = .56 - rust*.12; k.inputs[2].default_value = .66 - rust*.08; L.new(q.outputs[0], k.inputs[0]); x = N.new("ShaderNodeMix"); x.data_type = "RGBA"; L.new(k.outputs[0], x.inputs[0]); L.new(col, x.inputs[6]); x.inputs[7].default_value = (*lin("6B3317"), 1); col = x.outputs[2]
            z = N.new("ShaderNodeMath"); z.operation = "MULTIPLY_ADD"; z.inputs[1].default_value = -metal*.9; z.inputs[2].default_value = metal; L.new(k.outputs[0], z.inputs[0]); L.new(z.outputs[0], p.inputs["Metallic"])
        L.new(col, p.inputs["Base Color"]); bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .02; L.new(n.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"]); return p.outputs[0]
    return b
WOOD = mat("wood", surf(.78, grain=(5, 5, .5))); ZINC = mat("zinc", surf(.42, .75, (2, 2, 2), .35, .75, 3, .08)); PLAIN = mat("plain", surf(.7, grain=(1, 1, 1), dirt=.25, scale=6, bump=.1)); SKIN = mat("skin", surf(.5, grain=(1, 1, 1), dirt=.1, bump=.05))
def cloth(nt):
    at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "col"; a = nt.nodes.new("ShaderNodeBsdfDiffuse"); t = nt.nodes.new("ShaderNodeBsdfTranslucent"); m = nt.nodes.new("ShaderNodeMixShader"); m.inputs[0].default_value = .5
    for x in (a, t): nt.links.new(at.outputs["Color"], x.inputs[0])
    nt.links.new(a.outputs[0], m.inputs[1]); nt.links.new(t.outputs[0], m.inputs[2]); return m.outputs[0]
CLOTH = mat("cloth", cloth)
def glow(name, col, s=0):
    m = mat(name, lambda nt: nt.nodes.new("ShaderNodeEmission").outputs[0], False); e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s; m.cycles.emission_sampling = "NONE" if s == 0 and "far" in name else "AUTO"; return m, e.inputs[1]

# ---------- one big bag of faces per material ----------
class Bag:
    def __init__(s): s.v, s.f, s.c = [], [], []
    def add(s, v, f, c): n = len(s.v); s.v += [tuple(x) for x in v]; s.f += [tuple(i + n for i in q) for q in f]; s.c += [c]*len(f)
    def box(s, c, size, col, rot=None):
        x, y, z = (k/2 for k in size); p = [V((a*x, b*y, d*z)) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]; p = [(rot @ q if rot else q) + V(c) for q in p]
        s.add(p, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], col)
    def beam(s, a, b, r, col, n=7, r2=None):
        a, b = V(a), V(b); d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); r2 = r if r2 is None else r2
        ring = [(math.cos(t*math.tau/n)*u + math.sin(t*math.tau/n)*w) for t in range(n)]; s.add([a + k*r for k in ring] + [b + k*r2 for k in ring], [(i, (i+1) % n, (i+1) % n + n, i + n) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2*n))], col)
    def obj(s, name, m, smooth=False):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f); at = me.attributes.new("col", "FLOAT_COLOR", "FACE"); at.data.foreach_set("color", np.array([(*c, 1) for c in s.c], np.float32).ravel()); me.materials.append(m); me.update()
        if smooth: me.polygons.foreach_set("use_smooth", [True]*len(me.polygons))
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
wood, zinc, plain, clo = Bag(), Bag(), Bag(), Bag()
BROWN = [lin(h) for h in ("6E5A48", "5B4636", "7A6753", "4A3A2E", "857562")]; PAINT = [lin(h) for h in ("3F7C86", "5E8C6A", "B0563F", "C79A4B", "6D7FA3", "A8715F", "8C9A5B")]; LAMP = (1, .50, .17)
lights = []                                                      # (moment it comes on, [sockets with full value])
def point(p, e, r=.06, col=LAMP): l = bpy.data.lights.new("l", "POINT"); l.energy = 0; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new("l", l); o.location = p; sc.collection.objects.link(o); return (l, e)

def wall(a, b, z0, z1, n, cols, holes, gm):                      # planks from a to b; n points outwards; holes = [(start, end, bottom, top)]
    a, b = V((*a, 0)), V((*b, 0)); L = (b - a).length; d = (b - a)/L; n = V((*n, 0)); ang = M.Rotation(math.atan2(d.y, d.x), 3, "Z"); t = 0
    while t < L - .02:
        w = min(R.uniform(.13, .24), L - t); m = t + w/2; top = z1 + R.uniform(-.02, .03); base = cols[0] if R.random() < .82 else R.choice(BROWN)
        spans = [(z0 - R.uniform(0, .12), top)]
        for h in holes:
            if h[0] < m < h[1]: spans = [(spans[0][0], h[2]), (h[3], top)]
        for lo, hi in spans:
            if hi - lo > .03: wood.box(a + d*m + n*R.uniform(0, .018) + V((0, 0, (lo + hi)/2)), (w*.97, .028, hi - lo), jit(base, .3), ang @ M.Rotation(R.uniform(-.008, .008), 3, "Y"))
        t += w
    for h in holes:
        c = a + d*((h[0] + h[1])/2); w, hh = h[1] - h[0], h[3] - h[2]
        for k in (-1, 1): wood.box(c + d*k*(w/2) + n*.03 + V((0, 0, (h[2] + h[3])/2)), (.06, .05, hh + .1), jit(BROWN[3]), ang)
        for z in (h[2], h[3]): wood.box(c + n*.03 + V((0, 0, z)), (w + .12, .05, .06), jit(BROWN[3]), ang)
        q = [c - n*.5 + d*k*(w/2 + .35) + V((0, 0, z)) for k, z in ((-1, h[2] - .3), (1, h[2] - .3), (1, h[3] + .25), (-1, h[3] + .25))]; gm.add(q, [(0, 1, 2, 3)], (1, 1, 1))
        if hh < 1.3:
            wood.box(c + n*.01 + V((0, 0, (h[2] + h[3])/2)), (.03, .03, hh), BROWN[3], ang)
            if R.random() < .6:                                    # half-drawn curtain
                k = R.choice((-1, 1)); cc = jit(R.choice(PAINT), .2); pts = [(i/8) for i in range(9)]; clo.add([c + d*k*(w/2 - p*w*.42) - n*(.09 + .03*math.sin(p*20)) + V((0, 0, z)) for z in (h[2], h[3]) for p in pts], [(i, i+1, i+10, i+9) for i in range(8)], cc)
        else: wood.box(c + d*(w*.5 + w*.42) + n*.12 + V((0, 0, (h[2] + h[3])/2)), (w*.95, .035, hh), jit(cols[0], .2), ang)

def roof(x0, x1, y0, y1, z0, z1, cols):                          # corrugated sheets, sloping from x0 (height z0) to x1 (height z1)
    y = y0
    while y < y1:
        w = R.uniform(.7, .95); col = jit(R.choice(cols), .2); dz = R.uniform(0, .035); sl = R.uniform(-.02, .02); n = int(w/.022); v = []
        for x, z in ((x0, z0), ((x0 + x1)/2, (z0 + z1)/2 - .02), (x1, z1)):
            for i in range(n + 1): yy = y + i*w/n; v.append((x + sl*i/n, yy, z + dz + .018*math.sin(yy*math.tau/.13)))
        zinc.add(v, [(k*(n+1) + i, k*(n+1) + i + 1, (k+1)*(n+1) + i + 1, (k+1)*(n+1) + i) for k in (0, 1) for i in range(n)], col); y += w*.93

GL = lambda i: glow(f"win{i}", LAMP)
def house(i, s, x, y, w, d, on):                                 # s = side of the water, x = distance of the front wall from the middle
    fl = R.uniform(1.0, 1.45); h = R.uniform(2.1, 2.5); hue = R.choice(PAINT) if R.random() < .72 else R.choice(BROWN); X = lambda k: s*(x + k); gm = Bag(); m, sock = GL(i); por = R.uniform(1.0, 1.5)
    for a in np.arange(-por + .08, d + .01, 1.15):
        for b in np.arange(.08, w, 1.25):
            j = lambda: R.uniform(-.09, .09); wood.beam((X(a) + j(), y + b + j(), -1.6), (X(a), y + b, fl + (.02 if a > 0 else R.choice((0, 0, .95)))), R.uniform(.05, .08), jit(BROWN[3], .3))
    for b in np.arange(.1, w - 1, 1.25*2): wood.beam((X(-por + .05), y + b, .15), (X(-por + .05), y + b + 1.2, fl - .1), .03, jit(BROWN[1]))
    t = -por
    while t < d: k = R.uniform(.14, .2); wood.box((X(t + k/2), y + w/2 + R.uniform(-.05, .05), fl), (k*.93, w + R.uniform(.1, .3), .04), jit(R.choice(BROWN), .3)); t += k
    wood.beam((X(-por), y - .1, fl - .08), (X(-por), y + w + .1, fl - .08), .05, BROWN[3])
    c = [hue]; dr = R.uniform(.35, .6)*w
    wall((X(0), y), (X(0), y + w), fl, fl + h, (-s, 0), c, [(dr, dr + .85, fl + .05, fl + 1.95)] + ([(dr - 1.35, dr - .5, fl + .95, fl + 1.75)] if dr > 1.5 else []), gm)
    ww = R.uniform(.35, .5)*d; wall((X(0), y), (X(d), y), fl, fl + h, (0, -1), c, [(ww, ww + .95, fl + .95, fl + 1.8)], gm); wall((X(0), y + w), (X(d), y + w), fl, fl + h, (0, 1), c, [], gm); wall((X(d), y), (X(d), y + w), fl, fl + h, (s, 0), c, [], gm)
    zc = [lin(k) for k in ("8D8F90", "7B7F82", "9A958C", "6F6A66")] + ([lin("8A3B2A")] if R.random() < .3 else []); ov = por*.75; up = R.uniform(.7, 1.0); mid = d*.5
    if R.random() < .7:
        roof(X(-ov), X(mid), y - .35, y + w + .3, fl + h - .12, fl + h + up, zc); roof(X(d + .3), X(mid), y - .35, y + w + .3, fl + h - .02, fl + h + up, zc)
        for yy, nn in ((y, -1), (y + w, 1)):                       # planks closing the triangle under the roof
            k = 0
            while k < d: q = .2; top = up*(1 - abs(k + q/2 - mid)/mid) ; wood.box((X(k + q/2), yy, fl + h + top/2 - .03), (q*.97, .028, max(.03, top)), jit(hue, .3)); k += q
    else: roof(X(-ov), X(d + .3), y - .35, y + w + .3, fl + h + .55, fl + h + .0, zc)
    for b in (.1, w - .1): wood.beam((X(-por + .1), y + b, fl), (X(-por + .1), y + b, fl + h - .05), .045, jit(BROWN[1]))
    for z in (.45, .85): wood.beam((X(-por + .1), y + .1, fl + z), (X(-por + .1), y + w*.55, fl + z + R.uniform(-.04, .04)), .025, jit(BROWN[2]))
    ly = y + w*.8
    for k in (-.22, .22): wood.beam((X(-por - .35), ly + k, -.6), (X(-por), ly + k, fl + .5), .03, BROWN[2])
    for z in np.arange(-.1, fl + .3, .28): q = (z + .6)/(fl + 1.1); wood.beam((X(-por - .35 + .35*q), ly - .22, z), (X(-por - .35 + .35*q), ly + .22, z), .02, BROWN[2])
    bulb = V((X(-por*.45), y + w*R.uniform(.3, .6), fl + h - .42)); wood.beam(bulb + V((0, 0, .05)), bulb + V((0, 0, .5)), .006, (.01, .01, .01), 5)
    bm, bs = glow(f"bulb{i}", (1, .54, .20)); bb = Bag(); [bb.beam(bulb + V((0, 0, .05*math.cos(q*math.pi/6))), bulb + V((0, 0, .05*math.cos((q+1)*math.pi/6))), .05*math.sin(q*math.pi/6) + .001, (1, 1, 1), 10, .05*math.sin((q+1)*math.pi/6) + .001) for q in range(6)]; bb.obj("bulb", bm)
    gm.obj("win", m); lights.append((on, [(sock, 5.0), (bs, 26)], [point(bulb - V((0, 0, .08)), 34)]))
    if R.random() < .75:                                           # washing line
        a, b = V((X(-por + .12), y + .1, fl + 1.75)), V((X(-por + .12), y + w - .1, fl + 1.8)); t = .1
        for q in range(12): p = lambda u: a.lerp(b, u) - V((0, 0, .14*4*u*(1 - u))); wood.beam(p(q/12), p((q+1)/12), .006, (.05, .05, .05), 4)
        while t < .8:
            cw, ch = R.uniform(.35, .6)/w, R.uniform(.45, .8); cc = jit(lin(R.choice(("C7463B", "E8D9B5", "2F6FA3", "E0A030", "EDEDE6", "3E8F62", "8B3E73"))), .15); g = 7; ph = R.random()*6
            clo.add([p(t + cw*u/g) + V((s*.05*math.sin(ph + u*1.3)*r/4, 0, -ch*r/4)) for r in range(5) for u in range(g + 1)], [(r*(g+1) + u, r*(g+1) + u + 1, (r+1)*(g+1) + u + 1, (r+1)*(g+1) + u) for r in range(4) for u in range(g)], cc); t += cw + R.uniform(.01, .12)
    for _ in range(R.randint(1, 3)):
        px, py, rr, hh = X(-por + R.uniform(.35, .7)), y + R.uniform(.3, w - .3), R.uniform(.13, .24), R.uniform(.3, .75); plain.beam((px, py, fl + .02), (px, py, fl + .02 + hh), rr, jit(lin(R.choice(("2C5F9E", "C9A227", "3A3A3A", "A33B2B", "2E7D6B"))), .15), 18)
    if R.random() < .6: az = V((X(d*.4), y + w*.4, fl + h + up)); wood.beam(az, az + V((0, 0, 1.5)), .018, (.12, .12, .12), 5); [wood.beam(az + V((-.35, 0, 1.45 - k*.13)), az + V((.35, 0, 1.45 - k*.13)), .008, (.15, .15, .15), 4) for k in range(4)]
    return fl, por
y = {-1: 5.2, 1: 7.4}; info = []; n = 0
for s in (-1, 1):
    yy = y[s]; k = 0
    while yy < 92:
        w, d = R.uniform(3.6, 5.4), R.uniform(3.2, 4.4); x = 4.1 + (R.uniform(-.25, .5) if yy < 40 else R.uniform(-.7, .7)); on = max(1.6, 4.6 - yy*.034 + R.uniform(-.25, .25)); fl, por = house(n, s, x, yy, w, d, on); info.append((s, x, yy, w, fl, por, on)); n += 1; k += 1
        if R.random() < .5 and yy < 60: wood.box((s*(x - por + .35), yy + w + .7, fl - .02), (.55, 1.8, .05), jit(BROWN[0]))
        yy += w + R.uniform(.7, 1.6)
# second row behind, simpler, so the street has depth
for s in (-1, 1):
    yy = 9
    while yy < 80: house(n, s, 10.2 + R.uniform(-.3, .8), yy, R.uniform(4, 5.5), 3.6, 2.2 + R.uniform(0, 2.4)); n += 1; yy += R.uniform(6.5, 9)

# ---------- poles and hanging wires ----------
poles = [V((s*(3.15 + .25*math.sin(yy)), yy, R.uniform(6.3, 7.0))) for yy, s in ((10.5, 1), (19, -1), (29, 1), (41, -1), (55, 1), (72, -1), (92, 1))]
for p in poles: wood.beam((p.x, p.y, -1.5), p, .085, BROWN[3], 9, .06); [wood.beam(p + V((-.6, 0, -.25 - k*.45)), p + V((.6, 0, -.25 - k*.45)), .035, BROWN[1], 5) for k in (0, 1)]
def wire(a, b, sag, r=.011):
    a, b = V(a), V(b); pt = [a.lerp(b, i/16) - V((0, 0, sag*4*(i/16)*(1 - i/16))) for i in range(17)]; [plain.beam(pt[i], pt[i+1], r, (.012, .012, .014), 4) for i in range(16)]
prev = V((-3.3, -4, 6.8))
for p in poles:
    for ox, oz in ((-.5, -.2), (.1, -.2), (.5, -.2), (-.4, -.65), (.4, -.65)): wire(prev + V((ox, 0, oz)), p + V((ox, 0, oz)), R.uniform(.35, .9))
    for (s, x, yy, w, fl, por, on) in info:
        if abs(yy + w/2 - p.y) < 6 and R.random() < .8: wire(p + V((0, 0, -.65)), (s*(x + .1), yy + w/2, fl + 2.45), R.uniform(.2, .6), .008)
    prev = p

# ---------- far shore: long bridge, trees, towers ----------
for i in range(-60, 61): plain.beam((i*17, 640 + i*1.2, -1), (i*17, 640 + i*1.2, 9), 1.1, (.05, .045, .05), 6)
plain.box((0, 640, 10), (2100, 9, 2.2), (.05, .045, .05), M.Rotation(math.atan2(1.2, 17), 3, "Z")); fm, fs = glow("farlamps", (1, .62, .3)); fb = Bag()
for i in range(-70, 71): fb.box((i*14.5, 636 + i*1.02, 18), (.55, .55, .55), (1, 1, 1)); plain.beam((i*14.5, 636 + i*1.02, 11), (i*14.5, 636 + i*1.02, 18), .14, (.04, .04, .04), 4)
fb.obj("far", fm); lights.append((2.4, [(fs, 16)], []))
cm, cs = glow("farcars", (1, .85, .65), 14); cars = []
for i in range(16): b = Bag(); b.box((0, 0, 0), (1.3, .5, .5), (1, 1, 1)); o = b.obj("car", cm); cars.append((o, R.uniform(-240, 240), R.choice((-1, 1))*R.uniform(16, 24)))
for i in range(90): x = R.uniform(-420, 420); hh = R.uniform(4, 11); plain.beam((x, 560 + R.uniform(-20, 30), -1), (x, 560, hh), R.uniform(5, 12), (.018, .028, .02), 9, R.uniform(2, 5))
for i in range(60): x = R.choice((-1, 1))*abs(R.gauss(190, 130)); hh = abs(R.gauss(20, 16)) + 8; bw = R.uniform(9, 20); plain.box((x, 900, hh/2), (bw, 14, hh), (.03, .028, .04)); plain.box((x + bw*.2, 900, hh + 1), (bw*.35, 9, 3), (.03, .028, .04))
for i in range(9):                                                # a few palms standing close enough to read
    x, yy, hh = R.choice((-1, 1))*R.uniform(15, 48), R.uniform(75, 170), R.uniform(9, 14); pt = [V((x + 1.2*(k/6)**2, yy, hh*k/6)) for k in range(7)]; [wood.beam(pt[k], pt[k+1], .2 - .015*k, (.03, .025, .02), 7) for k in range(6)]
    for f in range(17):
        a = f*2.4; el = R.uniform(-.2, .9); q = [pt[6] + V((math.cos(a)*u*3.1, math.sin(a)*u*3.1, el*u*2.2 - 2.3*u*u)) for u in np.linspace(0, 1, 9)]; sd = V((-math.sin(a), math.cos(a), 0))
        for k in range(8):
            for sg in (-1, 1): e = q[k] + (q[k+1] - q[k])*.7 + sd*sg*.62*math.sin(math.pi*(k + 1.2)/9.5) - V((0, 0, .32)); clo.add([q[k], q[k].lerp(q[k+1], .55), e], [(0, 1, 2)], (.016, .035, .016))
WO, ZO, PO, CO = wood.obj("wood", WOOD), zinc.obj("zinc", ZINC), plain.obj("plain", PLAIN), clo.obj("cloth", CLOTH)

# ---------- canoe ----------
can = Bag(); NS, NC, LEN = 40, 12, 5.8; vin, vout = [], []
for i in range(NS + 1):
    u = i/NS*2 - 1; hw = .43*(1 - abs(u)**2.6)**.8 + .012; keel = -.16 + .42*abs(u)**3.2; rim = .27 + .34*abs(u)**2.8
    for j in range(NC + 1): a = (j/NC*2 - 1); q = (math.sin(a*math.pi/2)*hw, u*LEN/2, keel + (rim - keel)*(1 - math.cos(a*math.pi/2))**.8); vout.append(q); vin.append((q[0]*.9, q[1]*.985, q[2] + .035*(1 - abs(a))))
F = [(i*(NC+1) + j, i*(NC+1) + j + 1, (i+1)*(NC+1) + j + 1, (i+1)*(NC+1) + j) for i in range(NS) for j in range(NC)]; can.add(vout, F, lin("4B3A2C")); can.add(vin, [q[::-1] for q in F], lin("6B5743")); K = (NS+1)*(NC+1)
for i in range(NS):
    for j in (0, NC): a, b = i*(NC+1) + j, (i+1)*(NC+1) + j; can.add([vout[a], vout[b], vin[b], vin[a]], [(0, 1, 2, 3)], lin("2F6F73"))
for yy in (-1.3, .1, 1.35): can.box((0, yy, .2), (.72, .2, .035), lin("7C6650"))
can.beam((.12, .75, -.05), (.12, .75, .3), .2, lin("B9B2A0"), 14, .23); can.beam((-.15, .55, -.05), (-.15, .55, .16), .16, lin("2C5F9E"), 14, .19); canoe = can.obj("canoe", WOOD)
lb = Bag(); lb.beam((0, 0, -.07), (0, 0, .07), .045, (1, 1, 1), 10); lm, ls = glow("lantern", (1, .55, .2), 45); lan = lb.obj("lan", lm); lan.parent = canoe; lan.location = (0, 1.95, .62)
lh = Bag(); lh.beam((0, 0, .08), (0, 0, .12), .06, (.03, .03, .03), 10, .02); lh.beam((0, 0, -.1), (0, 0, -.07), .055, (.03, .03, .03), 10); lh.beam((0, 0, .1), (0, 0, .2), .006, (.02, .02, .02), 5); lh.beam((0, 0, .2), (0, .25, .3), .014, BROWN[3], 6); lh.beam((0, .25, .3), (0, .3, -.35), .018, BROWN[3], 6); o = lh.obj("lh", PLAIN); o.parent = canoe; o.location = lan.location
ll, _ = point((0, 0, 0), 0, .05, (1, .55, .2)); ll.energy = 26; llo = next(o for o in bpy.data.objects if o.data == ll); llo.parent = canoe; llo.location = (0, 1.95, .62)

# ---------- people: joints in, smooth body out ----------
class Person:
    def __init__(s, shirt, shorts, scale=1, hat=None):
        s.k, s.hat = scale, hat; s.o = {}
        for n, c, m in (("shirt", shirt, CLOTH), ("shorts", shorts, CLOTH), ("skin", lin("3B2417"), SKIN), ("hat", hat or (0, 0, 0), PLAIN)):
            me = bpy.data.meshes.new(n); me.materials.append(m); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); s.o[n] = (o, c)
    def blob(s, n, limbs, vox):                                    # limbs = [(a, b, ra, rb)] melted together
        o, c = s.o[n]; bag = Bag()
        for a, b, ra, rb in limbs:
            a, b = V(a), V(b); L = (b - a).length; d = (b - a)/max(L, 1e-6); u = d.orthogonal().normalized(); w = d.cross(u); st = []
            for k in range(6): t = -math.pi/2 + k*math.pi/10; st.append((a + d*ra*math.sin(t), ra*math.cos(t)))
            for k in range(6): t = k*math.pi/10; st.append((b + d*rb*math.sin(t), rb*math.cos(t)))
            N = 14; bag.add([p + (u*math.cos(q*math.tau/N) + w*math.sin(q*math.tau/N))*max(r, .0005) for p, r in st for q in range(N)], [(i*N + q, i*N + (q+1) % N, (i+1)*N + (q+1) % N, (i+1)*N + q) for i in range(len(st) - 1) for q in range(N)] + [tuple(range(N))[::-1], tuple(range((len(st)-1)*N, len(st)*N))], c)
        t = bpy.data.meshes.new("t"); t.from_pydata(bag.v, [], bag.f); t.update(); to = bpy.data.objects.new("t", t); sc.collection.objects.link(to)
        r = to.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = vox; r.use_smooth_shade = True; q = to.modifiers.new("s", "SMOOTH"); q.iterations = 5; q.factor = .5
        dg = bpy.context.evaluated_depsgraph_get(); ev = to.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev); bpy.data.objects.remove(to); bpy.data.meshes.remove(t)
        m = o.data.materials[0]; me.materials.clear(); me.materials.append(m); at = me.attributes.new("col", "FLOAT_COLOR", "FACE"); at.data.foreach_set("color", np.tile(np.array((*c, 1), np.float32), len(me.polygons))); old = o.data; o.data = me; bpy.data.meshes.remove(old)
    def pose(s, mw, hip, chest, head, hands, feet, bend=(0, .12, 0), ebend=((-.2, -.05, -.1), (.2, -.05, -.1))):
        hip, chest, head = V(hip), V(chest), V(head); up = (chest - hip).normalized(); sh = [chest + V((k*.175, 0, .02)) for k in (-1, 1)]; hp = [hip + V((k*.09, 0, -.03)) for k in (-1, 1)]
        kn = [(hp[i] + V(feet[i]))/2 + V(bend) for i in (0, 1)]; el = []
        for i in (0, 1): m = (sh[i] + V(hands[i]))/2; r = math.sqrt(max(.002, .29**2 - ((V(hands[i]) - sh[i]).length/2)**2)); el.append(m + V(ebend[i]).normalized()*r)
        s.blob("shirt", [(hip + V((k*.075, 0, 0)) - up*.10, chest + V((k*.075, 0, 0)), .125, .118) for k in (-1, 0, 1)] + [(sh[0], sh[1], .070, .070)] + [(sh[i], sh[i].lerp(el[i], .62), .070, .066) for i in (0, 1)], .022)
        s.blob("shorts", [(hip + V((-.06, 0, -.10)), hip + V((.06, 0, -.10)), .112, .112)] + [(hp[i], hp[i].lerp(kn[i], .97), .098, .088) for i in (0, 1)], .022)
        sk = [(chest + up*.08, head - up*.06, .052, .05), (head - V((0, 0, .035)), head + V((0, .01, .045)), .083, .096)]
        for i in (0, 1): f = V(feet[i]); sk += [(sh[i].lerp(el[i], .5), el[i], .042, .037), (el[i], V(hands[i]), .037, .026), (V(hands[i]), V(hands[i]) + (V(hands[i]) - el[i]).normalized()*.06, .036, .028), (kn[i], f + V((0, 0, .07)), .058, .036), (f + V((0, -.03, .03)), f + V((0, .15, .02)), .035, .028)]
        s.blob("skin", sk, .015)
        if s.hat: s.blob("hat", [(head + V((0, 0, .055)), head + V((.012, -.01, .115)), .104, .082)], .014)
        for n, (o, c) in s.o.items(): o.matrix_world = mw @ M.Scale(s.k, 4)
man = Person(lin("D9CDB4"), lin("33475E"), 1.0, lin("A3402C")); pb = Bag(); pb.beam((0, 0, -2.45), (0, 0, 1.95), .021, lin("8A7455"), 8, .017); pole = pb.obj("pole", WOOD)
kids = []
for (s, x, yy, w, fl, por, on), c1, c2 in zip([info[1], next(i for i in info if i[0] == 1 and i[2] > 10), next(i for i in info if i[0] == -1 and i[2] > 18)], ("E0A030", "C7463B", "3E8F62"), ("2F6FA3", "33475E", "7C3B2E")): kids.append((Person(lin(c1), lin(c2), R.uniform(.62, .74)), V((s*(x - por + .24), yy + w*.34, fl + .02)), s, on))

# ---------- egrets ----------
bird = []; bm = mat("bird", lambda nt: (lambda d: (d.inputs[0].__setattr__("default_value", (.5, .45, .45, 1)), d.outputs[0])[1])(nt.nodes.new("ShaderNodeBsdfDiffuse")))
for i in range(9):
    me = bpy.data.meshes.new("b"); me.from_pydata([(0, -.32, 0), (0, .42, 0), (0, 0, .05), (-.5, .05, 0), (-1.0, -.12, 0), (.5, .05, 0), (1.0, -.12, 0), (-.45, -.2, 0), (.45, -.2, 0)], [], [(0, 2, 7), (2, 1, 3), (2, 3, 7), (3, 4, 7), (2, 0, 8), (1, 2, 5), (5, 2, 8), (6, 5, 8)]); me.materials.append(bm); o = bpy.data.objects.new("b", me); sc.collection.objects.link(o)
    k = i if i < 5 else i - 5 + .5; sg = 1 if i < 5 else -1; bird.append((o, V((-9 + sg*k*1.9 + R.uniform(-.4, .4), 62 + k*2.2 + R.uniform(-.5, .5), 21 + R.uniform(-.6, .6))), R.random()*6))

# ---------- water ----------
wm = bpy.data.materials.new("water"); wm.use_nodes = True; nt = wm.node_tree; N, L = nt.nodes, nt.links; p = N["Principled BSDF"]; p.inputs["Base Color"].default_value = (.010, .020, .024, 1); p.inputs["Roughness"].default_value = .035; p.inputs["IOR"].default_value = 1.333; geo = N.new("ShaderNodeNewGeometry"); waves = []
def ma(op, a, b=None, c=None):
    n = N.new("ShaderNodeMath"); n.operation = op
    for i, q in enumerate((a, b, c)):
        if q is None: continue
        if isinstance(q, (int, float)): n.inputs[i].default_value = q
        else: L.new(q, n.inputs[i])
    return n.outputs[0]
hsum = None
for scl, amp, spd, st in ((.55, .060, .30, (1, .55, 1)), (1.9, .020, .55, (1, .5, 1)), (6.5, .0052, .9, (1, .6, 1)), (19, .0011, 1.4, (1, .8, 1))):
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = st; L.new(geo.outputs["Position"], mp.inputs[0]); n = N.new("ShaderNodeTexNoise"); n.noise_dimensions = "4D"; n.inputs["Scale"].default_value = scl; n.inputs["Detail"].default_value = 2; L.new(mp.outputs[0], n.inputs["Vector"]); waves.append((n.inputs["W"], spd, mp.inputs["Location"], scl)); h = ma("MULTIPLY", n.outputs[0], amp); hsum = h if hsum is None else ma("ADD", hsum, h)
tc = N.new("ShaderNodeTexCoord"); tc.object = canoe; sx = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sx.inputs[0]); ax = ma("ABSOLUTE", sx.outputs[0]); back = ma("SUBTRACT", 1.9, sx.outputs[1])   # wake: two arms opening behind the bow
arm = ma("SUBTRACT", ax, ma("MULTIPLY", back, .30)); env = ma("EXPONENT", ma("MULTIPLY", ma("MULTIPLY", arm, arm), -5.5)); fade = ma("MULTIPLY", ma("EXPONENT", ma("MULTIPLY", back, -.13)), ma("GREATER_THAN", back, .05)); wk = ma("MULTIPLY", ma("MULTIPLY", ma("SINE", ma("ADD", ma("MULTIPLY", arm, 13), ma("MULTIPLY", back, 2.2))), env), ma("MULTIPLY", fade, .016)); hsum = ma("ADD", hsum, wk)
bp = N.new("ShaderNodeBump"); bp.inputs["Distance"].default_value = 1; L.new(hsum, bp.inputs["Height"]); cd = N.new("ShaderNodeCameraData"); L.new(ma("MULTIPLY", ma("EXPONENT", ma("MULTIPLY", cd.outputs["View Distance"], -1/60)), .85), bp.inputs["Strength"]); L.new(bp.outputs[0], p.inputs["Normal"])
me = bpy.data.meshes.new("water"); me.from_pydata([(-3000, -50, 0), (3000, -50, 0), (3000, 5000, 0), (-3000, 5000, 0)], [], [(0, 1, 2, 3)]); me.materials.append(wm); sc.collection.objects.link(bpy.data.objects.new("water", me))

# ---------- sky ----------
f = open(A.sky, "rb"); f.readline(); w, h = map(int, f.readline().split()); f.readline(); src = np.frombuffer(f.read(), np.float32).reshape(h, w, 3); EW, EH = 6000, 3000
uu, vv = np.meshgrid((np.arange(EW) + .5)/EW, (np.arange(EH) + .5)/EH); phi = (uu - .5)*2*np.pi; el = (vv - .5)*np.pi; dx, dy = np.cos(phi), -np.sin(phi); az = np.arctan2(dx, dy)
fx = ((az/np.pi + 1)/2*w - .5) % w; fy = np.clip((np.maximum(el, 0)/(np.pi/2))**(1/1.6)*h - .5, 0, h - 1.001); i0, j0 = fx.astype(int), fy.astype(int); a, b = (fx - i0)[..., None], (fy - j0)[..., None]; i1 = (i0 + 1) % w
px = (src[j0, i0 % w]*(1-a) + src[j0, i1]*a)*(1-b) + (src[j0+1, i0 % w]*(1-a) + src[j0+1, i1]*a)*b; img = bpy.data.images.new("sky", EW, EH, float_buffer=True); img.colorspace_settings.name = "Linear Rec.709"; img.pixels.foreach_set(np.dstack([px, np.ones((EH, EW))]).astype(np.float32).ravel()); img.pack(); del px, src
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; nt = wd.node_tree; e = nt.nodes.new("ShaderNodeTexEnvironment"); e.image = img; smap = nt.nodes.new("ShaderNodeMapping"); t = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(t.outputs["Generated"], smap.inputs[0]); nt.links.new(smap.outputs[0], e.inputs[0]); bg = nt.nodes["Background"]; nt.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .55

# ---------- camera and renderer ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36; cam.data.lens = 44; cam.data.clip_end = 6000
r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = A.size, int(A.size*16/9/2)*2; r.use_persistent_data = True; c = sc.cycles; c.device = "CPU"; c.samples = A.spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 2; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 0; c.caustics_reflective = False; c.caustics_refractive = False; c.use_light_tree = True; c.blur_glossy = .5
r.image_settings.file_format = "OPEN_EXR"; r.image_settings.color_mode = "RGB"; r.image_settings.color_depth = "16"; sc.view_settings.view_transform = "Raw"
sm = lambda x: max(0, min(1, x))**2*(3 - 2*max(0, min(1, x)))
def power(t, on, seed):                                           # Nigerian light: blinks twice, then stays
    d = t - on
    if d < 0: return 0
    if d < .10: return .7
    if d < .22: return .04
    if d < .30: return .9
    if d < .42: return .15
    return min(1, .75 + d*.5)
if A.crop: r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = A.crop
def setup(fr):
    t = fr/FPS; cy = 8.6 + .62*t; canoe.location = (.35 + .05*math.sin(t*.7), cy, .02 + .012*math.sin(t*1.9)); canoe.rotation_euler = (.012*math.sin(t*1.9 + 1), .03*math.sin(t*1.25), .03 + .02*math.sin(t*.5)); bpy.context.view_layer.update(); mw = canoe.matrix_world.copy()
    q = (t/3.4 + .08) % 1; push = sm(q/.62) if q < .62 else 1 - sm((q - .62)/.38); lean = .16*math.sin(push*math.pi)*(1 if q < .62 else .3)
    top = V((.33, -1.55 - .30*push + .1, 1.95 - .30*push)); bot = V((.62, -1.75 - 1.15*push, -1.6 + .35*(q > .62)*math.sin((q - .62)/.38*math.pi))); d = (top - bot).normalized(); ctr = bot + d*2.0
    ha = [ctr + d*(.28 + .02*math.sin(t)) - V((.02, 0, 0)), ctr + d*(-.16)]; ha[0] = top - d*.32; ha[1] = top - d*.86
    hip = V((.02, -1.95 - lean*.25, .98 - lean*.18)); chest = V((.04, -1.95 + lean*.85, 1.43 - lean*.22)); head = chest + V((.0, .03 + lean*.3, .27)); man.pose(mw, hip, chest, head, ha, [(-.13, -2.12, .06), (.14, -1.72, .06)], (0, .10 + lean*.4, 0), ((-.5, .2, -.5), (.6, -.3, -.5)))
    pole.matrix_world = mw @ M.LocRotScale(bot + d*2.35, V((0, 0, 1)).rotation_difference(d), (1, 1, 1))
    for i, (p, at, s, on) in enumerate(kids):
        j = max(0, t - on - .25 - i*.1); u = sm(j/.3); hop = abs(math.sin(j*7.2))*.16*u; b = M.Translation(at + V((0, 0, hop))) @ M.Rotation(-s*(-.5) + (math.pi if False else 0) + s*1.2, 4, "Z")
        wv = .08*math.sin(j*14); hd = [(-.25*(1 - u) - .24*u, .05, .72*(1 - u) + (1.93 + wv)*u), (.25*(1 - u) + .24*u, .05, .72*(1 - u) + (1.93 - wv)*u)]; p.pose(b, (0, 0, .88), (0, .01, 1.33), (0, .03, 1.62), hd, [(-.11, 0, .02), (.11, .02, .02)], (0, .03 + .07*u*(1 - hop*5), 0), ((-1, -.2, 0), (1, -.2, 0)))
    for on, socks, pts in lights:
        k = power(t, on, 0)
        for s, v in socks: s.default_value = v*k
        for l, v in pts: l.energy = v*k
    ls.default_value = 45*(1 + .08*math.sin(t*13) + .05*math.sin(t*23)); ll.energy = 26*(1 + .08*math.sin(t*13))
    for w_, spd, loc, scl in waves: w_.default_value = t*spd; loc.default_value = (t*.10, -t*.16, 0)
    for o, x, v in cars: xx = (x + v*t + 260) % 520 - 260; o.location = (xx, 634 + xx*.07, 12)
    for o, p, ph in bird:
        o.location = p + V((1.9*t, .6*t, .15*math.sin(t + ph))); o.rotation_euler = (0, 0, -1.2); fl = math.sin(t*9 + ph)*.55 + .12; co = [(0, -.32, 0), (0, .42, 0), (0, 0, .05), (-.5, .05, .5*fl), (-1.0, -.12, .75*fl), (.5, .05, .5*fl), (1.0, -.12, .75*fl), (-.45, -.2, .42*fl), (.45, -.2, .42*fl)]; o.data.vertices.foreach_set("co", np.array(co, np.float32).ravel()); o.data.update()
    smap.inputs["Rotation"].default_value = (0, 0, .0035*t)
    cam.location = (-.55 + .28*sm(t/8), .2 + .42*t, 1.95 + .22*sm(t/8)); tgt = V((.05, 14 + .42*t, 3.45 + .30*sm(t/8))); cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
if __name__ == "__main__":
    print("faces", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "houses", len(info), flush=True)
    for fr in ([A.still] if A.still is not None else range(A.a, A.b, A.step)):
        p = f"{A.out}/f{fr:04d}.exr"
        if os.path.exists(p): continue
        setup(fr)
        r.filepath = p + ".part.exr"; bpy.ops.render.render(write_still=True); os.replace(p + ".part.exr", p); print("done", fr, flush=True)
