"""The painted sets. Each one is a list of layers from far to near; they are painted once and kept in a cache folder."""
import os, sys; from paint import *; from people import *
CACHE = os.environ.get('CACHE', '/tmp/xmas-cache')
GREEN = [hexc(x) for x in ('0f2a2c', '1c4438', '3a6b44', '7d9a4c', 'd2c069')]
FAR = [hexc(x) for x in ('4f7f78', '6d9a84', '98b587', 'd8cd8e')]
MID = [hexc(x) for x in ('1f4a47', '336652', '5b8a58', 'a9b062')]
NEAR = [hexc(x) for x in ('071617', '0c2422', '17392c', '2b5636')]

def grad(c, stops, y0=-B, y1=H + B):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(u, *hexc(h)) for u, h in stops]; c.set_source(g); c.paint()
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.35, *col, a*.45); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()

def garden():
    out = []; r = np.random.default_rng(4)
    s, c = new(); grad(c, [(0, '2d6a6c'), (.28, '6fa088'), (.5, 'ecd493'), (.62, 'f3c983'), (.75, '8aa56c'), (1, '3b6a4a')]); glow(c, 420, 830, 720, hexc('fff0b8'), .9); out.append(water(arr(s), 1, 0, .22, 0))
    s, c = new()
    for x, h, w, k in ((-60, 1000, 46, 1), (150, 1120, 40, 2), (330, 980, 34, 3), (560, 1090, 42, 4), (800, 1010, 38, 5), (1010, 1130, 46, 6), (1180, 1000, 40, 7)): tree(c, x, 1160 + 10*(k % 3), h, w, k, hexc('5d8477'), hexc('426a63'), FAR, 420, 30, None, 1.5, r.uniform(-40, 40), False)
    cluster(c, 540, 1190, 900, 60, 700, 38, FAR, r); out.append(water(arr(s), 2, .2, .25))
    s, c = new()
    for x, h, w, k in ((20, 1260, 86, 11), (1040, 1300, 96, 12), (330, 1190, 58, 13)): tree(c, x, 1290, h, w, k, hexc('2f4a42'), hexc('173029'), MID, 1100, 40, hexc('1f4a47'), 1.35, r.uniform(-50, 50))
    cluster(c, 540, 1330, 900, 85, 1100, 46, MID, r, hexc('1f4a47'))
    for k in range(26): fern(c, r.uniform(-120, 1200), 1330, r.uniform(150, 250), -math.pi/2 + r.uniform(-.9, .9), MID, r)
    out.append(water(arr(s), 3, .3, .28))
    s, c = new(); tree(c, 735, 1500, 1420, 150, 21, hexc('5a4030'), hexc('2a1b18'), GREEN, 2600, 50, hexc('0f2a2c'), 1.25, 40)       # the big tree he hides behind
    for k in range(9): ink(c, [(735 + r.uniform(-150, 150), 1500), (735 + r.uniform(-240, 260), 1540)], 22, hexc('4b3428'))
    out.append(water(arr(s), 4, .3, .3))
    s, c = new(); cluster(c, 540, 1660, 950, 210, 1500, 62, GREEN[:4], r, hexc('0f2a2c'))
    for k in range(46): fern(c, r.uniform(-140, 1220), 1560 + r.uniform(-30, 120), r.uniform(230, 400), -math.pi/2 + r.uniform(-.95, .95), GREEN[:4], r, hexc('0f2a2c'))
    cluster(c, 540, 1960, 950, 260, 1200, 80, NEAR, r, hexc('071617')); out.append(water(arr(s), 5, .3, .28))
    s, c = new()                                # out-of-focus leaves close to the eye
    for x, y, rx, ry in ((-70, 120, 330, 300), (1150, 40, 330, 330), (-120, 1500, 230, 420), (1210, 1560, 230, 420)): cluster(c, x, y, rx, ry, 110, 190, NEAR, r)
    a = arr(s).astype(np.float32); out.append(cv2.GaussianBlur(a, (0, 0), 13).astype(np.uint8)); return out

