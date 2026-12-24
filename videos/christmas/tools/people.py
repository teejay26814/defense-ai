"""The man and his wife: small round heads, thin limbs, almost no face. The feeling comes from the body and the light."""
from paint import *
SKIN, SKD, HAIR = hexc('8d5534'), hexc('61361f'), hexc('1d1311')
LEAF = [hexc('24402b'), hexc('4a7040'), hexc('7f9a4d')]
LW_ = 4

def head(c, x, y, r, turn=.5, tilt=0., shut=0., long=False, sk=SKIN, lw=None, brow=1.):
    lw = lw or LW_
    c.save(); c.translate(x, y); c.rotate(tilt)
    if long: shape(c, [(-r*.98, -r*.2), (-r*.7, -r*.95), (r*.2, -r*1.1), (r*.8, -r*.75), (r*.35, -r*.2), (-r*.2, r*.7), (-r*.5, r*2.6), (-r*1.35, r*2.7), (-r*1.4, r*1.0)], HAIR)
    c.arc(0, 0, r, 0, 7); c.set_source_rgb(*sk); c.fill_preserve(); c.save(); c.clip(); c.arc(-r*.55, r*.5, r*1.05, 0, 7); c.set_source_rgba(*SKD, .35); c.fill()
    c.move_to(-r*1.2, r*.28); c.curve_to(-r*.75, r*.2, -r*.72, -r*.28, -r*.35 + turn*r*.2, -r*.42); c.curve_to(r*.1 + turn*r*.2, -r*.56, r*.5, -r*.5, r*1.2, -r*.34); c.line_to(r*1.2, -r*1.3); c.line_to(-r*1.3, -r*1.3); c.close_path(); c.set_source_rgb(*HAIR); c.fill(); c.restore()
    c.arc(0, 0, r, 0, 7); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    f = turn*r*.52; d = r*.27*(1 - .25*abs(turn))
    for s in (-1, 1):
        ex, ey = f + s*d, r*.12
        if shut > .6: ink(c, [(ex - r*.11, ey), (ex, ey + r*.06), (ex + r*.11, ey)], lw*.8, HAIR)
        else: c.save(); c.translate(ex, ey); c.scale(1, 1.35*(1 - .7*shut)); c.arc(0, 0, r*.075, 0, 7); c.restore(); c.set_source_rgb(*HAIR); c.fill()
        if brow: ink(c, [(ex - r*.12, ey - r*(.27 + .06*s*brow)), (ex + r*.12, ey - r*(.27 - .06*s*brow))], lw*.75, HAIR)
    c.restore()

def leaves_wrap(c, p0, p1, size, n, seed, rows=3):   # fig leaves sewn together (Genesis 3:7)
    r = np.random.default_rng(seed)
    for row in range(rows):
        for k in range(n):
            u = (k + .5*(row % 2))/(n - 1); leaf(c, p0[0] + (p1[0] - p0[0])*u, p0[1] + (p1[1] - p0[1])*u + row*size*.42, size*r.uniform(.85, 1.1), math.pi/2 + (u - .5)*-.5 + r.uniform(-.2, .2), mix(LEAF[1], LEAF[2], r.random()*.8), 1, LEAF[0], .36)

def runner(c, x, y, s, ph, face=1, tilt=0.):
    """a man running, bent forward; (x, y) is the hip"""
    c.save(); c.translate(x, y - abs(math.sin(ph))*22*s); c.scale(face*s, s); c.rotate(.24); sw = math.sin(ph)
    def arm(a, col): e = (math.sin(a)*92, -196 + math.cos(a)*92); tube(c, [(0, -196), e, (e[0] + math.sin(a + 1.5)*82, e[1] + math.cos(a + 1.5)*82)], 15, col, INK, LW_)
    def leg(a, col): k = (math.sin(a)*112, math.cos(a)*112); b = a - .3 - .4*max(0, -math.sin(a) + .2); tube(c, [(0, 0), k, (k[0] + math.sin(b)*116, k[1] + math.cos(b)*116)], 18, col, INK, LW_)
    leg(-.85*sw - .1, SKD); arm(.95*sw, SKD); shape(c, [(-20, -206), (4, -218), (24, -204), (24, -110), (20, 4), (-22, 4), (-24, -110)], SKIN, INK, LW_); leg(.85*sw - .1, SKIN); leaves_wrap(c, (-24, -20), (24, -20), 40, 5, 3)
    tube(c, [(4, -212), (12, -238)], 13, SKIN, INK, LW_); head(c, 18, -280, 45, .55, tilt); arm(-.95*sw, SKIN); c.restore()

