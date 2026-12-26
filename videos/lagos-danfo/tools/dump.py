"""python dump.py STORY SCENE FRAMES OUT : meshes and camera for the three.js set drawer"""
import sys, json, os, numpy as np
h, cl, qs, o = sys.argv[1:5]; sys.path[:0] = [os.path.expanduser('~/.2-5d-skill/engine/motor'), h]; import plano, camera as CM, pecas_lagos as PL
os.makedirs(o, exist_ok=True); b = bytearray(); G = []
for n, V, N, F, c, k in PL.merged(): G.append(dict(n=n, c=c, k=k, v=len(V), f=len(F), at=len(b))); b += V.astype('<f4').tobytes() + N.astype('<f4').tobytes() + F.astype('<u4').tobytes()
open(o + '/set.bin', 'wb').write(b); C = {}
for q in map(int, qs.split(',')): p = CM.posec(plano.CLIPES[cl], q); C[q] = dict(C=list(map(float, p[0])), R=np.array(p[1]).tolist(), f=float(p[2]))
json.dump(dict(G=G, cam=C, sun=plano.SOL, sky=plano.CLIPES[cl].get('ceu', 0)), open(o + '/set.json', 'w'))
