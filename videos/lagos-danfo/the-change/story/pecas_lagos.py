"""The Lagos road as plain meshes (numpy only), so the same set can be drawn by Blender or by three.js.
part = (name, vertices, normals, triangles, colour, dict(rough, metal, emit, alpha))"""
import numpy as np, math
P = []; TAG = ['set']; SKIP = set()
def out(n, V, N, F, c, **k):
    if n in SKIP: return
    P.append((n, np.asarray(V, np.float32), np.asarray(N, np.float32), np.asarray(F, np.int32), c, dict(dict(rough=.45, metal=0., emit=0., alpha=1.), **k), TAG[0]))
def grid(n, m): I = np.arange(n*m).reshape(n, m); a, b, c, d = I[:-1, :-1].ravel(), I[1:, :-1].ravel(), I[1:, 1:].ravel(), I[:-1, 1:].ravel(); return np.r_[np.c_[a, b, c], np.c_[a, c, d]]
def norms(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], n)
    return N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
def rbox(size, r, n=4, mid=6):      # box with round edges
    h = np.array(size, float)/2; r = min(r, h.min()*.999); V, N, F, o = [], [], [], 0
    u = lambda a: np.r_[np.linspace(-a, -a + r, n + 1), np.linspace(-a + r, a - r, mid)[1:-1], np.linspace(a - r, a, n + 1)]
    for ax in range(3):
        i, j = (ax + 1) % 3, (ax + 2) % 3; A, B = np.meshgrid(u(h[i]), u(h[j]), indexing='ij')
        for s in (-1, 1):
            q = np.zeros((A.size, 3)); q[:, i] = A.ravel(); q[:, j] = B.ravel(); q[:, ax] = s*h[ax]; k = np.clip(q, -h + r, h - r); d = q - k; d /= np.linalg.norm(d, axis=1, keepdims=True); f = grid(*A.shape); f = f if s > 0 else f[:, ::-1]
            V.append(k + r*d); N.append(d); F.append(f + o); o += A.size
    return np.concatenate(V), np.concatenate(N), np.concatenate(F)
def rotz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def rotx(a): c, s = math.cos(a), math.sin(a); return np.array([[1., 0, 0], [0, c, -s], [0, s, c]])
def roty(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1., 0], [-s, 0, c]])
def box(n, size, p, c, r=.03, R=None, df=None, at=(0, 0, 0), **k):
    V, N, F = rbox(size, r); 
    if R is not None: V, N = V@R.T, N@R.T
    V = V + np.array(p, float)
    if df: V = df(V.copy())
    if df: M = norms(V, F); N = np.where((M*N).sum(1, keepdims=True) > .5, M*.5 + N*.5, N); N /= np.linalg.norm(N, axis=1, keepdims=True)
    out(n, V + np.array(at), N, F, c, **k)
def rod(n, pts, r, c, k=12, at=(0, 0, 0), taper=1., **kw):
    q = np.array(pts, float); m = len(q); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); up = np.where(np.abs(t[:, 2:]) > .9, [[0, 1., 0]], [[0, 0, 1.]]); a = np.cross(t, up); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(a, t); an = np.linspace(0, 2*np.pi, k + 1)
    d = a[:, None]*np.cos(an)[None, :, None] + b[:, None]*np.sin(an)[None, :, None]; rr = r*np.linspace(1, taper, m)[:, None, None]; F = grid(m, k + 1); V = (q[:, None] + d*rr).reshape(-1, 3); N = d.reshape(-1, 3)
    if (norms(V, F)*N).sum() < 0: F = F[:, ::-1]
    out(n, V + np.array(at), N, F, c, **kw)
def lathe(n, prof, p, c, R=np.eye(3), k=40, **kw):       # (radius, height) turned round z, each edge kept crisp
    V, F, o = [], [], 0; an = np.linspace(0, 2*np.pi, k + 1)
    for (r0, z0), (r1, z1) in zip(prof[:-1], prof[1:]): V.append(np.concatenate([np.c_[r*np.cos(an), r*np.sin(an), 0*an + z] for r, z in ((r0, z0), (r1, z1))])); F.append(grid(2, k + 1) + o); o += 2*(k + 1)
    V = np.concatenate(V); F = np.concatenate(F)[:, ::-1]; N = norms(V, F); out(n, V@R.T + np.array(p), N@R.T, F, c, **kw)
