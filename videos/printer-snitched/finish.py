# soft glow, gentle dark corners, and the words
import sys, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
i, o, font = sys.argv[1:4]; words = sys.argv[4:]           # a leading * makes a word yellow
a = cv2.imread(i)[..., ::-1].astype('f')/255; h, w = a.shape[:2]; k = w/1080
b = np.maximum(a - .62, 0)*1.6; g = sum(cv2.GaussianBlur(b, (0, 0), s*k)*v for s, v in ((6, .35), (22, .30), (70, .28))); a = 1 - (1 - np.clip(a, 0, 1))*(1 - np.clip(g, 0, 1))
y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x/w - .5)*1.1, (y/h - .5)*.95); a *= (1 - .42*np.clip((r - .30)/.5, 0, 1)**2)[..., None]; im = Image.fromarray((np.clip(a, 0, 1)*255).astype('u1'))
s = int(62*k); f = ImageFont.truetype(font, s); W = [(q.lstrip('*'), q[0] == '*') for q in words]; sp = f.getlength(' '); T = sum(f.getlength(q) for q, _ in W) + sp*(len(W) - 1); d = ImageDraw.Draw(im); X = (w - T)/2; Y = int(1610*k)
for q, y_ in W: d.text((X, Y), q, font=f, fill=(255, 226, 40) if y_ else (255, 255, 255), stroke_width=int(8*k), stroke_fill=(8, 8, 14), anchor='lm'); X += f.getlength(q) + sp
im.save(o, quality=94)
