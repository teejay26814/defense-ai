"""Level 1: the ugu plant on a small deck in the lagoon street.  python plant.py OUTDIR SIZE SPP w1 w2 ... (widths in metres)   or   python plant.py OUTDIR SIZE SPP crane A B [STEP]"""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); args = sys.argv[1:]; SKY = os.environ["SKY"]
sys.path[:0] = [HERE, os.path.join(HERE, "../../lagoon/tools")]; sys.argv = ["scene.py", SKY, args[0]]; import scene as S; from kit import *
R = random.Random(5); OUT, SIZE, SPP = args[0], int(args[1]), int(args[2]); sc = bpy.context.scene
S.setup(190)                                                      # people and boat in place; then switch the lamps off, it is morning
for on, socks, pts in S.lights:
    for s_, v in socks: s_.default_value = v*.02
    for l, v in pts: l.energy = 0
S.ls.default_value = 0; S.ll.energy = 0
S.smap.inputs["Rotation"].default_value = (0, 0, math.radians(142)); S.bg.inputs[1].default_value = 1.25
su = bpy.data.lights.new("sun", "SUN"); su.energy = 4.2; su.angle = .02; su.color = (1, .80, .56); so = bpy.data.objects.new("sun", su); sc.collection.objects.link(so); so.rotation_mode = "QUATERNION"; so.rotation_quaternion = SUN.to_track_quat("Z", "Y")
s, x, yy, w, fl, por, on = next(i for i in S.info if i[0] == 1); BX, BY = x - por - .50, yy + w*.42; Z = fl + .02
wo = bpy.data.objects["water"].data                                 # clear morning water that goes on past the horizon
for v_ in wo.vertices: v_.co.y = -6000 if v_.co.y < 0 else v_.co.y; v_.co.x *= 2
wo.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.022, .105, .100, 1)
b = S.Bag()                                                       # its own little platform
for k in range(7): b.box((x - por - .95 + k*.16, BY, Z - .02), (.15, 1.5 + R.uniform(-.06, .06), .035), S.jit(R.choice(S.BROWN), .25))
for a in (-.62, .62):
    for c in (-.95, -.1): b.beam((x - por + c + .03, BY + a, -1.6), (x - por + c, BY + a, Z - .03), .06, S.BROWN[3])
b.beam((x - por - .97, BY - .75, Z - .08), (x - por - .97, BY + .75, Z - .08), .04, S.BROWN[3]); b.obj("platform", S.WOOD)
can = bpy.data.objects; [o.__setattr__("location", o.location + V((-2.2, 9, 0))) for o in (S.canoe,)]
for o in [S.pole] + [q[0] for q in S.man.o.values()]: o.matrix_world = M.Translation((-2.2, 9, 0)) @ o.matrix_world
paint = material("bucket", lambda nt: bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"], 9, 6).ss(.52, .66), lin("E9E6DA"), lin("8C6B4A")), Roughness=.45))
soil = material("soil", lambda nt: (lambda g: bsdf(nt, Base_Color=mixc(nt, noise(nt, g, 60, 5), lin("20140C"), lin("5A3A22")), Roughness=.95, Normal=bump(nt, noise(nt, g, 45, 5), .02)))(nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]))
N = 48; prof = [(.0, .0), (.125, 0), (.13, .01), (.150, .27), (.158, .275), (.158, .29), (.146, .29), (.140, .25), (.0, .25)]; v = [V((r*math.cos(k*math.tau/N), r*math.sin(k*math.tau/N), h)) + V((BX, BY, Z)) for r, h in prof for k in range(N)]
mesh("bucket", v, [(i*N + k, i*N + (k+1) % N, (i+1)*N + (k+1) % N, (i+1)*N + k) for i in range(7) for k in range(N)], paint); mesh("soil", v, [(7*N + k, 7*N + (k+1) % N, 8*N + (k+1) % N, 8*N + k) for k in range(N)], soil)
stick = S.Bag(); tops = [V((BX - .05, BY - .06, Z + 1.75)), V((BX + .07, BY + .05, Z + 1.62)), V((BX - .02, BY + .10, Z + 1.5))]
for t in tops: stick.beam((BX + (t.x - BX)*.6, BY + (t.y - BY)*.6, Z + .1), t, .011, lin("9A8455"), 8, .008)
stick.obj("sticks", S.WOOD)
# ---- one leaflet in millimetres: toothed edge, folded along the middle vein, quilted between the side veins ----
def leaflet(nu, nv, curl=1, L=130, Wd=33):
    v, mm = [], []
    for i in range(nu + 1):
        u = i/nu; yk = u*L; half = Wd*(math.sin(math.pi*min(1, u**.72))**.80)*(1 - .25*u) + .6
        saw = (yk/7.2) % 1; half *= 1 + (.13*saw**1.6)*min(1, 4*u)*min(1, 6*(1 - u) + .15)
        for j in range(-nv, nv + 1):
            q = j/nv; xk = q*half; z = curl*(.16*abs(xk) - .0011*(yk - TY)**2 - .0022*xk*xk + .55*math.sin((yk - abs(xk)*.72)/11.5*math.tau)*min(1, abs(xk)/12)*(1 - .5*abs(q)))
            v.append(V((xk, yk, z))); mm.append((xk - TX, yk - TY, 0))
    m = 2*nv + 1; return v, [(i*m + j, i*m + j + 1, (i+1)*m + j + 1, (i+1)*m + j) for i in range(nu) for j in range(2*nv)], mm
