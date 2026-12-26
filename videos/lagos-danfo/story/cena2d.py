from ajuda import *
from ator25 import Ator2 as Ator, parede
import plano, pecas_lagos as PL
from bonecos import EL, D, terno
import elenco
EL['conductor'] = D(EL['marrom'], roupa=lambda *a: terno(*a, cor=('#F2606A', '#D8303E', '#B02232', '#6A1220')))
EL['semchapeu'] = D(EL['ruiva'], chapeu=None, cab='#2F2A33', cab2='#17141A')
D0, C0 = np.array(PL.D_AT), np.array(PL.C_AT)
@uma
def _A():
    sit = lambda n, P, U, f, **k: Ator(n, [(0, tuple(P))], {0: dict(dict(E=(-.42, .55), D=(.42, .55)), **k)}, [(0, f)], 0, 60, U=U, sem=len(n), pisca=False, sombra=0, pes='livre')
    d = sit('vinct', D0 + [.42, -1.30, .40], .54, 'furia', E=(-.30, .50), D=(.30, .50), r=-14)
    p = [sit('semchapeu', D0 + [-.36, -1.15, .44], .50, 'medo', r=-10)]
    co = Ator('conductor', [(0, tuple(D0 + [-1.10, -.55, .46]))], {0: dict(E=(-.95, -.35), D=(.42, -.62), r=-12, inc=-13)}, [(0, 'grita')], 0, 60, U=.60, sem=5, pisca=False, sombra=0)
    c = sit('semchapeu', C0 + [.40, -.12, -.12], .52, 'susto', E=(-.24, .45), D=(.24, .45), r=-10)
    return d, p, co, c
def A(Q, q):
    d, p, co, c = _A(); pinta(Q, q, [d, *p, co, c])
    parede(Q, q, D0 + np.array([0, -2.17, 1.17]), .5, lambda c: (c.save(), c.scale(.01, .01), letra(c, 'NO SHAKING', 0, 0, 23, '#231F2B', esp=0), c.restore()), (-1.9, 1.9, -.5, .5), frente=.6)
    Q.pinta(lambda c: letra(c, 'OSHODI!', 540, 1376, 118, '#FFFFFF', '#17131F', .20))
