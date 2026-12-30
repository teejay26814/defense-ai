"""python score.py : the tune and the soft sounds, all made from maths, mixed under the narrator -> v/mix.wav. 120 beats a minute, key of G.
The falling meat plays the tune: every plop is a note."""
import numpy as np, sys; M_ = '/root/.2-5d-skill/engine/motor'; sys.path[:0] = [M_, M_ + '/som']
from sint import *; import sons as X
from scipy.io import wavfile; from scipy.signal import resample_poly, fftconvolve, sosfiltfilt, butter
def smooth(x, k): w = np.hanning(k); return np.maximum(fftconvolve(x, w/w.sum(), 'same'), 0)
D = 65.; N = n(D); mu = np.zeros((N + n(4), 2)); fx = np.zeros((N + n(4), 2)); BT = .5; g = np.random.default_rng(2); F_ = lambda q: q/30
def add(b, x, t, v=1., p=0.):
    x = np.asarray(x); i = n(max(t, 0)); x = x[:max(0, len(b) - i)]; x = x if x.ndim == 2 else np.stack([x*np.cos((p + 1)*np.pi/4), x*np.sin((p + 1)*np.pi/4)], 1)*1.41; b[i:i + len(x)] += x*v
r6 = lambda x: x/(np.abs(x).max() + 1e-9)
def plop(m, d=.30, wet=.35):       # a soft wet drop that has a pitch
    t = T(d); f = nota(m)*(1 - .38*np.exp(-t/.022)); y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.085)*np.minimum(1, t/.004) + .25*np.sin(4*np.pi*np.cumsum(f)/SR)*np.exp(-t/.04); return r6(y + wet*pf(branco(d, int(m)), 250, 1500)*np.exp(-t/.022))
CH = dict(G=(31, [55, 59, 62, 67]), C=(36, [55, 60, 64, 67]), D=(38, [54, 57, 62, 66]), Em=(40, [55, 59, 64, 67]), A7=(33, [55, 61, 64, 67]), Gm=(31, [55, 58, 62, 67]), Cm=(36, [55, 60, 63, 67]))
def oom(q0, seq, v=1., banj=1., perc=1.):       # tuba on one and three, banjo on two and four, brushes
    for b, c in enumerate(seq):
        r, ch = CH[c]; t = F_(q0) + b*4*BT; [add(mu, fagote(m, .34), t + k*BT, .40*v) or add(mu, baixo(m, .5), t + k*BT, .34*v) for k, m in ((0, r + 12), (2, r + 7 if r + 7 < 44 else r + 7))]
        for k in (1, 3): [add(mu, banjo(m + 12, .45, .6), t + k*BT + .010*i, .15*v*banj, .3) for i, m in enumerate(ch[1:])]
        if perc: [add(mu, vassoura(.16, 1., b*8 + k), t + k*BT/2, perc*v*(.10 if k % 4 == 2 else .035), -.2) for k in range(8)]; [add(mu, bumbo(.3), t + k*BT, .20*v*perc) for k in (0, 2)]
