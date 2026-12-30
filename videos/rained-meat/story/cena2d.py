from ajuda import *
from ator25 import Ator2, parede
import plano, cast, bonecos as B
from cast import *
from plano import *
clip01 = cl
for _k in ('susto', 'medo', 'grita', 'bico'): CARA[_k]['pu'] = .034
def ator(n, P, U, faces, K, c, chew=(), shout=(), **k):
    a, b = plano.CLIPES[c]['q']; faces = [(q, dict(x, g=(x['g'][0]/6, x['g'][1]/6)) if isinstance(x, dict) and 'g' in x else x) for q, x in faces]; P = P if callable(P) else [(a, tuple(P))] if not isinstance(P, list) else P
    A_ = Ator2(n, P, {a - 24 if q == 0 else q: v for q, v in K.items()}, [(a - 30 if q == 0 else q, x) for q, x in faces], a, b, U=U, sem=k.pop('sem', len(n)*3 + ord(n[-1]) % 7), **k)
    if chew or shout:              # jaws that move: slow chewing, or turns at shouting
        base = A_.cara
        def cara(q):
            f, rb = base(q)
            for x, y in chew:
                if x <= q < y: ph = (q - x)/7.; f['b'] = 'onda' if math.sin(ph*math.pi) > 0 else 'linha'; f['bx'] = .022*math.sin(ph*math.pi/2); rb = (rb[0], 1 + .10*math.sin(ph*math.pi))
            for x, y in shout: f['bk'] = 1.05 + (.45*abs(math.sin((q - x)*.42)) if x <= q < y else -.15); f['b'] = f['b'] if x <= q < y else 'triste' if f['b'] == 'grito' else f['b']
            return f, rb
        A_.cara = cara
    return A_
def cap(Q, q, t, cor='#FFFFFF', y=1500, tam=66, q0=None):
    L = t.split('|'); k = salta(q - q0, .35, .5, .6) if q0 is not None else 1
    Q.pinta(lambda c: (c.save(), c.translate(540, y), c.scale(k, k), [letra(c, x, 0, (i - (len(L) - 1)/2)*tam*1.22, tam, cor, '#17131F', .24, larg=960) for i, x in enumerate(L)], c.restore()))
FALAS = [(64, 142, 'Kentucky, 1876'), (146, 218, 'A woman was making|soap in her yard...'), (222, 304, 'when it started|raining MEAT.'), (1428, 1490, 'The best guess?'), (1500, 1576, 'Vultures...'), (SICK, 1690, 'being sick.')]
def caps(Q, q, y=1500):
    for a, b, t in FALAS:
        if a <= q < b: cap(Q, q, t, q0=a, y=y, cor='#FFD23E' if t in ('Kentucky, 1876', 'being sick.') or 'MEAT' in t else '#FFFFFF')
def true_story(Q, q, q0):
    if q < q0: return
    k = salta(q - q0, .8, .5, .7); Q.pinta(lambda c: (c.save(), c.translate(540, 300), c.rotate(-3), c.scale(k, k), c.drawPath(ret(-300, -62, 300, 62, 18), F('#D8303E')), c.drawPath(ret(-300, -62, 300, 62, 18), S(9, INK)), letra(c, 'TRUE STORY', 0, 0, 74, '#FFFFFF', INK, 0), c.restore()))
def thing(Q, q, P, U, fn, box=(-1.5, 1.5, -2.6, .5), **k): return sprite(Q, q, np.array(P, float), U, fn, box, **k)
def bit(Q, q, P, U, kind, ang=0, down=True, mark=None):       # one piece of meat, lying down or in the air
    def f(c):
        if mark == 'splat': splat(c)
        elif mark == 'fall': whoosh(c)
        c.save(); (c.translate(0, -.10), c.scale(1, .62)) if down else None; c.rotate(ang); meat(c, kind); c.restore()
    thing(Q, q, P, U, f, (-1.1, 1.1, -2.0, .8), frente=.35, sombra=.5 if down else 0)
