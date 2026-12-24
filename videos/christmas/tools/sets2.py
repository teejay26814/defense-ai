"""The painted sets for the rest of the story (same rules as sets.py)."""
import sets; from sets import *
DRY = [hexc(x) for x in ('2b2422', '4a3b33', '6f5a48', '94795a')]
def twigs(c, x, y, l, ang, w, col, r, d=4):
    if d == 0 or l < 16: return
    m = ang + r.uniform(-.22, .22); e = (x + math.cos(m)*l, y + math.sin(m)*l); ink(c, [(x, y), ((x + e[0])/2 + r.uniform(-1, 1)*l*.08, (y + e[1])/2), e], w, col, taper=.55)
    for k in range(2 + (r.random() < .4)): twigs(c, *e, l*r.uniform(.58, .8), m + r.uniform(-.85, .85), w*.62, col, r, d - 1)
def bare(c, x, y, h, w, seed, bark, dark, lean=0., line=True):
    r = np.random.default_rng(seed)
    for k in range(9): u = .5 + .055*k; s = -1 if k % 2 else 1; twigs(c, x + lean*u, y - h*u, h*r.uniform(.13, .2), -math.pi/2 + s*r.uniform(.5, 1.25), w*.3, bark, r)
    tree(c, x, y, h, w, seed, bark, dark, DRY, 0, 20, None, 1, lean, line)
def bramble(c, x, y, l, r, col=hexc('1d1516'), w=9):
    a = -math.pi/2 + r.uniform(-1.1, 1.1); p = [(x, y)]
    for k in range(12): a += r.uniform(-.1, .35)*(1 if a > -math.pi/2 else -1); p.append((p[-1][0] + math.cos(a)*l/12, p[-1][1] + math.sin(a)*l/12))
    ink(c, p, w, col, taper=.3)
    for k in range(1, 12):
        for s in (-1, 1): d = math.atan2(p[k][1] - p[k - 1][1], p[k][0] - p[k - 1][0]) + s*1.2; c.move_to(p[k][0] - w*.5, p[k][1]); c.line_to(p[k][0] + math.cos(d)*w*2.6, p[k][1] + math.sin(d)*w*2.6); c.line_to(p[k][0] + w*.5, p[k][1]); c.set_source_rgb(*col); c.fill()
def earth(c, y, col, dark, r, x0=-300, x1=1400, cracks=60, wob=16):
    shape(c, [(x0, y + 10)] + [(x0 + (x1 - x0)*u, y + r.uniform(-wob, wob)) for u in np.linspace(.1, .9, 7)] + [(x1, y), (x1 + 50, 2300), (x0 - 50, 2300)], col)
    for k in range(cracks): x, yy = r.uniform(x0, x1), y + 30 + 650*r.random()**1.4; q = .4 + (yy - y)/600; ink(c, [(x, yy), (x + 40*q, yy + r.uniform(-12, 12)*q), (x + 85*q, yy + r.uniform(-14, 14)*q), (x + 130*q, yy + r.uniform(-22, 22)*q)], 5*q, dark, .7)
def litter(c, y, n, pal, r, x0=-160, x1=1240, dy=700, size=54):
    for k in range(n): yy = y + 12 + dy*r.random()**1.3; q = .4 + (yy - y)/620; leaf(c, r.uniform(x0, x1), yy, size*q, r.uniform(0, 6.3), mix(pal[1], pal[-1], r.random()), 1, pal[0], .3)

def dead():
    """the same garden, after"""
    out = []; r = np.random.default_rng(41)
    s, c = new(); grad(c, [(0, '2c3040'), (.35, '5d5c69'), (.55, 'a89c8c'), (.63, '8d8078'), (1, '3d3535')]); out.append(water(arr(s), 41, 0, .3, 0))
    s, c = new(); [bare(c, x, 1170 + 10*(k % 3), h, w, k, hexc('7d7a80'), hexc('5f5c66'), 0, False) for x, h, w, k in ((-60, 1000, 40, 1), (150, 1120, 34, 2), (330, 980, 30, 3), (560, 1090, 36, 4), (800, 1010, 34, 5), (1010, 1130, 40, 6), (1180, 1000, 36, 7))]; out.append(water(arr(s), 42, .2, .25))
    s, c = new(); [bare(c, x, 1300, h, w, k, hexc('4b454b'), hexc('28232a')) for x, h, w, k in ((20, 1260, 86, 11), (1040, 1300, 96, 12), (330, 1190, 58, 13))]; earth(c, 1262, hexc('6a5b52'), hexc('3a2e2c'), r); litter(c, 1262, 260, DRY, r, dy=300, size=40); out.append(water(arr(s), 43, .3, .28))
    s, c = new(); bare(c, 735, 1500, 1420, 150, 21, hexc('5a4a42'), hexc('231a1a'), 40); [ink(c, [(735 + r.uniform(-150, 150), 1500), (735 + r.uniform(-240, 260), 1540)], 22, hexc('463833')) for k in range(9)]; out.append(water(arr(s), 44, .3, .3))
    s, c = new(); earth(c, 1500, hexc('4d403a'), hexc('231a1a'), r, cracks=90); litter(c, 1490, 420, DRY, r); [bramble(c, r.uniform(-120, 1200), r.uniform(1560, 1980), r.uniform(200, 420), r) for k in range(46)]; out.append(water(arr(s), 45, .3, .3)); return out

