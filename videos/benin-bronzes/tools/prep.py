"""python prep.py DOWNLOADS TEXTURES [part ...]: cut every picture out and print it on paper"""
import sys, glob, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
DL, TX = sys.argv[1:3]; PART = sys.argv[3:] or ['head', 'hand', 'man', 'news', 'letters', 'scraps']
CREAM, INK, RED = np.array([236, 226, 203.]), np.array([30, 27, 25.]), np.array([196, 26, 24.])
R = np.random.default_rng(11)

def noise(h, w, s, seed=0, oct=4):
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1; tot = 0
    for k in range(oct):
        g = r.random((max(2, int(h/s)) + 2, max(2, int(w/s)) + 2)).astype(np.float32); o += a*cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); tot += a; a *= .5; s = max(1.5, s/2)
    return o/tot
def paper(h, w, col=CREAM, seed=1, amt=1.):
    n = (noise(h, w, 260, seed) - .5)*30 + (noise(h, w, 5, seed + 1, 2) - .5)*26 + (np.random.default_rng(seed).random((h, w)) - .5)*9
    return np.clip(col[None, None] + amt*n[..., None]*np.array([1, .97, .85]), 0, 255)
def dots(g, cell=7., ang=45, soft=1.6):
    """newsprint: g is darkness 0..1; returns ink coverage 0..1"""
    h, w = g.shape; y, x = np.mgrid[:h, :w].astype(np.float32); a = np.deg2rad(ang); u = (x*np.cos(a) + y*np.sin(a))*np.pi/cell; v = (-x*np.sin(a) + y*np.cos(a))*np.pi/cell
    th = .5 + .25*(np.cos(2*u) + np.cos(2*v)); return np.clip((g - (1 - th))*cell/soft + .5, 0, 1)
def save(n, rgb, a): Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a, 0, 1)*255]).astype(np.uint8)).save(f'{TX}/{n}.png', compress_level=3)
def sm(m, s): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)
def ragged(m, amp, s, seed, solid=False):
    h, w = m.shape
    if solid: c, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros((h, w), np.uint8); cv2.drawContours(m, [max(c, key=cv2.contourArea)], -1, 1, -1)
    d = cv2.distanceTransform((m > .5).astype(np.uint8), 2, 5) - cv2.distanceTransform((m <= .5).astype(np.uint8), 2, 5); return d + (noise(h, w, s, seed, 5) - .5)*2*amp
def ss(d): return np.clip(d + .5, 0, 1)
def torn_rect(h, w, amp=16, seed=3, pad=26):
    m = np.zeros((h, w), np.float32); m[pad:-pad, pad:-pad] = 1; return ragged(m, amp, 60, seed)
def snip(mask, grow, step, all_=False):
    """straight scissor cuts round a mask"""
    m = (sm(mask, grow*.5) > .5).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*grow + 1,)*2)); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = np.zeros_like(m)
    [cv2.fillPoly(o, [cv2.approxPolyDP(c, step, True)], 1) for c in (cs if all_ else [max(cs, key=cv2.contourArea)])]; return sm(cv2.dilate(o, np.ones((3, 3))), .8)

