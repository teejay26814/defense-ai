"""python dump2.py STORY CLIP FRAMES OUT : meshes, moving parts, camera and light for set2.html"""
import sys, json, os, shutil, numpy as np
h, cl, qs, o = sys.argv[1:5]; M_ = '/root/.2-5d-skill/engine/motor'; sys.path[:0] = [M_, h]; import plano, camera as CM, pecas_lagos as PL, sets
os.makedirs(o, exist_ok=True); b = bytearray(); G = []; P = plano.CLIPES[cl]; L = dict(plano.D_, **P.get('luz', {}))
for n, V, N, F, c, k, t in PL.merged(getattr(sets, cl)): G.append(dict(n=n, c=c, k=k, t=t, v=len(V), f=len(F), at=len(b))); b += V.astype('<f4').tobytes() + N.astype('<f4').tobytes() + F.astype('<u4').tobytes()
open(o + '/set.bin', 'wb').write(b); C = {}; tags = {g['t'] for g in G}
for q in map(int, qs.split(',')):
    p = CM.posec(P, q); m = plano.moves(cl, q); T = {}
    for t in tags:
        s = t.split('/'); A = m.get(s[0], np.eye(4))
        if len(s) > 1: x, y, r = map(float, s[1:]); A = A@plano.mat4(0, 0, 0, plano.wheel(cl, s[0], q)/r, 0, (x, y, r))
        T[t] = A.flatten().tolist()
    C[q] = dict(C=list(map(float, p[0])), R=np.array(p[1]).tolist(), f=float(p[2]), M=T)
shutil.copy(f'{M_}/tex/{L["sky"]}.webp', o + '/sky.webp'); json.dump(dict(G=G, cam=C, sun=P.get('sol', plano.SOL), L=L), open(o + '/set.json', 'w'))
