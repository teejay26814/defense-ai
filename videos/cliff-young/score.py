"""python score.py : music and soft sounds, all made from maths, mixed under the narrator -> v/mix.wav and stems. 96 beats a minute, key of G."""
import sys, numpy as np; M_ = '/root/.2-5d-skill/engine/motor'; sys.path[:0] = [M_, M_ + '/som']
from sint import *; import sint as I, sons as X
from scipy.io import wavfile; from scipy.signal import resample_poly
D = 1881/30; N = n(D); mu = np.zeros((N + n(4), 2)); fx = np.zeros((N + n(4), 2)); BT = .625; T0 = .63; g = np.random.default_rng(2)
def add(b, x, t, v=1., p=0.):
    x = np.asarray(x); i = n(max(t, 0)); x = x[:max(0, len(b) - i)]; x = x if x.ndim == 2 else np.stack([x*np.cos((p + 1)*np.pi/4), x*np.sin((p + 1)*np.pi/4)], 1)*1.41; b[i:i + len(x)] += x*v
F_ = lambda q: q/30
bar = lambda b, k=0.: T0 + (b*4 + k)*BT
CH = dict(G=(43, [55, 59, 62, 67, 71]), C=(48, [55, 60, 64, 67, 72]), D=(50, [57, 62, 66, 69, 74]), Em=(40, [55, 59, 64, 67, 71]))
SEQ = ['G', 'C', 'G', 'D', 'Em', 'C', 'G', 'D', 'Em', 'D', 'Em', 'C', 'D', 'G', 'Em', 'C', 'Em', 'D', 'G', 'C', 'G', 'Em', 'C', 'D']
def pick(b, v=1., banj=0., so=8):               # finger picked guitar, gentle swing in loudness
    r, c = CH[SEQ[b]]
    for i, k in enumerate((0, 2, 3, 1, 4, 2, 3, 1)[:so]): add(mu, viola(c[k], 1.5, .55), bar(b, i*.5) + g.uniform(-.008, .008), v*(.34 if i % 2 else .44)*g.uniform(.9, 1.1), -.25)
    if banj: [add(mu, banjo(c[k] + 12*(k < 2), .6, .5), bar(b, .5 + i), banj*.24, .35) for i, k in enumerate((2, 4, 3, 4)[:(so + 1)//2])]
def low(b, v=1., tw=True): r, c = CH[SEQ[b]]; add(mu, baixo(r, .9), bar(b), v*.42); add(mu, baixo(r + 7 if r < 48 else r - 5, .8), bar(b, 2), v*.32) if tw else None
def soft(b, v=1., d=1): r, c = CH[SEQ[b]]; [add(mu, arco(m, 4*BT*d + .5, .8, 1500, .5, .6), bar(b) - .1, v*.075, p) for m, p in ((c[1], -.5), (c[2], .5), (c[3], 0), (r + 12, .1))]
def beat(b, v=1.): [add(mu, vassoura(.18, 1., i), bar(b, i), v*(.05 if i % 2 == 0 else .10), .2) for i in range(4)]
def tune(L, f, v, p=.1): [add(mu, f(m, d*BT + .12), bar(b, k), v, p) for b, k, m, d in L]
for b in range(0, 5): pick(b); low(b, .8)
for b in (5, 6): pick(b, .9, .8); low(b); beat(b, .6)
pick(7, .8, .5, 4); low(7, .8, False); soft(8, .8, 2)                                            # stops just before the start gun
tune([(8, 0, 40, .5), (8, 1, 43, .5), (8, 2, 47, .5), (8, 3, 43, .5), (9, 0, 38, .5), (9, 1, 42, .5), (9, 2, 45, .5), (9, 3, 38, .8)], lambda m, d: fagote(m, d), .24)   # the slow old man
[add(mu, bloco(900 + 120*(i % 2)), bar(8, i + .5), .05, .3) for i in range(8)]
tune([(10, 0, 71, 2), (10, 1.5, 76, 2), (10, 2.5, 79, 2), (10, 3.5, 76, 2)], lambda m, d: celesta(m, 1.8), .13); soft(10, .8)
soft(11, .7); soft(12, .7); pick(12, .8); low(12, .9); beat(12, .5)
for b in (13, 14, 15): pick(b, .9); low(b, .7); soft(b, 1.)
tune([(13, 0, 74, 1.5), (13, 2, 71, 1), (13, 3, 74, 1), (14, 0, 76, 2), (14, 2.5, 74, 1.5), (15, 0, 72, 1.5), (15, 2, 76, 1), (15, 3, 74, 1)], lambda m, d: assobio(m, d), .055)
for b in (16, 17): pick(b, 1., .8); low(b); beat(b, 1.); soft(b, .8 + .5*(b - 16))
add(mu, prato(2.4, 1.9, 3), bar(18) - 1.9, .035)
for b in (18, 19): pick(b, 1.1, 1.); low(b, 1.1); beat(b, 1.1); soft(b, 1.6)
tune([(18, 0, 79, 1.5), (18, 1.5, 78, .5), (18, 2, 79, 1), (18, 3, 83, 1), (19, 0, 84, 1.5), (19, 2, 83, .8), (19, 3, 79, .8)], lambda m, d: assobio(m, d), .07)
for b in (20, 21, 22): pick(b, .9); low(b, .8); soft(b, .7)
pick(23, .8, 0, 6); low(23, .7, False); soft(23, .9)
tune([(22, 2, 76, 1), (22, 3, 74, 1), (23, 0, 74, 1.5), (23, 2, 78, 1)], lambda m, d: assobio(m, d), .055)
for i, m in enumerate((43, 55, 62, 67, 71, 79)): add(mu, viola(m, 3.2, .5), bar(24) + .045*i, .36, -.2 + .08*i)
soft_ = [add(mu, arco(m, 2.2, .8, 1500, .5, 1.2), bar(24) - .1, .075, p) for m, p in ((55, 0), (59, -.4), (62, .4), (67, 0))]
# ---- soft sounds
r6 = lambda x: x/(np.abs(x).max() + 1e-9)
add(fx, X.pop(260, 800), F_(256), .20, .3); [add(fx, r6(X.madeira(620 + 90*(i % 2), .2, i)), F_(306 + i*5), .06*(1 - .05*i), .3) for i in range(9)]; add(fx, X.pop(500, 260), F_(354), .12, .2)
for q in (378, 400): add(fx, X.pop(380, 980), F_(q), .12)
[add(fx, bloco(1200, .08), F_(394 + i*7), .035, .4 - i*.04) for i in range(19)]
add(fx, r6(X.tiro(2)), F_(590), .30); [add(fx, r6(X.passo(i, 170)), F_(594 + i*2.3), .11*(1 - i/16), g.uniform(-.6, .6)) for i in range(14)]; add(fx, X.zunido(.5, 500, 1500, 3), F_(598), .10)
c = r6(X.cigarra(F_(255), 2)); t = np.arange(len(c))/SR; add(fx, c*np.clip(np.minimum(t/.8, (t[-1] - t)/.6), 0, 1), F_(731), .022, .3)
for q, s_, p in ((738, 1, -.4), (775, 2, .3), (812, 4, -.2)): add(fx, X.ronco(1.0, s_), F_(q), .07, p)
for i in range(16):                                    # the little alarm clock
    k = 838 + i*4; add(fx, r6(pb(X.tinido(1250 if i % 2 else 1480, .25, i), 3200)), F_(k), .034*(1 - i/24), -.5)
add(fx, r6(X.boing(.5, 210)), F_(852), .13); [add(fx, r6(X.passo(20 + i, 190)), F_(940 + i*5), .10*(1 - i/11), i*.08) for i in range(9)]
d = F_(204); t = T(d); add(fx, molda(d, lambda tt, f: banda(tt, f, 2600, 1.3), 4)[:len(t)]*np.clip(np.minimum(t/.7, (d - t)/.6), 0, 1), F_(986), .012)
[add(fx, r6(X.passo(40 + i, 210)), F_(1192 + i*9), .05, -.1 + .2*(i % 2)) for i in range(16)]
for q in (1296, 1315.5, 1335): add(fx, r6(X.boing(.3, 150)), F_(q), .038, (q - 1310)/60)
add(fx, r6(X.viva(2.6, 3)), F_(1366), .13); a = X.aplauso(2.8, 5); a = r6(np.asarray(a)); t = np.arange(len(a))/SR; e = np.clip(np.minimum(t/.2, (t[-1] - t)/1.4), 0, 1); add(fx, a*(e if a.ndim == 1 else e[:, None]), F_(1366), .09)
[add(fx, bloco(1100 if i % 2 else 900, .07), F_(1442 + i*4), .012, -.4) for i in range(12)]
for i, q in enumerate((1636, 1652, 1668)): add(fx, X.zunido(.35, 900, 2200, i), F_(q), .06); add(fx, r6(X.papel(.18, i)), F_(q + 12), .05, i*.3); add(fx, celesta(79 + 4*i, .9), F_(q + 13), .05, i*.3)
[add(fx, r6(X.passo(70 + i, 210)), F_(1724 + i*9), .045*(1 - i/18), 0) for i in range(16)]
# ---- mix
ir = sala(1.3, .36); ir = ir if ir.ndim == 2 else np.stack([ir, ir], 1); mu = mu + .16*reverbera(mu, ir)/(np.abs(ir).sum(0).max()**.5); mu, fx = mu[:N], fx[:N]
sr, v = wavfile.read('v/N.wav'); v = v.astype(float)/32768; v = resample_poly(v, SR//sr*1, 1) if SR % sr == 0 else None; v = np.pad(v, (0, max(0, N - len(v))))[:N]; v = pa(v, 70)
E_ = suave(np.abs(v), n(.25)); du = 1 - .42*np.clip(E_/(np.percentile(E_, 90)), 0, 1); rm = lambda x: np.sqrt((x**2).mean()); V = np.stack([v, v], 1); on = E_ > .2*np.percentile(E_, 90); vl = rm(v[on]); mu *= vl/rm(mu)*db(-13.5); mu *= du[:, None]; fx *= .62*vl/.12*(.6 + .4*du)[:, None]
mix = V + mu + fx; t = np.arange(N)/SR; mix *= np.clip((D - t)/.7, 0, 1)[:, None]; k = db(-15.5 - float(lufs(mix)))*1.; mix *= k; mix = np.tanh(mix/.89*1.0)*.89 if np.abs(mix).max() > .89 else mix
wr = lambda f, x: wavfile.write(f, SR, (np.clip(x, -1, 1)*32767).astype(np.int16)); wr('v/mix.wav', mix); wr('v/bed.wav', (mu + fx)*k*3)
lv = lambda x: round(20*np.log10(rm(x[on]) + 1e-9) - 20*np.log10(vl), 1); print('peak', round(np.abs(mix).max(), 3), 'music under voice', lv(mu), 'dB, sounds', lv(fx), 'dB; loudest sound peak vs voice peak', round(20*np.log10(np.abs(fx).max()/np.abs(v).max()), 1))
for a, b, nm in ((0, 230, 'A'), (590, 625, 'bang'), (838, 902, 'ring'), (986, 1190, 'farm'), (1366, 1435, 'win'), (1721, 1880, 'end')): s_ = slice(n(a/30), n(b/30)); print(nm, 'voice', round(20*np.log10(rm(v[s_])/vl + 1e-6), 1), 'music', round(20*np.log10(rm(mu[s_])/vl + 1e-6), 1), 'sounds', round(20*np.log10(rm(fx[s_])/vl + 1e-6), 1))
