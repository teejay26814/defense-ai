"""Turns the raw light values into the finished picture: glow around lamps, film-like contrast, fine grain.  grade.py IN.exr OUT.png [width]"""
import cv2, numpy as np, sys, OpenEXR
def read(p): return OpenEXR.File(p).channels()["RGB"].pixels[..., ::-1].astype(np.float32)   # blue first, as cv2 likes it
def grade(x, fr=0, w=None):
    h0, w0 = x.shape[:2]; k = w0/540; b = np.zeros_like(x); hi = np.minimum(np.maximum(x - .75, 0), 14)
    for s, a in ((2.5, .16), (8, .10), (26, .07), (70, .05)): b += cv2.GaussianBlur(hi, (0, 0), s*k)*a
    x = x + b; x = x*1.38
    l = x @ np.array([.0722, .7152, .2126], np.float32)          # open the shadows: dark areas get up to 3.4x more light, the sky keeps its own
    a = cv2.GaussianBlur(np.log(l + .004), (0, 0), 14*k); d = cv2.GaussianBlur(np.log(l + .004), (0, 0), 3*k); m = np.exp(.6*a + .4*d); up = 1 + 2.4/(1 + (m/.075)**1.5); x = x*(up*1.12)[..., None]; l = l*up*1.12
    x = l[..., None] + (x - l[..., None])*1.05; x = np.maximum(x, 0); x = x*(2.51*x + .03)/(x*(2.43*x + .59) + .14)
    x = np.clip(x, 0, 1)**(1/2.2)
    if w and w != w0: x = np.clip(cv2.resize(x, (w, int(round(h0*w/w0/2))*2), interpolation=cv2.INTER_CUBIC), 0, 1); x = np.clip(x + (x - cv2.GaussianBlur(x, (0, 0), 1.4))*.35, 0, 1)
    H, W = x.shape[:2]; l = x.mean(-1, keepdims=True); x = x + (1 - l)**3*np.array([.020, .004, -.006]); yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1 - .20*np.clip(xx**2*.6 + yy**2*.7, 0, 1.3)[..., None]**1.3)
    x = x + cv2.GaussianBlur(np.random.default_rng(fr).standard_normal((H, W, 1)).astype(np.float32), (0, 0), .7)[..., None]*.016; return (np.clip(x, 0, 1)*255 + .5).astype(np.uint8)
if __name__ == "__main__": cv2.imwrite(sys.argv[2], grade(read(sys.argv[1]), 0, int(sys.argv[3]) if len(sys.argv) > 3 else None))
