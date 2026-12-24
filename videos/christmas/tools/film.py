"""The Christmas story, opening.  python film.py OUT.mp4 START END [stills: python film.py OUT.png T T T ...]"""
import sys, subprocess, people; from paint import *; from people import *; from sets import load, NEAR, MID, GREEN
FPS = 30; T0 = .35; END = 17.6                 # the voice starts at T0
A, C1, C2, D_ = 4.22, 8.28, 10.22, 12.25       # where each picture begins
WORDS = [("The", .0), ("Christmas", .20), ("story", .60), "", ("doesn't", 1.06), ("start", 1.66), "", ("with", 2.04), ("a", 2.28), ("baby", 2.44), ("in", 2.72), ("a", 2.94), ("manger.", 3.06), "", ("It", 3.96), ("starts", 4.06), ("with", 4.34), ("a", 4.62), ("man", 4.76), "", ("hiding", 5.16), ("among", 6.04), ("the", 6.72), ("trees.", 7.0), "", ("He", 8.18), ("had", 8.40), ("disobeyed", 8.64), ("God.", 9.30), "", ("Now,", 10.0), ("he", 10.42), ("was", 10.95), ("afraid.", 11.14), "", ("And", 12.04), ("God", 12.26), ("called", 12.64), ("out...", 13.02)]
PAPER = np.array([214, 234, 243], np.float32); WARM = np.array([120, 205, 255], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); N1 = noise(W, H, 330, 71); N2 = noise(W, H, 24, 72, 3); GRAIN = (noise(W, H, 5, 73, 2) - .5)[..., None]*.06 + 1; VIG = (1 - .34*np.clip(np.hypot((xx - 540)/760, (yy - 900)/1250) - .45, 0, 1))[..., None]
JIT = [((noise(W, H, 46, 80 + k) - .5)*5, (noise(W, H, 46, 90 + k) - .5)*5) for k in range(3)]
_c = {}
def layers(n):
    if n not in _c: _c[n] = load(n)
    return _c[n]
class Cam:
    def __init__(s, z, fx, fy, tx=0, ty=0): s.z, s.fx, s.fy, s.tx, s.ty = z, fx, fy, tx, ty
    def at(s, d): return 1 + (s.z - 1)*d, s.tx*d, s.ty*d
def put(dst, img, cam, d=1., sway=0., t=0., k=1.):
    s, tx, ty = cam.at(d); mx = (xx - cam.fx - tx)/s + cam.fx + B; my = (yy - cam.fy - ty)/s + cam.fy + B
    if sway: mx = mx + sway*np.sin(t*1.9 + my/240 + mx/520) + sway*.4*np.sin(t*4.1 + mx/130)
    return over(dst, cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), k)
def draw(dst, fn, cam, t, d=1., k=1., blur=0):  # a hand-drawn figure: redrawn 8 times a second, like a flip book
    s_, c = new(W, H, False); s, tx, ty = cam.at(d); c.translate(cam.fx + tx, cam.fy + ty); c.scale(s, s); c.translate(-cam.fx, -cam.fy); fn(c); a = arr(s_); jx, jy = JIT[int(t*8) % 3]; a = cv2.remap(a, xx + jx, yy + jy, cv2.INTER_LINEAR); a = a.astype(np.float32); a[..., :3] *= (.86 + .2*N2)[..., None]; a[..., :3] = np.minimum(a[..., :3], a[..., 3:])
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    return over(dst, a, k)
def blob(x, y, r): return np.exp(-(((xx - x)/r)**2 + ((yy - y)/r)**2))[..., None]
def drift(c, t, n, seed, col, wind=60, size=26):   # leaves carried by the wind
    r = np.random.default_rng(seed)
    for k in range(n):
        v = r.uniform(.6, 1.4); x = (r.uniform(0, 1300) + t*wind*v*2) % 1400 - 160; y = (r.uniform(0, 1700) + t*70*v + 30*math.sin(t*2 + k)) % 1700; leaf(c, x, y, size*v, t*1.6*v + k, mix(col[1], col[2], r.random()), .95, col[0], .3*abs(math.sin(t*2.3 + k)) + .06)

