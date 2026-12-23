"""Joins the pictures into one unbroken zoom and draws the girl, captions and scale bar on top.
python film.py PICTURES OUT.mp4 WIDTH [--part i n] [--at t1 t2 ... (saves stills into the folder OUT)]   or   python film.py PICTURES FOLDER WIDTH --save (keeps finished pictures, which can be used as PICTURES later)"""
import sys, os, glob, math, subprocess, numpy as np, cv2, cairo; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../../lagoon/tools")]
import story as Y; from story import FPS; from girl import girl, bubble; from grade import read
PIC, OUT, W0 = sys.argv[1], sys.argv[2], int(sys.argv[3]); H0 = W0*16//9; cv2.setNumThreads(1); ss = lambda x, a, b: (lambda q: q*q*(3 - 2*q))(min(1, max(0, (x - a)/(b - a)))); lg = math.log10
def tone(x, up=0, e=1.0, sat=1.08):
    k = x.shape[1]/540; hi = np.minimum(np.maximum(x - .8, 0), 8); x = (x + cv2.GaussianBlur(hi, (0, 0), 4*k)*.12 + cv2.GaussianBlur(hi, (0, 0), 22*k)*.07)*e; l = x @ np.array([.0722, .7152, .2126], np.float32)
    if up: m = np.exp(.6*cv2.GaussianBlur(np.log(l + .004), (0, 0), 14*k) + .4*cv2.GaussianBlur(np.log(l + .004), (0, 0), 3*k)); g = 1 + up/(1 + (m/.075)**1.5); x = x*g[..., None]; l = l*g
    x = np.maximum(l[..., None] + (x - l[..., None])*sat, 0); x = x*(2.51*x + .03)/(x*(2.43*x + .59) + .14); return np.clip(x, 0, 1).astype(np.float32)**(1/2.2)
KIND = {"plant": (1, 1.9, 1.35), "skin": (1e-3, 1.9, 1.35), "cell": (4e-7, 0, 1.1), "chloro": (4e-7, 0, 1.05), "membrane": (1e-9, 0, .92), "nucleus": (1e-15, 0, 1.1), "earth": (1e6, .5, 1.5)}   # metres per unit, shadow lift, brightness
_c = {}
def pic(p):                                                       # keep only the last few pictures in memory
    if p not in _c:
        k = os.path.basename(p).split("_")[0]; q = KIND.get(k, KIND["plant"]); _c[p] = cv2.imread(p).astype(np.float32)/255 if p.endswith(".jpg") else tone(read(p), *q[1:])   # .jpg = already finished with "save"
        while len(_c) > 14: _c.pop(next(iter(_c)))
    else: _c[p] = _c.pop(p)
    return _c[p]
SETS = {k: sorted((float(p.rsplit("_", 1)[1][:-4])*u, p) for p in glob.glob(f"{PIC}/{k}_*.*") if not p.endswith("part.exr"))[::-1] for k, (u, _, _) in KIND.items()}; CRANE = sorted(glob.glob(f"{PIC}/crane*.*"))
if "--save" in sys.argv: os.makedirs(OUT, exist_ok=True); [cv2.imwrite(f"{OUT}/{os.path.basename(p)[:-4]}.jpg", pic(p)*255, [cv2.IMWRITE_JPEG_QUALITY, 95]) for p in CRANE + [q for v in SETS.values() for _, q in v]]; sys.exit()   # keep finished pictures
_m = {}
def feather(h, w):
    if (h, w) not in _m: y, x = np.mgrid[0:h, 0:w]; d = np.minimum(np.minimum(x, w - 1 - x)/w, np.minimum(y, h - 1 - y)/w); q = np.clip((d - .012)/.17, 0, 1); _m[h, w] = (q*q*(3 - 2*q)).astype(np.float32)
    return _m[h, w]
