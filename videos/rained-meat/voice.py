"""Lay the narrator's seven phrases on the film's timeline (30 fps). Speech speed is untouched, only silences change."""
import numpy as np, soundfile as sf
x, sr = sf.read('v/A.wav'); x = x if x.ndim == 1 else x.mean(1); w = int(.02*sr); e = np.sqrt(np.convolve(x**2, np.ones(w)/w, 'same')); on = e > .012*np.abs(x).max()*2; I = np.flatnonzero(on); G = np.split(I, np.flatnonzero(np.diff(I) > .38*sr) + 1); P = [(g[0]/sr, g[-1]/sr) for g in G if len(g) > .12*sr]; print([(round(a, 2), round(b, 2)) for a, b in P])
Q = dict(kentucky=64, year=92, woman=146, when=222, guess=1428, vultures=1500, sick=1592); N = 1950; y = np.zeros(int(N/30*sr))
assert len(P) == len(Q)
for (k, q), (a, b) in zip(Q.items(), P):
    a -= .08; b += .16; s = x[max(0, int(a*sr)):int(b*sr)].copy(); n = int(.03*sr); m = int(.08*sr); s[:n] *= np.linspace(0, 1, n); s[-m:] *= np.linspace(1, 0, m); o = int((q/30 - .08)*sr); y[o:o + len(s)] += s; print(k, q, 'to', round(q + (b - a - .24)*30))
y *= .89/np.abs(y).max(); sf.write('v/N.wav', y, sr)
