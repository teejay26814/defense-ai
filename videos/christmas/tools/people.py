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

def lean(c, x, y, s, out=1., tilt=0., face=-1, turn=.55):
    """standing pressed to a tree, looking round it; (x, y) is the hip"""
    c.save(); c.translate(x, y); c.scale(-face*s, s); o = out
    tube(c, [(8, 0), (14, 110), (18, 230)], 18, SKD, INK, LW_); tube(c, [(-6, 0), (-14, 110), (-10, 230)], 18, SKIN, INK, LW_)
    shape(c, [(-20 - 34*o, -204), (4 - 34*o, -216), (24 - 34*o, -202), (24 - 14*o, -110), (22, 4), (-22, 4), (-24 - 14*o, -110)], SKIN, INK, LW_); leaves_wrap(c, (-26, -20), (26, -20), 40, 5, 3)
    tube(c, [(2 - 34*o, -210), (-6 - 46*o, -236)], 13, SKIN, INK, LW_); c.save(); c.scale(-1, 1); head(c, 12 + 54*o, -278, 45, turn, -tilt); c.restore(); c.restore()

def crouch(c, x, y, s, duck=0., face=1, long=False, shake=0., turn=.5, shut=0., look=0.):
    """curled up on the ground, arms round the knees; (x, y) is where he sits. duck 0..1 = face goes down on the knees"""
    c.save(); c.translate(x + shake, y); c.scale(face*s, s); sh = (18 + 16*duck, -176 + 12*duck); hx, hy = 34 + 40*duck, -246 + 58*duck
    tube(c, [(4, -14), (86, -112), (98, -8), (132, -4)], 18, SKD, INK, LW_)
    shape(c, [(-22, 4), (-34, -70), (-18 + 10*duck, -150), (sh[0] - 14, sh[1] - 16), (sh[0] + 16, sh[1] - 4), (22, -80), (24, 2)], SKIN, INK, LW_)
    if long: leaves_wrap(c, (-30, -120), (26, -128), 40, 5, 9, 3)
    tube(c, [(sh[0], sh[1] - 8), (hx - 6, hy + 34)], 13, SKIN, INK, LW_); head(c, hx, hy, 45, turn, .35*duck + look, shut, long)
    leaves_wrap(c, (-26, -28), (24, -30), 38, 5, 5); tube(c, [(4, -12), (100, -120), (112, -6), (150, -2)], 18, SKIN, INK, LW_); tube(c, [(sh[0] - 2, sh[1] + 6), (sh[0] + 26, -92), (118, -84)], 14, SKIN, INK, LW_); c.restore()

def robed(c, x, y, s, robe, veil, face=1, bow=.2, arms=.5, beard=False):
    """someone kneeling in a long robe; (x, y) is the ground under the knees"""
    d = mix(robe, INK, .35); c.save(); c.translate(x, y); c.scale(face*s, s)
    shape(c, [(-104, 0), (-84, -70), (-46, -170), (-22, -246), (22, -250), (42, -180), (44, -96), (86, -46), (96, 0)], robe, INK, LW_)
    for q in ([(-10, -220), (-34, -120), (-60, -10)], [(12, -170), (4, -90), (-10, -8)], [(34, -110), (46, -60), (44, -8)]): ink(c, q, 5, d, .8)
    hx, hy = 26 + 40*bow, -300 + 26*bow; tube(c, [(4, -244), (hx - 6, hy + 34)], 13, SKIN, INK, LW_); head(c, hx, hy, 45, .6, .25*bow, .8, False, brow=0)
    if beard: shape(c, [(hx - 22, hy + 22), (hx + 12, hy + 34), (hx + 42, hy + 18), (hx + 34, hy + 58), (hx + 8, hy + 66)], HAIR)
    shape(c, [(hx + 28, hy - 40), (hx - 8, hy - 54), (hx - 48, hy - 28), (hx - 60, hy + 30), (hx - 78, hy + 92), (hx - 20, hy + 70), (hx - 22, hy + 10), (hx - 6, hy - 22)], veil, INK, LW_)
    tube(c, [(2, -216), (36, -150 - 10*arms), (104, -150 - 34*arms)], 24, robe, INK, LW_); tube(c, [(104, -150 - 34*arms), (126, -154 - 36*arms)], 12, SKIN, INK, LW_); c.restore()
