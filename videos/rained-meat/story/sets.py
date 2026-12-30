"""The places: the Kentucky farm yard, the scientist's room, and the sky above it all."""
import numpy as np, math
from pecas_lagos import *
import pecas_lagos as PL
def tag(t): PL.TAG[0] = t
flat = lambda n, x0, x1, y0, y1, z, c, **k: out(n, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], c, **dict(dict(rough=.95), **k))
def ball(n, seed, p, s, c, a=.16, q=(1, 1, .85), d=2, **k): z = blob(seed, p, s, d, a, q); out(n, z[0], norms(*z), z[1], c, **dict(dict(rough=.9), **k))
def disc(n, p, rx, ry, c, k=28, seed=0, **kw): r = np.random.default_rng(seed); a = np.linspace(0, 2*np.pi, k + 1)[:-1]; m = 1 + .07*np.sin(a*3 + seed) + r.normal(0, .025, k); V = np.r_[[p], np.c_[p[0] + rx*m*np.cos(a), p[1] + ry*m*np.sin(a), np.full(k, p[2])]]; out(n, V, [(0, 0, 1)]*(k + 1), [(0, i + 1, (i + 1) % k + 1) for i in range(k)], c, **dict(dict(rough=.95), **kw))
def tuft(x, y, s, r, c):
    for k in range(5): a = r.uniform(0, 6.28); rod('capim', [(x, y, 0), (x + math.cos(a)*.08*s, y + math.sin(a)*.08*s, .20*s), (x + math.cos(a)*.19*s, y + math.sin(a)*.19*s, .32*s)], .018*s, c, 4, taper=.2, rough=.95)
def roof(x, y, z, w, d, h, c, e=.35):
    for s in (1, -1):
        yy = lambda t: y - s*(d/2 + e)*(1 - t); zz = lambda t: z + h*t - .12*(1 - t) - .015; n = np.array([0, -s*h, d/2]); n = n/np.linalg.norm(n); out('forro', np.array([(x - w/2 - e, yy(0), zz(0)), (x + w/2 + e, yy(0), zz(0)), (x + w/2 + e, yy(1), zz(1)), (x - w/2 - e, yy(1), zz(1))]), [n]*4, [(0, 1, 2), (0, 2, 3)], SH(c, .62), rough=1.)     # boards under the tiles, so no light shows through the gaps
        for i in range(7):         # rows of shingles
            a, b = i/7, (i + 1.12)/7; yy = lambda t: y - s*(d/2 + e)*(1 - t); zz = lambda t: z + h*t - .12*(1 - t); V = np.array([(x - w/2 - e, yy(a), zz(a) + .05), (x + w/2 + e, yy(a), zz(a) + .05), (x + w/2 + e, yy(b), zz(b)), (x - w/2 - e, yy(b), zz(b))]); n = np.array([0, -s*h, d/2]); n = n/np.linalg.norm(n); out('telha', V, [n]*4, [(0, 1, 2), (0, 2, 3)], c if i % 2 else SH(c, .88), rough=.85)
