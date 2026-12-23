"""Sets the tune of single words, because Nigerian words carry their meaning in high and low tones.
python tones.py IN.wav OUT.wav start end hz [start end hz ...]     each stretch (seconds) is held level at that pitch, with short slides in and out"""
import sys, parselmouth as pm; from parselmouth.praat import call
s = pm.Sound(sys.argv[1]); m = call(s, "To Manipulation", .005, 90, 600); t = call(m, "Extract pitch tier"); n = list(map(float, sys.argv[3:]))
for a, b, hz in zip(n[::3], n[1::3], n[2::3]): call(t, "Remove points between", a, b); [call(t, "Add point", a + (b - a)*k/6, hz*(1 + .012*(1 - abs(k - 3)/3))) for k in range(7)]
call([m, t], "Replace pitch tier"); o = call(m, "Get resynthesis (overlap-add)"); o.save(sys.argv[2], "WAV")
# Line 1 was corrected with:  .66 .82 325  .84 1.08 325  (ugu: high, high)   1.60 1.77 300  1.80 1.92 205  1.95 2.10 215  (mummy will: high, low, middle)
