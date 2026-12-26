NQ = 60; BOCA = [.6]*NQ
SOL = (.60, .52, -.60)
TONS = dict(csombra='#4A3A8E', esc='#6A5AB0', luz='#FFE6B8', ar=('#C9B4F0', 26, 260, .50), florada=.22, vinheta=.16)
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(A=dict(q=(0, 59), fo=[(0, 5.6), (59, 5.6)], ab=5., ceu=74, cam=[E(0, (-2.75, -6.55, 1.02), (.66, 0, 1.72), 1080, 'lin'), E(59, (-2.65, -6.25, 1.02), (.66, 0, 1.72), 1100, 'lin')]))
EMENDAS = []