def woods():
    """a long row of dead trees for the camera to slide past"""
    out = []; r = np.random.default_rng(51); w_ = 2900
    s, c = new(); grad(c, [(0, '1c2233'), (.4, '3f4557'), (.6, '7c7a80'), (.66, '655d62'), (1, '2a2426')]); out.append(water(arr(s), 51, 0, .3, 0))
    s, c = new(w_); [bare(c, x, 1190, r.uniform(950, 1150), r.uniform(30, 46), k + 60, hexc('565a6a'), hexc('43475a'), 0, False) for k, x in enumerate(range(-120, 2700, 175))]; earth(c, 1175, hexc('565058'), hexc('36323c'), r, -300, 2900, 40); out.append(water(arr(s), 52, .2, .25))
    s, c = new(w_); [bare(c, x, 1500, 1500, 165, 71 + k, hexc('4c3f3c'), hexc('1c1518'), 20) for k, x in enumerate((330, 1130, 1930))]; out.append(water(arr(s), 53, .3, .3))
    s, c = new(w_); earth(c, 1490, hexc('3f3533'), hexc('1b1416'), r, -300, 2900, 120); litter(c, 1490, 700, DRY, r, -160, 2700); [bramble(c, r.uniform(-120, 2650), r.uniform(1600, 2000), r.uniform(180, 380), r) for k in range(70)]; out.append(water(arr(s), 54, .3, .3)); return out

def soil():
    out = []; r = np.random.default_rng(61); f = np.zeros((LH, LW, 3), np.float32)
    for l in load('dead')[:4]: f = over(f, l)
    f = cv2.GaussianBlur(cv2.warpAffine(f, np.float32([[1.5, 0, -700], [0, 1.5, -760]]), (LW, LH), borderMode=cv2.BORDER_REFLECT), (0, 0), 15)*.62; out.append(np.dstack([f, np.full((LH, LW), 255.)]).astype(np.uint8))
    s, c = new(); earth(c, 1240, hexc('5b4a40'), hexc('221819'), r, cracks=120, wob=12); litter(c, 1240, 240, DRY, r, size=70)
    for k in range(22): bramble(c, (r.uniform(-140, 200) if k % 2 else r.uniform(900, 1240)), r.uniform(1300, 1560), r.uniform(260, 520), r, w=12)
    out.append(water(arr(s), 62, .3, .3)); s, c = new(); [bramble(c, (r.uniform(-160, 260) if k % 2 else r.uniform(840, 1260)), 2050, r.uniform(420, 700), r, hexc('0e0a0c'), 20) for k in range(16)]; out.append(cv2.GaussianBlur(arr(s), (0, 0), 6)); return out

def hill():
    out = []; r = np.random.default_rng(71); s, c = new(); shape(c, [(-300, 1180), (100, 1120), (500, 1160), (900, 1090), (1400, 1150), (1400, 2300), (-300, 2300)], hexc('7d8a7a')); shape(c, [(-300, 1260), (300, 1230), (700, 1250), (1400, 1190), (1400, 2300), (-300, 2300)], hexc('66745c')); out.append(water(arr(s), 71, .2, .25))
    s, c = new(); shape(c, [(-300, 1470), (200, 1410), (560, 1392), (900, 1412), (1400, 1500), (1400, 2300), (-300, 2300)], hexc('5a5a3c')); 
    for k in range(1500): x, y = r.uniform(-160, 1240), 1400 + 650*r.random()**1.2; ink(c, [(x, y), (x + r.uniform(-10, 10), y - r.uniform(18, 46))], 4, mix(hexc('3f4730'), hexc('9a9152'), r.random()), .9)
    out.append(water(arr(s), 72, .25, .3)); s, c = new(); tree(c, 930, 1450, 620, 80, 73, hexc('6a5644'), hexc('2f2521'), [hexc(x) for x in ('2c3d30', '55694a', '8a9a68', 'b4b985')], 1200, 26, hexc('2c3d30'), 1.25, -50); out.append(water(arr(s), 73, .3, .3)); return out

