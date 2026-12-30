from ajuda import *
from ator25 import Ator2, parede
import plano, cast, bonecos as B
from cast import *
from plano import cl as clip01, sm, run, farm, BANG, WAKE, TAPE
def ator(n, P, U, faces, K, c, **k):
    a, b = plano.CLIPES[c]['q']; faces = [(q, dict(x, g=(x['g'][0]/6, x['g'][1]/6)) if isinstance(x, dict) and 'g' in x else x) for q, x in faces]; P = P if callable(P) else [(a, tuple(P))] if not isinstance(P, list) else P
    return Ator2(n, P, {a - 24 if q == 0 else q: v for q, v in K.items()}, [(a - 30 if q == 0 else q, x) for q, x in faces], a, b, U=U, sem=k.pop('sem', len(n)*3 + ord(n[-1]) % 7), **k)
def cap(Q, q, t, cor='#FFFFFF', y=1440, tam=66, q0=None):
    L = t.split('|'); k = salta(q - q0, .35, .5, .6) if q0 is not None else 1
    Q.pinta(lambda c: (c.save(), c.translate(540, y), c.scale(k, k), [letra(c, x, 0, (i - (len(L) - 1)/2)*tam*1.22, tam, cor, '#17131F', .24, larg=960) for i, x in enumerate(L)], c.restore()))
FALAS = [(8, 60, 'In 1983...'), (64, 142, 'a 61-year-old|potato farmer'), (145, 228, 'entered one of the hardest|races in the world.'), (236, 300, 'He turned up|with no teeth.'), (306, 372, 'He said they rattled|when he ran.'), (383, 532, 'The race was|875 kilometres.'), (536, 578, "That's days of running."), (628, 674, 'After day one...'), (678, 728, 'he was far behind.'), (741, 820, 'That night, the other|runners stopped to sleep.'), (832, 934, 'Cliff woke up at 2am|by mistake...'), (938, 984, 'and just started running.'), (994, 1070, "He'd done this|all his life."), (1076, 1128, "His family couldn't|afford horses,"), (1130, 1188, 'so he chased the sheep|on foot.'), (1200, 1244, 'So he kept going.'), (1250, 1276, 'Slowly.'), (1280, 1338, 'Day and night.'), (1372, 1430, 'He won.'), (1452, 1530, 'By ten hours.'), (1546, 1626, 'They gave him|ten thousand dollars.'), (1632, 1716, 'He gave most of it|to the other runners.'), (1745, 1798, 'Slow is fine.'), (1805, 1880, "Just don't stop.")]
def caps(Q, q, y=1440):
    for a, b, t in FALAS:
        if a <= q < b: cap(Q, q, t, q0=a, y=y, cor='#FFD23E' if t in ('He won.', "Just don't stop.") else '#FFFFFF')
def boom(Q, q, q0, txt, xy, t=200, cor='#FF4A2E', dur=16, ang=-7):
    u = q - q0
    if not 0 <= u < dur: return
    k = salta(u, .8, .5, .8)
    def f(c):
        c.save(); c.translate(*xy); c.rotate(ang + 2*math.sin(u*2.1)); c.scale(k, k); w = t*.36*len(txt); P = []
        for i in range(28): a = i*math.pi/14; r = 1.35 if i % 2 else .94 + .12*math.sin(i*2.7); P.append((math.cos(a)*(w*r + 40), math.sin(a)*(t*.62*r + 40)))
        q_ = pol(P); c.drawPath(q_, F('#FFD23E')); c.drawPath(q_, S(16, INK)); letra(c, txt, 0, 0, t, cor, INK, .13); c.restore()
    Q.pinta(f)
