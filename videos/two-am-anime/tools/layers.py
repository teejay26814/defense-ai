"""Split assets/art.png into room / body / head layers, with the hidden parts filled in. Output: assets/layers, build/."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
art = Image.open("assets/art.png").convert("RGB"); W, H = art.size; K = 2
BODY = [(30,1010),(31,985),(26,970),(28,945),(33,890),(34,880),(33,850),(38,830),(46,800),(56,775),(72,755),(90,742),(110,731),(130,717),(150,708),(180,698),(192,687),(203,686),(207,680),(218,674),(229,655),(240,651),(256,647),
 (300,640),(400,690),(422,712),(430,716),(445,725),(456,737),(466,756),(474,778),(480,800),(482,824),(492,840),(494,857),(508,885),(508,893),(515,909),(512,917),(517,930),(531,955),(560,985),(578,1010),(600,1021),(625,1021),(645,1034),(665,1045),(690,1066),(700,1046),(720,990),(738,955),(756,944),(756,1344),(0,1344),(0,1010)]
SKULL = [(258,640),(259,632),(250,618),(243,602),(240,585),(241,570),(247,556),(249,550),(246,535),(243,520),(241,510),(243,505),(241,497),(244,490),(242,480),(248,470),(251,460),(261,447),(262,440),(270,434),(279,428),(283,422),(296,418),(300,412),(310,410),(320,405),(333,404),(338,400),(350,401),(356,404),(366,400),(375,401),(381,405),(390,408),(400,407),(408,412),(417,413),(424,421),(433,422),(440,432),(447,438),(455,440),(460,452),(470,455),(472,468),(481,475),(480,488),(484,499),(482,510),(479,520),(477,540),(476,560),(478,575),(479,586),(474,594),(464,605),(461,612),(460,635),(455,652),(447,667),(438,690),(430,703),(422,712)]
HEAD = SKULL + [(413,722),(409,731),(406,741),(400,748),(393,752),(384,754),(372,752),(362,749),(352,760),(351,768),(342,800),(325,850),(300,815),(272,775),(255,745),(243,712),(236,682),(250,668)]
S = 4
def mask(poly, blur=0.7):
    m = Image.new("L", (W*S, H*S)); ImageDraw.Draw(m).polygon([(x*S, y*S) for x, y in poly], fill=255)
    return m.resize((W, H), Image.LANCZOS) if not blur else m.filter(ImageFilter.GaussianBlur(blur*S)).resize((W, H), Image.LANCZOS)
def grow(m, r): return m.filter(ImageFilter.MaxFilter(2*r+1))
def fill(img, hole):
    """push-pull: average what is known at coarser and coarser sizes, then pull it back into the hole"""
    a = np.asarray(img, float); w = (np.asarray(hole, float) < 8).astype(float)[..., None]
    lv = [(a*w, w)]
    while min(lv[-1][1].shape[:2]) > 2:
        c, k = lv[-1]; h2, w2 = (c.shape[0]+1)//2, (c.shape[1]+1)//2
        p = lambda z: np.pad(z, ((0, h2*2-z.shape[0]), (0, w2*2-z.shape[1]), (0, 0)), mode="edge").reshape(h2, 2, w2, 2, -1).sum((1, 3))
        c2, k2 = p(c), p(k); s = np.maximum(k2, 1e-6); kk = np.minimum(k2, 1); lv.append((c2/s*kk, kk))
    out = lv[-1][0]/np.maximum(lv[-1][1], 1e-6)
    for c, k in reversed(lv[:-1]):
        up = np.stack([np.asarray(Image.fromarray(out[..., i].astype(np.float32)).resize((c.shape[1], c.shape[0]), Image.BILINEAR)) for i in range(out.shape[2])], -1)
        out = c + up*(1-k)
    o = a*w + out*(1-w)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
def up(im, k): return im.resize((im.width*k, im.height*k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.1*k, 70, 2))
if __name__ == "__main__":
    b, h = mask(BODY), mask(HEAD)
    person = Image.fromarray(np.maximum(np.asarray(b), np.asarray(h)))
    top = Image.new("L", (W, H)); ImageDraw.Draw(top).rectangle((0, 0, W, 1010), fill=255)
    hole = Image.fromarray(np.minimum(np.asarray(grow(person, 2)), np.asarray(top)))
    # behind the head: carry the window frame and sky down by mirroring what is above it, then let the fill soften the rest
    a = np.asarray(art).copy(); hm = np.asarray(hole) > 8; seen = np.asarray(hole).copy()
    for x in range(205, 492):
        ys = np.where(hm[:660, x])[0]
        if not len(ys): continue
        y0 = ys[0]; reach = 262 if x < 304 else 46
        for y in ys:
            if y - y0 < reach: a[y, x] = a[max(0, 2*y0 - y - 1), x]; seen[y, x] = 0
    up(fill(Image.fromarray(a), Image.fromarray(seen)), K).save("assets/layers/room.jpg", quality=93)
    under = art.copy(); d = ImageDraw.Draw(under)          # the shoulder carries on under the chin
    d.polygon([(418,714),(400,703),(372,712),(358,752),(392,756),(408,742),(414,728)], fill=(150,158,170)); d.line([(426,714),(404,700)], fill=(28,22,22), width=3)
    hh = np.asarray(grow(h, 2)).copy(); hh[753:] = 0
    keep = Image.new("L", (W, H)); ImageDraw.Draw(keep).polygon([(426,711),(400,696),(366,712),(356,753),(392,757),(424,744)], fill=255)
    up(fill(under, Image.fromarray(np.where(np.asarray(keep) > 0, 0, hh))), K).save("assets/layers/body.jpg", quality=93)
    glass = Image.new("L", (W, H)); d = ImageDraw.Draw(glass)
    d.polygon([(303,149),(581,123),(581,791),(303,760)], fill=255); d.polygon([(617,115),(756,101),(756,778),(712,780),(704,796),(617,793)], fill=255)
    Image.merge("RGB", (b, h, glass)).resize((W*K, H*K), Image.BICUBIC).save("assets/layers/masks.png")
    # face plates: one with the eyes and brows cleaned off, one with only the eyes cleaned off
    box = (225, 390, 495, 770)
    face = art.crop(box)
    def holes(ps):
        m = Image.new("L", (W, H)); dd = ImageDraw.Draw(m)
        for p in ps: dd.polygon(p, fill=255)
        return m.crop(box)
    near = [(341,592),(350,586),(388,586),(396,594),(400,606),(392,616),(372,621),(352,614),(340,602)]
    far = [(433,602),(440,596),(456,596),(459,603),(458,612),(454,619),(445,623),(436,619),(432,611)]
    brows = [(326,584),(330,574),(350,566),(396,568),(416,572),(424,578),(420,590),(410,594),(398,592),(330,590)]
    fbrow = [(441,596),(444,584),(452,577),(471,578),(473,585),(472,593),(462,597)]
    up(face, 4).save("build/face.png")
    up(fill(face, holes([near, far])), 4).save("build/noeyes.png")
    up(fill(face, holes([near, far, brows, fbrow, [(340,580),(400,580),(400,600),(340,600)]])), 4).save("build/clean.png")
