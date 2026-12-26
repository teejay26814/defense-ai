"""The seven places. One function per scene; TAG marks what moves on its own."""
import numpy as np, math
from pecas_lagos import *
import pecas_lagos as PL
ORI = np.zeros(3)
def tag(t): PL.TAG[0] = t
def road(): tag('set'); place()
def bus(): tag('danfo'); danfo(ORI); tag('set')
def blue(): tag('car'); car(ORI); tag('set')
def A(): road(); bus(); blue()
C = A
def H(): road(); bus(); blue()
def B():
    PL.SKIP.update(('cabine', 'volante', 'painel', 'limpa', 'grade', 'danfo', 'saia', 'porta', 'vao', 'teto2')); road(); bus(); tag('danfo'); box('assoalho', (1.80, 4.2, .06), (0, 0, .34), '#6A5A6E', .01, rough=.9); [box('ladoin', (.05, 3.4, .92), (s*.87, .45, .84), '#F2AE1E', .02) for s in (-1, 1)]; [box('friso', (.03, 3.4, .06), (s*.835, .45, 1.22), '#5C2838', .01) for s in (-1, 1)]
    for y in (.66, 1.62): box('banco', (1.62, .13, .66), (0, y, 1.16), '#A83E52', .06); [box('bancot', (.05, .15, .56), (x, y - .01, 1.17), '#7E2A3C', .02) for x in (-.27, .27)]; box('assento', (1.62, .52, .14), (0, y - .28, .80), '#A83E52', .06); box('base', (1.5, .40, .40), (0, y - .24, .54), '#4A3A50', .02)
    box('forro', (1.7, 3.7, .03), (0, .1, 1.955), '#E9C98A', .01, emit=.16); tag('set')
G = B
def I():
    road(); bus(); rod('poste', [(-3.55, 2.5, 0), (-3.55, 2.5, 2.7)], .045, '#D8D4DE', 10, metal=.4); box('placa2', (1.15, .06, .56), (-3.55, 2.46, 2.55), '#2F62C4', .05)
def K(): road()
def yard(seed, left='#F0A07A', y0=7.5):
    r = np.random.default_rng(seed); out('chao', [(-200, -20, 0), (200, -20, 0), (200, 400, 0), (-200, 400, 0)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], '#C08E5C', rough=.95)
    W_, T_ = ('#F2C9A0', '#F0A07A', '#E9DCC0', '#B9D3C4', '#F4D88A'), ('#B2453A', '#8E5A4A', '#A85A34', '#6E7A8C')
    for i in range(9):
        x = -17 + i*4.3; w, d, h = r.uniform(3.4, 4.4), 3.6, r.uniform(2.8, 5.2); y = y0 + r.uniform(0, 2); box('casa', (w, d, h), (x, y + 2, h/2), W_[i % 5], .04, rough=.9); box('telha', (w + .7, d + .8, .12), (x, y + 2, h + .2), T_[i % 4], .03, rotx(.08), rough=.7)
        for s in (-1, 1): box('janela', (.8, .06, .9), (x + s*w/4, y + .17, 1.6), '#3E4A66', .01, rough=.3)
    for i in range(6): palm((-13 + i*5.3, y0 + 7 + r.uniform(-1, 1), 0), r.uniform(1.2, 1.5), 400 + i)
    for i in range(10): tree((-22 + i*4.8, y0 + 13 + r.uniform(-2, 2), 0), r.uniform(1.3, 1.9), 420 + i)
    for i in range(70): v = blob(600 + i, (r.uniform(-5, 5), r.uniform(-2.5, 6), .01), r.uniform(.02, .06), 1, .2); out('pedrinha', v[0], norms(*v), v[1], '#9A6E48', rough=.95)