def rain(Q, q, seed, n, area, y0, y1, U=.42, v=.115, top=6.2, start=None, free=None):   # falling pieces between two depths, far ones first
    r = random.Random(seed); L = []
    for j in range(n):
        x = r.uniform(*area); y = r.uniform(y0, y1); ph = r.uniform(0, top); kind = r.randrange(3); a0 = r.uniform(0, 360); s = r.uniform(.8, 1.15); z = top - ((q*v + ph) % top); sp = r.uniform(-6, 6)
        if start is not None and q - start < ph/v: continue
        if free and free(x, y, z): continue
        L.append((y, x, z, kind, a0 + sp*q, s))
    for y, x, z, kind, a, s in sorted(L, reverse=True): bit(Q, q, (x, y, z), U*s, kind, a, False, 'fall')
def litter(Q, q, seed, n, area, y0, y1, U=.40, avoid=None):   # pieces already on the ground
    r = random.Random(seed); L = []
    while len(L) < n:
        x, y = r.uniform(*area), r.uniform(y0, y1); o = (r.randrange(3), r.uniform(0, 360), r.uniform(.8, 1.15))
        if avoid and avoid(x, y) or any(abs(x - a[1]) < .42 and abs(y - a[0]) < .34 for a in L): continue
        L.append((y, x, *o))
    for y, x, kind, a, s in sorted(L, reverse=True): bit(Q, q, (x, y, 0), U*s, kind, a)
near_pot = lambda x, y: (x/1.05)**2 + (y/.95)**2 < 1.2
def stick(Q, q, P, kind, ang, U, u=0): bit(Q, q, P, U, kind, ang, False)
# ---------------------------------------------------------------- 0 to 2 s: PLOP
@uma
def _A():
    def fr(c, s, q):
        if q >= PLOP + 5: foam(c, -.26, -.36, .13); foam(c, .30, .20, .09)
    return ator('crouch', (0, 1.05, 0), .62, [(0, dict(c='sorri', g=(0, 5))), (PLOP, dict(c='susto', g=(0, 5)))], {0: dict(E=(-.40, .22), D=(.34, .10), r=0), PLOP: dict(E=(-.85, -.42), D=(.85, -.42), ramp=4), 34: dict(E=(-.62, -.05), D=(.62, -.05))}, 'A', sem=5, frente=fr, pisca=False)
def steam(Q, q, P, n=5):
    for j in range(n): t = (q*.013 + j/n) % 1; p, z, f = proj(q, (P[0] + .30*math.sin(j*2.4 + t*3), P[1], P[2] + 1.5*t)); k = f/z*(.10 + .20*t); pt = F('#FFFFFF', .42*math.sin(math.pi*t)); pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, k*.42)); Q.pinta(lambda c: c.drawPath(el(float(p[0]), float(p[1]), k, k*.85), pt))
def A(Q, q):
    pinta(Q, q, [_A()]); t = q - PLOP
    if t < 0: bit(Q, q, (.02, -.05, 1.0 + .20*-t), .78, 0, -20 + t*4, False, 'fall')
    else:
        thing(Q, q, (.02, -.12, 1.02), .74, lambda c: soap(c, (t + 1)/24), (-2.2, 2.2, -2.4, .6), sombra=0, frente=.9); up = .34*math.sin(math.pi*min(1, t/20)); thing(Q, q, (.02, -.16, 1.02), .62, lambda c: (c.save(), c.clipPath(pol([(-2, -2), (2, -2), (2, .10), (-2, .10)])), c.translate(0, -.04 - up), c.rotate(-24 + 10*up), c.scale(1.05, 1.05), meat(c, 0), c.restore()), (-1.4, 1.4, -1.4, .5), sombra=0, frente=.9)
    if 0 <= t < 26: k = salta(t, .8, .5, .8); Q.pinta(lambda c: (c.save(), c.translate(540, 1500), c.rotate(-6 + 2*math.sin(t*2)), c.scale(k, k), letra(c, 'PLOP!', 0, 0, 210, '#FFD23E', '#17131F', .20), c.restore()))
