"""The people in THE CHANGE, on top of the engine's own characters: hair, gele, fila, native wear, and the naira note."""
from ajuda import *
import bonecos as B, elenco
from bonecos import EL, D, terno, simples, vestido, HAT, YH
INK = '#2B2130'
def shape(c, pts, cor, w=.030, t=.8, fecha=True): q = cur(pts, fecha, t); c.drawPath(q, F(cor)); c.drawPath(q, S(w)); return q
def shade(cor, k): v = [int(cor[i:i + 2], 16) for i in (1, 3, 5)]; v = [min(255, x*k) if k <= 1 else 255 - (255 - x)/k for x in v]; return '#%02X%02X%02X' % tuple(int(x) for x in v)
def grad(cor): return (shade(cor, 1.7), cor, shade(cor, .80), shade(cor, .52))
def gele(cor, big=1.):            # tied headwrap, pleats fanning from one side
    a, d = shade(cor, 1.6), shade(cor, .62)
    def f(c, p):
        k = big; c.save(); c.rotate(-7)
        shape(c, [(-.46*k, .02), (-.70*k, -.26), (-.60*k, -.62*k), (-.18*k, -.78*k), (.34*k, -.72*k), (.70*k, -.46*k), (.62*k, -.12), (.44, .04)], cor)
        for i, (x, y) in enumerate(((-.62, -.40), (-.44, -.62), (-.18, -.72), (.12, -.72), (.40, -.62), (.60, -.42))): c.drawPath(cur([(.26, -.06), (x*.5*k + .10, y*.62*k), (x*k, y*k)]), S(.018, d, .85)); c.drawPath(cur([(.23, -.08), (x*.5*k + .07, y*.62*k - .03), (x*k - .02, y*k + .02)]), S(.012, a, .8))
        shape(c, [(-.49, .08), (-.46, -.12), (0, -.21), (.46, -.12), (.49, .08), (.26, -.03), (0, -.06), (-.26, -.03)], shade(cor, .88), .026); shape(c, [(.20, -.16), (.42, -.24), (.50, -.08), (.34, .02), (.20, -.04)], a, .024); c.restore()
    return f
def scarf(cor):                    # market woman's plain headtie with a knot in front
    d = shade(cor, .65)
    def f(c, p):
        shape(c, [(-.49, .08), (-.52, -.16), (-.36, -.36), (0, -.43), (.36, -.36), (.52, -.16), (.49, .08), (.24, -.04), (0, -.07), (-.24, -.04)], cor); [c.drawPath(cur([(x, -.05), (x*.8, -.22), (x*.5, -.38)]), S(.014, d, .8)) for x in (-.36, -.18, .02, .20, .37)]
        shape(c, [(.02, -.14), (.16, -.30), (.24, -.16)], shade(cor, 1.5), .022); shape(c, [(.02, -.14), (-.13, -.28), (-.19, -.13)], shade(cor, 1.5), .022); shape(c, [(-.05, -.18), (.08, -.19), (.09, -.08), (-.04, -.07)], cor, .022)
    return f
def fila(cor):                     # soft Yoruba cap, flopped to one side
    d = shade(cor, .6)
    def f(c, p):
        shape(c, [(-.42, .02), (-.44, -.20), (-.30, -.40), (.06, -.46), (.44, -.42), (.62, -.24), (.56, -.10), (.43, .02), (.2, -.03), (0, -.045), (-.2, -.03)], cor); c.drawPath(cur([(-.30, -.38), (.10, -.30), (.42, -.24), (.56, -.12)]), S(.018, d)); [c.drawPath(el(x, y, .026, .026), F(shade(cor, 1.8))) for x, y in ((-.28, -.13), (-.10, -.17), (.09, -.18), (.28, -.14), (-.16, -.30), (.12, -.38), (.34, -.33))]
    return f
def kufi(cor):
    def f(c, p):
        q = shape(c, [(-.41, .03), (-.41, -.14), (-.35, -.26), (0, -.30), (.35, -.26), (.41, -.14), (.41, .03), (.2, -.015), (0, -.03), (-.2, -.015)], cor); [c.drawPath(pol([(x, -.03), (x + .05, -.10), (x + .10, -.03), (x + .05, .035)]), S(.012, '#3E8F6A')) for x in np.arange(-.36, .30, .115)]; c.drawPath(cur([(-.39, -.15), (0, -.20), (.39, -.15)]), S(.014, '#3E8F6A'))
    return f
