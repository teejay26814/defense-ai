"""python film.py SHOT FROM TO WIDTH SAMPLES [STEP] : draws the frames of one shot. 30 pictures a second."""
import sys; exec(open('/tmp/claude-0/s/858827397796/scratchpad/b3/src/kit.py').read()); import os, time
SH, Q0, Q1, WD, SP = sys.argv[1], *map(int, sys.argv[2:6]); ST = int(sys.argv[6]) if len(sys.argv) > 6 else 1
exec(open(S_ + 'src/plan.py').read()); A0, A1 = SHOTS[SH]
def YOU(): P = person('you', curls=True); P.face({'eyebrows-left-inner-up': 0, 'eyebrows-right-inner-up': 0, 'eyebrows-left-up': 0, 'eyebrows-right-up': 0, 'eyebrows-left-down': 0, 'eyebrows-right-down': 0, 'mouth-open': 0, 'eye-left-opened-up': 0, 'eye-right-opened-up': 0, 'eye-left-closure': 0, 'eye-right-closure': 0, 'mouth-compression': 0}); return P
def blink(q, at): return max([cl(1 - abs(q - a)/2.6) for a in at] + [0])
def feel(P, q, at=(), up=.3, inner=.4, down=0, wide=.2, mouth=.08, press=0): b = blink(q, at); key_face(P, eyebrows_left_inner_up=inner, eyebrows_right_inner_up=inner, eyebrows_left_up=up, eyebrows_right_up=up, eyebrows_left_down=down, eyebrows_right_down=down, mouth_open=mouth, mouth_compression=press, eye_left_opened_up=wide*(1 - b), eye_right_opened_up=wide*(1 - b), eye_left_closure=b, eye_right_closure=b)
# ------------------------------------------------------------------ 1: the boss and the money, and you at the door
if SH == 'S1':
    world((.05, .07, .14), .12); box('floor', (0, 3, -.02), (12, 12, .04), carpet, 0); box('desk', (0, 0, DESK - .025), (1.7, .80, .05), warmw, .01); box('dfront', (0, .30, .36), (1.6, .04, .70), warmw, .005); box('ceil', (0, 3, 2.9), (12, 12, .04), ceil, 0)
    frm = m('frame', (.03, .025, .022), .4); GY = 1.75; pan = m('panel', (.16, .085, .045), .5, wood=True); box('wl', (-1.45, GY, 1.45), (2.86, .10, 2.9), pan, .004); box('wr', (1.76, GY, 1.45), (2.0, .10, 2.9), pan, .004); box('top', (.37, GY, 2.55), (.9, .10, .7), pan, .004); box('jl', (-.02, GY - .02, 1.1), (.06, .16, 2.2), frm, .006); box('jr', (.76, GY - .02, 1.1), (.06, .16, 2.2), frm, .006); box('jt', (.37, GY - .02, 2.2), (.84, .16, .06), frm, .006)
    plane('cityfar', (-.2, 6.5, 1.6), (7, 4), m('cityf', (0, 0, 0), 1, tex='city.png', es=1.5), (math.pi/2, 0, 0)); box('pic', (-.62, GY - .07, 1.72), (.62, .03, .44), frm, .006); plane('picin', (-.62, GY - .088, 1.72), (.54, .36), m('art', (.8, .8, .8), .5, tex='award.png'), (math.pi/2, 0, 0))
    lamp = m('lampsh', (.02, .10, .05), .3, coat=.6); LX = V3((-.62, .02, DESK)); cyl('lb', LX, LX + V3((0, 0, .02)), .09, m('brass2', (.6, .4, .15), .3, 1.)); cyl('lp', LX, LX + V3((0, 0, .36)), .012, m('brass3', (.6, .4, .15), .3, 1.)); cyl('ls', LX + V3((.05, -.02, .32)), LX + V3((.05, -.02, .42)), .13, lamp, .06); cyl('bulb', LX + V3((.05, -.02, .318)), LX + V3((.05, -.02, .322)), .10, m('bulb', em=(1, .72, .38), es=9)); light('lamp', 'SPOT', LX + V3((.05, -.02, .31)), LX + V3((.30, -.02, 0)), 60, (1, .70, .38), .07, ang=150, blend=.9)
    # the case and the cash
    CX, CY = .07, -.10; lea = m('leather', (.055, .022, .012), .38, bump=.25); box('c0', (CX, CY, DESK + .012), (.46, .33, .02), lea, .006); [box('cs', p, s, lea, .004) for p, s in (((CX - .225, CY, DESK + .05), (.014, .33, .09)), ((CX + .225, CY, DESK + .05), (.014, .33, .09)), ((CX, CY - .16, DESK + .05), (.46, .014, .09)), ((CX, CY + .16, DESK + .05), (.46, .014, .09)))]; box('lid', (CX, CY + .285, DESK + .085), (.46, .30, .02), lea, .008, (.42, 0, 0)); box('lin', (CX, CY + .278, DESK + .100), (.42, .26, .012), m('lining', (.12, .015, .02), .8), .004, (.42, 0, 0)); green = m('bill', (.20, .33, .19), .75, bump=.2); side = m('billside', (.42, .47, .36), .9, bump=.5); band = m('band', (.75, .66, .45), .7)
    def stack(p, yaw=0, n=1):
        for i in range(n): z = p[2] + .011 + i*.0225; box('s', (p[0], p[1], z), (.150, .064, .021), side, .002, (0, 0, yaw)); box('t', (p[0], p[1], z + .0108), (.148, .062, .001), green, 0, (0, 0, yaw)); box('b', (p[0], p[1], z), (.028, .0655, .0232), band, .001, (0, 0, yaw))
    random.seed(3)
    for i in range(3):
        for j in range(4): stack((CX - .15 + i*.15, CY - .115 + j*.074, DESK + .022), random.uniform(-.05, .05), 3 if (i, j) not in ((1, 1), (2, 0)) else 2)
    [stack((x, y, DESK), r, k) for x, y, r, k in ((-.26, -.24, .3, 4), (-.36, -.14, -.2, 3), (.40, -.20, -.25, 5), (.46, -.06, .2, 3), (-.20, -.33, .9, 1), (.38, -.30, .5, 2))]
    MV = [box('h1', (0, 0, 0), (.150, .064, .021), side, .002), box('h2', (0, 0, 0), (.150, .064, .021), side, .002)]; MB = [box('hb', (0, 0, 0), (.029, .066, .044), band, .001)]
    boss = person('boss', 'caucasian', 'male', 'short02', 'toigo_male_double-breasted_suit', 'middleage_caucasian_male', haircol=(.05, .045, .042), brows='eyebrow004', macro={'macrodetails/caucasian-male-young': .4, 'macrodetails/caucasian-male-old': .6, 'macrodetails/universal-male-young-averagemuscle-maxweight': .35, 'macrodetails/universal-male-young-averagemuscle-averageweight': .1, 'macrodetails/universal-male-old-averagemuscle-maxweight': .35, 'macrodetails/universal-male-old-averagemuscle-averageweight': .2}); boss.face({'eyebrows-left-down': .5, 'eyebrows-right-down': .5, 'mouth-corner-puller': .55}, 'caucasian')
    you = YOU(); light('corr', 'AREA', (.1, 4.2, 2.5), (.1, 2.2, 1.2), 30, (.30, .48, 1.), 1.2); light('sliver', 'AREA', (.05, .95, 1.75), (.58, 2.05, 1.55), 15, (1, .66, .34), .3); light('fillc', 'AREA', (-1.0, -1.5, 2.0), (-.2, .4, 1.2), 26, (.5, .62, 1.), 1.); light('rimb', 'AREA', (-1.3, 1.45, 2.2), (-.35, .5, 1.3), 34, (1, .60, .30), .5)
    def go(q):
        t = (q - A0)/(A1 - A0); k = ease((q - A0 - 3)/20); k2 = ease((q - A0 - 27)/14); sit(boss, -.30, .62, math.radians(14), .60, 20); GR = V3((-.27, -.13, DESK + .16)); DR = V3((CX - .02, CY - .03, DESK + .125)); W1 = lerp(GR, DR, k) + V3((0, 0, .10*math.sin(math.pi*k))); W1 = lerp(W1, V3((CX - .13, CY + .02, DESK + .20)), k2)
        boss.arm_to('L', W1 + V3((-.03, .125, .055)), (.28, .72, .92)); boss.hand('L', (.16, -.92, -.36), (0, 0, -1)); boss.curl('L', 26); boss.arm_to('R', (CX - .27, CY + .17, DESK + .10), (-.72, .60, .95)); boss.hand('R', (.70, -.66, -.30), (0, 0, -1)); boss.curl('R', 20); look(boss, (CX, CY - .1, DESK), .35)
        h = (boss.hd('finger3-2.L') + boss.hd('finger2-2.L'))/2 + V3((0, 0, -.030)); h = lerp(h, (CX - .01, CY - .03, DESK + .098), ease((q - A0 - 21)/3))
        for o, dz in ((MV[0], 0), (MV[1], -.0225), (MB[0], -.011)): o.location = h + V3((0, 0, dz)); o.rotation_euler = (0, 0, .10)
        pk = ease((q - A0 - 6)/22); stand(you, .74 - .12*pk, 2.12, math.radians(-6), 8); [you.spin(b, Quaternion((0, 1, 0), math.radians(-w*pk))) for b, w in (('spine05', 7), ('spine03', 6), ('neck01', 4))]; you.arm_to('L', (.735, 1.86, 1.36), (1.15, 2.25, 1.05)); you.hand('L', (-.10, -.30, .95), (.75, -.6, 0)); you.curl('L', 22); you.arm_to('R', (.33 - .05*pk, 2.13, .90), (.10, 2.5, 1.1)); you.hand('R', (.08, -.15, -.98), (1, 0, 0)); you.curl('R', 24); look(you, (CX, CY, DESK + .15), .75); feel(you, q, (A0 + 44,), up=.9, inner=1., wide=.95, mouth=.12 + .38*ease((q - A0 - 26)/10))
        z = ease(t); camera(lerp((.34, -.98, 1.12), (.20, -.86, 1.36), z), lerp((-.02, .20, .93), (.02, 1.0, 1.20), z), 27 + 2.5*z, 2.8, lerp((CX, CY, .85), you.hd('eye.L'), ease((q - A0 - 24)/16)))
