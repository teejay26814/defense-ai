"""Mrs. Crouch, the neighbours, the two tasters, the scientist, the dog, the vultures, and the meat. All drawn by hand in code."""
from ajuda import *
import bonecos as B, elenco
from bonecos import EL, D, simples, HAT, YH, vestido
INK = '#2B2130'
def shade(cor, k): v = [int(cor[i:i + 2], 16) for i in (1, 3, 5)]; v = [min(255, x*k) if k <= 1 else 255 - (255 - x)/k for x in v]; return '#%02X%02X%02X' % tuple(int(x) for x in v)
def grad(cor): return (shade(cor, 1.7), cor, shade(cor, .80), shade(cor, .52))
def shape(c, pts, cor, w=.030, t=.8, fecha=True, sh=None): q = cur(pts, fecha, t); c.drawPath(q, F(cor, 1, sh)); c.drawPath(q, S(w, INK)) if w else None; return q
def line(c, pts, w, cor=INK, a=1.): c.drawPath(cur(pts), S(w, cor, a))
# ---------------------------------------------------------------- hats and clothes
def straw(c, p):                   # her wide straw hat with a ribbon
    q = cur([(-.70, -.02), (-.42, -.13), (0, -.17), (.42, -.13), (.70, -.02), (.40, .06), (0, .03), (-.40, .06)], True, .9); c.drawPath(q, F('#EBC56A', 1, gl((0, -.17), (0, .08), ['#FBE3A0', '#E0B252'], None))); c.drawPath(q, S(.030)); shape(c, [(-.34, -.08), (-.33, -.30), (-.18, -.42), (0, -.44), (.18, -.42), (.33, -.30), (.34, -.08), (0, -.05)], '#F3D383', .030)
    shape(c, [(-.345, -.08), (-.34, -.20), (0, -.165), (.34, -.20), (.345, -.08), (0, -.045)], '#2F86C8', .022); [line(c, [(x, -.40 + abs(x)*.3), (x*1.06, -.22)], .012, '#C89A46', .8) for x in (-.18, -.06, .08, .20)]
def felt(cor, band):
    def f(c, p):
        shape(c, [(-.68, -.00), (-.40, -.11), (0, -.14), (.40, -.11), (.68, -.04), (.42, .07), (0, .04), (-.42, .07)], cor, .030); shape(c, [(-.35, -.06), (-.33, -.32), (-.17, -.40), (0, -.34), (.17, -.41), (.33, -.31), (.35, -.06), (0, -.03)], shade(cor, 1.25), .030); shape(c, [(-.35, -.06), (-.345, -.15), (0, -.12), (.345, -.15), (.35, -.06), (0, -.025)], band, .020)
    return f
def tufts(c, p):                   # a bald top with wild white side hair
    for s in (-1, 1): shape(c, [(s*.40, .22), (s*.37, .02), (s*.42, -.12), (s*.58, -.20), (s*.56, -.08), (s*.70, -.06), (s*.61, .05), (s*.72, .13), (s*.59, .17), (s*.60, .28), (s*.48, .27)], '#F2EEF4', .026)
    line(c, [(-.05, -.17), (-.10, -.28), (-.02, -.33)], .020); line(c, [(.04, -.17), (.06, -.30), (.14, -.31)], .020)
for n, f, y in (('straw', straw, -.20), ('feltb', felt('#7A4E30', '#3A2A24'), -.22), ('feltg', felt('#5E6A4A', '#2F3428'), -.22), ('tufts', tufts, -.24)): HAT[n] = f; YH[n] = y
def apron(cor):
    def f(c, w, h, t, k):
        vestido(c, w, h, t, k, cor=grad(cor)); a, b = w
        if k: line(c, [(-b, .40*h), (0, .43*h), (b, .40*h)], .07, '#FFFFFF'); return
        x = t*.6; shape(c, [(x - .13, .10*h), (x + .13, .10*h), (x + .15, .40*h), (x - .15, .40*h)], '#FBF6EE', .020, .2); [c.drawLine(x + s*.12, .11*h, x + s*.18, -.1, S(.050, '#FBF6EE')) for s in (-1, 1)]; shape(c, [(x - .20, .40*h), (x + .20, .40*h), (x + .31, .70*h), (x + .28, .92*h), (x - .28, .92*h), (x - .31, .70*h)], '#FBF6EE', .022, .35); c.drawLine(-b, .405*h, b, .405*h, S(.040, '#E9DFD4')); [line(c, [(x + u, .46*h), (x + u*1.5, .86*h)], .012, '#C9BEC4') for u in (-.10, .02, .13)]
    return f
