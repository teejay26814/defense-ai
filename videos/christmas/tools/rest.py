"""The Christmas story from "Sin had entered the world" to the end.  Same use as film.py (frames from 501 on)."""
import film, sets2; from film import *; from sets2 import STABLE, DOOR
END = 81.6; film.END = 1e9
E, F, G, Hh, I, J, K1, K2, Lm, R1, R2, M, NAIL, CRS, O, P_, Q = 16.7, 20.3, 22.4, 25.55, 29.3, 33.95, 37.3, 39.85, 41.9, 46.1, 48.85, 51.5, 53.35, 56.0, 60.55, 70.1, 74.6
YEL, JEAN, WHITE = hexc('d59a35'), hexc('34435e'), hexc('f3ead6')
rows = """Sin 16.46 had 16.94 entered 17.34 the 17.66 world, 17.8|and 18.36 death 18.6 came 18.88 with 19.24 it. 19.48|We've 20.06 been 20.28 hiding 20.4|ever 20.86 since. 21.2|But 22.2 right 22.42 there, 22.7|God 23.48 made 23.82 a 24.06 promise. 24.32|Someone 25.3 born 25.72 of 26.1 a 26.3 woman 26.44|would 26.68 crush 27.04|the 27.48 serpent's 27.8 head. 28.3|People 29.08 waited. 29.42|For 29.94 hundreds... 30.68|and 31.2 hundreds 31.62 of 32.12 years. 32.32|Then 33.78 one 33.88 night, 34.2|in 34.96 Bethlehem... 35.08|He 36.05 came. 36.24|Not 37.1 just 37.34 a 37.5 baby. 37.7|God 38.52 Himself, 38.76|now 39.64 also 39.9 a 40.48 man. 40.78|They 41.7 wrapped 41.88 Him 42.22 in 42.44 cloth, 42.62|and 42.98 laid 43.6 Him 43.9 in 44.26 a 44.52 manger. 44.68|That's 45.88 why 46.34 He 46.52 came. 46.68|We 47.3 were 47.58 hiding... 47.72|and 48.42 God 48.76 came 49.18|looking 49.72 for 50.06 us. 50.4|He 51.3 lived 51.46 without 51.86 sin. 52.3|But 53.14 they 53.38 nailed 53.6 Him 53.98|to 54.32 a 54.62 cross. 54.78|And 55.88 there... 56.22|He 56.56 died, 57.26|for 57.58 our 58.34 sins. 58.84|They 60.3 wrapped 60.62 Him 60.84|in 61.0 cloth 61.12 again... 61.36|and 61.78 laid 62.42 Him 62.66 in 62.96 a 63.2 tomb. 63.32|They 64.3 rolled 64.48 a 64.68 stone 64.86|across 65.2 the 65.54 door. 65.8|It 66.78 looked 66.92 like 67.22 the 67.84 end. 68.16|But 69.94 on 70.16 the 70.32 third 70.54 day... 70.82|Jesus... 74.78|is 75.46 alive. 75.9"""
ROWS = [[(p[k], float(p[k + 1])) for k in range(0, len(p), 2)] for p in (r_.split() for r_ in rows.split('|'))]
VERSE = [(77.35, "He died for our sins.", 74), (77.95, "He was buried.", 74), (78.55, "He rose on the third day.", 74), (79.2, "1 Corinthians 15:3–4", 52)]

def paint_text(f, a, y0, y1, dark=.86, glow_=0.):
    al = a[..., 3]
    if al.max() == 0: return f
    q = al[y0:y1]; sh = np.clip(cv2.GaussianBlur(q, (0, 0), 16)*1.5 + cv2.GaussianBlur(q, (0, 0), 5)*.8, 0, 235)[..., None]/255*dark; f[y0:y1] = f[y0:y1]*(1 - sh) + np.array([26, 18, 14], np.float32)*sh
    if glow_: f[y0:y1] += WARM*glow_*cv2.GaussianBlur(q, (0, 0), 34)[..., None]/255
    return over(f, a)
def captions(f, t):
    s, c = new(W, H, False); c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(78)
    for i, row in enumerate(ROWS):
        a = row[0][1] + T0 - .06; b = min(ROWS[i + 1][0][1] + T0 - .12 if i + 1 < len(ROWS) else 99, row[-1][1] + T0 + 1.15) - .05
        if not a - .02 <= t < b + .16: continue
        ws = [c.text_extents(w)[4] for w, _ in row]; x = 540 - (sum(ws) + 22*(len(row) - 1))/2; out = 1 - clamp((t - b)/.11)
        for (w, tw), wd in zip(row, ws):
            k = clamp((t - (tw + T0 - .05))/.2)
            if k > 0: c.move_to(x, 1560 + 12*(1 - ease(k))); c.text_path(w); c.set_source_rgba(1, .965, .87, ease(k)*out); c.fill()
            x += wd + 22
    f = paint_text(f, arr(s).astype(np.float32), 1440, 1650)
    if 72.3 < t < 74.5:                         # He rose!
        s, c = new(W, H, False); c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(190); out = 1 - seg(t, 74.1, 74.45)
        for w, tw, y in (("He", 72.05, 400), ("rose!", 72.36, 585)):
            k = ease((t - tw - T0 + .05)/.22)
            if k > 0: e = c.text_extents(w); c.move_to(540 - e[4]/2, y + 16*(1 - k)); c.text_path(w); c.set_source_rgba(1, .955, .80, k*out); c.fill()
        f = paint_text(f, arr(s).astype(np.float32), 180, 760, .8, .5)
    if t > 77.3:
        s, c = new(W, H, False); c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); y = 330
        for tw, w, z in VERSE:
            k = ease((t - tw)/.45); c.set_font_size(z); y += 104 if z > 50 else 84
            if k > 0: e = c.text_extents(w); c.move_to(540 - e[4]/2, y + 12*(1 - k)); c.text_path(w); c.set_source_rgba(1, .965, .87, k); c.fill()
        f = paint_text(f, arr(s).astype(np.float32), 300, 860, .95)
    return f