def hand(c, x, y, s, d=1):
    for k in range(4): tube(c, [(x, y + k*11*s), (x + d*(27 - abs(k - 1.3)*4)*s, y + (k*11.6 + 3)*s)], 7.5*s, SKIN, INK, 2.6*s)

def lean(c, x, y, s, out=1., tilt=0., face=-1, turn=.55, gown=None, long=False):
    """standing pressed to a tree, looking round it; (x, y) is the hip"""
    c.save(); c.translate(x, y); c.scale(-face*s, s); o = out
    tube(c, [(8, 0), (14, 110), (18, 230)], 18, SKD, INK, LW_); tube(c, [(-6, 0), (-14, 110), (-10, 230)], 18, SKIN, INK, LW_)
    shape(c, [(-20 - 34*o, -204), (4 - 34*o, -216), (24 - 34*o, -202), (24 - 14*o, -110), (22, 4), (-22, 4), (-24 - 14*o, -110)], SKIN, INK, LW_); leaves_wrap(c, (-26, -20), (26, -20), 40, 5, 3) if not gown else (shape(c, [(-20 - 34*o, -204), (24 - 34*o, -202), (26 - 14*o, -110), (30, 0), (58, 240), (-58, 240), (-30, 0), (-26 - 14*o, -110)], gown, INK, LW_), [leaf(c, px - (0 if py > -60 else 20*o), py, 26, px, hexc('f2c14e'), 1, None, .5) for px in (-26, 0, 24) for py in range(-150 + int(abs(px)/2), 220, 52)])
    tube(c, [(2 - 34*o, -210), (-6 - 46*o, -236)], 13, SKIN, INK, LW_); c.save(); c.scale(-1, 1); head(c, 12 + 54*o, -278, 45, turn, -tilt, 0, long); c.restore(); c.restore()

def crouch(c, x, y, s, duck=0., face=1, long=False, shake=0., turn=.5, shut=0., look=0., wear=None, hood=False, arm=True):
    """curled up on the ground, arms round the knees; (x, y) is where he sits. duck 0..1 = face goes down on the knees"""
    c.save(); c.translate(x + shake, y); c.scale(face*s, s); sh = (18 + 16*duck, -176 + 12*duck); hx, hy = 34 + 40*duck, -246 + 58*duck; top, legs = wear or (SKIN, SKIN); ld = mix(legs, INK, .35)
    tube(c, [(4, -14), (86, -112), (98, -8), (132, -4)], 18 + 5*bool(wear), ld if wear else SKD, INK, LW_)
    shape(c, [(-22, 4), (-34, -70), (-18 + 10*duck, -150), (sh[0] - 14, sh[1] - 16), (sh[0] + 16, sh[1] - 4), (22, -80), (24, 2)], top, INK, LW_)
    if long and not wear: leaves_wrap(c, (-30, -120), (26, -128), 40, 5, 9, 3)
    tube(c, [(sh[0], sh[1] - 8), (hx - 6, hy + 34)], 13, SKIN, INK, LW_); head(c, hx, hy, 45, turn, .35*duck + look, shut, long)
    if hood: shape(c, [(hx - 2, hy - 50), (hx - 40, hy - 40), (hx - 56, hy), (hx - 50, hy + 42), (hx - 18, hy + 60), (hx + 4, hy + 46), (hx - 22, hy + 24), (hx - 28, hy - 14)], top, INK, LW_)
    if not wear: leaves_wrap(c, (-26, -28), (24, -30), 38, 5, 5)
    tube(c, [(4, -12), (100, -120), (112, -6), (150, -2)], 18 + 5*bool(wear), legs, INK, LW_)
    if arm: tube(c, [(sh[0] - 2, sh[1] + 6), (sh[0] + 26, -92), (104 if wear else 118, -84)], 14 + 4*bool(wear), top, INK, LW_)
    if arm and wear: tube(c, [(106, -84), (122, -84)], 11, SKIN, INK, LW_)
    c.restore()

