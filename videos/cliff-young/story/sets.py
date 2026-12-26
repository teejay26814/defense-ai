"""The places: town start and finish, the country road, the camp, the farm hill and the map."""
import numpy as np, math
from pecas_lagos import *
import pecas_lagos as PL
def tag(t): PL.TAG[0] = t
flat = lambda n, x0, x1, y0, y1, z, c, **k: out(n, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], c, **dict(dict(rough=.95), **k))
def ball(n, seed, p, s, c, a=.16, q=(1, 1, .85), d=2, **k): z = blob(seed, p, s, d, a, q); out(n, z[0], norms(*z), z[1], c, **dict(dict(rough=.9), **k))
def gum(p, s, seed):               # pale forked trunk, grey green clumps
    r = np.random.default_rng(seed); p = np.array(p, float); l = r.uniform(-.4, .4); a = p + np.array([l*.5, 0, 2.0])*s; rod('tronco', [p, p + np.array([l*.2, .05, 1.0])*s, a], .15*s, '#EADCCB', 12, taper=.75, rough=.8)
    for i in range(4):
        g = i*1.57 + r.uniform(-.4, .4); e = a + np.array([math.cos(g)*1.1, math.sin(g)*.9, r.uniform(1.0, 2.1)])*s; rod('galho', [a, (a + e)/2 + [0, 0, .15*s], e], .085*s, '#E2CDB8', 8, taper=.5, rough=.8)
        for j in range(4): ball('folha', seed*40 + i*5 + j, e + r.normal(0, .42, 3)*s*[1, 1, .45], r.uniform(.45, .78)*s, ('#7E9A62', '#93AE74', '#6A8656')[(i + j) % 3], .2, (1.15, 1.1, .62))
def hills(seed, y=150, cols=('#B8A45E', '#A89A62', '#8E9A6E')):
    r = np.random.default_rng(seed)
    for i in range(16): ball('morro', seed*90 + i, (-150 + i*20 + r.uniform(-6, 6), y + r.uniform(-10, 70), -6), r.uniform(26, 44), cols[i % 3], .05, (1.35, .8, r.uniform(.42, .62)), 3)
def tuft(x, y, s, r, c):
    for k in range(5): a = r.uniform(0, 6.28); rod('capim', [(x, y, 0), (x + math.cos(a)*.10*s, y + math.sin(a)*.10*s, .28*s), (x + math.cos(a)*.24*s, y + math.sin(a)*.24*s, .44*s)], .018*s, c, 4, taper=.2, rough=.95)
def country(seed=1, roo=False, grass='#D8B25A', near=-9):
    r = np.random.default_rng(seed); flat('chao', -500, 500, -60, 900, -.03, grass); flat('acost', -4.7, 4.7, -60, 700, -.015, '#C87A4A'); flat('asfalto', -3.5, 3.5, -60, 700, 0, '#6E6680')
    for s in (-1, 1): flat('linha', s*3.2 - .06, s*3.2 + .06, -60, 700, .006, '#F7F2E8')
    for i in range(70): flat('linha', -.07, .07, -40 + i*6., -40 + i*6. + 2.8, .006, '#F7F2E8')
    for s in (-1, 1):
        for i in range(34): rod('poste', [(s*6.4, -12 + i*3.2, 0), (s*6.4, -12 + i*3.2, 1.05)], .055, '#A88A72', 7, rough=.95)
        for z in (.45, .85): rod('arame', [(s*6.4, -12 + i*3.2, z) for i in range(34)], .010, '#8E8494', 5)
    for i in range(26): s = 1 if i % 2 else -1; gum((s*(8.5 + r.uniform(0, 9)), near + i*4.4 + r.uniform(-1, 1), 0), r.uniform(1.0, 1.7), seed*30 + i)
    for i in range(150): s = r.choice((-1, 1)); tuft(s*r.uniform(4.6, 12), r.uniform(-8, 34), r.uniform(.6, 1.2), r, ('#E8C878', '#C89A46', '#B8A45E')[i % 3])
    for i in range(60): ball('pedra', 3000 + i + seed*99, (r.choice((-1, 1))*r.uniform(3.6, 5.2), r.uniform(-8, 20), .0), r.uniform(.03, .10), '#A8603A', .2, d=1)
    for i in range(16): rod('fio', [(-7.6, -14 + i*14, 0), (-7.6, -14 + i*14, 6.4)], .10, '#8E6A54', 8, rough=.95); box('cruz', (1.6, .10, .12), (-7.6, -14 + i*14, 6.0), '#8E6A54', .02)
    hills(seed); 
    if roo: rod('placa', [(4.9, 3.0, 0), (4.9, 3.0, 2.0)], .045, '#D8D4DE', 8, metal=.4); box('losango', (1.0, .05, 1.0), (4.9, 2.95, 2.35), '#FFC21A', .06, roty(math.pi/4))