def wheel(p, r, w, side, cap='#D8D4DE'):
    R = roty(math.pi/2*side); lathe('pneu', [(r*.6, -w/2), (r*.92, -w/2), (r, -w*.3), (r, w*.3), (r*.92, w/2), (r*.62, w/2), (r*.58, w*.3)], p, '#2B2734', R, rough=.9); lathe('calota', [(r*.62, w*.2), (r*.58, w*.42), (r*.30, w*.46), (r*.26, w*.62), (0.001, w*.64)], p, cap, R, rough=.3, metal=.5)
    for i in range(6): a = i*math.pi/3; q = R@np.array([math.cos(a)*r*.44, math.sin(a)*r*.44, w*.45]); lathe('furo', [(r*.09, 0), (0.001, .012)], np.array(p) + q, '#3A3644', R, 12)
def blob(seed, p, s, n=2, amp=.22, sq=(1, 1, .85)):
    t = (1 + 5**.5)/2; V = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float); F = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    for _ in range(n):
        T = V[F]; m = [(T[:, i] + T[:, (i + 1) % 3])/2 for i in range(3)]; k = len(F); W = np.concatenate([T[:, 0], T[:, 1], T[:, 2], *m]); i = np.arange(k); F = np.concatenate([np.c_[i, i + 3*k, i + 5*k], np.c_[i + k, i + 4*k, i + 3*k], np.c_[i + 2*k, i + 5*k, i + 4*k], np.c_[i + 3*k, i + 4*k, i + 5*k]]); W, inv = np.unique(np.round(W, 6), axis=0, return_inverse=True); F = inv.ravel()[F]; V = W/np.linalg.norm(W, axis=1, keepdims=True)
    r = np.random.default_rng(seed); D = r.normal(size=(9, 3))*3.2; h = np.sin(V@D.T + r.uniform(0, 6, 9)).mean(1); V = V*(1 + amp*h*1.8)[:, None]*np.array(sq)*s; return V + np.array(p), F
def tree(p, s, seed, dark='#3E7A3A', mid='#5E9E3E', light='#93C24A'):
    r = np.random.default_rng(seed); p = np.array(p, float); rod('tronco', [p, p + [.1*s, 0, 1.2*s], p + [0, .1*s, 2.6*s]], .16*s, '#8A5A48', 10, taper=.6, rough=.9)
    for i in range(16):
        a = r.uniform(0, 6.28); d = r.uniform(0, 1.35); h = r.uniform(2.2, 4.4); d *= 1.25 - .28*abs(h - 3); z = blob(seed*50 + i, p + np.array([math.cos(a)*d, math.sin(a)*d, h])*s, r.uniform(.55, .95)*s); 
        c = light if h > 3.6 else mid if h > 2.9 else dark; out('folha', z[0], norms(*z), z[1], c, rough=.9)
def palm(p, s, seed):
    r = np.random.default_rng(seed); p = np.array(p, float); l = r.uniform(-.5, .5); pts = [p + np.array([l*t*t, 0, 5.2*t])*s for t in np.linspace(0, 1, 12)]; rod('tronco', pts, .17*s, '#A87A5E', 12, taper=.7, rough=.9)
    for i in range(14):
        a = i*2.4 + r.uniform(-.2, .2); L = r.uniform(1.9, 2.5)*s; up = r.uniform(.25, 1.0); u = np.linspace(0, 1, 12); d = np.array([math.cos(a), math.sin(a), 0]); c = pts[-1] + d*(L*u)[:, None] + np.array([0, 0, 1])*((up*u - 1.45*u*u)*L)[:, None]; w = (np.sin(np.pi*np.clip(u*.92 + .06, 0, 1))**.6*.34*s)[:, None]; sd = np.array([-d[1], d[0], 0]); dr = np.array([0, 0, -.55]); V = np.concatenate([c + (sd + dr)*w, c, c + (-sd + dr)*w]); F = grid(3, 12); F = np.r_[F, F[:, ::-1] + 36]; V = np.r_[V, V - [0, 0, .01]]; N = norms(V, F); out('folha', V, N, F, ('#4E9A3E', '#6FB246', '#3B7F3C')[i % 3], rough=.8)

