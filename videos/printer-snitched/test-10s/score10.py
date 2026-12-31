"""Low, tense music and quiet sounds, all made from maths, mixed under the narrator -> a/mix.wav"""
import numpy as np, sys; M_ = '/root/.2-5d-skill/engine/motor'; sys.path[:0] = [M_, M_ + '/som', '/tmp/claude-0/s/858827397796/scratchpad/b3/src']
from sint import *; from plan import *
from scipy.io import wavfile; from scipy.signal import resample_poly, fftconvolve
A = '/tmp/claude-0/s/858827397796/scratchpad/b3/a/'; D = END/30; N = n(D); mu = np.zeros((N + n(4), 2)); fx = np.zeros((N + n(4), 2)); g = np.random.default_rng(5); r6 = lambda x: x/(np.abs(x).max() + 1e-9); Q = lambda q: q/30
def smooth(x, k): w = np.hanning(k); return np.maximum(fftconvolve(x, w/w.sum(), 'same'), 0)
def add(b, x, t, v=1., p=0.):
    x = np.asarray(x); i = n(max(t, 0)); x = x[:max(0, len(b) - i)]; x = np.stack([x*np.cos((p + 1)*np.pi/4), x*np.sin((p + 1)*np.pi/4)], 1)*1.41; b[i:i + len(x)] += x*v
def room(x, d=1.6, w=.3, s=1): ir = branco(d, s)*np.exp(-T(d)/(d/5)); ir = pb(ir, 2600); ir /= np.sqrt((ir**2).sum()); return np.concatenate([x, np.zeros(len(ir) - 1)]) + w*fftconvolve(x, ir)
# drone: D and A, slowly opening
t = T(D + 1); dr = sum(a*np.sin(2*np.pi*nota(m)*(1 + dt)*t + p) for m, a, dt, p in ((26, .5, 0, 0), (38, .5, .0012, 1), (38, .4, -.0015, 2), (45, .26, .001, 3), (50, .14, -.001, 4), (53, .07, .0008, 5))); op = np.interp(t, [0, 1.2, 5.3, 7.4, 8.6, 11], [.5, .8, .75, 1.05, 1.15, .9]); [add(mu, dr*op*(1 + .12*np.sin(2*np.pi*.21*t + k)), 0, .16, p) for k, p in ((0, -.5), (2, .5))]
# pulse: plucked low notes, eight to a bar, 100 a minute
B = .30
for i in range(int(D/B)):
    tt = i*B; q = tt*30; m = [38, 38, 41, 38, 38, 45, 41, 38][i % 8] if q < SHOTS['S4'][0] else [34, 34, 41, 34, 34, 46, 41, 34][i % 8] if q < SHOTS['S5'][0] else [33, 33, 40, 33, 33, 45, 43, 42][i % 8]; add(mu, pb(pizz(m, .4), 900), tt, (.34 if i % 4 == 0 else .20)*(1.15 if q >= SHOTS['S5'][0] else 1), .15*(-1)**i); add(mu, pf(branco(.03, i), 5000, 9000)*np.exp(-T(.03)/.006), tt, .010 + .008*(i % 2), .4*(-1)**i)