def house(c, x, y, w, h, col, r, lit=.4):
    d = mix(col, hexc('0d1228'), .4); c.rectangle(x, y - h, w, h + 60); c.set_source_rgb(*col); c.fill(); c.rectangle(x + w*.7, y - h, w*.3, h + 60); c.set_source_rgba(*d, .6); c.fill(); c.rectangle(x - 4, y - h - 9, w + 8, 12); c.set_source_rgb(*mix(col, (1, 1, 1), .12)); c.fill(); ink(c, [(x, y - h), (x, y + 20)], 3, hexc('141833'), .8); ink(c, [(x + w, y - h), (x + w, y + 20)], 3, hexc('141833'), .8)
    for q in (.22, .5):
        c.rectangle(x + w*q, y - h*.62, w*.13, h*.24); c.set_source_rgb(*(hexc('f6c46a') if r.random() < lit else hexc('161b36'))); c.fill()
STABLE = (742, 1262)
def town():
    out = []; r = np.random.default_rng(81); s, c = new(); shape(c, [(-300, 900), (60, 830), (330, 870), (640, 800), (900, 860), (1400, 820), (1400, 2300), (-300, 2300)], hexc('2b355f'))
    for k in range(20): house(c, -150 + k*68 + r.uniform(-16, 16), 900 + 26*math.sin(k*.9), r.uniform(56, 90), r.uniform(46, 90), mix(hexc('3a446f'), hexc('57597f'), r.random()), r, .35)
    out.append(water(arr(s), 81, .2, .25, 2)); s, c = new(); shape(c, [(-300, 1090), (200, 1030), (520, 1080), (900, 1040), (1400, 1090), (1400, 2300), (-300, 2300)], hexc('242c52'))
    for k in range(13): x = -160 + k*108 + r.uniform(-20, 20); house(c, x, 1120 + 24*math.sin(k*1.7), r.uniform(90, 130), r.uniform(80, 150), mix(hexc('414a76'), hexc('6a6786'), r.random()), r, .5)
    out.append(water(arr(s), 82, .25, .28, 2)); s, c = new(); shape(c, [(-300, 1290), (200, 1250), (700, 1262), (1400, 1240), (1400, 2300), (-300, 2300)], hexc('1c2344')); x, y = STABLE; wood, wd = hexc('6d4a34'), hexc('1f1518')
    c.rectangle(x - 92, y - 120, 184, 124); c.set_source_rgb(*hexc('f0b25c')); c.fill(); [tube(c, [(x + q, y + 6), (x + q, y - 126)], 13, wood, wd, 3) for q in (-98, 98)]; shape(c, [(x - 140, y - 118), (x, y - 196), (x + 140, y - 118), (x + 120, y - 104), (x, y - 168), (x - 120, y - 104)], hexc('8a6a3c'), wd, 4, False)
    shape(c, [(x - 26, y - 22), (x + 26, y - 22), (x + 19, y - 2), (x - 19, y - 2)], wood, wd, 3, False); robed(c, x - 58, y + 2, .22, hexc('75473a'), hexc('c39a5e'), 1, .5, .5); robed(c, x + 58, y + 2, .21, hexc('3b5a86'), hexc('eadfc8'), -1, .8, .5)
    for k in range(500): px, py = r.uniform(-160, 1240), 1290 + 640*r.random()**1.2; ink(c, [(px, py), (px + r.uniform(-12, 12), py - r.uniform(18, 44))], 4, mix(hexc('141a36'), hexc('38426c'), r.random()), .9)
    out.append(water(arr(s), 83, .25, .25, 3)); return out

