"""Every sound in the lagoon video, made from numbers.  python sound.py OUT.wav"""
import numpy as np, sys, wave
SR, D = 48000, 8.0; N = int(SR*D); t = np.arange(N)/SR; g = np.random.default_rng(4); out = np.zeros((N, 2))
def put(x, at, vol=1, pan=0):
    i = int(at*SR); x = x[:max(0, N - i)]; out[i:i + len(x), 0] += x*vol*np.cos((pan + 1)*np.pi/4); out[i:i + len(x), 1] += x*vol*np.sin((pan + 1)*np.pi/4)
def band(x, lo, hi): f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(np.fft.rfft(x)/(1 + (lo/np.maximum(f, 1))**4)/(1 + (f/hi)**4), len(x))
def slow(r): n = int(D*r) + 3; return np.interp(t*r, np.arange(n), g.random(n))
for pan in (-.7, .7):                                             # water moving under the houses
    put(band(g.standard_normal(N), 180, 900)*(.25 + slow(1.7)**2), 0, .055, pan); put(band(g.standard_normal(N), 900, 3500)*slow(3)**3, 0, .03, pan)
for _ in range(34):                                                # small drops and laps against the wood
    f = g.uniform(380, 1100); n = int(.12*SR); s = np.arange(n)/SR; put(np.sin(2*np.pi*(f*s + f*2.2*s*s))*np.exp(-s/.022)*np.minimum(s/.003, 1), g.uniform(0, 7.8), g.uniform(.01, .04), g.uniform(-1, 1))
for k, at in enumerate((.0, 3.1, 6.5)):                            # the pole going in and pushing
    n = int(1.5*SR); s = np.arange(n)/SR; put(band(g.standard_normal(n), 250, 1800)*np.minimum(s/.12, 1)*np.exp(-s/.38), at, .16, .25)
    for _ in range(9): f = g.uniform(300, 800); m = int(.1*SR); q = np.arange(m)/SR; put(np.sin(2*np.pi*(f*q + f*3*q*q))*np.exp(-q/.02), at + g.uniform(.05, .7), .035, .25)
for f, pan, r in ((4300, -.8, 2.1), (4720, .6, 2.6), (3900, .1, 1.7)):  # crickets
    put(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*31*t) > .1)*np.clip(np.sin(2*np.pi*r*t + f)*3, 0, 1), 0, .0065, pan)
for on, pan in ((1.62, 0), (1.95, -.3), (2.3, .4), (2.62, -.5), (2.95, .3), (3.3, -.4), (3.62, .6), (3.95, -.7), (4.25, .7), (4.5, -.8)):   # each light: two buzzes, a click, then a hum
    v = .25 + .75*(on - 1.6)/2.9
    for d, L in ((0, .1), (.22, .09), (.42, .16)): n = int(L*SR); s = np.arange(n)/SR; put(np.tanh(3*np.sin(2*np.pi*100*s) + 1.5*np.sin(2*np.pi*300*s))*np.exp(-s/(L*.6)), on + d, .05*v, pan)
    n = int(.05*SR); s = np.arange(n)/SR; put(band(g.standard_normal(n), 900, 6000)*np.exp(-s/.004), on, .22*v, pan)
hum = sum(np.sin(2*np.pi*f*t)*a for f, a in ((100, 1), (200, .4), (300, .22)))*np.interp(t, [1.6, 4.8], [0, 1]); put(hum, 0, .012)
def pluck(f, L=3.2): n = int(L*SR); s = np.arange(n)/SR; return (np.sin(2*np.pi*f*s)*np.exp(-s/1.0) + .35*np.sin(2*np.pi*f*2.0*s)*np.exp(-s/.45) + .16*np.sin(2*np.pi*f*5.4*s)*np.exp(-s/.07))*np.minimum(s/.002, 1)
mel = [(0.35, 293.66), (1.05, 349.23), (1.75, 440.0), (2.45, 523.25), (3.15, 440.0), (3.5, 587.33), (4.2, 698.46), (4.55, 587.33), (4.9, 880.0), (5.6, 698.46), (5.95, 587.33), (6.3, 523.25), (7.0, 587.33)]   # thumb piano
for i, (at, f) in enumerate(mel): x = pluck(f); [put(x, at + d, .075*v, p) for d, v, p in ((0, 1, -.15), (.35, .35, .6), (.7, .18, -.6), (1.05, .09, .4))]
for f, a in ((73.42, .5), (110, .35), (146.83, .35), (220, .18), (293.66, .14), (349.23, .12), (440, .08)):        # warm chord that swells as the lights come on
    for dt, p in ((-.35, -.6), (.35, .6)): put(np.sin(2*np.pi*(f + dt)*t + f)*np.interp(t, [0, 1.6, 4.9, 6.6, 8], [.12, .3, 1, .8, .25]), 0, .055*a, p)
out *= np.interp(t, [0, .15, 7.3, 8], [0, 1, 1, 0])[:, None]; out = np.tanh(out*1.5); out *= .8/np.abs(out).max()
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
