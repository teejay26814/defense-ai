"""The girl in the bubble, drawn with plain curves.  girl(ctx, t, mouth, wide, look, point, wave, joy) draws her around (0, 0) = middle of her face; her head is about 200 wide."""
import cairo, math
def rgb(h, a=1): return (*(int(h[i:i+2], 16)/255 for i in (0, 2, 4)), a)
INK, SKIN, SHADE, LIGHT = rgb("2B140C"), rgb("8A4B2A"), rgb("6E381E"), rgb("A9633A")
def blob(c, pts, closed=True):                                    # smooth curve through points
    n = len(pts); g = lambda i: pts[i % n] if closed else pts[max(0, min(n - 1, i))]; c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2); c.curve_to(b[0] + (d[0]-a[0])/6, b[1] + (d[1]-a[1])/6, d[0] - (e[0]-b[0])/6, d[1] - (e[1]-b[1])/6, *d)
    if closed: c.close_path()
def paint(c, col, line=5): c.set_source_rgba(*col); c.fill_preserve() if line else c.fill(); (c.set_source_rgba(*INK), c.set_line_width(line), c.stroke()) if line else None
def oval(c, x, y, rx, ry, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, math.tau); c.restore()
def limb(c, pts, w, col):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for q, k in ((INK, w + 10), (col, w)): blob(c, pts, False); c.set_source_rgba(*q); c.set_line_width(k); c.stroke()
def puff(c, x, y, r, t, s):                                        # afro puff with a soft bumpy edge
    k = [(x + (r + 5*math.sin(i*2.7 + s))*math.cos(i*math.tau/22), y + (r + 5*math.sin(i*2.7 + s))*math.sin(i*math.tau/22)) for i in range(22)]; blob(c, k); paint(c, rgb("24130F")); c.set_line_width(3.2); c.set_source_rgba(*rgb("4A2C22"))
    for i in range(30): a = i*2.4; q = r*.86*math.sqrt((i + .5)/30); px, py = x + q*math.cos(a), y + q*math.sin(a); c.new_sub_path(); c.arc(px, py, 5.5, a, a + 3.6); c.stroke()
def hand(c, x, y, a, point):
    c.save(); c.translate(x, y); c.rotate(a)
    if point: limb(c, [(8, -4), (36, -8)], 12, SKIN)
    oval(c, 6, 0, 18, 16); paint(c, SKIN); limb(c, [(2, 10), (14, 17)], 9, SKIN) if point else [limb(c, [(16, k*8), (28, k*13)], 9, SKIN) for k in (-1, 0, 1)]; oval(c, 5, 0, 13, 11); paint(c, SKIN, 0); c.restore()