def road():
    out = []; r = np.random.default_rng(91); s, c = new(); grad(c, [(0, '7fb0c4'), (.35, 'cfe0d2'), (.5, 'f7e6b4'), (.6, 'f2d596')]); glow(c, 540, 860, 640, hexc('fff6d0'), .95); out.append(water(arr(s), 91, 0, .2, 0))
    s, c = new(); shape(c, [(-300, 930), (160, 850), (460, 920), (800, 840), (1400, 930), (1400, 2300), (-300, 2300)], hexc('a9b98c')); shape(c, [(-300, 1060), (300, 990), (760, 1030), (1400, 970), (1400, 2300), (-300, 2300)], hexc('c2b26c'))
    c.move_to(520, 1000); c.curve_to(430, 1120, 700, 1180, 560, 1330); c.curve_to(470, 1450, 300, 1700, 180, 2200); c.line_to(1000, 2200); c.curve_to(900, 1700, 800, 1480, 730, 1330); c.curve_to(760, 1180, 520, 1120, 560, 1000); c.close_path(); c.set_source_rgb(*hexc('ecd9a6')); c.fill()
    for k in range(1700):
        y = 1040 + 900*r.random()**1.1; x = r.uniform(-160, 1240); hw = 30 + (y - 1000)*.42; cx = 590 - (y - 1330)*.02
        if abs(x - cx) > hw: q = .4 + (y - 1000)/800; ink(c, [(x, y), (x + r.uniform(-16, 16)*q, y - r.uniform(40, 90)*q)], 5*q, mix(hexc('8d8a3e'), hexc('f0d680'), r.random()), .9)
    out.append(water(arr(s), 92, .2, .25)); s, c = new(); [tree(c, x, y, h, w, k, hexc('7a6148'), hexc('3b2d24'), [hexc(q) for q in ('3b5540', '6b8655', 'a3b36c', 'dcd58f')], 1100, 28, hexc('3b5540'), 1.3, l) for x, y, h, w, k, l in ((60, 1330, 640, 74, 94, 50), (1010, 1240, 520, 60, 95, -30))]; out.append(water(arr(s), 93, .3, .3)); return out

def calvary():
    out = []; r = np.random.default_rng(101); s, c = new(); grad(c, [(0, '0f0d18'), (.3, '2a1c2a'), (.48, '6b3236'), (.6, 'c07848')]); glow(c, 540, 900, 520, hexc('ffd9a0'), .75); out.append(water(arr(s), 101, 0, .45, 0))
    s, c = new()
    for k in range(60): c.save(); c.translate(r.uniform(-200, 1280), r.uniform(-150, 620)); c.scale(r.uniform(1.6, 3), 1); c.arc(0, 0, r.uniform(50, 130), 0, 7); c.restore(); c.set_source_rgba(*mix(hexc('0b0a12'), hexc('3a2230'), r.random()), .55); c.fill()
    out.append(cv2.GaussianBlur(water(arr(s), 102, .2, .4, 10), (0, 0), 16)); s, c = new(); k = hexc('120c10'); shape(c, [(-300, 1420), (60, 1330), (330, 1190), (540, 1140), (750, 1185), (1010, 1320), (1400, 1420), (1400, 2300), (-300, 2300)], k)
    for x, y, h, w in ((240, 1290, 400, 24), (840, 1290, 400, 24)): tube(c, [(x, y), (x, y - h)], w, k, k, 1); tube(c, [(x - 110, y - h*.80), (x + 110, y - h*.80)], w*.85, k, k, 1); c.arc(x + 4, y - h*.80 - 6, 21, 0, 7); c.fill(); tube(c, [(x, y - h*.74), (x, y - h*.32)], 26, k, k, 1); tube(c, [(x - 84, y - h*.83), (x, y - h*.72), (x + 84, y - h*.83)], 9, k, k, 1)
    x, y, h = 540, 1170, 560; tube(c, [(x, y), (x, y - h)], 32, k, k, 1); tube(c, [(x - 165, y - h*.80), (x + 165, y - h*.80)], 27, k, k, 1); c.rectangle(x - 34, y - h - 6, 68, 30); c.fill()          # the notice above his head (John 19:19)
    c.arc(x - 10, y - h*.80 + 6, 29, 0, 7); c.fill(); shape(c, [(x - 34, y - h*.75), (x + 34, y - h*.75), (x + 20, y - h*.5), (x + 15, y - h*.17), (x - 13, y - h*.17), (x - 20, y - h*.5)], k); tube(c, [(x - 136, y - h*.835), (x - 60, y - h*.76), (x, y - h*.72), (x + 60, y - h*.76), (x + 136, y - h*.835)], 14, k, k, 1)
    for x, q, f in ((330, .55, 1), (415, .5, 1), (700, .55, -1)): c.save(); c.translate(x, 1232 + abs(x - 540)*.10); c.scale(f*q, q); shape(c, [(-60, 20), (-44, -150), (-20, -230), (24, -230), (44, -140), (60, 20)], k); c.arc(12, -262, 42, 0, 7); c.fill(); shape(c, [(40, -300), (-6, -314), (-40, -270), (-60, -190), (-10, -200)], k); c.restore()
    out.append(water(arr(s), 103, 0, .2, 3)); return out