# ------------------------------------------------------------------ your desk, close
if SH in ('S2', 'S3'):
    world(k=.12); box('floor', (0, 3, -.02), (12, 12, .04), carpet, 0); city(); windows(3.6); box('desk', (0, .05, DESK - .02), (2.1, .90, .04), wood, .008); box('ceil', (0, 2, 2.95), (12, 12, .04), ceil, 0); MX = .16 if SH == 'S2' else 0; monitor(MX, -.24, 1, 'doc.png', 2.0 if SH == 'S3' else 3.); keyboard(MX*.5, .06); you = YOU(); chair(0, .74); cyl('mug', (-.52, -.05, DESK), (-.52, -.05, DESK + .095), .042, m('mug', (.45, .07, .03), .3, coat=.5))
    for dx, dy in ((-1.75, 2.35), (1.2, 2.55)): box('d2', (dx, dy, .72), (1.3, .6, .035), wood); monitor(dx, dy - .1, -1)
    light('scr', 'AREA', (MX, -.20, 1.12), (0, .5, 1.25), 16, (.66, .82, 1.), .5, .32); light('rimw', 'AREA', (1.4, 1.5, 1.9), (0, .5, 1.3), 38, (1., .55, .22), .5, 1.2); light('rimc', 'AREA', (-1.5, 1.8, 2.0), (0, .5, 1.3), 26, (.35, .55, 1.), .8, 1.4); light('fill', 'AREA', (-1.2, -1.2, 1.8), (0, .3, 1.1), 14, (.5, .62, 1.), 1.2)
    if SH == 'S3': bpy.data.materials['scr_doc.png'].node_tree.nodes; TX = [n for n in bpy.data.materials['scr_doc.png'].node_tree.nodes if n.type == 'TEX_IMAGE'][0]
    def go(q):
        t = (q - A0)/(A1 - A0); sit(you, 0, .72, 0, .56, 13); K = MX*.5; ty = [math.sin(q*1.9 + i*1.7)*.5 + .5 for i in range(12)]
        for s, sx in (('R', -1), ('L', 1)): you.arm_to(s, (K + sx*.105 + .006*math.sin(q*.5 + sx), .20, DESK + .070 + .004*math.sin(q*1.3 + sx)), (sx*.42, .75, .80)); you.hand(s, (-sx*.12, -.96, -.18), (0, 0, -1)); [you.curl(s, 20 + 20*ty[i + (5 if sx > 0 else 0)], (i,)) for i in (2, 3, 4, 5)]
        g = V3((MX + .10*math.sin(q*.16), -.22, 1.12)); look(you, g, .75); feel(you, q, (A0 + 21,), up=.3, inner=.75, down=0, wide=.35, mouth=.05, press=.15)
        if SH == 'S2': z = ease(t*.9 + .05); camera(lerp((-.60, -.44, 1.05), (-.44, -.40, 1.20), z), lerp((0, .40, 1.12), (.01, .46, 1.24), z), 30, 2.6, you.hd('eye.R'))
        else:
            TX.image = bpy.data.images.load(O + f'doc/d{q:04d}.png', check_existing=True); z = ease(t); y1 = lerp((.02, -.22, 1.13), (.07, -.22, 1.185), ease((q - A0)/14)); y2 = lerp(y1, (.03, -.22, 1.0), ease((q - QS + 5)/12)); camera(lerp((.20, .36, 1.27), (.10, .20, 1.13), z), y2, 33, 3.2, y2)
