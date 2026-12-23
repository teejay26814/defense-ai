"""Cuts the one-take recording into the twelve lines (best match of pauses to the length of each sentence) and lifts the pitch a little by playing it slightly faster (never stretched: stretching doubles the voice like a chorus), evening out lines where she drifts lower.  python cut.py TAKE.wav OUTDIR PITCH"""
import sys, wave, subprocess, numpy as np; from voice import L; import re; SN = [(i, q) for i, l in enumerate(L) for q in re.findall(r"[^.?!]+[.?!]+", l.replace("... ", ". ").replace("Nothing. nothing. nothing.", "Nothing. nothing. nothing.")) if re.search("[a-z]", q)]
w = wave.open(sys.argv[1]); a = np.frombuffer(w.readframes(-1), np.int16); n = 240; x = a/32768; e = np.sqrt((x[:len(x)//n*n].reshape(-1, n)**2).mean(1)) > .010; on = np.where(e)[0]; G = [(on[0], on[0])] + [(p, q) for p, q in zip(on[:-1], on[1:]) if q - p > 9] + [(on[-1], on[-1])]; c = np.concatenate([[0], np.cumsum(e)]); ln = np.array([len(q.strip()) + 3 for _, q in SN], float); ln *= c[-1]/ln.sum()
m, K = len(G), len(SN); cost = np.full((K + 1, m), 1e9); back = np.zeros((K + 1, m), int); cost[0, 0] = 0
for k in range(1, K + 1):
    for j in range(k, m):
        d = np.array([(c[G[j][0]] - c[G[i][1]] - ln[k-1])**2/ln[k-1]/6 for i in range(j)]); v = cost[k-1, :j] + d; i = int(np.argmin(v)); cost[k, j] = v[i] - (min(G[j][1] - G[j][0], 80)*.35 if j < m - 1 else 0); back[k, j] = i
j = m - 1; cuts = [j]
for k in range(K, 0, -1): j = back[k, j]; cuts.append(j)
cuts = cuts[::-1]; base = float(sys.argv[3])
def hum(y):                                                       # her usual pitch in this stretch
    o = []
    for i in range(0, len(y) - 1200, 480):
        q = y[i:i + 1200]; q = q - q.mean()
        if np.sqrt((q**2).mean()) > .03: r = np.correlate(q, q, "full")[1199:]; z = np.argmax(r[48:170]) + 48; o += [24000/z] if r[z] > .45*r[0] else []
    return np.median(o)
mid = hum(x)
ends = [max(j for j, (i, _) in enumerate(SN) if i == k) + 1 for k in range(len(L))]; cuts = [0] + [cuts[j] for j in ends]
for k in range(len(L)):
    s, t = max(0, G[cuts[k]][1] - 8), G[cuts[k + 1]][0] + 14; pit = base*min(1.045, max(.97, (mid/hum(x[s*n:t*n]))**.6)); p = f"{sys.argv[2]}/{k + 1:02d}.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-af", f"asetrate={int(24000*pit)},aresample=24000", p], input=a[s*n:t*n].tobytes(), check=True); print(k + 1, "%.2f-%.2f" % (s*.01, t*.01), "pitch x%.2f" % pit, "pause after %.2f" % ((G[cuts[k+1]][1] - G[cuts[k+1]][0])*.01))