def bethlehem(t):
    L = layers('stable'); z = 1.0 + .13*ease(t/4.6); cam = Cam(z, 540, 1250, 0, -125); f = np.zeros((H, W, 3), np.float32); f = put(f, L[0], cam, .1)
    turn = max(0, t - 1.9)**2*.05              # time begins to run backwards: the stars wheel round
    M = cv2.getRotationMatrix2D((540 + B, 1000 + B), math.degrees(turn), 1.04 + turn*.2); f = over(f, cv2.warpAffine(L[1], M, (LW, LH), borderMode=cv2.BORDER_WRAP)[B + 50:B + 50 + H, B:B + W], .75 + .25*math.sin(t*5))
    f = put(f, L[2], cam, .35); f = put(f, L[3], cam); b = 1 + .25*math.sin(t*1.5)
    f = draw(f, lambda c: (robed(c, 236, 1508, .98, hexc('75473a'), hexc('c39a5e'), 1, .5*b, .5, True), robed(c, 846, 1512, .94, hexc('3b5a86'), hexc('eadfc8'), -1, .8*b, .5)), cam, t); f = put(put(put(f, L[4], cam), L[5], cam), L[6], cam)
    s, tx, ty = cam.at(1); gx, gy = 540, (1280 - 1250)*s + 1250 + ty; fl = 1 + .04*math.sin(t*7) + .03*math.sin(t*11.3); g = blob(gx, gy, 430*fl); f = f*(.42 + .62*g + .62*np.clip((760 - yy)/700, 0, 1)[..., None]) + WARM*(.20*blob(gx, gy, 250*fl) + .15*g); return f

def garden(t, cam, man=None, front=None, dusk=None, sw=1.):
    L = layers('garden'); f = np.zeros((H, W, 3), np.float32); f = put(f, L[0], cam, .1); f = put(f, L[1], cam, .3, 2*sw, t); f = put(f, L[2], cam, .6, 3*sw, t)
    if man: f = draw(f, man, cam, t)
    f = put(f, L[3], cam, 1.)
    if front: f = draw(f, front, cam, t)
    f = put(f, L[4], cam, 1.25, 6*sw, t); return f
def nearleaves(f, t, cam, k=1., sw=1.): return put(f, layers('garden')[5], cam, 1.9, 9*sw, t, k)

def hiding(t):
    u = t - A; z = 1.02 + .46*ease(u/3.6); cam = Cam(z, 700, 1130, -110*ease(u/3.6), 30*ease(u/3.6)); run = clamp((t - 4.35)/1.45); x = -140 + 860*run**.9; o = seg(t, 6.0, 6.6) - .85*seg(t, 7.55, 7.8)
    if t < 5.85: man = lambda c: runner(c, x, 1352, .98, u*13.5, 1, -.05)
    else: man = lambda c: lean(c, 706 - 8*o, 1318, 1.02, .1 + 1.15*o, .06*math.sin(t*3), -1, .8)
    f = garden(t, cam, man, (lambda c: hand(c, 640 + 14*(1 - o), 1078, 1.25, 1)) if t > 6.1 else None)
    f = draw(f, lambda c: drift(c, t, 12, 5, MID), cam, t, 1.3); f = nearleaves(f, t, cam); return f*(1 - .1*seg(t, 6, 7.6))