LEAF = material("ugu", lambda nt: leaf_shader(nt, attr(nt, "mm").outputs["Vector"], .001)); STEM = material("stem", lambda nt: bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"], 40, 4), lin("4E7F2A"), lin("88AA4A")), Roughness=.5))
small = [leaflet(46, 9, k) for k in (.8, 1.3, 1.7)]; stems = []
bank = [mesh(f"leaf{i}", *q[:2], LEAF, uv=q[2]) for i, q in enumerate(small)]; [o.__setattr__("location", (0, 0, -50)) for o in bank]
def frame(n, up): n = n.normalized(); y = (up - n*up.dot(n)).normalized(); xx = y.cross(n); return M((xx, y, n)).transposed()
def compound(at, n, up, size, skip=None):                         # five leaflets spread like a hand
    B = frame(n, up)
    for k, (ang, sz) in enumerate(((0, 1), (.72, .86), (-.72, .86), (1.5, .62), (-1.5, .62))):
        if k == skip: continue
        Q = B @ M.Rotation(ang, 3, "Z") @ M.Rotation(R.uniform(-.28, .10), 3, "X") @ M.Rotation(R.uniform(-.25, .25), 3, "Y"); copy(R.choice(bank), M.Translation(at + Q @ V((0, .012*size, 0))) @ Q.to_4x4() @ M.Scale(.001*size*sz, 4))
CAM = V((BX - 3.3, BY - 3.5, Z + 1.55)); HERO = V((BX - .21, BY - .22, Z + .98)); view = (CAM - HERO).normalized()
upv = V((0, 0, 1)); right = upv.cross(view).normalized(); upc = view.cross(right); Yh = (upc*math.cos(ROLL) + right*math.sin(ROLL)).normalized()   # leaf tip points up, turned by ROLL
HB = M((Yh.cross(view), Yh, view)).transposed(); big = leaflet(260, 60, 1); hz = .16*TX - .0022*TX*TX + .55*math.sin((TY - TX*.72)/11.5*math.tau)
# flatten the blade around the dive point so the next level lines up exactly
def flat(p): d = math.hypot(p.x - TX, p.y - TY); k = min(1, max(0, (d - 14)/26)); k = k*k*(3 - 2*k); return V((p.x - TX, p.y - TY, (p.z - hz)*k))
hero = mesh("hero", [flat(p) for p in big[0]], big[1], LEAF, uv=big[2]); hero.matrix_world = M.Translation(HERO) @ HB.to_4x4() @ M.Scale(.001, 4)
base = HERO + HB @ (V((-TX, -TY, -4))*.001); compound(base - view*.004, view + V((0, 0, .15)), Yh, 1.02, skip=0)
def stem(a, b, sag, r0=.0032): p = [V(a).lerp(V(b), i/10) - V((0, 0, sag*4*(i/10)*(1 - i/10))) for i in range(11)]; stems.append(tube(p, [r0*(1 - .35*i/10) for i in range(11)], 8))
stem((BX - .02, BY - .03, Z + .80), base - view*.004, .02)
for q, t in enumerate(tops):                                       # vines winding up the sticks
    a0 = R.random()*6; path = [V((BX + (t.x - BX)*(.6 + .4*k/60), BY + (t.y - BY)*(.6 + .4*k/60), Z + .24 + (t.z - Z - .2)*k/60)) + V((math.cos(a0 + k*.33), math.sin(a0 + k*.33), 0))*.022 for k in range(61)]; stems.append(tube(path, [.0058 - .003*k/60 for k in range(61)], 9))
    for k in range(5, 61, 3):
        p = path[k]; a = a0 + k*2.4 + R.uniform(-.4, .4); d = V((math.cos(a), math.sin(a), R.uniform(.05, .5))).normalized(); ln = R.uniform(.10, .21)*(1.1 - .35*k/60); e = p + d*ln
        if (e - HERO - view*.05).length < .20 or (e - HERO).cross(view).length < .13 and (e - HERO).dot(view) > -.05: continue
        stem(p, e, .015, .0028); compound(e, (d*.55 + V((0, 0, .75)) + view*.45), d + V((0, 0, -.35)), R.uniform(.85, 1.25)*(1.08 - .35*k/60))
    for _ in range(2):                                             # curling tendrils
        k = R.randint(20, 58); p = path[k]; d = V((R.uniform(-1, 1), R.uniform(-1, 1), .5)).normalized(); up = d.orthogonal().normalized(); stems.append(tube([p + d*.16*i/40 + (up*math.cos(i*.55) + d.cross(up)*math.sin(i*.55))*.012*(i/40) for i in range(41)], .0011, 6))
mesh("stems", *merge(stems), STEM)
def setcam(): return camera(CAM, HERO)
if __name__ == "__main__":
    renderer(SIZE, SPP); cam = setcam(); D = (CAM - HERO).length; os.makedirs(OUT, exist_ok=True)
    if args[3] == "crane":
        for f in range(int(args[4]), int(args[5]), int(args[6]) if len(args) > 6 else 1):
            u = f/44; e = u*u*(3 - 2*u); h = 125*u**2.7; p = CAM + V((-1.2*e*3, -6*e - 26*u**3, h + 1.5*e)); tg = HERO.lerp(V((0, 34*e + 6, 0)), e**.8); camera(p, tg); q = cam.rotation_quaternion.copy(); top = (V((0, 34, 0)) - V((0, 33.99, 10))).to_track_quat("-Z", "Y"); cam.rotation_quaternion = q.slerp(top, max(0, u*2 - 1)**2 if u > .5 else 0); cam.data.clip_start = .05; shoot(f"{OUT}/crane{f:03d}.exr", cam, D, 2.4 + 3.6*e)
    else:
        for a in args[3:]: shoot(f"{OUT}/plant_{float(a):.4f}.exr", cam, D, float(a), blur=.012 if float(a) < .7 else 0)