def sign(Q, q, P, t, tam, cor, larg=9., U=.5, fr=.2, dirx=(1, 0, 0)): parede(Q, q, np.array(P), U, lambda c: (c.save(), c.scale(.01, .01), letra(c, t, 0, 0, tam, cor, esp=0, larg=larg*100), c.restore()), (-larg/2 - .2, larg/2 + .2, -.9, .9), frente=fr, dirx=dirx)
def arch(Q, q, w, dois=False):
    if dois: [(sign(Q, q, (x, .92, 4.05), w, 118, '#FFFFFF', 5), sign(Q, q, (x, .93, 3.30), 'SYDNEY TO MELBOURNE', 38, '#2B2130', 6)) for x in (-1.75, 1.05)]; return
    sign(Q, q, (0, .92, 4.05), w, 150, '#FFFFFF', 17); sign(Q, q, (0, .93, 3.30), 'SYDNEY TO MELBOURNE    1983    875 KM', 46, '#2B2130', 17)
def thing(Q, q, P, U, fn, box=(-1.5, 1.5, -2.6, .5), **k): return sprite(Q, q, np.array(P, float), U, fn, box, **k)
RX = dict(run1=-2.75, run2=-1.85, run3=-.95, run4=-.05, run5=1.98)
def stretch(i, q0=0): return {0: dict(E=(-.42, .9), D=(.42, .9), r=0), **{q0 + 4 + j*17 + i*5: [dict(E=(-.30, .42), D=(.62, -.75), inc=14), dict(E=(-.62, -.75), D=(.30, .42), inc=-14), dict(E=(-.7, -.1), D=(.7, -.1), inc=0, ag=.35), dict(E=(-.55, -.8), D=(.55, -.8), ag=0)][(j + i) % 4] for j in range(14)}}
@uma
def _A():
    R_ = [ator(n, (x, 0, 0), .62, [(0, ('esperto', 'foco', 'sorri', 'orgulho', 'neutro')[i])] + ([(120, dict(c='duvida', g=(6, 0)))] if n == 'run4' else [(126, dict(c='confuso', g=(-6, 0)))] if n == 'run5' else []), stretch(i) if n not in ('run4', 'run5') else {**{k: v for k, v in stretch(i).items() if k < 100}, 112: dict(E=(-.42, .9), D=(.42, .9), inc=0, ag=0, r=26 if n == 'run4' else -30, v=.1 if n == 'run4' else -.1)}, 'A', sem=i*5) for i, (n, x) in enumerate(RX.items())]
    return R_, ator('cliff0', (.95, 0, 0), .60, [(0, 'neutro'), (96, 'sorri'), (150, dict(c='grita', o='feliz', s=(-.03, -5)))], {0: dict(E=(-.42, .92), D=(.42, .92), r=0), 100: dict(D=(.66, -.40)), 112: dict(D=(.82, -.30)), 124: dict(D=(.62, -.42)), 136: dict(D=(.82, -.30)), 150: dict(D=(.42, .92)), 190: dict(v=.10), 210: dict(v=-.10)}, 'A', sem=5, frente=boots)
def A(Q, q): r, co = _A(); arch(Q, q, 'START', True); pinta(Q, q, [*r, co]); caps(Q, q, 1530)
def teeth(c, s, q):
    boots(c, s, q); x, y = s.J['D']; t = q - 300
    if not 262 <= q < 356: return
    c.save(); c.translate(x + .02, y - .16); c.rotate(-8 + 5*math.sin(q*1.7)*(q > 306)); dentures(c, 1.15, .5 + .5*math.sin(q*1.9) if q > 304 else .3); c.restore(); [c.drawPath(cur([(x + sg*.42, y - .30 + a), (x + sg*.50, y - .22 + a), (x + sg*.42, y - .12 + a)]), S(.024, INK)) for sg in (-1, 1) for a in (0, .16)] if q > 304 and q % 8 < 5 else None
