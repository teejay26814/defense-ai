"""Lay the narrator's phrases on the film's timeline (30 fps). Speech is never sped up; only the silences are shortened."""
import numpy as np, soundfile as sf
x, sr = sf.read('v/A.wav'); x = x if x.ndim == 1 else x.mean(1); N = 1881; y = np.zeros(int(N/30*sr))
P = [(1.13, 2.95, 8), (3.43, 6.17, 64), (6.48, 9.41, 147), (10.62, 12.72, 238), (13.37, 15.1, 306), (16.45, 21.24, 383), (22.21, 23.27, 536), (24.09, 25.58, 628), (26.11, 27.19, 680), (28.28, 30.76, 741), (31.8, 34.29, 832), (34.77, 35.41, 915), (36.03, 36.98, 942), (38.54, 41.11, 994), (41.83, 45.63, 1076), (47.34, 48.24, 1200), (48.89, 49.34, 1250), (50.28, 51.35, 1282), (53.61, 54.17, 1372), (55.66, 57.04, 1452), (58.47, 60.91, 1546), (62.01, 63.73, 1632), (66.26, 67.5, 1745), (69.71, 70.79, 1805)]
pa, pb = .10, .20
for i, (a, b, q) in enumerate(P):
    a0 = max(a - pa, (P[i-1][1] + a)/2 if i else 0); b0 = min(b + pb, (b + P[i+1][0])/2 if i < len(P) - 1 else len(x)/sr)
    s = x[int(a0*sr):int(b0*sr)].copy(); n = int(.04*sr); m = int(.09*sr); s[:n] *= np.linspace(0, 1, n); s[-m:] *= np.linspace(1, 0, m); k = int((q/30 - (a - a0))*sr); k = max(k, 0); s = s[:len(y) - k]; y[k:k + len(s)] += s
    if i < len(P) - 1 and q/30 + (b - a) > P[i+1][2]/30 - .03: print('tight', i, round(q/30 + b - a - P[i+1][2]/30, 2))
y *= .89/np.abs(y).max(); sf.write('v/N.wav', y, sr); print(len(y)/sr, 's')
