"""Low, tense music and quiet sounds, all made from maths, mixed under the narrator -> a/fullmix.wav, for the whole film"""
import numpy as np, sys; M_ = '/root/.2-5d-skill/engine/motor'; sys.path[:0] = [M_, M_ + '/som', '/tmp/claude-0/s/858827397796/scratchpad/b3/src']
from sint import *; from plan2 import *
from scipy.io import wavfile; from scipy.signal import resample_poly, fftconvolve
A = '/tmp/claude-0/s/858827397796/scratchpad/b3/a/'; D = END/30; N = n(D); mu = np.zeros((N + n(4), 2)); fx = np.zeros((N + n(4), 2)); g = np.random.default_rng(5); r6 = lambda x: x/(np.abs(x).max() + 1e-9); Q = lambda q: q/30
def smooth(x, k): w = np.hanning(k); return np.maximum(fftconvolve(x, w/w.sum(), 'same'), 0)
def add(b, x, t, v=1., p=0.):
    x = np.asarray(x); i = n(max(t, 0)); x = x[:max(0, len(b) - i)]; x = np.stack([x*np.cos((p + 1)*np.pi/4), x*np.sin((p + 1)*np.pi/4)], 1)*1.41; b[i:i + len(x)] += x*v
def room(x, d=1.6, w=.3, s=1): ir = branco(d, s)*np.exp(-T(d)/(d/5)); ir = pb(ir, 2600); ir /= np.sqrt((ir**2).sum()); return np.concatenate([x, np.zeros(len(ir) - 1)]) + w*fftconvolve(x, ir)
# the harmony of each part: (first frame, root, notes of the pulse, how loud, how open)
F0 = lambda k: SHOTS[k][0]
PART = [(0, 38, (38, 38, 41, 38, 38, 45, 41, 38), 1, .8), (F0('S4'), 34, (34, 34, 41, 34, 34, 46, 41, 34), 1, .75), (F0('S5'), 33, (33, 33, 40, 33, 33, 45, 43, 42), 1.1, 1.), (F0('GLOVE'), 38, (38, 45, 41, 38, 50, 45, 41, 45), 1.1, 1.), (F0('DOOR'), 34, (34, 41, 38, 34, 46, 41, 38, 41), 1.1, 1.05), (F0('GHOST'), 38, (), .7, .6), (F0('FRI'), 31, (31, 0, 0, 31, 0, 0, 38, 0), 1., .7), (F0('HOW'), 32, (), 1.1, 1.1), (F0('CAM'), 33, (33, 0, 40, 0, 33, 0, 40, 0), .9, .8), (F0('PAPER'), 33, (), .8, .7), (F0('BLUE'), 26, (), .9, .9), (F0('DOTS'), 34, (34, 46, 41, 46, 34, 46, 41, 46), .8, 1.), (F0('PRN'), 31, (31, 43, 38, 43, 31, 43, 38, 43), 1., 1.), (F0('MANY'), 34, (34, 46, 41, 46, 53, 46, 41, 46), 1.1, 1.1), (F0('CODE'), 38, (38, 50, 45, 50, 53, 50, 45, 50), 1.15, 1.15), (1205, 33, (33, 45, 40, 45, 49, 45, 40, 45), 1.0, 1.1), (F0('TOWER'), 34, (), .7, .7), (F0('WIPED'), 31, (31, 0, 0, 31, 0, 0, 38, 0), .8, .7), (F0('TALK'), 38, (38, 0, 38, 0, 45, 0, 41, 0), 1., .9), (1482, 38, (), .7, .8)]
for i, (q0, root, seq, lv, op) in enumerate(PART):
    q1 = PART[i + 1][0] if i + 1 < len(PART) else END + 30; L = (q1 - q0)/30 + .5; t = T(L); env = np.minimum(1, t/.25)*np.clip((L - t)/.45, 0, 1); lo = root if root > 30 else root + 12
    dr = sum(a_*np.sin(2*np.pi*nota(m_)*(1 + dt)*t + p) for m_, a_, dt, p in ((lo - 12, .5, 0, 0), (lo, .5, .0012, 1), (lo, .4, -.0015, 2), (lo + 7, .26, .001, 3), (lo + 12, .14*op, -.001, 4), (lo + 15, .08*op, .0008, 5))); [add(mu, dr*env*op*lv*(1 + .12*np.sin(2*np.pi*.21*t + k)), Q(q0), .15, p) for k, p in ((0, -.5), (2, .5))]
