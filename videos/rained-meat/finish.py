"""finish.py DIR FRAMES OUT : gather frames (kf2 wins over kf), look for glitches, encode with v/mix.wav, all at once."""
import cv2, numpy as np, sys, os, glob, subprocess; from multiprocessing import Pool
D, N, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]; os.chdir(D); sys.path[:0] = ['/root/.2-5d-skill/engine/motor', 'story']; import plano
F = {}
for k in ('kf', 'kf2'):
    for f in glob.glob(f'{k}/*/q*.jpg'): F[int(os.path.basename(f)[1:5])] = f
def rd(q): i = cv2.imread(F[q]); assert i is not None and i.shape == (1920, 1080, 3), q; return cv2.resize(i, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
if __name__ == '__main__':
    miss = [q for q in range(N) if q not in F]; print('missing', miss[:10], len(miss)); assert not miss
    os.makedirs('all', exist_ok=True)
    for q in range(N): p = f'all/q{q:04d}.jpg'; os.path.lexists(p) and os.remove(p); os.symlink('../' + F[q], p)
    e = subprocess.Popen(f'ffmpeg -v error -y -framerate 30 -i all/q%04d.jpg -i v/mix.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t {N/30} {OUT}', shell=True)
    with Pool(2) as p: A = np.array(p.map(rd, range(N), chunksize=40))
    d = np.abs(np.diff(A, axis=0)).mean((1, 2, 3)); cuts = {P['q'][0] for P in plano.CLIPES.values()}
    for q in range(1, N):
        w = [d[k-1] for k in range(max(1, q-6), min(N-1, q+7)) if k not in cuts and k != q]
        if q not in cuts and d[q-1] > 2.6*np.median(w) + .8: print('jump', q, round(float(d[q-1]), 1), round(float(np.median(w)), 1))
    print('dark/flat', [q for q in range(N) if A[q].std() < 12]); print('encode', e.wait()); print(subprocess.run(f'ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of csv=p=0 {OUT}; ls -la {OUT}', shell=True, capture_output=True, text=True).stdout)