# ---------------------------------------------------------------- 2 to 8 s: nothing up there
@uma
def _B(): return ator('crouch', (-1.05, .25, 0), .62, [(0, dict(c='confuso', g=(4, 4))), (112, dict(c='confuso', g=(3, -6))), (150, dict(c='confuso', g=(-4, -5))), (178, dict(c='confuso', g=(4, -5))), (206, dict(c='duvida', g=(0, 0)))], {0: dict(E=(-.40, .62), D=(.62, .10), r=22), 118: dict(D=(.44, -.30), E=(-.44, .70), r=6), 206: dict(D=(.72, .02), E=(-.72, .02), s=.0), 226: dict(D=(.42, .75), E=(-.42, .75))}, 'B', sem=5, olhar=[(60, (0, 0, .9)), (112, (1.0, -3.0, 9.)), (150, (-5.0, -2.0, 7.)), (178, (5.0, -2.0, 7.)), (206, (0, -6, 1.8))])
def paddle(c, s, q): pass
def inpot(Q, q): thing(Q, q, (0, -.02, 1.0), .5, lambda c: (c.save(), c.clipPath(pol([(-2, -2), (2, -2), (2, .05), (-2, .05)])), c.translate(0, .02*math.sin(q*.12)), c.rotate(-24 + 3*math.sin(q*.09)), meat(c, 0), c.restore()), sombra=0, frente=.9)
def B(Q, q): inpot(Q, q); pinta(Q, q, [_B()]); steam(Q, q, (0, 0, 1.0)); true_story(Q, q, 66); caps(Q, q, 1590)
# ---------------------------------------------------------------- 8 to 17 s: fence, roof, hat, everything
@uma
def _C():
    def fr(c, s, q):
        if q >= HATQ: c.save(); c.translate(.02, -.56 + .05*math.exp(-(q - HATQ)*.3)*math.cos((q - HATQ)*.9)); splat(c, 1.) if q < HATQ + 8 else None; c.scale(.95, .62); c.rotate(-8); meat(c, 0); c.restore()
    return ator('crouch', (-1.05, .25, 0), .62, [(0, 'duvida'), (FENCE + 4, 'susto'), (HATQ, dict(c='confuso', g=(0, -6))), (POUR + 14, 'susto')], {0: dict(E=(-.44, .70), D=(.44, .70), r=0), ROOF + 6: dict(E=(-.50, .30), D=(.50, .30)), POUR + 14: dict(E=(-.75, -.50), D=(.75, -.50))}, 'C', sem=5, frente=fr, pisca=False, olhar=[(240, (0, -3, 7.)), (FENCE + 4, (1.6, 3.6, 1.1)), (ROOF + 4, (-3, 9, 4.)), (HATQ, (0, -4, 3.4)), (POUR + 10, (0, -4, 6.))])
def land(Q, q, q0, P, U, kind, ang):
    t = q - q0
    if t < -26: return
    bit(Q, q, (P[0], P[1], P[2] + max(0, -t)*.20), U, kind, ang + min(0, t)*7, t >= 0, 'fall' if t < 0 else 'splat' if t < 9 else None)
def C(Q, q):
    land(Q, q, ROOF, (-4.35, 8.1, 3.30), 1.3, 0, 14); land(Q, q, FENCE, (1.05, 3.50, 1.30), .85, 1, 10); pour = q >= POUR; u = clip01((q - POUR)/110)
    if pour: rain(Q, q, 3, 26, (-4.6, 5.0), 1.0, 7.0, .46, start=POUR); litter(Q, q, 8, int(3 + 22*u), (-3.2, 3.2), .9, 3.2, .40, near_pot)
    inpot(Q, q); pinta(Q, q, [_C()]); steam(Q, q, (0, 0, 1.0))
    if pour: litter(Q, q, 9, int(2 + 16*u), (-2.1, 2.2), -3.0, -.7, .42, near_pot); rain(Q, q, 5, 12, (-2.4, 2.4), -2.6, -.8, .46, start=POUR + 8, free=lambda x, y, z: -1.7 < x < -.3 and z < 2.7)
    caps(Q, q, 1590)