if 'head' in PART:
    im = cv2.imread(f'{DL}/head_cle.jpg'); im = im[420:2860, 420:2230]; h, w = im.shape[:2]; k = 1500/h; im = cv2.resize(im, (int(w*k), 1500), interpolation=cv2.INTER_AREA); h, w = im.shape[:2]
    sm_ = cv2.resize(im, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA); hh, ww = sm_.shape[:2]; m = np.full((hh, ww), cv2.GC_PR_BGD, np.uint8); g = cv2.cvtColor(sm_, cv2.COLOR_BGR2GRAY)
    m[g < 95] = cv2.GC_PR_FGD; m[g > 165] = cv2.GC_BGD; cv2.ellipse(m, (int(ww*.47), int(hh*.45)), (int(ww*.27), int(hh*.33)), 0, 0, 360, cv2.GC_FGD, -1); 
    for q in ([(203, 535), (300, 545), (498, 545), (498, 795), (330, 814), (222, 795), (203, 772)], [(498, 345), (546, 352), (546, 765), (578, 770), (576, 778), (545, 795), (498, 798)], [(205, 420), (225, 340), (495, 340), (495, 545), (300, 540), (208, 520)]): cv2.fillPoly(m, [((np.array(q)*3.4 - 420)*k*.4).astype(np.int32)], cv2.GC_FGD)   # the collar, the beads and the face are certainly bronze
    m[:int(hh*.02)] = 0; m[int(hh*.975):] = 0
    cv2.grabCut(sm_, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); f = ((m == 1) | (m == 3)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(f); f = (lab == 1 + np.argmax(st[1:, 4])).astype(np.float32)
    f = (sm(cv2.resize(f, (w, h), interpolation=cv2.INTER_CUBIC), 1.6) > .5).astype(np.float32); np.save(f'{TX}/headmask.npy', f)
    P = 70; H, Wd = h + 2*P, w + 2*P; F = np.zeros((H, Wd), np.float32); F[P:-P, P:-P] = f; rgb = np.zeros((H, Wd, 3), np.float32); rgb[P:-P, P:-P] = im[..., ::-1]
    lum = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)/255.; bg = np.zeros((H, Wd), np.float32); yy = np.linspace(0, 1, h)[:, None]; bg[P:-P, P:-P] = .50 - .20*yy + .10*np.abs(np.linspace(-1, 1, w))[None]
    pp = paper(H, Wd, seed=5); ink = dots(bg, 9)[..., None]*.80; ink[:P] = 0; ink[-P:] = 0; ink[:, :P] = 0; ink[:, -P:] = 0
    sheet = pp*(1 - ink) + INK*ink
    x = np.clip(rgb/255., 0, 1)**.66; l = x.mean(2, keepdims=True); x = l + (x - l)*1.02; x = np.clip((x - .10)*1.42, 0, 1)*np.array([1.17, .97, .70]); col = np.clip(x, 0, 1)*255*(.93 + .14*noise(H, Wd, 4, 9, 2)[..., None])
    A = sm(F, 1.0)[..., None]; sheet = sheet*(1 - A) + col*A
    d = ragged(sm(cv2.morphologyEx(cv2.copyMakeBorder(cv2.dilate(F, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))), 200, 200, 200, 200, cv2.BORDER_CONSTANT, value=0), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))[200:-200, 200:-200], 7) > .5, 9, 60, 21, True); np.save(f'{TX}/tear.npy', d.astype(np.float32)); edge = torn_rect(H, Wd, 5, 8, 9)
    save('sheet', sheet, ss(edge)); save('piece', sheet, ss(d + 30))
    core = np.clip((np.minimum(-d, 60) - 0)/1.0, 0, 1)*np.clip(1 - (-d - 13 - 12*noise(H, Wd, 30, 33))/3, 0, 1); sh = sheet*(1 - core[..., None]) + paper(H, Wd, np.array([250, 247, 240.]), 40)*core[..., None]; save('sheethole', sh, ss(edge)*ss(-d))
    save('back', paper(H, Wd, np.array([246, 241, 229.]), 50), ss(d + 30)); print('head', H, Wd)