def fruit(c, x, y, r, a):
    c.save(); c.translate(x, y); c.rotate(a); g = cairo.RadialGradient(-r*.35, -r*.4, r*.1, 0, 0, r*1.1); g.add_color_stop_rgb(0, *hexc('ffd98a')); g.add_color_stop_rgb(.5, *hexc('e59a3c')); g.add_color_stop_rgb(1, *hexc('9c4a26')); c.scale(1.08, .96); c.arc(0, 0, r, 0, 7); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for k in range(5): leaf(c, 0, -r*.9, r*.5, math.pi*(.1 + .2*k), hexc('5b7a3c'), 1, hexc('24402b'), .35)
    ink(c, [(0, -r*.9), (r*.06, -r*1.28)], 13, hexc('4a3320')); c.save(); c.arc(0, 0, r*1.03, 0, 7); c.clip()
    for bx, by, br in ((.92, -.18, .40), (.98, .22, .42), (.72, .02, .32)): c.arc(bx*r, by*r, br*r + 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    for bx, by, br in ((.92, -.18, .40), (.98, .22, .42), (.72, .02, .32)): c.arc(bx*r, by*r, br*r, 0, 7); c.set_source_rgb(*hexc('fbeec6')); c.fill()
    c.restore()
    c.restore()
def dropped(t):
    L = layers('ground'); u = t - C1; cam = Cam(1.0 + .10*ease(u/2), 560, 1330, 0, -40); f = np.zeros((H, W, 3), np.float32); f = put(f, L[0], cam, .4); f = put(f, L[1], cam)
    r, gy = 118, 1345; t1 = .46
    if u < t1: x, y = 420 + 60*u/t1, -260 + (gy + 260)*(u/t1)**2
    else: v = u - t1; b = .42; y = gy - (120*(1 - (2*v/b - 1)**2) if v < b else 26*max(0, 1 - ((v - b)/.09 - 1)**2) if v < b + .18 else 0); x = 480 + 190*(1 - math.exp(-2.3*v))
    a = -2.0 + (x - 480)/r + 1.6*clamp(u/t1)*.6 - .1; h = clamp((gy - y)/700)
    rx = 1500 - 2350*clamp((u - .62)/.95); 
    if u > .62: f = draw(f, lambda c: runner(c, rx, 505, 3.3, u*13, -1), cam, t, .8, 1, 6)     # he runs
    f = f*(1 - .55*(1 - h)*np.exp(-(((xx - x - 10)/(r*1.25))**2 + ((yy - gy - 62)/(r*.30))**2))[..., None])
    f = draw(f, lambda c: fruit(c, x, y, r, a), cam, t)
    if u > t1:
        v = u - t1; q = np.random.default_rng(6); f = draw(f, lambda c: [leaf(c, 480 + math.cos(p)*w*v*300*math.exp(-v), gy + 70 - abs(math.sin(p))*w*(v*560 - 640*v*v), 60, p + v*7*w, mix(hexc('b98a44'), hexc('5b7a3c'), w - .5), clamp(2.4 - 2.2*v), hexc('3a2a1c')) for p, w in zip(q.uniform(0, math.pi, 12), q.uniform(.5, 1.3, 12))], cam, t)
    return put(f, L[2], cam, 1.7, 8, t)*(.92 - .2*seg(u, .8, 1.9))

def afraid(t):
    L = layers('close'); u = t - C2; cam = Cam(1.0 + .09*ease(u/2.2), 520, 860); f = np.zeros((H, W, 3), np.float32); f = put(f, L[0], cam, .4); o = seg(u, -.1, .45); sh = 3.2*math.sin(t*41) + 2*math.sin(t*67); look = .25 + .65*(1 if (u % 1.15) < .62 else -.55); people.LW_ = 2.2
    def man(c):
        c.save(); c.translate(560 - 215*o + sh, 860); c.scale(4.1, 4.1); shape(c, [(20, 60), (52, 48), (110, 60), (140, 260), (10, 260), (8, 100)], SKIN, INK, 2.2); tube(c, [(30, 66), (8, 34)], 14, SKIN, INK, 2.2)
        head(c, 0, 0, 45, -look, -.05 + .02*math.sin(t*5), .85 if 1.0 < u < 1.12 else 0, False, brow=1.7); c.restore()
    f = draw(f, man, cam, t); f = put(f, L[1], cam); f = draw(f, lambda c: hand(c, 628 + sh*.6, 1130, 4.4, 1), cam, t); people.LW_ = 4; f = put(f, L[2], cam, 1.6, 9, t); g = blob(150, 800, 620)
    return f*(.46 + .5*g)

def rays(f, occ, x, y, r, k):                  # shafts of light between the trees
    w, h = W//4, H//4; o = cv2.resize(occ, (w, h), interpolation=cv2.INTER_AREA); Y, X = np.mgrid[0:h, 0:w].astype(np.float32); s = np.exp(-(((X - x/4)/(r/4))**2 + ((Y - y/4)/(r/4))**2)).astype(np.float32)*(1 - o)
    for i in range(6): q = 1 + .012*2**i; s = .5*s + .5*cv2.warpAffine(s, np.float32([[q, 0, x/4*(1 - q)], [0, q, y/4*(1 - q)]]), (w, h))
    return f + WARM*k*cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]