B = .30
for i in range(int(D/B)):
    tt = i*B; q = tt*30; P_ = [p for p in PART if p[0] <= q + 1][-1]; seq = P_[2]
    if not seq or q > 1482: continue
    m_ = seq[i % 8]
    if m_: add(mu, pb(pizz(m_, .4), 900 + 500*(P_[4] > 1)), tt, (.34 if i % 4 == 0 else .20)*P_[3], .15*(-1)**i); add(mu, pf(branco(.03, i), 5000, 9000)*np.exp(-T(.03)/.006), tt, .010 + .006*(i % 2), .4*(-1)**i)
hit = lambda f=44, d=1.4: room(r6(np.sin(2*np.pi*np.cumsum(f + 60*np.exp(-T(d)/.03))/SR)*np.exp(-T(d)/.35)), 1.4, .25)
for q, v in ((0, .55), (F0('S2'), .32), (F0('S4'), .34), (F0('S5'), .42), (F0('GLOVE'), .30), (F0('WIPE'), .26), (F0('DOOR'), .34), (F0('FRI'), .50), (F0('HOW'), .55), (F0('CAM'), .30), (F0('PRINTS'), .30), (F0('PAPER') + 13, .42), (F0('DOTS'), .40), (F0('PRN'), .55), (F0('MANY'), .30), (F0('CODE'), .34), (1192, .42), (1205, .58), (F0('TOWER'), .45), (F0('WIPED'), .30), (F0('TALK') + 40, .55)): add(mu, hit(), Q(q), v)
ch = lambda q, ns, v, c=2400, d=2.6: [add(mu, room(pb(r6(piano(m_, d)), c), 2.8, .7), Q(q) + k*.012, v, .3*(-1)**k) for k, m_ in enumerate(ns)]
for q, m_, v in ((0, 74, .20), (30, 77, .15), (68, 69, .14), (107, 74, .16), (QS, 73, .18), (190, 70, .15), (221, 69, .16), (F0('GLOVE'), 74, .13), (F0('WIPE'), 77, .13), (F0('DOOR'), 70, .14), (410, 77, .13), (F0('CAM'), 69, .15), (F0('PRINTS'), 73, .15), (F0('MANY'), 70, .12), (990, 74, .12), (1020, 77, .12), (1100, 81, .13), (1127, 77, .13), (1152, 76, .14)): ch(q, (m_,), v)
ch(F0('GHOST') + 8, (62, 69), .13); ch(F0('GHOST') + 38, (65, 74), .11); ch(F0('FRI'), (55, 58, 61), .13, 1500); ch(F0('PAPER') + 13, (57, 64, 69), .12); ch(F0('DOTS'), (70, 77, 82), .12, 3600); ch(F0('FACE'), (68, 74), .11); ch(F0('PRN'), (55, 61, 67), .14, 1700); ch(1192, (69, 74, 77), .13); ch(1205, (69, 73, 79), .15, 3000); ch(F0('TOWER') + 4, (62, 70, 77), .11); ch(F0('TOWER') + 52, (65, 69), .10); ch(F0('WIPED'), (55, 62), .12); ch(F0('TALK') + 40, (50, 57, 61), .15, 1800); ch(1500, (74, 81), .09, 3000, 3.)
rise = r6(prato(1.1, 1.05, 4)); [add(mu, pb(rise, 5200), Q(q) - 1.05, v) for q, v in ((F0('S5'), .045), (F0('HOW'), .05), (F0('DOTS'), .05), (1205, .06), (F0('TALK') + 40, .05))]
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
beep = lambda f=1180, d=.09: r6(np.sin(2*np.pi*f*T(d))*np.minimum(1, T(d)/.01)*np.exp(-T(d)/(d*.55)))
for k in (0, .13): add(fx, beep(), Q(255) + k, .05)
snap = lambda sd: r6(pf(branco(.10, sd), 500, 3200)*np.exp(-T(.10)/.012)); add(fx, room(snap(31), .4, .2), Q(286), .11); wipe = lambda sd, d=.24: r6(pf(branco(d, sd), 700, 3000)*np.sin(np.pi*T(d)/d)**1.5); [add(fx, wipe(40 + i), Q(F0('WIPE')) + .02 + i*.25, .040, .25*(-1)**i) for i in range(6)]
add(fx, r6(pf(branco(.9, 50), 900, 3600)*np.sin(np.pi*T(.9)/.9)**2), Q(F0('DOOR') + 28), .045, .1); [add(fx, room(thud(300 + i, 90, 420, .022), 1.6, .6), Q(F0('GHOST')) + .12 + i*.45, .11*(1 - .15*i), .1*(-1)**i) for i in range(5)]; [add(fx, room(thud(500 + o, 90, 500, .05), 1.3, .55, o), Q(F0('GHOST') + o), .10) for o in (14, 26, 38, 50, 58)]
add(fx, room(key(61), .4, .2), Q(F0('CAM') + 3), .07); add(fx, wipe(62, .3), Q(F0('PAPER')), .06); add(fx, room(thud(63, 120, 900, .03), .5, .2), Q(F0('PAPER') + 12), .14); [add(fx, room(key(70 + i), .3, .2), Q(F0('BLUE') + k), .15) for i, k in enumerate((11, 15))]
hum = lambda L: r6(np.sin(2*np.pi*120*T(L)) + .4*np.sin(2*np.pi*240*T(L)))*np.minimum(1, T(L)/.1)*np.clip((L - T(L))/.3, 0, 1); add(fx, hum(5.2), Q(F0('BLUE') + 15), .020)
def printer_(q, L_, v): tq = T(L_); add(fx, r6(sum(np.sin(2*np.pi*f*tq + .8*np.sin(2*np.pi*9*tq))*a for f, a in ((98, 1), (196, .5), (294, .3), (441, .12))) + .5*pf(branco(L_, 8), 300, 1600))*np.minimum(1, tq/.15)*np.clip((L_ - tq)/.35, 0, 1)*(.75 + .25*np.sign(np.sin(2*np.pi*7.5*tq))), Q(q), v)
printer_(F0('PRN'), 4.7, .060); [add(fx, wipe(80 + i, .32), Q(F0('MANY') + 4 + i*13), .030, .5*(-1)**i) for i in range(8)]
[add(fx, beep(1500, .05), Q(q), .030) for q in range(1100, 1172, 6)]; [(add(fx, room(key(90 + q % 7), .5, .3), Q(q), .15), add(fx, beep(f_, .16), Q(q), .045)) for q, f_ in ((1172, 880), (1192, 988), (1205, 1175))]
[add(fx, beep(f_, .10), Q(F0('TALK') + 40 + 9*i), .060) for i, f_ in enumerate((1180, 1180, 1400))]; printer_(F0('TALK') + 60, 1.5, .060); [add(fx, beep(f_, .12), Q(1518 + 8*i), .050) for i, f_ in enumerate((1180, 1400, 1760))]
sr, v = wavfile.read(A + 'full.wav'); v = v.astype(float)/(32768 if v.dtype == np.int16 else 1); v = resample_poly(v, SR//sr, 1) if SR % sr == 0 else resample_poly(v, SR, sr); v = np.concatenate([np.zeros(1), v]); v = np.pad(v, (0, max(0, N - len(v))))[:N]; v = pa(v, 70); mu, fx = mu[:N], fx[:N]
E_ = smooth(np.abs(v), n(.22)); lim = np.percentile(E_[E_ > .02*E_.max()], 60); on = E_ > .3*lim; rm = lambda x: np.sqrt((x**2).mean() + 1e-12); vl = rm(v[on]); du = 1 - .45*np.clip(E_/lim, 0, 1)
mu *= vl/rm(mu)*db(-10.5)*du[:, None]; fx *= vl/.13*.80*(.55 + .45*du)[:, None]; mix = np.stack([v, v], 1) + mu + fx; k = db(-15. - float(lufs(mix))); mix *= k; mix[-n(.5):] *= np.linspace(1, 0, n(.5))[:, None]; mix = np.tanh(mix/.86)*.86
wavfile.write(A + 'fullmix.wav', SR, (np.clip(mix, -1, 1)*32767).astype(np.int16)); Lv = lambda x, a, b: round(20*np.log10(rm(x[n(a/30):n(b/30)])/vl), 1); print('loudness', round(float(lufs(mix)), 1), 'peak', round(np.abs(mix).max(), 3)); [print(s, 'voice', Lv(v, a, b), 'music', Lv(mu, a, b), 'sounds', Lv(fx, a, b)) for s, (a, b) in SHOTS.items()]
