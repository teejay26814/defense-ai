"""Score, sound effects, voice placement and mix for film4 ("The Question").

usage: python3 sound3.py <vo dir> <out dir>
"""
import sys, os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
DUR = 56.0
N = int(SR * DUR)
rng = np.random.default_rng(7)

VO = {"c_exam": 0.9, "c_stud": 5.9, "n1": 12.5, "n2": 16.9, "n3": 21.7, "n4": 27.6, "n5": 32.9,
      "p_exam": 39.4, "p_stud": 42.6, "p_good": 47.25, "n6": 48.1, "n7": 51.0}
DIALOGUE = {"c_exam", "c_stud", "p_exam", "p_stud", "p_good"}


def T(d): return np.arange(int(SR * d)) / SR
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if 0 <= i < len(buf):
        n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n] * g
def lp(x, hz, o=2): b, a = signal.butter(o, hz / (SR / 2), "low"); return signal.lfilter(b, a, x)
def hp(x, hz, o=2): b, a = signal.butter(o, hz / (SR / 2), "high"); return signal.lfilter(b, a, x)
def bp(x, lo, hi, o=2): b, a = signal.butter(o, [lo / (SR / 2), hi / (SR / 2)], "band"); return signal.lfilter(b, a, x)
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env(n, a, r):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 1.5
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.3
    return e
def reverb(x, secs, wet, tone=6000):
    n = int(SR * secs); t = np.arange(n) / SR
    ir = lp(rng.normal(0, 1, n) * np.exp(-t * 6.9 / secs), tone); ir /= np.sqrt(np.sum(ir ** 2))
    return x * (1 - wet) + signal.fftconvolve(x, ir)[:len(x)] * wet * 1.6


# ---------- instruments
def keys(nn, d=1.6, g=1.0):
    """Soft electric-piano tone: a few harmonics, quick attack, long decay."""
    t = T(d); f = midi(nn)
    x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4)
         + .12 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 7) + .05 * np.sin(2 * np.pi * 7.2 * f * t) * np.exp(-t * 18))
    return x * np.exp(-t * 2.2) * np.minimum(1, t / .004) * g
def pluck(nn, g=1.0):
    t = T(.5); f = midi(nn)
    x = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.4 for k in range(1, 6))
    return lp(x, 3500) * np.exp(-t * 9) * np.minimum(1, t / .002) * g
def pad(notes, d, a=1.2, r=1.5, cut=1800, g=1.0):
    x = np.zeros(int(SR * d)); t = T(d)
    for nn in notes:
        for dt in (-.004, 0, .004):
            f = midi(nn) * (1 + dt)
            x += sum(np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.3)) / k for k in range(1, 7))
    return lp(x, cut) * env(len(x), a, r) / (len(notes) * 3) * g
def sub(nn, d, g=1.0):
    t = T(d); return np.sin(2 * np.pi * midi(nn) * t) * env(len(t), .02, min(.4, d * .5)) * g
def kick(g=1.0):
    t = T(.5); f = 48 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) * g
def clap(g=1.0):
    t = T(.25); n = bp(rng.normal(0, 1, len(t)), 900, 5000)
    e = np.exp(-t * 28) + .6 * np.exp(-np.maximum(t - .012, 0) * 28) * (t > .012)
    return n * e * .6 * g
def shaker(g=1.0):
    t = T(.08); return hp(rng.normal(0, 1, len(t)), 6000) * np.exp(-t * 60) * .35 * g
def tick(f=3000, g=.3):
    t = T(.05); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 170) + hp(rng.normal(0, 1, len(t)), 3500) * np.exp(-t * 300) * .4) * g
def heartbeat(g=1.0):
    def th(f0, d, a):
        t = T(d); return np.sin(2 * np.pi * np.cumsum(f0 + 35 * np.exp(-t * 25)) / SR) * np.exp(-t * 11) * a
    out = np.zeros(int(.6 * SR)); place(out, th(50, .35, 1), 0); place(out, th(46, .35, .7), .2); return out * g
def whoosh(d=.7, lo=300, hi=4500, g=.5):
    n = int(SR * d); x = rng.normal(0, 1, n); out = np.zeros(n)
    for i in range(0, n, 512):
        c = lo + (hi - lo) * np.sin(np.pi * i / n); out[i:i + 512] = bp(x[i:i + 512], c * .6, min(c * 1.6, 20000))
    return out * np.sin(np.pi * np.linspace(0, 1, n)) ** 2 * g
def keyclick(g=.25):
    t = T(.03); return (hp(rng.normal(0, 1, len(t)), 2500) * np.exp(-t * 400) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 300) * .3) * g
def bell(nn, d=2.5, g=.3):
    t = T(d); f = midi(nn)
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 3) + .15 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 6)) * np.exp(-t * 1.5) * np.minimum(1, t / .003) * g
def pop(f=900, g=.25):
    t = T(.09); return np.sin(2 * np.pi * f * t * (1 + .5 * np.exp(-t * 60))) * np.exp(-t * 50) * g
