"""The two extreme close-ups of the page (DOTS, CODE), drawn flat and seen through a tilted camera. python code2d.py SHOT FROM TO [STEP] [OUTDIR]"""
import cv2, numpy as np, random, sys, os, math; from PIL import Image, ImageDraw, ImageFont
B = '/tmp/claude-0/s/858827397796/scratchpad/b3/'; sys.path.insert(0, B + 'src'); from plan2 import *; cv2.setNumThreads(2)
SH, Q0, Q1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ST = int(sys.argv[4]) if len(sys.argv) > 4 else 1; OUT = (sys.argv[5] if len(sys.argv) > 5 else B + 'out/f') + f'/{SH}/'; os.makedirs(OUT, exist_ok=True); A0, A1 = SHOTS[SH]; W, H = 1080, 1920
K = 3; PW, PH = 1488, 1500; mono = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; sans = '/root/.2-5d-skill/engine/motor/fontes/ArchivoBlack-Regular.ttf'
im = Image.new('L', (PW*K, PH*K), 255); d = ImageDraw.Draw(im); f = ImageFont.truetype(mono, 66*K); y = 210
for l in ['To the Director,', '', 'Mr Cole is stealing from', 'this company.', '', 'Check the March invoices.', 'All of them.', '', 'I cannot tell you', 'who I am.']: d.text((120*K, y*K), l, font=f, fill=18); y += 104
rng = np.random.default_rng(2); T = np.asarray(im).astype('f4')/255; n1 = cv2.resize(rng.normal(size=(PH*K//4, PW*K//4)).astype('f4'), (PW*K, PH*K), interpolation=cv2.INTER_CUBIC); n2 = cv2.GaussianBlur(rng.normal(size=(PH*K, PW*K)).astype('f4'), (0, 0), 1.2); T = T*(1 + .035*n1 + .10*n2)
random.seed(4); G = [[random.random() < .36 for x in range(8)] for y in range(6)]; s = 78; D = Image.new('L', (PW*K, PH*K), 0); d = ImageDraw.Draw(D); CB = (1, 1)                    # the block of dots we end on
for by in range(0, PH, s*7):
    for bx in range(0, PW, s*9):
        for j, r in enumerate(G):
            for i, v in enumerate(r):
                if v or (j == 0 and i % 2 == 0): x, y, R = bx + i*s + 34, by + j*s + 34, 12.5; d.ellipse(((x - R)*K, (y - R)*K, (x + R)*K, (y + R)*K), fill=255)
D = np.asarray(D).astype('f4')/255; ox, oy = CB[0]*s*9 + 34, CB[1]*s*7 + 34; CC = np.array([ox + 3.5*s, oy + 2.5*s])
ez = lambda t: (lambda t: t*t*(3 - 2*t))(min(1., max(0., t))); mix = lambda a, b, t: np.array(a, float)*(1 - t) + np.array(b, float)*t
def cam(look, dist, pitch, yaw, roll=0, cy=H/2, F=2100):  # page (px) -> screen; pitch 0 = straight down
    p, w = math.radians(pitch), math.radians(yaw); fw = np.array([math.sin(p)*math.sin(w), -math.sin(p)*math.cos(w), -math.cos(p)]); L = np.array([look[0], look[1], 0.]); C = L - fw*dist; up = np.array([0, -1., 0]) + 1e-6; r = np.cross(fw, up); r /= np.linalg.norm(r); r = -r if r[0] < 0 else r; dn = np.cross(fw, r); dn = -dn if dn[1] < 0 else dn; c, s_ = math.cos(math.radians(roll)), math.sin(math.radians(roll)); r, dn = r*c + dn*s_, dn*c - r*s_
    P = np.array([[r[0], r[1], -r@C], [dn[0], dn[1], -dn@C], [fw[0], fw[1], -fw@C]]); return np.array([[F, 0, W/2], [0, F, cy], [0, 0, 1.]])@P
yy, xx = np.mgrid[0:H, 0:W].astype('f4')
def draw(M, dotk, focus, blur):
    Mk = M@np.diag([1/K, 1/K, 1]); A = lambda x, b: cv2.warpPerspective(x, Mk, (W, H), flags=cv2.INTER_AREA if abs(M[0, 0]) < 0 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=b); t, dt = A(T, 0), A(D, 0); c = M@np.array([*focus, 1.]); cx, cy = c[:2]/c[2]; lt = np.exp(-(((xx - cx)/760)**2 + ((yy - cy)/900)**2)); lt = .10 + .95*lt
    x = np.stack([t*lt*250, t*lt*(74 + 50*lt), t*lt*(46 + 46*lt)], -1); de = np.clip((np.abs(yy - cy) - 330)/700, 0, 1)*blur; dt = np.clip(dt*1.15, 0, 1)
    if blur > .5: b = [cv2.GaussianBlur(np.dstack([x, dt*255]), (0, 0), k) for k in (3.5, 9)]; a1, a2 = np.clip(de/3.5, 0, 1)[..., None], np.clip((de - 3.5)/6, 0, 1)[..., None]; q = np.dstack([x, dt*255]); q = q*(1 - a1) + b[0]*a1; q = q*(1 - a2) + b[1]*a2; x, dt = q[..., :3], q[..., 3]/255
    dt = dt*dotk*(.35 + .65*np.clip(lt, 0, 1)); g = cv2.resize(cv2.GaussianBlur(cv2.resize(dt, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H)); x = x*(1 - dt[..., None]) + np.array([24, 206, 255], 'f4')*dt[..., None]; return x + g[..., None]*np.array([0, 70, 120], 'f4')
def scr(M, x, y): p = M@np.array([x, y, 1.]); return p[0]/p[2], p[1]/p[2]
FO = lambda z: ImageFont.truetype(sans, z)
for q in range(Q0, Q1 + 1, ST):
    n = q - A0
    if SH == 'DOTS':
        t = n/(A1 - A0); z = ez(t*.85 + .08); look = mix((700, 560), CC + (0, 10), z); M = cam(look, 1900*(620/1900)**z, 48 - 14*z, 16 - 26*z, 3 - 5*z); x = draw(M, .45 + .55*ez(n/14), look, 9)
    else:
        z = ez(n/34); M = cam(mix(CC + (-60, 40), CC, z), 1180 + 260*z - 40*ez((n - 40)/130), 30*(1 - z), 14*(1 - z), 0, H/2 + 110*z); pulse = 1; x = draw(M, 1, CC, 6*(1 - z)); im = Image.fromarray(np.clip(x, 0, 255).astype('u1')[..., ::-1]).convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); a = ez((n - 16)/14)
        # voice: a code 1072 | printer 1100 | day 1127 | time 1152 | Tuesday 1192 | 9:47 1205
        on = [ez((q - k)/6) for k in (1100, 1127, 1152)]; got = [ez((q - k)/5) for k in (1172, 1192, 1205)]; grp = ((0, 2), (3, 4), (5, 7)); last = max([i for i in range(3) if on[i] > 0] or [-1]); cur = last if got[0] == 0 else max(i for i in range(3) if got[i] > 0)
        if a > 0:
            L, Tp = scr(M, ox - .5*s, oy - .5*s); Rr, Bt = scr(M, ox + 7.5*s, oy + 5.5*s); veil = Image.new('L', (W, H), int(150*a)); dv = ImageDraw.Draw(veil); dv.rounded_rectangle((L - 14, Tp - 14, Rr + 14, Bt + 14), 26, fill=0); im.paste(Image.new('RGBA', (W, H), (4, 7, 26, 255)), (0, 0), veil)
            for i in range(9): X = L + (Rr - L)*i/8; e = ez((n - 16 - i*1.2)/8); d.line((X, Tp, X, Tp + (Bt - Tp)*e), fill=(190, 210, 255, 90), width=2)
            for j in range(7): Y = Tp + (Bt - Tp)*j/6; e = ez((n - 18 - j*1.4)/8); d.line((L, Y, L + (Rr - L)*e, Y), fill=(190, 210, 255, 90), width=2)
            d.rounded_rectangle((L - 14, Tp - 14, Rr + 14, Bt + 14), 26, outline=(255, 255, 255, int(200*a)), width=4)
            for k, (a_, b_) in enumerate(grp):
                if on[k] > 0:
                    x0, x1 = L + (Rr - L)*a_/8, L + (Rr - L)*(b_ + 1)/8; hot = k == cur; d.rounded_rectangle((x0 + 5, Tp + 3, x1 - 5, Bt - 3), 18, outline=(255, 212, 38, int(255*on[k]*(1 if hot else .45))), width=9 if hot else 5, fill=(255, 212, 38, int(34*on[k]*hot)))
                    Y = 212 + k*128; name, val = (('PRINTER', 'No. 4'), ('DAY', 'TUESDAY'), ('TIME', '9:47 PM'))[k]; off = int(26*(1 - on[k])); d.rounded_rectangle((110, Y - 52 + off, 970, Y + 52 + off), 22, fill=(8, 12, 34, int(225*on[k]))); d.text((150, Y + off), name, font=FO(44), fill=(176, 194, 236, int(255*on[k])), anchor='lm')
                    if got[k] > 0: z_ = int(60*(1 + .22*(1 - got[k]))); d.text((930, Y + off), val, font=FO(z_), fill=(255, 212, 38, int(255*got[k])), anchor='rm')
                    else: rr = random.Random(q//2*7 + k); d.text((930, Y + off), ''.join(rr.choice('0123456789') for _ in range(5)), font=FO(60), fill=(255, 255, 255, int(120*on[k])), anchor='rm')
        x = np.asarray(Image.alpha_composite(im, ov).convert('RGB'))[..., ::-1]
    cv2.imwrite(f'{OUT}q{q:04d}.jpg', np.clip(x, 0, 255).astype('u1'), [1, 96])