def braces(shirt, trousers):       # shirt with braces
    def f(c, w, h, t, k):
        a, b = w; c.drawPath(ret(-b*1.2, -.35, b*1.2, h*1.2), F(shirt, 1, gl((-b, 0), (b, 0), list(grad(shirt)), [0, .25, .62, 1]))); q = pol([(-b*1.2, .70*h), (b*1.2, .70*h), (b*1.2, h*1.2), (-b*1.2, h*1.2)]); c.drawPath(q, F(trousers)); c.drawPath(q, S(.020)); x = t*.6
        for s in (-1, 1): c.drawLine(x*.5 + s*.15, .70*h, x*.5 + s*.13, -.1, S(.066)); c.drawLine(x*.5 + s*.15, .70*h, x*.5 + s*.13, -.1, S(.040, '#8A5A34'))
        None if k else [B.botao(c, x, y*h, .015, '#F4EADA') for y in (.14, .30, .46, .60)]
    return f
br = dict(cab='#8A4A28', cab2='#5C2E18', cabk=.6, cabr=0, caby=1.)
EL['crouch'] = D(EL['ruiva'], chapeu='straw', roupa=apron('#F0B232'), w=(.22, .39), h=1.22, **br)
EL['zeb'] = D(EL['trab1'], chapeu='feltb', roupa=braces('#D8473A', '#4A5A8A'), w=(.27, .38), h=.94, cab='#6E4A30', cab2='#46301E', bigode=('#6E4626', 1.25, 'morsa'))
EL['abe'] = D(EL['barba'], chapeu='feltg', roupa=braces('#4FA89A', '#7A5A42'), w=(.22, .29), h=1.06, cab='#C9C2C6', barba='#D9D4DA')
EL['doc'] = D(EL['vinc'], chapeu='tufts', topo=None, cab='#F2EEF4', cab2='#B8B0C0', cabk=.3, cabr=.02, caby=.7, bigode=('#F2EEF4', 1.2, 'morsa'), w=(.24, .33), h=1.0)
EL['n1'] = D(EL['roxa'], w=(.22, .38), h=1.22); EL['n2'] = D(EL['trab2'], roupa=braces('#F4BE2C', '#5A4A3A')); EL['n3'] = D(EL['xale']); EL['n4'] = D(EL['trab1'], chapeu='feltb', roupa=braces('#8A62C4', '#3E4A5A')); EL['n5'] = D(EL['ruiva'], roupa=lambda *a: vestido(*a, cor=grad('#2FA36A'), blusa='#F4F0F2'), chapeu='touca')
# ---------------------------------------------------------------- the meat
OUTL = [[(-.50, -.02), (-.40, -.30), (-.08, -.36), (.24, -.32), (.50, -.12), (.46, .16), (.18, .32), (-.16, .30), (-.42, .22)], [(-.44, -.28), (-.10, -.40), (.26, -.38), (.48, -.18), (.38, .10), (.12, .38), (-.10, .46), (-.24, .30), (-.42, .08)]]
def bitten(c, k, side):            # the same piece with bites gone
    H = [(.42, -.30), (.24, -.40), (.52, -.10)] if k == 0 else [(.34, -.36), (.16, -.44), (.48, -.18)]
    c.save(); [c.clipPath(el(side*x, y, .15, .14), skia.ClipOp.kDifference, True) for x, y in H]; meat(c, k); c.clipPath(cur(OUTL[k], True, .9), doAntiAlias=True); [c.drawPath(el(side*x, y, .15, .14), S(.10, INK)) for x, y in H]; c.restore()