def SH(c, k): return '#%02X%02X%02X' % tuple(int(min(255, int(c[i:i + 2], 16)*k)) for i in (1, 3, 5))
def cabin(x, y):
    w, d, h = 5.0, 3.4, 2.5
    box('parede', (w, d, h), (x, y, h/2), '#A8744A', .02, rough=.95)
    for i in range(9): rod('tora', [(x - w/2 - .12, y - d/2, .16 + i*.28), (x + w/2 + .12, y - d/2, .16 + i*.28)], .150, ('#C98F5C', '#BB8050')[i % 2], 10, rough=.95)
    for s in (-1, 1): V = np.array([(x + s*w/2, y - d/2, h), (x + s*w/2, y + d/2, h), (x + s*w/2, y, h + 1.6)]); out('oitao', V, [(s, 0, 0)]*3, [(0, 1, 2)], '#B07A4C', rough=.95)
    roof(x, y, h, w, d, 1.65, '#8A6A5E'); box('porta', (1.0, .10, 1.95), (x - .2, y - d/2 - .14, .98), '#6E4632', .02); [box('janela', (.85, .10, .85), (x + s*1.55, y - d/2 - .14, 1.35), '#FFE2A0', .02, emit=.35) for s in (-1, 1)]; [box('caixilho', a, b, '#F7F0E2', .01) for s in (-1, 1) for a, b in (((1.02, .06, .10), (x + s*1.55, y - d/2 - .20, 1.80)), ((1.02, .06, .10), (x + s*1.55, y - d/2 - .20, .90)), ((.09, .06, .95), (x + s*1.55, y - d/2 - .20, 1.35)), ((.09, .06, .95), (x + s*1.55 - .46, y - d/2 - .20, 1.35)), ((.09, .06, .95), (x + s*1.55 + .46, y - d/2 - .20, 1.35)))]
    box('chamine', (.75, .75, 4.7), (x + w/2 + .35, y + .1, 2.35), '#A89AA0', .05, rough=.95); r = np.random.default_rng(2); [ball('pedra', 500 + i, (x + w/2 + .35 + r.uniform(-.3, .3), y - .26, r.uniform(.2, 4.5)), r.uniform(.12, .20), ('#B8ACB4', '#94868E', '#C6BAC0')[i % 3], .14, (1, .5, .8), 1) for i in range(34)]
def picket(x0, x1, y, h=1.15, c='#FBF6EC', gap=.27):
    for i, x in enumerate(np.arange(x0, x1, gap)): box('ripa', (.17, .05, h - .12), (x, y, (h - .12)/2 + .03), c, .012); p = np.array([(x - .085, y - .026, h - .09), (x + .085, y - .026, h - .09), (x, y - .026, h + .06)]); out('ripa', p, [(0, -1, 0)]*3, [(0, 1, 2)], c); out('ripa', p + [0, .052, 0], [(0, 1, 0)]*3, [(0, 1, 2)], c)
    [box('travessa', (x1 - x0, .06, .11), ((x0 + x1)/2, y + .055, z), SH(c, .92), .015) for z in (.32, .82)]
def pot(x=0, y=0):                 # the soap kettle on its fire
    lathe('tacho', [(.001, .22), (.34, .24), (.55, .40), (.64, .64), (.60, .92), (.66, .98), (.66, 1.04), (.58, 1.04), (.54, .94), (.001, .94)], (x, y, 0), '#3A3A4C', k=44, rough=.55, metal=.3); lathe('sabao', [(.55, .97), (.001, .985)], (x, y, 0), '#FFF3CE', k=36, rough=.5, emit=.12); r = np.random.default_rng(3)
    for i in range(26): a = r.uniform(0, 6.28); d = r.uniform(.05, .50); ball('bolha', 900 + i, (x + math.cos(a)*d, y + math.sin(a)*d, .98), r.uniform(.05, .13), ('#FFFDF2', '#FFF3CE', '#FFFFFF')[i % 3], .05, (1, 1, .75), 2, rough=.4, emit=.12)
    for i in range(3): a = i*2.09 + .5; rod('pe', [(x + math.cos(a)*.42, y + math.sin(a)*.42, .34), (x + math.cos(a)*.56, y + math.sin(a)*.56, 0)], .055, '#2E2E3C', 8)
    for i in range(6): a = i*1.05; rod('lenha', [(x + math.cos(a)*.78, y + math.sin(a)*.78, .06), (x - math.cos(a)*.05, y - math.sin(a)*.05, .16)], .075, ('#8A5A3A', '#744A30')[i % 2], 8, rough=.95)
    for i in range(12): a = i*2.4; d = .12 + .034*i; ball('chama', 60 + i, (x + math.cos(a)*d, y + math.sin(a)*d, .15 + .02*(i % 3)), .15 - .004*i, ('#FF5A14', '#FF9A1E', '#FFC83A')[i % 3], .2, (.8, .8, 1.7), 1, emit=.75)
    for i in range(13): a = i*2*math.pi/13; ball('pedraf', 700 + i, (x + math.cos(a)*1.0, y + math.sin(a)*.95, .05), .15, ('#A89AA4', '#8E808C')[i % 2], .2, d=1)
