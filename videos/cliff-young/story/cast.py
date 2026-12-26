"""Cliff, the runners, the boy, and the animals and props drawn by hand."""
from ajuda import *
import bonecos as B, elenco
from bonecos import EL, D, simples, HAT, YH
INK = '#2B2130'
def shade(cor, k): v = [int(cor[i:i + 2], 16) for i in (1, 3, 5)]; v = [min(255, x*k) if k <= 1 else 255 - (255 - x)/k for x in v]; return '#%02X%02X%02X' % tuple(int(x) for x in v)
def grad(cor): return (shade(cor, 1.7), cor, shade(cor, .80), shade(cor, .52))
def shape(c, pts, cor, w=.030, t=.8, fecha=True): q = cur(pts, fecha, t); c.drawPath(q, F(cor)); c.drawPath(q, S(w)); return q
def bald(c, p):                    # grey tufts at the sides, three hairs on top
    for s in (-1, 1): shape(c, [(s*.44, .20), (s*.38, .06), (s*.43, -.04), (s*.52, -.08), (s*.60, .02), (s*.57, .12), (s*.61, .20), (s*.52, .26)], '#D9D5DE', .024)
    [c.drawPath(cur([(x, -.13), (x + .02 + x*.2, -.24), (x + .09, -.30 - y)]), S(.020)) for x, y in ((-.10, .0), (0, .05), (.10, .01))]
CAP_ = [(-.47, .10), (-.47, -.10), (-.33, -.25), (0, -.31), (.33, -.25), (.47, -.10), (.47, .10), (.40, .02), (.34, -.06), (0, -.10), (-.34, -.06), (-.40, .02)]
def hair(cor, band=None):
    def f(c, p):
        shape(c, CAP_, cor, .024); [c.drawPath(cur([(x, -.10), (x + .05, -.18), (x + .16, -.24)]), S(.013, shade(cor, 1.6), .7)) for x in (-.26, -.08, .10)]
        if band: q = pol([(-.475, .0), (-.35, -.095), (0, -.135), (.35, -.095), (.475, .0), (.475, .10), (.35, .0), (0, -.035), (-.35, .0), (-.475, .10)]); c.drawPath(q, F(band)); c.drawPath(q, S(.022))
    return f
def curly(cor):
    def f(c, p): [(c.drawPath(el(x, y, .135, .125), S(.05)),) for x, y in PUF]; [c.drawPath(el(x, y, .135, .125), F(cor)) for x, y in PUF]
    PUF = [(-.40, .02), (-.34, -.14), (-.18, -.24), (0, -.28), (.18, -.24), (.34, -.14), (.40, .02), (0, -.16), (-.16, -.12), (.16, -.12)]; return f
def cap(cor):
    def f(c, p): shape(c, [(-.45, .02), (-.43, -.18), (-.24, -.34), (0, -.38), (.24, -.34), (.43, -.18), (.45, .02), (0, -.06)], cor); shape(c, [(-.40, .0), (0, -.09), (.40, .0), (.46, .10), (0, .05), (-.46, .10)], shade(cor, .72), .026)
    return f
for n, f, y in (('bald', bald, -.26), ('r1', hair('#8A4E2A', '#E23B4E'), -.24), ('r2', curly('#3A2A26'), -.24), ('r3', hair('#E0A83A', '#2F62C4'), -.24), ('r4', cap('#2FA36A'), -.24), ('r5', hair('#4A3430'), -.24), ('boy', cap('#A86A3A'), -.24)): HAT[n] = f; YH[n] = y
def bib(c, x, y, n, cor='#E23B4E'):
    q = ret(x - .15, y - .11, x + .15, y + .11, .015); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.018)); c.drawPath(ret(x - .15, y - .11, x + .15, y - .065), F(cor)); c.save(); c.translate(x, y + .025); c.scale(.01, .01); letra(c, n, 0, 0, 15, '#231F2B', esp=0); c.restore()
def singlet(cor, stripe, n):
    def f(c, w, h, t, costas):
        a, b = w; c.drawPath(ret(-b*1.2, -.35, b*1.2, h*1.2), F(cor, 1, gl((-b, 0), (b, 0), list(grad(cor)), [0, .25, .62, 1]))); q = pol([(-b*1.2, .66*h), (b*1.2, .66*h), (b*1.2, h*1.2), (-b*1.2, h*1.2)]); c.drawPath(q, F(stripe)); c.drawPath(q, S(.018)); x = t*.6
        c.drawPath(pol([(x - .30, -.2), (x - .22, -.2), (x + .30, .6*h), (x + .20, .64*h)]), F(stripe)) if not costas else None
        if not costas: bib(c, x, .36*h, n, stripe)
    return f