# ------------------------------------------------------------------ 4: everyone goes home
if SH == 'S4':
    world(k=.16); box('floor', (0, 1, -.02), (14, 14, .04), carpet, 0); city(8.2, 2.6); windows(4.6, -6, 6.1); box('ceil', (0, 1, 2.92), (14, 14, .04), ceil, 0); LP = []
    for r, y in enumerate((-1.6, .9, 3.2)):
        for x in (-2.7, 0, 2.7): mt = m(f'lp{r}{x}', (.6, .6, .6), .5, em=(1, .93, .82), es=0); plane('lp', (x, y, 2.895), (1.5, .32), mt, (math.pi, 0, 0)); L_ = light(f'll{r}{x}', 'AREA', (x, y, 2.86), (x, y, 0), 60, (1, .92, .80), 1.4, .3); LP.append((r, x, mt.node_tree.nodes['Principled BSDF'], L_.data))
    for y in (0, 2.4):
        for x in (-2.6, 0, 2.6):
            box('d', (x, y, DESK - .02), (1.7, .78, .04), wood, .006); box('dp', (x, y - .37, .52), (1.7, .03, .72), grey, .005); monitor(x, y - .16, 1, 'doc.png' if x == y == 0 else None, 3.4); (x or y) and chair(x + .15, y + .72, .3*x)
    keyboard(0, .10); chair(0, .78); you = YOU(); cyl('dl', (.62, -.05, DESK), (.62, -.05, DESK + .38), .012, metal); cyl('dls', (.58, -.05, DESK + .36), (.58, -.05, DESK + .44), .10, m('dls', (.35, .05, .03), .4), .05); light('desk', 'SPOT', (.58, -.05, DESK + .35), (.2, .2, DESK), 60, (1, .68, .36), .06, ang=140, blend=.9); light('scr', 'AREA', (0, -.13, 1.1), (0, .6, 1.2), 7, (.6, .8, 1.), .5, .3); light('front', 'AREA', (-1.6, -2.6, 2.3), (0, 0, .7), 13, (.40, .55, 1.), 1.6)
    ann = person('ann', 'asian', 'female', 'bob01', 'toigo_female_suit', haircol=(.03, .02, .016), macro={'macrodetails/asian-female-young': 1., 'macrodetails/universal-female-young-averagemuscle-averageweight': 1., 'macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions': .6}); ben = person('ben', 'caucasian', 'male', 'short02', 'male_elegantsuit01', haircol=(.12, .06, .03))
    def walk(P, a, b, q, q0, sp=.047, ph=0):
        a, b = V3(a), V3(b); d = (b - a).normalized(); p = a + d*sp*(q - q0); yaw = math.atan2(d.x, -d.y); c = (q - q0)*sp/1.36*2*math.pi + ph; stand(P, p.x, p.y, yaw, 3, -.012 - .014*math.cos(2*c)); R_ = P.F; sd = R_ @ V3((1, 0, 0))
        for s, sx, f in (('L', 1, 0), ('R', -1, math.pi)):
            u = (c + f) % (2*math.pi)/(2*math.pi); x = .34 - 1.36*u/1.2 if u < .6 else -.34 + .68*ease((u - .6)/.4); x = .34 - .68*u/.6 if u < .6 else x; z = 0 if u < .6 else .11*math.sin(math.pi*(u - .6)/.4); an = p + d*x + sd*sx*.085; an.z = .095 + z + max(0, -x - .18)*.35; P.leg_to(s, an, p + d*1.4 + sd*sx*.10 + V3((0, 0, .55)))
            w = math.sin(c + f + math.pi)*.22; P.arm_to(s, p - d*(-w + .0) + sd*sx*.27 + V3((0, 0, .80 + .05*abs(w))), p - d*.8 + sd*sx*.5 + V3((0, 0, 1.0))); P.curl(s, 22)
    def go(q):
        t = (q - A0)/(A1 - A0); off = [LO0, LO1, LO2]
        for r, x, b, l in LP: on = 1 - cl((q - off[2 - r] - (0 if x > 0 else 1 if x == 0 else 2))/1.5); b.inputs['Emission Strength'].default_value = 5*on; l.energy = 46*on
        sit(you, 0, .74, 0, .56, 11); [(you.arm_to(s, (sx*.11, .23, DESK + .07), (sx*.42, .75, .80)), you.hand(s, (0, -.96, -.18), (0, 0, -1)), you.curl(s, 24)) for s, sx in (('R', -1), ('L', 1))]; look(you, lerp((0, -.2, 1.05), (-1.6, .8, 1.35), ease((q - A0 - 26)/9)*(1 - ease((q - A0 - 50)/8))), .8); feel(you, q, (A0 + 30,))
        walk(ann, (.95, 1.50, 0), (-4, 1.42, 0), q, A0); walk(ben, (1.95, 1.66, 0), (-4, 1.60, 0), q, A0, .046, 2.); look(ann, ann.hd('head') + ann.F @ V3((-.25, -2, .0)), .5); look(ben, ben.hd('head') + ben.F @ V3((.3, -2, -.1)), .5)
        z = ease(t); camera(lerp((-1.80, -3.5, 1.72), (-1.10, -1.75, 1.46), z), lerp((-.05, .4, 1.20), (.02, .5, 1.16), z), 31 + 3*z, 3.2, you.hd('eye.R'))
