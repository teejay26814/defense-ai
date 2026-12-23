"""Puts one naturally spoken sentence in place of another, matching loudness.  python swap.py TAKE.wav SENTENCE.wav OUT.wav take_from take_to sentence_from sentence_to"""
import sys, wave, numpy as np
rd = lambda p: np.frombuffer(wave.open(p).readframes(-1), np.int16).astype(np.float64)/32768
a, b = rd(sys.argv[1]), rd(sys.argv[2]); t0, t1, s0, s1 = [int(float(q)*24000) for q in sys.argv[4:8]]; s = b[s0:s1].copy(); old = a[t0:t1]; act = lambda x: np.sqrt((x[np.abs(x) > .02]**2).mean()); s *= act(old)/act(s); n = 240; s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); l, r = a[:t0].copy(), a[t1:].copy(); l[-n:] *= np.linspace(1, 0, n); r[:n] *= np.linspace(0, 1, n)
o = np.concatenate([l, s, r]); w = wave.open(sys.argv[3], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((np.clip(o, -1, 1)*32767).astype(np.int16).tobytes()); w.close(); print("length", len(a)/24000, "->", len(o)/24000)