def meat(c, k=0, w=.055):          # about one unit wide
    if k % 3 == 0:                 # a round steak with a bone
        P = [(-.50, -.02), (-.40, -.30), (-.08, -.36), (.24, -.32), (.50, -.12), (.46, .16), (.18, .32), (-.16, .30), (-.42, .22)]; q = cur(P, True, .9); c.drawPath(q, F('#FFE9D2')); c.drawPath(q, S(w, INK)); c.drawPath(cur([(x*.80 + .005, y*.76) for x, y in P], True, .9), F('#E2434C', 1, gl((0, -.35), (0, .35), ['#F4666A', '#C92F40'], None))); c.drawPath(el(-.15, -.02, .125, .105), F('#FFF3E2')); c.drawPath(el(-.15, -.02, .125, .105), S(.026, '#8E2230')); c.drawPath(el(-.15, -.02, .055, .045), F('#E8A894')); [line(c, L, .028, '#FFC9BC', .95) for L in ([(.08, -.17), (.20, -.12), (.32, -.13)], [(.04, .10), (.18, .06), (.32, .06)])]
    elif k % 3 == 1:               # a T-bone
        P = [(-.44, -.28), (-.10, -.40), (.26, -.38), (.48, -.18), (.38, .10), (.12, .38), (-.10, .46), (-.24, .30), (-.42, .08)]; q = cur(P, True, .9); c.drawPath(q, F('#FFE9D2')); c.drawPath(q, S(w, INK)); c.drawPath(cur([(x*.80, y*.80) for x, y in P], True, .9), F('#E2434C', 1, gl((0, -.4), (0, .45), ['#F4666A', '#C92F40'], None))); [line(c, L, .125, '#8E2230') for L in ([(-.30, -.19), (0, -.24), (.32, -.20)], [(0, -.24), (-.03, .28)])]; [line(c, L, .085, '#FFF3E2') for L in ([(-.30, -.19), (0, -.24), (.32, -.20)], [(0, -.24), (-.03, .28)])]
    else:                          # a thick chunk with a strip of fat
        shape(c, [(-.44, -.14), (-.10, -.32), (.34, -.26), (.48, -.04), (.40, .24), (.02, .34), (-.38, .24)], '#C92F40', w, .55); c.drawPath(cur([(-.38, -.13), (-.09, -.27), (.31, -.22), (.42, -.05), (.04, .05)], True, .55), F('#F4666A')); line(c, [(-.38, -.04), (.02, .10), (.43, .02)], .070, '#FFE9D2'); line(c, [(-.02, -.18), (.12, -.13), (.24, -.15)], .026, '#FFC9BC')
def whoosh(c, n=3): [c.drawLine(x, -.62 - .10*(i % 2), x, -1.25 - .35*((i*7) % 3)/2, S(.050, '#FFFFFF', .75)) for i, x in enumerate(np.linspace(-.26, .26, n))]
def splat(c, r=1.): [c.drawLine(math.cos(a)*.62*r, math.sin(a)*.30*r - .05, math.cos(a)*.92*r, math.sin(a)*.52*r - .10, S(.055, '#FFFFFF')) for a in np.arange(math.pi*1.05, math.pi*1.98, .42)]
def soap(c, u):                    # the splash out of the pot, u = 0..1
    k = math.sin(min(1, u)*math.pi)**.6 if 0 < u < 1 else 0
    if not k: return
    P = [(-.62, 0)]
    for i in range(9): x = -.56 + i*.14; P += [(x*1.10, -.10 - (.16 + .10*math.sin(i*2.3))*k), (x*1.32 + .03*math.sin(i), -(.62 + .34*math.sin(i*1.9 + .6)*1.0)*k*(.30 + 1.0*min(1, (x/.56)**2)))]
    P += [(.64, -.10*k), (.62, 0), (0, .12)]; shape(c, P, '#FFF8E4', .036, .75, sh=gl((0, -.9), (0, .1), ['#FFFFFF', '#F6E6BE'], None))
    r = random.Random(4)
    for i in range(18): a = r.uniform(math.pi*1.08, math.pi*1.92); a = a if abs(math.cos(a)) > .55 else math.pi*1.5 + math.copysign(1.05, math.cos(a)); d = r.uniform(.85, 1.45)*k; s = r.uniform(.035, .095); x, y = math.cos(a)*d*.95, math.sin(a)*d + .30*u*u; c.drawPath(el(x, y, s, s*1.15), F('#FFFDF4')); c.drawPath(el(x, y, s, s*1.15), S(.026, INK)); c.drawPath(el(x - s*.3, y - s*.35, s*.25, s*.25), F('#FFFFFF'))
