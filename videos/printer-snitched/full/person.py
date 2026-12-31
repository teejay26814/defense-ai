"""A dressed, posable person from free MakeHuman (CC0) data, built straight in Blender. MakeHuman units: 1 dm, y up, z forward -> metres, z up, facing -y."""
import bpy, gzip, json, struct, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
R = '/tmp/claude-0/s/858827397796/scratchpad/b3/'; M = R + 'anny/anny/data/mpfb2/'; A = R + 'npm/ara3d-data/package/assets/'
CAT = json.load(open(A + 'catalog.json')); T = A + 'textures/'
def conv(v): v = np.asarray(v, float); return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)*.1
def obj():
    V, U, F, FU, g = [], [], [], [], ''
    for l in open(M + '3dobjs/base.obj'):
        if l[:2] == 'v ': V.append([float(x) for x in l.split()[1:4]])
        elif l[:3] == 'vt ': U.append([float(x) for x in l.split()[1:3]])
        elif l[:2] == 'g ': g = l.split()[1]
        elif l[:2] == 'f ' and g == 'body': p = [x.split('/') for x in l.split()[1:]]; F.append([int(x[0]) - 1 for x in p]); FU.append([int(x[1]) - 1 for x in p])
    return np.array(V), np.array(U), F, FU
BV, BU, BF, BFU = obj()
def target(p):
    f = M + 'targets/' + p + '.target.gz'; D = np.zeros_like(BV)
    for l in gzip.open(f, 'rt'):
        s = l.split()
        if len(s) == 4 and s[0].isdigit(): D[int(s[0])] = [float(x) for x in s[1:]]
    return D
def pack(f):
    b = gzip.open(A + f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n]); o = 8 + n; o += (-o) % 4 if False else 0; r = {}
    for a in h['arrays']: t = dict(Uint32Array='<u4', Float32Array='<f4', Uint8Array='u1', Uint16Array='<u2', Int32Array='<i4', Int16Array='<i2')[a['type']]; r[a['name']] = np.frombuffer(b, t, a['length'], o + a['offset'])
    return h['meta'], r
def fit(m, r, V):
    q = r['refs'].reshape(-1, 3).astype(int); w = r['weights'].reshape(-1, 3); s = np.array([abs(V[e[0]][i] - V[e[1]][i])/e[2] if e else 1. for i, e in enumerate(m['scale'])]) if m.get('scale') else np.ones(3)
    return (V[q]*w[..., None]).sum(1) + r['offsets'].reshape(-1, 3)*s, q, w
