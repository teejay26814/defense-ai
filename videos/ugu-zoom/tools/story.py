"""When everything happens: her voice, tidied and laid end to end, and how wide the view is at every moment."""
import os, wave, numpy as np; from scipy.interpolate import PchipInterpolator; from voice import L
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; FPS = 30; TEMPO = 1.10; import subprocess
def load(i):                                                      # trim the ends, shorten long silences, speed up a touch
    w = wave.open(f"{HERE}/../voice/{i + 1:02d}.wav"); a = np.frombuffer(w.readframes(-1), np.int16).astype(np.float32)/32768; n = 480; e = np.sqrt((a[:len(a)//n*n].reshape(-1, n)**2).mean(1)); on = np.where(e > .012)[0]; keep = 20 if i == 8 else 13; out = []; q = 0; f = on[0]
    for k in range(on[0], on[-1] + 3): q = 0 if k < len(e) and e[k] > .012 else q + 1; out.append(a[k*n:(k+1)*n]) if q <= keep else None
    a = np.concatenate(out); r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "24000", "-ac", "1", "-i", "-", "-af", f"atempo={TEMPO},highpass=f=90,acompressor=threshold=.12:ratio=2.5:attack=8:release=120:makeup=1.6", "-ar", str(SR), "-f", "f32le", "-"], input=a.tobytes(), capture_output=True, check=True); a = np.frombuffer(r.stdout, np.float32).copy(); a *= .115/np.sqrt((a[np.abs(a) > .02]**2).mean()); return np.tanh(a*1.1)/1.1
V = [load(i) for i in range(12)]; D = [len(a)/SR for a in V]
GAP = [.30, .20, .20, .25, .25, .22, .22, .25, .55, 1.55, .35, 1.5]; t = .35; ST = []
for d, g in zip(D, GAP): ST.append(t); t += d + g
END = t; at = lambda i, f=0.0: ST[i] + D[i]*f
def words(i):                                                     # start time of each word, stepping over the silences
    a = V[i]; n = 480; e = np.sqrt((a[:len(a)//n*n].reshape(-1, n)**2).mean(1)) > .012; c = np.concatenate([[0], np.cumsum(e)])/max(1, e.sum()); ws = L[i].split(); ln = np.cumsum([0] + [len(w) + 1.6 + (2 if w[-1] in ".?!," else 0) for w in ws]); return [(w, ST[i] + np.searchsorted(c, ln[k]/ln[-1])*n/SR) for k, w in enumerate(ws)]
W = [words(i) for i in range(12)]; when = lambda i, w: next(b for a, b in W[i] if a.lower().startswith(w))
BUB = when(0, "enter"); BACK = ST[9] + D[9]*.45; HOME = ST[9] + D[9] + .95; CR = 44/21; SKYT = HOME + CR; EARTH = SKYT + .75   # start of the way back, back at the plant, into the clouds, above the clouds
K = [(0, 2.4), (BUB, 2.15), (at(0, 1), 1.8), (at(1, .22), .42), (at(1, .45), .060), (at(1, 1), .024), (at(2, .35), .0030), (at(2, .62), .00042), (at(2, 1), .00017), (when(3, "one"), 6e-5), (when(3, "wow"), 2.3e-5), (at(3, 1), 1.55e-5), (at(4, .30), 9e-6), (at(4, 1), 3.7e-6), (at(5, .28), 2.4e-6), (at(5, 1), 4.6e-7), (at(6, .06), 2.6e-7), (at(6, .30), 5.2e-9), (at(6, 1), 2.5e-9), (at(7, .45), 9e-10), (at(7, 1), 3.4e-10), (at(8, .13), 1.7e-10), (at(8, .62), 6e-13), (at(8, .80), 4.4e-14), (ST[9], 2.6e-14), (BACK, 2.5e-14), (HOME, 2.4)]
_p = PchipInterpolator([k[0] for k in K], np.log10([k[1] for k in K])); width = lambda t: 10**float(_p(min(t, HOME)))
TRACK = np.zeros(int((END + 2)*SR), np.float32)
for a, s in zip(V, ST): k = int(s*SR); TRACK[k:k + len(a)] += a
if __name__ == "__main__":
    print("length %.1f" % END, "| lines", [round(s, 2) for s in ST], [round(d, 2) for d in D]); print("bubble %.2f back %.2f home %.2f clouds %.2f earth %.2f" % (BUB, BACK, HOME, SKYT, EARTH)); print([(round(a, 2), f"{b:.1e}") for a, b in K]); assert all(b[0] > a[0] for a, b in zip(K, K[1:])), "zoom times out of order"