def stack(name, cam, ds, sways, t, figs={}):
    """draws a set far to near; figs[i] = something to draw just before layer i"""
    L = layers(name); f = np.zeros((H, W, 3), np.float32)
    for i, l in enumerate(L):
        if i in figs: f = draw(f, figs[i], cam, t)
        f = put(f, l, cam, ds[i], sways[i], t)
    return f
def soak2(top, under, p, cx, cy, r=1500, rim_=.75):
    d = np.hypot(xx - cx, yy - cy)/r*.72 + .28*N1 + .07*N2; e = d - (p*1.25 - .1); k = np.clip(e/.035, 0, 1)[..., None]; rim = np.exp(-(e/.03)**2)[..., None]; return (under*(1 - k) + top*k)*(1 - rim_*rim)
def occl(cam, name, ks):
    al = np.zeros((H, W), np.float32)
    for i, d in ks: s, tx, ty = cam.at(d); al = np.maximum(al, cv2.remap(layers(name)[i][..., 3], (xx - cam.fx - tx)/s + cam.fx + B, (yy - cam.fy - ty)/s + cam.fy + B, cv2.INTER_LINEAR)/255.)
    return al
AMB = np.array([.62, .50, .40], np.float32); LIT = np.array([.62, .86, 1.0], np.float32); DD = (.1, .3, .6, 1., 1.25)

def sin_enters(t):
    u = t - E; cam = Cam(1.41 - .24*ease(u/3.4), 800, 1270, -170 + 90*ease(u/3.4), 10); sh = .9*math.sin(t*41); k = 1 - seg(u, 0, .9)
    def pair(c): crouch(c, 1062, 1412, .92, 1, -1, True, .8*math.sin(t*37), .5, .9); crouch(c, 838, 1412, 1.0, 1, 1, False, sh, .45, 1.)
    lx, ly = 260, 890; g = blob(lx, ly, 640); a = garden(t, cam, None, pair, None, 1.2)*(AMB*.72 + LIT*g*k); a = rays(a, occl(cam, 'garden', ((2, .6), (3, 1.))), lx, ly, 420, .95*k) if k > .01 else a
    b = stack('dead', cam, DD, (0, 0, 0, 0, 2), t, {4: pair})*.80; p = ease((u - .25)/2.5); f = soak2(a, b, p, 150, 1650, 1500) if p < 1 else b
    return draw(f, lambda c: drift(c, t*1.25, 34, 25, [hexc('241a16'), hexc('5b4a34'), hexc('8d7a4a')], 90, 30), cam, t, 1.3, seg(u, .4, 1.2)*np.clip((1200 - yy)/120, 0, 1)[..., None])

def still_hiding(t):
    u = t - F; q = ease((u - .3)/1.55); cam = Cam(1.0 + .10*seg(u, 1.2, 2.1), 540, 1250, -1330*q, 0)
    def mid(c): lean(c, 330 + 30, 1318, 1.02, 1.1, .05*math.sin(t*3), 1, .8, hexc('a8413f'), True)
    def fr(c):
        crouch(c, 1240, 1440, 1.0, .55, 1, False, 0, .5, .8, 0, (hexc('55607a'), hexc('2c3140'))); crouch(c, 2036, 1440, 1.0, .35, 1, False, 0, .5, .2, .1, (YEL, JEAN), True)
        c.save(); c.translate(2036 + 128, 1440 - 98); c.rotate(-.35); c.rectangle(-4, -24, 9, 44); c.set_source_rgb(.75, .9, 1); c.fill(); c.restore()
    f = stack('woods', cam, (.05, .45, 1., 1.15), (0, 0, 0, 2), t, {2: mid, 3: fr}); px = 2036 + 120 - 1330*q; px = 540 + (px - 540)*cam.z; g = blob(px - 30, 1330, 170); return f*(.80 + .5*g) + np.array([255, 215, 170], np.float32)*.20*g

