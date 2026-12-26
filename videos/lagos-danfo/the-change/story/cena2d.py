from ajuda import *
from ator25 import Ator2, parede
import plano, cast
from cast import EL, note, naira, INK
from plano import bus, car, cl as clip01, sm, KNOCK, LAND, GO, HIT
SEM = {}
def ator(n, P, U, faces, K, c, on=None, **k):      # one person in clip c; on='bus'|'car' rides along
    a, b = plano.CLIPES[c]['q']; f = {'bus': bus, 'car': car}.get(on); k.setdefault('sombra', 0 if on else .5); P = P if callable(P) else [(a, tuple(P))] if not isinstance(P, list) else P
    return Ator2(n, P, {a - 24 if q == 0 else q: v for q, v in K.items()}, [(a - 30 if q == 0 else q, x) for q, x in faces], a, b, U=U, sem=k.pop('sem', len(n)*3 + ord(n[0]) % 7), base=(lambda q: np.array(f(c, q)[:3])) if f else None, **k)
def held(side, w=.66, ang=0, dx=0, dy=0, desde=0, ate=9999):
    def f(c, s, q):
        if not desde <= q < ate: return
        x, y = s.J[side]; c.save(); c.translate(x + dx, y + dy); c.rotate(ang + 3*math.sin(q*.21)); c.scale(w, w); note(c, 1., .48) if 0 else (c.scale(.476, .476), note(c)); c.restore(); L = s.J['c' + side]; v = np.array([x, y]) - L; r = .052; q_ = el(x, y, r, r); c.drawPath(q_, F('#FBF7FA')); c.drawPath(q_, S(.022))
    return f
FALAS = []        # (first frame, last frame, words, who)
def cap(Q, q, t, cor='#FFFFFF', y=1420, tam=66, q0=None):
    L = t.split('|'); k = salta(q - q0, .35, .5, .6) if q0 is not None else 1
    Q.pinta(lambda c: (c.save(), c.translate(540, y), c.scale(k, k), [letra(c, x, 0, (i - (len(L) - 1)/2)*tam*1.22, tam, cor, '#17131F', .24, larg=960) for i, x in enumerate(L)], c.restore()))
def caps(Q, q, y=1420):
    for a, b, t, w in FALAS:
        if a <= q < b: cap(Q, q, t, {'c': '#FFD23E', 'w': '#FFB3CB', 'm': '#A9D8FF', 'o': '#C9F2B8'}.get(w, '#FFFFFF'), q0=a, y=y)
N_ = [(6, 60, 'This is how|my parents met.', 'n'), (68, 116, 'OSHODI! OSHODI!', 'c'), (116, 172, 'Enter with|your change o!', 'c'), (182, 240, 'The fare was|five hundred naira.', 'n'), (246, 296, 'Nobody had change.', 'n'),
      (438, 492, 'Conductor!|My change!', 'w'), (494, 524, 'My own nko?', 'm'), (528, 566, 'Una two, join am!', 'c'), (568, 612, 'Go and share it!', 'c'), (652, 712, 'So they went|to look for change.', 'n'), (734, 772, 'No change.', 'w'), (792, 838, 'No change, my friend.', 'o'), (862, 912, 'They never found it.', 'n'), (984, 1052, 'Till today, nobody|has collected their', 'n'), (1052, 1112, 'FIVE HUNDRED.', 'n')]
FALAS += N_
fala = lambda a, b: dict(fala=(a, b))
def nohshake(Q, q, c): x, y, z = bus(c, q)[:3]; parede(Q, q, np.array([x, y - 2.17, z + 1.17]), .5, lambda c: (c.save(), c.scale(.01, .01), letra(c, 'NO SHAKING', 0, 0, 23, '#231F2B', esp=0), c.restore()), (-1.9, 1.9, -.5, .5), frente=.6)
def crew(c, cf, dK=None, cK=None):
    d = ator('driver', (.42, -1.30, .40), .54, [(0, 'furia')], {0: dict(E=(-.30, .50), D=(.30, .50), r=-14)}, c, 'bus', pes='livre')
    co = ator('cond', (-1.10, -.55, .46), .60, cf, cK or {0: dict(E=(-.95, -.35), D=(.42, -.62), r=-12, inc=-13)}, c, 'bus', sem=5)
    return d, co