def overalls(c, w, h, t, k): elenco.macacao(c, w, h, t, k); (None if k else bib(c, t*.6, .31*h, '64', '#F07A1E'))
def rw(n, chap, cor, st, num, **k): EL[n] = D(EL['trab1'], chapeu=chap, roupa=singlet(cor, st, num), **dict(dict(w=(.30, .33), h=1.02, cab='#5A3A2A', cab2='#3A241A', cabk=.34, cabr=.012, caby=.7), **k))
rw('run1', 'r1', '#F2C22E', '#E23B4E', '7'); rw('run2', 'r2', '#E23B4E', '#FFFFFF', '12', cab='#3A2A26', cab2='#241A18'); rw('run3', 'r3', '#2F86E0', '#F2F0FA', '3', cab='#E0A83A', cab2='#A8741E'); rw('run4', 'r4', '#2FA36A', '#FFD23E', '21'); rw('run5', 'r5', '#8A5AC8', '#FFD23E', '18', cab='#4A3430', cab2='#2A1C1A')
gy = dict(cab='#D9D5DE', cab2='#A29CA8', cabk=.34, cabr=.03, caby=.8)
EL['cliff0'] = D(EL['trab1'], chapeu='bald', roupa=lambda *a: elenco.macacao(*a), w=(.24, .33), h=.98, **gy); EL['cliff'] = D(EL['cliff0'], roupa=overalls)
EL['boy'] = D(EL['trab1'], chapeu='boy', roupa=lambda *a: simples(*a, cor=grad('#C8A070'), bolso=False), w=(.22, .28), h=.80, cab='#8A5A3A', cab2='#5E3C24', cabk=.34, cabr=.012, caby=.7)
FANS = ['trab1', 'moderna', 'trab2', 'roxa', 'ruiva', 'func', 'leitor', 'velho2']
def boots(c, s, q):                # his work boots, over the plain shoes
    for g in s.quadro(q)['pernas']:
        x, y = s.L(g['b']); L = 1 if g['s'] > 0 else -1; k = shape(c, [(x - .10, y - .34), (x + .10, y - .34), (x + .105, y - .04), (x + L*.20 + .05*L, y + .02), (x + L*.24, y + .13), (x - L*.13, y + .13), (x - L*.11, y - .04)], '#6E4A2E', .030, .35); c.drawPath(pol([(x - .13 if L > 0 else x - .25, y + .10), (x + .25 if L > 0 else x + .13, y + .10), (x + .25 if L > 0 else x + .13, y + .16), (x - .13 if L > 0 else x - .25, y + .16)]), F('#2B2130')); [c.drawLine(x - .05, y - .26 + i*.07, x + .06, y - .25 + i*.07, S(.016, '#E8D0A0')) for i in range(3)]
def sneakers(c, s, q):
    for g in s.quadro(q)['pernas']:
        x, y = s.L(g['b']); d = g['R'][:, 1]; m = s.m; e = float(d@m.dir); L = 1 if (e if abs(e) > .2 else g['s']) > 0 else -1; k = .62 + .38*min(1, abs(e)*1.2); shape(c, [(x - L*.09, y - .06), (x + L*.05, y - .07), (x + L*.17*k, y + .02), (x + L*.22*k, y + .11), (x - L*.12, y + .11)], '#FFFFFF', .026, .5); c.drawLine(x - L*.10, y + .115, x + L*.21*k, y + .115, S(.030, '#E23B4E')); c.drawLine(x - L*.01, y - .02, x + L*.10*k, y + .06, S(.018, '#2F86E0'))
def dentures(c, k=1., abre=.5):
    c.save(); c.scale(k, k)
    for s in (-1, 1):
        y = s*(.05 + .11*abre); q = cur([(-.24, y), (-.20, y + s*.13), (0, y + s*.17), (.20, y + s*.13), (.24, y), (0, y + s*.015)], True, .7); c.drawPath(q, F('#F28AA0')); c.drawPath(q, S(.026)); [(c.drawPath(ret(x - .034, min(y - s*.055, y + s*.03), x + .034, max(y - s*.055, y + s*.03), .012), F('#FFFDF6')), c.drawPath(ret(x - .034, min(y - s*.055, y + s*.03), x + .034, max(y - s*.055, y + s*.03), .012), S(.014))) for x in np.arange(-.175, .18, .07)]
    c.restore()
