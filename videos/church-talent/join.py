import cv2, numpy as np, subprocess, wave, cairo
W,H,F,R=1080,1920,24,48000
import json,sys
SEG=[tuple(x) for x in json.load(open('seg.json'))]; T=39.0
FR={}
for q in sorted({x[0] for x in SEG if len(sys.argv)>2 and x[3]<float(sys.argv[2]) and x[4]>float(sys.argv[1])}):
    c=cv2.VideoCapture(q+'.mp4'); FR[q]=[]
    while True:
        ok,f=c.read()
        if not ok: break
        FR[q].append(f)
A,B=6.60,13.12; m=lambda t: t-A if t<12.3 else (t-B+5.70 if t<100 else t-100+21.12)
CH=[("The church|still remains",[6.62,6.80,7.14,7.66]),("the strongest",[8.06,8.44]),("talent-generating|hub",[9.2,10.04,10.76]),("in the world",[11.3,11.62,11.8]),
("You come,|you learn lighting",[13.12,13.3,13.62,13.88,14.16]),("for free",[14.66,14.92]),("Learn music|for free",[15.18,15.46,15.84,16.14]),
("You are singing...",[16.44,16.6,16.74]),("your off key",[17.06,17.3,17.52]),("is almost|killing us!",[17.7,17.8,17.98,18.3]),
("But you have|an advantage",[19.6,19.75,19.9,20.04,20.18]),("you can't have|anywhere else",[20.7,20.96,21.18,21.28,21.64]),
("We are at least|blessed",[22.02,22.14,22.24,22.4,22.46]),("by the lyrics",[22.72,22.94,23.06]),("so we ignore|your imperfection",[23.3,23.58,23.74,24.04,24.28]),
("You can't after|10 years",[25.05,25.14,25.44,25.64,26.0]),("of honing|your skills",[26.4,26.75,27.1,27.28]),("When your skill|is now polished,",[27.68,27.98,28.14,28.42,28.6,28.78]),("you now want to|do it outside",[29.42,29.52,29.62,29.76,29.92,30.04,30.16]),
('You say|"church hurts"',[30.85,30.98,31.12,31.38]),("when YOU were|hurting us!",[31.95,32.1,32.24,32.42,32.76],33.5),("Singing off key,",[34.68,34.94,35.32]),("playing off key,",[35.62,35.95,36.2]),("we no talk",[36.4,36.58,36.74],37.2),
("That somebody|will be blessed",[108.75,108.94,109.32,109.48,109.62]),("just because|you exist",[110.2,110.46,110.82,111.02]),("in this church",[111.26,111.46,111.6]),("So please",[112.08,112.3]),("take advantage",[112.64,113.12]),("of the strength",[114.4,114.6,114.75]),("of community",[115.05,115.3],115.95),("You will need|what I'm saying",[116.05,116.2,116.36,116.54,116.72,116.9],117.7)]
G=[]
for i,c0 in enumerate(CH):
    tx,ws=c0[0],c0[1]; st=m(ws[0]); e=m(CH[i+1][1][0]) if i+1<len(CH) else T
    if len(c0)>2: e=min(e,m(c0[2]))
    if i==9: e=min(e,m(19.0))
    G.append((st,e,tx.split('|'),[m(w) for w in ws]))