@uma
def _A():
    d, co = crew('A', [(0, 'uau'), (62, dict(c='grita'))], cK={0: dict(E=(-.90, .15), D=(.42, -.62), r=-12, inc=-13), 64: dict(E=(-.95, -.40), inc=-18), 78: dict(E=(-.80, -.05)), 88: dict(E=(-.98, -.42), inc=-14), 102: dict(E=(-.80, -.05)), 116: dict(E=(-.70, .10), inc=-10), 132: dict(E=(-.98, -.30), inc=-17), 150: dict(E=(-.75, .0))})
    co.fala = (66, 170); return [d, ator('p2', (-.36, -1.15, .44), .50, [(0, 'medo')], {0: dict(E=(-.42, .55), D=(.42, .55), r=-10)}, 'A', 'bus', pes='livre'), co, ator('blue', (.40, -.12, -.12), .52, [(0, 'neutro'), (70, 'susto'), (130, 'bravo')], {0: dict(E=(-.24, .45), D=(.24, .45), r=-10)}, 'A', 'car', pes='livre')]
def A(Q, q): pinta(Q, q, _A()); nohshake(Q, q, 'A'); caps(Q, q)
def seats(c, f1, f2, K1, K2, up=None):
    j = up or (lambda i: (lambda q: np.zeros(3))); at = lambda P, i: (lambda q: np.array(P, float) + j(i)(q)); s = dict(pes='livre', sombra=0); t = dict(pes='sentado', sombra=0)
    return [ator('p1', at((-.56, 1.36, .40), 2), .47, [(0, 'cansado'), (KNOCK, 'susto')], {0: dict(E=(-.3, .6), D=(.3, .6))}, c, **s), ator('mallam', at((0, 1.40, .40), 3), .47, [(0, 'calmo'), (KNOCK, 'susto')], {0: dict(E=(-.3, .6), D=(.3, .6))}, c, **s), ator('p2', at((.56, 1.36, .40), 4), .47, [(0, 'duvida'), (KNOCK, 'susto')], {0: dict(E=(-.3, .6), D=(.3, .6))}, c, **s),
            ator('dad', at((-.36, .40, .36), 0), .465, f1, K1, c, frente=held('E', .84, -6, .36, -.02) if c == 'B' else None, **t), ator('mum', at((.36, .40, .33), 1), .465, f2, K2, c, frente=held('D', .84, 6, -.36, -.02) if c == 'B' else None, **t)]
@uma
def _B():
    return seats('B', [(0, 'neutro'), (200, 'sorri'), (244, dict(c='duvida', g=(6, 0))), (270, 'confuso')], [(0, 'neutro'), (206, 'sorri'), (246, dict(c='duvida', g=(-6, 0))), (274, 'confuso')], {0: dict(E=(-.42, .75), D=(.3, .7), r=0), 196: dict(E=(-.50, .16)), 244: dict(v=.12, r=22, cab=4), 272: dict(v=0, r=0, s=-.05)}, {0: dict(E=(-.3, .7), D=(.42, .75), r=0), 204: dict(D=(.50, .16)), 246: dict(v=-.12, r=-22, cab=-4), 276: dict(v=0, r=0, s=-.05)})
def B(Q, q): pinta(Q, q, _B()); caps(Q, q)
@uma
def _C(): return list(crew('C', [(0, 'esperto'), (HIT, 'susto')]))
def boom(Q, q, q0, txt, xy, t=200, cor='#FF4A2E', dur=16, ang=-7):
    u = q - q0
    if not 0 <= u < dur: return
    k = salta(u, .8, .5, .8); R = 1.0
    def f(c):
        c.save(); c.translate(*xy); c.rotate(ang + 2*math.sin(u*2.1)); c.scale(k, k); w = t*.36*len(txt); P = []
        for i in range(28): a = i*math.pi/14; r = 1.35 if i % 2 else .94 + .12*math.sin(i*2.7); P.append((math.cos(a)*(w*r + 40), math.sin(a)*(t*.62*r + 40)))
        q_ = pol(P); c.drawPath(q_, F('#FFD23E')); c.drawPath(q_, S(16, INK)); letra(c, txt, 0, 0, t, cor, INK, .13); c.restore()
    Q.pinta(f)
