"""python cut.py OUT.mp4 : grades every frame, adds the captions, joins it with the sound."""
import cv2, numpy as np, subprocess, sys, os; from PIL import Image, ImageDraw, ImageFont
B = '/tmp/claude-0/s/858827397796/scratchpad/b3/'; sys.path.insert(0, B + 'src'); from plan2 import *
W, H = 1080, 1920; FT = '/root/.2-5d-skill/engine/motor/fontes/ArchivoBlack-Regular.ttf'
# word times of each recorded piece, moved to where that piece sits in the film
P0 = [float(x.rsplit('[', 1)[1][:-1]) + .10 for x in open(B + 'a/Charon2_t.words').read().split()[1:]]
PC = dict(A=(9.05, [0, .22, .5, 1.46, 1.52, 1.82, 2.06, 2.92, 2.94, 3.46, 3.64, 3.92, 4.12, 4.38, 4.86, 5.62, 5.8, 6.14, 6.62, 6.78, 6.96]), B=(17.05, [0, .26, 1.2, 1.4, 1.74, 2.04, 2.18, 3.02, 3.64, 3.74, 4.02, 4.16, 4.84, 4.96, 5.3, 5.42, 6.48, 6.58, 6.76, 6.96]), C=(25.05, [0, .46, .8, 1.14, 1.56, 1.76, 2.36, 2.38, 2.6, 2.88, 3.16, 4.12, 4.28, 4.58, 4.7, 4.86, 5.5, 5.56, 5.88, 6.72, 7.06, 7.4, 7.74, 8.14, 8.5, 8.68, 8.94, 9.46, 10.32, 10.38, 10.64, 10.74, 11.62, 11.76, 12.52, 12.66, 13.34, 13.46, 14.68, 15.12, 15.98, 16.56]), D=(42.45, [0, .16, .42, .88, 1.38, 1.76, 2.12, 2.32, 2.42] + [x - .59 for x in (3.62, 3.86, 4.18, 5.32, 5.56, 5.78, 6.18, 6.54, 6.88, 7.08)]))
tm = P0 + [o + x for o, l in PC.values() for x in l]
G = ['You catch your', '*boss *stealing.', 'So you type', 'a *letter.', '*No name.', '*No signature.', 'You wait till', '*everyone goes home.', 'Then you', '*print *it.', 'You wear *gloves.', 'You wipe', 'the *keyboard.', 'You slide it', 'under the', "*big *boss's *door.", '*Nobody saw you.', "You're a *ghost.", 'By *Friday,', "they're standing", 'at *your *desk.', '*How?', "It wasn't", 'the *camera.', "It wasn't your", '*fingerprints.', 'It was', 'the *paper.', 'Shine a', '*blue *light on it.', 'See those', 'tiny *yellow *dots?', "You *didn't", 'put them there.', 'The *printer *did.', 'Many colour', '*laser *printers', 'hide them on', '*every *page.', "And they're", 'a *code.', '*Which *printer.', '*What *day.', '*What *time.', '*Tuesday.', '*9:47', 'at *night.', 'And only', '*one *person', 'was still in', 'the building.', 'You wiped', '*everything...', 'except the', '*one *thing', 'that was', '*talking.']; C = []; k = 0
for i, c in enumerate(G): m = len(c.split()); C.append([tm[k], c.split()]); k += m
assert k == len(tm), (k, len(tm)); ends = [min(C[i + 1][0], C[i][0] + 2.2) for i in range(len(C) - 1)] + [49.55]
for i, e in ((9, 8.95), (17, 16.95), (21, 20.62), (27, 24.95), (46, 42.3), (50, 45.35)): ends[i] = min(ends[i], e)
YS = dict(S5=1010, PRINTS=1690, PAPER=1690, CODE=1640, DOTS=1640, CAM=1500, BACK=1010, GHOST=1620)
def cap(ws, s, y):
    f = ImageFont.truetype(FT, int(82*s)); im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); sp = 22*s; L = [d.textlength(w.strip('*').upper(), font=f) for w in ws]; tot = sum(L) + sp*(len(L) - 1)
    if tot > 940: return cap(ws, s*930/tot, y)
    x = (W - tot)/2
    for w, l in zip(ws, L): d.text((x, y), w.strip('*').upper(), font=f, fill=(255, 212, 38) if w[0] == '*' else (255, 255, 255), stroke_width=int(9*s) + 1, stroke_fill=(8, 9, 14), anchor='lm'); x += l + sp
    a = np.asarray(im).astype('f4'); sh = cv2.GaussianBlur(a[..., 3], (0, 0), 14)*.75; return a, sh