def puffs(c, p):                   # two afro puffs
    lowcut(c, p); c.drawLine(0, -.31, 0, -.10, S(.02, '#F4EEF2'))
    for s in (-1, 1): shape(c, [(s*.40 + .20*math.cos(a)*(1 + .07*(i % 2)), -.20 + .19*math.sin(a)*(1 + .07*(i % 2))) for i, a in enumerate(np.linspace(0, 6.283, 17)[:-1])], '#2A2329'); c.drawPath(cur([(s*.27, -.06), (s*.22, -.12), (s*.25, -.18)]), S(.05, '#FF5C8A'))
def lowcut(c, p): shape(c, [(-.47, .10), (-.47, -.10), (-.33, -.25), (0, -.31), (.33, -.25), (.47, -.10), (.47, .10), (.40, .02), (.34, -.06), (0, -.10), (-.34, -.06), (-.40, .02)], '#2A2329', .024); 
def greycut(c, p): shape(c, [(-.47, .10), (-.47, -.10), (-.33, -.25), (0, -.31), (.33, -.25), (.47, -.10), (.47, .10), (.40, .02), (.34, -.06), (0, -.10), (-.34, -.06), (-.40, .02)], '#CFCBD4', .024)
for n, f, y in (('gele1', gele('#F0527A', 1.12), -.26), ('gele2', gele('#7A4FD0', 1.), -.26), ('gele3', gele('#1FA38C', 1.), -.26), ('gele4', gele('#F29A1F', .95), -.26), ('scarf', scarf('#E8622A'), -.24), ('scarf2', scarf('#8A5AC8'), -.24), ('fila1', fila('#F0527A'), -.27), ('fila2', fila('#2F62C4'), -.27), ('fila3', fila('#1FA38C'), -.27), ('kufi', kufi('#FBF7EE'), -.29), ('puffs', puffs, -.26), ('lowcut', lowcut, -.24), ('greycut', greycut, -.24)): HAT[n] = f; YH[n] = y
def native(cor, bord='#FFE08A'):   # kaftan with embroidery at the neck
    def f(c, w, h, t, costas):
        a, b = w; g = grad(cor); c.drawPath(ret(-b*1.2, -.35, b*1.2, h*1.3), F(cor, 1, gl((-b, 0), (b, 0), list(g), [0, .25, .62, 1]))); [c.drawPath(cur([(x*.7, .45*h), (x*.9, .75*h), (x, 1.05*h)]), S(.013, g[3], .6)) for x in (-.3, -.14, .16, .32)]
        if costas: return
        x = t*.6; q = pol([(x - .10, -.05), (x + .10, -.05), (x + .055, .40*h), (x - .055, .40*h)]); c.drawPath(q, S(.030, bord)); c.drawLine(x, -.02, x, .36*h, S(.012, g[3])); [c.drawPath(el(x + s*.13, .14*h, .035, .05), S(.014, bord)) for s in (-1, 1)]
    return f
def ankara(cor, c2, c3):           # printed gown
    def f(c, w, h, t, costas):
        a, b = w; g = grad(cor); c.drawPath(ret(-b*1.2, -.35, b*1.2, h*1.3), F(cor, 1, gl((-b, 0), (b, 0), list(g), [0, .25, .62, 1])))
        for i, y in enumerate(np.arange(.02, 1.15, .155)):
            for x in np.arange(-.52, .56, .19): X = x + .095*(i % 2); c.drawPath(el(X, y*h, .055, .055), F(c2)); c.drawPath(el(X, y*h, .026, .026), F(c3))
        c.drawPath(ret(-b*1.2, .30*h, b*1.2, .355*h), F(g[3]))
    return f
