"""Uses real recorded shouts, each take as its own person.  python3 tools/mix_real.py RECORDING.wav TMPDIR
The recording is private and is not kept in this repo."""
import os, subprocess, sys, wave, numpy as np
REC, TMP = os.path.abspath(sys.argv[1]), sys.argv[2]
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); SR = 48000
def load(p, ch=1, af="anull", *cut):
    r = subprocess.run(["ffmpeg", "-v", "error", *cut, "-i", p, "-af", af, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float).reshape(-1, ch).copy()
o = load("up-nepa-v1.mp4", 2); N = len(o); t = np.arange(N) / SR; f = np.fft.rfftfreq(N, 1/SR)
band = 1 / (1 + (300/np.maximum(f, 1))**6) / (1 + (f/6000)**6)
v = np.stack([np.fft.irfft(np.fft.rfft(o[:, c]) * band, N) for c in (0, 1)], 1)
bed = (o - v * np.interp(t, [6.8, 7.0, 9.9, 10.3], [0, .93, .93, 0])[:, None]) * np.interp(t, [6.8, 7.0, 9.7, 10.2], [1, .55, .55, 1])[:, None]
# who: start, PA, end in the recording; pitch; smaller throat (1 = unchanged); tempo; PA in the video; loudness; place
P = {"lead child": (13.78, 14.50, 15.36, 1.05, 1.15, 1.0, 7.76, 1, -.1),
     "girl":       (15.75, 16.51, 17.27, 1.00, 1.12, 1.0, 9.02, 1, .25),
     "boy":        (4.56, 5.37, 6.75, 1.50, 1.20, 1.15, 9.06, .75, -.5),
     "older boy":  (10.84, 11.76, 13.20, 1.75, 1.18, 1.25, 9.00, .7, .65),
     "cracky boy": (7.84, 8.58, 9.80, 1.05, 1.15, 1.1, 9.10, .5, -.8),
     "uncle":      (1.80, 2.58, 3.20, 1.00, 1.00, 1.0, 9.16, .4, .85)}
c = np.zeros((N, 2)); dry = {}
for who, (a, pa, b, pit, thr, tem, at, vol, pan) in P.items():
    af = f"highpass=f=90,asetrate={int(SR*thr)},aresample={SR},rubberband=pitch={pit/thr:.4f}:tempo={tem/thr:.4f}:formant=preserved:transients=crisp" if thr > 1 else "highpass=f=90"
    y = load(REC, 1, af, "-ss", str(a), "-to", str(b))[:, 0]
    e = np.sqrt(np.convolve(y**2, np.ones(2400)/2400, "same")); y *= (np.maximum(e, e.max()*.05) / e.max())**-.35            # even out loud and soft parts
    y /= np.sort(np.abs(y))[-len(y)//200]; y = np.tanh(y * .9); m = int(.08*SR); y[:200] *= np.linspace(0, 1, 200); y[-m:] *= np.linspace(1, 0, m); dry[who] = y
    i = int((at - (pa - a)/tem) * SR); y = y[:N - i]; print(f"{who}: {i/SR:.2f} to {i/SR + len(y)/SR:.2f}")
    c[i:i + len(y), 0] += y * vol * np.cos((pan + 1)*np.pi/4); c[i:i + len(y), 1] += y * vol * np.sin((pan + 1)*np.pi/4)
wet = np.zeros_like(c)
for d, a in ((.029, .13), (.061, .1), (.11, .08), (.19, .06), (.3, .04)): k = int(d*SR); wet[k:] += c[:-k, ::-1] * a
c += wet; c *= np.interp(t, [10.0, 10.35], [1, .25])[:, None]
lead = np.abs(c[int(7*SR):int(8.1*SR)]).max(); late = np.abs(c[int(8.6*SR):]).max(); c *= np.interp(t, [8.1, 8.4], [.75/lead, .85/late])[:, None]
mix = np.tanh((bed + c) * 1.1); mix *= .84 / np.abs(mix).max()
def save(p, x): w = wave.open(p, "wb"); w.setnchannels(x.ndim if x.ndim == 1 else 2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
save(f"{TMP}/m4.wav", mix)
for who, y in dry.items(): save(f"{TMP}/who-{who.replace(' ', '-')}.wav", y * .8)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "up-nepa-v1.mp4", "-i", f"{TMP}/m4.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", "15", "-movflags", "+faststart", "up-nepa-v4.mp4"], check=True)