def tune(q0, L, f, v, p=0.): [add(mu, f(m, d), F_(q0) + k*BT, v, p) for k, m, d in L]
# the melody, eight beats a phrase, played by plops
MEL = [(0, 67), (1, 71), (1.5, 74), (2, 71), (3, 67), (4, 72), (5, 76), (5.5, 79), (6, 76), (7, 72)]; ANS = [(0, 74), (.5, 74), (1, 78), (2, 74), (3, 69), (4, 71), (4.5, 74), (5, 71), (6, 67), (7, 67)]
def plops(q0, L, v=.30, up=0): [add(mu, plop(m + up), F_(q0) + k*BT, v, .55*np.sin(k*2.1 + q0)) for k, m in L]
# 0 to 2 s: bubbling pot, plop
def bubbles(a, b, v): [add(fx, X.pop(180 + 160*g.random(), 420 + 300*g.random()), F_(q), v*g.uniform(.4, 1), g.uniform(-.3, .3)) for q in np.arange(a, b, 3.1)]
bubbles(0, 13, .10); add(fx, X.assobio_cai(.42, 1500, 620), F_(1), .035); BIG = plop(50, .5, .6); add(fx, BIG, F_(14), .62); add(fx, r6(X.papel(.5, 3)), F_(16), .07); bubbles(40, 236, .030)
# 8 to 12 s: one, two, three
for q, m in ((262, 67), (292, 71), (322, 74)): add(fx, X.assobio_cai(.55, 1400, 560), F_(q - 17), .022); add(mu, plop(m, .4, .5), F_(q), .50)
add(fx, r6(X.madeira(300, .25, 1)), F_(262), .10, .4); add(fx, r6(X.madeira(190, .25, 2)), F_(292), .10, -.5); add(mu, prato(1.0, .9, 3), F_(352) - .9, .04)
# 12 to 24 s: it rains, and the rain plays
SEQ = ['G', 'C', 'D', 'G', 'Em', 'A7']; oom(352, SEQ); plops(352, MEL); plops(472, ANS); plops(592, [(0, 76), (1, 71), (1.5, 67), (2, 71), (3, 76), (4, 73), (4.5, 76), (5, 79), (6, 76), (6.5, 73), (7, 74)])
tune(472, [(k, m, .30) for k, m in ANS], lambda m, d: assobio(m + 12, d), .045, .2); tune(592, [(0, 76, .5), (1, 71, .25), (1.5, 67, .3), (2, 71, .5), (3, 76, .5), (4, 73, .25), (4.5, 76, .25), (5, 79, .5), (6, 76, .25), (6.5, 73, .25), (7, 74, .4)], lambda m, d: assobio(m + 12, d), .05, .2)
for q in range(352, 712, 15): add(fx, plop(43 + (q//15*5) % 9, .2, .9), F_(q + 7.5), .05, g.uniform(-.8, .8))
for i, q in enumerate(range(525, 706, 15)): add(fx, r6(X.tinido(420 + 60*(i % 3), .28, i)), F_(q + 6), .030, -.5)       # on the washtub
def bark(f=300, sem=0): d = .15; t = T(d); y = np.zeros(len(t)); ph = 2*np.pi*np.cumsum(f*(1 + .55*np.sin(np.pi*t/d)))/SR; y = sum(np.sin(k*ph)/k for k in range(1, 9)); return r6(pf(y, 380, 1700)*np.sin(np.pi*t/d)**.7 + .25*pf(branco(d, sem), 500, 2200)*np.exp(-t/.03))
for q in (532, 540, 592, 600, 652, 660): add(fx, bark(290 + (q % 7)*8, q), F_(q + 4), .085, .4)
# 24 to 30 s: silence, one last plop, heads over the fence
for i, m in enumerate((43, 55, 59, 62)): add(mu, banjo(m + 12*(i > 0), .9, .6), F_(712) + .012*i, .22)
add(fx, X.assobio_cai(.6, 1400, 480), F_(724), .030, .2); add(fx, plop(52, .45, .6), F_(742), .50, .15)
for i, (q, m) in enumerate(((760, 67), (774, 71), (786, 74), (800, 79), (812, 83))): add(mu, pizz(m, .5), F_(q), .30, -.4 + i*.2); add(fx, X.pop(300 + 60*i, 760 + 60*i), F_(q), .05, -.4 + i*.2)
# 30 to 41 s: chewing, then the argument
tune(900, [(0, 43, .4), (1.5, 43, .25), (2, 47, .4), (4, 45, .4), (5, 42, .5)], fagote, .24)
[add(fx, r6(pf(X.passo(i, 260), 200, 1500)), F_(q), .055, -.25 + .5*(i % 2)) for i, q in enumerate(np.arange(995, 1046, 7))]
def hum(f0, f1, d=.62): t = T(d); f = np.interp(t, [0, d*.35, d], [f0, f0*.94, f1]); ph = 2*np.pi*np.cumsum(f)/SR; y = sum(np.sin(k*ph)*a for k, a in ((1, 1), (2, .5), (3, .22), (4, .08))); return r6(pb(y, 700))*np.sin(np.pi*np.clip(t/d, 0, 1))**.5
add(fx, hum(112, 175), F_(1020), .11, -.3); add(fx, hum(150, 228), F_(1042), .10, .3)
[add(mu, pizz(m, .4), F_(1052) + k*BT, .30) for k, m in ((0, 55), (1, 59), (2, 62), (3, 59))]; add(mu, celesta(79, 1.), F_(1056), .10, -.4); add(mu, celesta(83, 1.), F_(1074), .10, .4); oom(1112, ['Em', 'A7'], .85, 1., .7)
[add(fx, fagote(m, .11), F_(q), .115, p) for q, m, p in [(1134 + 6*i, (52, 55, 57, 53)[i], -.4) for i in range(4)] + [(1157 + 6*i, (60, 63, 59, 62)[i % 4], .4) for i in range(4)] + [(1177 + 5*i, (55, 57, 60, 58)[i], -.4) for i in range(4)] + [(1195 + 5*i, (62, 65, 63, 67)[i % 4], .4) for i in range(7)] + [(1207 + 5*i, (57, 60, 58, 61)[i % 4], -.4) for i in range(5)]]   # two bassoons having words
# 41 to 47 s: the scientist
for b, (c, m1, m2) in enumerate((('Gm', 70, 74), ('Cm', 72, 75), ('D', 74, 78))):
    r, ch = CH[c]; t = F_(1232 + 60*b); add(mu, baixo(r + 12, .9), t, .26); [add(mu, arco(m, 2.3, .7, 1300, .4, .6), t - .05, .055, p) for m, p in zip(ch, (-.5, .4, 0, .5))]; add(mu, celesta(m1, 1.3), t + .25, .12, .2); add(mu, celesta(m2, 1.3), t + .75, .12, .3); add(mu, pizz(ch[0], .5), t + BT, .16); add(mu, pizz(ch[1], .5), t + 3*BT, .16)
# 47 to 59 s: the birds
[add(mu, arco(m, 3.2, .8, 1500, .7, .8), F_(1412) - .2, .085, p) for m, p in ((55, 0), (59, -.4), (62, .4), (67, .1))]; add(mu, prato(2.0, 1.5, 5), F_(1412) - .4, .028); add(fx, np.stack([X.vento(4.0, 3, (240, 620)), X.vento(4.0, 4, (240, 620))], 1)*np.clip(np.minimum(T(4.)/.8, (4. - T(4.))/1.5), 0, 1)[:, None], F_(1412), .030)
[add(mu, pizz(m, .5), F_(1472) + k*BT, .20) for k, m in ((0, 55), (2, 62), (4, 55), (6, 58))]; tune(1532, [(0, 43, .4), (1, 42, .4), (2, 41, .4), (3, 38, .7)], fagote, .26)
def blurp(sem=0, f=120): d = .5; t = T(d); ph = 2*np.pi*np.cumsum(f*(1.5 - 1.0*t/d + .10*np.sin(2*np.pi*17*t)))/SR; y = sum(np.sin(k*ph)/k for k in range(1, 9)); return r6(pf(y, 160, 1100)*np.minimum(1, t/.02)*np.exp(-t/.17))
oom(1622, ['G', 'C'], 1.12, 1.1, 1.); plops(1622, MEL, .30, 0); plops(1742, [(0, 74), (.25, 78), (.5, 81), (.75, 83), (1, 86), (1.5, 90)], .30); add(mu, fagote(38, .3), F_(1742), .42); add(mu, fagote(38, .3), F_(1757), .42); plops(1592, [(0, 50)], .22); tune(1622, [(k, m, .3) for k, m in MEL], lambda m, d: assobio(m + 12, d), .055, .2)
S0 = {1: 1552, 2: 1606, 0: 1628, 3: 1644}
for i, t0 in S0.items():
    for q in range(t0 + 40, 1766, 56): add(fx, blurp(i, (120, 104, 132, 90)[i]), F_(q), .16 if q < 1600 else .085, (0, -.5, .5, 0)[i])
# 59 to 65 s: nothing at all. Then the last one falls
[add(fx, r6(pf(X.passo(i, 260), 200, 1500)), F_(q), .05, -.25 + .5*(i % 2)) for i, q in enumerate((1775, 1782))]
add(fx, X.assobio_cai(1.95, 1350, 500), F_(1892), .050)
# ---- mix
ir = sala(1.1, .30); ir = ir if ir.ndim == 2 else np.stack([ir, ir], 1); mu = mu + .13*reverbera(mu, ir)/(np.abs(ir).sum(0).max()**.5); mu, fx = mu[:N], fx[:N]; mu = np.stack([(lambda x: x - .38*pb(x, 120) + 1.1*pf(x, 1100, 5200, 1))(mu[:, k]) for k in (0, 1)], 1)      # less rumble, more pluck: it has to live on a phone speaker
gate = np.ones(N); a, b = n(F_(1772)), n(F_(1772) + .12); gate[a:b] = np.linspace(1, 0, b - a); gate[b:] = 0; mu *= gate[:, None]             # the tune stops dead when the men understand
sr, v = wavfile.read('v/N.wav'); v = v.astype(float)/32768; v = resample_poly(v, SR//sr, 1); v = np.pad(v, (0, max(0, N - len(v))))[:N]; v = pa(v, 70); up = lambda x, f: sosfiltfilt(butter(3, f, 'high', fs=SR, output='sos'), x); hi = up(v, 3600); eh = smooth(np.abs(hi), n(.012)); lo = smooth(np.abs(v - hi), n(.20)); v = v - hi*(1 - 1/np.maximum(1, eh/(0.80*np.percentile(lo, 90)))**0.45); v = v - .0*up(v, 6500); E_ = smooth(np.abs(v), n(.25)); lim = np.percentile(E_[E_ > .02*E_.max()], 60); du = 1 - .52*np.clip(E_/lim, 0, 1); rm = lambda x: np.sqrt((x**2).mean() + 1e-12); on = E_ > .3*lim; vl = rm(v[on])
sl = slice(n(F_(352)), n(F_(712))); mu *= vl/rm(mu[sl])*db(-4.0); mu *= du[:, None]; fx *= .95*vl/.13*(.5 + .5*du)[:, None]; mix = np.stack([v, v], 1) + mu + fx; k = db(-15.0 - float(lufs(mix))); mix *= k; mix[-n(.01):] *= np.linspace(1, 0, n(.01))[:, None]; mix = np.tanh(mix/.89)*.89 if np.abs(mix).max() > .89 else mix
wavfile.write('v/mix.wav', SR, (np.clip(mix, -1, 1)*32767).astype(np.int16)); L = lambda x, a, b: round(20*np.log10(rm(x[n(a/30):n(b/30)])/vl), 1)
print('peak', round(np.abs(mix).max(), 3)); [print(f'{nm:8} voice {L(v, a, b):6} music {L(mu, a, b):6} sounds {L(fx, a, b):6}') for a, b, nm in ((0, 60, 'plop'), (64, 218, 'line 1'), (222, 280, 'line 2'), (352, 517, 'rain'), (517, 712, 'dog'), (712, 900, 'after'), (900, 1052, 'chew'), (1052, 1232, 'argue'), (1232, 1412, 'study'), (1428, 1523, 'guess'), (1592, 1615, 'sick'), (1650, 1772, 'finish'), (1790, 1890, 'silence'), (1892, 1949, 'fall'))]
