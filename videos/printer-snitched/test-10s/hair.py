"""Very short, tight hair: a scalp shadow plus thousands of tiny curls grown from it, instead of a plastic wig."""
from person import *
from mathutils import noise
_r = pack(next(x for x in CAT['hair'] if x['id'] == 'afro01')['file'])
def crop_hair(P, L=.010, n=15000, c=(.007, .0055, .005), seed=1, fade=.035, rad=.00042):
    q = _r[1]['refs'].reshape(-1, 3).astype(int); w = _r[1]['weights'].reshape(-1, 3); V = P.V; sc = np.zeros(len(V), bool); sc[np.unique(q[w > .15])] = True; F = [f for f in BF if all(sc[i] for i in f)]
    E = {}
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): E[frozenset((a, b))] = E.get(frozenset((a, b)), 0) + 1
    rim = conv(V[sorted({i for e, k in E.items() if k == 1 for i in e})]); X = conv(V)
    A = np.array([[X[f[k % len(f)]] for k in range(4)] for f in F]); cr = np.cross(A[:, 1] - A[:, 0], A[:, 3] - A[:, 0]); ar = np.linalg.norm(cr, axis=1); nn = cr/(ar[:, None] + 1e-12); wv = np.array([[WM[f[k % len(f)]] for k in range(4)] for f in F])
    rng = np.random.default_rng(seed); k = rng.choice(len(F), n, p=ar/ar.sum()); u, v = rng.random((2, n, 1)); p = (A[k, 0]*(1 - u) + A[k, 1]*u)*(1 - v) + (A[k, 3]*(1 - u) + A[k, 2]*u)*v; N_ = nn[k]
    d = np.sqrt(((p[:, None] - rim[None])**2).sum(-1)).min(1); keep = rng.random(n) < np.clip(.15 + d/.012, 0, 1); p, N_, d = p[keep], N_[keep], d[keep]; n = len(p); l = L*np.clip(.16 + d/fade, 0, 1)*rng.uniform(.75, 1.15, n)
    t1 = np.cross(N_, rng.normal(size=(n, 3))); t1 /= np.linalg.norm(t1, axis=1)[:, None]; t2 = np.cross(N_, t1); S = 7; ph = rng.uniform(0, 6.28, n); cu = bpy.data.curves.new(P.name + '_hair', 'CURVE'); V_, F_ = [], []        # tiny three-sided curls as one mesh, so they follow the head bone
    s = np.linspace(0, 1, S)[None, :, None]; an = ph[:, None, None] + s*7.5; C_ = p[:, None] + N_[:, None]*(s*l[:, None, None]) + (t1[:, None]*np.cos(an) + t2[:, None]*np.sin(an))*(.17*l[:, None, None]*s**.6); Q = []
    for a in range(3): b = a*2.094; Q.append(C_ + (t1[:, None]*np.cos(b) + t2[:, None]*np.sin(b))*rad*(1 - .6*s))
    Q = np.stack(Q, 2).reshape(-1, 3); base = np.arange(n)[:, None, None]*S*3; i = np.arange(S - 1)[None, :, None]*3; a = np.arange(3)[None, None]; b = (a + 1) % 3; f = np.stack([base + i + a, base + i + b, base + i + 3 + b, base + i + 3 + a], -1).reshape(-1, 4)
    me = bpy.data.meshes.new(P.name + '_curls'); me.vertices.add(len(Q)); me.vertices.foreach_set('co', Q.astype('f').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype('i').ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, dtype='i')); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', [True]*len(f))
    mt = bpy.data.materials.new('curls'); mt.use_nodes = True; B = mt.node_tree.nodes['Principled BSDF']; B.inputs['Base Color'].default_value = (*c, 1); B.inputs['Roughness'].default_value = .62; B.inputs['Specular IOR Level'].default_value = .3; me.materials.append(mt)
    o = bpy.data.objects.new(P.name + '_curls', me); bpy.context.scene.collection.objects.link(o); g = o.vertex_groups.new(name='head'); g.add(list(range(len(Q))), 1., 'REPLACE'); m = o.modifiers.new('arm', 'ARMATURE'); m.object = P.arm; o.parent = P.arm; P.ob['curls'] = o
    # the shadow on the scalp under the curls
    dv = np.sqrt(((X[:, None] - rim[None])**2).sum(-1)).min(1) if False else None; use = sorted({i for f in F for i in f}); ix = {v: j for j, v in enumerate(use)}; m2 = bpy.data.meshes.new(P.name + '_scalp'); m2.from_pydata((X[use] + np.array([0, 0, 0])).tolist(), [], [[ix[i] for i in f] for f in F]); m2.polygons.foreach_set('use_smooth', [True]*len(F)); at = m2.attributes.new('edge', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.clip(np.sqrt(((X[use][:, None] - rim[None])**2).sum(-1)).min(1)/.016, 0, 1).astype('f'))
    ms = bpy.data.materials.new('scalp'); ms.use_nodes = True; T_, K = ms.node_tree.nodes, ms.node_tree.links; B = T_['Principled BSDF']; B.inputs['Base Color'].default_value = (*c, 1); B.inputs['Roughness'].default_value = .9; B.inputs['Specular IOR Level'].default_value = .1; a_ = T_.new('ShaderNodeAttribute'); a_.attribute_name = 'edge'; K.new(a_.outputs['Fac'], B.inputs['Alpha']); m2.materials.append(ms)
    o2 = bpy.data.objects.new(P.name + '_scalp', m2); bpy.context.scene.collection.objects.link(o2); o2.parent = P.arm
    for kk, b_ in enumerate(BN):
        z = [(j, WM[i, kk]) for i, j in ix.items() if WM[i, kk] > .003]
        if z: g = o2.vertex_groups.new(name=b_); [g.add([j], float(x), 'REPLACE') for j, x in z]
    m = o2.modifiers.new('arm', 'ARMATURE'); m.object = P.arm; dd = o2.modifiers.new('d', 'DISPLACE'); dd.strength = .0012; dd.mid_level = 0; P.ob['scalp'] = o2; return n
