"""python score.py VOICE.wav OUT.wav : every paper sound, drum and string in the film, made from noise and sine waves. VOICE comes from voice.py"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
voice, out = sys.argv[1:3]; J = json.load(open(voice + '.json')); C, CUT = J['C'], J['CUT']; K = J['K']; SR, D = 48000, J['END']*K; N = int(SR*D); R = np.random.default_rng(5); fx = np.zeros((N + SR*4, 2)); mu = np.zeros((N + SR*4, 2))
def bp(x, lo, hi): return sosfilt(butter(2, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x)
# times are the drawn times; add() and the long sounds stretch by K
def add(b, x, t, g=1., pan=0.): i = int(t*K*SR); b[i:i + len(x), 0] += x*g*np.cos((pan + 1)*np.pi/4)*1.41; b[i:i + len(x), 1] += x*g*np.sin((pan + 1)*np.pi/4)*1.41
tt = lambda d: np.arange(int(d*SR))/SR
def slap(g=1., big=0): t = tt(.35); return g*(bp(R.standard_normal(len(t)), 700, 7000)*np.exp(-t*85)*.9 + bp(R.standard_normal(len(t)), 140, 900)*np.exp(-t*38)*1.5 + (.6 + big)*np.sin(2*np.pi*(92 - 30*big)*t)*np.exp(-t*(26 - 9*big)))
def whoosh(d, lo=300, hi=3500): d *= K; t = tt(d); return bp(R.standard_normal(len(t)), lo, hi)*np.sin(np.pi*t/d)**2
def rip(d): # many tiny snaps, getting denser, over a tearing hiss
    d *= K; t = tt(d); x = np.zeros(len(t)); n = int(620*d)
    for k in np.sort(R.random(n)**.8*len(t)).astype(int): m = min(len(t) - k, 150); x[k:k + m] += R.standard_normal(m)*np.exp(-np.arange(m)/(14 + 40*R.random()))*R.random()**2*2.2
    e = np.minimum(1, t/.02)*np.minimum(1, (d - t)/.03)*(.55 + .45*np.sin(np.pi*t/d)); return (bp(x, 900, 13000) + .32*bp(R.standard_normal(len(t)), 1800, 11000) + .5*bp(x, 250, 1400))*e
def ks(m, d=.9, damp=.986): # plucked string
    f = 440*2**((m - 69)/12); p = SR/f; k = int(p); b = np.convolve(R.uniform(-1, 1, k), np.ones(6)/6, 'same'); o = []
    for _ in range(int(d*SR/k) + 1): o.append(b); b = damp*.5*(b + np.roll(b, 1))
    x = np.concatenate(o)[:int(d*SR)]; return x*np.exp(-tt(d)*3.2)[:len(x)]

vo = wavfile.read(voice)[1].astype(float)[:N]
def drum(f=62, d=.9, g=1., tone=.5): t = tt(d); return g*(np.sin(2*np.pi*(f*t + f*.9*(1 - np.exp(-t*28))/28))*np.exp(-t*(3.4/d)) + tone*bp(R.standard_normal(len(t)), 120, 1100)*np.exp(-t*42))
def udu(f, g=1.): t = tt(.5); return g*np.sin(2*np.pi*(f*t + f*.35*(1 - np.exp(-t*12))/12))*np.exp(-t*9)
def tap(g=1.): t = tt(.12); return g*bp(R.standard_normal(len(t)), 1500, 8000)*np.exp(-t*70)
def kal(m, d=1.6): t = tt(d); f = 440*2**((m - 69)/12); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2) + .28*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9) + .12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*20))*np.minimum(1, t/.002)     # thumb piano
def pad(ms, d, g=1., a=.8, r=1.2, bright=5): d, a, r = d*K, a*K, r*K; t = tt(d); x = sum(np.sin(2*np.pi*440*2**((m - 69 + c)/12)*h*t + m*h + .15*np.sin(2*np.pi*4.6*t + m))/h**1.7 for m in ms for h in range(1, bright) for c in (-.05, .05)); return g*x/len(ms)/2*np.clip(np.minimum(t/a, (d - t)/r), 0, 1)
def bell(f=523, d=1.6): t = tt(d); return sum(np.sin(2*np.pi*f*q*t)*np.exp(-t*k)*a for q, k, a in ((1, 2.2, .5), (2.7, 3.4, .3), (5.33, 5, .2), (8.8, 8, .1)))*np.minimum(1, t/.004)
def boom(d=2.6): t = tt(d); return np.sin(2*np.pi*(34*t + 46*(1 - np.exp(-t*9))/9))*np.exp(-t*1.7) + .5*bp(R.standard_normal(len(t)), 60, 420)*np.exp(-t*7)
def letters(ts, g=.42): [add(fx, slap(.8 + .2*R.random()), t, g, -.5 + i/max(1, len(ts) - 1)) for i, t in enumerate(ts)]
def tear(t, d, g=.6, p=0.): add(fx, rip(d), t - .02, g, p)
def wipe(t): add(fx, whoosh(.5, 400, 6500), t - .25, .34, -.3); add(fx, rip(.16), t - .04, .10, .2)

# one: the auction, the price, the rip
add(fx, whoosh(2.4, 200, 1200), .1, .12); letters((1.02, 1.16, 1.50, 1.64)); add(fx, whoosh(.45, 500, 4000), 2.05, .14); add(fx, slap(.7), 2.40, .30); add(fx, slap(.5), 2.55, .22, .3)
t = tt(.3); add(fx, (np.sin(2*np.pi*310*t)*.7 + np.sin(2*np.pi*735*t)*.4)*np.exp(-t*34) + .5*slap(1)[:len(t)], 3.32, .62)      # the hammer
letters([3.64 + .05*i for i in range(6)], .30); add(fx, whoosh(.5, 250, 2500), 4.80, .24); letters((5.28, 5.95, 6.14, 6.70), .36)
add(fx, whoosh(.45, 300, 5000), 8.46, .45); add(fx, slap(1.2, .7), 8.84, .85); add(fx, slap(.5), 9.12, .30, -.5); add(fx, slap(.5), 9.32, .30, .5); add(fx, bell(), 9.55, .085); add(fx, whoosh(.4, 300, 2500), 9.98, .22, .6)
for t, d in ((10.42, .24), (10.74, .24), (11.06, .24), (11.36, .30)): tear(t, d, .48, .5 - (t - 10.42)); add(fx, slap(.5), t, .20)
add(fx, whoosh(.75, 150, 3800), 11.52, .70, -.3); letters([12.54 + .06*k for k in range(6)], .26); add(fx, whoosh(1.6, 120, 2200), 13.5, .60)
B = .30; bass = [38, None, 45, None, 38, 44, 45, None, 36, None, 43, None, 36, 42, 43, None]; top = [None, 62, None, 65, None, None, 64, None, None, 60, None, 63, None, 62, None, 61]
def sneaky(a, b, g0=.20, g1=.34, up=0):
    k, t = 0, a
    while t < b:
        j = k % 16; g = g0 + (g1 - g0)*min(1, (t - a)/5)
        if bass[j]: add(mu, ks(bass[j] + up, .9, .992), t, g*1.2, -.15)
        if top[j]: add(mu, ks(top[j] + up, .5), t + .006*R.random(), g*.75, .3)
        if j in (4, 12): add(mu, tap(.6), t, .05, .2)
        t += B; k += 1
sneaky(2.24, 10.05)
for m, a in ((26, .5), (38, .5), (45, .3), (50, .25)): add(mu, ks(m, 1.6, .997), 13.02, a)

# two: the kingdom. Thumb piano and hand drums, warm
a = CUT['benin']; add(fx, slap(1, .3), a + .86, .5); letters([C['benin1'] - .02 + i*.06 for i in range(5)], .36); add(fx, whoosh(.6, 150, 1500), C['newking'] - .15, .25); add(fx, slap(.6, .4), C['newking'] + .33, .35); add(fx, whoosh(.5, 250, 2200), C['throne'] - .1, .16); add(fx, slap(1.1, .8), C['head2'] + .02, .72); add(fx, bell(392, 2.6), C['head2'] + .06, .13)
E8 = .24; pat = [62, 69, 74, 69, 65, 72, 69, 77, 60, 67, 72, 67, 64, 71, 67, 76]; k = 0; t = a + .85
while t < CUT['road'] - .35:
    add(mu, kal(pat[k % 16]), t, .10 if k % 2 else .15, .35*np.sin(k)); 
    if k % 8 in (0, 3, 6): add(mu, udu(88 if k % 8 else 66), t, .34, -.2)
    if k % 8 in (2, 5, 7): add(mu, tap(), t, .045, .3)
    if k % 16 == 0: add(mu, pad([50, 57, 62, 65] if k % 32 == 0 else [48, 55, 60, 64], 4.0), t, .10)
    t += E8; k += 1

# three: the road. Footsteps and one low note; then nothing
a = CUT['road']; X = C['ambush']; wipe(a); letters([C['y1897'] + i*.1 for i in range(4)], .36); letters([C['wait'] - .04 + i*.07 for i in range(4)], .62); add(fx, boom(1.2), C['wait'], .30); letters([C['kept'] + .5 + i*.12 for i in range(4)], .12)
t = a + .15
while t < X - .1:
    if t < C['wait'] - .05 or t > C['kept'] - .05: add(fx, slap(.35, .3), t, .24, .15*np.sin(t*9)); add(fx, tap(.6), t + .05, .05)
    t += np.pi/9
add(mu, pad([38, 45], C['wait'] - a - .2, 1, 1.5, .1, 7), a + .1, .22); add(mu, pad([38, 44, 45], X - C['kept'] + .1, 1, 1.2, .02, 8), C['kept'] - .1, .34); [add(mu, drum(55, .5, 1, .1), q, .22) for q in np.arange(C['kept'], X - .15, .5)]
tear(X, .34, .78); add(fx, boom(), X, .62); add(fx, slap(1, .8), X + .1, .5); add(fx, whoosh(1.6, 200, 900), X + .3, .12); add(mu, pad([74, 75], 3.0, 1, .8, 1.8, 2), X + .5, .035)

# four: twelve hundred. Every row lands on a drum; snare grows underneath
a = CUT['army']; F = C['captured'] + .22; add(fx, slap(1, .5), a, .5)
for i in range(8): add(fx, slap(.7, .5), a + .36 + i*.17, .30 + .03*i, .5*(-1)**i); add(mu, drum(52, .7), a + .36 + i*.17, .26 + .035*i)
letters([C['twelve'] + i*.07 for i in range(5)], .42); t = a + .36 + 8*.17 + .11; k = 0
while t < CUT['empty'] - .15:
    add(mu, drum(50 if k % 4 else 44, .8), t, .48 if k % 4 == 0 else .28)
    for q, g in ((0, 1), (.12, .45), (.18, .55), (.24, .8), (.36, .5), (.42, .6)): add(mu, bp(R.standard_normal(int(.09*SR)), 900, 7500)*np.exp(-tt(.09)*38), t + q, .10*g, .25)
    t += .48; k += 1
add(mu, pad([38, 39, 45], CUT['empty'] - a, 1, 2.4, .1, 8), a, .30); add(fx, slap(1.2, 1), F + .02, .6); add(fx, boom(1.8), F + .3, .62); add(fx, rip(.4), F, .22)

# five: emptied. Seven rips, then a hole in the sound
a = CUT['empty']; wipe(a); add(fx, slap(1, .6), a + .22, .6); add(fx, slap(.5), a + .44, .25, -.5); add(fx, slap(.5), a + .58, .25, .5); add(mu, pad([38, 45, 50], C['thousands'] - a + .6, 1, .6, 1, 6), a + .1, .20)
for i in range(7): t = C['thousands'] + i*(C['gone'] - C['thousands'])/6 - (.02 if i < 6 else 0); tear(t, .15 if i < 6 else .34, .42 if i < 6 else .85, -.6 + .2*i); add(fx, whoosh(.4, 300, 4500), t, .28, -.6 + .2*i); add(mu, drum(58 - i, .5), t, .30 + (.4 if i == 6 else 0))
add(fx, boom(1.6), C['gone'], .5)

# six: sold. The sneaky strings again
a = CUT['sold']; wipe(a)
for q in (0, 2, 1, 4, 3, 5): t = a + .02 + q*.10; add(fx, whoosh(.3, 500, 3000), t, .12, -.5 + .2*q); add(fx, tap(.8), t + .36, .10, -.5 + .2*q)
for q in range(6): add(fx, slap(1), C['sold'] + q*.17, .40, -.5 + .2*q); add(fx, bell(1560, .5), C['sold'] + q*.17, .035, -.5 + .2*q)
sneaky(a + .3, CUT['king'] - .3, .34, .34)

# seven: the king. Almost nothing: a low bowed note and five plucked ones
a = CUT['king']; add(fx, slap(1, .7), C['theking'], .55); add(fx, whoosh(1.7, 120, 900), C['away'] - .3, .22, .3); add(mu, pad([38, 45, 53], CUT['college'] - a + .4, 1, 1.2, 1.6, 6), a, .20)
for t, m in ((a + .6, 62), (a + 1.6, 60), (a + 2.4, 57), (a + 3.5, 53), (a + 4.05, 50)): add(mu, kal(m, 2.6), t, .17, .2); add(mu, ks(m - 12, 2.2, .997), t, .10, -.2)

# eight: sixty-four years, one leaf at a time
a = CUT['college']; wipe(a); add(fx, slap(.9, .4), a + .36, .4); add(fx, slap(1, .7), C['bronze'] + .03, .5); add(fx, bell(392, 2), C['bronze'] + .05, .07)
for i in range(5): t = C['sixty'] + (C['college1'] - C['sixty'])*i/4; add(fx, slap(.8), t, .34, -.5); 
for i, t in enumerate(np.arange(a + .5, CUT['back'] - .1, .5)): add(fx, tap(1), t, .085 if i % 2 else .13, .4); add(mu, ks([50, 57, 53, 57][i % 4], .9, .993), t, .20, -.1)
add(fx, slap(1.1, .8), C['y2021'], .62)

# nine: home. The thumb piano comes back
a = CUT['back']; letters([a + .12 + i*.07 for i in range(4)], .30); add(fx, whoosh(.75, 200, 3000), a + .15, .36, .4); add(fx, slap(1.2, 1), C['back'], .85); add(fx, bell(), C['back'] + .04, .13); add(fx, slap(.6), C['back'] + .55, .28, -.4); add(fx, slap(.6), C['back'] + .8, .28, .4)
t = C['back'] + .02; k = 0; end = CUT['wall'] + 1.6
while t < end:
    add(mu, kal(pat[k % 16]), t, .11 if k % 2 else .17, .35*np.sin(k))
    if k % 8 in (0, 3, 6): add(mu, udu(88 if k % 8 else 66), t, .34, -.2)
    if k % 16 == 0: add(mu, pad([50, 57, 62, 66], 4.2, 1, .5, 1.4), t, .15)
    t += E8; k += 1

# ten: the wall
for i in range(1, 8): add(fx, slap(.8, .3), C['since'] + (C['home2'] + .2 - C['since'])*i/7, .34, .5*np.sin(i*2)); 
t0 = C['since'] + 1.9; add(mu, pad([38, 45, 50], C['some'] - t0, 1, 2.2, .6, 7), t0, .26); [add(fx, slap(1.1, .9), C['nine'] - .02 + i*.08, .55, -.5 + .33*i) for i in range(4)]; add(fx, boom(2.2), C['nine'], .55); [add(mu, drum(50, .8), q, .30) for q in np.arange(t0 + .2, C['some'] - .2, .72)]
add(fx, whoosh(.6, 250, 2000), C['some'] - .1, .22); L = C['left']; d = L - C['some'] + .3; n = tt(d*K); add(mu, bp(R.standard_normal(len(n)), 90, 700)*(n/d/K)**2.2, C['some'], .55); add(mu, pad([38, 39, 45, 50], d, 1, d*.9, .12, 7), C['some'], .30)
add(fx, boom(3.0), L + .30, .50); add(mu, udu(66), L + .3, .5); add(mu, pad([38, 45, 50, 53], 2.9, 1, .25, 2.0, 5), L + .3, .24); [add(mu, kal(m, 2.8), L + .3 + q*.36, .24 - .02*q, -.3 + .15*q) for q, m in enumerate((74, 69, 65, 62, 50))]

ir = R.standard_normal((int(.5*SR), 2))*np.exp(-tt(.5)*11)[:, None]; fx = fx[:N]; mu = mu[:N]; wet = np.stack([fftconvolve((fx + mu)[:, c], ir[:, c])[:N] for c in (0, 1)], 1); wet *= .20*np.abs(fx).max()/np.abs(wet).max()
from scipy.ndimage import minimum_filter1d, uniform_filter1d
def lim(x, top, ms): w = int(ms*SR/1000)*2 + 1; g = np.minimum(1, top/np.maximum(np.abs(x).max(1), 1e-6)); return x*uniform_filter1d(minimum_filter1d(g, w), w)[:, None]
# the voice leads. Effects may never pass .15, or .042 while he speaks (his own peaks are about .6); music sits under both
from scipy.ndimage import maximum_filter1d
talk = uniform_filter1d((maximum_filter1d(uniform_filter1d(np.abs(vo), 2400), 14400) > .012).astype(float), 7200)[:, None]      # 1 from just before he speaks until just after
bed = lim(fx*.34 + wet*.25, .15, 6)*(1 - .72*talk) + lim(mu*.50, .14, 20)*(1 - .70*talk)
o = vo[:, None]*1.12 + bed; o *= np.clip((D - np.arange(N)/SR)/.5, 0, 1)[:, None]; o = lim(o, .78, 4); wavfile.write(out, SR, (np.clip(o, -.82, .82)*32767).astype(np.int16)); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean()) + 1e-9)
print('voice/bed', ' '.join(f'{i}:{rms(vo[i*SR:(i + 1)*SR]):.0f}/{rms(bed[i*SR:(i + 1)*SR]):.0f}' for i in range(int(D))), 'peak', round(np.abs(o).max(), 2))