def sprout(c, x, y, k, t):
    h = 250*k; sw = 10*math.sin(t*2.2)*k; p = [(x, y), (x - 10*k, y - h*.35), (x + 9*k + sw*.4, y - h*.7), (x + sw, y - h)]; g = [hexc('3d7a3c'), hexc('7dbb4e'), hexc('d9ee8e')]
    ink(c, p, 5 + 11*k, g[0], taper=.6); q = curve(p); n = len(q)
    for u, s, l in ((.38, -1, 74), (.52, 1, 86), (.70, -1, 78), (.84, 1, 66), (1, -1, 56), (1, 1, 58)):
        z = clamp((k - u*.6)/.4); i = min(n - 1, int(u*(n - 1)))
        if z > 0: leaf(c, q[i][0], q[i][1], l*z, -math.pi/2 + s*(1.0 - .25*u) + .05*math.sin(t*3 + u*9), mix(g[1], g[2], .35 + .4*u), 1, g[0], .36)
def ground2(t, cam, figs, amb, lx, ly, k, r=520):
    f = stack('soil', cam, (.35, 1., 1.6), (0, 0, 6), t, figs); g = blob(lx, ly, r); return f*(amb + (np.array([.75, .95, 1.1], np.float32) - .1)*g*k)
def shaft(x, w, k, y1=1330): b = np.exp(-((xx - x - (yy - y1)*-.05)/(w*(1.25 - .45*yy/H)))**2)*np.clip((y1 + 90 - yy)/200, 0, 1); return WARM*(k*(.75 + .25*N1)*b)[..., None]

def promise(t):
    u = t - G; cam = Cam(1.0 + .12*ease(u/3.2), 540, 1240); k = seg(t, 23.75, 25.3); lk = seg(u, .15, 1.2)
    f = ground2(t, cam, {2: lambda c: sprout(c, 540, 1330, k, t)}, AMB*.62, 540, 1230, .75*lk); f += shaft(540, 120, .55*lk) + WARM*.18*k*blob(540, 1180, 210); return f

def serpent_(t):
    u = t - Hh; cam = Cam(1.12 + .05*ease(u/3.7), 540, 1240); hit = 28.42; v = seg(u, 0, 1.5); dn = clamp((t - hit)/.10)**2; boom = max(0, 1 - (t - hit)/.45) if t > hit else 0; cam.tx, cam.ty = boom*16*math.sin(t*90), boom*20*math.cos(t*77)
    w = lambda i: math.sin(t*3.6 - i*.95)*24*(1 - dn*.8); hx, hy = 1290 - 560*v, 1130 + 20*math.sin(t*2.4); hx, hy = hx + (742 - hx)*dn, hy + (1392 - hy)*dn
    body = [(1500 - 260*v + i*0 - 110*i, 1430 + 26*math.sin(i*1.9) + w(i)) for i in range(6)]; body = [(1560 - 90*i - 150*v, 1440 + w(i)*.8 + 14*(i % 2)) for i in range(7)]; bx, by = body[-1]
    pts = body + [(bx - 95 + (hx - bx + 95)*.12, by - 40*(1 - dn)), (hx + 118 + 20*dn, hy + 150*(1 - dn) + 8), (hx + 78, hy + 8*(1 - dn)), (hx, hy)]
    def snake(c): serpent(c, pts, 56, hexc('5d6b35'), hexc('333d22'), (.6 + .4*math.sin(t*9)) if not dn else 0.)
    f = ground2(t, cam, {2: lambda c: (sprout(c, 540 - 90, 1330, 1, t), snake(c))}, AMB*.66, 470, 1200, .7); f += shaft(450, 120, .35)
    if boom: r = np.random.default_rng(4); f += WARM*.55*boom*blob(720, 1380, 420); v2 = t - hit; f = draw(f, lambda c: [(c.arc(740 + math.cos(p)*w_*620*v2, 1420 - abs(math.sin(p))*w_*(640*v2 - 900*v2*v2), 11*w_, 0, 7), c.set_source_rgb(*hexc('6f5a48')), c.fill()) for p, w_ in zip(r.uniform(0, math.pi, 26), r.uniform(.4, 1.2, 26))], cam, t)
    ft = seg(t, hit - .55, hit); y = -1500*(1 - ft**2) - 0                   # a foot made of light comes down on the head
    if t > hit - .55:
        s, c = new(W, H, False); z, tx, ty = cam.at(1); c.translate(540 + tx, 1240 + ty); c.scale(z, z); c.translate(-540, -1240 + y); c.set_source_rgb(1, 1, 1); q = curve([(690, -900), (694, 700), (672, 1130), (640, 1250), (560, 1310), (548, 1368), (640, 1384), (760, 1384), (846, 1380), (868, 1330), (842, 1240), (846, 1130), (880, 700), (890, -900)]); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.fill(); [ink(c, [(558 + 13*j, 1336 - 13*j), (582 + 12*j, 1330 - 12*j)], 6, hexc('e8b765'), .8) for j in range(4)]
        a = arr(s)[..., 3].astype(np.float32)/255; a1 = cv2.GaussianBlur(a, (0, 0), 7)*np.clip((yy + 60)/980, .0, 1)**.8; a2 = cv2.GaussianBlur(cv2.resize(a, (270, 480)), (0, 0), 16); a2 = cv2.resize(a2, (W, H)); f = f*(1 - .92*a1[..., None]) + cv2.resize(arr(s)[..., :3], (W, H)).astype(np.float32)*np.array([.86, .96, 1.0], np.float32)*a1[..., None]*(.84 + .14*N1[..., None]) + WARM*.6*a2[..., None]*(1 - a1[..., None]*.6)
    return f

