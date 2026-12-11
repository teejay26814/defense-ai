"""Puts the Commas Studios track under 'The Question' (voice + sound effects + hall ambience kept)."""
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; N = int(SR * 56)
song, sr = sf.read('../ref/commas_audio.wav'); assert sr == SR
base, _ = sf.read('audio_noscore/mix.wav')            # voice, effects, ambience (no score)
vo, _ = sf.read('audio/vo_only.wav')                   # for ducking
def seg(a, b): return song[int(a * SR):int(b * SR)].copy()
def fades(x, fi, fo):
    n = len(x); fi, fo = int(fi * SR), int(fo * SR)
    if fi: x[:fi] *= np.linspace(0, 1, fi)[:, None]
    if fo: x[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return x
music = np.zeros((N, 2))
def put(x, at): i = int(at * SR); n = min(len(x), N - i); music[i:i + n] += x[:n]
# drop (track 9.16) lands on the cut into the product (film 16.6); the hit at 7.2 lands on the tagline
put(fades(seg(1.26, 31.66), .25, .5), 8.7)                 # film 8.70 -> 39.10, fading under the hall
# back in on "Good.", so the track's silence sits after the question and its stinger hits the logo (50.85)
put(fades(seg(32.29, 37.68), .3, 1.5), 47.3)
# duck under the voice
e = signal.lfilter(*signal.butter(1, 6 / (SR / 2), 'low'), np.abs(vo.mean(1)))
w = int(.15 * SR); e = np.convolve(e, np.ones(w) / w, mode='same')
duck = 1 - .62 * np.clip(e / (np.percentile(e[e > .002], 60) + 1e-9), 0, 1)
music *= duck[:, None]
music = music / (np.abs(music).max() + 1e-9) * .62
mix = base * 1.0 + music
mix = mix / (np.abs(mix).max() + 1e-9) * .95
fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
sf.write('audio_commas/mix.wav', mix, SR, subtype='PCM_16'); print('ok')