def shops(seed, y=9):
    r = np.random.default_rng(seed); W_ = ('#F2C9A0', '#E88E6A', '#B9D3C4', '#F4D88A', '#D9B8D0', '#A9C8E0')
    for s in (-1, 1):
        for i in range(8):
            w, h = 4.6, r.uniform(3.6, 5.4); x = s*(7.8 + w/2); yy = -2 + i*4.9; box('loja', (w, 4.6, h), (x, yy, h/2), W_[(i + (s > 0)*3) % 6], .05); box('friso', (w + .3, 4.8, .22), (x, yy, h), '#FBF4E6', .04); xf = s*7.8; box('toldo', (1.5, 4.0, .10), (xf - s*.7, yy, 2.65), ('#E23B4E', '#2FA36A', '#2F86E0', '#F29A1F')[(i + (s > 0)) % 4], .03, roty(s*.22)); box('vitrine', (.06, 3.4, 1.7), (xf - s*.02, yy, 1.35), '#5A7A9A', .02, rough=.2)
    for i in range(8): gum(((-1 if i % 2 else 1)*(6.3), 1 + i*6.0, 0), r.uniform(.95, 1.25), seed*50 + i)
def street(seed, word, cor):
    flat('chao', -500, 500, -60, 900, -.03, '#CBB894'); flat('calcada', -7.8, 7.8, -60, 200, -.01, '#E2D6C4'); flat('asfalto', -4.6, 4.6, -60, 300, 0, '#6E6680'); [flat('linha', s*4.3 - .06, s*4.3 + .06, -60, 300, .006, '#F7F2E8') for s in (-1, 1)]; shops(seed); hills(seed + 3)
    for i in range(24):
        for j in range(2): flat('linha', -4.3 + i*.3583, -4.3 + (i + 1)*.3583, -.55 + j*.3, -.25 + j*.3, .008, ('#FFFFFF', '#2B2734')[(i + j) % 2])
    for s in (-1, 1): rod('poste', [(s*4.75, 1.0, 0), (s*4.75, 1.0, 4.6)], .10, '#F6F1E6', 12); lathe('basep', [(.38, 0), (.38, .22), (.12, .30), (.001, .30)], (s*4.75, 1.0, 0), cor, k=20)
    box('faixa', (9.6, .12, 1.05), (0, 1.0, 4.05), cor, .05, emit=.12); box('faixa2', (9.6, .10, .34), (0, 1.0, 3.30), '#FFF6E4', .03, emit=.25)
    for s in (-1, 1):              # crowd barriers
        for i in range(9): y = -7.6 + i*1.9; [rod('grade', [(s*5.0, y - .85, z), (s*5.0, y + .85, z)], .028, '#C9C5D2', 8, metal=.5) for z in (.25, 1.02)]; [rod('grade', [(s*5.0, y - .85 + k*.34, .25), (s*5.0, y - .85 + k*.34, 1.02)], .016, '#C9C5D2', 6, metal=.5) for k in range(6)]
    for i in range(26): t = i/25; [box('band', (.02, .26, .30), (x, -8 + t*22, 4.5 - .5*abs(math.sin(t*12.5))), ('#E23B4E', '#FFC21A', '#2F86E0', '#2FA36A')[i % 4], .004) for x in (-5.6, 5.6)]
def A(): street(4, 'START', '#2F62C4')
B = A
def C(): A(); tag('boots'); [(lathe('bota', [(.115, 0), (.115, .42), (.10, .42), (.10, .30), (.001, .30)], (x, .05, .04), '#6E4A2E', k=22, rough=.7), box('botap', (.21, .36, .15), (x, -.05, .085), '#6E4A2E', .06, rough=.7), box('sola', (.23, .39, .05), (x, -.05, .03), '#2B2130', .02)) for x in (1.62, 1.92)]; tag('set')
def F(): street(9, 'FINISH', '#D8303E')
def G(): F(); [rod('cad', [(.55 + a, -1.1 + b, 0), (.55 + a, -1.1 + b, h)], .022, '#C9C5D2', 8, metal=.5) for a, b, h in ((-.3, -.25, .48), (.3, -.25, .48), (-.3, .28, 1.05), (.3, .28, 1.05))]; box('assento', (.66, .60, .05), (.55, -1.1, .50), '#2F86E0', .02); box('encosto', (.66, .05, .40), (.55, -.82, .88), '#2F86E0', .02)
def Pz(): F(); box('banco', (4.2, .45, .10), (.35, .55, .46), '#C98A4E', .03); [box('pe', (.10, .40, .42), (.35 + x, .55, .21), '#8E5A3A', .02) for x in (-1.8, 0, 1.8)]
P = Pz
def ridge(p, c, a=0, L=2.3):
    Rz = rotz(a); w, h = 1.05, 1.35; V = np.array([(-w, -L/2, 0), (0, -L/2, h), (w, -L/2, 0), (-w, L/2, 0), (0, L/2, h), (w, L/2, 0)], float)@Rz.T + p; q = [(0, 1, 4, 3), (1, 2, 5, 4)]
    for f in q: T = V[list(f)]; n = np.cross(T[1] - T[0], T[2] - T[0]); n /= np.linalg.norm(n); n = n if n[2] > 0 else -n; out('tenda', T, [n]*4, [(0, 1, 2), (0, 2, 3)], c, rough=.85)
    for i in (0, 3): T = V[i:i + 3]; n = Rz@np.array([0, -1 if i == 0 else 1, 0.]); out('fundo', T, [n]*3, [(0, 1, 2)], '#4A3444' if i == 0 else c, rough=.9)