if 'hand' in PART:
    im = cv2.imread(f'{DL}/arm.jpg'); k = 2200/im.shape[0]; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    # outline of the hand and forearm, traced by eye on an 880 x 1100 view
    P = np.array([(612, 208), (622, 210), (640, 245), (668, 282), (702, 312), (712, 318), (706, 268), (690, 225), (650, 188), (640, 170), (644, 156), (655, 156), (690, 178), (712, 200), (740, 236), (752, 232), (742, 196), (722, 170), (680, 156), (665, 148), (668, 135), (684, 132), (740, 146), (742, 140), (700, 124), (684, 110), (692, 102), (708, 108), (760, 145), (788, 185), (800, 225), (805, 290), (811, 318), (798, 345), (780, 410), (740, 480), (690, 565), (640, 650), (575, 745), (520, 820), (470, 875), (330, 960), (240, 900), (230, 840), (300, 780), (370, 720), (440, 680), (510, 610), (560, 540), (608, 495), (625, 450), (620, 405), (628, 365), (644, 335), (662, 330), (676, 318), (655, 280), (630, 245), (608, 222)], np.float32)*2
    M = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(M, [P.astype(np.int32)], 1); M = sm(M, 2.2); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)/255.
    loc = g - sm(g, 60); dark = np.clip(.40 - loc*3.2 - (sm(g, 14) - .60)*1.3, 0, 1); x0, y0, x1, y1 = 420, 160, 1680, 1960; M, dark = M[y0:y1, x0:x1], dark[y0:y1, x0:x1]; H, W = M.shape
    ink = np.clip(.55*dots(np.clip(dark*.95, 0, 1), 7) + .75*np.clip(dark - .42, 0, 1)*1.6, 0, 1)[..., None]; rgb = paper(H, W, np.array([232, 221, 198.]), 60)*(1 - ink) + INK*ink; out = snip((M > .5).astype(np.float32), 9, 5); A = np.clip(M*1.5 - .25, 0, 1)[..., None]
    rgb = paper(H, W, np.array([244, 237, 220.]), 61)*(1 - A) + rgb*A; save('hand', rgb, out); print('hand', H, W)

if 'man' in PART:
    im = cv2.imread(glob.glob(f'{DL}/man.jpg')[0]); k = 1500/im.shape[0]; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); H, W = im.shape[:2]; g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)/255.; bgv = np.median(g[100:300, 100:300])
    d = np.clip((bgv - .035 - g)/.10, 0, 1); d[:30] = 0; d[-40:] = 0; d[:, :60] = 0; d[:, -60:] = 0; f = (sm(d, 9) > .22).astype(np.uint8); f = cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((41, 41))); n, lab, st, _ = cv2.connectedComponentsWithStats(f); f = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f = np.zeros_like(f); cv2.drawContours(f, cs, -1, 1, -1); dark = np.clip((bgv - g)*1.7 + .22, 0, 1); ink = np.clip(.7*dots(dark, 7) + .7*np.clip(dark - .5, 0, 1)*2, 0, 1)[..., None]; A = sm(f, 1.5)[..., None]
    rgb = paper(H, W, np.array([243, 236, 219.]), 71)*(1 - A) + (paper(H, W, np.array([226, 214, 190.]), 70)*(1 - ink) + INK*ink)*A; o = snip(f.astype(np.float32), 9, 5); ys, xs = np.where(o > .1); s = np.s_[max(0, ys.min() - 4):ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]; save('man', rgb[s], o[s]); print('man', o[s].shape)

FL = [l.split(':') for l in subprocess.check_output(['fc-list', ':', 'file', 'family', 'style'], text=True).splitlines()]
def font(name, size, bold=True):
    c = [(l[0], ':'.join(l[1:])) for l in FL if name.lower() in l[1].lower() and l[0].endswith(('.otf', '.ttf', '.pfb', '.t1', '.ttc'))]; b = [x for x in c if ('Bold' in x[1]) == bold and 'Italic' not in x[1] and 'Oblique' not in x[1]] or c; return ImageFont.truetype(b[0][0], size)