def ground():
    """close to the earth: soil, fallen leaves, blurred garden behind"""
    out = []; r = np.random.default_rng(8)
    s, c = new(); grad(c, [(0, '1d4a46'), (.35, '6d9266'), (.52, 'd9bf7c'), (.6, '6f7f4c'), (1, '3b3a2a')])
    for k in range(16): x = r.uniform(-100, 1180); c.rectangle(x, -B, r.uniform(30, 90), 1350); c.set_source_rgba(*hexc('1b3d38'), .55); c.fill()
    for k in range(90): c.arc(r.uniform(-100, 1180), r.uniform(-100, 1000), r.uniform(20, 70), 0, 7); c.set_source_rgba(*mix(hexc('3a6b44'), hexc('e8d48a'), r.random()), .35); c.fill()
    out.append(cv2.GaussianBlur(arr(s), (0, 0), 20))
    s, c = new(); shape(c, [(-300, 1190), (100, 1165), (560, 1180), (980, 1160), (1400, 1190), (1500, 2300), (-400, 2300)], hexc('5b4630'))
    for k in range(1100): y = 1180 + (r.random()**1.3)*900; q = .35 + (y - 1180)/620; leaf(c, r.uniform(-160, 1240), y, 74*q, r.uniform(0, 6.3), mix(mix(hexc('6b4a2c'), hexc('b98a44'), r.random()), hexc('4d6a3a'), .75*(r.random() < .35)), 1, hexc('3a2a1c'), .34)
    out.append(water(arr(s), 9, .3, .3))
    s, c = new()
    for k in range(20): fern(c, (r.uniform(-200, 160) if k % 2 else r.uniform(920, 1280)), 2060, r.uniform(500, 900), -math.pi/2 + r.uniform(-.5, .5), NEAR, r)
    out.append(cv2.GaussianBlur(arr(s), (0, 0), 7)); return out

def stable():
    out = []; r = np.random.default_rng(12)
    s, c = new(); grad(c, [(0, '0d1436'), (.4, '20305f'), (.62, '4d5a86'), (.7, '6d6c8e')]); out.append(water(arr(s), 20, 0, .3, 0))
    s, c = new()
    for k in range(230): x, y, q = r.uniform(-160, 1240), r.uniform(-160, 1000), r.random(); c.arc(x, y, 1.2 + 3.2*q**4, 0, 7); c.set_source_rgba(1, .96, .82, .35 + .65*q); c.fill()
    out.append(arr(s))
    s, c = new(); shape(c, [(-300, 1120), (60, 1010), (330, 1060), (620, 985), (900, 1050), (1400, 1000), (1400, 2300), (-300, 2300)], hexc('2c3560'))
    for k in range(17):                         # small flat-roofed houses of Bethlehem on the hill
        x = -40 + k*74 + r.uniform(-14, 14); w, h = r.uniform(50, 84), r.uniform(34, 76); y = 1040 + 18*math.sin(k*1.3); c.rectangle(x, y - h, w, h + 40); c.set_source_rgb(*mix(hexc('39416c'), hexc('4c5078'), r.random())); c.fill()
        if r.random() < .45: c.rectangle(x + w*.35, y - h*.65, 9, 14); c.set_source_rgb(*hexc('f2c36b')); c.fill()
    out.append(water(arr(s), 21, .2, .25))
    s, c = new(); wood, wd = hexc('6d4a34'), hexc('33211c')
    shape(c, [(-300, 1420), (300, 1385), (800, 1390), (1400, 1420), (1400, 2300), (-300, 2300)], hexc('6e5138'))
    g = cairo.LinearGradient(0, 640, 0, 1420); g.add_color_stop_rgb(0, *hexc('2b1c22')); g.add_color_stop_rgb(1, *hexc('6b4430')); c.move_to(110, 1410); c.line_to(130, 760); c.line_to(950, 760); c.line_to(970, 1410); c.close_path(); c.set_source(g); c.fill()
    for k in range(11): x = 140 + k*80; ink(c, [(x, 770), (x + r.uniform(-6, 6), 1400)], 5, hexc('2b1a18'), .7)
    for x in (120, 960): tube(c, [(x, 1420), (x, 740)], 44, wood, wd, 6)
    tube(c, [(80, 760), (1000, 760)], 40, wood, wd, 6)
    shape(c, [(10, 790), (160, 640), (540, 540), (920, 640), (1070, 790), (1000, 800), (540, 650), (80, 800)], hexc('8a6a3c'), wd, 6, False)
    for k in range(260): u = r.random(); x = 20 + 1040*u; y = 560 + 250*abs(u - .5)*2*.95 + r.uniform(-10, 60); ink(c, [(x, y), (x + (u - .5)*60 + r.uniform(-20, 20), y + r.uniform(40, 80))], 5, mix(hexc('c79a50'), hexc('6b4e2c'), r.random()))
    out.append(water(arr(s), 22, .3, .3))
    s, c = new()                                # the manger and the straw
    for k in range(500): x = 540 + r.normal()*330; ink(c, [(x, 1500 + r.uniform(-40, 110)), (x + r.uniform(-60, 60), 1500 + r.uniform(-50, 110))], 5, mix(hexc('d9ae5c'), hexc('80602f'), r.random()))
    for q in ([(395, 1520), (500, 1300)], [(500, 1520), (395, 1300)], [(585, 1520), (690, 1300)], [(690, 1520), (585, 1300)]): tube(c, q, 20, wood, wd, 5)
    for k in range(90): x = r.uniform(390, 690); ink(c, [(x, 1318), (x + r.uniform(-45, 45), 1318 - r.uniform(20, 66))], 5, mix(hexc('f0cb78'), hexc('b0813f'), r.random()))
    out.append(water(arr(s), 23, .25, .25, 3)); s, c = new()
    cl, cd = hexc('f4ead2'), hexc('b79d7c')     # the baby, wrapped in cloths (Luke 2:7)
    shape(c, [(436, 1290), (470, 1256), (560, 1250), (650, 1272), (668, 1300), (600, 1326), (480, 1326)], cl, INK, 4)
    for k in range(6): x = 506 + k*26; ink(c, [(x, 1254 + k*2), (x + 18, 1290), (x + 6, 1322)], 4, cd)
    c.arc(458, 1272, 31, 0, 7); c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.set_line_width(13); c.arc(458, 1272, 29, 2.0, 5.2); c.set_source_rgb(*cl); c.stroke(); ink(c, [(458, 1276), (464, 1279), (470, 1276)], 3); ink(c, [(474, 1272), (479, 1275), (484, 1271)], 3)
    out.append(water(arr(s), 24, .25, .2, 3)); s, c = new()
    shape(c, [(372, 1312), (708, 1312), (676, 1400), (404, 1400)], wood, wd, 6, False); ink(c, [(390, 1356), (690, 1356)], 5, wd)
    out.append(water(arr(s), 25, .25, .25, 3)); return out