def L():
    yard(3); c = '#2C7FC0'; r = np.random.default_rng(5)
    box('fundo', (3.3, .08, 2.5), (0, 3.0, 1.25), '#8A5A3A', .02); [box('lado', (.08, 1.7, 2.5), (s*1.62, 2.15, 1.25), c, .02) for s in (-1, 1)]; box('frente', (3.3, .10, 1.02), (0, 1.32, .51), c, .03); [box('ripa', (.05, .02, .9), (-1.4 + i*.4, 1.262, .52), '#225F94', .008) for i in range(8)]
    box('balcao', (3.5, .55, .08), (0, 1.22, 1.06), '#F2B632', .03); box('teto', (3.9, 2.7, .09), (0, 1.95, 2.72), '#B2453A', .03, rotx(.10), rough=.6); box('placa', (3.3, .08, .56), (0, 1.20, 2.40), '#FFF4E0', .03, emit=.42); [box('col', (.10, .10, 1.3), (s*1.6, 1.32, 1.70), '#F2B632', .02) for s in (-1, 1)]
    pal = ('#E23B4E', '#FFC21A', '#2FA36A', '#F07A1E', '#7A4FD0', '#F6F1E6', '#28A6C8')
    for j, z in enumerate((1.35, 1.78)):
        box('prat', (3.1, .34, .04), (0, 2.82, z - .02), '#C98A4E', .01)
        for i in range(17): x = -1.45 + i*.18; k = (i*3 + j*2) % 7; (lathe('lata', [(.07, 0), (.07, .22), (.001, .22)], (x, 2.76, z), pal[k], k=16, rough=.35) if (i//3 + j) % 2 else box('pacote', (.14, .12, .26), (x, 2.76, z + .13), pal[k], .02, rough=.5))
    for i in range(9): rod('fio', [(-1.35 + i*.13, 1.30, 2.12), (-1.35 + i*.13, 1.30, 1.72 + .03*(i % 2))], .008, '#EDE6D4', 6); [box('sache', (.10, .02, .085), (-1.35 + i*.13, 1.29, 2.04 - k*.095), pal[(i + k) % 7], .006) for k in range(4)]
    for i, x in enumerate((1.05, 1.32)): lathe('pote', [(.10, 0), (.10, .24), (.07, .28), (.001, .28)], (x, 1.20, 1.10), ('#FFC21A', '#E23B4E')[i], k=20, rough=.2)
def R():
    yard(8); lathe('tambor', [(.55, .62), (.62, .80), (.62, .92), (.54, .92), (.50, .84), (.001, .84)], (0, 1.25, 0), '#3A3644', rough=.6, metal=.3); [rod('pe', [(x, y, 0), (x*.7, 1.25 + (y - 1.25)*.7, .66)], .025, '#2B2734', 8) for x, y in ((-.5, .9), (.5, .9), (0, 1.75))]
    r = np.random.default_rng(3)
    for i in range(46): t = r.uniform(0, 6.28); d = .47*r.random()**.5; v = blob(700 + i, (math.cos(t)*d, 1.25 + math.sin(t)*d, .87), r.uniform(.045, .08), 1, .2); out('brasa', v[0], norms(*v), v[1], ('#FF5A1E', '#FF8A2A', '#3A2A2E')[i % 3], emit=(1.5, 1.1, 0)[i % 3], rough=.9)
    for i in range(9):
        a = -.9 + i*.225; x0, y0 = math.sin(a)*.20, 1.25 - math.cos(a)*.15; x1, y1 = math.sin(a)*.86, 1.25 - math.cos(a)*.52; rod('espeto', [(x0, y0, .98), (x1, y1, 1.04)], .010, '#E8D0A0', 6)
        for k in range(4): u = .10 + k*.17; v = blob(760 + i*5 + k, (x0 + (x1 - x0)*u, y0 + (y1 - y0)*u, .985 + .02*k*.4), .055, 2, .16, (1.1, 1, .7)); out('suya', v[0], norms(*v), v[1], ('#A8482A', '#8E3A22')[k % 2], rough=.5)
    for x, y in ((-2.1, 2.3), (2.1, 2.3)): rod('poste', [(x, y, 0), (x, y, 2.75)], .04, '#6E5246', 8)
    box('lona', (4.7, 2.2, .05), (0, 2.6, 2.85), '#D8303E', .02, rotx(.12), rough=.8); [box('lonal', (.42, 2.22, .055), (-1.9 + i*.95, 2.6, 2.852), '#FFF1DC', .02, rotx(.12), rough=.8) for i in range(5)]
    box('placas', (1.9, .06, .40), (0, 1.44, 3.00), '#FFF1DC', .03, emit=.55)
    for i in range(9): x = -2.1 + i*.525; z = 2.62 - .22*math.sin(math.pi*i/8); v = blob(800 + i, (x, 1.52, z - .08), .065, 2, 0); out('lamp', v[0], norms(*v), v[1], '#FFE2A0', emit=1.7)
    rod('fio', [(-2.1 + t*4.2, 1.52, 2.64 - .22*math.sin(math.pi*t)) for t in np.linspace(0, 1, 24)], .009, '#2B2734', 6)
    box('mesa', (.9, .5, .06), (1.75, 1.7, .85), '#8E5A4A', .02); [box('p', (.05, .05, .84), (1.75 + s*.38, 1.7 + t*.18, .42), '#6E4236', .01) for s in (-1, 1) for t in (-1, 1)]
    for i in range(5): v = blob(830 + i, (1.5 + i*.12, 1.62 + .1*(i % 2), .95), .075, 2, .05); out('cebola', v[0], norms(*v), v[1], ('#C8507A', '#E23B2E')[i % 2], rough=.35)
def T():
    PL.SKIP.add('pedrinha'); yard(12, y0=11); out('gramado', [(-14, -8, .004), (14, -8, .004), (14, 10, .004), (-14, 10, .004)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], '#7DB04A', rough=.95); out('tapete', [(-.70, -8, .012), (.70, -8, .012), (.70, 3.2, .012), (-.70, 3.2, .012)], [(0, 0, 1)]*4, [(0, 1, 2), (0, 2, 3)], '#D8303E', rough=.95)
    box('palco', (5.4, 2.2, .24), (0, 3.9, .12), '#F6E9DA', .04); 
    for i in range(23): x = -2.6 + i*.236; rod('drape', [(x, 4.9, .2), (x, 4.9 + .05*(i % 2), 3.3)], .135, ('#FBE3E6', '#F8CBD6')[i % 2], 12, rough=.85, emit=.10)
    r = np.random.default_rng(6)
    for i in range(130):
        t = i/129*math.pi; a = np.array([math.cos(t)*2.35, 4.45, .35 + math.sin(t)*2.75]); v = blob(900 + i, a + r.normal(0, .13, 3)*[1, .6, 1], r.uniform(.11, .20), 2, .16); out('flor', v[0], norms(*v), v[1], ('#F0527A', '#FFF6F0', '#F9A8BE', '#E0A83A', '#5E9E3E')[i % 5], rough=.7)
    for s in (-1, 1):
        for j in range(3):
            x, y = s*(2.9 + .5*(j % 2)), 2.4 - j*2.1; lathe('mesa', [(.001, .76), (.72, .76), (.80, .03)], (x, y, 0), '#FFFDF8', k=28, rough=.8); lathe('faixam', [(.725, .762), (.745, .60)], (x, y, .004), '#F0527A', k=28, rough=.8)
            for k in range(4): v = blob(1040 + j*8 + k + (s > 0)*40, (x + math.cos(k*1.57)*.10, y + math.sin(k*1.57)*.10, .90), .10, 2, .14); out('flor', v[0], norms(*v), v[1], ('#F0527A', '#FFF6F0', '#E0A83A', '#5E9E3E')[k], rough=.7)
            [lathe('garrafa', [(.045, 0), (.045, .17), (.018, .25), (.018, .30), (.001, .30)], (x + math.cos(k*2.1 + .6)*.45, y + math.sin(k*2.1 + .6)*.45, .765), ('#2FA36A', '#8E3A22', '#F07A1E')[k], k=12, rough=.2) for k in range(3)]
    for s in (-1, 1): [rod('mastro', [(s*4.7, y, 0), (s*4.7, y, 3.3)], .05, '#F6F1E6', 8) for y in (-3.2, .6, 4.6)]
    for i in range(16):
        x0, x1 = -4.8 + i*.6, -4.2 + i*.6; f = lambda x: 4.35 - abs(x)*.21; V = [(x0, -3.6, f(x0)), (x1, -3.6, f(x1)), (x1, 5.2, f(x1)), (x0, 5.2, f(x0))]; V, F_ = np.array(V, float), np.array([(0, 1, 2), (0, 2, 3)]); out('tenda', V, np.repeat([[0, 0, 1.]], 4, 0), F_, ('#FFFDF8', '#F9A8BE')[i % 2], rough=.8, emit=.40)
        out('franja', [(x0, -3.6, f(x0)), (x1, -3.6, f(x1)), ((x0 + x1)/2, -3.62, f((x0 + x1)/2) - .34)], [(0, -1, 0)]*3, [(0, 1, 2)], ('#FFFDF8', '#F0527A')[i % 2], rough=.8)
    for i in range(18): t = i/17; v = blob(1200 + i, (-4.5 + 9*t, -3.4, 3.55 - .0*t - .28*abs(math.sin(t*9.42))), .06, 1, 0); out('lamp', v[0], norms(*v), v[1], '#FFE2A0', emit=1.2)
def X():
    f = lambda n, V, N, c, **k: out(n, V, [N]*4, [(0, 1, 2), (0, 2, 3)], c, **dict(dict(rough=.9), **k)); w = 2.9
    f('piso', [(-w, -5, 0), (w, -5, 0), (w, 2.5, 0), (-w, 2.5, 0)], (0, 0, 1), '#A8623E', rough=.5); [f('rejunte', [(-w, y, .002), (w, y, .002), (w, y + .015, .002), (-w, y + .015, .002)], (0, 0, 1), '#7E4630') for y in np.arange(-4.5, 2.5, .6)]
    box('parede', (2*w, .12, 3.6), (0, 2.56, 1.8), '#7FC4B4', .01, rough=.95); [box('paredel', (.12, 7.5, 3.6), (s*(w + .06), -1.2, 1.8), '#6FB4A6', .01, rough=.95) for s in (-1, 1)]; box('rodape', (2*w, .04, .16), (0, 2.49, .08), '#F6F1E6', .01); box('barra', (2*w, .03, 1.0), (0, 2.495, .62), '#5EA294', .005, rough=.9); box('friso', (2*w, .05, .05), (0, 2.485, 1.14), '#F6F1E6', .01)
    f('chao', [(-w, -5, 3.55), (w, -5, 3.55), (w, 2.5, 3.55), (-w, 2.5, 3.55)], (0, 0, -1), '#EADFCB'); [box('sancah', (2*w, .10, .10), (0, 2.45, 3.50), '#F6F1E6', .02)]
    s0 = '#C8434E'; box('sofa', (2.7, .95, .42), (0, 1.75, .30), s0, .10, rough=.85); box('encosto', (2.7, .28, .85), (0, 2.22, .66), s0, .12, rough=.85); [box('braco', (.30, 1.0, .66), (s*1.42, 1.75, .36), '#A8323E', .13, rough=.85) for s in (-1, 1)]; [box('almofada', (1.16, .74, .16), (s*.60, 1.62, .56), '#D8596A', .07, rough=.85) for s in (-1, 1)]; [box('renda', (.74, .05, .34), (s*.62, 2.065, .98), '#FFFDF8', .02, rough=.95) for s in (-1, 1)]
    box('tapete', (2.9, 1.5, .02), (0, .35, .012), '#2F62C4', .01, rough=.95); box('tapete2', (2.6, 1.2, .02), (0, .35, .016), '#F2C860', .01, rough=.95); box('tapete3', (2.3, .9, .02), (0, .35, .020), '#C8434E', .01, rough=.95)
    box('mesinha', (1.2, .56, .06), (0, .35, .44), '#7A4A2E', .02, rough=.3); [box('pe', (.05, .05, .42), (s*.52, .35 + t*.2, .22), '#5C3622', .01) for s in (-1, 1) for t in (-1, 1)]; lathe('vaso', [(.05, 0), (.09, .08), (.05, .18), (.06, .20)], (0, .35, .47), '#FFFDF8', k=20, rough=.3); r = np.random.default_rng(2)
    for i in range(9): v = blob(1300 + i, (r.normal(0, .09), .35 + r.normal(0, .07), .75 + r.uniform(-.06, .08)), .065, 2, .16); out('flor', v[0], norms(*v), v[1], ('#F0527A', '#FFC21A', '#FFF6F0')[i % 3], rough=.7)
    for s in (-1, 1): box('moldh', (1.34, .10, .09), (0, 2.45, 2.35 + s*.36), '#E0A83A', .03, metal=.5, rough=.3); box('moldv', (.09, .10, .80), (s*.63, 2.45, 2.35), '#E0A83A', .03, metal=.5, rough=.3)
    box('passe', (1.22, .04, .68), (0, 2.485, 2.35), '#FBF6EA', .01, rough=.9); lathe('spot', [(.05, 0), (.11, .16), (.001, .16)], (0, 2.36, 2.86), '#E0A83A', rotx(-2.4), k=20, metal=.4)
    for s in (-1, 1): [rod('cortina', [(s*2.25 + (i - 4)*.115, 2.40 + .04*(i % 2), .35), (s*2.25 + (i - 4)*.115, 2.40 + .04*(i % 2), 3.05)], .07, ('#F29A1F', '#D9820F')[i % 2], 10, rough=.9) for i in range(9)]; rod('varao', [(s*2.25 - .6, 2.38, 3.08), (s*2.25 + .6, 2.38, 3.08)], .03, '#7A4A2E', 8)
    lathe('hub', [(.001, 3.02), (.13, 3.05), (.13, 3.18), (.03, 3.22), (.03, 3.7)], (0, .3, 0), '#F5F0E4', k=20); tag('fan'); [box('pa', (.95, .17, .02), rotz(i*2.094)@np.array([.62, 0, 0]) + [0, .3, 3.10], '#8A5A3A', .01, rotz(i*2.094)) for i in range(3)]; tag('set')