@uma
def _B():
    r = [ator('run4', (-.05, .45, 0), .62, [(0, 'duvida'), (264, 'susto'), (356, 'medo')], {0: dict(r=30, v=.12)}, 'B', sem=3), ator('run5', (2.25, 1.3, 0), .62, [(0, 'confuso'), (268, 'susto'), (358, 'cansado')], {0: dict(r=-34, v=-.12)}, 'B', sem=4)]
    return r, ator('cliff0', (.95, 0, 0), .60, [(0, dict(c='grita', o='feliz', s=(-.03, -5))), (300, dict(c='sorri', g=(4, 4))), (330, dict(c='feliz', b='sorriso')), (352, dict(c='grita', o='feliz', s=(-.03, -5)))], {0: dict(E=(-.42, .9), D=(.42, .9), r=0), 256: dict(D=(.80, .02)), 350: dict(D=(.24, .52)), 364: dict(D=(.42, .85))}, 'B', sem=5, frente=teeth, pisca=False)
def B(Q, q):
    r, co = _B(); arch(Q, q, 'START', True); pinta(Q, q, [*r, co])
    if 306 <= q < 352:
        P, _, f = proj(q, (1.62, -.05, .94)); Q.pinta(lambda c: (c.save(), c.translate(float(P[0]) - 10, float(P[1])), c.rotate(8*math.sin(q*.9)), letra(c, 'CLACK' if q % 20 < 10 else 'CLICK', 0, 0, 62, '#FFD23E', '#17131F', .24), c.restore()))
    caps(Q, q)
from shapes import ROAD
import sets
def along(t):
    P = np.array([sets.LL(*p) for p in ROAD]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = t*d[-1]; return np.array([np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])])
prog = lambda q: sm((q - 392)/138)
@uma
def _M(): return ator('cliff', lambda q: (*along(clip01(prog(q))), .18), .52, [(0, 'sorri'), (450, 'foco'), (520, 'cansado')], {0: dict(E=(-.36, .55), D=(.36, .55), r=0)}, 'M', sem=5, frente=sneakers, sombra=.6, tombo=8.)
def pin(Q, q, ll, t, cor, dy=0, q0=0):
    x, y = sets.LL(*ll); k = salta(q - q0, .7, .4, .6) if q > q0 else 0
    if k <= 0: return
    p, z, f = proj(q, (x, y, .18)); u = f/z*.55*k; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(u, u), c.drawPath(el(0, 0, .30, .12), F('#17131F', .35)), shape(c, [(0, 0), (-.34, -.62), (-.36, -.95), (0, -1.22), (.36, -.95), (.34, -.62)], cor, .05, .7), c.drawPath(el(0, -.86, .16, .16), F('#FFFFFF')), c.drawPath(el(0, -.86, .16, .16), S(.035)), c.restore()))
    m = skia.Font(fonte(), 62).measureText(t)/2 + 26; X = float(np.clip(p[0], m, 1080 - m)); Q.pinta(lambda c: letra(c, t, X, float(p[1]) + dy, 62*k, '#FFFFFF', '#17131F', .24))
def M(Q, q):
    t = clip01(prog(q)); T = np.linspace(0, max(t, 1e-3), 60); pts = [proj(q, (*along(u), .185))[0] for u in T]; full = [proj(q, (*along(u), .18))[0] for u in np.linspace(0, 1, 70)]
    Q.pinta(lambda c: [c.drawLine(*map(float, full[i]), *map(float, full[i + 1]), S(9, '#FFFDF4', .9)) for i in range(0, 69, 2)]); Q.pinta(lambda c: (c.drawPath(pol(pts, False), S(30, INK)), c.drawPath(pol(pts, False), S(18, '#E8322E'))) if t > .002 else None)
    pin(Q, q, (151.2, -33.87), 'SYDNEY', '#2F86E0', 62, 378); pin(Q, q, (144.96, -37.81), 'MELBOURNE', '#2FA36A', 74, 400); pinta(Q, q, [_M()])
    n = int(round(875*t)); Q.pinta(lambda c: letra(c, f'{n} KM', 540, 330, 170, '#FFD23E', '#17131F', .16)); caps(Q, q, 1560)