def splash(Q, q, q0, P, n=46):
    u = q - q0
    if not 0 <= u < 26: return
    r = random.Random(4); L = []
    for j in range(n): a = r.uniform(0, 6.28); v = r.uniform(.03, .085); w = r.uniform(.07, .16); X = (P[0] + math.cos(a)*v*u, P[1] + math.sin(a)*v*u*.7, P[2] + w*u - .0075*u*u); (X[2] > 0) and L.append((*proj(q, X)[:2], r.uniform(.02, .055), r.random()))
    Q.pinta(lambda c: [(c.drawPath(el(float(p[0]), float(p[1]), k*1000/z, k*1150/z), F('#9A7A5A' if h < .6 else '#C8A880')), c.drawPath(el(float(p[0]), float(p[1]), k*1000/z, k*1150/z), S(3, INK, .7))) for p, z, k, h in L if z > .3])
def C(Q, q): pinta(Q, q, _C()); nohshake(Q, q, 'C'); splash(Q, q, HIT, (-1.5, -4.72, .05)); boom(Q, q, HIT + 2, 'GBAM!', (330, 1290), 190)
@uma
def _G():
    def up(i):
        d, h, s = (0, 2, 5, 3, 6)[i], (.11, .11, .12, .12, .12)[i], (.10, -.10, 0, 0, 0)[i]
        def f(q):
            t = q - 345 - d*.4; z = 0
            if t > 0: z = h*math.sin(min(t, 14)/14*math.pi) + (h*.35*math.sin(min(max(t - 14, 0), 9)/9*math.pi)); 
            x = s*math.sin(clip01((q - 345)/8)*math.pi/2)*math.exp(-max(0, q - KNOCK - 5)*.12) if q < 372 else s*.05; return np.array([x, 0, z])
        return f
    ow = {0: dict(E=(-.6, -.2), D=(.6, -.2)), KNOCK + 8: dict(E=(-.36, -.50), D=(.40, .5))}; ow2 = {0: dict(E=(-.6, -.2), D=(.6, -.2)), KNOCK + 8: dict(D=(.36, -.50), E=(-.40, .5))}
    return seats('G', [(0, 'susto'), (KNOCK + 1, dict(c='medo', o='fecho')), (366, 'triste')], [(0, 'susto'), (KNOCK + 1, dict(c='medo', o='fecho')), (366, 'bravo')], ow, ow2, up)
def stars(Q, q, q0, P, n=7, dur=26):
    u = q - q0
    if not 0 <= u < dur: return
    p, z, f = proj(q, P); k = f/z
    def g(c):
        for j in range(n):
            a = -math.pi*.97 + j/(n - 1)*math.pi*.94; r = k*(.12 + .30*(1 - math.exp(-u*.16))); x, y = p[0] + math.cos(a)*r*1.3, p[1] + math.sin(a)*r; s = k*.052*(1 - u/dur)**.4*(1.25 if j % 2 else .9); T_ = pol([(x + math.cos(i*math.pi/5 + u*.12)*s*(1 if i % 2 else .45), y + math.sin(i*math.pi/5 + u*.12)*s*(1 if i % 2 else .45)) for i in range(10)]); c.drawPath(T_, F('#FFD23E')); c.drawPath(T_, S(s*.22, INK))
    Q.pinta(g)
def G(Q, q): pinta(Q, q, _G()); stars(Q, q, KNOCK, (0, .30, 1.84)); boom(Q, q, KNOCK, 'KPOM!', (540, 330), 170, '#E8322E', 20, 5)
@uma
def _H():
    return [*crew('H', [(0, 'susto')], cK={0: dict(E=(-.95, -.55), D=(.42, -.62), r=-8, inc=-20)}), ator('blue', (.40, -.12, -.12), .52, [(0, 'neutro'), (390, dict(c='susto', g=(0, -6))), (LAND + 3, 'furia')], {0: dict(E=(-.24, .45), D=(.24, .45), r=-10), LAND + 6: dict(E=(-.7, -.2))}, 'H', 'car', pes='livre')]
