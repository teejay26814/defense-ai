"""Bends the tune of single words gently, because Nigerian words carry their meaning in high and low tones.
python tones.py IN.wav OUT.wav  t:hz,t:hz,...  [t:hz,...]     each list is one smooth curve through those points (seconds:pitch); everything else keeps its own tune"""
import sys, numpy as np, parselmouth as pm; from parselmouth.praat import call; from scipy.interpolate import PchipInterpolator
s = pm.Sound(sys.argv[1]); m = call(s, "To Manipulation", .005, 90, 600); t = call(m, "Extract pitch tier")
for c in sys.argv[3:]:
    k = [tuple(map(float, q.split(":"))) for q in c.split(",")]; a, b = k[0][0], k[-1][0]; f = PchipInterpolator(*zip(*k)); call(t, "Remove points between", a, b); [call(t, "Add point", x, float(f(x))) for x in np.arange(a, b + .001, .01)]
call([m, t], "Replace pitch tier"); call(m, "Get resynthesis (overlap-add)").save(sys.argv[2], "WAV")
# Used on the cut lines:
# 01: .60:384,.68:330,.76:300,.90:300,1.06:292 1.46:242,1.60:250,1.70:272,1.80:255,1.88:225,2.0:215,2.10:195 6.66:204,6.80:236,6.87:238,7.03:200,7.20:176
# 06: .06:385,.14:405,.28:335,.36:295,.46:250
# 11: 1.16:228,1.23:250,1.28:244,1.42:212,1.55:200