def tee(cor): return lambda *a: simples(*a, cor=grad(cor), bolso=False, botoes=None)
def shirt(cor): return lambda *a: simples(*a, cor=grad(cor))
bk = dict(cab='#2A2329', cab2='#17131A', cabk=.34, cabr=.012, caby=.7)
EL['dad'] = D(EL['trab1'], chapeu='lowcut', roupa=shirt('#2F86E0'), **bk); EL['mum'] = D(EL['moderna'], chapeu='puffs', roupa=ankara('#E23B6E', '#FFD23E', '#2A6FD0'), **bk)
EL['cond'] = D(EL['marrom'], roupa=tee('#D8303E'), **bk); EL['driver'] = D(EL['trab2'], chapeu='lowcut', roupa=tee('#F2EBDD'), bigode=EL['vinc'].bigode, **bk)
EL['mama'] = D(EL['moderna'], chapeu='scarf', roupa=ankara('#6E46B8', '#F29A1F', '#FFF1D0'), w=(.30, .46), **bk); EL['mallam'] = D(EL['trab1'], chapeu='kufi', roupa=native('#F4F1E8', '#3E8F6A'), w=(.27, .38), h=1.12, **bk)
EL['groom'] = D(EL['trab1'], chapeu='fila1', roupa=native('#F6EBD6', '#E0A83A'), w=(.30, .46), h=1.16, **bk); EL['bride'] = D(EL['moderna'], chapeu='gele1', roupa=ankara('#F3C9A8', '#F0527A', '#E0A83A'), w=(.23, .40), h=1.15, **bk)
EL['g1'] = D(EL['groom'], chapeu='fila2', roupa=native('#2F62C4')); EL['g2'] = D(EL['bride'], chapeu='gele2', roupa=ankara('#7A4FD0', '#FFD23E', '#FFFFFF')); EL['g3'] = D(EL['groom'], chapeu='fila3', roupa=native('#1FA38C')); EL['g4'] = D(EL['bride'], chapeu='gele3', roupa=ankara('#1FA38C', '#FFE08A', '#0E5A4C')); EL['g5'] = D(EL['bride'], chapeu='gele4', roupa=ankara('#F29A1F', '#7A2E1A', '#FFF1D0'))
EL['p1'] = D(EL['trab1'], chapeu='lowcut', roupa=tee('#4CB86A'), **bk); EL['p2'] = D(EL['moderna'], chapeu='scarf2', roupa=ankara('#1FA38C', '#FFE08A', '#0E5A4C'), **bk); EL['blue'] = D(EL['trab1'], chapeu='lowcut', roupa=shirt('#F4F1E8'), **bk)
EL['olddad'] = D(EL['dad'], chapeu='greycut', roupa=native('#2F62C4'), cab='#CFCBD4', cab2='#9A949E', w=(.28, .40)); EL['oldmum'] = D(EL['mum'], chapeu='scarf2', roupa=ankara('#E23B6E', '#FFD23E', '#2A6FD0'), w=(.28, .42), cab='#CFCBD4', cab2='#9A949E')
def naira(c, x, y, t, cor):        # the sign, drawn: N with two bars
    w = letra(c, 'N', x, y, t, cor, esp=0); [c.drawLine(x - w*.62, y + k*t, x + w*.62, y + k*t, S(t*.075, cor)) for k in (-.075, .075)]; return w
def note(c, w=2.1, h=1.):          # our own note, w by h, centred
    q = ret(-w/2, -h/2, w/2, h/2, .05); c.drawPath(q, F('#8FC9B4', 1, gl((-w/2, 0), (w/2, 0), ['#D9C39A', '#A9D3BE', '#7DBBA8', '#D3A98E'], [0, .3, .7, 1]))); c.drawPath(q, S(.055, INK)); c.drawPath(ret(-w/2 + .09, -h/2 + .09, w/2 - .09, h/2 - .09, .03), S(.022, '#3F6E62')); c.drawPath(el(-w*.325, 0, h*.24, h*.30), F('#EAF3E8')); c.drawPath(el(-w*.325, 0, h*.24, h*.30), S(.026, '#3F6E62'))
    c.drawPath(el(-w*.325, -.04, h*.10, h*.115), F('#3F6E62')); c.drawPath(cur([(-w*.325 - .15, .21), (-w*.325 - .09, .10), (-w*.325, .08), (-w*.325 + .09, .10), (-w*.325 + .15, .21)], True, .6), F('#3F6E62')); naira(c, -w*.085, 0, h*.31, '#24493F'); c.save(); c.scale(.01, .01); letra(c, '1,000', w*24, 0, h*30, '#24493F', esp=0); c.restore()
