"""Sets the tune of single words, because Nigerian words carry their meaning in high and low tones. Works on the untouched recording, so nothing gets doubled.
python tones.py TAKE.wav OUT.wav  t:hz,t:hz,...  [t:hz,...]     each list is one smooth curve (seconds:pitch); only those stretches are rebuilt, the rest is the original sound"""
import sys, wave, numpy as np, warnings; warnings.filterwarnings("ignore"); import pyworld as pw; from scipy.interpolate import PchipInterpolator
w = wave.open(sys.argv[1]); sr = w.getframerate(); x = np.frombuffer(w.readframes(-1), np.int16).astype(np.float64)/32768; out = x.copy()
for c in sys.argv[3:]:
    k = [tuple(map(float, q.split(":"))) for q in c.split(",")]; a, b = k[0][0], k[-1][0]; o = max(0, int((a - .4)*sr)); y = x[o:int((b + .4)*sr)]; f, t = pw.harvest(y, sr, f0_floor=100, f0_ceil=600, frame_period=2.5); f = pw.stonemask(y, f, t, sr); sp = pw.cheaptrick(y, f, t, sr); ap = pw.d4c(y, f, t, sr); g = t + o/sr; m = (g >= a) & (g <= b); f2 = f.copy(); f2[m & (f > 0)] = PchipInterpolator(*zip(*k))(g[m & (f > 0)])
    z = pw.synthesize(f2, sp, ap, sr, 2.5)[:len(y)]; z = np.pad(z, (0, len(y) - len(z))); i, j = int(a*sr) - o, int(b*sr) - o; r = int(.012*sr); e = np.zeros(len(y)); e[i:j] = 1; e = np.convolve(e, np.hanning(2*r + 1)/np.hanning(2*r + 1).sum(), "same"); z *= np.sqrt((y[i:j]**2).mean()/max(1e-9, (z[i:j]**2).mean())); out[o:o + len(y)] = y*(1 - e) + z*e
w = wave.open(sys.argv[2], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(out, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
# Used on voice/whole-take.wav: .80:250,.90:248,1.0:246,1.17:244 6.77:172,6.91:198,6.98:200,7.14:168,7.31:149 33.16:300,33.24:310,33.38:258,33.46:228,33.58:195 60.01:180,60.08:196,60.13:192,60.27:166,60.40:157
#   ugu = high high; inside = up, down.  "mummy" (mi, do) is NOT edited: any edit there sounded like a chorus.  Its sentence is a natural recording, put in with:
#   python swap.py EDITED.wav ../voice/mummy-sentence.wav TAKE.wav 1.44 3.20 1.68 3.36   and then   python cut.py TAKE.wav ../voice 1.15
