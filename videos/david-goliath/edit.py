import cv2, numpy as np, subprocess, wave
W,H,F=1080,1920,24
def rd(p):
    c=cv2.VideoCapture(p); L=[]
    while True:
        ok,f=c.read()
        if not ok: return L
        L.append(f)
A,B=rd('raw.mp4'),rd('fall.mp4'); CUT=int(8.62*F); S0=2; B=B[S0:]; HIT=CUT/F+(1.93-S0/F); fr=A[:CUT]+B; n=len(fr); rng=np.random.default_rng(3)
p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p v2.mp4".split(),stdin=subprocess.PIPE)
for i,f in enumerate(fr):
    o=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.35,b,-.35,0)
    for at,amp,dec,lim in ((8.0,34,5,.6),(HIT,46,3.6,1.3)):
        t=i/F-at
        if 0<=t<lim:
            a=amp*np.exp(-t*dec); dx,dy=rng.uniform(-a,a,2)*(.5,1); s=1+.07*np.exp(-t*dec); o=cv2.warpAffine(o,np.float32([[s,0,(1-s)*W/2+dx],[0,s,(1-s)*H/2+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if i==int(8.0*F)+1: o=255-o
    t=i/F-HIT
    if 0<=t<.2: k=.55*(1-t/.2); o=(o*(1-k)+np.array([190,232,255])*k).astype(np.uint8)
    e=(n-1-i)/F
    if e<.35: o=(o*(e/.35)).astype(np.uint8)
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); R=48000
def au(q):
    subprocess.run(f"ffmpeg -y -v error -i {q} -ar 48000 -ac 2 -c:a pcm_s16le t.wav",shell=True,check=True); return np.frombuffer(wave.open('t.wav').readframes(-1),np.int16).reshape(-1,2)/32768.
a,f=au('raw.mp4')*1.5,au('fall.mp4')[int(S0/F*R):]*.95; y=np.zeros((int(n/F*R),2)); c=int(CUT/F*R); g=np.ones(len(a)); k=min(len(a),int(10.0*R)); g[c:k]=np.linspace(1,0,k-c); g[k:]=0; m=min(len(a),len(y)); y[:m]+=(a*g[:,None])[:m]; m=min(len(f),len(y)-c); fi=np.ones(m); fi[:2400]=np.linspace(0,1,2400); y[c:c+m]+=f[:m]*fi[:,None]
def boom(at,g,f0,f1,d):
    m=int(d*R); t=np.arange(m)/R; s=np.tanh(1.8*np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*14))/R)*np.exp(-t*3.6/d))*g; s[-4800:]*=np.linspace(1,0,4800); q=int(at*R); m=min(m,len(y)-q); y[q:q+m]+=s[:m,None]
boom(8.0,.4,120,42,.6); boom(HIT,.5,90,32,1.3); z=int(.35*R); y[-z:]*=np.linspace(1,0,z)[:,None]; y=np.tanh(y*1.1)/1.1
w=wave.open('m2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close(); print('len',n/F,'cut',CUT/F,'hit',HIT)