def lay(img, k, roll, mask=False, flags=cv2.INTER_LINEAR): h, w = img.shape[:2]; s = k*W0/w; M = cv2.getRotationMatrix2D((w/2 - .5, h/2 - .5), math.degrees(roll), s); M[0, 2] += W0/2 - w/2; M[1, 2] += H0/2 - h/2; return cv2.warpAffine(img, M, (W0, H0), flags=flags, borderMode=cv2.BORDER_CONSTANT if mask else cv2.BORDER_REFLECT_101)
def level(k, w, roll):                                            # the view of one world when w metres fit across the picture
    s = SETS[k]; i = max([j for j, (a, _) in enumerate(s) if a >= w*.999] or [0]); out = lay(pic(s[i][1]), s[i][0]/w, roll, flags=cv2.INTER_CUBIC if s[i][0]/w > 1.3 else cv2.INTER_LINEAR)
    for a, p in s[i + 1:i + 3]:
        if a/w > .12: im = pic(p); m = lay(feather(*im.shape[:2]), a/w, roll, True)[..., None]; out = out*(1 - m) + lay(im, a/w, roll, True, cv2.INTER_AREA)*m
    return out
yy, xx = np.mgrid[0:H0, 0:W0].astype(np.float32); xx = (xx - W0/2)/W0; yy = (yy - H0/2)/W0; RR = np.sqrt(xx*xx + yy*yy); rng = np.random.default_rng(3); PA, PQ, PS = rng.random(420)*math.tau, rng.random(420), rng.random(420)
def motes(im, w, t, n, col, size, amt, span=1.15):                # specks that stream past as we travel
    c = cairo.ImageSurface(cairo.FORMAT_A8, W0, H0); x = cairo.Context(c)
    for i in range(n):
        q = (PQ[i] - lg(w)/span*(.75 + .5*PS[i]) + t*.012) % 1; r = .02*(60**q); a = PA[i] + t*.05*(PS[i] - .5); f = min(1, q*5)*min(1, (1 - q)*6); z = size*(.4 + PS[i])*(.12 + 1.6*q*q)*W0/1080; X, Yy = W0/2 + r*W0*math.cos(a), H0/2 + r*W0*math.sin(a); g = cairo.RadialGradient(X, Yy, 0, X, Yy, z*2.4); g.add_color_stop_rgba(0, 0, 0, 0, f); g.add_color_stop_rgba(.35, 0, 0, 0, f*.55); g.add_color_stop_rgba(1, 0, 0, 0, 0); x.set_source(g); x.arc(X, Yy, z*2.4, 0, 7); x.fill()
    m = np.ndarray((H0, c.get_stride()), np.uint8, c.get_data())[:, :W0].astype(np.float32)/255*amt; return im + (np.array(col[::-1], np.float32) - im*.5)*m[..., None]
def atom(w, t):                                                   # nearly empty: a fog of electrons, and one bright point far down in the middle
    d = lg(w); deep = ss(-d, 9.9, 12.2); im = np.zeros((H0, W0, 3), np.float32); base = np.array([.40, .16, .13])*(1 - deep) + np.array([.20, .055, .07])*deep; im += base*(1.15 - .55*np.clip(RR, 0, 1))[..., None]
    for r, col, a in ((.62e-10, (1.0, .75, .35), .55), (.25e-10, (1.0, .55, .65), .5), (.9e-11, (.95, .5, .85), .45)): q = RR*w/r; im += (np.exp(-(q - 1)**2*9)*a*(1 - ss(r/w, .9, 6)) + np.exp(-q*q)*.10)[..., None]*np.array(col)
    im = motes(im, w, t, 420, (.62, .82, 1), 7, .95, .95); gl = .9*np.exp(-(RR/.012)**2) + .35*np.exp(-RR/.05); im += gl[..., None]*np.array([.75, .85, 1.0])*ss(-d, 10.2, 11.2)*(1 - ss(-d, 12.7, 13.3)); s = SETS["nucleus"]
    if w < 3e-12: n = level("nucleus", w, t*.10) if w <= s[0][0] else lay(pic(s[0][1]), s[0][0]/w, t*.10, True, cv2.INTER_AREA); g = cv2.GaussianBlur(cv2.resize(n, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), W0/90); a = ss(-d, 11.6, 12.6); m = np.clip(n.max(-1, keepdims=True)*4, 0, 1)*a; im = im*(1 - m) + n*m + cv2.resize(g, (W0, H0))*.8*a
    return im