def H(Q, q): pinta(Q, q, _H()); nohshake(Q, q, 'H'); boom(Q, q, LAND, 'GBOA!', (600, 520), 170)
@uma
def _I():
    co = ator('cond', (-1.12, -.42, .44), .60, [(0, 'cansado'), (480, 'duvida'), (522, 'esperto'), (528, dict(c='grita')), (612, 'feliz')], {0: dict(E=(-.42, .3), D=(.42, -.62), r=-70), 505: dict(E=(-.50, -.1)), 526: dict(E=(-.72, -.88), inc=-2), 566: dict(E=(-1.0, .22), inc=-14), 586: dict(E=(-.70, -.55), inc=-4), 616: dict(E=(-.9, -.75))}, 'I', 'bus', sem=5, frente=held('E', .92, -4, -.38, .0, 505, 574)); co.fala = (528, 612)
    W = ator('mum', [(435, (-2.74, .10, 0))], .60, [(0, dict(c='grita')), (494, 'bravo'), (572, 'confuso'), (600, 'susto')], {0: dict(E=(-.40, .85), D=(.82, -.05), r=42), 456: dict(D=(.70, .28)), 468: dict(D=(.86, -.10)), 495: dict(D=(.42, .55), E=(-.42, .55)), 566: dict(D=(.95, .15)), 580: dict(D=(.52, .25)), 606: dict(r=-14, v=-.08)}, 'I', fala=(438, 490), frente=held('D', .86, 6, -.10, -.05, 575))
    M = ator('dad', [(435, (-3.42, .74, 0))], .60, [(0, 'neutro'), (460, dict(c='duvida')), (494, dict(c='grita')), (524, 'confuso'), (600, 'susto')], {0: dict(E=(-.40, .95), D=(.42, .95), r=40), 492: dict(E=(-.75, .20), D=(.78, .10)), 526: dict(E=(-.42, .7), D=(.42, .7)), 606: dict(r=-24)}, 'I', fala=(494, 522))
    d = ator('driver', (.42, -1.30, .40), .54, [(0, 'cansado')], {0: dict(E=(-.30, .50), D=(.30, .50), r=-14)}, 'I', 'bus', pes='livre'); return [d, co, W, M]
def I(Q, q): pinta(Q, q, _I()); nohshake(Q, q, 'I'); parede(Q, q, np.array([-3.55, 2.42, 2.55]), .5, lambda c: (c.save(), c.scale(.01, .01), letra(c, 'BUS STOP', 0, 0, 40, '#FFFFFF', esp=0, larg=200), c.restore()), (-1.2, 1.2, -.6, .6), frente=.3); caps(Q, q)
def pair(c, xa, xb, y, faces, faces2, z=1.08, ra=14, rb=-14, U=.60, extra=None, dy=-.16, hw=.26):   # the two, one note between them
    a, b = plano.CLIPES[c]['q']; sway = lambda q: .02*math.sin(q*.13); L = lambda s: (lambda q: ((xa + xb)/2 + s*hw, y + dy, z + sway(q))); K = extra or {}
    m = ator('dad', (xa, y, 0), U, faces, {0: dict(E=(-.42, .92), wD=1, r=ra), **K.get('m', {})}, c, liD=L(-1)); w = ator('mum', (xb, y, 0), U, faces2, {0: dict(D=(.42, .92), wE=1, r=rb), **K.get('w', {})}, c, liE=L(1)); return [m, w], (lambda q: ((xa + xb)/2, y + dy - .03, z + sway(q)))
def between(Q, q, P, w=.60): x = P(q); parede(Q, q, np.array(x), w/2.1, lambda c: (c.save(), c.rotate(2*math.sin(q*.17)), note(c), c.restore()), (-1.3, 1.3, -.8, .8), frente=.25)
@uma
def _K(): return pair('K', -4.42, -3.48, 1.0, [(0, 'cansado'), (676, dict(c='duvida', g=(6, 0))), (700, 'neutro')], [(0, 'bravo'), (680, dict(c='bravo', g=(-6, 0))), (704, 'cansado')], extra=dict(m={676: dict(v=.14, cab=4), 700: dict(v=0, cab=0)}, w={680: dict(v=-.14, cab=-4), 704: dict(v=0, cab=0)}))
def K(Q, q): p, n = _K(); pinta(Q, q, p); between(Q, q, n); caps(Q, q)
def sign(Q, q, P, t, tam, cor, larg=9., U=.5, fr=.2): parede(Q, q, np.array(P), U, lambda c: (c.save(), c.scale(.01, .01), letra(c, t, 0, 0, tam, cor, esp=0, larg=larg*100), c.restore()), (-larg/2 - .2, larg/2 + .2, -.9, .9), frente=fr)
@uma
def _L():
    m = ator('mama', (0, 2.02, .16), .62, [(0, 'cansado'), (734, dict(c='bravo')), (756, 'cansado')], {0: dict(E=(-.30, .52), D=(.30, .52), r=0), 732: dict(D=(.72, .02), E=(-.42, .60), v=.10), 742: dict(D=(.50, .02), v=-.10), 752: dict(D=(.74, .02), v=.10), 762: dict(D=(.50, .04), v=0)}, 'L', fala=(734, 762)); p, n = pair('L', -.98, .98, .62, [(0, 'sorri'), (748, 'triste')], [(0, 'sorri'), (750, 'triste')], ra=112, rb=-112, z=1.10, hw=.37); return [m, *p], n