def called(t):
    u = t - D_; cam = Cam(1.26 + .15*ease(u/5.6), 800, 1270, -170, 10); q = ease(u/3.4); lx, ly = -380 + 640*q, 930 - 40*q; duck = .25 + .75*seg(t, 15.0, 15.9); sw = .5 + .8*seg(u, .2, 2)
    def pair(c): crouch(c, 1062, 1412, .92, .45 + .55*seg(t, 14.9, 15.7), -1, True, .8*math.sin(t*37), .5, .9 if t > 15.1 else 0); crouch(c, 838, 1412, 1.0, duck, 1, False, 1.0*math.sin(t*43), .45, 1. if t > 15.3 else 0, -.25*seg(t, 14.45, 14.8)*(1 - seg(t, 15, 15.4)))
    f = garden(t, cam, None, pair, None, sw); L = layers('garden'); al = np.zeros((H, W), np.float32)
    for l, d in ((L[2], .6), (L[3], 1.)):
        s, tx, ty = cam.at(d); al = np.maximum(al, cv2.remap(l[..., 3], (xx - cam.fx - tx)/s + cam.fx + B, (yy - cam.fy - ty)/s + cam.fy + B, cv2.INTER_LINEAR)/255.)
    pw = .55 + .45*seg(t, 14.2, 15.2); g = blob(lx, ly, 640); amb = np.array([.62, .50, .40], np.float32)*(.72); f = f*(amb + (np.array([.62, .86, 1.0], np.float32)*1.0*g*pw)); f = rays(f, al, lx, ly, 420, .95*pw); f += WARM*.42*pw*blob(lx, ly, 230)
    r = np.random.default_rng(9)               # motes of light
    for k in range(34):
        x = (r.uniform(-200, 900) + 40*u*r.uniform(.4, 1.5)); y = r.uniform(300, 1450) + 26*math.sin(u*1.2 + k); m = pw*math.exp(-((x - lx)/620)**2)*(.5 + .5*math.sin(u*2.2 + k*1.7)); rr = r.uniform(2.5, 6)
        if 0 < x < W and m > .05: x0, y0 = int(x), int(y); f[max(0, y0 - 20):y0 + 20, max(0, x0 - 20):x0 + 20] += WARM*m*np.exp(-((xx[max(0, y0 - 20):y0 + 20, max(0, x0 - 20):x0 + 20] - x)**2 + (yy[max(0, y0 - 20):y0 + 20, max(0, x0 - 20):x0 + 20] - y)**2)/rr**2)[..., None]
    f = draw(f, lambda c: drift(c, t, 14, 15, [hexc('24402b'), hexc('7f8f4d'), hexc('e0c074')], 100), cam, t, 1.3, .9*np.clip((980 - yy)/120, 0, 1)[..., None]); n = nearleaves(f, t, cam); m = np.clip((820 - yy)/260, 0, 1)[..., None]; return f*(1 - m) + n*m

