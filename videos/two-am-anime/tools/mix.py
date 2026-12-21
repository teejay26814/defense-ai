"""All sound except the voice is synthesised here -> assets/mix.wav. Beats match TWOAM in scene.js."""
import numpy as np, wave
SR, END = 48000, 16.0
BUZZ, READ, CAM, CUT, LAP, SHUT = 2.7, 4.9, 6.4, 7.9, 9.15, 12.35
N = int(SR * END); rng = np.random.default_rng(5); out = np.zeros(N)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x))
def norm(x): return x / np.max(np.abs(x))
def put(x, t, v):
    i = int(t * SR); x = x[: max(0, N - i)]; out[i:i + len(x)] += x * v
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
T = np.arange(N) / SR
# rain on the window, plus separate drops
rain = norm(band(rng.standard_normal(N), 500, 5200)); put(rain * (1 + .18 * np.sin(T * .9)), 0, .085)
for t in np.sort(rng.uniform(0, END, 90)):
    n = 1400; put(norm(band(rng.standard_normal(n), 1500, 7000)) * env(n, .0005, .004), t, rng.uniform(.02, .07))
# mains hum: dies with the bulb, so the cut is felt
hum = np.sin(2*np.pi*100*T) + .5*np.sin(2*np.pi*200*T) + .25*np.sin(2*np.pi*300*T)
put(hum * np.where(T < CUT, 1, np.exp(-(T - CUT) / .05)), 0, .022)
fan = norm(band(rng.standard_normal(N), 90, 420)); put(fan * np.where(T < LAP, 1, np.exp(-(T - LAP) / .18)), 0, .05)
# typing, only while his hands move
def keyclick(t, v):
    n = 3600; c = norm(band(rng.standard_normal(n), 900, 5200)) * env(n, .0004, .007) + .6*np.sin(2*np.pi*190*np.arange(n)/SR) * env(n, .001, .014); put(c, t, v)
for a, b in ((.05, .95), (2.05, 2.66)):
    t = a
    while t < b: keyclick(t, rng.uniform(.16, .3)); t += rng.uniform(.085, .19)
# phone on wood: two buzzes
for t0 in (BUZZ, BUZZ + .36):
    n = int(.27 * SR); t = np.arange(n) / SR
    b = np.tanh(2.2 * np.sin(2*np.pi*158*t) * (1 + .4*np.sin(2*np.pi*27*t))) * np.minimum(1, np.minimum(t / .012, (t[-1] - t) / .03)); put(b, t0, .24)
n = int(.6 * SR); t = np.arange(n) / SR
put(np.sin(2*np.pi*1318*t) * env(n, .003, .13) + .7*np.sin(2*np.pi*1760*t) * np.roll(env(n, .003, .16), 0), BUZZ + .16, .13)
# the penny drops: heart beat under a slow rise
def thump(t0, v, f=62, d=.11):
    n = int(.5 * SR); t = np.arange(n) / SR; put(np.sin(2*np.pi*(f*t + 14*(1 - np.exp(-t/.03)) * .1)) * env(n, .004, d), t0, v)
for i, t0 in enumerate((READ + .3, READ + 1.0, CAM + .22, CAM + .84)): thump(t0, .5 + .07*i); thump(t0 + .17, .34 + .05*i, 54)
n = int((CAM - READ) * SR); t = np.arange(n) / n
put(band(rng.standard_normal(n), 300, 2600) * t**3, READ, .16)
thump(CAM + .02, .85, 48, .3)
# lightning on "TODAY"
n = int(2.6 * SR); t = np.arange(n) / SR; r = band(rng.standard_normal(n), 28, 260); r = norm(r * (1 + .8*np.interp(t, np.linspace(0, 2.6, 27), rng.uniform(-1, 1, 27))))
put(r * np.minimum(t/.03, 1) * np.exp(-t/.75), READ + .2, .55); n = int(.35*SR); put(norm(band(rng.standard_normal(n), 400, 5000)) * env(n, .002, .06), READ + .14, .3)
# whoosh into the close-up
n = int(.42 * SR); t = np.arange(n) / n; put(norm(band(rng.standard_normal(n), 500, 4200)) * np.sin(np.pi*t**1.8)**2, CAM - .28, .3)
# power cut: relay clunk + everything winding down
n = int(.09 * SR); put(norm(band(rng.standard_normal(n), 200, 3200)) * env(n, .0005, .016), CUT, .75); thump(CUT, .8, 70, .09)
n = int(.95 * SR); t = np.arange(n) / SR; ph = np.cumsum(230 * np.exp(-t * 2.4) + 26) / SR
put(np.tanh(1.6*np.sin(2*np.pi*ph)) * np.exp(-t / .42), CUT + .02, .2)
# laptop gives up
n = int(.5 * SR); t = np.arange(n) / SR; ph = np.cumsum(880 * np.exp(-t * 5) + 90) / SR
put(np.sin(2*np.pi*ph) * env(n, .004, .15), LAP, .2); n = 2400; put(norm(band(rng.standard_normal(n), 800, 4000)) * env(n, .0005, .006), LAP, .4)
# blinks in the dark
def pop(t0, f=520):
    n = int(.08 * SR); t = np.arange(n) / SR; put(np.sin(2*np.pi*np.cumsum(f + 5200*t)/SR) * env(n, .002, .016), t0, .2)
for b in (9.72, 10.05, 11.5): pop(b)
# last line lands on one soft low note
n = int(2.4 * SR); t = np.arange(n) / SR
put(sum(np.sin(2*np.pi*f*t) * a for f, a in ((98, 1), (146.8, .6), (196, .35))) * np.minimum(t/.05, 1) * np.exp(-t/.8), SHUT + .8, .2)
w = wave.open("assets/abeg.wav"); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
assert w.getframerate() == SR; put(norm(v), 9.3, .85)
out[-int(.4*SR):] *= np.linspace(1, 0, int(.4*SR))
out = np.tanh(out * 1.35); out *= .89 / np.max(np.abs(out))
w = wave.open("assets/mix.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