if 'news' in PART:
    body = open(__file__.replace('tools/prep.py', 'script.txt')).read().replace('\n', ' ').replace('...', '.'); words = body.split()
    heads = [('BENIN CITY', 'THE PALACE EMPTIED'), ('SOLD IN LONDON', 'A KING\'S HEAD IN BRONZE'), ('THE OBA', 'SENT AWAY TO CALABAR'), ('TWELVE HUNDRED MEN', 'MARCH ON THE CITY'), ('ASKED TO WAIT', 'THEY KEPT GOING'), ('THOUSANDS GONE', 'TREASURES OF BENIN')]
    HM = np.load(f'{TX}/headmask.npy'); hb = cv2.imread(f'{DL}/head_cle.jpg')[420:2860, 420:2230]; hb = cv2.resize(cv2.cvtColor(hb, cv2.COLOR_BGR2GRAY), (HM.shape[1], HM.shape[0]))/255.
    for n in range(5):
        W, H = 1300, 1700; L = Image.new('L', (W, H), 0); D = ImageDraw.Draw(L); r = np.random.default_rng(100 + n); bf = font('C059', 21, False); y = 60; h1, h2 = heads[n]
        big = 170
        while D.textlength(h1, font('Nimbus Roman' if n % 2 else 'C059', big)) > W - 120: big -= 4
        f = font('Nimbus Roman' if n % 2 else 'C059', big); D.text((W/2, y), h1, 235, f, anchor='mt'); y += int(big*.86) + 14; D.line((60, y, W - 60, y), 220, 4); y += 18; f = font('TeX Gyre Bonum', 46, False); D.text((W/2, y), h2, 225, f, anchor='mt'); y += 62; D.line((60, y, W - 60, y), 220, 2); y += 16
        cw = (W - 120 - 3*24)/4; pos = int(r.integers(0, len(words)))
        for c in range(4):
            x = 60 + c*(cw + 24); yy = y
            if c: D.line((x - 12, y, x - 12, H - 60), 150, 2)
            while yy < H - 80:
                if r.random() < .035 and yy > y + 100: f = font('C059', 30); hd = heads[int(r.integers(6))][0].title(); D.line((x + 40, yy + 10, x + cw - 40, yy + 10), 190, 2); D.text((x + cw/2, yy + 22), hd, 225, f, anchor='mt', font_size=None) if D.textlength(hd, f) < cw else None; yy += 66; continue
                ln = []; 
                while True:
                    w_ = words[pos % len(words)]
                    if D.textlength(' '.join(ln + [w_]), bf) > cw: break
                    ln.append(w_); pos += 1
                tw = sum(D.textlength(q, bf) for q in ln); g = (cw - tw)/max(1, len(ln) - 1); xx = x
                for q in ln: D.text((xx, yy), q, 215, bf); xx += D.textlength(q, bf) + g
                yy += 25
        a = np.array(L)/255.
        if n in (1, 4):
            bh, bw = 620, int(620*HM.shape[1]/HM.shape[0]) + 60; bx, by = (60 + int(cw) + 24, y + 150) if n == 1 else (60 + 2*int(cw + 24), y + 420); a[by - 16:by + bh + 16, bx - 16:bx + bw + 16] = 0; q = cv2.resize(hb, (bw, bh)); a[by:by + bh, bx:bx + bw] = dots(np.clip(1.0 - q**.6*1.15, .08, .95), 6)*.9
        a = np.clip(sm(a, .7)*1.15*(.72 + .5*noise(H, W, 9, n, 3)), 0, 1)[..., None]; p = paper(H, W, np.array([[221, 214, 198.], [228, 222, 208.], [213, 205, 188.], [224, 217, 202.], [217, 210, 195.]][n]), 200 + n, 1.4); rgb = p*(1 - a) + INK*a
        d = torn_rect(H, W, 24, 300 + n, 34); core = np.clip(1 - (d - 5 - 13*noise(H, W, 26, 310 + n))/2.5, 0, 1)[..., None]; rgb = rgb*(1 - core) + paper(H, W, np.array([249, 246, 238.]), 320 + n)*core; al = ss(d)
        if n == 1: Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(f'{TX}/plain.png')
        save(f'news{n}', rgb, al)
    # the front sheet with the hole: page 0 at the size of 3.5 x 4.576 units, hole lined up by the film
    d = np.load(f'{TX}/tear.npy'); k = 1300/3.7; hw_, hh_ = int(2.3*k), int(2.3*k*d.shape[0]/d.shape[1]); q = cv2.resize(d, (hw_, hh_))*hw_/d.shape[1]; im = np.array(Image.open(f'{TX}/news0.png')).astype(np.float32); H, W = im.shape[:2]; Q = np.full((H, W), -99, np.float32); y0, x0 = H//2 - hh_//2 - 35, W//2 - hw_//2; Q[y0:y0 + hh_, x0:x0 + hw_] = q; Q += 7
    c = np.clip(1 - (-Q - 5 - 9*noise(H, W, 20, 350))/2, 0, 1)*(Q < 0); im[..., :3] = im[..., :3]*(1 - c[..., None]) + paper(H, W, np.array([249, 246, 238.]), 351)*c[..., None]; save('front', im[..., :3], im[..., 3]/255.*ss(-Q)); print('news')

