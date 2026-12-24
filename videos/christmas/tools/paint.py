"""Small paint box: hand-inked lines, leaves, trees and watercolour texture, all drawn by code (cairo + numpy)."""
import cairo, numpy as np, cv2, math
W, H, B = 1080, 1920, 170                      # picture size, extra border around every layer so the camera can move
LW, LH = W + 2*B, H + 2*B
hexc = lambda h: tuple(int(h[i:i + 2], 16)/255 for i in (0, 2, 4))
mix = lambda a, b, t: tuple(x + (y - x)*t for x, y in zip(a, b))
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
ease = lambda x: (lambda t: t*t*(3 - 2*t))(clamp(x))
seg = lambda t, a, b: ease((t - a)/(b - a))
INK = hexc('2a1d1a')

def noise(w, h, cell, seed, octaves=4):
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1.; s = 0
    for k in range(octaves):
        c = max(2, cell/2**k); g = r.random((int(h/c) + 3, int(w/c) + 3)).astype(np.float32); o += a*cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); s += a; a *= .5
    o /= s; lo, hi = np.percentile(o, [1, 99]); return np.clip((o - lo)/(hi - lo), 0, 1).astype(np.float32)

def new(w=LW, h=LH, shift=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if shift: c.translate(B, B)
    return s, c
arr = lambda s: np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data(), strides=(s.get_height() and s.get_stride(), 4, 1)).copy()   # premultiplied BGRA

def water(a, seed, edge=.35, tex=.30, warp=5):
    """turns flat colour into something that looks painted: pigment pools at the edges, colour varies, borders wander"""
    h, w = a.shape[:2]; f = a.astype(np.float32); n = noise(w, h, 260, seed); n2 = noise(w, h, 26, seed + 1, 3)
    if warp:
        dx = (noise(w, h, 40, seed + 2) - .5)*2*warp; dy = (noise(w, h, 40, seed + 3) - .5)*2*warp; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); f = cv2.remap(f, xx + dx, yy + dy, cv2.INTER_LINEAR)
    al = f[..., 3]/255; e = np.clip(al - cv2.GaussianBlur(al, (0, 0), 7), 0, 1)
    m = (1 - edge*e*1.6)*(1 - tex/2 + tex*(.65*n + .35*n2)); f[..., :3] = np.minimum(f[..., :3]*m[..., None], f[..., 3:]); return np.clip(f, 0, 255).astype(np.uint8)

def curve(p, n=12):
    p = [np.array(q, float) for q in p]; p = [2*p[0] - p[1]] + p + [2*p[-1] - p[-2]]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5*(2*b + (c - a)*t + (2*a - 5*b + 4*c - d)*t*t + (3*b - a - 3*c + d)*t**3))
    return o + [p[-2]]

