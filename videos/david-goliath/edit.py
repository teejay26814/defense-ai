import cv2, numpy as np, subprocess, wave
W,H,F=1080,1920,24
c=cv2.VideoCapture('raw.mp4'); fr=[]
while True:
    ok,f=c.read()
    if not ok: break
    fr.append(f)
END=int(9.79*F); rng=np.random.default_rng(3); p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p v0.mp4".split(),stdin=subprocess.PIPE)
for i in range(END+int(1.0*F)):
    if i>=END: o=np.zeros((H,W,3),np.uint8)
    else:
        o=cv2.resize(fr[i],(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.35,b,-.35,0)
        t=i/F-8.0
        if 0<=t<.75:
            a=34*np.exp(-t*5); dx,dy=rng.uniform(-a,a,2); s=1.0+.07*np.exp(-t*5)
            o=cv2.warpAffine(o,np.float32([[s,0,(1-s)*W/2+dx],[0,s,(1-s)*H/2+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        if i==int(8.0*F)+1: o=255-o
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); n=END+F
subprocess.run("ffmpeg -y -v error -i raw.mp4 -ar 48000 -ac 2 -c:a pcm_s16le o.wav",shell=True,check=True)
w=wave.open('o.wav'); x=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,2)/32768.; R=48000; y=np.zeros((int(n/F*R),2)); e=int(END/F*R); y[:e]=x[:e]*1.5; k=480; y[e-k:e]*=np.linspace(1,0,k)[:,None]
def boom(at,g,f0,f1,d):
    m=int(d*R); t=np.arange(m)/R; ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*14))/R; s=np.sin(ph)*np.exp(-t*3.6/d*1.1); nz=np.random.default_rng(1).normal(size=m); nz=np.convolve(nz,np.ones(60)/60,'same')*np.exp(-t*9)*2.2; s=(np.tanh(1.8*s)+nz)*g; a=int(at*R); m=min(m,len(y)-a); s=s[:m]; s[-2400:]*=np.linspace(1,0,2400) if m>2400 else 1; y[a:a+m]+=s[:,None]
boom(8.0,.45,120,42,.9); boom(END/F+.12,.8,95,34,.85)
y=np.tanh(y*1.1)/1.1; w=wave.open('m.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close()