def washtub(x, y): lathe('bacia', [(.40, 0), (.52, .42), (.56, .42), (.56, .47), (.50, .47), (.385, .05), (.001, .05)], (x, y, 0), '#B4C4D2', k=40, rough=.35, metal=.35); rod('aro', [(x + .475*math.cos(a), y + .475*math.sin(a), .22) for a in np.linspace(0, 2*math.pi, 40)], .014, '#7E90A6', 6)
def ground(seed=5, near=10.5):
    n, m = 90, 80; X, Y = np.meshgrid(np.linspace(-90, 90, n), np.linspace(-16, 150, m), indexing='ij'); k = np.clip((Y - near)/12, 0, 1); Z = k*(1.4*np.sin(X*.07 + 1) + 1.0*np.sin(Y*.07 + X*.05)) + np.clip(Y - near - 6, 0, 999)*.055; V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; F_ = grid(n, m); N_ = norms(V, F_); (F_, N_) = (F_[:, ::-1], -N_) if N_[:, 2].mean() < 0 else (F_, N_); out('chao', V, N_, F_, '#8CC04E', rough=.95); r = np.random.default_rng(seed)
    for i in range(14): ball('morro', seed*90 + i, (-130 + i*20 + r.uniform(-6, 6), 125 + r.uniform(-10, 50), 1), r.uniform(24, 38), ('#5FA05A', '#78B45C', '#4F9068')[i % 3], .05, (1.35, .8, r.uniform(.42, .62)), 3)
    for i in range(12): x = -30 + i*5.4 + r.uniform(-1, 1); y = 19 + r.uniform(0, 12); (tree((x, y, .2 + max(0, y - near - 6)*.055), r.uniform(1.1, 1.7), 40 + i) if abs(x + 2.6) > 4 or y > 24 else None)
def yard(p=True, t=True, tufts=150):
    ground(); disc('terra', (0, .1, .012), 1.9, 1.55, '#C99A62', seed=2); disc('caminho', (-2.2, 4.6, .010), .75, 3.2, '#D2A66E', seed=4); cabin(-2.7, 9.6); picket(-9.5, -3.0, 3.6); picket(-1.4, 9.5, 3.6); tree((4.6, 8.6, 0), 1.35, 7); tree((-8.2, 7.4, 0), 1.2, 9); r = np.random.default_rng(6)
    if p: pot()
    if t: washtub(1.75, .75)
    for i in range(tufts):
        x, y = r.uniform(-8, 8), r.uniform(-4.5, 3.4)
        if (x/2.1)**2 + ((y - .1)/1.7)**2 > 1.1: tuft(x, y, r.uniform(.5, 1.0), r, ('#A8D45E', '#6EA83E', '#C2DE72')[i % 3])
    for i in range(46):
        x, y = r.uniform(-7, 7), r.uniform(-3.5, 3.4)
        if (x/2.1)**2 + ((y - .1)/1.7)**2 > 1.2: rod('talo', [(x, y, 0), (x, y, .17)], .008, '#5E9A3E', 5); ball('flor', 1200 + i, (x, y, .19), .048, ('#FFFFFF', '#FFD84A', '#FF9EB8')[i % 3], .1, (1, 1, .5), 1)