def mattress(p): box('colchao', (1.25, 1.9, .24), p, '#E8547A', .10); [box('listra', (1.27, .10, .25), p + [0, -.70 + i*.36, 0], '#FBE3EA', .09) for i in range(5)]
Y, K, G = '#FFC21A', '#231F2B', '#8E8A9C'
def danfo(at):
    a = np.array(at, float); slope = lambda V: (V.__setitem__((slice(None), 1), V[:, 1] + np.clip(V[:, 2] - 1.28, 0, 1)*.48*np.clip((-V[:, 1] - 1.2)/.8, 0, 1)), V)[1]; b = lambda n, s, p, c, r=.03, **k: box(n, s, p, c, r, at=a, **k)
    b('danfo', (1.86, 4.3, .92), (0, 0, .84), Y, .13); b('saia', (1.80, 4.2, .22), (0, 0, .40), '#4A4454', .05, rough=.8)
    b('teto', (1.80, 3.95, .20), (0, .13, 2.10), Y, .095); b('teto2', (1.72, 3.8, .05), (0, .13, 1.985), '#D9950F', .02)
    for s in (-1, 1):
        rod('coluna', [(s*.83, -2.0, 1.24), (s*.79, -1.72, 2.02)], .055, Y, at=a)
        for y in (-.92, .28, 1.35): b('coluna', (.07, .11, .8), (s*.86, y, 1.62), Y)
        b('coluna', (.10, .3, .85), (s*.84, 1.95, 1.62), Y)
        b('faixa', (.02, 4.02, .13), (s*.932, 0, 1.06), K, .009); b('faixa', (.02, 4.02, .13), (s*.932, 0, .80), K, .009)
        lathe('farol', [(.001, -.02), (.17, -.02), (.19, .03), (.165, .055)], a + [s*.60, -2.15, .90], '#D8D4DE', rotx(math.pi/2), metal=.6, rough=.25); lathe('luz', [(.16, .0), (.13, .045), (.001, .065)], a + [s*.60, -2.16, .90], '#FFE9A8', rotx(math.pi/2), emit=.45, rough=.15)
        b('seta', (.17, .05, .09), (s*.62, -2.16, 1.17), '#FF8A2A', .02, emit=.25)
        for y in (-1.38, 1.36): lathe('vao', [(.44, 0), (.001, .012)], a + [s*.93, y, .42], '#19161F', roty(s*math.pi/2)); t0 = TAG[0]; TAG[0] = f'{t0}/{s*.86}/{y}/.36'; wheel(a + [s*.86, y, .36], .36, .24, s, '#E6E2EA'); TAG[0] = t0
        rod('braco', [(s*.86, -1.86, 1.36), (s*1.06, -1.98, 1.42)], .018, K, at=a); b('espelho', (.14, .05, .24), (s*1.09, -2.0, 1.48), K, .03)
    b('tras', (1.6, .06, .5), (0, 2.02, 1.62), '#3A3546'); b('cabine', (1.7, .06, .62), (0, -.75, 1.45), '#5A4A56', .02)
    b('grade', (.78, .05, .20), (0, -2.15, .90), K, .02); [b('friso', (.74, .03, .02), (0, -2.18, .84 + i*.04), G, .008, metal=.5) for i in range(4)]
    b('para', (1.94, .16, .20), (0, -2.24, .50), '#C9C5D2', .06, metal=.35, rough=.35); b('placa', (.52, .03, .17), (0, -2.335, .52), '#FBFAF6', .012)
    b('painel', (1.6, .30, .08), (0, -1.82, 1.30), '#2E2836', .03); rod('volante', [(.42 + .19*math.cos(t), -1.52 + .05*math.sin(t), 1.40 + .15*math.sin(t)) for t in np.linspace(0, 6.283, 28)], .018, K, 8, at=a)
    rod('limpa', [(-.62, -2.06, 1.32), (-.02, -2.03, 1.35)], .012, K, 6, at=a); rod('limpa', [(.12, -2.06, 1.32), (.70, -2.03, 1.35)], .012, K, 6, at=a)
    b('porta', (.03, 1.02, 1.42), (-.93, -.32, 1.28), '#1B1722', .012, rough=.9); b('portac', (.05, 1.16, 1.40), (-.985, .86, 1.24), Y, .024); b('faixa', (.02, 1.14, .13), (-1.012, .86, 1.06), K, .009); b('faixa', (.02, 1.14, .13), (-1.012, .86, .80), K, .009); b('janela', (.02, .9, .46), (-1.012, .86, 1.62), '#6E86A8', .009, rough=.15)
    b('degrau', (.36, .9, .06), (-1.02, -.34, .43), G, .02, metal=.4)
    for s in (-1, 1): rod('grelha', [(s*.72, -1.5, 2.34), (s*.72, 1.9, 2.34)], .02, G, 8, at=a, metal=.5); [rod('pe', [(s*.72, y, 2.18), (s*.72, y, 2.34)], .016, G, 6, at=a) for y in (-1.5, -.4, .7, 1.9)]
    rod('grelha', [(-.72, -1.5, 2.34), (.72, -1.5, 2.34)], .02, G, 8, at=a, metal=.5)
    r = np.random.default_rng(4)      # the load: a mattress, sacks, a jerrycan, yams, a basin
    t0 = TAG[0]; TAG[0] = 'mat' if t0 == 'danfo' else t0; mattress(a + [.02, .75, 2.46]); TAG[0] = t0
    for i, (x, y, z, s, c) in enumerate(((-.40, -.75, 2.46, .34, '#E8D9B4'), (.22, -.90, 2.44, .30, '#D9C08E'), (.05, .55, 2.80, .36, '#4FA0D8'))): v = blob(70 + i, a + [x, y, z], s, 3, .10, (1.15, .85, .85)); out('saco', v[0], norms(*v), v[1], c, rough=.9)
    b('galao', (.24, .34, .42), (.56, -.85, 2.42), '#F07A1E', .06); lathe('bacia', [(.001, -.02), (.26, 0), (.40, .20), (.42, .20)], a + [-.15, 1.35, 2.60], '#3FB6A8', rough=.35); [rod('inhame', [(-.55 + i*.13, 1.0 + .1*i, 2.62), (-.42 + i*.13, 1.62 + .1*i, 2.74)], .075, '#8E5E40', 12, at=a, taper=.7, rough=.95) for i in range(4)]
    rod('corda', [(-.72, -.75, 2.36), (-.40, -.78, 2.78), (.2, -.9, 2.74), (.72, -.85, 2.36)], .016, '#F4E6C0', 6, at=a)

