"""python sound.py VOICE_RAW OUT.wav : tighten the voice, then paper sounds and plucked strings made from noise and sine waves"""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR, D = 48000, 14.4; N = int(SR*D); R = np.random.default_rng(5); fx = np.zeros((N + SR*4, 2)); mu = np.zeros((N + SR*4, 2))
def bp(x, lo, hi): return sosfilt(butter(2, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x)
def add(b, x, t, g=1., pan=0.): i = int(t*SR); b[i:i + len(x), 0] += x*g*np.cos((pan + 1)*np.pi/4)*1.41; b[i:i + len(x), 1] += x*g*np.sin((pan + 1)*np.pi/4)*1.41
tt = lambda d: np.arange(int(d*SR))/SR
def slap(g=1., big=0): t = tt(.35); return g*(bp(R.standard_normal(len(t)), 700, 7000)*np.exp(-t*85)*.9 + bp(R.standard_normal(len(t)), 140, 900)*np.exp(-t*38)*1.5 + (.6 + big)*np.sin(2*np.pi*(92 - 30*big)*t)*np.exp(-t*(26 - 9*big)))
def whoosh(d, lo=300, hi=3500): t = tt(d); return bp(R.standard_normal(len(t)), lo, hi)*np.sin(np.pi*t/d)**2
def rip(d): # many tiny snaps, getting denser, over a tearing hiss
    t = tt(d); x = np.zeros(len(t)); n = int(620*d)
    for k in np.sort(R.random(n)**.8*len(t)).astype(int): m = min(len(t) - k, 150); x[k:k + m] += R.standard_normal(m)*np.exp(-np.arange(m)/(14 + 40*R.random()))*R.random()**2*2.2
    e = np.minimum(1, t/.02)*np.minimum(1, (d - t)/.03)*(.55 + .45*np.sin(np.pi*t/d)); return (bp(x, 900, 13000) + .32*bp(R.standard_normal(len(t)), 1800, 11000) + .5*bp(x, 250, 1400))*e
def ks(m, d=.9, damp=.986): # plucked string
    f = 440*2**((m - 69)/12); p = SR/f; k = int(p); b = np.convolve(R.uniform(-1, 1, k), np.ones(6)/6, 'same'); o = []
    for _ in range(int(d*SR/k) + 1): o.append(b); b = damp*.5*(b + np.roll(b, 1))
    x = np.concatenate(o)[:int(d*SR)]; return x*np.exp(-tt(d)*3.2)[:len(x)]
# voice: five phrases with the pauses tightened
raw, out = sys.argv[1:3]; sr, v = wavfile.read(raw); v = v/32768.; seqs = [(.24, 1.99, .60), (2.18, 5.32, 2.22), (5.68, 9.06, 5.20), (9.48, 11.60, 8.40), (12.20, 13.66, 11.98)]; vo = np.zeros(N)
for a, b, at in seqs:
    s = v[int(a*sr):int(b*sr)].copy(); f = int(.012*sr); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'rubberband=tempo=1.15:formant=preserved,highpass=f=70,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=3', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], input=s.astype(np.float32).tobytes(), capture_output=True); y = np.frombuffer(p.stdout, np.float32); i = int(at*SR); y = y[:N - i]; vo[i:i + len(y)] += y; print(at, 'to', round(at + len(y)/SR, 2))
act = np.abs(vo) > .02; vo *= .125/np.sqrt((vo[act]**2).mean())
add(fx, whoosh(2.4, 200, 1200), .1, .12)
for k, t in enumerate((1.02, 1.16, 1.50, 1.64)): add(fx, slap(.8 + .15*R.random()), t, .42, -.4 + .27*k)
add(fx, whoosh(.8, 500, 4000), .95, .07, .7)
for t, p in ((5.52, -.2), (6.62, .1), (6.90, .35), (7.42, -.6)): add(fx, slap(1), t, .46, p)
add(fx, whoosh(.45, 300, 5000), 8.40, .45); add(fx, slap(1.2, .7), 8.78, .85); add(fx, whoosh(.5, 900, 6000), 8.9, .12); add(fx, slap(.5), 9.06, .30, -.5); add(fx, slap(.5), 9.26, .30, .5)
t = tt(1.6); add(fx, sum(np.sin(2*np.pi*f*t)*np.exp(-t*k)*a for f, k, a in ((523, 2.2, .5), (1410, 3.4, .3), (2790, 5, .2), (4610, 8, .1)))*np.minimum(1, t/.004), 9.50, .085)     # a touch of bronze
add(fx, whoosh(.4, 300, 2500), 9.98, .22, .6)
for t, d in ((10.42, .24), (10.74, .24), (11.06, .24), (11.36, .30)): add(fx, rip(d), t - .02, .62, .5 - (t - 10.42)); add(fx, slap(.5), t, .20)
add(fx, whoosh(.75, 150, 3800), 11.52, .75, -.3)
for k in range(6): add(fx, slap(.8), 12.54 + .06*k, .26, -.6 + .24*k)
add(fx, whoosh(.95, 120, 2200)*np.linspace(.3, 1, int(.95*SR)), 13.52, .60)
# sneaky plucked strings: only from "London" on, stopping dead before the rip, back for the last beat
B = .30; bass = [38, None, 45, None, 38, 44, 45, None, 36, None, 43, None, 36, 42, 43, None]; top = [None, 62, None, 65, None, None, 64, None, None, 60, None, 63, None, 62, None, 61]; k = 0; t = 2.24
while t < 10.05: 
    j = k % 16; g = .20 + .14*min(1, (t - 2.2)/5)
    if bass[j]: add(mu, ks(bass[j], .9, .992), t, g*1.2, -.15)
    if top[j]: add(mu, ks(top[j], .5), t + .006*R.random(), g*.75, .3)
    if j in (4, 12): add(mu, bp(R.standard_normal(int(.05*SR)), 3000, 9000)*np.exp(-tt(.05)*90), t, .05, .2)
    t += B; k += 1
for m, a in ((26, .5), (38, .5), (45, .3), (50, .25)): add(mu, ks(m, 1.6, .997), 13.02, a)
ir = R.standard_normal((int(.5*SR), 2))*np.exp(-tt(.5)*11)[:, None]; fx = fx[:N]; mu = mu[:N]; wet = np.stack([fftconvolve((fx + mu)[:, c], ir[:, c])[:N] for c in (0, 1)], 1); wet *= .10*np.abs(fx).max()/np.abs(wet).max()*2
env = np.convolve(np.abs(vo), np.ones(4800)/4800, 'same'); duck = (1 - .45*np.clip(env*14, 0, 1))[:, None]; bed = mu*.85*duck + fx*.62*(1 - .25*np.clip(env*14, 0, 1))[:, None] + wet*.5
o = vo[:, None] + bed; o *= np.clip((D - np.arange(N)/SR)/.12, 0, 1)[:, None]; o = np.tanh(o*1.25)/1.25; wavfile.write(out, SR, (np.clip(o, -1, 1)*32767).astype(np.int16)); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean()) + 1e-9); print('voice/bed', ' '.join(f'{rms(vo[i*SR:(i + 1)*SR]):.0f}/{rms(bed[i*SR:(i + 1)*SR]):.0f}' for i in range(14)), 'peak', round(np.abs(o).max(), 2))