# ---------------------------------------------------------------- 17 to 24 s: the washtub, and the best day of a dog's life
@uma
def _K():
    def fr(c, s, q): c.save(); c.translate(0, -.17 + .02*math.sin(q*1.2)); c.scale(1.27, 1.27); tub(c); c.restore()
    return ator('crouch', (-.82, .35, 0), .62, [(0, dict(c='medo', b='grade')), (620, dict(c='medo', b='grade', g=(6, 1)))], {0: dict(E=(-.72, -.26), D=(.72, -.26), r=0, ag=.10), 610: dict(r=16)}, 'K', sem=5, frente=fr, pisca=False)
def K(Q, q):
    rain(Q, q, 11, 26, (-4.2, 4.6), 1.6, 7.0, .46); litter(Q, q, 8, 25, (-3.2, 3.2), .9, 3.2, .40, near_pot); pinta(Q, q, [_K()]); inpot(Q, q)
    t = (q % 15)/15; hop = -.62 - .9*math.sin(math.pi*t)*.35       # one keeps bouncing off the tub
    bit(Q, q, (-.82 + .95*t, .2, 2.32 + .55*math.sin(math.pi*min(1, t*1.1)) - .35*t), .40, q//15 % 3, q*14, False)
    thing(Q, q, (.86, -.35, 0), .80, lambda c: dog(c, q, .75 + .25*math.sin(q*.42)), (-1.6, 1.6, -2.8, .4)); k = (q % 18)/18; bit(Q, q, (1.42 - .02*k, -.42, 3.6 - 1.75*k), .40, q//18 % 3, q*11, False, 'fall')
    litter(Q, q, 21, 13, (-1.6, 1.7), -2.2, -.75, .40, lambda x, y: .2 < x < 1.5 and y > -1.1); rain(Q, q, 13, 7, (-1.9, 1.9), -1.9, -1.0, .42, free=lambda x, y, z: -1.55 < x < 1.75 and .5 < z < 2.6)
# ---------------------------------------------------------------- 24 to 30 s: it stops, and the neighbours look over the fence
NB = [('n3', -0.87, 786), ('n1', -0.05, 760), ('n4', 0.77, 800), ('n5', 1.57, 774), ('n2', 2.38, 812)]
@uma
def _N():
    L = [ator(n, (lambda q, x=x, a=a, i=i: (x, 4.05, -1.0 + 1.0*sm((q - a)/9) - .10*(i % 2))), .62, [(0, ('susto', 'confuso', 'uau', 'susto', 'duvida')[i])], {0: dict(E=(-.36, .60, .1), D=(.36, .60, .1), r=0)}, 'N', sem=i*5, sombra=0, anda=False, olhar=[(712, (1.05, -.95, .2)), (850, (-1.0, 1.2, 1.4))]) for i, (n, x, a) in enumerate(NB)]
    def fr(c, s, q): pass
    return L, ator('crouch', (-.98, .95, 0), .62, [(0, 'medo'), (DROP, dict(c='susto', g=(5, 5))), (778, dict(c='confuso', g=(4, 5))), (850, dict(c='sorri', b='linha', g=(5, 0)))], {0: dict(E=(-.42, .75), D=(.42, .75), r=10), 850: dict(D=(.72, -.55), r=20)}, 'N', sem=5)
def N(Q, q):
    L, co = _N(); vis = [a for a, (n, x, t) in zip(L, NB) if q > t]; pinta(Q, q, vis); bit(Q, q, (1.92, 3.50, 1.20), .46, 1, 10); bit(Q, q, (.32, 3.50, 1.20), .46, 0, -8)
    land(Q, q, DROP, (1.05, -.95, 0), .46, 0, -20)
    litter(Q, q, 8, 34, (-2.6, 3.6), 1.25, 3.2, .42, lambda x, y: near_pot(x, y) or -1.7 < x < -.6 and y < 1.5); pinta(Q, q, [co]); inpot(Q, q); litter(Q, q, 9, 26, (-1.6, 2.7), -2.1, .75, .42, lambda x, y: near_pot(x, y) or abs(x - 1.75) < .7 and .1 < y < 1.4 or abs(x - 1.05) < .5 and abs(y + .95) < .4 or x < -.55 and y > .35)
# ---------------------------------------------------------------- 30 to 41 s: two men eat it
def held(k, hand, ang, sc=.62): 
    def f(c, s, q):
        x, y = s.J[hand]; c.save(); c.translate(x, y - .12); c.rotate(ang + 3*math.sin(q*.2)); c.scale(sc, sc); bitten(c, k, 1 if hand == 'E' else -1) if q >= BITE else meat(c, k); c.restore()
    return f
@uma
def _M():
    a = ator('zeb', (.42, 0, 0), .62, [(0, 'duvida'), (BITE, dict(c='orgulho', b='onda')), (1012, dict(c='confuso', b='onda', s=(-.04, -8), g=(3, -5))), (ARGUE, dict(c='foco', g=(0, 0))), (1134, 'grita')], {0: dict(E=(-.36, .52), D=(.42, .20), r=14), BITE - 22: dict(D=(.24, .22), r=0), BITE + 8: dict(D=(.50, .30)), ARGUE + 4: dict(D=(.58, .12), E=(-.70, -.30), r=26, inc=4)}, 'M', sem=5, frente=held(0, 'D', -14), chew=((BITE + 8, 1040),), shout=((1134, 1158), (1176, 1194), (1206, 1232)))
    b = ator('abe', (1.62, .05, 0), .62, [(0, 'confuso'), (BITE, dict(c='orgulho', b='onda')), (1018, dict(c='confuso', b='linha', s=(-.04, -8), g=(-3, -5))), (ARGUE, dict(c='foco')), (1134, 'grita')], {0: dict(E=(-.42, .20), D=(.36, .52), r=-14), BITE - 16: dict(E=(-.24, .24), r=0), BITE + 12: dict(E=(-.50, .30)), ARGUE + 4: dict(E=(-.58, .12), D=(.70, -.30), r=-26, inc=-4)}, 'M', sem=8, frente=held(1, 'E', 12), chew=((BITE + 14, 1048),), shout=((1156, 1178), (1192, 1232)))
    return a, b
def think(Q, q, q0, x, y, fn, tail):
    if q < q0: return
    k = salta(q - q0, .9, .4, .6)*208; Q.pinta(lambda c: (c.save(), c.translate(x, y + 6*math.sin(q*.1)), c.scale(k, k), bubble(c, fn, 1.0, .82, tail), c.restore()))
def M(Q, q):
    litter(Q, q, 8, 26, (-2.4, 4.4), .9, 3.2, .42); a, b = _M(); pinta(Q, q, [a, b])
    if q > 1052: think(Q, q, 1056, 262, 430, lambda c: (c.save(), c.translate(-.10, .52), c.scale(1.08, 1.08), sheep(c, q), c.restore()), 1); think(Q, q, 1074, 818, 430, lambda c: (c.save(), c.translate(-.06, .62), c.scale(.86, .86), deer(c, q), c.restore()), -1)
# ---------------------------------------------------------------- 41 to 47 s: the scientist
@uma
def _G():
    def fr(c, s, q):               # little round glasses
        p = s.m; 
    return ator('doc', (-.10, .55, .20), .72, [(0, dict(c='foco', g=(4, 5))), (1300, dict(c='confuso', g=(0, 0))), (1330, dict(c='susto', g=(0, -6)))], {0: dict(E=(-.40, .55), D=(.60, .30), r=26, inc=8), 1306: dict(r=0, inc=0, D=(.46, .40)), 1326: dict(E=(-.34, .10), D=(.46, .34))}, 'G', sem=5, olhar=[(1232, (.72, -.5, 1.5)), (1300, (0, -4, 1.7)), (1326, (.9, -3.2, 7.))])
def G(Q, q):
    pinta(Q, q, [_G()], frente=0.) ; bit(Q, q, (-1.45, -.52, 1.25), .30, 2, 20, False); bit(Q, q, (-.28, -.74, 1.115), .42, 0, 10)
# ---------------------------------------------------------------- 47 to 59 s: the vultures
VU = [(0, 1.0, 1.35, .74, 40), (-1.20, .2, .05, .80, 0), (1.18, .3, -.10, .80, 20), (-.10, -.7, -1.50, .88, 60)]
SEQ = {1: SICK - 40, 2: SICK + 14, 0: SICK + 36, 3: SICK + 52}
def H(Q, q):
    for i, (x, y, z, U, ph) in sorted(enumerate(VU), key=lambda o: -o[1][1]):
        t0 = SEQ[i]; face = 'blurp' if q >= t0 + 40 and (q - t0 - 40) % 56 < 34 else 'ill' if q >= t0 else 'full'
        puff = 1 + .10*sm((q - t0 - 28)/12)*(q < t0 + 40) - .06*math.exp(-max(0, (q - t0 - 40) % 56)*.25)*(q >= t0 + 40)
        def f(c): c.scale(puff, puff); vulture(c, q + ph, face, belly=1.12 if face == 'full' else 1.0)
        thing(Q, q, (x, y, z + .10*math.sin(q*.07 + ph)), U, f, (-2.5, 2.5, -2.2, 1.4), sombra=0)
        if face == 'blurp':
            t = (q - t0 - 40) % 56
            for j in range(5):
                u = t - j*5
                if u > 0: bit(Q, q, (x + (.10*math.sin(j*2.1))*u*.25, y - .25, z + .55*U + .02*u - .0042*u*u), .30*min(1, .4 + u*.08), j % 3, u*13 + j*70, False)
    caps(Q, q, 1660)
# ---------------------------------------------------------------- 59 to 63 s: they stop chewing
@uma
def _I():
    return [ator(n, (x, y, 0), .62, [(0, dict(c='foco')), (1786, dict(c='confuso', b='linha', g=(0, 4))), (1818, dict(c='susto', b='linha', g=g))], {0: dict(E=e, D=d, r=0), 1852: dict(E=(-.40, .80), D=(.40, .80))}, 'I', sem=s, frente=held(k, h, a), pisca=False, chew=((1700, 1786),)) for n, x, y, b, g, e, d, r, s, k, h, a in (('zeb', .44, 0, 'onda', (0, 3), (-.36, .9), (.40, .42), 0, 5, 0, 'D', -14), ('abe', 1.58, .05, 'onda', (0, 3), (-.40, .42), (.36, .9), 0, 8, 1, 'E', 12))]
def I(Q, q): litter(Q, q, 8, 26, (-2.4, 4.4), .9, 3.2, .42); pinta(Q, q, _I())
# ---------------------------------------------------------------- 63 to 65 s: the last piece, all the way down
def J(Q, q):
    u = (q - LAST)/59; C, R, f = cam(q); p, z, _ = proj(q, (0, 0, 1)); k = 190*(1 - u)**1.3 + f/z*.62; X = 540 + (float(p[0]) - 540)*u; Y = 960 + (float(p[1]) - 960)*u - 60*(1 - u)
    Q.pinta(lambda c: (c.save(), c.translate(X, Y), [c.drawLine(math.cos(a)*k*.85, math.sin(a)*k*.85, math.cos(a)*k*(1.2 + .25*(i % 2)), math.sin(a)*k*(1.2 + .25*(i % 2)), S(k*.05, '#FFFFFF', .8)) for i, a in enumerate(np.arange(0, 6.2, .57))], c.rotate(-20 + q*5), c.scale(k*1.5, k*1.5), meat(c, 0), c.restore()))