def girl(c, t, mouth=0, wide=.5, look=(0, 0), point=0, wave=0, joy=0, tilt=0, legs=True):
    br = math.sin(t*2.1)*2.5; sw = math.sin(t*1.3)
    if legs:
        for s in (-1, 1): k = 12*math.sin(t*2.4 + s); limb(c, [(s*28, 235), (s*32, 275), (s*30 + k, 312)], 25, SKIN); c.save(); c.translate(s*30 + k + s*6, 322); oval(c, 0, 0, 25, 15); paint(c, rgb("F4F1E6")); oval(c, 0, 5, 24, 6); paint(c, rgb("E4572E"), 0); c.restore()
    limb(c, [(-54, 142 + br), (-92, 176), (-86 + 5*sw, 222 + 4*sw)], 25, SKIN) if joy < .5 else limb(c, [(-54, 142), (-104, 120), (-122, 66 + 9*math.sin(t*9))], 25, SKIN); hand(c, *((-86 + 5*sw, 226 + 4*sw, 1.7) if joy < .5 else (-124, 60 + 9*math.sin(t*9), -1.8)), 0)
    blob(c, [(-50, 118 + br), (0, 106 + br), (50, 118 + br), (62, 160), (84, 246), (0, 262), (-84, 246), (-62, 160)]); c.save(); c.clip(); c.set_source_rgba(*rgb("FFC52E")); c.paint()
    for i in range(-4, 5):                                         # cloth print
        for j in range(6): x, y = i*30 + (j % 2)*15, 118 + j*28; c.set_source_rgba(*rgb("0E7C66" if (i + j) % 2 else "E4572E")); c.move_to(x, y - 9); c.line_to(x + 8, y); c.line_to(x, y + 9); c.line_to(x - 8, y); c.close_path(); c.fill()
    c.set_source_rgba(.35, .12, 0, .20); c.rectangle(30, 90, 80, 190); c.fill(); c.set_source_rgba(*rgb("0E7C66")); c.set_line_width(16); blob(c, [(-90, 246), (0, 262), (90, 246)], False); c.stroke(); c.restore(); blob(c, [(-50, 118 + br), (0, 106 + br), (50, 118 + br), (62, 160), (84, 246), (0, 262), (-84, 246), (-62, 160)]); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke()
    limb(c, [(0, 88), (0, 116 + br)], 34, SHADE)
    a = wave*math.sin(t*11)*.35
    if wave > .5: limb(c, [(54, 142), (104, 124), (124 + 30*a, 62)], 25, SKIN); hand(c, 126 + 34*a, 54, -1.5 + a, 0)
    elif point > .5: j = 5*math.sin(t*5); limb(c, [(54, 142), (100, 138), (136 + j, 98 - j)], 25, SKIN); hand(c, 142 + j, 92 - j, -.75, 1)
    else: limb(c, [(54, 142 + br), (94, 172), (90 - 5*sw, 220 - 4*sw)], 25, SKIN); hand(c, 90 - 5*sw, 224 - 4*sw, 1.4, 0)
    c.save(); c.translate(0, 80 + br); c.rotate(tilt + .045*math.sin(t*1.7) + .02*math.sin(t*5.1)*mouth); c.translate(0, -80)
    for s in (-1, 1): puff(c, s*98, -84 + 3*math.sin(t*3 + s), 58, t, s); oval(c, s*70, -62, 15, 22, s*.75); paint(c, rgb("E4572E"))
    for s in (-1, 1): oval(c, s*98, 12, 17, 22); paint(c, SKIN); oval(c, s*104, 42, 7, 7); paint(c, rgb("FFC52E"), 3.5)
    head = [(0, -104), (66, -86), (101, -22), (92, 38), (54, 84), (0, 101), (-54, 84), (-92, 38), (-101, -22), (-66, -86)]; blob(c, head); c.save(); c.clip(); c.set_source_rgba(*SKIN); c.paint(); g = cairo.RadialGradient(-34, -26, 10, -10, 6, 128); g.add_color_stop_rgba(0, *rgb("B26B40", .85)); g.add_color_stop_rgba(.7, *rgb("8A4B2A", 0)); g.add_color_stop_rgba(1, *rgb("4E2413", .55)); c.set_source(g); c.paint()
    blob(c, [(-120, -120), (120, -120), (108, -14), (84, -44), (42, -66), (0, -58), (-42, -66), (-84, -44), (-108, -14)]); paint(c, rgb("24130F"), 0); c.set_source_rgba(*SKIN); c.set_line_width(5); blob(c, [(0, -58), (3, -84), (0, -110)], False); c.stroke()
    for s in (-1, 1): g = cairo.RadialGradient(s*60, 42, 2, s*60, 42, 25); g.add_color_stop_rgba(0, *rgb("E4572E", .45)); g.add_color_stop_rgba(1, *rgb("E4572E", 0)); c.set_source(g); c.paint()
    c.restore(); blob(c, head); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke()
    ph = t % 3.7; bl = max(0, 1 - abs(ph - .1)/.09) if ph < .25 else 0; bl = max(bl, joy*.0); up = 6*mouth + 7*joy
    for s in (-1, 1):
        e = 1 - .93*bl; oval(c, s*41, -2, 25, 30*e); c.save(); c.clip(); c.set_source_rgba(1, 1, .98, 1); c.paint(); lx, ly = s*41 + look[0]*8, -2 + look[1]*9; oval(c, lx, ly, 20, 23.5); paint(c, rgb("3A1A0E"), 0); oval(c, lx, ly + 6, 13, 13); paint(c, rgb("7A3E1E"), 0); oval(c, lx, ly, 11, 13); paint(c, rgb("120705"), 0); oval(c, lx - 6, ly - 8, 5.6, 6.6); paint(c, (1, 1, 1, 1), 0); oval(c, lx + 6, ly + 7, 2.6, 2.6); paint(c, (1, 1, 1, .9), 0); c.restore(); oval(c, s*41, -2, 25, 30*e); c.set_source_rgba(*INK); c.set_line_width(4); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7); blob(c, [(s*18, -30*e), (s*42, -33*e), (s*66, -20*e)], False); c.stroke(); c.set_line_width(4.5); c.move_to(s*64, -20*e); c.line_to(s*74, -28*e); c.stroke(); c.set_line_width(7.5); c.set_source_rgba(*rgb("24130F")); blob(c, [(s*20, -50 - up), (s*42, -54 - up*1.15), (s*66, -43 - up)], False); c.stroke()
    c.set_source_rgba(*SHADE); c.set_line_width(5); blob(c, [(-11, 27), (0, 34), (11, 27)], False); c.stroke()
    m = max(0, min(1, mouth)); w = 21 + 12*wide + 5*joy; y = 57
    if m < .07: c.set_source_rgba(*INK); c.set_line_width(5.5); blob(c, [(-w, y - 5), (0, y + 7 + 5*joy), (w, y - 5)], False); c.stroke()
    else:
        h = 7 + 27*m; w *= 1 - .22*m; sh = [(-w, y - 4), (0, y - 5 - 2*m), (w, y - 4), (w*.66, y + h*.62), (0, y + h), (-w*.66, y + h*.62)]; blob(c, sh); c.save(); c.clip(); c.set_source_rgba(*rgb("5A1218")); c.paint(); oval(c, 0, y + h + 2, w*.72, h*.52); paint(c, rgb("E8605E"), 0); c.set_source_rgba(1, 1, .98, 1); c.rectangle(-w*.8, y - 10, w*1.6, 10 + 5*m + 2); c.fill(); c.restore(); blob(c, sh); c.set_source_rgba(*INK); c.set_line_width(4.5); c.stroke()
    c.restore()