def inside(w, t):
    L = lg(w); roll = .10*math.sin(t*.13)*ss(-L, .3, 1.6); bl = lambda a, b, hi, lo: ss(-lg(w), -lg(hi), -lg(lo))
    steps = [("plant", .021, .0125), ("skin", 2.75e-5, 1.75e-5), ("cell", 3.5e-6, 2.4e-6), ("chloro", 3.1e-7, 1.9e-7), ("membrane", 2.6e-10, 1.1e-10)]; names = [s[0] for s in steps] + ["atom"]; f = [ss(-L, -lg(a), -lg(b)) for _, a, b in steps] + [0]; im = None
    for i, n in enumerate(names):
        vis = (f[i - 1] if i else 1); 
        if vis <= 0 or f[i] >= 1: continue
        v = atom(w, t) if n == "atom" else level(n, w, roll); im = v if im is None else im*(1 - vis) + v*vis
    c, n_, z, a = ((1, .95, .75), 26, 5, .5) if w > 2e-5 else ((.85, 1, .6), 60, 7, .5) if w > 3e-7 else ((1, 1, .8), 40, 6, .35); return motes(im, w, t, n_, c, z, a*(1 - ss(-L, 9.4, 9.9))) if w > 1.2e-10 else im
def fbm(seed, n=1024):                                            # seamless cloud picture
    r = np.random.default_rng(seed); o = np.zeros((n, n), np.float32)
    for k in range(2, 9): g = r.random((2**k, 2**k)).astype(np.float32); g = np.pad(g, 2, mode="wrap"); s = n//2**k; g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)[2*s:-2*s, 2*s:-2*s]; o += g*.56**k
    return (o - o.min())/(o.max() - o.min())
FB = [fbm(i) for i in range(4)] if True else 0
def clouds(u):                                                    # layers of cloud rushing down past us; returns colour and cover
    col, cov = np.zeros((H0, W0, 3), np.float32), np.zeros((H0, W0, 1), np.float32)
    for i in range(6):
        q = u*2.1 - i*.24
        if not 0 < q < 1.25: continue
        s = 2.6/(.10 + q)**1.15; mx = ((xx*1024/s*.55 + 300*i) % 1024).astype(np.float32); my = ((yy*1024/s*.55 + 170*i) % 1024).astype(np.float32); d = cv2.remap(FB[i % 4], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); up = cv2.remap(FB[i % 4], (mx - 9) % 1024, (my - 12) % 1024, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); a = np.clip((d - .40)/.24, 0, 1)*min(1, q*6)*min(1, (1.25 - q)*4); a = (a*a*(3 - 2*a))[..., None]; sh = np.clip(.90 + (d - up)*2.4, .62, 1.0)[..., None]; col = col*(1 - a) + sh*np.array([1.0, .985, .96])*a; cov = cov*(1 - a) + a
    return col, cov
def world(t):
    if t <= Y.HOME: return inside(Y.width(t), t), Y.width(t)
    if t < Y.SKYT + .45: im = cv2.resize(pic(CRANE[min(len(CRANE) - 1, max(0, round((t - Y.HOME)/Y.CR*len(CRANE))))]), (W0, H0), interpolation=cv2.INTER_CUBIC); im = lay(im, 1/(1 + max(0, t - Y.SKYT)*.25) if t < Y.SKYT else 1, 0)
    ew = lambda t: 10**(lg(1.25e6) + (lg(17.5e6) - lg(1.25e6))*(1 - (1 - min(1, max(0, (t - Y.SKYT - .45)/3.6)))**2.2) + .012*max(0, t - Y.SKYT - 4))
    if t >= Y.SKYT + .45: im = level("earth", ew(t), .03*math.sin(t*.3))
    u = (t - Y.SKYT + .35)/1.55
    if 0 < u < 1: c, a = clouds(u); k = math.exp(-((t - Y.SKYT - .45)/.17)**2); a = np.clip(a + k*1.05, 0, 1); c = c + (1 - np.clip(c.max(-1, keepdims=True)*1.1, 0, 1))*np.array([1, .98, .95]); im = im*(1 - a) + c*a
    s = (t - Y.HOME)/Y.CR; return im, 2.4*10**(min(1, s)*lg(150/2.4)) if t < Y.SKYT + .1 else 10**(lg(150) + (lg(1.25e6) - lg(150))*ss(t, Y.SKYT + .1, Y.SKYT + .5)) if t < Y.SKYT + .5 else ew(t)
