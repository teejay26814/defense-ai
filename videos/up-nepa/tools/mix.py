"""Swaps the unclear shout for a crowd of children shouting "Up NEPA!" twice.  python3 tools/mix.py TMPDIR"""
import os, subprocess, sys, wave, numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); SR = 48000; TMP = sys.argv[1]
def load(p, ch):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float).reshape(-1, ch)
o = load("up-nepa-v1.mp4", 2); N = len(o); t = np.arange(N) / SR
# old shout: pull the voice band (350-5000 Hz) right down while the children are on screen, keep drums and sparkle
f = np.fft.rfftfreq(N, 1/SR); band = 1 / (1 + (350/np.maximum(f, 1))**6) / (1 + (f/5000)**6)
v = np.stack([np.fft.irfft(np.fft.rfft(o[:, c]) * band, N) for c in (0, 1)], 1)
g = np.interp(t, [6.95, 7.15, 9.9, 10.3], [0, .92, .92, 0]); bed = o - v * g[:, None]
# file: (start, NEH, PA, end) of the clearest shouts; pitch raise; loudness; place left to right
T = {"1-leda": ([(1.56, 1.83, 2.22, 2.6), (3.18, 3.45, 3.84, 4.15)], 1.06, 1, 0),
     "2-puck": ([(.24, .54, .93, 1.4), (1.62, 1.98, 2.34, 2.9)], 1.36, .28, .55),
     "3-zephyr": ([(.54, .93, 1.35, 2.05), (2.28, 2.67, 3.12, 3.85)], 1.1, .4, .3),
     "4-fenrir": ([(.33, .6, .99, 1.7), (1.83, 2.07, 2.49, 3.3)], 1.34, .26, -.6),
     "5-kore": ([(1.68, 1.98, 2.25, 2.5), (4.56, 4.89, 5.25, 5.6)], 1.1, .32, .8),
     "6-laomedeia": ([(.27, .57, .87, 1.43), (1.44, 1.68, 2.04, 2.75)], 1.03, .42, -.35)}
GAP = .37                                                        # NEH to PA, the same for every child so the words stay clear
def child(name, a, b, tempo, p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", f"voices/{name}.wav", "-af", f"rubberband=pitch={p}:tempo={tempo}:formant=shifted:transients=crisp", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(r, np.float32).astype(float).copy(); m = int(.03*SR); y[:200] *= np.linspace(0, 1, 200); y[-m:] *= np.linspace(1, 0, m); return y / np.abs(y).max()
crowd = np.zeros((N, 2)); J = {"1-leda": 0, "2-puck": .012, "3-zephyr": -.008, "4-fenrir": .018, "5-kore": -.012, "6-laomedeia": .008}
for name, (cuts, pitch, vol, pan) in T.items():
    for beat, neh in enumerate((7.72, 8.95)):
        for copy in range(2):                                   # second copy: the other take, higher and quieter, on the other side
            if copy and name == "1-leda": continue
            a, n, pa, b = cuts[(beat + copy) % 2]; tempo = (pa - n) / GAP
            y = child(name, a, b, tempo, pitch * (1 + .08*copy)); i = int((neh + J[name] + .012*copy - (n - a)/tempo) * SR)
            q = np.clip(pan * (-1 if copy else 1), -1, 1); k = vol * (.4 if copy else 1)
            crowd[i:i + len(y), 0] += y * k * np.cos((q + 1)*np.pi/4); crowd[i:i + len(y), 1] += y * k * np.sin((q + 1)*np.pi/4)
wet = np.zeros_like(crowd)                                       # street echo
for d, a in ((.023, .14), (.047, .1), (.089, .07), (.17, .05)):
    k = int(d*SR); wet[k:] += crowd[:-k, ::-1] * a
crowd += wet; crowd *= .8 / np.abs(crowd).max()
mix = bed * np.interp(t, [7, 7.3, 9.8, 10.2], [1, .5, .5, 1])[:, None] + crowd
pk = np.abs(mix).max(); mix = np.tanh(mix * 1.1) / np.tanh(1.1 * max(pk, 1)) * .93
w = wave.open(f"{TMP}/m.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "up-nepa-v1.mp4", "-i", f"{TMP}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "up-nepa-v2.mp4"], check=True)