# the award on the wall came out too bright to read: print the same picture back onto its paper, seen through the film's own camera
ez = lambda t: (lambda t: t*t*(3 - 2*t))(min(1, max(0, t))); AW = cv2.imread(B + 'out/award.png').astype('f4'); AW = np.clip(AW/np.array([112, 138, 150], 'f4'), .04, 1.25)*np.array([.60, .74, .82], 'f4')
def back(x, q):         # the moment at the printer again, colder and closer: remembered
    k = (q - 1235)/36; z = 1.12 + .10*k; M = np.float32([[z, 0, W/2 - z*W*.50], [0, z, H/2 - z*H*.55]]); x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); g = x.mean(2, keepdims=True); x = (g*.55 + x*.45)*np.array([1.14, 1.02, .90], 'f4'); fl = max(0, 1 - (q - 1235)/5); return x + 150*fl
def award(x, q):
    A0, A1 = SHOTS['S1']; z = ez((q - A0)/(A1 - A0)); mix = lambda a, b: np.array(a)*(1 - z) + np.array(b)*z; p = mix((.34, -.98, 1.12), (.20, -.86, 1.36)); t = mix((-.02, .20, .93), (.02, 1.0, 1.20)); f = (27 + 2.5*z)/36*H
    d = (t - p)/np.linalg.norm(t - p); r = np.cross(d, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, d); P = []
    for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1)): v = np.array((-.62 + sx*.27, 1.662, 1.72 + sz*.18)) - p; P.append((W/2 + f*(v@r)/(v@d), H/2 - f*(v@u)/(v@d)))
    h, w = AW.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(P)); a = cv2.warpPerspective(cv2.GaussianBlur(AW, (0, 0), 1.6), M, (W, H), flags=cv2.INTER_AREA, borderValue=(1, 1, 1)); inn = cv2.warpPerspective(np.ones((h, w), 'f4'), M, (W, H))
    m = inn*np.clip((cv2.GaussianBlur(x, (0, 0), 2).min(2) - 95)/45, 0, 1); m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; return x*(1 - m) + x*a*m
yy, xx = np.mgrid[0:H, 0:W]; vg = (1 - .30*np.clip(((xx/W - .5)/.75)**2 + ((yy/H - .5)/.72)**2 - .25, 0, 1))[..., None].astype('f4'); cache = {}
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', B + 'a/fullmix.wav', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE); miss = []; last = None
for q in (range(END) if len(sys.argv) < 3 else sorted(map(int, sys.argv[2:]))):
    sh = next(s for s, (a, b) in SHOTS.items() if a <= q <= b); f = B + f'out/f/S5/q{q - 1235 + 229:04d}.jpg' if sh == 'BACK' else B + f'out/f/{sh}/q{q:04d}.jpg'; x = cv2.imread(f) if os.path.exists(f) else None
    if x is None: miss.append(q); x = last
    if x is None: continue
    last = x; x = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4).astype('f4'); x = award(x, q) if sh == 'S1' else back(x, q) if sh == 'BACK' else x; x += .45*(x - cv2.GaussianBlur(x, (0, 0), 1.6)); sm = cv2.resize(np.clip(x, 0, 255), (W//4, H//4), interpolation=cv2.INTER_AREA); br = np.clip(sm - 150, 0, None); gl = cv2.resize(cv2.GaussianBlur(br, (0, 0), 7) + .8*cv2.GaussianBlur(br, (0, 0), 24), (W, H)); x = 255 - (255 - np.clip(x, 0, 255))*(255 - np.clip(gl*.42, 0, 255))/255; x *= vg
    t = q/30
    for (a, ws), e in zip(C, ends):
        if a - .03 <= t < e - .03:
            s = 1 + .10*max(0, 1 - (t - a + .03)/.10); s = round(s, 2); y = (420 if 'name' in ws[-1] else 1690) if sh == 'S3' else YS.get(sh, 1560); key = (tuple(ws), s, y)
            if key not in cache: cache[key] = cap(ws, s, y)
            c, hd = cache[key]; x *= (1 - hd/255)[..., None]*1.; al = c[..., 3:]/255; x = x*(1 - al) + c[..., 2::-1]*al
    if q > 1530: x = x*(1 - (q - 1530)/15*.9)
    if len(sys.argv) > 2: cv2.imwrite(f'{B}out/st/{q:04d}.jpg', cv2.resize(np.clip(x, 0, 255).astype('u1'), (300, 533), interpolation=cv2.INTER_AREA)) if str(q) in sys.argv[2:] else 0
    p.stdin.write(np.clip(x, 0, 255).astype('u1').tobytes())
p.stdin.close(); p.wait(); print([(round(a, 2), ' '.join(w)) for a, w in C if a > 8.9][:0]); print('missing frames', miss[:8], len(miss))