def car(at, c='#23B3C9', d='#14809A'):
    a = np.array(at, float); b = lambda n, s, p, c, r=.03, **k: box(n, s, p, c, r, at=a, **k)
    def nose(V): y = V[:, 1]; V[:, 2] -= np.clip((-y - 1.0)/1.2, 0, 1)**1.5*.13*(V[:, 2] > .7); V[:, 0] *= 1 - .09*np.clip((np.abs(y) - 1.3)/.9, 0, 1)**2; return V
    b('carro', (1.74, 4.3, .56), (0, 0, .67), c, .17, df=nose); b('saia', (1.66, 4.1, .2), (0, 0, .36), '#3A3546', .05, rough=.8)
    b('teto', (1.30, 1.55, .09), (0, .42, 1.50), c, .044); b('dentro', (1.4, 2.0, .06), (0, .35, .95), '#2A2532', .02)
    for s in (-1, 1):
        rod('coluna', [(s*.77, -.95, .92), (s*.62, -.32, 1.49)], .042, c, at=a); rod('coluna', [(s*.80, .42, .92), (s*.64, .42, 1.48)], .045, c, at=a); rod('coluna', [(s*.77, 1.75, .93), (s*.62, 1.15, 1.48)], .06, c, at=a)
        b('farol', (.40, .10, .17), (s*.55, -2.08, .72), '#FFEDB8', .04, emit=.5); b('friso', (.02, 3.3, .04), (s*.872, 0, .62), d, .009)
        for y in (-1.30, 1.32): lathe('vao', [(.40, 0), (.001, .012)], a + [s*.866, y, .36], '#19161F', roty(s*math.pi/2)); t0 = TAG[0]; TAG[0] = f'{t0}/{s*.80}/{y}/.33'; wheel(a + [s*.80, y, .33], .33, .22, s); TAG[0] = t0
        b('espelho', (.20, .12, .13), (s*.98, -.80, 1.02), c, .05)
    b('grade', (.62, .06, .14), (0, -2.10, .70), K, .02); b('para', (1.66, .16, .16), (0, -2.10, .44), d, .06); b('placa', (.46, .03, .14), (0, -2.19, .46), '#FBFAF6', .012); b('tras', (1.15, .04, .42), (0, 1.32, 1.20), '#4A5672'); rod('volante', [(.36 + .17*math.cos(t), -.42, 1.00 + .10*math.sin(t)) for t in np.linspace(0, 6.283, 28)], .016, K, 8, at=a); b('banco', (.5, .14, .5), (.36, .55, 1.18), '#7A4A5E', .05); b('banco', (.5, .14, .5), (-.36, .55, 1.18), '#7A4A5E', .05)