def snail(c, t):
    c.save(); s = .04*math.sin(t*.25); q = cur([(-.62 - s, 0), (-.50, -.10), (-.1, -.12), (.32, -.14), (.42, -.42), (.58, -.50), (.68, -.38), (.62, -.14), (.60 + s, 0)], True, .6); c.drawPath(q, F('#E8C49A')); c.drawPath(q, S(.035)); h = el(-.10, -.38, .36, .34); c.drawPath(h, F('#C8643E', 1, gl((-.4, -.7), (.2, 0), ['#F09A5A', '#C8643E', '#8E3A22'], None))); c.drawPath(h, S(.036)); c.drawPath(cur([(-.10 + .30*math.cos(a)*(1 - a/16), -.38 + .28*math.sin(a)*(1 - a/16)) for a in np.linspace(0, 14, 40)]), S(.026, '#7E2E1A'))
    for x in (.50, .62): c.drawLine(x, -.46, x + .03, -.70, S(.050)); c.drawLine(x, -.46, x + .03, -.70, S(.022, '#E8C49A')); c.drawPath(el(x + .03, -.73, .055, .06), F('#FFFFFF')); c.drawPath(el(x + .03, -.73, .055, .06), S(.020)); c.drawPath(el(x + .045, -.73, .02, .024), F(INK))
    c.drawPath(cur([(.52, -.27), (.58, -.23), (.64, -.27)]), S(.020)); c.restore()
def sheep(c, t, seed=0, d=1):
    c.save(); c.scale(d, 1); ph = t*.75 + seed; [c.drawLine(x, -.40, x + .16*math.sin(ph + p), -.02 - .08*max(0, math.cos(ph + p)), S(.085)) for x, p in ((-.30, 0), (-.18, 2.6), (.20, 3.4), (.32, .6))]; r = random.Random(seed); P = [(-.40, -.55), (-.30, -.75), (-.08, -.84), (.16, -.82), (.34, -.70), (.38, -.50), (.20, -.38), (-.05, -.35), (-.28, -.40)]; [c.drawPath(el(x, y, .17, .15), S(.055)) for x, y in P]; [c.drawPath(el(x, y, .17, .15), F('#FBF6EC')) for x, y in P]; c.drawPath(el(-.0, -.58, .36, .22), F('#FBF6EC')); [c.drawPath(cur([(x, y), (x + .05, y + .05), (x + .10, y)]), S(.016, '#CFC4B4')) for x, y in ((-.22, -.62), (.02, -.70), (-.05, -.50), (.16, -.56))]
    shape(c, [(.38, -.90), (.54, -.92), (.70, -.76), (.72, -.62), (.60, -.58), (.44, -.68)], '#3A3036', .026); shape(c, [(.40, -.86), (.28, -.88), (.26, -.78), (.38, -.78)], '#3A3036', .022); c.drawPath(el(.55, -.80, .05, .055), F('#FFFFFF')); c.drawPath(el(.57, -.80, .02, .026), F(INK)); [c.drawPath(el(x, y, .09, .07), F('#FBF6EC')) for x, y in ((.38, -.93), (.47, -.96))]; c.restore()
def roo(c, t):
    h = abs(math.sin(t*.16)); c.save(); c.translate(0, -.75*h); c.rotate(-8 + 14*h); A = '#C87A4A'; shape(c, [(-.20, -.62), (-.55, -.40 - .1*h), (-1.05, -.30 - .25*h), (-1.30, -.42 - .35*h), (-1.02, -.18 - .2*h), (-.50, -.12), (-.10, -.32)], A); shape(c, [(-.30, -.30), (-.36, -.72), (-.14, -1.12), (.10, -1.50), (.30, -1.56), (.36, -1.20), (.30, -.70), (.12, -.28)], A); c.drawPath(cur([(.14, -.36), (.28, -.75), (.28, -1.15), (.12, -.85)], True, .8), F('#F0C89A'))
    shape(c, [(-.32, -.62), (-.02, -.66), (.16, -.42), (.02 - .1*h, -.16), (.34 - .3*h, -.02 + .10*h), (.30 - .3*h, .06 + .10*h), (-.10 - .1*h, .02 + .06*h), (-.26, -.22)], shade(A, .9)); shape(c, [(.20, -1.22), (.44, -1.06), (.58, -1.14), (.60, -1.06), (.44, -.94), (.18, -1.06)], shade(A, .9), .026)
    [shape(c, [(x, -1.86), (x - .10, -2.16), (x + .02, -2.28), (x + .10, -1.90)], A, .028) for x in (.18, .34)]; shape(c, [(.10, -1.50), (.10, -1.80), (.30, -1.94), (.56, -1.82), (.80, -1.66), (.80, -1.54), (.56, -1.50), (.34, -1.46)], A); c.drawPath(el(.79, -1.61, .05, .045), F(INK)); c.drawPath(el(.46, -1.74, .065, .075), F('#FFFFFF')); c.drawPath(el(.46, -1.74, .065, .075), S(.020)); c.drawPath(el(.485, -1.74, .026, .034), F(INK)); c.restore()