def jog(c, y0, v, x): return lambda q: (x, y0 - v*max(0, q - BANG - 2), 0)
@uma
def _C():
    V = dict(run1=.20, run2=.215, run3=.19, run4=.225, run5=.205); r = [ator(n, jog('C', 0, V[n], RX[n] if n != 'run4' else -.25), .62, [(0, 'foco'), (BANG, 'furia')], {0: dict(E=(-.30, .30), D=(.42, .55), ag=.35, r=0), BANG + 2: dict(ag=0, E=(-.42, .7), D=(.42, .7))}, 'C', sem=i*4) for i, n in enumerate(RX)]
    return r, ator('cliff', lambda q: (.95, -.0165*max(0, q - BANG - 14), 0), .60, [(0, 'sorri'), (BANG, 'susto'), (BANG + 16, 'sorri'), (668, dict(c='confuso', g=(-5, 6))), (704, 'triste')], {0: dict(E=(-.40, .85), D=(.40, .85), r=0), BANG: dict(E=(-.7, -.3), D=(.7, -.3)), BANG + 14: dict(E=(-.42, .52), D=(.42, .52)), 668: dict(v=-.13)}, 'C', sem=5, frente=sneakers)
def C(Q, q):
    r, co = _C(); arch(Q, q, 'START'); vis = [a for a, n in zip(r, RX) if a.W[int(q - a.q0)][1] > -5.3]; pinta(Q, q, [*vis, co])
    for i, n in enumerate(RX): poeira(Q, q, (RX[n] if n != 'run4' else -.25, -1.2 - .3*i, .05), .8, BANG + 8 + i*2, n=5, cor=('#C9B79A', '#E6D9C0', '#F6EEDC'), vida=30)
    s = max(0, q - 604)*.026; thing(Q, q, (.12, -.55 - s, 0), .46, lambda c: snail(c, q), (-1, 1.2, -1, .2)); boom(Q, q, BANG, 'BANG!', (540, 440), 210, '#E8322E', 18); caps(Q, q, 1500)
def zzz(Q, q, P, seed=0, n=3):
    for j in range(n):
        t = ((q*.012 + j/n + seed*.37) % 1); p, z, f = proj(q, (P[0] + .10*math.sin(t*6) - .15 + .5*t, P[1], P[2] + 1.0*t)); k = f/z*(.10 + .16*t); Q.pinta(lambda c: letra(c, 'Z', float(p[0]), float(p[1]), k, '#FFFFFF', '#17131F', .22, alfa=min(1, 4*t, 3*(1 - t))))
def bed(Q, q, P, n, cor, t0=0): parede(Q, q, np.array(P, float), .56, lambda c: sleeper(c, n, cor, q + t0), (-1.7, 2.8, -1.4, .2), frente=.3)
BEDS = [((.1, 2.3, 0), 'run4', '#8A5AC8', 40), ((-.75, 1.25, 0), 'run2', '#2F86E0', 0), ((.55, .25, 0), 'run1', '#E23B4E', 70), ((-.38, -.75, 0), 'run3', '#F29A1F', 20)]
def N(Q, q):
    for P, n, cor, t in BEDS: bed(Q, q, P, n, cor, t)
    for i, (P, *_x) in enumerate(BEDS): zzz(Q, q, (P[0] - .4, P[1], .5), i)
    caps(Q, q, 1500)