A = np.abs(Y.TRACK); hop = Y.SR//FPS; ENV = np.array([np.sqrt((Y.TRACK[max(0, i*hop - hop//2):i*hop + hop]**2).mean() + 1e-12) for i in range(int(Y.END*FPS) + 40)]); ENV = np.clip((ENV - .010)/.16, 0, 1)**.65; ENV = np.convolve(ENV, [.2, .6, .2], "same")
def wid(i):
    s = Y.TRACK[i*hop:i*hop + 2048]
    if len(s) < 2048 or ENV[min(i, len(ENV) - 1)] < .05: return .5
    f = np.abs(np.fft.rfft(s*np.hanning(2048))); q = np.fft.rfftfreq(2048, 1/Y.SR); k = q < 5000; return float(np.clip(((f[k]*q[k]).sum()/(f[k].sum() + 1e-6) - 600)/1400, 0, 1))
CAP = []                                                          # captions: a few words at a time, never across a sentence, never one lonely word
for ws in ([w for w in q if w[0].strip(".")] for q in Y.W):
    S_ = [[]]
    for w in ws: S_[-1].append(w); S_.append([]) if w[0][-1] in ".?!" else None
    S_ = [q for q in S_ if q]; k = 0
    while k + 1 < len(S_): (S_.__setitem__(slice(k, k + 2), [S_[k] + S_[k + 1]]) if min(len(S_[k]), len(S_[k + 1])) == 1 and sum(len(a) + 1 for a, _ in S_[k] + S_[k + 1]) < 22 and S_[k + 1][0][1] - S_[k][0][1] < 1 else None) or 0; k += 1
    for q in S_:
        n = max(1, math.ceil(max(len(q)/4.4, sum(len(a) + 1 for a, _ in q)/21))); c_ = np.cumsum([0] + [len(a) + 1 for a, _ in q]); cut = [int(np.argmin(abs(c_ - c_[-1]*z/n))) for z in range(n + 1)]; CAP += [q[a:b] for a, b in zip(cut, cut[1:]) if b > a]
