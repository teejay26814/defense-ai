import json, os, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); NQ = 1122
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca']
except Exception: BOCA = [.5]*NQ
SOL = (.60, .52, -.60); TONS = dict(csombra='#4A3A8E', esc='#6A5AB0', luz='#FFE6B8', ar=('#C9B4F0', 26, 260, .50), florada=.22, vinheta=.16)
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g); cl = lambda v: max(0., min(1., v)); sm = lambda v: cl(v)**2*(3 - 2*cl(v)); lin = lambda q, a, b, x, y: x + (y - x)*cl((q - a)/(b - a))
HIT = 330; KNOCK = 348; LAND = 402
GO = 620       # the danfo leaves the bus stop
def rattle(q, k=1.): return .012*k*math.sin(q*1.9) + .008*k*math.sin(q*3.1 + 1)
# where the danfo and the car are: (x, y, z, pitch, roll)
def bus(c, q):
    if c == 'A': y = 34*(1 - cl((q + 6)/92))**1.7 - .012*max(0, q - 40); return (-.62, y, rattle(q), .004*math.sin(q*1.3), .005*math.sin(q*1.7))
    if c == 'C': y = -3.34 - (q - HIT)*.17; t = q - HIT; d = -.17*math.exp(-((t - 1.5)/3.)**2) + (.16*math.sin((t - 3)*.55)*math.exp(-(t - 3)*.14) if t > 3 else 0); return (-.62, y, d + rattle(q), .05*math.exp(-((t - 1)/3.5)**2) - (.07*math.exp(-((t - 8)/4.)**2)), .035*math.exp(-((t - 1)/3.)**2))
    if c in 'BG': t = q - KNOCK; return (0, 0, 0, 0, 0)
    if c == 'H': return (-.62, 3.5 - (q - 381)*.16, rattle(q, 2) + .05*abs(math.sin(q*.5)), .012*math.sin(q*.9), .015*math.sin(q*.7))
    if c == 'I': t = max(0, q - GO); return (-.62, -.022*t*t, rattle(q, .5), -.02*sm(t/8) if t else 0, 0)
    return (0, 0, 0, 0, 0)
def car(c, q):
    if c == 'A': return (3.22, bus(c, q)[1]*.94 + 1.75, rattle(q + 9, .4), 0, 0)
    if c == 'C': return (3.22, bus(c, q)[1] + 9, 0, 0, 0)
    if c == 'H': t = q - LAND; return (3.0, 2.6 - (min(q, LAND + 14) - 381)*.10, -.07*math.exp(-t*.2)*math.cos(t*.6) if t > 0 else rattle(q, .4), .03*math.exp(-t*.2)*math.cos(t*.5) if t > 0 else 0, 0)
    return (0, 0, 0, 0, 0)
def mat4(x, y, z, px=0, ry=0, piv=(0, 0, 0)):
    a, b = math.cos(px), math.sin(px); c, s = math.cos(ry), math.sin(ry); R = np.array([[1, 0, 0], [0, a, -b], [0, b, a]])@np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]); M = np.eye(4); M[:3, :3] = R; p = np.array(piv, float); M[:3, 3] = np.array([x, y, z]) + p - R@p; return M
def moves(c, q):
    b, k = mat4(*bus(c, q)), mat4(*car(c, q)); o = dict(danfo=b, car=k, mat=b)
    if c == 'H':        # the mattress leaves the roof, turns over and lands on the car
        p = np.array([.02, .75, 2.46]); t = cl((q - 384)/(LAND - 384)); a = np.array(bus(c, 384)[:3]) + p; e = np.array(car(c, max(q, LAND))[:3]) + [0, -.35, 1.62]; w = a + (e - a)*t + [0, 0, 1.9*4*t*(1 - t)]; w = e if t >= 1 else w; r = -6.0*sm(t)*0 + math.pi*2*t; sag = .16 if t >= 1 else 0
        if q < 384: o['mat'] = b
        else: o['mat'] = mat4(*(w - p), r + (.22 if t >= 1 else 0), .5*math.sin(t*3.14), p)
    if c in 'BG': w = np.eye(4); w[0, 3] = .62; w[1, 3] = -30 + (q - 177)*.33; o['set'] = w; t = q - KNOCK; o['danfo'] = mat4(0, 0, rattle(q) + (.10*math.sin(t*.6)*math.exp(-t*.13) if t > 0 else 0), 0, .03*math.sin(t*.5)*math.exp(-t*.12) if t > 0 else 0); o['mat'] = o['danfo']
    f = np.eye(4); an = q*.42; f[:2, :2] = [[math.cos(an), -math.sin(an)], [math.sin(an), math.cos(an)]]; f[:3, 3] = np.array([0, .3, 0]) - f[:3, :3]@np.array([0, .3, 0]); o['fan'] = f; return o
