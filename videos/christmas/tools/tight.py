"""Joins the two takes, trims long pauses, 7% quicker.  Keeps the pauses that carry the story."""
import wave, numpy as np, subprocess
rd = lambda f: np.frombuffer(wave.open(f).readframes(-1), np.int16)/32768; n = 240
def ff(x, af): r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', '-', '-af', af, '-f', 's16le', '-ar', '48000', '-'], input=(np.clip(x, -1, 1)*32767).astype(np.int16).tobytes(), stdout=subprocess.PIPE, check=True).stdout; return np.frombuffer(r, np.int16)/32768
def trim(x, lims, end=None, tail=30):
    e = np.sqrt((x[:len(x)//n*n].reshape(-1, n)**2).mean(1)); idx = np.where(e > .007)[0]; idx = idx[idx*.01 < (end or 1e9)]; out = []; pos = max(0, idx[0] - 4)
    for p, q in zip(idx[:-1], idx[1:]):
        g = (q - p)*.01; m = p*.01 + g/2; L = next((v for a, b, v in lims if a <= m <= b), .5)
        if g > L + .03: k = int(L*50); s = x[pos*n:(p + k)*n].copy(); f = 120; s[-f:] *= np.linspace(1, 0, f); s[:f] *= np.linspace(0, 1, f); out.append(s); pos = q - k
    s = x[pos*n:(idx[-1] + tail)*n].copy(); s[-240:] *= np.linspace(1, 0, 240); return np.concatenate(out + [s])
C = 'highpass=f=55,equalizer=f=110:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2'
a = trim(rd('v/charon.wav'), ((18.7, 20.8, 1.75), (39.9, 41.4, 1.1), (34.6, 36.3, .8), (4, 5, .32), (6.2, 7.6, .38), (8.7, 10.3, .6), (16.3, 18.1, .95)), 50.7, 55)
b = trim(rd('v/e1.wav'), ((4.2, 5.2, .75), (7.9, 8.7, .5), (11, 12.1, .75), (17, 18.1, .9), (18.5, 19.3, .6), (22.6, 23.9, 1.1), (28, 28.9, .6), (31, 32.4, .8), (34.2, 36.1, 1.5), (37.2, 38.3, .9), (39, 41.7, 1.5)), None, 60)
x = ff(a, 'aresample=48000,rubberband=tempo=1.07:formant=preserved,' + C); y = ff(b, 'aresample=48000,rubberband=tempo=1.09:pitch=0.955:formant=preserved,' + C)
rms = lambda v: np.sqrt((v[np.abs(v) > .02]**2).mean()); y = y*rms(x)/rms(y); print(len(x)/48000, len(y)/48000); z = np.concatenate([x, y]); pk = np.abs(z).max(); z = z*min(1, .95/pk)
w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((z*32767).astype(np.int16).tobytes()); w.close()