SKY = [(hexc('0b1130'), hexc('46548a')), (hexc('5d6f9c'), hexc('f3b27c')), (hexc('7fb6cc'), hexc('f2e8c6')), (hexc('7fb6cc'), hexc('f2e8c6')), (hexc('5a4a78'), hexc('f09a5c')), (hexc('0b1130'), hexc('46548a'))]
def waiting(t):
    u = t - I; T = 4.65; cam = Cam(1.0 + .10*ease(u/T), 540, 1200); ph = .30 + 1.0*u + .24*u*u*(1 - .0*u); ph = ph if u < 3.7 else ph; day = ph % 1; x = day*5; i = min(4, int(x)); k = ease(x - i); top = np.array(mix(SKY[i][0], SKY[i + 1][0], k)[::-1])*255; bot = np.array(mix(SKY[i][1], SKY[i + 1][1], k)[::-1])*255
    v = np.clip(yy/1180, 0, 1)[..., None]**1.3; f = (top*(1 - v) + bot*v).astype(np.float32)*(.93 + .1*N1[..., None]); night = clamp(1 - min(day, 1 - day)/.16); L = layers('stable')
    if night > 0: M_ = cv2.getRotationMatrix2D((540 + B, 1100 + B), -math.degrees(ph*.9), 1.25); f = over(f, cv2.warpAffine(L[1], M_, (LW, LH), borderMode=cv2.BORDER_WRAP)[B:B + H, B:B + W], night)
    a = math.pi*(day - .14)/.72; sx, sy = 540 - math.cos(a)*620, 1120 - math.sin(a)*820
    if 0 < a < math.pi: f += WARM*(.9*blob(sx, sy, 74) + .35*blob(sx, sy, 330))
    a = math.pi*(((day + .5) % 1) - .14)/.72
    if 0 < a < math.pi and night > .3: mx, my = 540 - math.cos(a)*560, 900 - math.sin(a)*620; m = np.clip((46 - np.hypot(xx - mx, yy - my))/3, 0, 1)*np.clip((np.hypot(xx - mx - 20, yy - my + 8) - 40)/3, 0, 1); f = f*(1 - m[..., None]*night) + np.array([214, 236, 246], np.float32)*m[..., None]*night
    lum = np.array([.95, .85, .80], np.float32)*(1 - night*.62) if True else 1; R = [hexc(q) for q in ('8a4b3c', '4d6a52', 'b98a44', '4b5a86', '7c4a66', 'a86a3a', '5b6b6a', '93423c', 'c2a062')]
    Lh = layers('hill'); g = put(f.copy(), Lh[0], cam, .4); g = put(g, Lh[1], cam); g = put(g, Lh[2], cam, 1., 5, t); gen = u/.62; n = int(gen); kk = seg(gen - n, .72, 1)
    def fam(n): return lambda c: (behind(c, 420, 1462, .98, R[n % 9], 0, n % 3 == 1, (.2, .2)), behind(c, 545, 1470, .62 + .05*(n % 3), R[(n + 1) % 9], 0, n % 2 == 1, (.5, .1)))
    g = draw(g, fam(n), cam, t, 1, 1 - kk) if kk < 1 else g; g = draw(g, fam(n + 1), cam, t, 1, kk) if kk > 0 else g
    mask = np.clip(np.abs(g - f).sum(2)/6, 0, 1)[..., None]; return f*(1 - mask) + g*lum*mask

def bethlehem_far(t):
    u = t - J; tilt = 1 - ease(u/2.3); z = 1 + .75*ease((u - 1.2)/2.4); cam = Cam(z, 700, 1230, -110*ease((u - 1.2)/2.4), -40*ease((u - 1.2)/2.4)); S_, Tn = layers('stable'), layers('town'); f = np.zeros((H, W, 3), np.float32); f = put(f, S_[0], Cam(1, 540, 960, 0, 120*tilt)); f = over(f, cv2.warpAffine(S_[1], np.float32([[1.1, 0, -60], [0, 1.1, 260*tilt - 60]]), (LW, LH), borderMode=cv2.BORDER_WRAP)[B:B + H, B:B + W], .8 + .2*math.sin(t*4))
    for l, d, o in zip(Tn, (.5, .75, 1.), (560, 760, 1000)): s, tx, ty = cam.at(d); f = put(f, l, Cam(s, cam.fx, cam.fy, tx, ty + o*tilt))
    s, tx, ty = cam.at(1); gx, gy = (STABLE[0] - cam.fx)*s + cam.fx + tx, (STABLE[1] - 60 - cam.fy)*s + cam.fy + ty + 1000*tilt; c_ = seg(t, 36.2, 37.1); return f + WARM*((.30 + .35*c_)*blob(gx, gy, 150*s*(1 + .5*c_)) + .10*c_*blob(gx, gy, 560))