def bag(c, s, q):
    p0 = s.L(s.quadro(q)['N']); g = [s.L(v['b']) for v in s.quadro(q)['pernas']]; y0 = p0[1] + .40; y1 = max(v[1] for v in g) + .14; x0 = p0[0]; x1 = (g[0][0] + g[1][0])/2; w = .035*math.sin(q*.9); q_ = cur([(x0 - .40, y0), (x0 + .40, y0), (x1 + .46 + w, (y0 + y1)/2), (x1 + .34, y1 - .05), (x1, y1), (x1 - .34, y1 - .05), (x1 - .46 + w, (y0 + y1)/2)], True, .7); c.drawPath(q_, F('#2FA36A', 1, gl((x0 - .45, 0), (x0 + .45, 0), ['#7ED0A0', '#2FA36A', '#1C6E46'], None))); c.drawPath(q_, S(.034)); [c.drawPath(cur([(x0 - .36, y), (x0, y + .07), (x0 + .38, y)]), S(.018, '#1C6E46')) for y in np.arange(y0 + .22, y1 - .1, .24)]; e = cur([(x0 - .42, y0 + .02), (x0, y0 + .09), (x0 + .42, y0 + .02), (x0, y0 - .07)], True, .9); c.drawPath(e, F('#F6F1E6')); c.drawPath(e, S(.028))
@uma
def _W():
    a = ator('cliff', (.05, -.15, 0), .60, [(0, 'susto'), (WAKE + 22, dict(c='confuso', g=(-6, 3))), (908, dict(c='duvida', g=(-5, 2)))], {0: dict(E=(-.75, -.45), D=(.75, -.45), r=0), WAKE: dict(pula=.34, ramp=4), WAKE + 6: dict(pula=0, ramp=5), WAKE + 22: dict(E=(-.34, .30), D=(.42, .30), r=-22, v=-.12), 900: dict(D=(.40, -.42)), 924: dict(D=(.42, .4), v=0)}, 'W', sem=5, meio=None, frente=bag)
    b = ator('cliff', lambda q: (.05 + max(0, q - 940)*.058, -.15 - max(0, q - 940)*.012, 0), .60, [(0, 'sorri')], {0: dict(E=(-.42, .5), D=(.42, .5), r=20)}, 'W', sem=5, frente=sneakers); return a, b
def W(Q, q):
    a, b = _W(); ring = 838 <= q < 902; sh = math.sin(q*2.6) if ring else 0; bed(Q, q, (1.0, 1.9, 0), 'run2', '#2F86E0'); bed(Q, q, (-1.7, 2.6, 0), 'run1', '#E23B4E', 40); zzz(Q, q, (.6, 1.9, .5), 1)
    if q < WAKE: parede(Q, q, np.array([-.35, -.15, 0.]), .60, lambda c: sleeper(c, 'cliff', '#2FA36A', q), (-1.7, 2.8, -1.4, .2), frente=.3)
    elif q < 938: pinta(Q, q, [a])
    else:
        thing(Q, q, (.05, -.05, 0), .6, lambda c: (shape(c, [(-.62, .0), (-.55, -.22), (-.15, -.30), (.2, -.20), (.58, -.26), (.70, -.02), (0, .05)], '#2FA36A', .034), c.drawPath(cur([(-.4, -.10), (0, -.16), (.45, -.10)]), S(.018, '#1C6E46')))); pinta(Q, q, [b])
    thing(Q, q, (-1.20, -1.05, .84), .54, lambda c: clock(c, 2, 0, sh), (-1, 1, -1, 1), sombra=0)
    if ring and q % 6 < 4: p = proj(q, (-1.2, -1.05, 1.42))[0]; Q.pinta(lambda c: (c.save(), c.translate(float(max(p[0], 215)), float(p[1])), c.rotate(-9 + 6*sh), letra(c, 'RRRING!', 0, 0, 84, '#FFD23E', '#17131F', .22), c.restore()))
    caps(Q, q, 1500)
