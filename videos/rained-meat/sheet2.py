import sys,cv2,numpy as np
L=[cv2.resize(cv2.imread(f'k/{a.split(":")[0]}/q{int(a.split(":")[1]):04d}.jpg'),(400,711),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]; n=5
while len(L)%n: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,90])