def manger(t, z=1.0, up=1., lift=0., strip=0., burst=0., fx=540, fy=1250):
    L = layers('stable'); cam = Cam(z, fx, fy, 0, -125); f = np.zeros((H, W, 3), np.float32)
    for i, d in ((0, .1), (1, .15), (2, .35), (3, 1.)): f = put(f, L[i], cam, d)
    f = draw(f, lambda c: (robed(c, 236, 1508, .98, hexc('75473a'), hexc('c39a5e'), 1, .5, .5, True), robed(c, 846, 1512, .94, hexc('3b5a86'), hexc('eadfc8'), -1, .8, .5 + .3*lift)), cam, t); f = put(f, L[4], cam); f = put(f, L[5], Cam(z, fx, fy, 60*lift*z, -125 - 96*lift*z))
    if strip > .02: f = draw(f, lambda c: ink(c, [(610 + 60*lift, 1280 - 96*lift), (680 + 20*strip, 1250 - 90*lift + 20*math.sin(t*4)), (728, 1330 - 40*lift)], 20, hexc('f4ead2'), 1, .5), cam, t, 1, clamp(strip*3))
    f = put(f, L[6], cam); gx, gy = (540 - fx)*z + fx, (1280 - fy)*z + fy - 125; fl = 1 + .04*math.sin(t*7) + .03*math.sin(t*11.3); g = blob(gx, gy, 430*z*fl); f = f*(.42 + .62*g + .62*np.clip((760 - yy)/700, 0, 1)[..., None] + burst*.45) + WARM*(.20*blob(gx, gy, 250*fl*z) + .15*g)
    if burst: th = np.arctan2(yy - gy, xx - gx); ry = (.5 + .5*np.sin(th*13 + t*.5))*(.5 + .5*np.sin(th*7 - t*.8)); f += WARM*burst*(ry*np.exp(-np.hypot(xx - gx, yy - gy)/620))[..., None]*.95 + WARM*burst*.35*blob(gx, gy, 340)
    return f
def cradle(t):                                  # close: a baby's hand round a finger
    u = t - K2; z = 1 + .06*ease(u/2.1); f = np.full((H, W, 3), 0, np.float32); f = cv2.GaussianBlur(cv2.resize(manger(t, 2.4)[::4, ::4], (W, H)), (0, 0), 26)*.75; cam = Cam(z, 540, 950); cl, cd = hexc('f4ead2'), hexc('b79d7c'); br = 5*math.sin(t*2.4); people.LW_ = 7; r = np.random.default_rng(3); st = [(r.uniform(-60, 1140), r.uniform(900, 1500), r.uniform(-150, 150), r.uniform(-130, 40), r.random()) for _ in range(150)]
    def fn(c):
        for x, y, a, b, q in st[:75]: ink(c, [(x, y), (x + a, y + b)], 13, mix(hexc('f0cb78'), hexc('8a6530'), q))
        shape(c, [(400, 1290), (430, 960 + br), (620, 830 + br), (900, 860 + br), (1250, 940), (1300, 1500), (700, 1520)], cl, INK, 9); [ink(c, [(x, 868 + br + abs(x - 760)*.12), (x + 70, 1120), (x + 10, 1480)], 9, cd) for x in range(620, 1240, 120)]
        c.arc(380, 1010 + br*.4, 232, 0, 7); c.set_source_rgb(*cl); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); x, y = 402, 1026 + br*.4; c.arc(x, y, 186, 0, 7); c.set_source_rgb(*SKIN); c.fill_preserve(); c.save(); c.clip(); c.arc(x - 100, y + 90, 200, 0, 7); c.set_source_rgba(*SKD, .28); c.fill(); shape(c, [(x - 200, y - 90), (x - 60, y - 150), (x + 70, y - 146), (x + 200, y - 80), (x + 200, y - 260), (x - 200, y - 260)], HAIR); c.restore(); c.arc(x, y, 186, 0, 7); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        [ink(c, [(ex - 30, y + 18), (ex, y + 34), (ex + 30, y + 18)], 10, HAIR) for ex in (x - 36, x + 84)]; ink(c, [(x - 2, y + 96), (x + 26, y + 108), (x + 56, y + 94)], 9, HAIR); [(c.arc(ex, y + 72, 30, 0, 7), c.set_source_rgba(.85, .35, .25, .20), c.fill()) for ex in (x - 80, x + 124)]
        k = seg(t, 40.0, 40.7); fxx = 1130 - 380*k; tube(c, [(1320, 760), (fxx + 210, 850), (fxx, 930)], 62, SKIN, INK, 8); tube(c, [(620, 1190), (690, 1080), (738 - 6*k, 990)], 64, cl, INK, 8); hx, hy = 744, 948; c.arc(hx, hy, 54, 0, 7); c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); g = seg(t, 40.6, 40.95)
        for j in range(4): a = -1.9 + .42*j + (1 - g)*-.35; tube(c, [(hx + 12, hy - 34 + 19*j), (hx + 56 + 10*(1 - g), hy - 44 + 21*j), (hx + 62 - 34*g + 26*(1 - g), hy - 26 + 20*j - 40*(1 - g))], 20, SKIN, INK, 5)
        for x, y, a, b, q in st[75:]: 
            if y > 1330: ink(c, [(x, y + 60), (x + a, y + 60 + b)], 13, mix(hexc('f0cb78'), hexc('8a6530'), q))
    f = draw(f, fn, cam, t); people.LW_ = 4; g = blob(620, 960, 640); return f*(.52 + .5*g) + WARM*(.13*g)