CS = [g[0][1] - .04 for g in CAP]; CE = [min(CS[i + 1] if i + 1 < len(CS) else 1e9, next(s + d for s, d in zip(Y.ST, Y.D) if g[0][1] < s + d + .01) + .25) for i, g in enumerate(CAP)]
NAMES = ((1e6, "km", 1e3), (1e3, "km", 1e3), (1, "m", 1), (1e-2, "cm", 1e-2), (1e-3, "mm", 1e-3), (1e-6, "µm", 1e-6), (1e-9, "nm", 1e-9), (1e-12, "pm", 1e-12), (0, "fm", 1e-15))
def overlay(im, t, w):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W0, H0); c = cairo.Context(s); c.scale(W0/1080, W0/1080); i = int(t*FPS); m = float(ENV[i]); L_ = max([k for k in range(12) if Y.ST[k] <= t + .1] or [0]); fr = (t - Y.ST[L_])/Y.D[L_]
    sh = ss(t, Y.BUB + .05, Y.BUB + .95); fin = ss(t, Y.ST[11] - .5, Y.ST[11] + .3); x, y, k = [a + (b - a)*sh + (d - b)*fin for a, b, d in ((205, 178, 540), (1345, 330, 1515), (1.7, .60, .78))]; x += 5*math.sin(t*1.1)*sh; y += 8*math.sin(t*1.7)*sh; r = (Y.width(max(0, t - .12)) if t < Y.HOME else 1)
    sp = abs(lg(Y.width(min(Y.HOME, t + .05))) - lg(Y.width(max(0, t - .05))))/.1; jit = min(1, max(0, sp - 2.2)/2)*7; x += jit*math.sin(t*61); y += jit*math.sin(t*47); ride = Y.BACK - .1 < t < Y.EARTH
    pose = dict(point=1, look=(.75, -.55)) if (L_ == 0 and (fr < .42 or fr > .72)) or (L_ in (1, 2, 4, 6, 7) and fr < .6) else dict(wave=1, joy=1) if L_ == 11 or ride else dict(wave=1, joy=.4, look=(.5, -.6)) if L_ == 3 and fr > .25 or L_ == 8 and fr > .66 else dict(look=(.55, -.45)) if L_ in (3, 5, 8, 10) else {}
    pop = (1 - math.exp(-6*max(0, t - Y.BUB + .25))*math.cos(14*max(0, t - Y.BUB + .25))) if t > Y.BUB - .25 else 0
    ent = 1 - (1 - min(1, t/.45))**3; c.save(); c.translate(x - (1 - ent)*620, y); c.scale(k, k); girl(c, t, m, wid(i), tilt=-.05 if pose.get("point") else 0, **pose)
    if pop: c.translate(0, 85); bubble(c, 262*min(1.15, pop), t)
    c.restore(); c.select_font_face("Lato Black", 0, 0)
    for j, g in enumerate(CAP):                                   # captions
        if not CS[j] <= t < CE[j]: continue
        c.set_font_size(86); T = [a for a, _ in g]; sp_ = 24; ww = [c.text_extents(a).x_advance for a in T]; tot = sum(ww) + sp_*(len(ww) - 1); room = 960 - 310*sh*(1 - fin); q = min(1 - .16*sh*(1 - fin), room/tot); pz = 1 - .10*math.exp(-(t - CS[j])*22); c.save(); c.translate(540 + 155*sh*(1 - fin), 345 + 55*sh*(1 - fin)); c.scale(q*pz, q*pz); X = -tot/2
        for n, (a, b) in enumerate(g): on = b - .03 <= t and (n == len(g) - 1 or t < g[n + 1][1] - .03); c.move_to(X, 0); c.text_path(a); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.04, .07, .05, .92); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgba(*((1, .82, .18, 1) if on else (1, 1, 1, 1))); c.fill(); X += ww[n] + sp_
        c.restore()
    a_ = ss(t, Y.BUB + .4, Y.BUB + .9)*(1 - ss(t, Y.ST[11] - .6, Y.ST[11] - .2))
    if a_ > 0:                                                    # a true ruler: the bar is exactly as long as it says
        z = w*.27; e = 10**math.floor(lg(z)); v = max(q for q in (1, 2, 5) if q*e <= z*1.0001)*e; px = v/w*1080; u, n = next((d, n) for lim, n, d in NAMES if v >= lim*.999); lab = f"{v/u:,.0f} {n}"; x1 = 955; c.set_font_size(50); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for lw, col in ((17, (.04, .07, .05, .85*a_)), (7, (1, 1, 1, a_))): c.set_line_width(lw); c.set_source_rgba(*col); [(c.move_to(*p), c.line_to(*q), c.stroke()) for p, q in (((x1 - px, 1515), (x1, 1515)), ((x1 - px, 1499), (x1 - px, 1531)), ((x1, 1499), (x1, 1531)))]
        c.move_to(x1 - c.text_extents(lab).x_advance, 1477); c.text_path(lab); c.set_source_rgba(.04, .07, .05, .85*a_); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, a_); c.fill()
    o = np.ndarray((H0, W0, 4), np.uint8, s.get_data()).astype(np.float32)/255; return im*(1 - o[..., 3:]) + o[..., :3]
VIG = (1 - .16*np.clip(xx**2*2.4 + yy**2*.8, 0, 1.2))[..., None]
def frame(i):
    t = i/FPS; im, w = world(t); im = im.astype(np.float32); v = lg(Y.width(min(Y.HOME, t + .5/FPS))) - lg(Y.width(max(0, t - .5/FPS))) if t < Y.HOME else 0
    if abs(v) > .035: n = 5 if abs(v) < .08 else 9; im = sum(lay(im, 10**(abs(v)*.55*k/n), 0) for k in range(n))/n   # speed blur
    im = np.clip(im*VIG, 0, 1); im = im + cv2.resize(np.random.default_rng(i).standard_normal((H0//2, W0//2)).astype(np.float32), (W0, H0))[..., None]*.008; return (np.clip(overlay(im, t, w), 0, 1)*255 + .5).astype(np.uint8)
if "--at" in sys.argv: os.makedirs(OUT, exist_ok=True); [cv2.imwrite(f"{OUT}/{float(t):05.2f}.png", frame(int(float(t)*FPS))) for t in sys.argv[sys.argv.index("--at") + 1:]]; sys.exit()
N = int(Y.END*FPS); a, b = 0, N
if "--part" in sys.argv: i, n = map(int, sys.argv[sys.argv.index("--part") + 1:][:2]); a, b = N*i//n, N*(i + 1)//n
if __name__ == "__main__":
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W0}x{H0}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", os.environ.get("CRF", "18"), "-pix_fmt", "yuv420p", "-threads", "1", OUT], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print("done", OUT, b - a)