DOOR = (540, 905, 215)
def tomb():
    out = []; r = np.random.default_rng(111); X, Y, Q = DOOR; s, c = new(); grad(c, [(.3, '8a94a8'), (.45, 'e9c79a'), (.56, 'f0b878'), (.6, '6e7a58')], 300, 1500); [tree(c, x, 1090, 330, 34, k, hexc('5d5046'), hexc('3a302c'), [hexc(q) for q in ('2f4536', '5a7550', '94a468')], 500, 22, None, 1.3, 0, False) for x, k in ((430, 113), (680, 114))]; cluster(c, 540, 1110, 300, 40, 260, 26, MID, r); out.append(water(arr(s), 111, .1, .2))
    s, c = new(); g = cairo.RadialGradient(X, Y + 60, 150, X, Y + 60, 1050); g.add_color_stop_rgb(0, *hexc('9a7f68')); g.add_color_stop_rgb(.5, *hexc('5f4c43')); g.add_color_stop_rgb(1, *hexc('2b2224')); c.set_source(g); c.paint()
    for k in range(150): x, y = r.uniform(-160, 1240), r.uniform(-160, 1400); l = r.uniform(50, 180); ink(c, [(x, y), (x + l*.4, y + r.uniform(-24, 24)), (x + l, y + r.uniform(-34, 34))], r.uniform(3, 9), hexc('2a1f20'), .55)
    for k in range(70): x, y = r.uniform(-160, 1240), r.uniform(-160, 1400); shape(c, [(x + math.cos(a)*r.uniform(30, 90), y + math.sin(a)*r.uniform(20, 60)) for a in np.linspace(0, 5.4, 6)], (*mix(hexc('3a2d2b'), hexc('a98d72'), r.random()), .22))
    shape(c, [(-300, 1360), (300, 1340), (800, 1344), (1400, 1360), (1400, 2300), (-300, 2300)], hexc('54453c')); [ink(c, [(x, y), (x + r.uniform(50, 160), y + r.uniform(-10, 10))], 5, hexc('2a1f20'), .5) for x, y in zip(r.uniform(-160, 1240, 60), r.uniform(1380, 2050, 60))]
    c.set_operator(cairo.OPERATOR_CLEAR); shape(c, [(X - Q, 1210), (X - Q - 6, Y), (X - Q*.72, Y - Q*.75), (X, Y - Q*1.05), (X + Q*.72, Y - Q*.75), (X + Q + 6, Y), (X + Q, 1210), (X, 1216)], (1, 1, 1)); c.set_operator(cairo.OPERATOR_OVER)
    ink(c, [(X - Q, 1210), (X - Q - 6, Y), (X - Q*.72, Y - Q*.75), (X, Y - Q*1.05), (X + Q*.72, Y - Q*.75), (X + Q + 6, Y), (X + Q, 1210)], 12, hexc('241a1b')); out.append(water(arr(s), 112, .3, .35, 7))
    s, c = new(); c.save(); c.translate(X, Y + 20); g = cairo.RadialGradient(-80, -90, 30, 0, 0, 300); g.add_color_stop_rgb(0, *hexc('8d7a6c')); g.add_color_stop_rgb(1, *hexc('4a3d39')); c.arc(0, 0, 292, 0, 7); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*hexc('231a1b')); c.set_line_width(10); c.stroke(); [ink(c, [(math.cos(a)*q, math.sin(a)*q), (math.cos(a + .3)*q*1.05, math.sin(a + .3)*q*1.05), (math.cos(a + .6)*q, math.sin(a + .6)*q)], 7, hexc('2b2122'), .6) for a, q in zip(r.uniform(0, 6.3, 34), r.uniform(40, 270, 34))]; c.restore(); out.append(water(arr(s), 113, .2, .35, 4))
    s, c = new(); shape(c, [(300, 1318), (790, 1318), (840, 1352), (250, 1352)], hexc('b09a84'), hexc('2a1f20'), 6, False); shape(c, [(250, 1352), (840, 1352), (826, 1492), (268, 1492)], hexc('7d6a5c'), hexc('2a1f20'), 6, False); [ink(c, [(x, y), (x + r.uniform(30, 90), y + r.uniform(-9, 9))], 5, hexc('2a1f20'), .5) for x, y in zip(r.uniform(280, 740, 14), r.uniform(1370, 1480, 14))]; out.append(water(arr(s), 114, .3, .3)); return out