def visit(t):                                   # the same trees, somebody from today, the same light
    u = t - R1; cam = Cam(1.20 + .16*ease(u/2.8), 800, 1270, -170, 10); q = ease(u/2.7); lx, ly = -300 + 600*q, 960; pw = .35 + .65*q; dk = 1 - .8*seg(t, 48.2, 48.8)
    fr = lambda c: crouch(c, 846, 1412, 1.0, .9*dk, 1, False, .7*math.sin(t*39), .45, .9 if t < 48.4 else 0, -.3*(1 - dk), (YEL, JEAN), True); f = stack('dead', cam, DD, (0, 0, 0, 0, 2), t, {4: fr}); g = blob(lx, ly, 640); f = f*(AMB*.62 + LIT*g*pw*.85); al = occl(cam, 'dead', ((2, .6), (3, 1.))); f = rays(f, al, lx, ly, 340, .50*pw)
    s, c = new(W, H, False); sc = .72 + .42*q; behind(c, lx + 30, 1330 + 60*q, sc, WHITE, u*5.2, True, (.2, -.25), plain=(1, 1, 1)); a = cv2.GaussianBlur(arr(s)[..., 3].astype(np.float32)/255, (0, 0), 5)*(1 - al*.9)*np.clip((1400 - yy)/90, 0, 1); a = a[..., None]*seg(u, .3, 1.2); return f*(1 - a*.85) + np.array([214, 244, 255], np.float32)*a + WARM*.35*pw*blob(lx + 30, 1150, 260)
def found(t):                                   # an open hand
    u = t - R2; L = layers('close'); cam = Cam(1.0 + .07*ease(u/2.7), 560, 1000); k = ease((u - .1)/1.1); f = cv2.flip(cv2.remap(L[0], xx + B, yy + B, cv2.INTER_LINEAR)[..., :3], 1).astype(np.float32)*np.array([.85, .72, .66], np.float32)*.8; f = rays(f, np.zeros((H, W), np.float32), 40, 820, 420, .55 + .25*k); people.LW_ = 2.4; sh = 2.0*math.sin(t*39)*(1 - seg(u, .8, 1.6)); r = seg(u, 1.35, 2.2)
    def boy(c):
        c.save(); c.translate(810 + sh, 850); c.scale(-3.5, 3.5); shape(c, [(-60, 58), (-34, 34), (30, 38), (66, 84), (90, 330), (-120, 330), (-90, 130)], YEL, INK, 2.4); look = -.10 - .10*r; head(c, 4, 0, 45, .5, look, 0, False, brow=1.5 - .9*r); shape(c, [(2, -50), (-36, -40), (-52, 0), (-46, 42), (-14, 60), (8, 46), (-18, 24), (-24, -14)], YEL, INK, 2.4); c.restore()
    f = draw(f, boy, cam, t); hx = -160 + 420*k; f = draw(f, lambda c: (openhand(c, hx, 1290, 1.75, WHITE), r > .02 and (tube(c, [(960, 1480), (840, 1350), (668 - 150*r, 1262 + 6*r)], 78, hexc('c48a2a'), INK, 7), c.arc(640 - 150*r, 1258 + 6*r, 40, 0, 7), c.set_source_rgb(*SKIN), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(5), c.stroke(), [tube(c, [(636 - 150*r + 5*j, 1240 + 6*r + 13*j), (584 - 150*r + 7*j, 1236 + 8*r + 13*j), (548 - 150*r + 9*j, 1246 + 8*r + 13*j)], 20, SKIN, INK, 5) for j in range(4)])), cam, t); people.LW_ = 4
    g = blob(140, 1000, 820); return f*(.62 + .5*g) + WARM*.16*g

def sinless(t):
    u = t - M; cam = Cam(1.03 + .12*ease(u/2), 560, 1150); w = u*6.5; k = 1 - .10*u
    f = stack('road', cam, (.1, 1., 1.05), (0, 2, 5), t, {2: lambda c: (behind(c, 604 - 8*u, 1452 - 34*u, 1.02*k, WHITE, w, True, (.75, -.6)), behind(c, 478 - 4*u, 1462 - 34*u, .58*k, hexc('b8553f'), w*1.3, False, (.2, -.9)), behind(c, 712 - 8*u, 1468 - 34*u, .52*k, hexc('4f7a86'), w*1.4 + 1, True, (.75, -.2)))}); return f + WARM*.16*blob(560, 860, 520)