SHEEP = [(1.55, .5, 0), (2.25, -.25, 1), (2.75, 1.0, 2), (3.35, .15, 3), (3.9, .8, 4), (4.5, -.1, 5), (1.9, 1.6, 6)]
@uma
def _H(): return ator('boy', lambda q: (farm(q) + .10*math.sin(q*.05), .1, 0), .60, [(0, dict(c='grita', o='feliz', s=(-.03, -5))), (1076, 'foco'), (1120, dict(c='grita'))], {0: dict(E=(.42, .72, -.2), D=(.42, .72, -.2), r=62), **{1000 + i*20: dict(E=(.45, .75, -.42 + .34*(i % 2)), D=(.45, .75, -.08 - .34*(i % 2)), fr=8) for i in range(10)}}, 'H', sem=5, anda=False)
def rain(Q, q, n=90):
    r = random.Random(8); L = []
    for j in range(n): v = r.uniform(34, 52); x = (r.uniform(0, 1300) - q*v*.22) % 1300 - 100; y = (r.uniform(0, 2100) + q*v) % 2100 - 100; L.append((x, y, v))
    Q.pinta(lambda c: [c.drawLine(x, y, x - v*.30, y + v*1.3, S(3.2 if v > 44 else 2.2, '#EAF2FF', .42)) for x, y, v in L])
def H(Q, q):
    O = sorted([(y, 0, x, y, s) for x, y, s in SHEEP] + [(.1, 1, 0, 0, 0)], key=lambda o: -o[0])
    for _, k, x, y, s in O:
        if k: pinta(Q, q, [_H()])
        else: w = .16*math.sin(q*.06 + s*2); thing(Q, q, (farm(q) + x + w, y, .05*abs(math.sin(q*.38 + s))), .95, lambda c: sheep(c, q, s), (-.8, 1, -1.2, .2))
    rain(Q, q); caps(Q, q)
shuf = {0: dict(E=(-.40, .50), D=(.40, .50), r=0, fr=5)}
@uma
def _go(c, f): return ator('cliff', lambda q: (-1.2, run(c, q), 0), .62, [(0, f)], shuf, c, sem=5, frente=sneakers)
def R(Q, q): pinta(Q, q, [_go('R', 'foco')]); caps(Q, q)
def U(Q, q): zzz(Q, q, (-3.9, -1.0, 1.1), 2); pinta(Q, q, [_go('U', 'cansado')]); caps(Q, q)
@uma
def _V(): return ator('cliff', lambda q: (-1.2, run('V', q), 0), .62, [(0, 'cansado'), (1306, dict(c='confuso', g=(6, 0))), (1328, 'sorri')], {**shuf, 1304: dict(v=.13), 1330: dict(v=0)}, 'V', sem=5, frente=sneakers)
def V(Q, q): thing(Q, q, (-2.6 + (q - 1291)*.075, run('V', q) + 1.5, 0), .80, lambda c: roo(c, q), (-1.6, 1.2, -3.4, .3)); pinta(Q, q, [_V()]); caps(Q, q)
def crowd(c, f0, ys=(.9, 1.7, 2.6, 3.6, 4.8), depois=None, q0=0, energia=1):
    r = random.Random(3); L = []; a, b = plano.CLIPES[c]['q']
    for i, y in enumerate(ys):
        for s in (-1, 1):
            for j in range(2):
                n = FANS[(i*4 + (s > 0)*2 + j) % len(FANS)]; K = {0: dict(E=(-.45, .5), D=(.45, .5), r=-s*(42 + r.uniform(-8, 8)))}; q = a + r.randint(2, 12)
                while q < b and energia: K[q] = dict(E=(-.70, -.55), D=(.70, -.55), pula=.12, ramp=5); K[q + 7] = dict(E=(-.72, -.05), D=(.72, -.05), pula=0, ramp=5); q += r.randint(14, 19)
                L.append(ator(n, (s*(2.35 + j*.95 + .12*(i % 2)), y + .35*j, 0), .60, [(0, r.choice(f0))], K, c, sem=i*7 + j*3 + (s > 0), apaga=.10))
    return L
