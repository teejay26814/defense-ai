"""The levels too small to see.  python micro.py LEVEL OUTDIR SIZE SPP w1 w2 ...   LEVEL = skin (mm), cell (micrometres), chloro (micrometres), membrane (nanometres), nucleus (femtometres)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
LV, OUT, SIZE, SPP, WS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; R = random.Random(8); G = np.random.default_rng(8); os.makedirs(OUT, exist_ok=True); renderer(SIZE, SPP); blur = .006
def rot(): return M.Rotation(R.random()*6.3, 4, "Z") @ M.Rotation(R.random()*6.3, 4, "X") @ M.Rotation(R.random()*6.3, 4, "Y")

if LV == "skin":
    sky_world(os.environ["SKY"], math.radians(142), 1.25); sunlamp(SUN, 4.2, (1, .80, .56)); B = leaf_frame(); B4 = B.to_4x4(); put = lambda o, m=M.Identity(4): o.__setattr__("matrix_world", B4 @ m)
    pl = mesh("skin", [(-40, -60, 0), (40, -60, 0), (40, 60, 0), (-40, 60, 0)], [(0, 1, 2, 3)], material("skin", lambda nt: leaf_shader(nt, attr(nt, "mm").outputs["Vector"], 1, True)), False, uv=[(-40, -60, 0), (40, -60, 0), (40, 60, 0), (-40, 60, 0)]); put(pl)
    # breathing holes: two bean-shaped cells with a dark gap between them
    gm = material("guard", lambda nt: bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 160, 3).ss(.42, .62), lin("7DBB45"), lin("2F7A22")), Roughness=.32, Subsurface_Weight=.25, Subsurface_Radius=(.004, .008, .002), Subsurface_Scale=1, Coat_Weight=.4)); dk = material("pore", lambda nt: bsdf(nt, Base_Color=(.002, .006, .003), Roughness=.9))
    parts = []
    for s in (-1, 1): p = [(s*(.0070*math.cos(a) + .0002 + .0012*(1 - abs(math.sin(a)))), .0150*math.sin(a), .0032) for a in np.linspace(-1.48, 1.48, 25)]; parts.append(tube(p, [.0043*(.62 + .38*math.cos(a)**.5) for a in np.linspace(-1.45, 1.45, 25)], 18))
    gv, gf = merge(parts); lens = [(0, 0, .0030)] + [(.0052*math.cos(a), .0125*math.sin(a), .0030) for a in np.linspace(0, math.tau, 40, endpoint=False)]; lf = [(0, i + 1, (i+1) % 40 + 1) for i in range(40)]
    g0, l0 = mesh("guard", gv, gf, gm), mesh("pore", lens, lf, dk); put(g0); put(l0); spots = [(0, 0)]
    while len(spots) < 1700:
        r = 2.4*R.random()**.62; a = R.random()*6.283; p = (r*math.cos(a), r*math.sin(a))
        if min((p[0]-q[0])**2 + (p[1]-q[1])**2 for q in spots) > .058**2 or (len(spots) > 900 and r > .9): spots.append(p); m = M.Translation((*p, 0)) @ M.Rotation(R.uniform(-1.6, 1.6), 4, "Z") @ M.Scale(R.uniform(.85, 1.1), 4); put(copy(g0, m), m); put(copy(l0, m), m)
    hm = material("hair", lambda nt: bsdf(nt, Base_Color=(.75, .85, .62), Roughness=.25, Transmission_Weight=.55, IOR=1.3))
    for _ in range(420):                                           # fine hairs
        r = .32 + 13*R.random()**.75; a = R.random()*6.283; ln = R.uniform(.35, 1.0)*(1 if r > 1.2 else .45); d = V((math.cos(a*3 + 1), math.sin(a*3 + 1), 0)); p0 = V((r*math.cos(a), r*math.sin(a), 0)); pts = [p0 + V((0, 0, ln*.85*(k/9)**.85)) + d*ln*.6*(k/9)**2 for k in range(10)]; o = mesh("hair", *tube(pts, [ln*.045*(1 - k/9)**.8 + .0015 for k in range(10)], 9), hm); put(o)
    def dew(nt):                                                  # real water to the eye, but it lets the sunlight through to the leaf
        g = bsdf(nt, Base_Color=(1, 1, 1), Roughness=.0, Transmission_Weight=1.0, IOR=1.33); t = nt.nodes.new("ShaderNodeBsdfTransparent"); lp = nt.nodes.new("ShaderNodeLightPath"); k = X(nt, lp.outputs["Is Shadow Ray"]).max(X(nt, lp.outputs["Is Diffuse Ray"])); mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(k.k, mx.inputs[0]); nt.links.new(g, mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); return mx.outputs[0]
    wm = material("dew", dew); taken = []
    for r0 in (1.9, 1.35, 1.05, .8, .62, .5, .42, .36, .3, .27, .22, .2, .17, .15, .13, .11):
        for _ in range(200):
            p = (R.uniform(-9, 9), R.uniform(-15, 15))
            if math.hypot(*p) > r0 + 1.1 and all(math.hypot(p[0]-q[0], p[1]-q[1]) > r0 + q[2] + .15 for q in taken): taken.append((*p, r0)); o = ball("dew", wm, r0, 5); put(o, M.Translation((*p, r0*.32)) @ M.Diagonal((1, 1, .74, 1))); break
    cam = camera(VIEW*160, (0, 0, 0)); D = 160

if LV == "cell":
    dark_world((.32, .62, .30), (.05, .20, .16), 1.0); sunlamp((-.5, .5, .75), 3.2, (1, .95, .75), .3); sunlamp((.8, -.3, .15), 1.6, (.35, .9, .8), .3); D = 260; fog = (.010, .050, .030)
    def chl(nt):
        o = nt.nodes.new("ShaderNodeTexCoord").outputs["Object"]; d, _ = voro(nt, o, 2.3, "F1", .8, "3D"); return haze(nt, bsdf(nt, Base_Color=mixc(nt, d.ss(.12, .34), lin("0F5517"), lin("4FA82B")), Roughness=.35, Subsurface_Weight=.3, Subsurface_Radius=(.4, .9, .2), Subsurface_Scale=1, Coat_Weight=.3, Normal=bump(nt, d*-1, .3, .5), Emission_Color=lin("4FBF2A"), Emission_Strength=.10), D - 12, D + 62, fog)
    cm = material("chl", chl); base = ball("chl", cm, 1, 4); base.location = (0, 0, 9999); wall = glassy("wall", lin("BFE8A0"), lin("C8F2A8"), .035, .25, .22); inner = glassy("inner", lin("9ED8C8"), lin("8FE0D0"), .02, .3, .10); nuc = material("nuc", lambda nt: haze(nt, bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 3, 5), lin("8A4FA0"), lin("E0A0D0")), Roughness=.4, Subsurface_Weight=.4, Subsurface_Radius=(1, .5, 1), Emission_Color=lin("B060C0"), Emission_Strength=.12), D - 10, D + 70, fog))
    cells = [((0, 0, -21), (21, 25, 20))]
    for _ in range(4000):
        r = R.uniform(15, 23); c = (R.uniform(-60, 60), R.uniform(-95, 95), R.uniform(-75, -14))
        if all(math.dist(c, q) > .86*(r + w[1]) for q, w in cells): cells.append((c, (r*R.uniform(.85, 1.1), r*R.uniform(.9, 1.2), r)))
    for i, (c, r) in enumerate(cells):
        v = sphere_pts(2600, i); v = v*(1 + .05*np.sin(v[:, [1]]*4 + i) + .04*np.sin(v[:, [0]]*5 + 2*i)); import scipy.spatial as sp; f = [tuple(map(int, q)) for q in sp.ConvexHull(sphere_pts(2600, i)).simplices]; n = np.cross(v[[q[1] for q in f]] - v[[q[0] for q in f]], v[[q[2] for q in f]] - v[[q[0] for q in f]]); f = [q if (n[k]*v[q[0]]).sum() > 0 else q[::-1] for k, q in enumerate(f)]
        o = mesh("wall", v*np.array(r) + np.array(c), f, wall); o2 = mesh("inner", v*np.array(r)*.955 + np.array(c), f, inner); P = sphere_pts(74, i*1.7) if i else sphere_pts(74, 2.2)
        for p in P:
            if i == 0 and p[2] > .80: continue
            q = V(p*np.array(r)*.86*R.uniform(.93, 1.0)); nn = V(p/np.array(r)).normalized(); z = nn.to_track_quat("Z", "Y").to_matrix().to_4x4() @ M.Rotation(R.random()*6, 4, "Z") @ M.Rotation(R.uniform(-.3, .3), 4, "X"); k = R.uniform(.8, 1.1); copy(base, M.Translation(V(c) + q) @ z @ M.Diagonal((2.5*k, 3.2*k, 1.35*k, 1)))
        o = ball("nuc", nuc, 5.2, 4); o.location = V(c) + V((R.uniform(-6, 6), R.uniform(-9, 9), -2)) if i else V((9.5, -11, -14)); o.scale = (1, 1.1, .8)
    copy(base, M.Translation((0, 0, -1.4)) @ M.Rotation(.12, 4, "X") @ M.Diagonal((3.0, 4.0, 1.5, 1)))
    for a, rr in ((.6, 6.6), (2.0, 7.4), (3.3, 6.4), (4.4, 7.8), (5.4, 7.0)): copy(base, M.Translation((rr*math.cos(a), rr*1.2*math.sin(a), -3.2)) @ M.Rotation(a, 4, "Z") @ M.Rotation(.45, 4, "Y") @ M.Diagonal((2.5, 3.1, 1.3, 1)))
    cam = camera((0, 0, D), (0, 0, 0)); blur = .010

if LV == "chloro":
    dark_world((.45, .85, .35), (.06, .25, .16), 1.0); sunlamp((-.55, .45, .7), 3.4, (1, .95, .72), .15); sunlamp((.8, -.5, .25), 1.5, (.3, .9, .8), .3); D = 40; fog = (.02, .085, .035)
    v, f = [], []; nu, nv = 150, 70                                 # the bag, cut open towards us
    for sh, zz in ((1, .30), (.965, .30)):
        n0 = len(v)
        for i in range(nv + 1):
            a = math.pi/2 + math.asin(zz*0 + .10) if False else math.acos(-1 + i/nv*(1 + .42)); 
            for j in range(nu): b_ = j/nu*math.tau; edge = 1 + .006*math.sin(b_*9) + .004*math.sin(b_*17 + 1); v.append((3.7*sh*math.sin(a)*math.cos(b_)*edge, 5.1*sh*math.sin(a)*math.sin(b_)*edge, 2.0*sh*math.cos(a) - .55))
        f += [(n0 + i*nu + j, n0 + i*nu + (j+1) % nu, n0 + (i+1)*nu + (j+1) % nu, n0 + (i+1)*nu + j) for i in range(nv) for j in range(nu)]
    f += [(nv*nu + j, nv*nu + (j+1) % nu, (nv+1)*nu + nv*nu + (j+1) % nu, (nv+1)*nu + nv*nu + j) for j in range(nu)]
    mesh("bag", v, f, material("bag", lambda nt: bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 2.2, 5), lin("5FA83A"), lin("A8D65A")), Roughness=.4, Subsurface_Weight=.4, Subsurface_Radius=(.2, .4, .1), Coat_Weight=.3, Normal=bump(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 14, 4), .05, .4))))
    dm = material("disc", lambda nt: (lambda o: bsdf(nt, Base_Color=mixc(nt, noise(nt, o, 9, 5).ss(.35, .65), lin("0F6B20"), lin("49B62E")), Roughness=.33, Subsurface_Weight=.25, Subsurface_Radius=(.03, .06, .02), Coat_Weight=.35, Normal=bump(nt, voro(nt, o, 26, "F1", 1, "3D")[0]*-1, .012, .5), Emission_Color=lin("3FB523"), Emission_Strength=.07))(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"]))
    N = 56; pr = [(0, .5)] + [(.90 + .10*math.sin(a), .5*math.cos(a)) for a in np.linspace(0, math.pi, 9)] + [(0, -.5)]; dv = [(r*math.cos(k*math.tau/N), r*math.sin(k*math.tau/N), z) for r, z in pr for k in range(N)]; df = [(i*N + k, (i+1)*N + k, (i+1)*N + (k+1) % N, i*N + (k+1) % N) for i in range(len(pr) - 1) for k in range(N)]; disc = mesh("disc", dv, df, dm); disc.location = (0, 0, -999)
    st = [(V((0, 0, 0)), M.Rotation(.50, 4, "X") @ M.Rotation(-.34, 4, "Y"), .40, 15)]; tries = 0
    while len(st) < 46 and tries < 9000:
        tries += 1; p = V((R.uniform(-3.2, 3.2), R.uniform(-4.5, 4.5), R.uniform(-1.9, .05)))
        if (p.x/3.25)**2 + (p.y/4.6)**2 + ((p.z + .55)/1.65)**2 < .93 and all((p - q[0]).length > .88 for q in st): st.append((p, M.Rotation(R.uniform(-1.1, 1.1), 4, "X") @ M.Rotation(R.uniform(-1.1, 1.1), 4, "Y"), R.uniform(.27, .42), R.randint(7, 17)))
    for p, r_, rad, n in st:
        for k in range(n): j = V((R.gauss(0, .012), R.gauss(0, .012), 0)); copy(disc, M.Translation(p) @ r_ @ M.Translation(j - V((0, 0, k*.052))) @ M.Diagonal((rad*R.uniform(.94, 1.04), rad*R.uniform(.94, 1.04), .040, 1)))
    lam = material("lam", lambda nt: bsdf(nt, Base_Color=lin("3E9A34"), Roughness=.35, Subsurface_Weight=.3, Subsurface_Radius=(.03, .06, .02), Coat_Weight=.3))   # bridges between the stacks
    for i, (p, r_, rad, n) in enumerate(st):
        if i == 0: continue
        for q in [q for q in sorted(st, key=lambda q: (q[0] - p).length)[1:5] if q is not st[0]][:3]:
            for h in R.sample(range(1, 7), 2):
                a, b_ = p + r_.to_3x3() @ V((0, 0, -h*.052)), q[0] + q[1].to_3x3() @ V((0, 0, -h*.052)); d = b_ - a; wv = (r_.to_3x3() @ V((0, 0, 1))).cross(d).normalized()*R.uniform(.07, .16); nn = wv.cross(d).normalized(); vs = [a + d*u + wv*s*(1 + .5*math.sin(u*9 + i)) + nn*(.05*math.sin(u*math.pi)*math.sin(u*7 + i) + t) for t in (-.009, .009) for u in np.linspace(0, 1, 15) for s in (-1, 1)]; mesh("lam", vs, [(o + 2*k, o + 2*k + 1, o + 2*k + 3, o + 2*k + 2) for o in (0, 30) for k in range(14)] + [(2*k + s, 2*k + 2 + s, 32 + 2*k + s, 30 + 2*k + s) for k in range(14) for s in (0, 1)], lam)
    sm = material("starch", lambda nt: bsdf(nt, Base_Color=lin("EFE7D2"), Roughness=.3, Subsurface_Weight=.6, Subsurface_Radius=(.3, .25, .2), Coat_Weight=.4)); [(lambda o: (o.__setattr__("location", c), o.__setattr__("scale", s), o.__setattr__("rotation_euler", (.4, .3, a))))(ball("starch", sm, 1, 4)) for c, s, a in (((1.75, 2.35, -.25), (.62, .95, .42), .6), ((-1.7, -2.7, -.35), (.55, .85, .4), -.5))]
    ym = material("oil", lambda nt: bsdf(nt, Base_Color=lin("F2B632"), Roughness=.12, Subsurface_Weight=.4, Coat_Weight=.6)); dot = ball("oil", ym, .075, 3); P = [q for q in G.uniform((-3.3, -4.6, -1.7), (3.3, 4.6, .25), (500, 3)) if (q[0]/3.3)**2 + (q[1]/4.7)**2 + ((q[2] + .55)/1.7)**2 < .95 and math.hypot(q[0], q[1]) > .55]; scatter(P[:90], dot); rb = ball("rib", material("rib", lambda nt: bsdf(nt, Base_Color=lin("BFE07A"), Roughness=.4)), .022, 2); scatter(P[90:] + [tuple(q) for q in G.uniform((-3, -4.2, -1.3), (3, 4.2, -.1), (900, 3)) if (q[0]/3)**2 + (q[1]/4.2)**2 < .9], rb)
    cam = camera((0, 0, D), (0, 0, 0)); blur = .010

if LV == "membrane":
    from rdkit import Chem; from rdkit.Chem import AllChem
    dark_world((.55, .80, .55), (.10, .22, .30), 1.0); sunlamp((-.55, .5, .65), 3.6, (1, .93, .75), .12); sunlamp((.8, -.5, .2), 1.6, (.35, .8, 1), .3); D = 900; fog = (.03, .10, .07)
    # chlorophyll a, with magnesium set in the middle
    m = Chem.AddHs(Chem.MolFromSmiles("CCC1=C(C)C2=NC1=CC1=C(C)C3=C(N1)C(=C1N=C(C=C4NC(=C2)C(C=C)=C4C)C(C)C1CCC(=O)OCC=C(C)CCCC(C)CCCC(C)CCCC(C)C)C(C(=O)OC)C3=O")); ok = AllChem.EmbedMolecule(m, randomSeed=5); AllChem.MMFFOptimizeMolecule(m, maxIters=2000); P = m.GetConformer().GetPositions()/10; Ns = [a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() == "N"]; c = P[Ns].mean(0); P -= c; _, _, vt = np.linalg.svd(P[Ns]); n = vt[2]; tail = P.mean(0); tail -= n*tail.dot(n); yv = -tail/np.linalg.norm(tail); xv = np.cross(yv, n); P = np.stack([P @ xv, P @ yv, P @ n], 1); print("chlorophyll embedded:", ok, "N ring radius nm", np.linalg.norm(P[Ns], axis=1).round(3))
    COL = {"C": ("3E4A45", .036), "N": ("3C7DFF", .038), "O": ("FF4A36", .036), "H": ("E8EDE6", .021)}; am = {k: material("at" + k, lambda nt, c=c_: bsdf(nt, Base_Color=lin(c), Roughness=.22, Coat_Weight=.6)) for k, (c_, _) in COL.items()}; bm = material("bond", lambda nt: bsdf(nt, Base_Color=lin("AEBBB2"), Roughness=.3, Coat_Weight=.4)); mg = material("Mg", lambda nt: bsdf(nt, Base_Color=lin("5BFF3C"), Roughness=.18, Coat_Weight=.7, Emission_Color=lin("4DFF2A"), Emission_Strength=.55))
    def molecule(T, hyd=True):
        for a in m.GetAtoms():
            i, s = a.GetIdx(), a.GetSymbol()
            if a.GetSymbol() == "H" and (not hyd or a.GetNeighbors()[0].GetSymbol() == "N"): continue
            copy(balls[s], T @ M.Translation(P[i]))
        copy(balls["Mg"], T); parts = [tube([V(P[b.GetBeginAtomIdx()]), V(P[b.GetEndAtomIdx()])], .012, 10) for b in m.GetBonds() if "H" not in (b.GetBeginAtom().GetSymbol() + b.GetEndAtom().GetSymbol()) or (hyd and "N" not in (b.GetBeginAtom().GetSymbol(), b.GetEndAtom().GetSymbol()))] + [tube([V((0, 0, 0)), V(P[k])], .010, 10) for k in Ns]; o = mesh("bonds", *merge(parts), bm); o.matrix_world = T
    balls = {k: ball("b" + k, am[k], r, 4) for k, (_, r) in COL.items()}; balls["Mg"] = ball("bMg", mg, .062, 5); [o.__setattr__("location", (0, 0, 99999)) for o in balls.values()]
    molecule(M.Identity(4)); [molecule(M.Translation(p) @ M.Rotation(a, 4, "Z") @ M.Rotation(b_, 4, "X") @ M.Rotation(.5, 4, "Y"), False) for p, a, b_ in (((2.5, 1.1, -1.4), 1.0, .9), ((-2.4, 1.6, -1.6), 4.0, -.8), ((.6, 3.1, -1.8), 2.4, .7), ((-1.9, -2.4, -1.5), 5.2, .8), ((2.3, -2.2, -1.7), .2, -.9))]
    # the sheet: tens of thousands of fat molecules, only their round heads showing
    hd = material("head", lambda nt: (lambda r_: haze(nt, bsdf(nt, Base_Color=mixc(nt, r_, lin("93A63A"), lin("D2CE62")), Roughness=.35, Subsurface_Weight=.25, Subsurface_Radius=(.3, .2, .1), Coat_Weight=.3), D + 4, D + 60, fog))(X(nt, nt.nodes.new("ShaderNodeObjectInfo").outputs["Random"]))); h = ball("head", hd, .47, 3); g = [(i*.86 + (j % 2)*.43 + R.gauss(0, .07), j*.745 + R.gauss(0, .07), -3.0 + R.gauss(0, .10) + .9*math.sin(i*.05)*math.sin(j*.043)) for i in range(-190, 191) for j in range(-380, 381)]; g = [p for p in g if math.hypot(p[0], p[1]) > 5.2]; print("fat molecules", len(g)); scatter(g, h)
    pc = [lin(c) for c in ("2FA04A", "1E8A6A", "58B83A", "2C7FA0", "A7C23A")]; prot = []
    pm = material("prot", lambda nt: (lambda oi: haze(nt, bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], .5, 4).ss(.3, .7), oi, mixc(nt, .22, oi, (1, 1, .8)), "MIX"), Roughness=.4, Subsurface_Weight=.25, Subsurface_Radius=(.6, .8, .4), Coat_Weight=.25, Normal=bump(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 1.6, 5), .5, .6)), D + 6, D + 80, fog))(nt.nodes.new("ShaderNodeObjectInfo").outputs["Color"]))
    for q in range(7): parts = [((R.gauss(0, 2.6), R.gauss(0, 2.2), R.gauss(-1.2, 1.1)), R.uniform(1.2, 2.2)) for _ in range(34)]; o = melt(parts, .22); o.data.materials.append(pm); o.location = (0, 0, 99999); prot.append(o)
    spots = [(0, 0)]; t = 0
    while len(spots) < 700 and t < 60000:
        t += 1; p = (R.uniform(-150, 150), R.uniform(-255, 255))
        if all((p[0]-q[0])**2 + (p[1]-q[1])**2 > 108 for q in spots) and math.hypot(*p) > 13.5: spots.append(p); o = copy(R.choice(prot), M.Translation((*p, R.uniform(-1.6, -.2) + .9*math.sin(p[0]*.058)*math.sin(p[1]*.058))) @ M.Rotation(R.random()*6.3, 4, "Z") @ M.Diagonal((R.uniform(.85, 1.2), R.uniform(.85, 1.2), R.uniform(.8, 1.5), 1))); o.color = (*R.choice(pc), 1)
    ring = [((4.6*math.cos(a) + R.gauss(0, .3), 4.9*math.sin(a) + R.gauss(0, .3), R.gauss(-1.6, .7)), R.uniform(1.1, 1.7) + .35*math.cos(3*a)) for a in np.linspace(0, math.tau, 44, endpoint=False)] + [((R.uniform(-4, 4), R.uniform(-4, 4), -5.4), 1.9) for _ in range(70)]; o = melt(ring, .16); o.data.materials.append(pm); o.color = (*lin("35B04A"), 1)
    cam = camera((0, 0, D), (0, 0, 0)); blur = .006

if LV == "nucleus":
    dark_world((.35, .30, .9), (.5, .22, .4), .45); [bpy.context.scene.world.node_tree.links.remove(l) for l in list(bpy.context.scene.world.node_tree.links) if l.to_socket.name == "Strength"]; bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = .45; sc.render.film_transparent = True; sunlamp((-.5, .6, .7), 3.0, (1, .9, .8), .2); D = 60; mk = lambda n, c, e: material(n, lambda nt: bsdf(nt, Base_Color=mixc(nt, noise(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 2.2, 4).ss(.35, .65), lin(c), lin(e)), Roughness=.25, Coat_Weight=.6, Subsurface_Weight=.3, Emission_Color=lin(c), Emission_Strength=.45)); kinds = [ball("p", mk("p", "FF5A2A", "FFB05A"), .86, 5), ball("n", mk("n", "3F6BFF", "8FB4FF"), .86, 5)]; [o.__setattr__("location", (0, 0, 9999)) for o in kinds]
    p = G.normal(0, 1.6, (24, 3))
    for _ in range(3000):                                          # 12 + 12 balls pulled together until they touch
        d = p[:, None] - p[None]; r = np.linalg.norm(d, axis=-1) + np.eye(24)*9; p += ((d/r[..., None])*np.maximum(0, 1.55 - r)[..., None]).sum(1)*.25 - p*.012
    o_ = np.argsort(G.random(24)); [copy(kinds[int(k % 2)], M.Translation(p[i]) @ rot()) for k, i in enumerate(o_)]; cam = camera((0, 0, D), (0, 0, 0)); blur = 0
for a in WS: shoot(f"{OUT}/{LV}_{float(a):.4f}.exr", cam, D, float(a), blur=blur*0 if LV in ("skin", "membrane") else 0)
