"""One child screams "Up NEPAAA!", then the whole street answers.  python3 tools/mix_long.py TMPDIR
cut-*.wav came from the end of the long takes: leda 30.93-32.80, zephyr 27.42-29.82, puck 29.16-30.96, kore 31.71-33.67"""
import os, subprocess, sys, wave, numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); SR = 48000; TMP = sys.argv[1]
def load(p, ch=1, af="anull", *cut):
    r = subprocess.run(["ffmpeg", "-v", "error", *cut, "-i", p, "-af", af, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float).reshape(-1, ch).copy()
o = load("up-nepa-v1.mp4", 2); N = len(o); t = np.arange(N) / SR; f = np.fft.rfftfreq(N, 1/SR)
band = 1 / (1 + (300/np.maximum(f, 1))**6) / (1 + (f/6000)**6)
v = np.stack([np.fft.irfft(np.fft.rfft(o[:, c]) * band, N) for c in (0, 1)], 1)
bed = (o - v * np.interp(t, [6.8, 7.0, 9.9, 10.3], [0, .93, .93, 0])[:, None]) * np.interp(t, [6.8, 7.0, 9.7, 10.2], [1, .5, .5, 1])[:, None]
L = "voices/long/cut-"
# file, start in file, end, NEH in file, pitch, tempo, NEH in the video, loudness, place
P = [(L + "1-leda.wav", 0, 1.87, .51, 1.0, 1.05, 7.36, 1, -.15),
     (L + "4-puck.wav", 0, 1.80, .39, 1.22, 1.0, 8.56, .8, .35), (L + "5-kore.wav", 0, 1.96, .30, 1.08, 1.1, 8.60, .7, -.45), (L + "2-zephyr.wav", 0, 2.40, .39, 1.1, 1.25, 8.66, .6, .65), (L + "1-leda.wav", 0, 1.87, .51, 1.12, 1.1, 8.74, .45, -.8),
     ("voices/6-laomedeia.wav", 1.44, 2.75, .24, 1.03, .85, 8.63, .4, .1), ("voices/3-zephyr.wav", .54, 2.05, .39, 1.18, .95, 8.8, .28, .9), ("voices/2-puck.wav", 1.62, 2.9, .36, 1.4, .9, 8.70, .25, -.6)]
c = np.zeros((N, 2))
for p, a, b, n, pit, tem, neh, vol, pan in P:
    y = load(p, 1, f"rubberband=pitch={pit}:tempo={tem}:transients=crisp", "-ss", str(a), "-to", str(b))[:, 0]
    y /= np.sort(np.abs(y))[-len(y)//200]; y = np.tanh(y * .9); m = int(.12*SR); y[:200] *= np.linspace(0, 1, 200); y[-m:] *= np.linspace(1, 0, m)
    i = int((neh - n/tem) * SR); y = y[:N - i]
    c[i:i + len(y), 0] += y * vol * np.cos((pan + 1)*np.pi/4); c[i:i + len(y), 1] += y * vol * np.sin((pan + 1)*np.pi/4)
wet = np.zeros_like(c)
for d, a in ((.029, .13), (.061, .1), (.11, .08), (.19, .06), (.3, .04)): k = int(d*SR); wet[k:] += c[:-k, ::-1] * a
c += wet; lead = np.abs(c[int(7*SR):int(8.1*SR)]).max(); late = np.abs(c[int(8.25*SR):]).max()
c *= np.interp(t, [8.05, 8.25], [.72/lead, .85/late])[:, None]
mix = np.tanh((bed + c) * 1.1); mix *= .82 / np.abs(mix).max()
w = wave.open(f"{TMP}/m3.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "up-nepa-v1.mp4", "-i", f"{TMP}/m3.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", "15", "-movflags", "+faststart", "up-nepa-v3.mp4"], check=True)