def dawn():
    out = []; r = np.random.default_rng(121); s, c = new(); grad(c, [(0, '6fa3bd'), (.3, 'cfd9c4'), (.46, 'fbdf9f'), (.57, 'ffc987')]); glow(c, 800, 900, 620, hexc('fff3c4'), 1); out.append(water(arr(s), 121, 0, .2, 0)); s, c = new(); [tree(c, x, 1190, h, w, k, hexc('6d7d68'), hexc('4d5d50'), FAR, 420, 30, None, 1.4, 0, False) for x, h, w, k in ((560, 700, 34, 122), (760, 820, 40, 123), (1000, 760, 38, 124), (1160, 860, 40, 125))]; cluster(c, 700, 1210, 800, 60, 700, 34, FAR, r); out.append(water(arr(s), 122, .2, .25))
    s, c = new(); shape(c, [(-300, 420), (-40, 470), (170, 560), (330, 760), (420, 980), (520, 1250), (560, 1460), (-300, 1500)], hexc('b39a7c'), hexc('4a3a32'), 7); [ink(c, [(x, y), (x + r.uniform(40, 120), y + r.uniform(-20, 40))], r.uniform(4, 8), hexc('5c4839'), .6) for x, y in zip(r.uniform(-150, 260, 40), r.uniform(600, 1300, 40))]
    shape(c, [(60, 1400), (56, 1140), (120, 1030), (210, 1000), (300, 1040), (350, 1150), (350, 1400)], hexc('2a1e1e'), hexc('4a3a32'), 8); glow_ = cairo.RadialGradient(205, 1260, 0, 205, 1260, 190); glow_.add_color_stop_rgba(0, 1, .9, .6, .9); glow_.add_color_stop_rgba(1, 1, .9, .6, 0); c.save(); c.rectangle(64, 1010, 282, 390); c.clip(); c.set_source(glow_); c.paint(); c.restore()
    c.save(); c.translate(-50, 1270); c.arc(0, 0, 165, 0, 7); c.set_source_rgb(*hexc('9c866f')); c.fill_preserve(); c.set_source_rgb(*hexc('4a3a32')); c.set_line_width(8); c.stroke(); [ink(c, [(math.cos(a)*q, math.sin(a)*q), (math.cos(a + .5)*q, math.sin(a + .5)*q)], 6, hexc('5c4839'), .6) for a, q in zip(r.uniform(0, 6.3, 14), r.uniform(30, 140, 14))]; c.restore()
    shape(c, [(-300, 1400), (300, 1385), (700, 1370), (1400, 1350), (1400, 2300), (-300, 2300)], hexc('8fa25a')); shape(c, [(150, 1396), (330, 1392), (760, 1420), (1400, 1470), (1400, 1600), (760, 1530), (330, 1440)], hexc('e6cf98'))
    G = [hexc(q) for q in ('2f5238', '5f8a48', '9db65c', 'dcd884')]
    for k in range(1300): x, y = r.uniform(-160, 1240), 1590 + 480*r.random()**1.1; ink(c, [(x, y), (x + r.uniform(-14, 14), y - r.uniform(30, 80))], 6, mix(G[0], G[3], r.random()*.8), .95)
    for k in range(120): x, y = r.uniform(-160, 1240), 1560 + 440*r.random(); q = r.uniform(8, 17); col = mix(hexc('fff6e2'), hexc('f3a6a0'), r.random()); [(c.arc(x + math.cos(a)*q, y + math.sin(a)*q, q*.62, 0, 7), c.set_source_rgb(*col), c.fill()) for a in np.arange(0, 6.2, 1.257)]; c.arc(x, y, q*.5, 0, 7); c.set_source_rgb(*hexc('f0b84a')); c.fill()
    out.append(water(arr(s), 123, .25, .28)); return out
for k_, v_ in list(globals().items()):
    if callable(v_) and k_ in ('dead', 'woods', 'soil', 'hill', 'town', 'road', 'calvary', 'tomb', 'dawn'): setattr(sets, k_, v_)
if __name__ == '__main__':
    for n in sys.argv[2:]:
        L = load(n); f = np.zeros((H, W, 3), np.float32)
        for l in L: f = over(f, l[B:B + H, B:B + W])
        cv2.imwrite(f'{sys.argv[1]}/{n}.png', cv2.resize(f, (400, 711), interpolation=cv2.INTER_AREA))
