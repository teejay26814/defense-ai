"""python voice.py TAKE.wav VOICE.wav CUES.js : cut the reading into phrases, place each one in the film, and note when the important words fall"""
import sys, subprocess, json, numpy as np
from scipy.io import wavfile
SR, T, END = 48000, 1.10, 72.6
K = 1.2      # everything is played this much slower than it was drawn: 30 pictures a second become 25, and the voice and sound stretch to match. Times below are drawn times
PITCH = float(sys.argv[4]) if len(sys.argv) > 4 else .95
# start and end in the reading, start in the film
P = [(9.22, 10.62, .60), (11.44, 13.42, 2.22), (14.18, 16.06, 5.08), (17.32, 18.52, 8.25), (19.46, 20.32, 12.18), (21.42, 24.0, 14.85), (25.02, 26.98, 17.65), (27.16, 28.2, 19.53), (28.44, 29.76, 20.62), (31.1, 34.9, 22.5), (35.86, 37.0, 26.25), (37.74, 38.36, 27.71), (39.22, 42.24, 29.08), (43.6, 44.2, 33.15), (44.92, 46.52, 33.97), (47.56, 48.7, 35.8), (49.72, 50.88, 37.75), (52.02, 53.16, 39.33), (53.96, 54.4, 40.83), (55.7, 57.8, 42.45), (58.96, 59.54, 45.6), (60.46, 61.28, 46.55), (62.28, 63.22, 48.0), (64.62, 68.48, 50.5), (68.68, 69.96, 54.44), (70.98, 71.74, 56.28), (72.72, 74.96, 57.63), (76.14, 77.4, 60.7), (78.48, 82.56, 62.55), (83.86, 85.28, 66.97), (86.68, 87.96, 69.07)]
WORD = dict(benin1=22.08, newking=25.38, throne=26.22, head2=27.34, honour=28.58, y1897=31.92, wait=36.72, kept=37.86, ambush=39.55, twelve=45.44, captured=47.72, thousands=52.12, gone=54.05, sold=56.10, theking=59.12, away=61.02, sixty=64.80, bronze=65.96, college1=67.70, y2021=69.04, back=71.38, since=76.18, home2=77.12, nine=80.56, some=84.04, left=87.26)
CUT = dict(benin=14.4, road=22.2, army=32.9, empty=37.6, sold=42.1, king=45.2, college=50.2, back=55.75, wall=60.4)
take, out, cues = sys.argv[1:4]; sr, v = wavfile.read(take); v = v/32768.; vo = np.zeros(int(END*K*SR) + SR)
for a, b, at in P:
    s = v[int(a*sr):int(b*sr)].copy(); f = int(.015*sr); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={T/K}:pitch={PITCH}:pitchq=quality,highpass=f=60,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3300:t=q:w=1.2:g=-3,highshelf=f=5200:g=-7,acompressor=threshold=-20dB:ratio=2:attack=15:release=160:makeup=2', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], input=s.astype(np.float32).tobytes(), capture_output=True).stdout, np.float32); q = y[np.abs(y) > .02]; y = y*np.clip((.14/np.sqrt((q**2).mean()))**.75, .6, 1.8)      # bring his quiet lines up to the others
    i = int(at*K*SR); vo[i:i + len(y)] += y
def film(w): a, b, at = [p for p in P if p[0] - .3 <= w <= p[1]][-1]; return round(at + max(0, w - a)/T, 3)
C = {k: film(w) for k, w in WORD.items()}; vo = vo[:int(END*K*SR)]; act = np.abs(vo) > .02; vo *= .125/np.sqrt((vo[act]**2).mean()); wavfile.write(out, SR, vo.astype(np.float32))
open(cues, 'w').write('// written by voice.py\nexport const C = ' + json.dumps(C) + ';\nexport const CUT = ' + json.dumps(CUT) + ';\nexport const WIPE = [CUT.road, CUT.empty, CUT.sold, CUT.college], END = ' + str(END) + ';\n'); json.dump(dict(C=C, CUT=CUT, END=END, K=K), open(out + '.json', 'w')); print(C, 'peak', np.abs(vo).max().round(2))