def L(Q, q): p, n = _L(); pinta(Q, q, p); between(Q, q, n, .80); sign(Q, q, (0, 1.15, 2.40), 'MAMA PEACE STORES', 60, '#B2242E', 6.0); sign(Q, q, (0, 1.25, .66), 'NO CREDIT TODAY', 30, '#FFF4E0', 2.3); sign(Q, q, (0, 1.25, .46), 'COME TOMORROW', 30, '#FFD23E', 2.3); caps(Q, q)
@uma
def _R():
    m = ator('mallam', (0, 2.05, 0), .62, [(0, 'sorri'), (790, dict(c='sorri')), (822, 'feliz')], {0: dict(E=(-.40, .55), D=(.42, .50), r=0), 790: dict(D=(.72, .0), E=(-.72, .0), v=.08), 804: dict(v=-.08), 818: dict(v=.06), 832: dict(E=(-.40, .55), D=(.42, .50), v=0)}, 'R', fala=(792, 830)); p, n = pair('R', -1.0, 1.0, .62, [(0, 'cansado'), (806, 'triste')], [(0, 'cansado'), (808, 'bravo')], ra=108, rb=-108, z=1.12, hw=.37); return [m, *p], n
def smoke(Q, q, P, n=9, sz=.30, al=.20, cor='#E8DCEC'):
    L_ = []
    for j in range(n): t = ((q*.011 + j/n) % 1); X = (P[0] + .16*math.sin(t*5 + j*1.7) + .25*t, P[1] + .1, P[2] + 1.5*t); p, z, f = proj(q, X); L_.append((p, f/z*sz*(.35 + t), al*math.sin(math.pi*min(1, t*1.05))))
    Q.pinta(lambda c: [c.drawPath(el(float(p[0]), float(p[1]), k, k), skia.Paint(AntiAlias=True, Color=skia.Color(232, 220, 236, int(255*a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1., k*.45)))) for p, k, a in L_])