def place():
    r = np.random.default_rng(9); flat = lambda n, x0, x1, y0, y1, z, c, **k: out(n, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], c, **dict(dict(rough=.9), **k))
    flat('chao', -400, 400, -40, 900, -.03, '#B98A52'); flat('asfalto', -2.9, 5.7, -40, 600, 0, '#5C5270'); flat('acost', -2.9, -2.5, -40, 600, .002, '#6A5F7C'); flat('linha', -2.42, -2.26, -40, 600, .006, '#F7F2E8'); flat('linha', 5.05, 5.21, -40, 600, .006, '#FFC94A')
    for i in range(40): flat('linha', 1.36, 1.52, -9 + i*5.2, -9 + i*5.2 + 2.5, .006, '#F7F2E8')
    prof = [(-.30, 0), (-.30, .10), (-.13, .34), (-.09, .86), (.09, .86), (.13, .34), (.30, .10), (.30, 0)]       # concrete divider, painted black and white
    for i in range(46):
        y0 = -10 + i*2.0; y1 = y0 + 1.97; V, F = [], []
        for (x0, z0), (x1, z1) in zip(prof[:-1], prof[1:]): k = len(V); V += [(5.75 + x0, y0, z0), (5.75 + x1, y0, z1), (5.75 + x1, y1, z1), (5.75 + x0, y1, z0)]; F += [(k, k + 2, k + 1), (k, k + 3, k + 2)]
        k = len(V); V += [(5.75 + x, y0, z) for x, z in prof]; F += [(k, k + j, k + j + 1) for j in range(1, 7)]; V, F = np.array(V), np.array(F); c = V.mean(0); N = norms(V, F)
        if (N*(V - c)).sum() < 0: F = F[:, ::-1]; N = -N
        out('muro', V, N, F, ('#F2EADC', '#4A4356')[i % 2], rough=.85)
    for i in range(15): palm((7.3 + r.uniform(-.2, .4), 3 + i*7.5, 0), r.uniform(.95, 1.25), 30 + i)
    for i in range(34): x = r.uniform(10, 34); tree((x, r.uniform(16, 95), 0), r.uniform(1.0, 1.7), 100 + i)
    for i in range(22): tree((-r.uniform(9, 30), r.uniform(22, 95), 0), r.uniform(1.0, 1.6), 200 + i)
    W_, T_ = ('#F2C9A0', '#F0A07A', '#E9DCC0', '#B9D3C4', '#F4D88A', '#E8B0A8'), ('#B2453A', '#8E5A4A', '#A85A34', '#6E7A8C')
    for i in range(30):      # low houses with zinc roofs, then taller blocks far off
        L = i % 2; x = -r.uniform(6.8, 9.5) if L else r.uniform(9.5, 14); y = 6 + i*3.1; w, d, h = r.uniform(3, 4.5), r.uniform(3, 4.6), r.uniform(2.6, 5.6); box('casa', (w, d, h), (x - (w/2 if L else -w/2), y, h/2), W_[i % 6], .04, rough=.9); zx = x - (w/2 if L else -w/2)
        box('telha', (w + .7, d + .7, .12), (zx, y, h + .25), T_[i % 4], .03, roty(.10*(1 if L else -1)), rough=.7)
        for a in range(2):
            for q in range(max(1, int(h//2.4))): box('vaoj', (.06, .8, .9), (x + (.02 if L else -.02), y - d/4 + a*d/2, 1.5 + q*2.3), '#3E4A66', .01, rough=.3); box('vaoj', (.8, .06, .9), (zx - w/4 + a*w/2, y - d/2 - .02, 1.5 + q*2.3), '#3E4A66', .01, rough=.3)
    for i in range(26): x = r.uniform(-70, 75); h = r.uniform(12, 34); y = r.uniform(120, 190); w = r.uniform(7, 13); box('predio', (w, w, h), (x, y, h/2), ('#A9B4DC', '#C2B6DA', '#9AA6D4', '#D4BFD2')[i % 4], .1, rough=.9); [box('fita', (w + .1, w + .1, .8), (x, y, z), '#7F8CC4', .05) for z in np.arange(2.5, h - 1, 2.6)]
    # a pothole with water in it, and the two cones somebody put round it
    n = 40; an = np.linspace(0, 2*np.pi, n, endpoint=False); w = 1 + .10*np.sin(3*an + 1) + .07*np.sin(5*an) + .05*np.sin(11*an + 2); ring = lambda k, z, cx=-1.50, cy=-4.72: np.c_[cx + np.cos(an)*w*.62*k, cy + np.sin(an)*w*.36*k, 0*an + z]
    for nm, k, z, c, ro in (('buraco', 1.16, .008, '#7E7290', .95), ('buraco2', 1.0, .012, '#2E2838', .95), ('agua', .84, .016, '#8E7A66', .06)): V = np.r_[ring(k, z), [[-1.50, -4.72, z]]]; out(nm, V, [(0, 0, 1)]*(n + 1), [(i, (i + 1) % n, n) for i in range(n)], c, rough=ro)
    for i in range(18): t = r.uniform(0, 6.28); v = blob(500 + i, (-1.50 + math.cos(t)*r.uniform(.72, 1.0), -4.72 + math.sin(t)*r.uniform(.42, .62), .015), r.uniform(.015, .04), 1, .2); out('pedrinha', v[0], norms(*v), v[1], '#6C6080', rough=.95)
    for x, y, t in ((-.50, -4.30, 0), (2.35, -2.2, .10)):
        R = rotx(t); p = np.array([x, y, .0]); box('cone', (.44, .44, .05), p + [0, 0, .03], '#E8541C', .02); f = lambda z: .155 - .125*z/.62
        for z0, z1, c in ((0, .16, '#FF6A1E'), (.16, .28, '#FBF6EE'), (.28, .42, '#FF6A1E'), (.42, .50, '#FBF6EE'), (.50, .62, '#FF6A1E')): lathe('cone', [(f(z0), .05 + z0), (f(z1), .05 + z1)] + ([(.001, .05 + z1)] if z1 > .6 else []), p, c, R, rough=.5)
    # a roadside umbrella and table on the left
    lathe('mesa', [(.001, .78), (.75, .78), (.75, .72)], (-4.3, 4.3, 0), '#C98A4E', rough=.8); rod('haste', [(-4.3, 4.3, 0), (-4.3, 4.3, 2.35)], .035, '#E9E4EE', 8); [lathe('guarda', [(.001, 2.55), (1.45, 2.0)], (-4.3, 4.3, 0), '#E23B4E', rough=.7)]; [lathe('guarda2', [(.55, 2.352), (.95, 2.20)], (-4.3, 4.3, .004), '#FFF4E4', rough=.7)]
    for i in range(16): v = blob(300 + i, (-4.3 + r.uniform(-.5, .5), 4.2 + r.uniform(-.45, .45), .88 + .08*(i % 2)), .11, 2, .05); out('fruta', v[0], norms(*v), v[1], ('#FF8A1E', '#FFC21A', '#E23B2E', '#7DBB3A')[i % 4], rough=.4)
def merged(build):
    P.clear(); TAG[0] = 'set'; SKIP.clear(); build(); M = {}
    for n, V, N, F, c, k, t in P: M.setdefault((t, c, tuple(sorted(k.items()))), []).append((V, N, F, n))
    R = []
    for (t, c, k), L in M.items(): o = np.cumsum([0] + [len(v[0]) for v in L]); R.append((L[0][3], np.concatenate([v[0] for v in L]), np.concatenate([v[1] for v in L]), np.concatenate([v[2] + o[i] for i, v in enumerate(L)]), c, dict(k), t))
    return R
