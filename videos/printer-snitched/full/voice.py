"""Joins the five narrator pieces into one even track -> a/full.wav + a/full.words (word, seconds)"""
import numpy as np, soundfile as sf; from scipy.signal import fftconvolve
A = '/tmp/claude-0/s/858827397796/scratchpad/b3/a/'; rd = lambda f: sf.read(A + f)[0]; SR = 24000
def quiet(x, a, b): e = np.convolve(x**2, np.ones(480)/480, 'same'); i = int(a*SR); return i + int(np.argmin(e[i:int(b*SR)]))
ref = rd('Charon2_t.wav'); P = {k: rd(f'p/{k}_t.wav') for k in 'ABCD'}
# "You," slipped into the last piece and is not in the script: take it out at its two quietest points
d = P['D']; i, j = quiet(d, 2.75, 3.10), quiet(d, 3.25, 3.66); print('cut', round(i/SR, 2), round(j/SR, 2)); n = 240; r = np.linspace(0, 1, n); a, b = d[:i].copy(), d[j:].copy(); a[-n:] *= r[::-1]; b[:n] *= r; P['D'] = np.concatenate([a, np.zeros(int(.10*SR)), b])
# same tone everywhere: average spectrum of each piece pulled towards the first one (at most 5 dB)
def spec(x): F = np.abs(np.fft.rfft(np.stack([x[k:k + 2048]*np.hanning(2048) for k in range(0, len(x) - 2048, 1024) if np.abs(x[k:k + 2048]).max() > .08]), axis=1))**2; return F.mean(0)
fr = np.fft.rfftfreq(2048, 1/SR); ed = np.geomspace(90, 11000, 19); oct_ = lambda s: np.array([10*np.log10(s[(fr >= p) & (fr < q)].mean() + 1e-12) if ((fr >= p) & (fr < q)).any() else np.nan for p, q in zip(ed[:-1], ed[1:])]); R = oct_(spec(ref)); R -= np.nanmean(R)
def match(x):
    g = R - (lambda s: s - np.nanmean(s))(oct_(spec(x))); g = np.nan_to_num(np.clip(g, -5, 5)); g = np.convolve(np.pad(g, 1, 'edge'), [.25, .5, .25], 'valid'); c = np.sqrt(ed[:-1]*ed[1:]); X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); X *= 10**(np.interp(np.log(f + 1), np.log(c + 1), g)/20); y = np.fft.irfft(X, len(x)); v = np.abs(y) > .03; return y*np.sqrt((ref[np.abs(ref) > .03]**2).mean()/(y[v]**2).mean())
AT = dict(first=.10, A=9.05, B=17.05, C=25.05, D=42.45); T = np.zeros(int(50.8*SR))
for k, x in [('first', ref)] + [(k, match(P[k])) for k in 'ABCD']: s = int(AT[k]*SR); T[s:s + len(x)] += x; print(k, AT[k], round(AT[k] + len(x)/SR, 2))
# lift words that trail off, softly (at most 6 dB)
e = np.sqrt(np.maximum(fftconvolve(T**2, np.hanning(int(.45*SR))/np.hanning(int(.45*SR)).sum(), 'same'), 0)); tg = np.percentile(e[e > .02], 60); g = np.clip((tg/np.maximum(e, 1e-3))**.6, .8, 2.); g[e < .010] = 1; k = np.hanning(int(.25*SR)); T *= fftconvolve(g, k/k.sum(), 'same'); T = np.tanh(T/np.abs(T).max()*1.15)
T *= .92/np.abs(T).max(); sf.write(A + 'full.wav', T, SR)