def R(Q, q): p, n = _R(); pinta(Q, q, p); between(Q, q, n, .80); smoke(Q, q, (0, 1.2, .98)); sign(Q, q, (0, 1.40, 3.00), 'SUYA SPOT', 62, '#B2242E', 3.6); caps(Q, q)
@uma
def _T():
    dance = lambda s, a=846: {0: dict(E=(-.70, .05), D=(.70, .05), r=-10*s), **{a + i*11 + 4*(s > 0): dict(E=(-.70 - .1*(i % 2), .05 - .35*(i % 2)), D=(.70 + .1*(i % 2), -.30 + .35*(i % 2)), inc=(-7 if i % 2 else 7), ag=.12*(i % 2)) for i in range(11)}}
    g, b = ator('groom', (-.46, 1.25, 0), .60, [(0, 'feliz')], dance(1), 'T', sem=2), ator('bride', (.46, 1.25, 0), .60, [(0, 'feliz')], dance(-1), 'T', sem=6)
    toss = lambda s, a: {0: dict(E=(-.35, .35), D=(.35, .35), r=s*62), **{a + i*13: dict(D=((.80, .55, .15) if i % 2 == 0 else (.45, .35, -.35)), inc=(4 if i % 2 else -3)) for i in range(9)}}
    gs = [ator('g1', (-1.62, .55, 0), .60, [(0, 'feliz')], toss(1, 848), 'T', sem=3), ator('g4', (1.66, .70, 0), .60, [(0, 'uau')], toss(-1, 853), 'T', sem=9), ator('g5', (-1.30, 2.05, 0), .58, [(0, 'feliz')], toss(1, 857), 'T', sem=4), ator('g3', (1.36, 2.15, 0), .58, [(0, 'feliz')], toss(-1, 850), 'T', sem=8), ator('g2', (-2.35, 1.6, 0), .60, [(0, 'uau')], toss(1, 851), 'T', sem=11)]
    def plate(c, s, q):
        x, y = s.J['E']; c.save(); c.translate(x + .16, y - .03); h = cur([(-.25, -.02), (-.17, -.15), (-.02, -.21), (.14, -.17), (.25, -.02)], True, .7); c.drawPath(h, F('#F0641E', 1, gl((-.2, -.2), (.2, 0), ['#FF9A3E', '#F0641E', '#B83E12'], None))); c.drawPath(h, S(.024, INK)); R_ = random.Random(5); [c.drawPath(el(R_.uniform(-.17, .17), R_.uniform(-.13, -.04), .012, .007), F('#FFD9A0')) for _ in range(20)]; k = cur([(.02, -.16), (.10, -.30), (.24, -.30), (.26, -.18), (.14, -.12)], True, .8); c.drawPath(k, F('#9A4A1E')); c.drawPath(k, S(.022, INK)); w = cur([(-.36, -.03), (.36, -.03), (.22, .07), (-.22, .07)], True, .3); c.drawPath(w, F('#FFFFFF')); c.drawPath(w, S(.026, INK)); c.restore()
        x, y = s.J['D']; c.save(); c.translate(x, y); c.rotate(-60); c.drawLine(0, 0, .20, 0, S(.050, INK)); c.drawLine(0, 0, .20, 0, S(.026, '#D8D4DE')); c.drawPath(el(.25, 0, .07, .045), F('#E8E4EE')); c.drawPath(el(.25, 0, .07, .045), S(.022, INK)); c.restore()
    e = {0: dict(E=(-.24, .34), D=(.40, .30), r=-8)}; [e.update({900 + i*16: dict(D=(.30, -.22)), 908 + i*16: dict(D=(.42, .26))}) for i in range(5)]
    co = ator('cond', (1.95, -1.40, 0), .62, [(0, dict(c='feliz', o='feliz')), (938, dict(c='esperto')), (956, 'feliz')], e, 'T', sem=5, frente=plate); return [g, b, *gs], co
def spray(Q, q, q0=846, n=24):
    r = random.Random(3); L_ = []
    for j in range(n):
        per = r.randint(44, 66); s = r.choice((-1, 1)); t = ((q - q0 + r.randint(0, 66)) % per)/30; a = np.array([s*r.uniform(1.0, 1.5), r.uniform(.4, 1.6), 1.75]); w = a + [-s*r.uniform(.30, .85)*(1 - math.exp(-t*2.6)) + .10*math.sin(t*5 + j), r.uniform(-.2, .3)*t, r.uniform(.5, .9)*(1 - math.exp(-t*3)) - .62*t]
        if w[2] > .03: p, z, f = proj(q, w); z > .4 and L_.append((z, p, f/z*.105, t*160 + j*50, math.cos(t*5 + j)))
    L_.sort(key=lambda x: -x[0]); Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), c.scale(k, k*(abs(h)*.8 + .2)), note(c), c.restore()) for z, p, k, a, h in L_])
def T(Q, q): p, co = _T(); pinta(Q, q, p); spray(Q, q); pinta(Q, q, [co]); caps(Q, q)
@uma
def _X():
    s = dict(pes='sentado', sombra=0, h=1); return [ator('olddad', (-.60, 1.42, -.02), .58, [(0, 'neutro'), (1010, dict(c='bravo', g=(6, 0))), (1040, 'cansado')], {0: dict(E=(-.40, .72), D=(.36, .72), r=6), 1008: dict(v=.13), 1040: dict(v=0)}, 'X', pes='sentado', sombra=0), ator('oldmum', (.60, 1.42, -.02), .58, [(0, 'calmo'), (1016, dict(c='bravo', g=(-6, 0))), (1044, 'cansado')], {0: dict(E=(-.36, .72), D=(.40, .72), r=-6), 1014: dict(v=-.13), 1044: dict(v=0)}, 'X', pes='sentado', sombra=0)]
def X(Q, q): parede(Q, q, np.array([0, 2.44, 2.35]), 1.04/2.1, lambda c: note(c), (-1.3, 1.3, -.8, .8), frente=.1); pinta(Q, q, _X()); caps(Q, q, 1560)