def bubble(c, r, t):                                              # soap bubble in front of her: thin coloured rim, two window lights
    g = cairo.RadialGradient(0, 0, r*.55, 0, 0, r); g.add_color_stop_rgba(0, 1, 1, 1, .02); g.add_color_stop_rgba(.8, .75, .93, 1, .12); g.add_color_stop_rgba(.95, .86, .80, 1, .34); g.add_color_stop_rgba(1, 1, 1, 1, .62); oval(c, 0, 0, r*(1 + .012*math.sin(t*3)), r*(1 - .012*math.sin(t*3))); c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .92); c.set_line_width(r*.022); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b, w, q, col in ((3.55, 4.35, .050, .86, (1, 1, 1, .85)), (4.5, 4.62, .050, .86, (1, 1, 1, .85)), (.5, 1.15, .026, .90, (1, .78, .95, .6)), (1.4, 2.2, .020, .93, (.6, 1, .9, .5))): c.new_sub_path(); c.arc(0, 0, r*q, a, b); c.set_source_rgba(*col); c.set_line_width(r*w); c.stroke()
if __name__ == "__main__":
    import sys; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1500, 560); c = cairo.Context(s); c.set_source_rgb(.35, .62, .30); c.paint()
    for i, k in enumerate((dict(mouth=0, t=1), dict(mouth=.4, t=2, point=1, look=(.7, -.6)), dict(mouth=1, t=3.2, wave=1, wide=.8, joy=1))): c.save(); c.translate(250 + i*500, 215); girl(c, **k); c.translate(0, 85); bubble(c, 262, i) if i else None; c.restore()
    s.write_to_png(sys.argv[1])