def img(f, data=False): i = bpy.data.images.load(T + f, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def mat(name, tex=None, rough=.6, nor=None, alpha=False, tint=None, sss=0, mult=1., spec=.4, dark=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec
    if tex:
        t = N.new('ShaderNodeTexImage'); t.image = img(tex); c = t.outputs['Color']
        if tint: x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = mult; x.inputs[7].default_value = (*tint, 1); L.new(c, x.inputs[6]); c = x.outputs[2]
        L.new(c, b.inputs['Base Color'])
        if alpha: L.new(t.outputs['Alpha'], b.inputs['Alpha'])
        if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1., .35, .2); b.inputs['Subsurface Scale'].default_value = .008
        if sss: u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .12; u.inputs['Distance'].default_value = .002; L.new(t.outputs['Color'], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    elif tint: b.inputs['Base Color'].default_value = (*tint, 1)
    if nor: n = N.new('ShaderNodeTexImage'); n.image = img(nor, True); q = N.new('ShaderNodeNormalMap'); q.inputs[0].default_value = .8; L.new(n.outputs[0], q.inputs[1]); L.new(q.outputs[0], b.inputs['Normal'])
    return m
def mesh(name, V, F, FU, U, W, mt, arm, sub=1, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(conv(V).tolist(), [], [list(map(int, f)) for f in F]); uv = me.uv_layers.new(); uv.data.foreach_set('uv', np.array([U[i] for f in FU for i in f], 'f').ravel()); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(mt); me.update()
    o = bpy.data.objects.new(name, me); (col or bpy.context.scene.collection).objects.link(o)
    for bn, d in W.items():
        g = o.vertex_groups.new(name=bn)
        for i, w in d: g.add([int(i)], float(w), 'REPLACE')
    a = o.modifiers.new('arm', 'ARMATURE'); a.object = arm; a.use_deform_preserve_volume = True; o.parent = arm
    if sub: s = o.modifiers.new('sub', 'SUBSURF'); s.levels = 0; s.render_levels = sub
    return o
WR = json.load(open(M + 'rigs/standard/weights.default.json'))['weights']; RG = json.load(open(M + 'rigs/standard/rig.default.json')); RG = RG.get('bones', RG); JM, _ = pack('base.pack'); J = JM['joints']
WM = np.zeros((len(BV), len(WR)), 'f'); BN = list(WR); KEEP_WRIST = os.environ.get('KW') == '1'
for k, b in enumerate(BN):
    for i, w in WR[b]: WM[int(i), k] = w
class Person:
    def __init__(s, name, macro, skin, hair, outfit, shoes='shoes01', eyes='brown', brows='eyebrow001', haircol=None, tint=None, tintk=1., skintint=None, col=None, sub=1, hide=(), solid=False):
        s.solid = solid
        V = BV.copy()
        for t, w in macro.items(): V += w*target(t)
        s.V = V; s.name = name; get = lambda k, i: next(x for x in CAT[k] if x['id'] == i); ad = bpy.data.armatures.new(name); s.arm = arm = bpy.data.objects.new(name, ad); (col or bpy.context.scene.collection).objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
        pt = lambda b, e: conv(V[J[f'{b}____{e}']].mean(0))
        for b in RG: e = ad.edit_bones.new(b); e.head = pt(b, 'head'); e.tail = pt(b, 'tail'); e.roll = RG[b].get('roll', 0)
        for b, d in RG.items():
            if d.get('parent'): ad.edit_bones[b].parent = ad.edit_bones[d['parent']]
        bpy.ops.object.mode_set(mode='OBJECT'); s.ob = {}; cut = np.zeros(len(V), bool); P = []
        L = [('hair', hair), ('outfits', outfit), ('shoes', shoes), ('eyebrows', brows), ('eyelashes', 'eyelashes02')]
        for k, i in L:
            if not i: continue
            c = get(k, i); m, r = pack(c['file']); P.append((k, c, m, r)); cut[r['deleteVerts'].astype(int)] = True
        P.append(('eyes', dict(material=dict(diffuse=f'eyes_{eyes}.png')), *pack(CAT['eyeMesh'])))
        t = CAT['teeth'][0]; P.append(('teeth', t, *pack(t['file']))); P.append(('tongue', CAT['tongue'], *pack(CAT['tongue']['file'])))
        if KEEP_WRIST: cut[WM[:, [i for i, b in enumerate(BN) if b.startswith(('wrist', 'lowerarm02'))]].sum(1) > .25] = False
        keep = [n for n, f in enumerate(BF) if not all(cut[i] for i in f)]; cl = lambda x: {BN[k]: [(i, x[i, k]) for i in np.flatnonzero(x[:, k] > .003)] for k in range(len(BN)) if (x[:, k] > .003).any()}
        s.ob['body'] = mesh(name + '_body', V[:13380] if False else V, [BF[n] for n in keep], [BFU[n] for n in keep], BU, cl(WM), mat('skin', f'skin_{skin}.jpg', .5, sss=.12, tint=skintint, spec=.35), arm, sub, col); me = s.ob['body'].data
        for k, c, m, r in P:
            X, q, w = fit(m, r, V); W = (WM[q]*w[..., None]).sum(1); W = np.clip(W, 0, 1); W /= W.sum(1, keepdims=True) + 1e-9; n = 0; F, FU = [], []
            for z in r['faceSizes'].astype(int).tolist(): F.append(r['faceVerts'][n:n + z]); FU.append(r['faceUVs'][n:n + z]); n += z
            d = c['material']; dye = {'hair': haircol, 'outfits': tint}.get(k); tx = (d.get('solid') if s.solid and k == 'outfits' else None) or (d.get('dye') if dye and d.get('dye') else d.get('diffuse'))
            mt = mat(k, tx, dict(hair=.85, outfits=.88, eyes=.06, eyebrows=.8).get(k, .5), d.get('normal'), k in ('hair', 'eyebrows', 'eyelashes', 'eyes', 'teeth'), dye if dye else None, mult=tintk, spec=dict(outfits=.2, eyes=.6, hair=.12).get(k, .35))
            s.ob[k] = mesh(f'{name}_{k}', X, F, FU, r['uvs'].reshape(-1, 2), cl(W), mt, arm, sub if k != 'eyebrows' else 0, col); s.ob[k]['refs'] = 1; s.__dict__.setdefault('fit', {})[k] = (q, w)
        bpy.context.view_layer.update()
    def face(s, units, race='african'):       # expression as shape keys on every part, so it can be animated
        for u, w in units.items():
            D = target(f'expression/units/{race}/{u}')
            for k, o in s.ob.items():
                if k in ('curls', 'scalp'): continue
                d = D if k == 'body' else (D[s.fit[k][0]]*s.fit[k][1][..., None]).sum(1)
                if np.abs(d).max() < 1e-5: continue
                if not o.data.shape_keys: o.shape_key_add(name='Basis')
                b = o.data.shape_keys.key_blocks.get(u) or o.shape_key_add(name=u); X = np.zeros(len(o.data.vertices)*3, 'f'); o.data.vertices.foreach_get('co', X); b.data.foreach_set('co', X + conv(d).astype('f').ravel()); b.value = w
    # --- posing in world space
    def pb(s, b): return s.arm.pose.bones[b]
    def hd(s, b): return s.arm.matrix_world @ s.pb(b).head
    def tl(s, b): return s.arm.matrix_world @ s.pb(b).tail
    def spin(s, b, q):                      # turn a bone by a world rotation about its own head
        p = s.pb(b); W = s.arm.matrix_world; h = W @ p.head; m = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ W @ p.matrix; p.matrix = W.inverted() @ m; bpy.context.view_layer.update()
    def rot(s, b, ax, deg): s.spin(b, Quaternion(Vector(ax), np.radians(deg)))
    def aim(s, b, end, to): a = end() - s.hd(b); c = Vector(to) - s.hd(b); s.spin(b, a.rotation_difference(c))
    def limb(s, a, m, e, tgt, pole):        # two-bone reach: root bone a, middle bone m, end bone e
        tgt = Vector(tgt); A_ = s.hd(a); l1 = (s.hd(m) - A_).length; l2 = (s.hd(e) - s.hd(m)).length; d = tgt - A_; L = min(d.length, (l1 + l2)*.998); d.normalize(); x = (l1*l1 - l2*l2 + L*L)/(2*L); h = max(0, l1*l1 - x*x)**.5; p = Vector(pole) - A_; p = (p - d*p.dot(d)).normalized(); K = A_ + d*x + p*h
        s.aim(a, lambda: s.hd(m), K); s.aim(m, lambda: s.hd(e), A_ + d*L)
    def arm_to(s, side, wrist, elbow): s.limb(f'upperarm01.{side}', f'lowerarm01.{side}', f'wrist.{side}', wrist, elbow)
    def leg_to(s, side, ankle, knee): s.limb(f'upperleg01.{side}', f'lowerleg01.{side}', f'foot.{side}', ankle, knee)
    def hand(s, side, fwd, palm):           # fingers point along fwd, palm faces palm
        b = f'wrist.{side}'; f = Vector(fwd).normalized(); a = (s.hd(f'finger3-1.{side}') - s.hd(b)).normalized(); s.spin(b, a.rotation_difference(f)); k = (s.hd(f'finger2-1.{side}') - s.hd(f'finger5-1.{side}')); f0 = (s.hd(f'finger3-1.{side}') - s.hd(b)).normalized(); n = f0.cross(k)*(1 if side == 'L' else -1); n = (n - f*n.dot(f)).normalized(); p = Vector(palm); p = (p - f*p.dot(f)).normalized(); import math
        g = math.atan2(f.dot(n.cross(p)), n.dot(p)); s.spin(f'lowerarm02.{side}', Quaternion((s.hd(b) - s.hd(f'lowerarm02.{side}')).normalized(), g*.45)); s.spin(b, Quaternion(f, g*.55))
    def curl(s, side, deg, fingers=(2, 3, 4, 5), split=(1., 1.1, .7)):
        f = (s.hd(f'finger3-1.{side}') - s.hd(f'wrist.{side}')).normalized(); k = (s.hd(f'finger2-1.{side}') - s.hd(f'finger5-1.{side}')).normalized()*(1 if side == 'L' else -1)
        for i in fingers:
            for j in (1, 2, 3): s.spin(f'finger{i}-{j}.{side}', Quaternion(k, -np.radians(deg*split[j - 1])))
MAN = lambda race='african', h=.35, w=0., m=.3: {f'macrodetails/{race}-male-young': 1., 'macrodetails/universal-male-young-averagemuscle-averageweight': 1. - abs(w) - m, 'macrodetails/universal-male-young-maxmuscle-averageweight': m, 'macrodetails/universal-male-young-averagemuscle-' + ('maxweight' if w > 0 else 'minweight'): abs(w), 'macrodetails/height/male-young-averagemuscle-averageweight-maxheight': h, 'macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions': .6}