def robed(c, x, y, s, robe, veil, face=1, bow=.2, arms=.5, beard=False):
    """someone kneeling in a long robe; (x, y) is the ground under the knees"""
    d = mix(robe, INK, .35); c.save(); c.translate(x, y); c.scale(face*s, s)
    shape(c, [(-104, 0), (-84, -70), (-46, -170), (-22, -246), (22, -250), (42, -180), (44, -96), (86, -46), (96, 0)], robe, INK, LW_)
    for q in ([(-10, -220), (-34, -120), (-60, -10)], [(12, -170), (4, -90), (-10, -8)], [(34, -110), (46, -60), (44, -8)]): ink(c, q, 5, d, .8)
    hx, hy = 26 + 40*bow, -300 + 26*bow; tube(c, [(4, -244), (hx - 6, hy + 34)], 13, SKIN, INK, LW_); head(c, hx, hy, 45, .6, .25*bow, .8, False, brow=0)
    if beard: shape(c, [(hx - 22, hy + 22), (hx + 12, hy + 34), (hx + 42, hy + 18), (hx + 34, hy + 58), (hx + 8, hy + 66)], HAIR)
    shape(c, [(hx + 28, hy - 40), (hx - 8, hy - 54), (hx - 48, hy - 28), (hx - 60, hy + 30), (hx - 78, hy + 92), (hx - 20, hy + 70), (hx - 22, hy + 10), (hx - 6, hy - 22)], veil, INK, LW_)
    tube(c, [(2, -216), (36, -150 - 10*arms), (104, -150 - 34*arms)], 24, robe, INK, LW_); tube(c, [(104, -150 - 34*arms), (126, -154 - 36*arms)], 12, SKIN, INK, LW_); c.restore()

def behind(c, x, y, s, robe, ph=0., long=False, arms=(.25, -.25), hood=False, trousers=None, plain=None):
    """seen from the back, standing or walking away; (x, y) is the ground under the feet"""
    k = plain or INK; sk = plain or SKIN; rb = plain or robe; d = plain or mix(robe, INK, .3); hr = plain or HAIR; c.save(); c.translate(x, y); c.scale(s, s); a = math.sin(ph)
    for q in (-1, 1): tube(c, [(q*17, -70), (q*17, -8 - 12*max(0, q*a))], 17 if trousers else 13, plain or trousers or SKIN, k, LW_)
    for q, w in zip((-1, 1), arms): tube(c, [(q*34, -262), (q*(46 + 34*abs(w)), -196), (q*(44 + 110*max(0, abs(w) - .1)), -140 - 70*max(0, abs(w) - .4))], 24, rb, k, LW_); tube(c, [(q*(44 + 110*max(0, abs(w) - .1)), -140 - 70*max(0, abs(w) - .4)), (q*(47 + 124*max(0, abs(w) - .1)), -122 - 74*max(0, abs(w) - .4))], 11, sk, k, LW_)
    if trousers: shape(c, [(-42, -268), (0, -282), (42, -268), (46, -180), (42, -66), (-42, -66), (-46, -180)], rb, k, LW_)
    else:
        shape(c, [(-40, -270), (0, -284), (40, -270), (46, -170), (62, -30 + 5*a), (30, -20 - 5*a), (-30, -20 + 5*a), (-62, -30 - 5*a), (-46, -170)], rb, k, LW_)
        if not plain: [ink(c, [(u*26, -230), (u*32, -130), (u*(42 + 4*a), -34)], 4, d, .7) for u in (-.8, 0, .8)]; ink(c, [(-44, -178), (0, -170), (44, -178)], 6, d)
    tube(c, [(0, -278), (0, -296)], 13, sk, k, LW_); c.arc(0, -330, 43, 0, 7); c.set_source_rgb(*(rb if hood else hr)); c.fill_preserve(); c.set_source_rgb(*k); c.set_line_width(LW_); c.stroke()
    if long: shape(c, [(-42, -346), (0, -374), (42, -346), (50, -290), (40, -246), (0, -238), (-40, -246), (-50, -290)], hr)
    c.restore()