def A(): yard(tufts=60)
def B(): yard()
C = B
def K(): yard(t=False)
def N(): yard()
def M(): yard(p=False, t=False)
I = M
def G():                           # the study: shelves, a window on the sky, a desk with the microscope
    W, z1 = '#5E9A94', 7.0; box('assoalho', (9, 7, .1), (0, 1, -.05), '#9A6440', .01); [box('tabua', (.02, 7, .012), (-4 + i*.5, 1, .003), '#7A4A30', .002) for i in range(17)]; y = 2.6
    box('parede', (3.6, .2, z1), (-2.95, y, z1/2), W, .01); box('parede', (3.4, .2, z1), (3.25, y, z1/2), W, .01); box('parede', (3.0, .2, 1.45), (.2, y, .725), W, .01); box('parede', (3.0, .2, 3.2), (.2, y, 5.4), W, .01); box('rodape', (9, .3, .5), (0, y - .02, .25), '#7A4A34', .02)
    for a, b in (((2.9, .18, .13), (.2, y - .08, 1.42)), ((2.9, .18, .13), (.2, y - .08, 3.82)), ((.13, .18, 2.5), (-1.17, y - .08, 2.62)), ((.13, .18, 2.5), (1.57, y - .08, 2.62)), ((2.8, .10, .07), (.2, y - .05, 2.70)), ((.07, .10, 2.4), (.2, y - .05, 2.62))): box('caixilho', a, b, '#FBF2E0', .02)
    for s, x in ((-1, -1.52), (1, 1.92)): [rod('cortina', [(x + s*(j*.13 - .2), y - .26, 4.1), (x + s*(j*.13 - .16), y - .30, 2.6), (x + s*(j*.15 - .1), y - .24, 1.1)], .10, ('#C8424A', '#B0323E')[j % 2], 10, rough=.95) for j in range(5)]
    rod('varao', [(-2.4, y - .3, 4.12), (2.8, y - .3, 4.12)], .045, '#D9A83E', 10, metal=.4, rough=.4)
    r = np.random.default_rng(9)
    for s in (0, 1, 2):            # bookshelf on the left wall
        z = 1.55 + s*.85; box('prateleira', (1.35, .42, .07), (-2.65, y - .30, z), '#7A4A34', .015); x = -3.25
        while x < -2.12: w = r.uniform(.08, .15); h = r.uniform(.42, .66); box('livro', (w, .30, h), (x + w/2, y - .28, z + .035 + h/2), ('#D8473A', '#F0B232', '#2F86C8', '#7E5AB4', '#F4EADA', '#2FA36A')[int(r.integers(6))], .012); x += w + .008
    box('mesa', (3.9, 1.35, .12), (0, -.35, 1.02), '#B87444', .04, rough=.6); [box('perna', (.16, .16, .98), (s*1.75, -.35 + t*.5, .49), '#8E5432', .02) for s in (-1, 1) for t in (-1, 1)]; box('frente', (3.6, .05, .95), (0, -.92, .48), '#9C5E36', .01); box('gaveta', (3.3, .06, .34), (0, -.98, .78), '#B87444', .02); [ball('puxador', 40 + i, (x, -1.04, .80), .045, '#F2C24E', .02, metal=.5) for i, x in enumerate((-.95, .95))]
    x, y, z = .72, -.55, 1.08; lathe('base', [(.001, 0), (.27, 0), (.27, .05), (.20, .09), (.001, .09)], (x, y, z), '#2E2E3C', k=30, rough=.4); br = dict(metal=.55, rough=.3)       # brass microscope
    rod('arco', [(x + .16, y, z + .05), (x + .27, y, z + .32), (x + .21, y, z + .60), (x + .02, y, z + .70)], .045, '#D9A83E', 12, **br); box('platina', (.36, .30, .035), (x - .02, y, z + .30), '#2E2E3C', .01); box('lamina', (.24, .09, .012), (x - .02, y, z + .325), '#DDF2FA', .004, rough=.1); ball('amostra', 77, (x - .02, y, z + .345), .035, '#E2434C', .1); a = -.32; R = roty(a); lathe('tubo', [(.045, -.34), (.045, -.24), (.085, -.24), (.085, .22), (.070, .22), (.070, .40), (.10, .40), (.10, .46), (.001, .46)], (x - .05, y, z + .72), '#F2C24E', R, k=26, **br); ball('botao', 78, (x + .22, y - .07, z + .50), .055, '#B8862E', .02, metal=.5)
    for x, y, h, r_, c in ((-1.45, -.30, .52, .20, '#D6EEF2'), (-1.02, -.05, .40, .13, '#A8D8C0'), (1.55, -.25, .44, .15, '#F0D08A')): lathe('vidro', [(.001, 0), (r_, 0), (r_, h*.72), (r_*.72, h*.86), (r_*.72, h), (.001, h)], (x, y, 1.08), c, k=30, rough=.12); lathe('rolha', [(r_*.66, h - .03), (r_*.72, h + .10), (.001, h + .10)], (x, y, 1.08), '#B8814E', k=20)
    [box('papel', (.42, .30, .008), (-.35 + i*.07, -.72 - i*.03, 1.086 + i*.008), '#FFF8E8', .003, rotz(.15 - i*.2)) for i in range(3)]