HITS = (53.98, 54.58, 55.18)
def nails(t):
    n = sum(t >= h for h in HITS); last = max([h for h in HITS if h <= t], default=-9); boom = max(0, 1 - (t - last)/.28); cam = Cam(1.02 + .05*ease((t - NAIL)/2.6), 540, 1000, 14*boom*math.sin(t*95), 18*boom*math.cos(t*83)); f = np.zeros((H, W, 3), np.float32); L = layers('calvary'); f = put(f, L[0], Cam(1.6, 540, 700)); f = put(f, L[1], Cam(1.5, 540, 700))*.75; nxt = next((h for h in HITS if h > t), None); a = -.95 if nxt is None else -1.0*ease((nxt - t)/.42) if nxt - t < .42 else -1.0*ease((t - last)/.2) if n else -1.0
    if nxt is None: a = -1.15*ease((t - last - .12)/.5)
    top = 1010 - (190, 125, 66, 14)[n]
    def fn(c):
        wd, dk = hexc('6b4a34'), hexc('241614'); r = np.random.default_rng(8); shape(c, [(400, 700), (700, 700), (716, 2100), (384, 2100)], mix(wd, dk, .35), dk, 9, False); shape(c, [(-300, 1010), (1400, 1000), (1400, 1290), (-300, 1300)], wd, dk, 9, False)
        [ink(c, [(x, y), (x + l*.5, y + r.uniform(-10, 10)), (x + l, y + r.uniform(-6, 6))], r.uniform(4, 9), dk, .6) for x, y, l in zip(r.uniform(-200, 1100, 34), r.uniform(1035, 1270, 34), r.uniform(120, 420, 34))]; [ink(c, [(x, y), (x + r.uniform(-8, 8), y + l)], 6, dk, .5) for x, y, l in zip(r.uniform(410, 690, 14), r.uniform(1330, 1800, 14), r.uniform(100, 300, 14))]
        g = hexc('8b8d96'); shape(c, [(524, top + 14), (556, top + 14), (554, 1014), (526, 1014)], g, INK, 6, False); shape(c, [(498, top - 8), (582, top - 8), (586, top + 18), (494, top + 18)], mix(g, (1, 1, 1), .25), INK, 6, False)
        c.save(); c.translate(1180, top + 40); c.rotate(-a); c.translate(-1180, -top - 40); tube(c, [(560, top - 70), (1300, top - 40)], 44, hexc('9a6d44'), INK, 7); shape(c, [(478, top - 150), (602, top - 152), (606, top - 8), (474, top - 8)], hexc('565a66'), INK, 8, False); ink(c, [(492, top - 130), (492, top - 26)], 7, hexc('9a9eab')); c.restore()
    f = draw(f, fn, cam, t); g = blob(540, 900, 620); return f*(.62 + .62*g) + WARM*.55*boom*blob(540, top, 260)

def cross(t):
    u = t - CRS; cam = Cam(1.0 + .17*ease(u/4.6), 540, 900, 0, 50); dk = seg(t, 57.5, 59.6); f = np.zeros((H, W, 3), np.float32); L = layers('calvary'); f = put(f, L[0], cam, .3); L1 = np.roll(L[1], int(u*26), axis=1); f = over(f, cv2.remap(L1, xx*1. + B, yy + B - 120*dk, cv2.INTER_LINEAR), .8 + .2*dk); f = f*(1 - .55*dk); s, tx, ty = cam.at(1); gy = (820 - 900)*s + 900 + ty; f += np.array([90, 130, 215], np.float32)*(.30 + .22*dk)*blob(540, gy - 70, 330); f = put(f, L[2], cam); al = occl(cam, 'calvary', ((2, 1.),)); f = rays(f, al, 540, gy, 210, .45*(1 - .45*dk)); return f

def tomb_(t):
    L = layers('tomb'); risen = t >= P_; z = 1.0 + .06*ease((t - O)/8) if not risen else 1.02 + .10*ease((t - P_)/4.5); cam = Cam(z, 540, 1250, 0, -125); f = np.zeros((H, W, 3), np.float32); f = put(f, L[0], cam, .8); X, Y, R_ = DOOR
    if not risen: sx = 760*(1 - ease((t - 64.75)/1.5)); day = np.array([.80, .66, .72], np.float32); shut = seg(t, 64.9, 66.2); fig = 1 - seg(t, 63.9, 64.55); warm = .72*fig
    else: roll = clamp((t - 72.38)/.62); sx = 780*ease(roll); day = np.array([.9, 1.0, 1.08], np.float32)*1.25; shut = 1 - ease(roll); fig = warm = 0
    f = f*day; st = 1.36; M_ = np.float32([[st, 0, X*(1 - st) + B*(1 - st)], [0, st, (Y + 20)*(1 - st) + B*(1 - st)]]); rot = cv2.getRotationMatrix2D((X + B, Y + 20 + B), -math.degrees(sx/394), st); stone = cv2.warpAffine(L[2], rot, (LW, LH)); f0 = np.zeros_like(f); s, tx, ty = cam.at(1)
    sa = cv2.remap(stone, (xx - cam.fx - tx)/s + cam.fx + B - sx, (yy - cam.fy - ty)/s + cam.fy + B, cv2.INTER_LINEAR).astype(np.float32); sa[..., :3] *= .62; f = over(f, np.clip(sa, 0, 255).astype(np.uint8)); f = put(f, L[1], cam); dx, dy = (X - cam.fx)*s + cam.fx, (Y + 60 - cam.fy)*s + cam.fy + ty
    f = draw(f, lambda c: (robed(c, 176, 1508, .98, hexc('4f5f4a'), hexc('b9a27a'), 1, .7, .5, True), robed(c, 912, 1512, .98, hexc('6a4660'), hexc('8d8a9a'), -1, .8, .5, True)), cam, t, 1, fig) if fig > 0 else f
    f = put(f, L[3], cam); lift = 34*(1 - seg(t, 62.7, 63.6)); f = draw(f, lambda c: shroud(c, 0 if risen else -lift, risen), cam, t); g = blob(540, 1160, 470)
    open_ = 1 - shut; amb = .17 + .55*open_ + (.10 if fig else 0)*fig; lit = .20*open_ + warm*.75; door = np.zeros((H, W), np.float32); wa = occl(cam, 'tomb', ((1, 1.),)); hole = 1 - wa; hole = cv2.erode(hole, np.ones((5, 5)))[..., None]; inside = f*(amb + lit*g) + WARM*.12*warm*g; f = inside*(1 - hole) + f*hole*(1 - .72*shut if not risen else 1 - .80*shut)
    if not risen: f *= 1 - .80*seg(t, 67.4, 69.8)
    else:
        rim = seg(t, 70.5, 72.2)*(1 - ease(clamp((t - 72.4)/.4))); al = np.clip(sa[..., 3]/255, 0, 1); f *= .35 + .65*max(rim*.5, 1 - shut); e = cv2.GaussianBlur((hole[..., 0] > .5).astype(np.float32), (0, 0), 9); e = np.clip(e*(1 - e)*4, 0, 1); e2 = cv2.resize(cv2.GaussianBlur(cv2.resize(e, (270, 480)), (0, 0), 9), (W, H)); f += WARM*rim*(1.1*e**2 + .8*e2)[..., None]*(.9 + .1*math.sin(t*13))
        if shut < 1: k = 1 - shut; occ = np.clip(wa + al, 0, 1); f = rays(f, occ, dx, dy, 330, 2.0*k); f += WARM*(.55*k*blob(dx, dy, 330) + .22*k) ; f += np.array([225, 248, 255], np.float32)*seg(t, 74.15, 74.62)
    return f

