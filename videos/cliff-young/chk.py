import cv2,numpy as np,sys; from multiprocessing import Pool; sys.path[:0]=['/root/.2-5d-skill/engine/motor','story']; import plano
def f(q): i=cv2.imread(f'all/q{q:04d}.jpg'); assert i.shape==(1920,1080,3); return cv2.resize(i,(135,240),interpolation=cv2.INTER_AREA).astype(np.float32)
if __name__=='__main__':
    with Pool(3) as p: A=np.array(p.map(f,range(1881),chunksize=40))
    d=np.abs(np.diff(A,axis=0)).mean((1,2,3)); cuts={P['q'][0] for P in plano.CLIPES.values()}
    for q in range(1,1881):
        w=[d[k-1] for k in range(max(1,q-6),min(1880,q+7)) if k not in cuts and k!=q]
        if q not in cuts and d[q-1]>2.6*np.median(w)+.8: print('jump',q,round(float(d[q-1]),1),round(float(np.median(w)),1))
    print('dark/flat',[q for q in range(1881) if A[q].std()<12], 'cut strength',round(float(min(d[c-1] for c in cuts if c)),1))