def ink(c, pts, w=5, col=INK, a=1., taper=.35, smooth=True):
    q = curve(pts) if smooth and len(pts) > 2 else [np.array(p, float) for p in pts]
    if len(q) < 24: q = [q[0] + (q[-1] - q[0])*t for t in np.linspace(0, 1, 24)] if len(pts) == 2 else q
    n = len(q); L, R = [], []
    for i in range(n):
        d = q[min(i + 1, n - 1)] - q[max(i - 1, 0)]; l = math.hypot(*d) or 1; u = i/(n - 1); k = w/2*(taper + (1 - taper)*math.sin(math.pi*min(1, max(0, .08 + .84*u)))**.7); nx, ny = -d[1]/l*k, d[0]/l*k; L.append((q[i][0] + nx, q[i][1] + ny)); R.append((q[i][0] - nx, q[i][1] - ny))
    c.move_to(*L[0]); [c.line_to(*p) for p in L[1:] + R[::-1]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()

def shape(c, pts, fill, line=None, w=5, smooth=True):
    q = curve(list(pts) + [pts[0]]) if smooth else pts; c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.set_source_rgba(*fill, 1) if len(fill) == 3 else c.set_source_rgba(*fill)
    if line: c.fill_preserve(); c.set_source_rgba(*line, 1); c.set_line_width(w); c.stroke()
    else: c.fill()

def tube(c, pts, w, fill, line=INK, lw=5):       # an arm or a leg
    q = curve(pts) if len(pts) > 2 else pts
    for ww, col in ((w + 2*lw, line), (w, fill)): c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.set_line_width(ww); c.set_source_rgb(*col); c.stroke()

def leaf(c, x, y, l, ang, col, a=1., vein=None, fat=.32):
    c.save(); c.translate(x, y); c.rotate(ang); c.move_to(0, 0); c.curve_to(l*.3, -l*fat, l*.75, -l*fat*.8, l, 0); c.curve_to(l*.75, l*fat*.8, l*.3, l*fat, 0, 0); c.set_source_rgba(*col, a); c.fill_preserve() if vein else c.fill()
    if vein: c.set_source_rgba(*vein, .55); c.set_line_width(max(1, l*.035)); c.stroke(); c.move_to(0, 0); c.line_to(l*.85, 0); c.stroke()
    c.restore()

def cluster(c, x, y, rx, ry, n, size, pal, r, vein=None, light=(-.5, -.8)):
    """a clump of leaves: dark ones first at the back, lighter ones on the side the light comes from"""
    for k in range(n):
        u = k/n; a = r.uniform(0, 2*math.pi); d = math.sqrt(r.uniform(0, 1)); px, py = math.cos(a)*d, math.sin(a)*d; lit = clamp(.5 + .5*(px*light[0] + py*light[1]) + r.uniform(-.25, .25)); t = clamp(.25*u + .75*lit*(.4 + .6*u)); i = t*(len(pal) - 1); j = min(int(i), len(pal) - 2)
        leaf(c, x + px*rx, y + py*ry, size*r.uniform(.6, 1.25), math.atan2(py, px) + r.uniform(-1, 1), mix(pal[j], pal[j + 1], i - j), 1, vein if r.random() < .55 else None)

def tree(c, x, y, h, w, seed, bark, dark, pal, leaves=900, size=34, vein=None, crown=1., lean=0., line=True):
    r = np.random.default_rng(seed); top = (x + lean, y - h)
    L = [(x - w*.95, y + 10), (x - w*.56, y - h*.10), (x - w*.42 + lean*.3, y - h*.4), (x - w*.30 + lean, y - h)]; R = [(x + w*.28 + lean, y - h), (x + w*.40 + lean*.3, y - h*.42), (x + w*.58, y - h*.09), (x + w*1.0, y + 10)]
    ends = []
    for k in range(5):
        u = .52 + .12*k; s = -1 if k % 2 else 1; bx, by = x + lean*u, y - h*u; e = (bx + s*w*r.uniform(1.5, 3.0), by - h*r.uniform(.10, .24)); ink(c, [(bx, by), ((bx + e[0])/2, (by + e[1])/2 + 14), e], w*.34, bark, taper=.25); ends.append(e)
    q = curve(L) + curve(R); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.set_source_rgb(*bark); c.fill_preserve(); c.save(); c.clip()
    g = cairo.LinearGradient(x - w*.6, 0, x + w*.7, 0); g.add_color_stop_rgba(0, *dark, 0); g.add_color_stop_rgba(.45, *dark, .1); g.add_color_stop_rgba(1, *dark, .75); c.set_source(g); c.paint()
    if line:
        for k in range(int(w/9)):
            u = r.uniform(-.5, .5); y0 = y - h*r.uniform(0, .75); l = h*r.uniform(.05, .2); ink(c, [(x + u*w*1.1, y0), (x + u*w*.95 + r.uniform(-8, 8), y0 - l/2), (x + u*w*.85, y0 - l)], r.uniform(2, 5), dark, .75)
    c.restore()
    if line: ink(c, L, 6, dark); ink(c, R, 6, dark)
    for e in ends + [top, (top[0] - w*1.6, top[1] + h*.06), (top[0] + w*1.7, top[1] + h*.05), (top[0], top[1] - h*.1)]:
        cluster(c, e[0], e[1], w*2.1*crown, w*1.45*crown, leaves//9, size, pal, r, vein)

def fern(c, x, y, l, ang, pal, r, vein=None, bend=.7):
    p = [(x + math.cos(ang + bend*u*(1 if math.cos(ang) > 0 else -1))*l*u, y + math.sin(ang + bend*u*(1 if math.cos(ang) > 0 else -1))*l*u) for u in np.linspace(0, 1, 14)]; ink(c, p, l*.022, pal[0], smooth=False)
    for i in range(2, 14):
        d = math.atan2(p[i][1] - p[i - 1][1], p[i][0] - p[i - 1][0]); s = l*.30*math.sin(math.pi*(i/14)**.75) + l*.03; col = mix(pal[0], pal[-1], clamp(i/14 + r.uniform(-.25, .2)))
        for sg in (-1, 1): leaf(c, *p[i], s, d + sg*1.0, col, 1, vein, .2)

def affine(img, s, tx, ty, cx, cy, inter=cv2.INTER_LINEAR):
    """layer -> screen: scale s round the screen point (cx, cy), then move by (tx, ty)"""
    M = np.float32([[s, 0, cx - s*(cx + B) + tx], [0, s, cy - s*(cy + B) + ty]]); return cv2.warpAffine(img, M, (W, H), flags=inter, borderMode=cv2.BORDER_CONSTANT)

def over(dst, src, k=1.):                      # dst float BGR 0..255, src premultiplied uint8 BGRA
    s = src.astype(np.float32); return dst*(1 - s[..., 3:]*k/255) + s[..., :3]*k