if 'letters' in PART:
    fs = ['C059', 'Nimbus Sans Narrow', 'TeX Gyre Bonum', 'Caladea', 'Latin Modern Mono', 'P052', 'Nimbus Roman', 'Liberation Sans', 'DejaVu Serif', 'Courier 10 Pitch', 'TeX Gyre Adventor']; k = 0
    news = np.array(Image.open(f'{TX}/plain.png')).astype(np.float32)
    for word, tag, cols in (('1957', 'y', 'kcrn'), ('£750', 'p', 'rckc'), ('STOLEN', 's', 'rkcrkc')):
        for i, ch in enumerate(word):
            S = 420; r = np.random.default_rng(500 + k); c = cols[i]; f = font(fs[(k*3 + i) % len(fs)], 300); L = Image.new('L', (S, S), 0); D = ImageDraw.Draw(L); bb = D.textbbox((0, 0), ch, f); tw, th = bb[2] - bb[0], bb[3] - bb[1]; f = font(fs[(k*3 + i) % len(fs)], int(300*250/max(th, tw*.95, 1))); bb = D.textbbox((0, 0), ch, f); tw, th = bb[2] - bb[0], bb[3] - bb[1]; D.text((S/2 - tw/2 - bb[0], S/2 - th/2 - bb[1]), ch, 255, f); a = sm(np.array(L)/255., .8)[..., None]*(.86 + .2*noise(S, S, 6, k, 2)[..., None])
            bg, fg = {'k': (np.array([34, 31, 30.]), CREAM), 'c': (CREAM + 6, INK), 'r': (RED, CREAM + 8), 'n': (CREAM, RED)}[c]; p = paper(S, S, bg, 600 + k, .7 if c != 'k' else .45)
            if c == 'n': p = news[700:700 + S, 200:200 + S]*.55 + p*.45
            rgb = p*(1 - np.clip(a, 0, 1)) + fg*np.clip(a, 0, 1); hw, hh = max(tw/2 + 44, 92), max(th/2 + 40, 150); q = np.array([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]) + r.uniform(-15, 15, (4, 2)); m = np.zeros((S, S), np.uint8); cv2.fillPoly(m, [(q + S/2).astype(np.int32)], 1); save(f'{tag}{i}', rgb, sm(m, .8)); k += 1
    print('letters', k)

if 'scraps' in PART:
    for i, (c, w, h) in enumerate([(RED, 700, 520), (np.array([32, 29, 28.]), 640, 460), (CREAM, 620, 420), (RED, 420, 640), (np.array([32, 29, 28.]), 460, 620)]):
        d = torn_rect(h, w, 44, 700 + i, 58); co = np.clip(1 - (d - 4 - 15*noise(h, w, 24, 710 + i))/2.5, 0, 1)[..., None]; rgb = paper(h, w, c, 720 + i, .7)*(1 - co) + paper(h, w, np.array([249, 246, 238.]), 730 + i)*co; save(f'scrap{i}', rgb, ss(d))
    save('red', paper(1400, 1100, RED, 760, .9), np.ones((1400, 1100))); t = paper(150, 420, np.array([222, 200, 148.]), 770, .8); m = np.zeros((150, 420), np.float32); m[8:-8, 14:-14] = 1; zz = ragged(m, 5, 9, 771); save('tape', t, ss(zz)*.80)
    b = noise(512, 512, 7, 800, 3)*.6 + noise(512, 512, 90, 801)*.4; b = (b + b[::-1] + b[:, ::-1] + b[::-1, ::-1])/4; b = (b - b.min())/(b.max() - b.min()); Image.fromarray((b*255).astype(np.uint8)).save(f'{TX}/bump.png'); print('scraps')