def openhand(c, x, y, s, sleeve):
    """an open hand held out, palm up, reaching to the right; (x, y) is the wrist"""
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-330, -44), (-70, -40), (-30, -46), (-26, 46), (-80, 74), (-330, 92)], sleeve, INK, LW_); ink(c, [(-300, 30), (-150, 34), (-60, 50)], 4, mix(sleeve, INK, .3), .7)
    for k, (l, a) in enumerate(((104, -.10), (112, -.02), (106, .07), (88, .17))): tube(c, [(66, -8 + 9*k), (66 + l*.55*math.cos(a), -8 + 9*k + l*.55*math.sin(a) + 3), (66 + l*math.cos(a - .22), -8 + 9*k + l*math.sin(a - .22))], 15, SKIN if k else SKD, INK, 3)
    shape(c, [(-34, -20), (20, -24), (78, -16), (86, 22), (40, 34), (-34, 24)], SKIN, INK, 3); tube(c, [(10, -14), (44, -46), (72, -58)], 15, SKIN, INK, 3); c.restore()

def serpent(c, pts, w, col, dark, open_=0.):
    q = curve(pts, 16); n = len(q)
    for ww, cc in ((w + 9, INK), (w, col)):
        for i in range(n - 1): c.move_to(*q[i]); c.line_to(*q[i + 1]); c.set_line_width(max(2, ww*min(1, .12 + 1.6*i/n))); c.set_source_rgb(*cc); c.stroke()
    for i in range(8, n - 4, 5): a = math.atan2(q[i + 1][1] - q[i][1], q[i + 1][0] - q[i][0]); u = w*min(1, .12 + 1.6*i/n)*.30; leaf(c, q[i][0] - math.cos(a)*u, q[i][1] - math.sin(a)*u, u*2.4, a, dark, 1, None, .42)
    a = math.atan2(q[-1][1] - q[-6][1], q[-1][0] - q[-6][0]); c.save(); c.translate(*q[-1]); c.rotate(a); c.scale(w/50, w/50*(-1 if math.cos(a) < 0 else 1))
    if open_ > .1: ink(c, [(70, 6), (112, 2 - 8*open_), (134, -8 - 12*open_)], 5, hexc('b5322c')); ink(c, [(112, 2 - 8*open_), (134, 10)], 5, hexc('b5322c')); shape(c, [(-10, 6), (30, 16 + 14*open_), (78, 12 + 22*open_), (30, 26 + 16*open_), (-10, 24)], dark, INK, 4)
    shape(c, [(-20, -25), (20, -36), (62, -22), (88, 0), (62, 14), (20, 18), (-20, 25)], col, INK, 5); c.arc(36, -14, 7.5, 0, 7); c.set_source_rgb(*hexc('f0b53a')); c.fill(); ink(c, [(37, -20), (37, -8)], 4); ink(c, [(20, -24), (48, -21)], 6); c.restore()

def shroud(c, dy=0., empty=False):
    cl, cd = hexc('f1e6cd'), hexc('b29a7b'); c.save(); c.translate(0, dy)
    if empty:
        shape(c, [(440, 1326), (470, 1296), (560, 1288), (660, 1300), (752, 1306), (776, 1328)], cl, INK, 4); [ink(c, [(x, 1300 + abs(x - 600)*.04), (x + 26, 1314), (x + 16, 1326)], 4, cd) for x in range(490, 740, 38)]; shape(c, [(322, 1326), (326, 1300), (396, 1298), (400, 1326)], cl, INK, 4, False); ink(c, [(328, 1312), (396, 1311)], 4, cd)      # the cloths lying there, and the head cloth folded by itself (John 20:6-7)
    else:
        shape(c, [(316, 1286), (340, 1258), (386, 1256), (430, 1270), (520, 1252), (640, 1262), (740, 1262), (776, 1290), (770, 1324), (320, 1324)], cl, INK, 4); [ink(c, [(x, 1262 + 5*math.sin(x)), (x + 22, 1290), (x + 8, 1322)], 4, cd) for x in range(430, 760, 30)]; ink(c, [(424, 1270), (412, 1296), (424, 1322)], 5, cd)
    c.restore()