def close():
    """right up against the tree: blurred garden, big bark, leaves in front"""
    out = []; r = np.random.default_rng(31); f = np.zeros((LH, LW, 3), np.float32)
    for l in load('garden')[:3]: f = over(f, l)
    f = cv2.warpAffine(f, np.float32([[2.1, 0, -420], [0, 2.1, -1500]]), (LW, LH), borderMode=cv2.BORDER_REFLECT); f = cv2.GaussianBlur(f, (0, 0), 20)*.8; out.append(np.dstack([f, np.full((LH, LW), 255.)]).astype(np.uint8))
    s, c = new(); bark, dark = hexc('5a4030'), hexc('2a1b18'); L = [(640, -300), (618, 200), (640, 700), (612, 1200), (590, 1700), (520, 2300)]; q = curve(L); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.line_to(1500, 2300); c.line_to(1500, -300); c.close_path(); c.set_source_rgb(*bark); c.fill_preserve(); c.save(); c.clip()
    g = cairo.LinearGradient(600, 0, 1250, 0); g.add_color_stop_rgba(0, *hexc('b98a58'), .55); g.add_color_stop_rgba(.12, *dark, 0); g.add_color_stop_rgba(1, *dark, .85); c.set_source(g); c.paint()
    for k in range(70): x = r.uniform(640, 1250); y = r.uniform(-300, 2000); l = r.uniform(200, 620); ink(c, [(x, y), (x + r.uniform(-26, 26), y + l/3), (x + r.uniform(-26, 26), y + l*2/3), (x + r.uniform(-20, 20), y + l)], r.uniform(5, 13), dark, .7)
    c.restore(); ink(c, L, 13, dark); out.append(water(arr(s), 32, .3, .35, 7))
    s, c = new()
    for x, y, rx, ry, n in ((60, 1640, 420, 330, 60), (900, 1800, 500, 260, 60), (-60, 250, 300, 300, 34)): cluster(c, x, y, rx, ry, n, 250, NEAR + [hexc('3f7040')], r, hexc('071617'))
    out.append(cv2.GaussianBlur(water(arr(s), 33, .3, .3), (0, 0), 5)); return out

def load(name):
    p = f'{CACHE}/{name}.npz'
    if not os.path.exists(p): os.makedirs(CACHE, exist_ok=True); L = globals()[name](); np.savez(p, *L)
    z = np.load(p); return [z[k] for k in z.files]
if __name__ == '__main__':
    L = load(sys.argv[1]); f = np.zeros((H, W, 3), np.float32)
    for l in L: f = over(f, l[B:B + H, B:B + W])
    cv2.imwrite(sys.argv[2], f)