def camp():
    country(6, near=2); 
    for x, y, c, a in ((-5.4, 3.4, '#F07A1E', .5), (-2.0, 5.2, '#2FA36A', .1), (2.2, 5.0, '#2F86E0', -.2), (5.4, 3.2, '#E23B4E', -.6)): ridge(np.array([x, y, 0.]), c, a)
def N(): camp()
def W(): camp(); box('caixote', (.62, .50, .52), (-1.20, -1.05, .26), '#B8814E', .02); [box('ripac', (.64, .02, .10), (-1.20, -1.31, .10 + i*.16), '#8E5E36', .01) for i in range(3)]
def S():
    r = np.random.default_rng(5); n = 60; X, Y = np.meshgrid(np.linspace(-60, 60, 90), np.linspace(-14, 80, 70), indexing='ij'); Z = .30*np.sin(X*.16 + 1) + .22*np.sin(Y*.3 + X*.1) + np.clip(Y - 6, 0, 99)*.10; Z = np.where(np.abs(Y) < 2.5, Z*.0 + (Z - .0)*np.clip((np.abs(Y) - 1)/1.5, 0, 1), Z); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; F_ = grid(90, 70); N_ = norms(V, F_); (F_, N_) = (F_[:, ::-1], -N_) if N_[:, 2].mean() < 0 else (F_, N_); out('chao', V, N_, F_, '#8EAE52', rough=.95)
    hills(8, 95, ('#7E9A5A', '#93A866', '#6E8E62')); [rod('poste', [(-30 + i*2.4, 5.0, -.1), (-30 + i*2.4, 5.0, 1.35)], .07, '#8E7464', 7, rough=.95) for i in range(26)]; [rod('arame', [(-30, 5.0, z), (30, 5.0, z)], .012, '#6E6474', 5) for z in (.5, .85, 1.15)]
    for i in range(9): gum((-24 + i*6 + r.uniform(-1, 1), 10 + r.uniform(0, 7), .5), r.uniform(1.0, 1.6), 700 + i)
    x, y = 3.4, 11.5; box('casa', (5.2, 3.6, 2.5), (x, y, 1.7), '#D9C7A8', .03, rough=.95); [out('telha', *(lambda T: (T, [np.array([0, s*-.5, .86])]*4, [(0, 1, 2), (0, 2, 3)]))(np.array([(x - 3.1, y - s*2.3, 2.8), (x + 3.1, y - s*2.3, 2.8), (x + 3.1, y, 4.2), (x - 3.1, y, 4.2)], float)), '#A8553A', rough=.8) for s in (1, -1)]; box('portinha', (.9, .06, 1.7), (x, y - 1.83, 1.3), '#6E4A3A', .01); [box('janela', (.8, .06, .8), (x + s*1.6, y - 1.83, 1.8), '#FFD98A', .01, emit=.5) for s in (-1, 1)]; box('chamine', (.5, .5, 1.6), (x + 1.7, y + .3, 4.2), '#9A6A56', .03)
    for i in range(170): tuft(r.uniform(-16, 16), r.uniform(-3.5, 4.6), r.uniform(.6, 1.1), r, ('#A8C462', '#6E9442', '#C2C46E')[i % 3])
def R(): country(2)
def U(): country(3); ridge(np.array([-5.6, -1.5, 0.]), '#F07A1E', .5); tag('van'); van(); tag('set')
def V(): country(4, True)
def Z(): country(7)
def van():
    b = lambda n, s, p, c, r=.03, **k: box(n, s, p, c, r, **k); b('van', (1.8, 4.2, 1.35), (0, 0, 1.15), '#F6F1E6', .18); b('faixav', (1.82, 4.0, .22), (0, 0, .95), '#F07A1E', .05); b('para', (1.55, .06, .55), (0, -2.09, 1.40), '#4A5A7A', .03, rough=.2); [lathe('luz', [(.17, 0), (.13, .05), (.001, .07)], (s*.62, -2.10, .82), '#FFF2C0', rotx(math.pi/2), emit=1.8) for s in (-1, 1)]; [wheel(np.array([s*.86, y, .34]), .34, .22, s) for s in (-1, 1) for y in (-1.3, 1.3)]