def clock(c, h, m, shake=0., r=.5):
    c.save(); c.rotate(shake*9); [c.drawLine(s*r*.5, r*.8, s*r*.75, r*1.18, S(.10)) for s in (-1, 1)]; [(c.save(), c.translate(s*r*.62, -r*.92), c.rotate(s*38), c.drawPath(el(0, 0, r*.38, r*.26), F('#F2B632')), c.drawPath(el(0, 0, r*.38, r*.26), S(.036)), c.restore()) for s in (-1, 1)]; c.drawPath(el(0, 0, r, r), F('#E23B4E')); c.drawPath(el(0, 0, r, r), S(.045)); c.drawPath(el(0, 0, r*.80, r*.80), F('#FFFBEF')); c.drawPath(el(0, 0, r*.80, r*.80), S(.026))
    for i in range(12): a = i*math.pi/6; k = .58 if i % 3 == 0 else .66; c.drawLine(math.sin(a)*r*k, -math.cos(a)*r*k, math.sin(a)*r*.73, -math.cos(a)*r*.73, S(.026 if i % 3 else .040))
    a = 2*math.pi*(h/12 + m/720); c.drawLine(0, 0, math.sin(a)*r*.40, -math.cos(a)*r*.40, S(.066)); a = 2*math.pi*m/60; c.drawLine(0, 0, math.sin(a)*r*.62, -math.cos(a)*r*.62, S(.042)); c.drawPath(el(0, 0, .05, .05), F('#E23B4E')); c.restore()
def cash(c, w=2.1, h=1.):
    q = ret(-w/2, -h/2, w/2, h/2, .05); c.drawPath(q, F('#8FCB9A', 1, gl((-w/2, 0), (w/2, 0), ['#CBE8B8', '#8FCB9A', '#5EA878'], None))); c.drawPath(q, S(.055, INK)); c.drawPath(ret(-w/2 + .10, -h/2 + .10, w/2 - .10, h/2 - .10, .03), S(.024, '#2F6E4A')); c.drawPath(el(0, 0, h*.32, h*.32), F('#EAF6E4')); c.drawPath(el(0, 0, h*.32, h*.32), S(.028, '#2F6E4A')); c.save(); c.scale(.01, .01); letra(c, '$', 0, 0, 48, '#24493F', esp=0); c.restore()
def sleeper(c, ch, cor, t, face='dorme'):      # someone in a sleeping bag, side on, head to the left
    b = .035*math.sin(t*.09); q = cur([(-.55, -.02), (-.60, -.42), (-.30, -.60 - b), (.4, -.66 - b*1.6), (1.5, -.56 - b), (2.35, -.52), (2.62, -.25), (2.45, .0)], True, .7); c.drawPath(q, F(cor, 1, gl((0, -.7), (0, 0), [shade(cor, 1.6), cor, shade(cor, .6)], None))); c.drawPath(q, S(.036)); [c.drawPath(cur([(x, -.60 - b), (x + .06, -.30), (x, -.02)]), S(.020, shade(cor, .55), .8)) for x in (.2, .8, 1.4, 2.0)]; p_ = cur([(-1.35, 0), (-1.42, -.22), (-.95, -.30), (-.45, -.22), (-.42, 0)], True, .7); c.drawPath(p_, F('#F6F1E6')); c.drawPath(p_, S(.030)); c.save(); c.translate(-.82, -.62); p = D(q=0, cara=dict(o='dorme', b='o' if math.sin(t*.09) > 0 else 'linha', s=(0, 0)), ang=-68, vira=0, sobe=0, reb=(1, 1, 0, 1)); B.cabeca(c, EL[ch], p); c.restore()