def shimmer(d=1.2, g=.2):
    x = np.zeros(int(SR * d))
    for i, nn in enumerate([84, 88, 91, 96, 100]):
        place(x, bell(nn, d, .2), i * .05)
    return x * g
def riser(d, g=1.0):
    n = int(SR * d); t = np.arange(n) / SR; x = rng.normal(0, 1, n); out = np.zeros(n)
    for i in range(0, n, 480):
        c = 400 + 6000 * (i / n) ** 2; out[i:i + 480] = bp(x[i:i + 480], c * .7, min(c * 1.4, 20000))
    return out * (t / d) ** 2.2 * g


def soft_tap(g=.35):
    """A tactile UI tap: a short low 'thock' with a tiny click on top."""
    t = T(.12)
    thock = np.sin(2 * np.pi * np.cumsum(180 + 120 * np.exp(-t * 60)) / SR) * np.exp(-t * 38)
    tick_ = hp(rng.normal(0, 1, len(t)), 3000) * np.exp(-t * 500) * .25
    return (thock + tick_) * g
def sub_thump(g=.6):
    """A deep, soft hit you feel more than hear."""
    t = T(1.2); f = 42 + 30 * np.exp(-t * 14)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2) * np.minimum(1, t / .006) * g
def rev_swell(notes, d=.7, g=.3):
    """The score's own chord, reversed, swelling into the cut - musical, not noise."""
    x = pad(notes, d + .4, a=.01, r=d, cut=2600, g=1.0)
    x = x[::-1][-int(d * SR):]
    return x * np.linspace(0, 1, len(x)) ** 2 * g
def paper_flick(g=.3):
    """A card turning over: two quick, bright paper ticks."""
    out = np.zeros(int(.16 * SR))
    for at, a in ((0, 1.0), (.055, .6)):
        t = T(.06); n = bp(rng.normal(0, 1, len(t)), 1800, 7000) * np.exp(-t * 90) * a
        place(out, n, at)
    return out * g

# ---------- score
music = np.zeros(N)
# cold open: room tone, clock, a low drone, a heartbeat under the stumble
room = lp(rng.normal(0, 1, int(SR * 8.9)), 500) * .05
room *= env(len(room), .8, .3); place(music, room, 0)
for k in range(9): place(music, tick(2600 if k % 2 else 3100, .12), .5 + k)
place(music, sub(29, 8.6, .35) * env(int(SR * 8.6), 2.5, .4), .1)
for k in range(3): place(music, heartbeat(.55 + .1 * k), 5.9 + k * .9)
# into white: a soft open chord
place(music, pad([65, 69, 72, 76], 2.8, a=.05, r=2.2, cut=4000, g=.9), 8.7)
place(music, bell(84, 3, .18), 8.75); place(music, bell(91, 3, .1), 8.9)

# main: F major, 100 bpm (beat .6 s, bar 2.4 s): Fmaj7, Am7, Dm7, Bbmaj7
BEAT, BAR = .6, 2.4
PROG = [([53, 57, 60, 64], 41), ([57, 60, 64, 67], 45), ([50, 53, 57, 60], 38), ([46, 50, 53, 57], 34)]
start, end = 11.2, 38.75
t0, bi = start, 0
while t0 < end - .05:
    chord, root = PROG[bi % 4]; d = min(BAR, end - t0)
    place(music, pad([n + 12 for n in chord], d + .8, a=.4, r=.8, cut=2200, g=.55), t0)
    # arpeggio in eighths
    for e in range(8):
        te = t0 + e * BEAT / 2
        if te >= end: break
        nn = chord[[0, 2, 1, 3, 2, 1, 3, 1][e]] + 24
        place(music, pluck(nn, .32 if e % 2 else .45), te)
    if t0 >= 16.55:   # drums once the product starts
        place(music, sub(root, d, .55), t0)
        for b in range(4):
            tb = t0 + b * BEAT
            if tb >= end: break
            if b in (0, 2): place(music, kick(.75), tb)
            if b in (1, 3): place(music, clap(.38), tb)
            for h in (0, .3): place(music, shaker(.6 if h else .35), tb + h)
    else:
        place(music, keys(chord[0] + 12, 2.2, .25), t0)
    t0 += BAR; bi += 1