LL = lambda lo, la: ((lo - 146.6)*.70, (la + 36.6)*.88)
def M():
    from shapes import COAST, NSW
    flat('chao', -40, 40, -40, 40, -.42, '#8E5A3E'); box('mesa', (11.2, 12.4, .24), (0, 0, -.30), '#B8794E', .06, rough=.6); box('mar', (10.2, 11.4, .10), (0, 0, -.13), '#5AB0DC', .04, rough=.5); [box('moldura', s, p, '#7E4A2E', .05, rough=.5) for s, p in (((.3, 11.9, .30), (-5.2, 0, -.10)), ((.3, 11.9, .30), (5.2, 0, -.10)), ((10.6, .3, .30), (0, -5.8, -.10)), ((10.6, .3, .30), (0, 5.8, -.10)))]
    import cv2; pts = np.array([LL(*p) for p in COAST]); tri(pts, 0., .16, '#E8C878'); r = np.random.default_rng(1)
    for i in range(26): t = i/25; lo = 146.4 + t*3.3 + r.normal(0, .15); la = -37.3 + t*2.1 + r.normal(0, .12); x, y = LL(lo, la); lathe('monte', [(.17, 0), (.06, .20 + r.uniform(0, .10)), (.001, .26 + r.uniform(0, .12))], (x + .16, y - .12, .15), ('#8E9A5E', '#A8A266', '#B8925E')[i % 3], k=7, rough=.9)
    for i in range(40):
        lo, la = r.uniform(142.4, 149.4), r.uniform(-37.6, -31.6)
        if abs((lo - 145) - (la + 37.8)*1.6) > 1.1: x, y = LL(lo, la); ball('mata', 900 + i, (x, y, .20), r.uniform(.07, .12), ('#7E9A62', '#6A8656')[i % 2], .15, d=1)
def tri(p, z0, z1, c):             # extruded polygon by ear cutting
    n = len(p); a = sum(p[i][0]*p[(i + 1) % n][1] - p[(i + 1) % n][0]*p[i][1] for i in range(n)); p = p if a > 0 else p[::-1]; I = list(range(n)); T = []; cr = lambda a, b, c: (b[0] - a[0])*(c[1] - a[1]) - (b[1] - a[1])*(c[0] - a[0])
    while len(I) > 3:
        for k in range(len(I)):
            i, j, l = I[k - 1], I[k], I[(k + 1) % len(I)]
            if cr(p[i], p[j], p[l]) > 1e-9 and not any(cr(p[i], p[j], p[m]) >= 0 and cr(p[j], p[l], p[m]) >= 0 and cr(p[l], p[i], p[m]) >= 0 for m in I if m not in (i, j, l)): T.append((i, j, l)); I.pop(k); break
        else: break
    T.append(tuple(I)); out('terra', np.c_[p, np.full(n, z1)], [(0, 0, 1)]*n, T, c, rough=.95)
    for i in range(n): a, b = p[i], p[(i + 1) % n]; d = b - a; N_ = np.array([d[1], -d[0], 0])/np.hypot(*d); out('borda', [(*a, z0 - .1), (*b, z0 - .1), (*b, z1), (*a, z1)], [N_]*4, [(0, 1, 2), (0, 2, 3)], '#B8925E', rough=.95)
H, J = S, F
_country = country
def camp():
    PL.SKIP.update(('asfalto', 'linha', 'acost')); country(6, near=6)
    for x, y, c, a in ((-3.5, 4.6, '#F07A1E', .35), (-.6, 5.8, '#2FA36A', .1), (2.6, 4.9, '#2F86E0', -.3)): ridge(np.array([x, y, 0.]), c, a)
    for i in range(7): a = i*.9; ball('pedraf', 60 + i, (2.0 + math.cos(a)*.34, 2.6 + math.sin(a)*.30, .05), .11, '#8A8494', .2, d=1)
    [rod('lenha', [(2.0 + math.cos(a)*.25, 2.6 + math.sin(a)*.25, .03), (2.0 - math.cos(a)*.1, 2.6 - math.sin(a)*.1, .28)], .045, '#6E4632', 7) for a in np.arange(0, 6, 1.25)]; [ball('brasa', 80 + i, (2.0 + .07*math.cos(i*2), 2.6 + .07*math.sin(i*2), .10 + i*.055), .11 - i*.014, ('#FF7A1E', '#FFC23E')[i % 2], .25, (1, 1, 1.5), 1, emit=1.6) for i in range(5)]