def cloud(x, y, z, s, seed, n=9):
    r = np.random.default_rng(seed)
    for i in range(n): a = r.uniform(0, 6.28); d = r.uniform(0, 1.5)*s; k = r.uniform(.55, 1.0)*s*(1 - .22*d/s); ball('nuvem', seed*30 + i, (x + math.cos(a)*d*1.35, y + math.sin(a)*d*.8, z + r.uniform(-.05, .32)*s), k, '#EDF2FC', .05, (1, 1, .72), 3, rough=1.)
def H():                           # above the clouds
    r = np.random.default_rng(12)
    for i in range(60): y = 2 + (i//6)*5.2 + r.uniform(-1, 1); x = (-2.5 + i % 6)*(3.4 + y*.16) + r.uniform(-1, 1); cloud(x*(.62 if y < 5 else 1), y, -4.6 - r.uniform(0, .5), r.uniform(1.8, 2.6)*(1 + y*.022)*(.62 if y < 5 else 1), 200 + i, 10)
    cloud(-3.4, 9, .4, .75, 90, 8); cloud(3.8, 12, 2.6, .9, 91, 8); cloud(-2.6, 16, 5.6, 1.0, 92, 8)
FALL = 60.
def J():                           # looking straight down on the farm from very high
    r = np.random.default_rng(3); cols = ('#8CC04E', '#A4CE5A', '#78AE48', '#D8C060', '#6EA052', '#BCD468'); flat('chao', -300, 300, -300, 300, -.05, '#86BA4E')
    for i in range(-6, 7):
        for j in range(-8, 9): x, y = i*13.5 + 5, j*11.5 + 4; (flat('campo', x - 6.4, x + 6.4, y - 5.4, y + 5.4, .0, cols[int(r.integers(6))]), [flat('sulco', x - 6.2, x + 6.2, y - 5 + k*1.25, y - 5 + k*1.25 + .28, .02, SH(cols[int(r.integers(6))], .92)) for k in range(8)] if r.random() < .4 else [ball('arv', int(r.integers(1, 9999)), (x + r.uniform(-5, 5), y + r.uniform(-4.5, 4.5), .8), r.uniform(.9, 1.7), ('#4F9048', '#6BAA4C')[k % 2], .12, d=1) for k in range(6)])
    flat('estrada', -9.6, -7.9, -300, 300, .03, '#DDB880'); disc('terra', (0, 0, .04), 5.2, 4.6, '#C99A62', seed=2); cabin(-3.4, 6.4); pot(); washtub(1.9, .7)
    for x, y, z, s, k in ((-6.2, 9.5, 30, 2.6, 300), (7.4, -10.5, 26, 3.0, 301), (6.8, 13.5, 38, 1.8, 302), (-7.8, -9.5, 34, 2.2, 303)): cloud(x, y, z, s, k, 11)