def sunrise(t):
    u = t - Q; cam = Cam(1.0 + .09*ease(u/7), 600, 1200, -30*ease(u/7), 0); w = u*4.6; q = clamp(u/6.6); x, y, z = 440 + 330*q, 1500 - 62*q, .98 - .24*q; f = stack('dawn', cam, (.1, .4, 1.), (0, 3, 0), t); s, tx, ty = cam.at(1); px, py = (x - 600)*s + 600 + tx, (y - 170*z - 1200)*s + 1200; f += WARM*.42*blob(px, py, 250) + WARM*.18*blob(840, 880, 460); f = draw(f, lambda c: behind(c, x, y, z, hexc('fffaf0'), w, True, (.3, -.35)), cam, t)
    f = draw(f, lambda c: [ink(c, [(bx + u*46*v, by - u*22*v), (bx + 20*z_ + u*46*v, by - u*22*v - (13*math.sin(t*9 + v*9) + 4)*z_), (bx + 40*z_ + u*46*v, by - u*22*v)], 5*z_, hexc('4a4a58')) for bx, by, v, z_ in ((420, 860, 1.1, 1.1), (500, 910, .9, .9), (360, 930, 1.2, .8), (590, 850, 1.0, .75))], cam, t, .5); return f*1.0 + np.array([225, 248, 255], np.float32)*(1 - ease(u/.7))*.9

SHOTS = [(E, sin_enters), (F, still_hiding), (G, promise), (Hh, serpent_), (I, waiting), (J, bethlehem_far), (K1, lambda t: manger(t, 1.08 + .55*ease((t - K1)/2.7), burst=seg(t, 38.6, 39.4), fy=1290)), (K2, cradle), (Lm, lambda t: manger(t, 1.04 + .04*ease((t - Lm)/4), lift=1 - seg(t, 43.7, 44.9), strip=1 - seg(t, 42.1, 43.6))), (R1, visit), (R2, found), (M, sinless), (NAIL, nails), (CRS, cross), (O, tomb_), (P_, tomb_), (Q, sunrise), (END, None)]
FADE = {F: .30, G: .35, I: .35, J: .45, K1: .40, K2: .30, Lm: .30, R1: .45, R2: .30, M: .35, NAIL: .0, CRS: .25, O: .5}
def frame(t):
    i = max(k for k, s in enumerate(SHOTS[:-1]) if t >= s[0] - 1e-6); f = SHOTS[i][1](t); d = FADE.get(SHOTS[i][0], 0)
    if d and t < SHOTS[i][0] + d: k = ease((t - SHOTS[i][0])/d); f = SHOTS[i - 1][1](t)*(1 - k) + f*k
    if t < E + .35: k = ease((t - E)/.35); return np.clip(film.frame(t)*(1 - k) + 0*f + k*np.clip(captions(f*VIG, t)*GRAIN, 0, 255), 0, 255).astype(np.uint8)
    f = f*VIG; f = np.where(f > 185, 185 + 66*(1 - np.exp(-np.maximum(f - 185, 0)/100)), f); f = captions(f, t)*GRAIN; return np.clip(f*(1 - seg(t, END - .5, END - .04)), 0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1].endswith('png'): cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(frame(float(t)), (330, 587), interpolation=cv2.INTER_AREA) for t in sys.argv[2:]])); sys.exit()
    a, b = int(sys.argv[2]), int(sys.argv[3]); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', a, b)
