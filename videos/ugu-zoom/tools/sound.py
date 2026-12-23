"""Every sound except her voice is made here with maths: morning birds, a hum for each world, wind as we rush, a pop, soft thumb piano.  python sound.py OUT.wav"""
import sys, numpy as np, wave, story as Y; from scipy.signal import butter, sosfilt, fftconvolve
SR = Y.SR; N = int((Y.END + .3)*SR); T = np.arange(N)/SR; r = np.random.default_rng(4); out = np.zeros((N, 2), np.float32)
def add(t, s, g=1, pan=0): i = int(t*SR); n = min(len(s), N - i); (out.__setitem__((slice(i, i + n), 0), out[i:i+n, 0] + s[:n]*g*(1 - max(0, pan))), out.__setitem__((slice(i, i + n), 1), out[i:i+n, 1] + s[:n]*g*(1 + min(0, pan)))) if n > 0 else None
def band(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def fade(a, b, k=.6): return np.clip((T - a)/k, 0, 1)*np.clip((b - T)/k, 0, 1)
f = np.arange(0, N, SR//100); L = np.array([np.log10(Y.width(t)) if t < Y.HOME else np.log10(2.4) + (t - Y.HOME)*2.2 for t in f/SR]); v = np.abs(np.gradient(L, .01)); v = np.convolve(v, np.ones(12)/12, "same"); v[f/SR > Y.SKYT + 1.2] *= .12; V = np.interp(T, f/SR, v); Li = np.interp(T, f/SR, L)
n = [r.standard_normal(N).astype(np.float32) for _ in range(4)]                                   # wind
for ch in (0, 1): out[:, ch] += band(n[ch], 250, 900)*np.clip(V/1.6, 0, 1.6)**1.3*.16 + band(n[ch + 2], 1400, 5200)*np.clip(V/4.5, 0, 1.3)**1.6*.11
day = fade(-1, Y.at(1, .5), 2) + fade(Y.HOME - .3, Y.SKYT, .5)                                    # water and birds outside
out += (band(n[0], 300, 1100)*(1 + .7*np.sin(T*1.9)*np.sin(T*.7))*day*.030)[:, None]
for t in list(np.arange(.2, Y.at(1, .4), .62)) + list(np.arange(Y.HOME, Y.SKYT, .5)):
    q = np.arange(int(.10*SR))/SR; k0 = r.uniform(2600, 4300); [add(t + r.uniform(0, .3) + j*.12, np.sin(2*np.pi*(k0*q + r.uniform(-6000, 6000)*q*q))*np.hanning(len(q)), .022, r.uniform(-.8, .8)) for j in range(r.integers(1, 4))]
ROOT = [(0, 110.0), (Y.ST[3], 98.0), (Y.ST[5], 87.31), (Y.ST[7], 73.42), (Y.ST[8], 55.0), (Y.BACK, 110.0), (Y.ST[10], 130.81)]                  # one low chord for each world
for i, (t, h) in enumerate(ROOT):
    e = ROOT[i + 1][0] if i + 1 < len(ROOT) else Y.END + 1; w = fade(t - .5, e + .5, 1.0)
    for m, g in ((1, .5), (1.5, .26), (2, .24), (2.996, .12), (4.01, .06)): out[:, 0] += np.sin(2*np.pi*h*m*T + .6*np.sin(T*.5 + m))*w*g*.050; out[:, 1] += np.sin(2*np.pi*h*m*1.0025*T + .6*np.sin(T*.43 + m))*w*g*.050
def kal(h, d=1.3): q = np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*h*q)*np.exp(-q*4) + .35*np.sin(2*np.pi*h*2.0*q)*np.exp(-q*8) + .16*np.sin(2*np.pi*h*5.4*q)*np.exp(-q*26))*np.minimum(1, q*500)
PEN = [0, 2, 4, 7, 9, 12, 14, 16]; PAT = [0, 4, 2, 5, 3, 6, 4, 1]; b = 60/104/2; k = 0                     # thumb piano, thinning out as we reach the empty part
for t in np.arange(.35, Y.END - 1.4, b):
    root = [h for a, h in ROOT if a <= t + .01][-1]; deep = Y.at(8, .05) < t < Y.at(8, .66); k += 1
    if deep or Y.BACK < t < Y.HOME or (k % 8 in (3, 6)): continue
    add(t, kal(root*4*2**(PEN[(PAT[k % 8] + (k//16) % 2) % 8]/12)), .050 if k % 4 else .072, .5*np.sin(k*1.7))
q = np.arange(int(.22*SR))/SR; add(Y.BUB, np.sin(2*np.pi*(260*q + 2600*q*q))*np.exp(-q*13)*np.minimum(1, q*300), .26)                       # bubble appears
for t in (Y.when(3, "one") + .15, Y.at(5, .02), Y.at(6, .15)): q = np.arange(int(.5*SR))/SR; add(t, np.sin(2*np.pi*(180*q - 150*q*q))*np.exp(-q*8)*np.minimum(1, q*100), .22)   # soft bump as we pass through a wall
for i in range(3): add(Y.at(8, .16 + .14*i), kal(880*2**(-i/6), 2.5), .06, (-.6, .6, 0)[i])                                       # three lonely notes in the emptiness
def boom(t, g): q = np.arange(int(2.6*SR))/SR; add(t, np.sin(2*np.pi*(52*q + 9*(1 - np.exp(-q*9))))*np.exp(-q*2.0)*np.minimum(1, q*200), g)
boom(Y.at(8, .74), .34); boom(Y.SKYT + .45, .28); boom(Y.BACK, .20)
q = np.arange(int(1.1*SR))/SR; add(Y.at(8, .74) - 1.1, r.standard_normal(len(q))*(q/1.1)**4*.05)                                  # breath in before the centre
for j, s in enumerate((0, 4, 7, 12, 16)): add(Y.SKYT + .5 + j*.07, kal(261.63*2**(s/12), 3), .085, (j - 2)*.3); add(Y.ST[11] + Y.D[11] + .05 + j*.06, kal(261.63*2**(s/12), 2), .08, (j - 2)*.3)
ir = r.standard_normal((int(1.5*SR), 2))*np.exp(-np.arange(int(1.5*SR))/SR*4.2)[:, None]; ir /= np.sqrt((ir**2).sum(0)); wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:N] for c in (0, 1)], 1); mus = out + wet*.22
vo = Y.TRACK[:N]; env = np.convolve(np.abs(vo), np.ones(4800)/4800, "same"); mus *= (1 - .55*np.clip(env/.05, 0, 1))[:, None]           # step back when she talks
room = fftconvolve(vo, ir[:, 0])[:N]*.05*np.clip((-Li - 4)/4, .15, 1); x = mus*1.15 + (vo*1.25 + room)[:, None]; x *= np.clip((Y.END + .1 - T)/.9, 0, 1)[:, None]; x = np.tanh(x*1.05)*.93
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print("sound %.1fs peak %.2f voice/music dB %.1f" % (N/SR, abs(x).max(), 20*np.log10(np.sqrt((vo[env > .03]**2).mean())/np.sqrt((mus[env > .03]**2).mean()))))
