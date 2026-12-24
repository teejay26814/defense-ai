"""Music and sounds after "Where are you?" (uses the tools in sound.py)."""
def more(G):
    np, SR, R, add, addp, pad, bell, noise_, env, lp, bp, fx, mus = (G[k] for k in ('np', 'SR', 'R', 'add', 'addp', 'pad', 'bell', 'noise_', 'env', 'lp', 'bp', 'fx', 'mus'))
    tt = lambda d: np.arange(int(d*SR))/SR
    def boom(d=1.6, f=48, k=3.2): t = tt(d); return np.sin(2*np.pi*(f*t + 10*(1 - np.exp(-t*18))))*np.exp(-t*k)
    def rumble(d, a=.4, r=.4, lo=160): x = lp(R.standard_normal(int(d*SR)), lo); return x/np.abs(x).max()*env(len(x), a, r)
    def clank():
        t = tt(1.3); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k)*g for f, k, g in ((1240, 9, .5), (2130, 12, .35), (3370, 16, .25), (5210, 24, .15), (310, 20, .7))) + .5*noise_(1.3, 800, 7000)*np.exp(-t*60) + .9*np.sin(2*np.pi*84*t)*np.exp(-t*20)
    def notes(L, g, d=2.6):
        for k, (t, m) in enumerate(L): add(mus, bell(m, d), t, g, .35*(-1)**k)
    # the garden dies
    add(fx, boom(2.4, 40, 1.9), 16.85, .75); addp(pad([38, 45, 50, 53, 56], 3.9, .5, 1.0, 700), 16.8, .42); add(fx, noise_(3.4, 300, 2400)*env(int(3.4*SR), .8, 1.4), 16.9, .09)
    for k in range(50): add(fx, noise_(.06, 1500, 8000)*env(int(.06*SR), .005, .04), 17.2 + R.random()*2.8, .14*R.random(), R.uniform(-.8, .8))
    # still hiding
    addp(pad([38, 45, 53], 3.0, .6, .9, 480), 20.1, .34); notes([(20.4, 69), (21.0, 65), (21.6, 64), (22.1, 62)], .10, 3)
    # the promise
    addp(pad([50, 57, 62, 66, 69], 4.0, .9, 1.0, 1300), 22.5, .36); notes([(23.8 + .19*k, m) for k, m in enumerate([62, 66, 69, 74, 76, 78, 81, 86])], .075, 2.4)
    # the serpent
    x = noise_(1.5, 3500, 11000)*env(int(1.5*SR), .3, .6); add(fx, x*(1 + .5*np.sin(2*np.pi*23*tt(1.5)[:len(x)])), 25.9, .13, .6); addp(pad([37, 43, 44], 3.0, .5, .3, 520), 25.6, .34); add(fx, noise_(.5, 300, 3000)*np.linspace(0, 1, int(.5*SR))**3, 27.92, .30); add(fx, boom(2.4, 44, 1.9), 28.42, 1.25); add(fx, noise_(.5, 200, 2500)*np.exp(-tt(.5)*11), 28.42, .40); notes([(28.5, 62), (28.5, 69), (28.5, 74)], .13, 3.4)
    # waiting: the years tick by, faster and faster
    t, d = 29.45, .36
    while t < 33.6: q = tt(.05); add(fx, np.sin(2*np.pi*1150*q)*np.exp(-q*110) + .4*np.sin(2*np.pi*2300*q)*np.exp(-q*160), t, .22, .4 if int(t*10) % 2 else -.4); t += d; d = max(.12, d*.93)
    for ms, a in (([47, 54, 59, 62], 29.4), ([43, 50, 59, 62], 30.6), ([50, 57, 62, 66], 31.8), ([45, 52, 61, 64], 33.0)): addp(pad(ms, 1.9, .5, .8, 900), a, .32)
    # Bethlehem
    notes([(34.3, 78), (34.8, 76), (35.3, 74), (35.8, 69), (36.5, 74)], .13); addp(pad([50, 57, 62, 66], 3.8, .8, .8, 900), 33.9, .26); addp(pad([50, 62, 66, 69, 74], 3.6, 1.0, 1.0, 1700), 36.3, .34)
    addp(pad([43, 50, 59, 62, 67, 71, 74], 2.6, 1.3, .9, 2300), 38.0, .55); add(fx, noise_(1.3, 1500, 9000)*np.linspace(0, 1, int(1.3*SR))**2.5, 38.0, .10); notes([(39.35, 86), (39.45, 83), (39.55, 79)], .08)
    notes([(40.1, 78), (40.6, 76), (41.1, 74), (41.6, 69), (42.1, 71), (42.6, 74), (43.1, 76), (43.6, 74), (44.4, 78), (44.9, 76), (45.4, 74)], .12); addp(pad([50, 57, 62, 66], 3.4, .8, 1, 800), 39.9, .24); addp(pad([43, 50, 59, 62], 3.6, .9, 1, 800), 42.8, .24)
    # He came looking
    addp(pad([47, 54, 59, 62], 2.9, .8, .9, 800), 45.9, .32); addp(pad([43, 50, 59, 62, 66], 2.6, .9, .9, 1200), 48.0, .36); addp(pad([50, 57, 62, 66, 69], 2.4, .8, .7, 1500), 49.9, .38); notes([(46.4, 66), (47.1, 69), (47.8, 71), (48.6, 74), (49.3, 73), (50.0, 74), (50.6, 78)], .095, 3)
    notes([(51.6 + .16*k, m) for k, m in enumerate([62, 66, 69, 74, 78, 74, 69, 66, 69, 74])], .07, 1.4); addp(pad([50, 57, 62, 66, 69], 1.9, .3, .5, 1500), 51.5, .30)
    # the nails, and the cross
    for h in (53.98, 54.58, 55.18): add(fx, clank(), h, .95); add(fx, boom(.9, 52, 6), h, .75)
    addp(pad([38, 45, 50, 53], 5.2, 1.0, 1.4, 620), 55.7, .34); notes([(56.1, 65), (56.9, 64), (57.7, 62), (58.7, 57)], .11, 3.6); add(fx, rumble(3.6, 1.0, 1.8, 130), 57.4, .42); add(fx, boom(2.6, 36, 1.6), 58.0, .60)
    # the same little tune as the manger, slower and darker
    notes([(60.9, 65), (61.6, 64), (62.3, 62), (63.0, 57), (63.7, 58), (64.4, 62)], .12, 3.4); addp(pad([38, 45, 53, 57], 4.6, .8, 1.0, 560), 60.5, .34)
    x = rumble(1.7, .3, .15, 240); add(fx, x*(1 + .4*np.sin(2*np.pi*7*tt(1.7)[:len(x)])), 64.75, 1.0, .3); add(fx, noise_(1.6, 200, 1500)*env(int(1.6*SR), .3, .2), 64.75, .16, .3); add(fx, boom(2.4, 38, 2), 66.3, 1.2); x = lp(R.standard_normal(int(4.2*SR)), 90); add(fx, x/np.abs(x).max()*env(len(x), 1, 1), 66.4, .10)
    # the third day
    addp(pad([50, 57, 62], 2.6, 2.1, .1, 900), 70.0, .40); add(fx, noise_(2.0, 500, 7000)*np.linspace(0, 1, 2*SR)**3, 70.4, .30); add(fx, rumble(.75, .05, .2, 260), 72.38, 1.1, .3); add(fx, boom(3, 44, 1.5), 72.42, 1.35); add(fx, boom(2.6, 46, 1.7), 73.35, 1.1); add(fx, noise_(2.2, 2500, 12000)*np.exp(-tt(2.2)*2.4), 72.42, .15)
    addp(pad([38, 50, 57, 62, 66, 69, 74, 78], 3.6, .35, 1.4, 3000), 72.95, .95); notes([(73.3 + .11*k, m) for k, m in enumerate([62, 69, 74, 78, 81, 86, 90, 93, 90, 86, 81, 86])], .11, 3)
    # Jesus is alive: the manger tune comes home
    for ms, a, d in (([43, 50, 59, 62, 67, 71], 75.4, 2.6), ([45, 52, 61, 64, 69, 73], 77.3, 2.3), ([38, 50, 57, 62, 66, 69, 74], 78.9, 2.7)): addp(pad(ms, d, .7, 1.0, 1900), a, .34 if a < 77 else .46)
    notes([(75.0, 78), (75.6, 76), (76.2, 74), (76.8, 69), (77.4, 71), (77.9, 74), (78.4, 76), (79.0, 74), (79.05, 78), (79.1, 81), (79.9, 86)], .14, 3)
    for k in range(9): q = tt(.09); f = 3100 + 900*R.random(); add(fx, np.sin(2*np.pi*(f*q + 5200*q*q*(1 if k % 2 else -1)))*env(len(q), .01, .05), 75.2 + .66*k + R.random()*.3, .035, R.uniform(-.8, .8))
