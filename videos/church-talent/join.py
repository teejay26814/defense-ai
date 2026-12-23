import cv2, numpy as np, subprocess, wave, cairo
W,H,F,R=1080,1920,24,48000
SEG=[('m',0,2.12,0,2.4),('band',0.1,3.3,2.4,5.6),('m',4.6,6.72,5.6,7.72),('m',6.95,8.25,7.72,8.98),('m',8.38,10.30,8.98,10.9),('react',0.12,2.6,10.9,13.0)]; T=13.0
FR={}
for q in ('m','band','react'):
    c=cv2.VideoCapture(q+'.mp4'); FR[q]=[]
    while True:
        ok,f=c.read()
        if not ok: break
        FR[q].append(f)
A,B=6.60,13.12; m=lambda t: t-A if t<12.3 else t-B+5.70
CH=[("The church|still remains",[(6.62,'The'),(6.80,'church'),(7.14,'still'),(7.66,'remains')]),("the strongest",[(8.06,'the'),(8.44,'strongest')]),("talent-generating|hub",[(9.2,'talent-'),(10.04,'generating'),(10.76,'hub')]),("in the world",[(11.3,'in'),(11.62,'the'),(11.8,'world')]),
("You come,|you learn lighting",[(13.12,'You'),(13.3,'come,'),(13.62,'you'),(13.88,'learn'),(14.16,'lighting')]),("for free",[(14.66,'for'),(14.92,'free')]),("Learn music|for free",[(15.18,'Learn'),(15.46,'music'),(15.84,'for'),(16.14,'free')]),
("You are singing...",[(16.44,'You'),(16.6,'are'),(16.74,'singing...')]),("your off key",[(17.06,'your'),(17.3,'off'),(17.52,'key')]),("is almost|killing us!",[(17.7,'is'),(17.8,'almost'),(17.98,'killing'),(18.3,'us!')])]
G=[]
for i,(tx,ws) in enumerate(CH):
    s=m(ws[0][0]); e=m(CH[i+1][1][0][0]) if i+1<len(CH) else 11.9
    G.append((s,e,tx.split('|'),[m(w[0]) for w in ws]))
def over(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); k=cairo.Context(s); k.set_line_join(cairo.LINE_JOIN_ROUND)
    def put(txt,x,y,sz,col,lw):
        k.select_font_face("Lato Black",0,1); k.set_font_size(sz); k.move_to(x,y); k.text_path(txt); k.set_source_rgba(0,0,0,.92); k.set_line_width(lw); k.stroke_preserve(); k.set_source_rgb(*col); k.fill()
    k.select_font_face("Lato Black",0,1)
    for a,b,L,ts in G:
        if a<=t<b:
            sz=104; n=0; p=min(1,(t-a)/.09); k.save(); k.translate(W/2,1400); q=.86+.14*p; k.scale(q,q); k.translate(-W/2,-1400)
            cur=max([i for i,x in enumerate(ts) if t>=x-.03] or [0])
            for li,l in enumerate(L):
                k.set_font_size(sz); ws=l.split(' ') if 'talent' not in l else ['talent-','generating']; sp=0 if 'talent' in l else k.text_extents('a a').x_advance-2*k.text_extents('a').x_advance
                wd=[k.text_extents(w).x_advance for w in ws]; tot=sum(wd)+sp*(len(ws)-1); f=min(1,960/tot); x=(W-tot*f)/2; y=1400+(li-(len(L)-1)/2)*118
                for w,d in zip(ws,wd): put(w,x,y,sz*f,(1,.82,.16) if n==cur else (1,1,1),20*f); x+=(d+sp)*f; n+=1
            k.restore()
    k.set_font_size(32); s1="Message: @pst_iren, Celebration Church"; d=k.text_extents(s1).x_advance; put(s1,(W-d)/2,1600,32,(1,1,1),7)
    a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); return a
p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p v.mp4".split(),stdin=subprocess.PIPE); rng=np.random.default_rng(2)
for i in range(int(T*F)):
    t=i/F
    for z,a,b,x,y in SEG:
        if x<=t<y: fr=FR[z]; src=a+(t-x)*(b-a)/(y-x); break
    o=cv2.resize(fr[min(len(fr)-1,int(src*F+.5))],(W,H),interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.35,g,-.35,0)
    if 9.6<t<10.9: dx,dy=rng.uniform(-9,9,2); o=cv2.warpAffine(o,np.float32([[1.02,0,-.01*W+dx],[0,1.02,-.01*H+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    a=over(t); o=o*(1-a[...,3:]/255)+a[...,:3]; p.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
rd=lambda q: np.frombuffer(wave.open(q).readframes(-1),np.int16).reshape(-1,2)/32768.
v=rd('cl.wav'); s1,s2=v[int(A*R):int(12.25*R)].copy(),v[int(B*R):int(19.45*R)].copy(); n=600
for s in (s1,s2): s[:n]*=np.linspace(0,1,n)[:,None]; s[-n:]*=np.linspace(1,0,n)[:,None]
y=np.zeros((int(T*R),2)); y[:len(s1)]+=s1; q=int(5.70*R); y[q:q+len(s2)]+=s2; y*=.16/np.sqrt((y[np.abs(y)>.01]**2).mean())
fx=np.zeros_like(y)
for f,a,b,x,z in SEG:
    subprocess.run(f"ffmpeg -y -v error -ss {a} -t {b-a} -i {f}.mp4 -vn -af atempo={(b-a)/(z-x):.4f} -ar 48000 -ac 2 -c:a pcm_s16le t.wav",shell=True,check=True); d=rd('t.wav').copy(); d[:480]*=np.linspace(0,1,480)[:,None]; d[-480:]*=np.linspace(1,0,480)[:,None]; g=int(x*R); e=min(len(d),len(fx)-g); fx[g:g+e]+=d[:e]
tt=np.arange(len(y))/R; g=np.interp(tt,[0,8.9,9.05,10.9,11.2,11.4,12.7,13],[.2,.2,.24,.24,.3,.75,.75,0]); y=y+fx*g[:,None]; y=np.tanh(y*1.3)/1.15
w=wave.open('a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close()
