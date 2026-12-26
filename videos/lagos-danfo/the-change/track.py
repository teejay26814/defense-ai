"""python track.py OUT.wav : the voices in story order with short gaps (preview only)"""
import subprocess, numpy as np, sys, wave
R = 48000; rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'v/{f}.wav', '-ar', str(R), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
LINES = [('N1', .18, 1.95, .5), ('C1', 0, 3.70, .6), ('N1', 2.70, 4.62, .35), ('N1', 4.97, 6.08, .8), ('W1', 0, 9, .05), ('M1', 0, 9, .15), ('C1', 4.62, 6.99, .7), ('N1', 6.86, 8.68, .5), ('k1', 0, 9, .4), ('s1', 0, 9, .6), ('N1', 10.0, 11.1, .7), ('N1', 11.95, 15.08, .3)]
def cut(f, a, b):
    x = rd(f)[int(a*R):int(b*R)].copy(); e = np.sqrt(np.convolve(x*x, np.ones(960)/960, 'same')); i = np.flatnonzero(e > .012*max(1, e.max()/.2)); x = x[max(0, i[0] - 1500):i[-1] + 3500]; n = 400; x[:n] *= np.linspace(0, 1, n); x[-1500:] *= np.linspace(1, 0, 1500); v = np.sqrt(np.mean(x[np.abs(x) > .01]**2)); return x*(.13/v)
if __name__ == '__main__':
    o = [np.zeros(R//5)]
    for f, a, b, g in LINES: x = cut(f, a, b); print(f, round(len(x)/R, 2)); o += [x, np.zeros(int(g*R))]
    x = np.concatenate(o); x = np.tanh(x*1.4)/1.4; x *= .89/np.abs(x).max(); w = wave.open(sys.argv[1], 'wb'); w.setparams((1, 2, R, 0, 'NONE', '')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
