"""Music and sounds, all made here with numpy.  python sound.py VOICE.wav OUT.wav SECONDS"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
MG, FG = .62, .50                            # how loud the music and the sounds sit under the voice
SR = 48000; D = float(sys.argv[3]); N = int(D*SR); R = np.random.default_rng(3); T0 = .35
w = wave.open(sys.argv[1]); v = np.frombuffer(w.readframes(-1), np.int16)/32768; v = v.reshape(-1, w.getnchannels()).mean(1)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, a: sosfilt(butter(2, a, 'low', fs=SR, output='sos'), x)
mus, fx = np.zeros((N, 2)), np.zeros((N, 2)); hz = lambda m: 440*2**((m - 69)/12)
def add(b, x, t, g=1., pan=0.):
    i = int(t*SR); x = x[max(0, -i):]; i = max(0, i); x = x[:N - i]
    if len(x): b[i:i + len(x), 0] += x*g*np.sqrt((1 - pan)/2)*1.41; b[i:i + len(x), 1] += x*g*np.sqrt((1 + pan)/2)*1.41
def env(n, a, r): e = np.ones(n); a, r = int(a*SR), int(r*SR); e[:a] *= np.sin(np.linspace(0, np.pi/2, a))**2; e[-r:] *= np.cos(np.linspace(0, np.pi/2, r))**2; return e
def bell(m, d=2.6): t = np.arange(int(d*SR))/SR; f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.0) + .35*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*3.5) + .12*np.sin(2*np.pi*f*4.1*t)*np.exp(-t*9))*np.minimum(1, t/.004)
def pad(ms, d, a=1.2, r=1.5, bright=900):
    t = np.arange(int(d*SR))/SR; L = np.zeros((len(t), 2))
    for m in ms:
        for k, q in enumerate((-.06, .05, .11)):
            f = hz(m + q); vib = .02*np.sin(2*np.pi*(4.6 + k*.3)*t + k); ph = 2*np.pi*np.cumsum(f*(1 + vib*.12))/SR; s = sum(np.sin(ph*h)/h**1.6 for h in range(1, 7)); L[:, k % 2] += s; L[:, (k + 1) % 2] += .45*s
    L = np.stack([lp(L[:, 0], bright), lp(L[:, 1], bright)], 1)/len(ms)/3; return L*env(len(t), a, r)[:, None]
def addp(p, t, g):
    i = int(t*SR); p = p[:N - i]; mus[i:i + len(p)] += p*g
def noise_(d, a, b): return bp(R.standard_normal(int(d*SR)), a, b)
# 1. Bethlehem: a small music box and a warm chord, then time runs backwards
addp(pad([50, 57, 62, 66], 4.3, .05, .7), 0, .22); tune = [(0, 78), (.5, 76), (1.0, 74), (1.5, 69), (2.0, 71), (2.5, 74), (3.0, 76)]
box = np.zeros(int(4.6*SR))
for t, m in tune: b = bell(m); i = int(t*SR); b = b[:len(box) - i]; box[i:i + len(b)] += b
t = np.arange(len(box))/SR; rate = np.where(t < 2.9, 1, np.maximum(.25, 1 - (t - 2.9)*.62)); pos = np.cumsum(rate); box = np.interp(pos, np.arange(len(box)), box)*np.clip((4.35 - t)/.6, 0, 1); add(mus, box, .05, .17, .1)
rev = (noise_(1.6, 400, 5200)*np.linspace(0, 1, int(1.6*SR))**3); add(fx, rev, 2.62, .35); c = bell(62, 2.2)[::-1]; add(fx, c, 1.98, .12)
for k in range(60): add(fx, noise_(.05, 2500, 9000)*env(int(.05*SR), .004, .03), 3.7 + R.random()*1.0, .10*R.random(), R.uniform(-.8, .8))   # paint soaking into paper
# 2. the garden, and somebody running
addp(pad([38, 45, 53, 57], 8.6, .5, 1.2, 520), 4.1, .34); add(fx, lp(R.standard_normal(int(9*SR)), 500)*env(int(9*SR), 1, 2), 4.1, .035)
for k in range(8): add(fx, noise_(.16, 900, 6500)*env(int(.16*SR), .012, .12), 4.38 + k*.2327*.86, .30*(.75 + .4*R.random()), -.75 + k*.13); add(fx, np.sin(2*np.pi*70*np.arange(int(.1*SR))/SR)*env(int(.1*SR), .003, .09), 4.39 + k*.2, .20, -.7 + k*.12)
add(fx, noise_(.45, 700, 5200)*env(int(.45*SR), .02, .4), 5.82, .34, .2); add(fx, noise_(.3, 1200, 6000)*env(int(.3*SR), .05, .2), 7.52, .16, -.4)
for k in range(4): add(mus, bell([65, 64, 62, 57][k], 3), 5.4 + .75*k, .07, .3*(-1)**k)
# 3. the fruit
tt = np.arange(int(.35*SR))/SR; th = np.sin(2*np.pi*(92*tt - 60*tt**2))*np.exp(-tt*16) + .25*noise_(.35, 300, 2500)*np.exp(-tt*30)
add(fx, noise_(.42, 500, 2600)*np.linspace(0, 1, int(.42*SR))**2, 8.32, .16); add(fx, th, 8.74, .85); add(fx, th, 9.16, .30); add(fx, noise_(.5, 1500, 7000)*np.exp(-np.arange(int(.5*SR))/SR*9), 8.75, .22)
for k in range(5): add(fx, th, 8.98 + k*.233, .26*(1 - .15*k), .8 - .4*k)
# 4. afraid: his heart
def heart(g): x = np.arange(int(.2*SR))/SR; return np.sin(2*np.pi*(56*x - 40*x*x))*np.exp(-x*17)*g
t = 9.75
while t < 14.0: g = .62*min(1, (t - 9.4)/.9)*(1 if t < 12.4 else max(0, (14 - t)/1.6)); add(fx, heart(g), t); add(fx, heart(g*.7), t + .19); t += .64
addp(pad([37, 44, 45], 2.6, .5, .6, 420), 10.0, .30)
# 5. the call: wind in the leaves, then warmth
x = R.standard_normal(int(5.4*SR)); u = np.arange(len(x))/SR; add(fx, bp(x, 350, 3000)*env(len(x), 1.4, 1.6)*(.6 + .4*np.sin(u*1.9)), 12.15, .06, -.4)
addp(pad([50, 57, 62, 66, 69, 76], 4.2, 1.5, 1.2, 1500), 13.5, .42); addp(pad([38, 50], 3.9, 1.2, 1.0, 400), 13.8, .30)
for k, m in enumerate([74, 78, 81, 86, 85, 81]): add(mus, bell(m, 3.2), 15.3 + k*.33, .06, .5*(-1)**k)
from sound2 import more; more(globals())
ir = R.standard_normal((int(2.4*SR), 2))*np.exp(-np.arange(int(2.4*SR))/SR*2.8)[:, None]; ir = np.stack([lp(ir[:, k], 4200) for k in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
wet = lambda x: np.stack([fftconvolve(x[:, k], ir[:, k])[:N] for k in (0, 1)], 1)
vo = np.zeros((N, 2)); q = v[:N - int(T0*SR)]; vo[int(T0*SR):int(T0*SR) + len(q)] = q[:, None]; tm = np.arange(N)/SR
vo *= (1 + .85*np.clip((tm - 74.6)/.2, 0, 1) + .30*((tm > 72.2) & (tm < 73.9)))[:, None]        # "Jesus is alive" is spoken softly
send = .035 + sum(g*np.clip((tm - a)/.1, 0, 1)*np.clip((b - tm)/.1, 0, 1) for a, b, g in ((14.35, 15.7, .30), (57.4, 59.6, .10), (67.0, 69.0, .14), (72.2, 73.9, .28), (74.9, 77.0, .16)))
duck = fftconvolve((np.abs(vo[:, 0]) > .02).astype(float), np.ones(int(.25*SR))/int(.25*SR), 'same'); duck = 1 - .45*np.clip(duck*2, 0, 1)
hush = (1 - .74*np.clip((tm - 72.25)/.12, 0, 1)*np.clip((73.55 - tm)/.35, 0, 1))[:, None]; mus *= hush; fx *= hush     # "He rose!" is said first, then everything bursts in
out = vo*1.0 + wet(vo*send[:, None]) + (mus + .35*wet(mus))*duck[:, None]*MG + (fx + .10*wet(fx))*duck[:, None]*FG; out *= np.clip((D - tm)/1.2, 0, 1)[:, None]*np.clip(tm/.01, 0, 1)[:, None]
db = lambda x: 20*np.log10(np.sqrt((x**2).mean()) + 1e-9); a, b = int(1*SR), int(13*SR); print('voice', round(db(vo[a:b]), 1), 'music+fx', round(db((mus*duck[:, None]*.9 + fx*.8)[a:b]), 1), 'peak', round(np.abs(out).max(), 2)); out = np.tanh(out*1.25)/np.tanh(1.25)*.93
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
bed = (mus + .35*wet(mus))*duck[:, None]*MG + (fx + .10*wet(fx))*duck[:, None]*FG; print('voice/bed per second', ' '.join(f"{db(vo[k*SR:(k+1)*SR]):.0f}/{db(bed[k*SR:(k+1)*SR]):.0f}" for k in range(int(D))))