def wheel(c, tag, q): return ((bus if tag == 'danfo' else car)(c, q)[1])
D_ = dict(sky='lagos_sky', rot=74, sun=4.4, suncor='#FFE2B0', up='#8C94FF', dn='#C98A6A', amb=.72, fill=.42, alvo=(1, 8, 0), b=24, pts=[])
N_ = dict(D_, sky='ceu4_noite', rot=30, sun=.75, suncor='#8FA4FF', up='#5A64D8', dn='#5A4A8A', amb=.36, fill=.22, alvo=(0, 3, 0), b=9, pts=[((0, 1.05, 1.35), '#FF8A3A', 5.5), ((0, 1.35, 2.45), '#FFD08A', 9.), ((-1.7, .6, 2.35), '#FFD08A', 4.), ((1.7, .6, 2.35), '#FFD08A', 4.)])
CLIPES = dict(
    A=dict(q=(0, 176), fo=[(0, 9.), (70, 5.9), (176, 5.0)], ab=5., cam=[E(0, (-2.9, -7.4, .95), (.9, 2.5, 1.7), 1120), E(80, (-2.75, -6.45, 1.02), (.45, 0, 1.55), 1230), E(176, (-2.75, -5.9, 1.25), (-.60, -.3, 1.62), 1420)]),
    B=dict(q=(177, 299), fo=[(177, 1.9), (299, 1.8)], ab=6., luz=dict(alvo=(0, 0, 1), b=7, amb=1.1, fill=.85, pts=[((0, -1.7, 1.15), '#FFE8C0', .9)]), ar=None, cam=[E(177, (.03, -2.0, 1.46), (0, .5, 1.36), 1330), E(299, (0, -1.72, 1.50), (0, .5, 1.42), 1400)]),
    C=dict(q=(300, 344), fo=[(300, 6.), (330, 4.6), (344, 4.)], ab=7., luz=dict(alvo=(0, -2, 0), b=14), cam=[E(300, (-2.95, -10.2, .50), (-1.0, -4.6, 1.02), 1330), E(344, (-2.9, -9.9, .52), (-1.0, -5.0, .98), 1380)], treme=[(HIT, .035, 7)]),
    G=dict(q=(345, 380), fo=[(345, 1.8), (380, 1.7)], ab=6., luz=dict(alvo=(0, 0, 1), b=7, amb=1.1, fill=.85, pts=[((0, -1.7, 1.15), '#FFE8C0', .9)]), ar=None, cam=[E(345, (0, -1.72, 1.50), (0, .5, 1.44), 1360), E(380, (0, -1.55, 1.52), (0, .5, 1.48), 1420)], treme=[(KNOCK, .03, 6)]),
    H=dict(q=(381, 434), fo=[(381, 8.), (434, 7.)], ab=5., cam=[E(381, (1.7, -6.6, 1.35), (1.45, 2.5, 2.25), 1200), E(404, (1.9, -6.2, 1.35), (2.55, 1.5, 1.7), 1420), E(434, (2.0, -5.6, 1.40), (2.95, 0, 1.45), 1560)], treme=[(LAND, .02, 6)]),
    I=dict(q=(435, 647), fo=[(435, 4.2), (647, 4.2)], ab=6., luz=dict(alvo=(-1, 2, 0), b=14), cam=[E(435, (-5.9, -3.5, 1.30), (-2.25, .1, 1.16), 1420), E(540, (-5.6, -3.2, 1.32), (-2.25, .05, 1.16), 1500), E(647, (-5.7, -3.4, 1.35), (-2.45, .1, 1.10), 1420)]),
    K=dict(q=(648, 719), fo=[(648, 4.4), (719, 3.9)], ab=7., luz=dict(alvo=(-3, 3, 0), b=14), cam=[E(648, (-3.7, -3.5, 1.15), (-3.95, 1.0, 1.06), 1560), E(719, (-3.85, -3.0, 1.15), (-3.95, 1.0, 1.05), 1620)]),
    L=dict(q=(720, 779), fo=[(720, 5.2), (779, 5.0)], ab=6., luz=dict(alvo=(0, 2, 0), b=10, sky='ceu4_por', rot=40, suncor='#FFB070', up='#B08CF0', dn='#D88A5A', sun=4.0), cam=[E(720, (.45, -4.4, 1.40), (0, 1.3, 1.28), 1400), E(779, (.25, -4.0, 1.42), (0, 1.3, 1.30), 1450)]),
    R=dict(q=(780, 845), fo=[(780, 5.2), (845, 4.8)], ab=7., luz=N_, sol=(.35, .75, -.55), tons=dict(csombra='#241C58', esc='#4A3E9A', luz='#FFC680', ar=('#3A3A7E', 14, 120, .45), ganho=(1., 1., 1.)), cam=[E(780, (-.5, -4.3, 1.30), (0, 1.3, 1.36), 1360), E(845, (-.2, -3.8, 1.32), (0, 1.3, 1.34), 1420)]),
    T=dict(q=(846, 971), fo=[(846, 5.), (906, 4.6), (930, 2.3), (971, 2.2)], ab=7., luz=dict(alvo=(0, 1, 0), b=12, amb=1.15, fill=.9, pts=[((0, -.4, 3.0), '#FFE2B8', 9.)]), cam=[E(846, (-.7, -4.6, 1.45), (0, 1.2, 1.50), 1230), E(908, (-.1, -3.9, 1.40), (0, 1.2, 1.32), 1330), E(938, (1.1, -3.9, 1.30), (1.95, -1.4, 1.06), 1230), E(971, (1.2, -3.7, 1.28), (1.95, -1.4, 1.08), 1270)]),
    X=dict(q=(972, 1121), fo=[(972, 6.2), (1050, 5.7), (1121, 4.6)], ab=5., luz=dict(alvo=(0, 1, 1), b=6, amb=1.0, fill=.75, sun=3.4, pts=[((0, 1.75, 2.75), '#FFE2A8', 2.2)]), ar=None, sol=(.42, .80, -.52), cam=[E(972, (-.45, -4.5, 1.35), (0, 2.2, 1.40), 1420), E(1050, (-.1, -4.0, 1.45), (0, 2.2, 1.55), 1540), E(1121, (0, -2.5, 1.95), (0, 2.45, 1.98), 1700)]))
for c in ('B', 'G', 'X'): CLIPES[c]['tons'] = dict(ar=None)
EMENDAS = []