def foam(c, x, y, r):
    for dx, dy, k in ((0, 0, 1), (-.7, .25, .7), (.7, .2, .75), (.1, .5, .7)): c.drawPath(el(x + dx*r, y + dy*r, r*k, r*k*.85), S(.045, INK))
    for dx, dy, k in ((0, 0, 1), (-.7, .25, .7), (.7, .2, .75), (.1, .5, .7)): c.drawPath(el(x + dx*r, y + dy*r, r*k, r*k*.85), F('#FFFDF4'))
    c.drawPath(el(x - r*.3, y - r*.35, r*.22, r*.18), F('#D9ECF6'))
def tub(c, k=1., dents=0):         # the washtub, upside down over her head
    c.save(); c.scale(k, k); q = pol([(-.62, -.02), (-.52, -.56), (.52, -.56), (.62, -.02)]); c.drawPath(q, F('#A9B8C8', 1, gl((-.6, 0), (.6, 0), ['#E4EEF6', '#A9B8C8', '#6E7E96'], None))); c.drawPath(q, S(.040, INK)); e = el(0, -.56, .52, .085); c.drawPath(e, F('#C9D6E2')); c.drawPath(e, S(.036, INK)); [line(c, [(-.60 + .10*(1 - v) - .0, -.02 - .54*v), (0, .055 - .54*v), (.60 - .10*(1 - v), -.02 - .54*v)], .022, '#6E7E96') for v in (.22, .62)]; line(c, [(-.66, -.02), (0, .085), (.66, -.02)], .075); line(c, [(-.66, -.02), (0, .085), (.66, -.02)], .038, '#D6E2EC'); c.restore()
# ---------------------------------------------------------------- the animals
def dog(c, t, abre=1., coat='#C8803E'):
    w = math.sin(t*.9)*.12; line(c, [(-.52, -.14), (-.82, -.30), (-.98 - w*.4, -.66 + w)], .150); line(c, [(-.52, -.14), (-.82, -.30), (-.98 - w*.4, -.66 + w)], .092, coat)
    shape(c, [(-.60, .0), (-.68, -.34), (-.50, -.76), (-.20, -1.12), (.10, -1.20), (.28, -.92), (.27, -.50), (.20, .0)], coat, .040); shape(c, [(.05, -1.10), (.26, -.96), (.27, -.52), (.14, -.34), (.02, -.62)], '#FFF4E2', 0)
    for x, s in ((.02, .85), (.20, 1.)): shape(c, [(x - .09, -.62), (x + .09, -.62), (x + .09, -.10), (x + .20, -.02), (x + .19, .05), (x - .10, .05)], shade(coat, 1.1 if s == 1 else .85), .034, .4)
    shape(c, [(-.62, .04), (-.66, -.28), (-.42, -.52), (-.14, -.42), (-.08, -.14), (.06, -.04), (.04, .05)], shade(coat, 1.12), .036); shape(c, [(-.30, -.96), (-.05, -1.12), (.24, -1.04), (.28, -.94), (0, -1.0), (-.26, -.86)], '#2F86E0', .028)
    c.save(); c.translate(.06, -1.38); c.rotate(-46 + 4*math.sin(t*.5)); a = 30*abre
    c.save(); c.rotate(a*.95); shape(c, [(.05, .10), (.40, .12), (.68, .08), (.74, .17), (.58, .26), (.24, .30), (-.06, .26)], shade(coat, .9), .034); shape(c, [(.12, .10), (.44, .11), (.62, .09), (.72, .02 - .05*math.sin(t*.7)), (.66, .16), (.40, .20), (.14, .18)], '#F27A8E', .024); c.restore()
    c.drawPath(cur([(.02, .02), (.55, .0), (.40, .26*abre + .05), (.10, .24)], True, .6), F('#5A1C2A')); c.save(); c.rotate(-a*.30); shape(c, [(-.36, .20), (-.40, -.10), (-.22, -.33), (.06, -.36), (.26, -.22), (.62, -.18), (.76, -.06), (.70, .05), (.30, .06), (.05, .10), (-.10, .28)], coat, .040); shape(c, [(.28, -.20), (.60, -.17), (.73, -.06), (.68, .03), (.34, .04)], '#FFF4E2', 0); [shape(c, [(x, .03), (x + .035, .11), (x + .07, .03)], '#FFFFFF', .016, .3) for x in (.52, .62)]; shape(c, [(.64, -.20), (.78, -.19), (.82, -.09), (.72, -.06)], '#2B2130', .02)
    q = skia.Path(); q.moveTo(.02, -.10); q.cubicTo(.05, -.20, .15, -.20, .18, -.10); c.drawPath(q, S(.046, INK)); shape(c, [(-.24, -.26), (-.08, -.22), (-.12, .06), (-.24, .34), (-.42, .30), (-.42, .02)], shade(coat, .62), .036); c.restore(); c.restore()