hit = lambda f=44, d=1.4: room(r6(np.sin(2*np.pi*np.cumsum(f + 60*np.exp(-T(d)/.03))/SR)*np.exp(-T(d)/.35)), 1.4, .25)
for q, v in ((0, .55), (SHOTS['S2'][0], .32), (SHOTS['S4'][0], .34), (SHOTS['S5'][0], .42), (258, .50)): add(mu, hit(), Q(q), v)
for q, m, v in ((0, 74, .20), (30, 77, .15), (68, 69, .14), (107, 74, .16), (QS, 73, .18), (190, 70, .15), (221, 69, .16), (262, 65, .17), (266, 68, .13), (270, 74, .11)): add(mu, room(pb(r6(piano(m, 1.6)), 2400), 2.4, .7), Q(q), v, .25*np.sin(q))
rise = r6(prato(1.1, 1.05, 4)); add(mu, pb(rise, 5200), Q(SHOTS['S5'][0]) - 1.05, .045)
# sounds that belong to the pictures
thud = lambda s, a=120, b=900, k=.03: r6(pf(branco(.25, s), a, b)*np.exp(-T(.25)/k)*np.minimum(1, T(.25)/.003))
[add(fx, room(thud(s), .5, .15), Q(q), v, p) for q, s, v, p in ((4, 1, .10, -.3), (22, 2, .26, 0))]                       # cash put down
key = lambda s: r6(pf(branco(.05, s), 900, 4200)*np.exp(-T(.05)/.006) + .8*pf(branco(.05, s + 9), 180, 700)*np.exp(-T(.05)/.012))
tk = Q(SHOTS['S2'][0]) + .05; i = 0
while tk < Q(SHOTS['S3'][0]) - .03: add(fx, key(i), tk, g.uniform(.07, .13), g.uniform(-.3, .3)); tk += g.uniform(.075, .15); i += 1
[add(fx, room(key(77 + q), .4, .2), Q(q), .13) for q in (SHOTS['S3'][0] + 5, QS + 2)]
[add(fx, room(r6(thud(q, 90, 500, .05) + .5*r6(np.concatenate([key(q), np.zeros(n(.25) - n(.05))]))), 1.3, .55, q), Q(q), v, p) for q, v, p in ((LO0, .16, .4), (LO1, .16, -.4), (LO2, .19, 0))]   # the lights go off, row by row
[add(fx, room(thud(300 + q, 90, 420, .022), .6, .3), Q(q), .055, .5 - (q - 159)/62) for q in range(160, 220, 14)]          # steps leaving
L = 2.2; tp = T(L); mot = r6(sum(np.sin(2*np.pi*f*tp + .8*np.sin(2*np.pi*9*tp))*a for f, a in ((98, 1), (196, .5), (294, .3), (441, .12))) + .5*pf(branco(L, 8), 300, 1600)); env = np.minimum(1, tp/.15)*np.clip((1.35 - tp)/.35, 0, 1); add(fx, mot*env*(.75 + .25*np.sign(np.sin(2*np.pi*7.5*tp))*1), Q(SHOTS['S5'][0]) + .02, .075); add(fx, pf(branco(1.0, 12), 1200, 5200)*np.sin(np.pi*np.clip(T(1.0)/1.0, 0, 1))*(.6 + .4*np.sin(2*np.pi*10*T(1.0))), Q(SHOTS['S5'][0] + 5), .020)
for k in (0, .13): add(fx, r6(np.sin(2*np.pi*1180*T(.09))*np.minimum(1, T(.09)/.01)*np.exp(-T(.09)/.05)), Q(258) + k, .055)      # two small beeps: done
sr, v = wavfile.read(A + 'Charon2_t.wav'); v = v.astype(float)/(32768 if v.dtype == np.int16 else 1); v = resample_poly(v, SR//sr, 1) if SR % sr == 0 else resample_poly(v, SR, sr); v = np.concatenate([np.zeros(n(VOICE_AT)), v]); v = np.pad(v, (0, max(0, N - len(v))))[:N]; v = pa(v, 70); mu, fx = mu[:N], fx[:N]
E_ = smooth(np.abs(v), n(.22)); lim = np.percentile(E_[E_ > .02*E_.max()], 60); on = E_ > .3*lim; rm = lambda x: np.sqrt((x**2).mean() + 1e-12); vl = rm(v[on]); du = 1 - .45*np.clip(E_/lim, 0, 1)
mu *= vl/rm(mu)*db(-10.5)*du[:, None]; fx *= vl/.13*.80*(.55 + .45*du)[:, None]; mix = np.stack([v, v], 1) + mu + fx; k = db(-15. - float(lufs(mix))); mix *= k; mix[-n(.25):] *= np.linspace(1, 0, n(.25))[:, None]; mix = np.tanh(mix/.86)*.86
wavfile.write(A + 'mix.wav', SR, (np.clip(mix, -1, 1)*32767).astype(np.int16)); Lv = lambda x, a, b: round(20*np.log10(rm(x[n(a/30):n(b/30)])/vl), 1); print('loudness', round(float(lufs(mix)), 1), 'peak', round(np.abs(mix).max(), 3)); [print(s, 'voice', Lv(v, a, b), 'music', Lv(mu, a, b), 'sounds', Lv(fx, a, b)) for s, (a, b) in SHOTS.items()]