# ------------------------------------------------------------------ 5: the printer
if SH == 'S5':
    world(k=.12); PX, PY = 0, 1.0; box('floor', (0, 3, -.02), (12, 12, .04), carpet, 0); city(); windows(3.6); box('ceil', (0, 2, 2.95), (12, 12, .04), ceil, 0); printer(PX, PY); SR = plane('scr', (PX - .12, PY - .235, 1.058), (.185, .098), m('scr', (0, 0, 0), .3, tex='screen.png', es=3.2), (math.pi/2 - .35, 0, 0)); pg = plane('page', (0, 0, .878), (.21, .297), m('pgm', (.8, .8, .78), .75)); PM = pg.data.materials[0]; N, L = PM.node_tree.nodes, PM.node_tree.links; tt = N.new('ShaderNodeTexImage'); tt.image = bpy.data.images.load(O + 'letter.png'); L.new(tt.outputs[0], N['Principled BSDF'].inputs['Base Color'])
    for dx, dy in ((-1.65, 2.55), (1.45, 2.75)): box('d2', (dx, dy, .72), (1.3, .6, .035), wood); monitor(dx, dy - .1, -1); chair(dx + .1, dy - .6, 3.0)
    you = YOU(); SW = light('sweep', 'AREA', (0, PY - .20, .93), (0, PY - .5, .87), 1.2, (.35, 1., .62), .36, .10); light('up', 'AREA', (0, PY - .34, .90), (-.30, PY + .1, 1.55), 2.4, (.42, 1., .66), .5); light('rimw', 'AREA', (1.4, 2.2, 1.9), (-.3, 1.2, 1.5), 40, (1., .55, .22), .5, 1.2); light('rimc', 'AREA', (-1.7, 1.9, 2.1), (-.3, 1.1, 1.5), 32, (.35, .55, 1.), .8, 1.4); light('fill', 'AREA', (-.8, -.9, 2.1), (-.25, 1.2, 1.5), 34, (.62, .74, 1.), 1.)
    def go(q):
        t = (q - A0)/(A1 - A0); k = cl((q - A0 - 4)/26); k = (math.floor(k*9) + ease((k*9 % 1)*1.4))/9; pg.location = (PX, PY - .115 - .235*min(1, k), .8795); SW.data.energy = 1.5 + 1.2*math.sin(q*1.1)
        stand(you, -.36, 1.40, math.radians(10), 15); you.arm_to('L', (.0, 1.02, 1.17), (.05, 1.6, 1.0)); you.hand('L', (.30, -.94, -.10), (0, 0, -1)); you.curl('L', 8); you.arm_to('R', (-.42, 1.00, .96), (-.85, 1.4, 1.0)); you.hand('R', (.25, -.9, -.2), (0, .2, -1)); you.curl('R', 25)
        g = lerp((0, PY - .40, .88), (-2.2, -.2, 1.55), ease((q - A0 - 9)/7)*(1 - ease((q - A0 - 27)/7))); look(you, g, .8); feel(you, q, (A0 + 11, A0 + 31), up=.55, inner=.7, wide=.6, mouth=.16)
        z = ease(t); camera(lerp((.34, -.42, 1.40), (.12, -.05, 1.33), z), lerp((-.12, 1.0, 1.25), (-.13, .98, 1.255), z), 28.5, 2.8, lerp(you.hd('eye.L'), (0, PY - .42, .88), ease((q - A0 - 26)/8)))
r = SC.render; r.engine = 'CYCLES'; c = SC.cycles; c.samples = SP; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True; c.denoising_prefilter = 'FAST'; c.sample_clamp_indirect = 3; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 6; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True
r.resolution_x = WD; r.resolution_y = WD*16//9; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; SC.view_settings.view_transform = 'AgX'; SC.view_settings.look = 'AgX - Medium High Contrast'; SC.view_settings.exposure = .25
D_ = O + (f'f/{SH}/' if WD >= 700 else f'k/{SH}/'); os.makedirs(D_, exist_ok=True)
for q in range(Q0, Q1 + 1, ST):
    f = f'{D_}q{q:04d}.jpg'
    if os.path.exists(f) and WD >= 700: continue
    t0 = time.time(); go(q); t1 = time.time(); r.filepath = f; bpy.ops.render.render(write_still=True); print(f'{SH} {q} pose {t1 - t0:.1f} draw {time.time() - t1:.1f}', flush=True)