def sheep(c, t=0):
    [c.drawLine(x, -.40, x, -.02, S(.085, INK)) for x in (-.30, -.14, .18, .32)]; P = [(-.40, -.55), (-.30, -.75), (-.08, -.84), (.16, -.82), (.34, -.70), (.38, -.50), (.20, -.38), (-.05, -.35), (-.28, -.40)]; [c.drawPath(el(x, y, .17, .15), S(.060, INK)) for x, y in P]; [c.drawPath(el(x, y, .17, .15), F('#FFFDF6')) for x, y in P]; c.drawPath(el(0, -.58, .36, .22), F('#FFFDF6')); [line(c, [(x, y), (x + .05, y + .05), (x + .10, y)], .018, '#CFC4B4') for x, y in ((-.22, -.62), (.02, -.70), (-.05, -.50), (.16, -.56))]
    shape(c, [(.38, -.90), (.54, -.92), (.70, -.76), (.72, -.62), (.60, -.58), (.44, -.68)], '#4A3E46', .028); shape(c, [(.40, -.86), (.28, -.88), (.26, -.78), (.38, -.78)], '#4A3E46', .024); c.drawPath(el(.55, -.80, .055, .06), F('#FFFFFF')); c.drawPath(el(.57, -.80, .022, .028), F(INK)); [c.drawPath(el(x, y, .09, .07), F('#FFFDF6')) for x, y in ((.38, -.93), (.47, -.96))]
def deer(c, t=0):
    A = '#C8803E'
    for s in (0, .12): line(c, [(.36 + s, -1.16), (.30 + s*1.6, -1.40), (.38 + s*2.2, -1.58)], .062); line(c, [(.32 + s*1.4, -1.36), (.20 + s*2.8, -1.50)], .055); line(c, [(.36 + s, -1.16), (.30 + s*1.6, -1.40), (.38 + s*2.2, -1.58)], .030, '#F0DDB8'); line(c, [(.32 + s*1.4, -1.36), (.20 + s*2.8, -1.50)], .026, '#F0DDB8')
    [(c.drawLine(x, -.45, x + .01, -.03, S(.095, INK)), c.drawLine(x, -.45, x + .01, -.06, S(.050, shade(A, .85)))) for x in (-.34, -.22, .12, .22)]; shape(c, [(-.46, -.62), (-.30, -.80), (.05, -.76), (.20, -.92), (.28, -1.14), (.44, -1.18), (.66, -1.02), (.68, -.93), (.46, -.92), (.38, -.70), (.28, -.44), (0, -.38), (-.36, -.40)], A, .034); shape(c, [(-.46, -.66), (-.60, -.76), (-.52, -.56)], '#FFF4E2', .024); shape(c, [(.28, -1.08), (.10, -1.18), (.14, -1.02), (.27, -1.0)], A, .024); c.drawPath(el(.45, -1.06, .045, .052), F('#FFFFFF')); c.drawPath(el(.46, -1.06, .022, .028), F(INK)); c.drawPath(el(.67, -.98, .034, .030), F(INK)); [c.drawPath(el(x, y, .030, .026), F('#FFE9C8')) for x, y in ((-.28, -.68), (-.14, -.64), (0, -.67), (-.20, -.54), (.10, -.58))]