place(music, riser(1.5, .35), 16.6 - 1.5)
music[int((end - .3) * SR):int(end * SR)] *= np.linspace(1, 0, int(.3 * SR))
# payoff: the room again, then warmth on "Good."
room2 = lp(rng.normal(0, 1, int(SR * 8.6)), 500) * .04
room2 *= env(len(room2), .6, .4); place(music, room2, 39.1)
place(music, pad([53, 57, 60, 65, 69], 9.0, a=.6, r=3.5, cut=2600, g=1.0), 47.2)
place(music, sub(41, 8.5, .45), 47.25)
for i, nn in enumerate([77, 81, 84]): place(music, keys(nn, 3.0, .35), 47.3 + i * .18)
# end card: final chord rings out
place(music, pad([53, 57, 60, 64, 69], 5.0, a=.05, r=3.5, cut=3200, g=.8), 50.8)
for i, nn in enumerate([65, 69, 72, 76, 81]): place(music, keys(nn, 4.0, .3), 50.85 + i * .07)
if os.environ.get("NO_SCORE"):
    keep = np.zeros(N)
    keep[:int(8.7 * SR)] = 1; keep[int(39.0 * SR):int(47.2 * SR)] = 1    # cold-open and payoff ambience only
    music *= keep
music = reverb(music, 2.6, .28)

# ---------- sound effects
fx = np.zeros(N)
place(fx, rev_swell([65, 69, 72, 76], .7, .35), 8.0); place(fx, sub_thump(.55), 8.7)
place(fx, shimmer(1.4, .9), 12.35); place(fx, sub(29, 1.2, .5) * np.exp(-T(1.2) * 3), 12.35)
for at in (16.95, 21.55, 27.75, 32.9): place(fx, soft_tap(.4), at)
for i in range(5): place(fx, pop(800 + 70 * i, .22), 18.0 + i * .28)
place(fx, bell(88, 1.5, .12), 19.6)
Q = 'Why did I choose purposive sampling?'
for i, ch in enumerate(Q):
    if ch != ' ': place(fx, keyclick(.2 + .06 * rng.random()), 21.75 + 1.6 * i / len(Q) + rng.normal(0, .006))
place(fx, keyclick(.45), 23.45); place(fx, pop(500, .2), 23.46)
place(fx, shimmer(1.3, .35), 23.95)
place(fx, bell(93, 1.6, .22), 26.3)
place(fx, paper_flick(.45), 28.95)
place(fx, bell(84, 1.4, .25), 30.45); place(fx, bell(91, 1.4, .2), 30.55)
place(fx, pop(1100, .28), 31.25)
place(fx, tick(2200, .2), 34.45)
place(fx, soft_tap(.3), 36.4)
for i, nn in enumerate([84, 88, 91, 96]): place(fx, bell(nn, 2.0, .16), 36.75 + i * .09)
place(fx, rev_swell([53, 57, 60, 65], .6, .3), 47.3); place(fx, sub_thump(.5), 47.9)
place(fx, shimmer(1.6, .7), 50.85)
place(fx, sub_thump(.4), 38.8)
fx = reverb(fx, 1.6, .2)

# ---------- voice
VD = sys.argv[1]
dialogue = np.zeros(N); narr = np.zeros(N)
for name, at in VO.items():
    x, sr = sf.read(os.path.join(VD, name + ".wav"))
    if x.ndim > 1: x = x.mean(1)
    x = signal.resample_poly(x, SR, sr)
    x = hp(x, 75); x = x / (np.abs(x).max() + 1e-9)
    place(dialogue if name in DIALOGUE else narr, x, at)
# the hall: a short room on the dialogue; a touch of air on the narrator
dialogue = reverb(dialogue, .9, .2, 5000)
narr = reverb(narr, .5, .06, 8000)
def comp(x, thr=.25, ratio=3.0):
    e = lp(np.abs(x), 30, 1) + 1e-6
    gain = np.where(e > thr, (thr + (e - thr) / ratio) / e, 1.0)
    return x * gain
vo = comp(dialogue) * .95 + comp(narr) * 1.0

# ---------- mix
e = lp(np.abs(vo), 6, 1); w = int(.15 * SR); e = np.convolve(e, np.ones(w) / w, mode="same")
duck = 1 - .55 * np.clip(e / (np.percentile(e[e > .002], 60) + 1e-9), 0, 1)
def nz(x, pk): return x / (np.abs(x).max() + 1e-9) * pk
music = nz(music, .5 if not os.environ.get("NO_SCORE") else .38) * duck; fx = nz(fx, .42) * (1 - .3 * (1 - duck)); vo = nz(vo, .92)
bed = music + fx; d = int(.012 * SR)
L = vo + bed * .92 + np.concatenate([np.zeros(d), bed[:-d]]) * .1
R = vo + bed * .92 - np.concatenate([np.zeros(d), bed[:-d]]) * .1
fade = np.ones(N); fade[-int(1.2 * SR):] = np.linspace(1, 0, int(1.2 * SR))
st = np.stack([L * fade, R * fade], 1); st = st / (np.abs(st).max() + 1e-9) * .95
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
sf.write(os.path.join(OUT, "mix.wav"), st, SR, subtype="PCM_16")
sf.write(os.path.join(OUT, "vo_only.wav"), np.stack([vo, vo], 1) / (np.abs(vo).max() + 1e-9) * .9, SR, subtype="PCM_16")
print("wrote", OUT)