@uma
def _J():
    y = lambda q: 1.55 - (q - 1341)*.055 if q < 1400 else 1.55 - 59*.055 - (1 - math.exp(-(q - 1400)*.10))*.35
    co = ator('cliff', lambda q: (0, y(q), 0), .62, [(0, 'cansado'), (TAPE, dict(c='grita', o='feliz', s=(-.03, -5))), (1392, dict(c='grita', o='feliz', s=(-.03, -5)))], {0: dict(E=(-.40, .50), D=(.40, .50), r=0), TAPE: dict(E=(-.75, -.60), D=(.75, -.60)), 1402: dict(E=(-.75, -.35), D=(.75, -.75)), 1414: dict(E=(-.75, -.75), D=(.75, -.35)), 1426: dict(E=(-.75, -.35), D=(.75, -.75))}, 'J', sem=5, frente=sneakers); return crowd('J', ('feliz', 'uau', 'grita', 'feliz')), co, y
def tape(Q, q, y):
    u = q - TAPE; a = []
    if u < 0: a = [[(x, 0, 1.02 + .02*math.sin(q*.3 + x*3)) for x in np.linspace(-2.1, 2.1, 30)]]
    elif u < 45: a = [[(s*(2.1 - v*2.0) , y(q) - .30 + v*0 + .55*(1 - v)*min(1, u/12), max(.05, 1.02 + .10*math.sin(v*9 + q*.6) - .024*u*(1 - v)*1.4 - .012*u*v)) for v in np.linspace(0, 1, 18)] for s in (-1, 1)]
    for L in a: p = [proj(q, w) for w in L]; z = np.mean([w[1] for w in p]); k = 1100/z*.10; pt = [tuple(map(float, w[0])) for w in p]; Q.pinta(lambda c: (c.drawPath(cur(pt), S(k*1.25, INK)), c.drawPath(cur(pt), S(k, '#FFFFFF')), c.drawPath(cur(pt), S(k*.36, '#E23B4E'))))
def J(Q, q): L, co, y = _J(); arch(Q, q, 'FINISH'); pinta(Q, q, L) ; (tape(Q, q, y), pinta(Q, q, [co])) if q >= TAPE else (pinta(Q, q, [co]), tape(Q, q, y)); confete(Q, q, TAPE, (0, -.3, 2.6), n=110, esp=(3.4, 2.0), sobe=1.8); caps(Q, q)
def tea(c, s, q):
    sneakers(c, s, q); import objetos; x, y = s.J['D']; objetos.xicara(c, x - .10, y - .06, .9)
@uma
def _G():
    co = ator('cliff', (.55, -1.10, -.10), .60, [(0, 'orgulho'), (1496, dict(c='sorri', g=(-5, -2))), (1512, dict(c='grita', o='feliz', s=(-.03, -5)))], {0: dict(E=(-.36, .70), D=(.36, .42), r=-6), 1456: dict(D=(.26, .02)), 1474: dict(D=(.36, .42)), 1498: dict(E=(-.75, -.50), v=-.10), 1508: dict(E=(-.90, -.35)), 1518: dict(E=(-.72, -.55))}, 'G', pes='sentado', sem=5, frente=tea, sombra=0)
    r = ator('run1', lambda q: (-.85 + .10*math.sin(q*.11), 6.2 - max(0, q - 1470)*.095, 0), .62, [(0, 'cansado'), (1510, 'susto')], {0: dict(E=(-.42, .95), D=(.42, .95), r=0, fr=16, ag=.18), 1512: dict(E=(-.6, .1), D=(.6, .1))}, 'G', sem=7); z = [ator('trab2', (2.0, .9, 0), .60, [(0, 'cansado')], {0: dict(r=-20)}, 'G', sem=3, apaga=.1)]; return co, r, z
def G(Q, q):
    co, r, z = _G(); arch(Q, q, 'FINISH'); pinta(Q, q, [*z, r]); pinta(Q, q, [co]); t = 10*sm((q - 1440)/46); k = salta(q - 1438, .7, .4, .6); Q.pinta(lambda c: (c.save(), c.translate(235, 640), c.scale(250*k, 250*k), clock(c, 6 + t, (t*60) % 60, .25*math.sin(q*1.6) if 0 < t < 10 else 0), c.restore())); caps(Q, q)