def vulture(c, t, face='full', flap=None, body='#4A3A48', belly=1.):
    f = math.sin(t*.22) if flap is None else flap; il = face != 'full'; H = '#E8707A' if not il else '#A9C46A'
    for s in (-1, 1):              # wings, with fingers at the tip
        y = -.36*f; W = [(s*.34, -.42), (s*.90, -.78 + y*.5), (s*1.48, -.84 + y), (s*2.02, -.78 + y*1.25), (s*2.12, -.60 + y*1.2), (s*1.90, -.62 + y*1.1), (s*1.98, -.38 + y*1.1), (s*1.74, -.46 + y), (s*1.76, -.20 + y), (s*1.52, -.32 + y*.9), (s*1.46, -.06 + y*.8), (s*1.22, -.20 + y*.6), (s*1.04, .06 + y*.5), (s*.82, -.04 + y*.3), (s*.52, .18)]; shape(c, W, body, .046, .62); line(c, [(s*.52, -.36), (s*.96, -.56 + y*.5), (s*1.46, -.62 + y), (s*1.86, -.60 + y*1.2)], .046, shade(body, 1.35)); [line(c, [(s*a, -.42 + y*b), (s*(a + .06), -.16 + y*b)], .024, shade(body, .55)) for a, b in ((.72, .3), (.98, .55), (1.22, .75), (1.46, .95))]
    shape(c, [(-.22, .50), (-.36, .98), (-.14, .90), (0, 1.02), (.14, .90), (.36, .98), (.22, .50)], shade(body, .8), .040, .4); [(c.drawLine(s*.24, .62, s*.27, .86, S(.105, INK)), c.drawLine(s*.24, .62, s*.27, .86, S(.056, '#E8C8A0')), [(c.drawLine(s*.27, .86, s*.27 + d, .97, S(.090, INK)), c.drawLine(s*.27, .86, s*.27 + d, .97, S(.044, '#E8C8A0'))) for d in (-.09, .0, .09)]) for s in (-1, 1)]
    b = .60*belly; q = cur([(-.34, -.46), (-b, .02), (-b*.98, .44), (-.30, .74), (.30, .74), (b*.98, .44), (b, .02), (.34, -.46)], True, .5); c.drawPath(q, F(body, 1, gl((-.6, -.3), (.6, .5), [shade(body, 1.5), body, shade(body, .7)], None))); c.drawPath(q, S(.046, INK)); c.drawPath(cur([(-.24, -.10), (-b*.72, .16), (-b*.66, .46), (0, .66), (b*.66, .46), (b*.72, .16), (.24, -.10)], True, .5), F('#7E6A7A')); [line(c, [(x - .09, y), (x, y + .07), (x + .09, y)], .024, '#4A3A48') for x, y in ((-.18, .12), (.08, .08), (.28, .18), (-.02, .28), (-.26, .34), (.20, .40), (-.04, .50))]
    dy = -.03*math.sin(t*.22 + 1); c.save(); c.translate(0, dy); shape(c, [(-.18, -.42), (-.15, -.86), (.15, -.86), (.18, -.42)], shade(H, .85), .040, .4)
    P = [(math.cos(a)*(.44 if i % 2 else .34), -.42 + math.sin(a)*(.21 if i % 2 else .14)) for i, a in enumerate(np.linspace(0, 2*math.pi, 23)[:-1])]; shape(c, P, '#FBF1E4', .036, .7)
    ch = .10 if face == 'ill' else 0; shape(c, [(-.33, -.98), (-.36 - ch*.3, -1.18), (-.24, -1.42), (0, -1.50), (.24, -1.42), (.36 + ch*.3, -1.18), (.33 + ch, -.96), (.22 + ch*.6, -.78), (0, -.74), (-.22 - ch*.6, -.78), (-.33 - ch, -.96)], H, .044, .5, sh=gl((-.3, -1.4), (.3, -.8), [shade(H, 1.5), H, shade(H, .82)], None)); [line(c, L, .026, INK) for L in ([(-.06, -1.49), (-.10, -1.62), (-.02, -1.66)], [(.05, -1.49), (.08, -1.60), (.16, -1.61)])]; [line(c, [(-.12, y), (0, y - .02), (.12, y)], .018, shade(H, .6)) for y in (-1.38, -1.33)]
    for s in (-1, 1):
        x, y = s*.145, -1.14; c.drawPath(el(x, y, .118, .118), F('#FFFFFF')); c.drawPath(el(x, y, .118, .118), S(.030, INK)); g = (.0, .05) if face == 'full' else (.02, -.05) if face == 'ill' else (0, -.02); r = .036 if face != 'full' else .050; c.drawPath(el(x + g[0], y + g[1], r, r), F(INK))
        if face == 'full': c.save(); c.clipPath(el(x, y, .118, .118)); c.drawPath(ret(x - .2, y - .2, x + .2, y - .005), F(shade(H, .9))); c.restore(); c.drawLine(x - .115, y - .005, x + .115, y - .005, S(.030, INK)); c.drawPath(el(x, y, .118, .118), S(.030, INK))
        else: line(c, [(x - .12*1, y - .19 - s*.045), (x + .12*1, y - .19 + s*.045)], .040)
    if face == 'blurp': c.drawPath(cur([(-.16, -.97), (.16, -.97), (.20, -.72), (0, -.58), (-.20, -.72)], True, .8), F('#5A1C2A')); c.drawPath(cur([(-.16, -.97), (.16, -.97), (.20, -.72), (0, -.58), (-.20, -.72)], True, .8), S(.036, INK)); shape(c, [(-.13, -.64), (.13, -.64), (.05, -.50), (-.05, -.50)], '#E8B85A', .030); shape(c, [(-.15, -.99), (0, -1.06), (.15, -.99), (.08, -.86), (.02, -.80), (-.08, -.86)], '#F6CE72', .034)
    else: shape(c, [(-.13, -1.01), (0, -1.07), (.13, -1.01), (.10, -.86), (.02, -.72), (-.02, -.74), (-.10, -.86)], '#F6CE72', .034); c.drawLine(-.05, -.97, -.03, -.94, S(.022, INK)); c.drawLine(.05, -.97, .03, -.94, S(.022, INK))
    if face == 'full': [line(c, [(s*.13, -.90), (s*.20, -.92), (s*.23, -.97)], .026) for s in (-1, 1)]
    if face == 'ill': [gota(c, x, y, 1.3, 1) for x, y in ((.44, -1.30), (-.46, -1.18))]
    c.restore()
def bubble(c, fn, w=1.0, h=.8, tail=1):       # a thought bubble with a picture in it
    P = [(math.cos(a)*w*.86, math.sin(a)*h*.80) for a in np.linspace(0, 2*math.pi, 12)[:-1]]
    for s, cor in ((.05, INK), (0, '#FFFFFF')): [c.drawPath(el(x, y, w*.30 + s, h*.32 + s), F(cor)) for x, y in P]; c.drawPath(el(0, 0, w*.95, h*.90), F(cor)) if not s else None; [c.drawPath(el(tail*x, y, r + s, r*.9 + s), F(cor)) for x, y, r in ((w*.40, h*1.32, .13), (w*.52, h*1.66, .08))]
    fn(c)