def over(t):
    Y=560 if t>=36 else 1400
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); k=cairo.Context(s); k.set_line_join(cairo.LINE_JOIN_ROUND)
    def put(txt,x,y,sz,col,lw):
        k.select_font_face("Lato Black",0,1); k.set_font_size(sz); k.move_to(x,y); k.text_path(txt); k.set_source_rgba(0,0,0,.92); k.set_line_width(lw); k.stroke_preserve(); k.set_source_rgb(*col); k.fill()
    k.select_font_face("Lato Black",0,1)
    for a,b,L,ts in G:
        if a<=t<b:
            sz=104; n=0; p=min(1,(t-a)/.09); k.save(); k.translate(W/2,Y); q=.86+.14*p; k.scale(q,q); k.translate(-W/2,-Y)
            cur=max([i for i,x in enumerate(ts) if t>=x-.03] or [0])
            for li,l in enumerate(L):
                k.set_font_size(sz); ws=l.split(' ') if 'talent' not in l else ['talent-','generating']; sp=0 if 'talent' in l else k.text_extents('a a').x_advance-2*k.text_extents('a').x_advance
                wd=[k.text_extents(w).x_advance for w in ws]; tot=sum(wd)+sp*(len(ws)-1); f=min(1,960/tot); x=(W-tot*f)/2; y=Y+(li-(len(L)-1)/2)*118
                for w,d in zip(ws,wd): put(w,x,y,sz*f,(1,.82,.16) if n==cur else (1,1,1),20*f); x+=(d+sp)*f; n+=1
            k.restore()
    k.set_font_size(32); s1="Message: @pst_iren, Celebration Church"; d=k.text_extents(s1).x_advance; put(s1,(W-d)/2,1600,32,(1,1,1),7)
    a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); return a
O,Q=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (0,T)
if sys.argv[1]!='audio':
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p v{sys.argv[1]}.mp4".split(),stdin=subprocess.PIPE); rng=np.random.default_rng(2)
    for i in range(round(O*F),round(Q*F)):
        t=i/F
        for z,a,b,x,y in SEG:
            if x<=t<y: fr=FR[z]; src=a+(t-x)*(b-a)/(y-x); break
        o=cv2.resize(fr[min(len(fr)-1,int(src*F+.5))],(W,H),interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.35,g,-.35,0)
        if 9.3<t<10.26: dx,dy=rng.uniform(-5,5,2); o=cv2.warpAffine(o,np.float32([[1.02,0,-.01*W+dx],[0,1.02,-.01*H+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        a=over(t); o=o*(1-a[...,3:]/255)+a[...,:3]; p.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    sys.exit()
rd=lambda q: np.frombuffer(wave.open(q).readframes(-1),np.int16).reshape(-1,2)/32768.
v=rd('cl.wav'); z=rd('end.wav'); y=np.zeros((int(T*R),2)); X=int(.06*R)
for src,p0,p1,o in ((v,A,12.36,0.0),(v,13.04,37.27,5.62),(z,8.66,17.95,29.78)):
    q=src[int(p0*R):int(p1*R)].copy(); q[:X]*=np.linspace(0,1,X)[:,None]; q[-X:]*=np.linspace(1,0,X)[:,None]; i0=int(o*R); q=q[:len(y)-i0]; y[i0:i0+len(q)]+=q
y*=.16/np.sqrt((y[np.abs(y)>.01]**2).mean())
fx=np.zeros_like(y)
for f,a,b,x,z in SEG:
    subprocess.run(f"ffmpeg -y -v error -ss {a} -t {b-a} -i {f}.mp4 -vn -af atempo={(b-a)/(z-x):.4f} -ar 48000 -ac 2 -c:a pcm_s16le t.wav",shell=True,check=True); d=rd('t.wav').copy(); d[:480]*=np.linspace(0,1,480)[:,None]; d[-480:]*=np.linspace(1,0,480)[:,None]; g=int(x*R); e=min(len(d),len(fx)-g); fx[g:g+e]+=d[:e]
tt=np.arange(len(y))/R; g=np.interp(tt,[0,2.4,2.5,5.5,5.7,8.9,9.05,10.85,11.0,12.1,12.3,38,39],[.16,.16,.09,.09,.12,.12,.2,.2,.3,.3,.1,.14,0]); y*=np.interp(tt,[0,37.6,39],[1,1,0])[:,None]; y=y+fx*g[:,None]; y=np.tanh(y*1.3)/1.15
w=wave.open('a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close()