GIVE = [1636, 1652, 1668]; SEAT = [-.75, .35, 1.45]
@uma
def _P():
    def hand(c, s, q):
        sneakers(c, s, q); x, y = s.J['E']; n = 5 if q < GIVE[0] else 4 if q < GIVE[1] else 3 if q < GIVE[2] else 2
        for i in range(n): c.save(); c.translate(x + .03*i, y - .10 - .045*i); c.rotate(-14 + i*9); c.scale(.36, .36); cash(c); c.restore()
    co = ator('cliff', (-1.72, -.25, 0), .60, [(0, 'susto'), (1580, dict(c='confuso', g=(0, 6))), (1606, dict(c='duvida', g=(6, 0))), (1628, 'sorri'), (1676, dict(c='grita', o='feliz', s=(-.03, -5)))], {0: dict(E=(-.34, .34), D=(.44, .85), r=8), 1604: dict(v=.13, r=38), **{g - 6: dict(D=(.34, .30)) for g in GIVE}, **{g: dict(D=(.95, -.05), ramp=4) for g in GIVE}, 1690: dict(D=(.72, -.60), v=0, r=14), 1704: dict(D=(.88, -.40))}, 'P', sem=5, frente=hand)
    R_ = []
    for i, (n, x, g) in enumerate(zip(('run2', 'run3', 'run1'), SEAT, GIVE)):
        def fr(c, s, q, g=g):
            if q >= g + 13: x_, y_ = s.J['E']; c.save(); c.translate(x_ + .28, y_ - .04); c.rotate(-6 + 3*math.sin(q*.2)); c.scale(.40, .40); cash(c); c.restore()
        R_.append(ator(n, (x, .42, -.14), .60, [(0, 'cansado'), (g + 13, 'uau'), (1696, 'feliz')], {0: dict(E=(-.36, .74), D=(.36, .74), r=-6 - 6*i, fr=8), g + 11: dict(E=(-.34, .10), D=(.60, .2), fr=0), 1698: dict(D=(.72, -.55))}, 'P', pes='sentado', sem=i*4 + 2, sombra=0, frente=fr))
    return co, R_
def P(Q, q):
    co, R_ = _P(); arch(Q, q, 'FINISH'); pinta(Q, q, R_); pinta(Q, q, [co])
    for g, x in zip(GIVE, SEAT):
        t = (q - g)/13
        if 0 <= t < 1: a, b = np.array([-1.2, -.35, 1.35]), np.array([x - .15, .1, 1.05]); w = a + (b - a)*t + [0, 0, .75*4*t*(1 - t)]; p, z, f = proj(q, w); u = f/z*.22; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(t*380), c.scale(u, u*(.35 + .65*abs(math.cos(t*7)))), cash(c), c.restore()))
    caps(Q, q)
@uma
def _Z(): return ator('cliff', lambda q: (-.15, 1.0 + (q - 1721)*.036, 0), .62, [(0, 'sorri')], {0: dict(E=(-.42, .50), D=(.42, .50), r=180), 1790: dict(D=(.42, .5)), 1826: dict(D=(.80, -.60)), 1838: dict(D=(.95, -.40)), 1850: dict(D=(.75, -.62)), 1862: dict(D=(.95, -.40))}, 'Z', sem=5, frente=sneakers)
def Z(Q, q):
    pinta(Q, q, [_Z()]); thing(Q, q, (.80, .1 + (q - 1721)*.010, 0), .46, lambda c: snail(c, q), (-1, 1.2, -1, .2)); caps(Q, q, 1500)
    if q >= 1836: Q.pinta(lambda c: letra(c, 'Cliff Young, 1922 to 2003', 540, 1625, 44, '#FFFFFF', '#17131F', .22, alfa=clip01((q - 1836)/12)))
