"""Sound for the okada chase, all synthesised except the voice -> assets/mix.wav
usage: python3 tools/mix.py CUT2 CUT3 SLOW NOTE VOICE END   (seconds, read off the video)"""
import numpy as np, wave, sys
SR = 48000
CUT2, CUT3, SLOW, NOTE, VOICE, END = map(float, sys.argv[1:7])
N = int(SR * END); rng = np.random.default_rng(11); T = np.arange(N) / SR
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def norm(x): return x / np.max(np.abs(x))
chase, over = np.zeros(N), np.zeros(N)          # chase is muted by the slow motion, over is not
def put(bus, x, t, v):
    i = int(t * SR); x = x[: max(0, N - i)]; bus[i:i + len(x)] += x * v
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def noise(sec, lo, hi): return norm(band(rng.standard_normal(int(sec * SR)), lo, hi))
# rain
chase += norm(band(rng.standard_normal(N), 700, 8000)) * .10
# two engines: hers steady, his climbing until he is alongside
def engine(rpm, growl):
    ph = np.cumsum(rpm) / SR; x = sum(np.sin(2*np.pi*ph*k + k) / k**.8 for k in (1, 2, 3, 4, 6, 8))
    return norm(band(np.tanh(growl * x) * (1 + .25*np.sin(2*np.pi*ph*.5)), 60, 2600))
chase += engine(92 + 14*np.clip(T/CUT2, 0, 1) + 10*np.sin(T*2.1), 1.3) * .17
near = np.interp(T, [0, CUT2, CUT3, CUT3 + .8, END], [.05, .09, .2, .26, .26])
chase += engine(np.interp(T, [0, CUT2, CUT3 + .6, SLOW], [70, 118, 158, 120]), 2.0) * near
# drums: fast 12/8 talking-drum feel, thickening at each cut
def drum(t, f, d, v, bend=.4):
    n = int(.4 * SR); s = np.arange(n) / SR; ph = np.cumsum(f * (1 + bend*np.exp(-s / .03))) / SR
    put(chase, np.sin(2*np.pi*ph) * env(n, .002, d) + .25 * noise(.4, 800, 5000)[:n] * env(n, .0005, .012), t, v)
step, t, i = 60 / 152 / 3, .05, 0
while t < SLOW - .04:
    k = i % 12
    if k in (0, 6): drum(t, 58, .13, .5)
    if k in (2, 3, 5, 8, 10, 11) and (t > CUT2 or k in (3, 8)): drum(t, (190, 240, 165)[k % 3], .06, .2, .7)
    if t > CUT3 and k in (0, 3, 6, 9): drum(t, 95, .08, .25)
    t += step; i += 1
# splash and whooshes on the cuts
for c in (CUT2, CUT3):
    s = noise(.4, 500, 5000); put(chase, s * np.sin(np.pi*np.linspace(0, 1, len(s))**1.7)**2, max(0, c - .26), .28)
s = noise(1.1, 300, 6500); put(chase, s * env(len(s), .05, .3), CUT2 + .45, .34)
# rising tension under the hand in the jacket
n = int((SLOW - CUT3) * SR); s = np.linspace(0, 1, n)
put(chase, np.sin(2*np.pi*np.cumsum(140 + 260*s**2)/SR) * s**2 * (1 + .5*np.sin(2*np.pi*11*s*(SLOW - CUT3))), CUT3, .12)
# slow motion: everything sucked away, heartbeat and single drops remain
chase *= np.interp(T, [0, SLOW, SLOW + .07, NOTE, NOTE + .35, END], [1, 1, .035, .05, .3, .22])
def low(t, f, d, v):
    n = int(.8 * SR); s = np.arange(n) / SR; put(over, np.tanh(3*np.sin(2*np.pi*(f*s + .5*(1 - np.exp(-s/.03))))) * env(n, .004, d), t, v * .5)  # harmonics, so phones can play it
low(SLOW, 44, .3, .8)
t = SLOW + .3
while t < NOTE - .15: low(t, 60, .1, .6); low(t + .17, 52, .09, .42); t += .62
for t in rng.uniform(SLOW + .1, NOTE, 7):
    n = int(.12 * SR); s = np.arange(n) / SR; put(over, np.sin(2*np.pi*np.cumsum(900 + 2600*s)/SR) * env(n, .002, .025), t, .07)
# paper, then the line, then two silly plucks for her face
s = noise(.22, 2500, 9000); put(over, s * (rng.random(len(s)//480 + 1).repeat(480)[:len(s)]) * env(len(s), .01, .09), NOTE, .2)
w = wave.open("assets/voice.wav"); assert w.getframerate() == SR
v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); put(over, norm(v), VOICE, .95)
end = VOICE + len(v) / SR
for dt, f in ((.04, 392), (.2, 311)):
    n = int(.35 * SR); s = np.arange(n) / SR
    if end + dt < END - .1: put(over, (np.sin(2*np.pi*f*s) + .4*np.sin(4*np.pi*f*s)) * env(n, .002, .07), end + dt, .22)
out = chase + over; out[-int(.12*SR):] *= np.linspace(1, 0, int(.12*SR))
out = np.tanh(out * 1.3); out *= .89 / np.max(np.abs(out))
w = wave.open("assets/mix.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("voice ends", round(end, 2))