def soak(f, p, cx, cy, r=1500):                # paint soaks away into the paper; the last thing left is at (cx, cy)
    d = np.hypot(xx - cx, yy - cy)/r*.72 + .28*N1 + .07*N2; e = (1.12 - p*1.25) - d; k = np.clip(e/.035, 0, 1)[..., None]; rim = np.exp(-(e/.03)**2)[..., None]; return PAPER*(1 - k) + f*k*(1 - .28*rim*(k > 0))

FONT = 'Averia Serif Libre'
def words(f, t):
    s, c = new(W, H, False); c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); rows, cur = [], []
    for w in WORDS + [""]:
        if w == "": rows.append(cur); cur = []
        else: cur.append(w)
    for i, row in enumerate(rows):
        a = row[0][1] + T0 - .06; b = (rows[i + 1][0][1] + T0 - .12) if i + 1 < len(rows) else 14.25
        if i in (3, 4, 5, 6): b = min(b, row[-1][1] + T0 + 1.0)
        if not a - .02 <= t < b + .16: continue
        c.set_font_size(78); sp = 22; ws = [c.text_extents(w)[4] for w, _ in row]; x = 540 - (sum(ws) + sp*(len(row) - 1))/2; out = 1 - clamp((t - b)/.16)
        for (w, tw), wd in zip(row, ws):
            k = clamp((t - (tw + T0 - .05))/.2) if t > .05 or tw > .3 else 1.
            if k > 0: c.move_to(x, 1560 + 12*(1 - ease(k))); c.text_path(w); c.set_source_rgba(1, .965, .87, ease(k)*out); c.fill()
            x += wd + sp
    if t > 14.4:                                # God's question, larger, made of light
        c.set_font_size(150)
        for w, tw, y in (("Where", 14.18, 400), ("are you?", 14.44, 555)):
            k = ease((t - tw - T0 + .05)/.45); e = c.text_extents(w)
            if k > 0: c.move_to(540 - e[4]/2, y + 14*(1 - k)); c.text_path(w); c.set_source_rgba(1, .955, .80, k); c.fill()
    a = arr(s).astype(np.float32); al = a[..., 3]
    if al.max() == 0: return f
    y0, y1 = (1440, 1650) if t <= 14.4 else (240, 700); q = al[y0:y1]; sh = np.clip(cv2.GaussianBlur(q, (0, 0), 16)*1.5 + cv2.GaussianBlur(q, (0, 0), 5)*.8, 0, 235)[..., None]/255; f[y0:y1] = f[y0:y1]*(1 - sh*.86) + np.array([26, 18, 14], np.float32)*sh*.86
    if t > 14.4: f[y0 - 100:y1 + 100] += WARM*.55*cv2.GaussianBlur(al[y0 - 100:y1 + 100], (0, 0), 34)[..., None]/255
    return over(f, a)

def frame(t):
    if t < A:
        f = bethlehem(t)
        if t > 3.62: f = soak(f, ease((t - 3.62)/.55), 540, 1160)
    elif t < C1:
        f = hiding(t)
        if t < A + .5: f = soak(f, 1 - ease((t - A)/.5), 330, 1050)
    elif t < C2: f = dropped(t)
    elif t < D_: f = afraid(t)
    else:
        f = called(t)
        if t < D_ + .35: k = 1 - ease((t - D_)/.35); f = f*(1 - k) + (afraid(t) + WARM*.8*blob(-50, 800, 700))*k
    f = f*VIG; f = np.where(f > 185, 185 + 66*(1 - np.exp(-np.maximum(f - 185, 0)/100)), f); f = words(f, t)*GRAIN; k = 1 - seg(t, END - .45, END - .03); return np.clip(f*k, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1].endswith('png'): cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(frame(float(t)), (360, 640), interpolation=cv2.INTER_AREA) for t in sys.argv[2:]])); sys.exit()
    a, b = int(sys.argv[2]), int(sys.argv[3]); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', a, b)
